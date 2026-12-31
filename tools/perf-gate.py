#!/usr/bin/env python3
"""Extract a deterministic performance receipt from captured pack logs.

The tool never starts a JVM, downloads anything or touches the game. It reads
captured client/server ``latest.log`` files and reports boot timings, SwiftBoot
patch warnings, mixin failures and log hygiene counters as sorted JSON. It is
report-only by default so release owners can attach a receipt without making
CI brittle; pass ``--fail-on-issues`` and optional timing budgets to gate.

Example:
    python3 tools/perf-gate.py --client-log /tmp/client/latest.log \\
        --server-log /tmp/server/latest.log --meta pack-sha=01dc140 \\
        --meta warm=true --output receipt.json
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
TIMESTAMP_RE = re.compile(
    r"^\[(\d{1,2}[A-Za-z]{3}\d{4} \d{2}:\d{2}:\d{2}(?:\.\d+)?)\]"
)
SWIFTBOT_WARNING_RE = re.compile(r"Skipped a patch of|Could not patch")
MIXIN_FAILURE_RE = re.compile(
    r"InjectionError|Mixin apply failed|MixinTransformerError|Critical injection failure"
)
DONE_RE = re.compile(r"Done \(([0-9]+(?:\.[0-9]+)?)s\)!")
MODERN_FIX_SERVER_RE = re.compile(r"Dedicated server took ([0-9]+(?:\.[0-9]+)?) seconds")
MODERN_FIX_GAME_RE = re.compile(r"Game took ([0-9]+(?:\.[0-9]+)?) seconds")
MODERN_FIX_BAKING_RE = re.compile(
    r"Posting dynamic ModelEvent\.ModifyBakingResult to mods took ([0-9.]+) min"
)
DATAPACK_LOAD_RE = re.compile(r"Initial datapack load took ([0-9.]+) s")
MISSING_MODEL_RE = re.compile(r"missing model for variant")


def _timestamp(line):
    match = TIMESTAMP_RE.match(line)
    if not match:
        return None
    value = match.group(1)
    for fmt in ("%d%b%Y %H:%M:%S.%f", "%d%b%Y %H:%M:%S"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def _elapsed(origin, current):
    if origin is None or current is None:
        return None
    return round((current - origin).total_seconds(), 3)


def _unique_warnings(items):
    seen = set()
    ordered = []
    for item in items:
        if item not in seen:
            seen.add(item)
            ordered.append(item)
    return ordered


def analyze_lines(lines, kind):
    """Analyze already-decoded log lines; ``kind`` is ``client`` or ``server``."""
    log_lines = 0
    swiftboot_warnings = []
    mixin_errors = 0
    audit_report_written = False
    blacklist_lines = 0
    field_errors = 0
    record_failures = 0
    boot_done_seconds = None
    modernfix_server_seconds = None
    datapack_loads = []
    clean_stop = False
    done_to_saved_seconds = None
    modernfix_game_seconds = None
    modernfix_baking_minutes = None
    all_resources_loaded = False
    all_resources_loaded_elapsed = None
    swiftboot_menu_elapsed = None
    missing_model_warnings = 0
    blockstate_exception_lines = 0
    origin = None
    done_at = None
    saved_at = None
    stopping = False
    saved = False
    for raw in lines:
        line = ANSI_RE.sub("", raw.rstrip("\r\n"))
        log_lines += 1
        now = _timestamp(line)
        if origin is None and now is not None:
            origin = now
        if SWIFTBOT_WARNING_RE.search(line):
            swiftboot_warnings.append(TIMESTAMP_RE.sub("", line).strip())
        if MIXIN_FAILURE_RE.search(line):
            mixin_errors += 1
        if "Failed to get field MixinConfig." in line:
            field_errors += 1
        if "Failed to record config:" in line:
            record_failures += 1
        if "Blacklisted mixin:" in line or (
            "Blacklisted " in line and "mixin(s)" in line
        ):
            blacklist_lines += 1
        if "Audit report written" in line:
            audit_report_written = True
        if kind == "server":
            if boot_done_seconds is None:
                match = DONE_RE.search(line)
                if match:
                    boot_done_seconds = float(match.group(1))
                    done_at = now
            match = MODERN_FIX_SERVER_RE.search(line)
            if match:
                modernfix_server_seconds = float(match.group(1))
            match = DATAPACK_LOAD_RE.search(line)
            if match:
                datapack_loads.append(float(match.group(1)))
            if "Stopping server" in line:
                stopping = True
            if "All chunks are saved" in line or "All dimensions are saved" in line:
                saved = True
                saved_at = now
        else:
            if modernfix_game_seconds is None:
                match = MODERN_FIX_GAME_RE.search(line)
                if match:
                    modernfix_game_seconds = float(match.group(1))
            match = MODERN_FIX_BAKING_RE.search(line)
            if match:
                modernfix_baking_minutes = float(match.group(1))
            if "All resources loaded" in line:
                if not all_resources_loaded:
                    all_resources_loaded_elapsed = _elapsed(origin, now)
                all_resources_loaded = True
            if "swiftboot" in line.lower() and "menu" in line.lower():
                if swiftboot_menu_elapsed is None:
                    swiftboot_menu_elapsed = _elapsed(origin, now)
            if MISSING_MODEL_RE.search(line):
                missing_model_warnings += 1
            if "Exception loading blockstate definition" in line:
                blockstate_exception_lines += 1
    report: dict[str, Any] = {
        "log_lines": log_lines,
        "swiftboot_warning_count": len(swiftboot_warnings),
        "swiftboot_warnings": _unique_warnings(swiftboot_warnings),
        "mixin_errors": mixin_errors,
        "mixinhelper_audit_report_written": audit_report_written,
        "mixinhelper_blacklisted_mixin_lines": blacklist_lines,
        "mixinhelper_field_errors": field_errors,
        "mixinhelper_record_failures": record_failures,
    }
    if kind == "server":
        clean_stop = stopping and saved
        if clean_stop:
            done_to_saved_seconds = _elapsed(done_at, saved_at)
        report.update(
            {
                "boot_done_seconds": boot_done_seconds,
                "modernfix_server_seconds": modernfix_server_seconds,
                "initial_datapack_load_seconds": datapack_loads,
                "clean_stop": clean_stop,
                "done_to_saved_seconds": done_to_saved_seconds,
            }
        )
    else:
        report.update(
            {
                "modernfix_game_seconds": modernfix_game_seconds,
                "modernfix_modify_baking_minutes": modernfix_baking_minutes,
                "all_resources_loaded": all_resources_loaded,
                "all_resources_loaded_elapsed_seconds": all_resources_loaded_elapsed,
                "swiftboot_menu_elapsed_seconds": swiftboot_menu_elapsed,
                "missing_model_warnings": missing_model_warnings,
                "blockstate_exception_lines": blockstate_exception_lines,
            }
        )
    return report


def analyze_log(path, kind):
    path = Path(path)
    data = path.read_bytes()
    report = analyze_lines(data.decode("utf-8", errors="replace").splitlines(), kind)
    report["log_bytes"] = len(data)
    return report


def build_receipt(client_log=None, server_log=None, meta=None):
    meta_dict = {}
    for item in meta or ():
        key, sep, value = item.partition("=")
        if not sep or not key:
            raise ValueError(f"meta must be KEY=VALUE: {item!r}")
        meta_dict[key] = value
    receipt: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "meta": dict(sorted(meta_dict.items())),
        "client": analyze_log(client_log, "client") if client_log else None,
        "server": analyze_log(server_log, "server") if server_log else None,
    }
    issues = []
    for side in ("client", "server"):
        report = receipt[side]
        if report is None:
            continue
        if report["mixin_errors"]:
            issues.append(f"{side}: {report['mixin_errors']} mixin failure line(s)")
        if report["swiftboot_warning_count"]:
            issues.append(
                f"{side}: {report['swiftboot_warning_count']} SwiftBoot patch warning(s)"
            )
    return receipt, issues


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-log", type=Path, help="captured client latest.log")
    parser.add_argument("--server-log", type=Path, help="captured server latest.log")
    parser.add_argument(
        "--meta",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="receipt metadata (repeatable), e.g. pack-sha=01dc140 or warm=true",
    )
    parser.add_argument("--output", type=Path, help="write JSON receipt here (default stdout)")
    parser.add_argument(
        "--fail-on-issues",
        action="store_true",
        help="exit 1 when mixin failures or SwiftBoot patch warnings were recorded",
    )
    parser.add_argument("--max-server-done-seconds", type=float)
    parser.add_argument("--max-client-game-seconds", type=float)
    args = parser.parse_args(argv)
    if not args.client_log and not args.server_log:
        parser.error("at least one of --client-log or --server-log is required")
    try:
        receipt, issues = build_receipt(args.client_log, args.server_log, args.meta)
    except (OSError, ValueError) as exc:
        print(f"perf-gate: {exc}", file=sys.stderr)
        return 2
    if args.max_server_done_seconds is not None:
        server = receipt["server"]
        value = server["boot_done_seconds"] if server else None
        if value is None:
            issues.append("server: boot Done timing missing")
        elif value > args.max_server_done_seconds:
            issues.append(
                f"server: Done {value}s exceeds budget {args.max_server_done_seconds}s"
            )
    if args.max_client_game_seconds is not None:
        client = receipt["client"]
        value = client["modernfix_game_seconds"] if client else None
        if value is None:
            issues.append("client: modernfix Game took timing missing")
        elif value > args.max_client_game_seconds:
            issues.append(
                f"client: Game took {value}s exceeds budget {args.max_client_game_seconds}s"
            )
    receipt["issues"] = issues
    output = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    if args.fail_on_issues and issues:
        for issue in issues:
            print(f"perf-gate: {issue}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
