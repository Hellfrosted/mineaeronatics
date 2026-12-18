#!/usr/bin/env python3
"""Merge seam part files, independently validate them against the shipped config
files (and TOML `# Default:` comments), then generate the audit tables + dashboard.

Usage: python3 analysis/config-audit/build_audit.py [--parts DIR] [--check]
Reads repo tracked config files at HEAD (read-only) and seam JSON fragments from
--parts (default /tmp/config-audit/parts). Writes README.md, config-tweaks.csv,
config-files.csv, data.json, dashboard.html next to this script.
"""

from __future__ import annotations

import argparse
import ast
import csv
import json
import re
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

import yaml  # type: ignore[import-untyped]

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REV = "HEAD"


def read_text(path: str) -> str:
    if REV:
        return subprocess.check_output(["git", "show", f"{REV}:{path}"], cwd=ROOT, text=True)
    return (ROOT / path).read_text()


SEAMS = ["flight-physics", "perf-server", "gameplay-worldgen", "client"]

THEME_RULES = [
    ("Client", ("side-overrides/client",)),
    (
        "Performance & server",
        (
            "adaptive_performance_tweaks",
            "chunksmith",
            "spark/config",
            "servercore",
            "modernfix-mixins",
            "mixinhelper",
            "yammo-common",
        ),
    ),
    (
        "Worldgen & gameplay",
        (
            "quark-common",
            "tectonic",
            "sparsestructures",
            "everycomp-hazardous",
            "create_connected",
            "thaumaturge",
            "mineaero_core",
            "kubejs/config",
        ),
    ),
    ("Power & balance", ("create_fantasizing", "createnuclear", "electroenergetics")),
]

CONFIG_TYPE_RULES = [
    ("-server.toml", "server config"),
    ("-common.toml", "common config"),
    ("servercore/", "server config"),
    ("chunksmith/", "server config"),
    ("spark/", "server config"),
    ("adaptive_performance_tweaks/", "server config"),
    ("defaultconfigs/", "server default (partial)"),
    ("side-overrides/client/config/", "client config"),
    ("side-overrides/client/options.txt", "vanilla client option"),
    ("kubejs/", "common config (KubeJS)"),
    ("modernfix-mixins.properties", "common mixin toggle"),
    ("mixinhelper.json", "common mixin toggle"),
    ("everycomp-hazardous.toml", "common config"),
    ("sable_beyond/", "common config (custom JSON)"),
    ("tectonic.json", "common worldgen config"),
    ("sparsestructures.json5", "common worldgen config"),
]

REQUIRED_TWEAK = [
    "file",
    "side",
    "owner_mod",
    "owner_id",
    "key",
    "default",
    "default_source",
    "pack_value",
    "change_type",
    "why",
    "why_source",
    "confidence",
    "verification",
]
REQUIRED_FILE = [
    "file",
    "side",
    "owner_mod",
    "owner_id",
    "owner_version",
    "format",
    "file_kind",
    "key_count",
    "tuned_count",
    "shipped_reason",
    "verification",
]
OUT_OF_SCOPE_PACKS = [
    ("overrides/openloader/minea-recipe-fixes", "Recipe/advancement/map-trade/Curios/tag fixes"),
    (
        "overrides/openloader/minea-geology-fixes",
        "Create: Geology crushing/smelting/mixing compatibility fixes",
    ),
    ("overrides/openloader/minea-sable-fixes", "Sable bouncy-block physics data fix"),
    (
        "overrides/config/openloader/packs/minea-connected",
        "Conditional Dye Depot catalyst loot tables (Create: Connected)",
    ),
    (
        "overrides/config/openloader/packs/sound-of-steam-texture-alias",
        "Missing Sound of Steam particle texture alias",
    ),
]
CHANGE_TYPES = {"tuned", "disabled", "enabled", "added", "removed", "no-op"}
CONFIDENCE = {"documented", "inferred", "none"}


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def scoped_config_files() -> list[str]:
    tracked = git(
        "ls-tree",
        "-r",
        "--name-only",
        REV,
        "--",
        "overrides/config",
        "overrides/kubejs",
        "defaultconfigs",
        "side-overrides",
    ).splitlines()
    out = []
    for p in tracked:
        if p.startswith("overrides/config/openloader/"):
            continue
        if p.endswith("README.md"):
            continue
        out.append(p)
    return sorted(out)


def theme_for(path: str) -> str:
    for theme, needles in THEME_RULES:
        if any(n in path for n in needles):
            return theme
    return "Flight & physics"


def config_type_for(path: str) -> str:
    for needle, label in CONFIG_TYPE_RULES:
        if needle in path:
            return label
    return "config"


def shipped_side(path: str) -> str:
    if path.startswith("side-overrides/client/"):
        return "client"
    return "both"


def as_int(value: object) -> int | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        return int(str(value))
    except (TypeError, ValueError):
        return None


# ------------------------- value loading / lookup -------------------------


def strip_json5(text: str) -> str:
    out = []
    i = 0
    in_str = False
    esc = False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            out.append(c)
            i += 1
            continue
        if c == "/" and i + 1 < len(text) and text[i + 1] == "/":
            while i < len(text) and text[i] != "\n":
                i += 1
            continue
        if c == "/" and i + 1 < len(text) and text[i + 1] == "*":
            i += 2
            while i + 1 < len(text) and not (text[i] == "*" and text[i + 1] == "/"):
                i += 1
            i += 2
            continue
        out.append(c)
        i += 1
    s = "".join(out)
    return re.sub(r",(\s*[}\]])", r"\1", s)


def flatten(obj, prefix=""):
    items = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            items.update(flatten(v, key))
    elif isinstance(obj, list):
        # keep the list as a value; also index for lookup convenience
        items[prefix] = obj
        for i, v in enumerate(obj):
            items.update(flatten(v, f"{prefix}[{i}]"))
    else:
        items[prefix] = obj
    return items


def load_values(path: str) -> tuple[dict, str]:
    text = read_text(path)
    suffix = Path(path).suffix
    if suffix == ".toml":
        data = tomllib.loads(text)
    elif suffix == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = json.loads(strip_json5(text))
    elif suffix == ".json5":
        data = json.loads(strip_json5(text))
    elif suffix in (".yml", ".yaml"):
        data = yaml.safe_load(text)
    elif suffix == ".cfg":
        data = {}
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                data[k.strip()] = parse_scalar(v.strip())
    elif suffix == ".properties":
        data = {}
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                data[k.strip()] = parse_scalar(v.strip())
    elif suffix == ".txt":
        data = {}
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                k, v = line.split(":", 1)
                data[k.strip()] = parse_scalar(v.strip())
    else:
        data = {}
    return flatten(data), text


def parse_scalar(raw: str):
    low = raw.lower()
    if low in ("true", "false"):
        return low == "true"
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        return float(raw)
    except ValueError:
        pass
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    return raw


def unescape_key(k: str) -> str:
    parts = []
    for seg in k.split("."):
        seg = seg.strip()
        seg = seg.strip("\"'`")
        seg = re.sub(r"^\[(.*)\]$", r"\1", seg)
        parts.append(seg)
    return ".".join(parts)


def lookup(flat: dict, key: str):
    """Resolve a subagent key against a flattened file. Returns (found, value, note)."""
    if key in flat:
        return True, flat[key], "exact"
    norm = unescape_key(key)
    norm_map = {unescape_key(k): k for k in flat}
    if norm in norm_map:
        return True, flat[norm_map[norm]], "normalized"
    # try key with quoted segments stripped differently
    stripped = {re.sub(r"[\"'`]", "", k): k for k in flat}
    if norm.replace("'", "").replace('"', "") in stripped:
        return True, flat[stripped[norm.replace("'", "").replace('"', "")]], "unquoted"
    # unique leaf fallback
    leaf = norm.split(".")[-1]
    cands = [k for k in flat if unescape_key(k).split(".")[-1] == leaf]
    if len(cands) == 1:
        return True, flat[cands[0]], f"leaf-unique ({cands[0]})"
    return False, None, f"not found ({len(cands)} leaf candidates)"


def values_match(actual, pack_str: str) -> str:
    """Return ok | close | mismatch."""
    s = str(pack_str).strip()
    if isinstance(actual, bool):
        return "ok" if s.lower() == str(actual).lower() else "mismatch"
    if isinstance(actual, (int, float)) and not isinstance(actual, bool):
        try:
            pv = float(s)
        except ValueError:
            return "mismatch"
        if float(actual) == pv:
            return "ok"
        if abs(float(actual) - pv) <= max(1e-6, abs(float(actual)) * 1e-9):
            return "close"
        return "mismatch"
    if actual is None:
        return "ok" if s in ("null", "None") else "mismatch"
    if isinstance(actual, (list, dict)):
        for parser in (json.loads, ast.literal_eval):
            try:
                pv = parser(s)
                return "ok" if pv == actual else "mismatch"
            except Exception:
                continue
        a = re.sub(r"\s+", "", json.dumps(actual, sort_keys=True))
        b = re.sub(r"\s+", "", s)
        if a == b:
            return "ok"
        if a.replace('"', "'") == b.replace('"', "'"):
            return "close"
        return "mismatch"
    a = str(actual)
    if a == s:
        return "ok"
    if a == s.strip("\"'") or a.strip("\"'") == s.strip("\"'"):
        return "close"
    return "mismatch"


# ------------------------- TOML default-comment scanner -------------------------


def scan_toml_defaults(text: str) -> tuple[list[dict], int, int]:
    """Return (tuned rows, total keys, default-commented keys) parsed from NeoForge comments."""
    try:
        data = tomllib.loads(text)
    except Exception:  # pragma: no cover
        return [], 0, 0
    flat = flatten(data)
    lines = text.splitlines()
    section = ""
    tuned = []
    total = 0
    commented = 0
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("[") and s.endswith("]"):
            section = s.strip("[]").strip()
            continue
        m = re.match(r'^\s*(?:"((?:[^"\\]|\\.)*)"|([A-Za-z0-9_\-]+))\s*=\s*(.+)$', line)
        if not m:
            continue
        total += 1
        key = m.group(1) or m.group(2)
        default = None
        j = i - 1
        while j >= 0 and lines[j].strip().startswith("#"):
            dm = re.match(r"^#\s*Default:\s*(.+)$", lines[j].strip())
            if dm and default is None:
                default = dm.group(1).strip()
            j -= 1
        if default is None:
            continue
        commented += 1
        full = f"{section}.{key}" if section else key
        norm_full = unescape_key(full)
        found = False
        shipped = None
        for flat_key, flat_val in flat.items():
            if unescape_key(flat_key) == norm_full:
                found = True
                shipped = flat_val
                break
        if not found:
            continue
        try:
            dval = tomllib.loads(f"v = {default}")["v"]
        except Exception:
            continue
        if shipped != dval:
            tuned.append(
                {
                    "key": norm_full,
                    "shipped": shipped,
                    "default": dval,
                    "line": i + 1,
                }
            )
    return tuned, total, commented


# ------------------------- merge + validate -------------------------


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", default="/tmp/config-audit/parts")
    ap.add_argument("--out", default=str(HERE), help="output directory (default: script directory)")
    ap.add_argument(
        "--rev", default="HEAD", help="git revision the audit snapshot reads (default HEAD)"
    )
    ap.add_argument("--check", action="store_true", help="validate only, do not write outputs")
    args = ap.parse_args()
    global REV
    REV = args.rev
    parts_dir = Path(args.parts)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    errors: list[str] = []
    warnings: list[str] = []

    scope = scoped_config_files()

    files: list[dict] = []
    tweaks: list[dict] = []
    findings: list[str] = []
    present_seams = []
    for seam in SEAMS:
        pf = parts_dir / f"{seam}.json"
        if not pf.exists():
            errors.append(f"missing part file: {pf}")
            continue
        present_seams.append(seam)
        try:
            part = json.loads(pf.read_text())
        except Exception as exc:
            errors.append(f"invalid JSON in {pf}: {exc}")
            continue
        if part.get("seam") != seam:
            warnings.append(f"{pf}: seam field is {part.get('seam')!r}, expected {seam!r}")
        for f in part.get("files", []):
            f["_seam"] = seam
            files.append(f)
        for t in part.get("tweaks", []):
            t["_seam"] = seam
            tweaks.append(t)
        for note in part.get("notable_findings", []):
            findings.append(f"[{seam}] {note}")

    # --- completeness of file inventory
    seen_files: dict[str, int] = {}
    for f in files:
        path = f.get("file", "")
        seen_files[path] = seen_files.get(path, 0) + 1
    for p in scope:
        if p not in seen_files:
            errors.append(f"scoped file missing from parts.files: {p}")
        elif seen_files[p] > 1:
            errors.append(f"scoped file duplicated in parts.files: {p} ({seen_files[p]}x)")
    for p in seen_files:
        if p not in scope:
            warnings.append(f"file in parts.files outside scope: {p}")

    # --- required fields / enums
    for i, f in enumerate(files):
        label = f.get("file", f"<files[{i}]>")
        for req in REQUIRED_FILE:
            if req not in f or f[req] in (None, ""):
                errors.append(f"files row {label}: missing field {req}")
        if f.get("side") not in ("both", "server", "client"):
            warnings.append(f"files row {label}: odd side {f.get('side')!r}")
        expected_side = shipped_side(label) if label in scope else None
        if expected_side and f.get("side") != expected_side:
            warnings.append(
                f"files row {label}: side={f.get('side')!r} normalized to path side {expected_side!r}"
            )
    for i, t in enumerate(tweaks):
        label = f"{t.get('file', '?')}::{t.get('key', '?')}"
        for req in REQUIRED_TWEAK:
            value = t.get(req)
            if req not in t or value is None:
                errors.append(f"tweak {label}: missing field {req}")
            elif req not in ("pack_value", "default") and value == "":
                errors.append(f"tweak {label}: empty field {req}")
        if t.get("change_type") not in CHANGE_TYPES:
            errors.append(f"tweak {label}: bad change_type {t.get('change_type')!r}")
        if t.get("confidence") not in CONFIDENCE:
            errors.append(f"tweak {label}: bad confidence {t.get('confidence')!r}")

    # --- duplicate tweak keys
    seen_tw: dict[tuple, int] = {}
    for t in tweaks:
        k = (t.get("file"), unescape_key(str(t.get("key", ""))))
        seen_tw[k] = seen_tw.get(k, 0) + 1
    for k, n in seen_tw.items():
        if n > 1:
            errors.append(f"duplicate tweak row for {k[0]}::{k[1]} ({n}x)")

    # --- tuned_count matches tweak rows
    counts: dict[str, int] = {}
    for t in tweaks:
        counts[t["file"]] = counts.get(t["file"], 0) + 1
    for f in files:
        path = f.get("file", "")
        expected = counts.get(path, 0)
        declared = as_int(f.get("tuned_count"))
        if declared != expected:
            errors.append(
                f"files row {path}: tuned_count={f.get('tuned_count')!r} but {expected} tweak rows exist"
            )
            f["tuned_count"] = expected

    # --- verify every tweak key/value against the actual shipped file
    value_cache: dict[str, tuple[dict, str]] = {}
    pack_mismatches = []
    missing_keys = []
    for t in tweaks:
        path = t["file"]
        if path not in value_cache:
            try:
                value_cache[path] = load_values(path)
            except Exception as exc:
                errors.append(f"cannot parse {path}: {exc}")
                value_cache[path] = ({}, "")
        flat, _text = value_cache[path]
        found, actual, note = lookup(flat, str(t["key"]))
        if not found:
            missing_keys.append(f"{path}::{t['key']} ({note})")
            continue
        match = values_match(actual, str(t["pack_value"]))
        if match == "mismatch":
            pack_mismatches.append(
                f"{path}::{t['key']}: pack_value={t['pack_value']!r} actual={actual!r}"
            )
        elif match == "close":
            warnings.append(
                f"{path}::{t['key']}: pack_value={t['pack_value']!r} close to actual={actual!r}"
            )
    for m in missing_keys:
        errors.append(f"tweak key not found in shipped file: {m}")
    for m in pack_mismatches:
        errors.append(f"pack_value mismatch: {m}")

    # --- independent TOML default-comment diff vs claimed tuned rows
    scanner_report = []
    parts_tuned: dict[str, set[str]] = {}
    for t in tweaks:
        if t.get("change_type") == "tuned":
            parts_tuned.setdefault(t["file"], set()).add(unescape_key(str(t["key"])))
    for path in scope:
        if not path.endswith(".toml"):
            continue
        text = read_text(path)
        scanned, total, commented = scan_toml_defaults(text)
        if commented == 0:
            continue
        scan_keys = {r["key"] for r in scanned}
        claimed = parts_tuned.get(path, set())
        missing = sorted(scan_keys - claimed)
        extra = sorted(claimed - scan_keys)
        scanner_report.append(
            {
                "file": path,
                "total": total,
                "commented": commented,
                "scanner_tuned": len(scan_keys),
                "claimed_tuned": len(claimed),
                "missing": missing,
                "extra": extra,
            }
        )
        for k in missing:
            # A claimed non-'tuned' row for this key (e.g. no-op). Find it.
            arow = [t for t in tweaks if t["file"] == path and unescape_key(str(t["key"])) == k]
            if arow:
                warnings.append(
                    f"{path}::{k}: TOML Default comment differs but row change_type="
                    f"{arow[0].get('change_type')!r} (scanner expects tuned)"
                )
            else:
                errors.append(f"{path}::{k}: TOML Default comment differs but NO tweak row")
        for k in extra:
            warnings.append(
                f"{path}::{k}: row claims tuned but in-file Default comment equals shipped value "
                f"(jar/source may override the comment; confirm default_source)"
            )

    # --- key_count sanity for TOML (scanner total) vs files.key_count
    for path in scope:
        if not path.endswith(".toml"):
            continue
        text = read_text(path)
        _, total, _ = scan_toml_defaults(text)
        for f in files:
            if f.get("file") == path:
                declared = as_int(f.get("key_count"))
                if declared is not None and declared != total:
                    warnings.append(
                        f"files row {path}: key_count={declared} but TOML parser counted {total}"
                    )

    # --- normalize / enrich rows
    for f in files:
        path = f.get("file", "")
        f["side"] = shipped_side(path) if path in scope else f.get("side")
        f["theme"] = theme_for(path)
        f["config_type"] = config_type_for(path)
    file_by_path = {f.get("file"): f for f in files}
    for t in tweaks:
        path = t.get("file", "")
        t["side"] = shipped_side(path) if path in scope else t.get("side")
        t["theme"] = theme_for(path)
        t["config_type"] = config_type_for(path)
        frow = file_by_path.get(path)
        if frow:
            if t.get("owner_mod") != frow.get("owner_mod"):
                if t.get("owner_mod"):
                    warnings.append(
                        f"tweak {path}::{t.get('key')}: owner_mod {t.get('owner_mod')!r} aligned to "
                        f"file row {frow.get('owner_mod')!r}"
                    )
                t["owner_mod"] = frow.get("owner_mod")
            if not t.get("owner_id") or t.get("owner_id") != frow.get("owner_id"):
                t["owner_id"] = frow.get("owner_id")

    tweaks.sort(
        key=lambda t: (t.get("theme", ""), t.get("file", ""), unescape_key(str(t.get("key", ""))))
    )
    files.sort(key=lambda f: (f.get("theme", ""), f.get("file", "")))
    for idx, t in enumerate(tweaks, 1):
        t["id"] = f"T{idx:03d}"
    for idx, f in enumerate(files, 1):
        f["id"] = f"F{idx:02d}"

    print(f"scope files: {len(scope)}; part files: {len(files)}; tweak rows: {len(tweaks)}")
    print(f"seams found: {present_seams}")
    print(f"errors: {len(errors)}; warnings: {len(warnings)}")
    for e in errors[:60]:
        print("ERROR:", e)
    if len(errors) > 60:
        print(f"... +{len(errors) - 60} errors")
    for w in warnings[:80]:
        print("WARN:", w)
    if len(warnings) > 80:
        print(f"... +{len(warnings) - 80} warnings")

    if args.check:
        return 1 if errors else 0

    if errors:
        print(
            "Refusing to write output with validation errors. Fix parts or override after review."
        )
        return 1

    # ------------------------- generated metadata -------------------------
    head = git("rev-parse", REV).strip()
    scope_dirty = bool(git("diff", "--name-only", REV, "--", *scope).strip())
    other_dirty = sorted(
        set(
            p
            for p in git("status", "--porcelain").splitlines()
            if p.strip() and not p.strip().endswith("analysis/config-audit/")
        )
    )
    meta = {
        "title": "Mineaeronatics deliberate-config audit",
        "head": head,
        "head_subject": git("log", "-1", "--format=%ad %h %s", "--date=short", REV).strip(),
        "scope_dirty": scope_dirty,
        "other_dirty": other_dirty,
        "generated": date.today().isoformat(),
        "counts": {
            "files": len(files),
            "tweak_rows": len(tweaks),
            "files_with_tweaks": sum(1 for f in files if int(f.get("tuned_count") or 0) > 0),
            "files_zero_tweaks": sum(1 for f in files if int(f.get("tuned_count") or 0) == 0),
            "files_with_changes": len(
                {t["file"] for t in tweaks if t.get("change_type") != "no-op"}
            ),
            "files_noop_only": len(
                {t["file"] for t in tweaks if t.get("change_type") == "no-op"}
                - {t["file"] for t in tweaks if t.get("change_type") != "no-op"}
            ),
            "documented": sum(1 for t in tweaks if t.get("confidence") == "documented"),
            "inferred": sum(1 for t in tweaks if t.get("confidence") == "inferred"),
            "no_rationale": sum(1 for t in tweaks if t.get("confidence") == "none"),
            "stale_or_unverified": sum(
                1 for t in tweaks if t.get("verification") in ("unverified", "stale")
            ),
        },
        "themes": sorted({f["theme"] for f in files}),
        "validation": {
            "errors": errors,
            "warnings": warnings,
            "toml_default_comment_scan": scanner_report,
        },
    }
    data = {"meta": meta, "files": files, "tweaks": tweaks, "findings": findings}
    (out_dir / "data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    write_csvs(files, tweaks, out_dir)
    write_readme(data, out_dir)
    write_dashboard(data, out_dir)
    print("Wrote data.json, config-tweaks.csv, config-files.csv, README.md, dashboard.html")
    return 0


# ------------------------- writers -------------------------


def write_csvs(files: list[dict], tweaks: list[dict], out_dir: Path) -> None:
    tweak_cols = [
        "id",
        "file",
        "side",
        "config_type",
        "theme",
        "owner_mod",
        "owner_id",
        "key",
        "default",
        "default_source",
        "pack_value",
        "change_type",
        "why",
        "why_source",
        "confidence",
        "verification",
        "related",
        "notice",
    ]
    with (out_dir / "config-tweaks.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=tweak_cols, extrasaction="ignore")
        w.writeheader()
        for t in tweaks:
            w.writerow({k: t.get(k, "") for k in tweak_cols})
    file_cols = [
        "id",
        "file",
        "side",
        "config_type",
        "theme",
        "owner_mod",
        "owner_id",
        "owner_version",
        "format",
        "file_kind",
        "key_count",
        "tuned_count",
        "shipped_reason",
        "verification",
        "related",
        "notes",
    ]
    with (out_dir / "config-files.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=file_cols, extrasaction="ignore")
        w.writeheader()
        for f in files:
            w.writerow({k: f.get(k, "") for k in file_cols})


def md_cell(x) -> str:
    s = "" if x is None else str(x)
    s = s.replace("\n", " ").replace("|", "\\|")
    return s


def write_readme(data: dict, out_dir: Path) -> None:
    meta = data["meta"]
    files = data["files"]
    tweaks = data["tweaks"]
    c = meta["counts"]
    lines = []
    lines.append("# Mineaeronatics deliberate-config audit")
    lines.append("")
    lines.append(
        f"Snapshot: `{meta['head'][:12]}` ({md_cell(meta['head_subject'])}). "
        f"Generated {meta['generated']}. Read-only audit of tracked config references read from that Git "
        "revision (not the working tree); it does not change build inputs. Regenerate with "
        "`python3 analysis/config-audit/build_audit.py --rev " + meta["head"] + " "
        "--parts analysis/config-audit/evidence/parts`."
    )
    lines.append("")
    lines.append("## At a glance")
    lines.append("")
    lines.append(
        f"- **{c['files']} shipped config files** "
        f"({c['files_with_changes']} with real value changes, {c['files_zero_tweaks']} shipped with no audited deviation, "
        f"{c['files_noop_only']} carrying only a no-op record)."
    )
    lines.append(
        f"- **{c['tweak_rows']} audited settings** (rows): "
        f"{c['documented']} documented rationale, {c['inferred']} inferred-only, {c['no_rationale']} no recorded rationale; "
        f"{c['stale_or_unverified']} flagged unverified/stale."
    )
    lines.append(
        "- Columns: **Default → Pack** is the mod default versus the shipped value; "
        "**Why** is the context; **Source** is where the why was recorded; "
        "**Conf.** = documented / inferred / none; **Verif.** = default verification."
    )
    lines.append("")
    lines.append("### Files and settings by theme")
    lines.append("")
    lines.append(
        "| Theme | Files | Files w/ audited rows | Settings audited | Documented why | Unverified/stale |"
    )
    lines.append("|---|---:|---:|---:|---:|---:|")
    for theme in sorted(set(f["theme"] for f in files)):
        tf = [f for f in files if f["theme"] == theme]
        tt = [t for t in tweaks if t["theme"] == theme]
        lines.append(
            f"| {theme} | {len(tf)} | {sum(1 for f in tf if int(f.get('tuned_count') or 0) > 0)} | "
            f"{len(tt)} | {sum(1 for t in tt if t.get('confidence') == 'documented')} | "
            f"{sum(1 for t in tt if t.get('verification') in ('unverified', 'stale'))} |"
        )
    lines.append("")
    lines.append("### Change types")
    lines.append("")
    lines.append("| Change type | Settings |")
    lines.append("|---|---:|")
    for ct in sorted(set(t.get("change_type", "") for t in tweaks)):
        lines.append(f"| {ct} | {sum(1 for t in tweaks if t.get('change_type') == ct)} |")
    lines.append("")
    lines.append("### Owners")
    lines.append("")
    lines.append("| Owner mod | Files | Settings audited | Documented why | Unverified/stale |")
    lines.append("|---|---:|---:|---:|---:|")
    for owner in sorted(set(f.get("owner_mod", "") for f in files)):
        owner_files = [f for f in files if f.get("owner_mod") == owner]
        owner_tweaks = [t for t in tweaks if t.get("owner_mod") == owner]
        lines.append(
            f"| {md_cell(owner)} | {len(owner_files)} | {len(owner_tweaks)} | "
            f"{sum(1 for t in owner_tweaks if t.get('confidence') == 'documented')} | "
            f"{sum(1 for t in owner_tweaks if t.get('verification') in ('unverified', 'stale'))} |"
        )
    lines.append("")
    lines.append("### Verification and provenance legend")
    lines.append("")
    lines.append(
        "- **Confidence**: `documented` = repo doc/commit/file comment records the reason; "
        "`inferred` = reason reconstructed by the auditor from config/code behavior, not written down; "
        "`none` = no rationale recorded."
    )
    lines.append(
        "- **Verification**: how the *default* used for the diff was established — "
        "`jar-verified` / `source-verified` (pinned JAR or exact upstream source), "
        "`comment-verified` (NeoForge `# Default:` comment), `boot-verified` (generated boot config of an unstaged file), "
        "`inferred`, `unverified`, `stale` (dead/drifted key). "
        "A boot-verified/comment-verified default is weaker than pinned-source verification; see file notes."
    )
    lines.append(
        "- **Ships**: `both` = common `overrides/` (single-player + dedicated); `client` = `side-overrides/client/` only."
    )
    lines.append("")

    lines.append(f"## Shipped config files (all {len(files)})")
    lines.append("")
    lines.append(
        "| # | File | Ships | Owner (pinned) | Format/kind | Keys | Audited | Verification | Why shipped | Notes |"
    )
    lines.append("|---|---|---|---|---|---:|---:|---|---|---|")
    for f in files:
        owner = f"{f.get('owner_mod')} — `{f.get('owner_id')}` {f.get('owner_version', '')}".strip()
        lines.append(
            "| {id} | `{file}` | {side} | {owner} | {fmt}/{kind} | {kc} | {tc} | {ver} | {reason} | {notes} |".format(
                id=f.get("id"),
                file=f.get("file"),
                side=f.get("side"),
                owner=md_cell(owner),
                fmt=f.get("format"),
                kind=f.get("file_kind"),
                kc=f.get("key_count"),
                tc=f.get("tuned_count"),
                ver=md_cell(f.get("verification")),
                reason=md_cell(f.get("shipped_reason")),
                notes=md_cell(f.get("notes")),
            )
        )
    lines.append("")

    lines.append("## Audited settings by theme")
    lines.append("")
    for theme in sorted(set(t["theme"] for t in tweaks)):
        lines.append(f"### {theme}")
        lines.append("")
        lines.append(
            "| # | File | Setting | Default → Pack | Change | Why | Source | Conf. | Verif. | Related / notice |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|---|")
        for t in [x for x in tweaks if x["theme"] == theme]:
            rel = "; ".join(x for x in [t.get("related"), t.get("notice")] if x)
            lines.append(
                "| {id} | `{file}` | `{key}` | {d} → **{p}** | {ct} | {why} | {ws} | {conf} | {ver} | {rel} |".format(
                    id=t.get("id"),
                    file=t.get("file"),
                    key=md_cell(t.get("key")),
                    d=md_cell(t.get("default")),
                    p=md_cell(t.get("pack_value")),
                    ct=t.get("change_type"),
                    why=md_cell(t.get("why")),
                    ws=md_cell(t.get("why_source")),
                    conf=t.get("confidence"),
                    ver=t.get("verification"),
                    rel=md_cell(rel),
                )
            )
        lines.append("")

    gaps = [t for t in tweaks if t.get("confidence") != "documented"]
    if gaps:
        lines.append("## Rationale gaps (inferred or no recorded rationale)")
        lines.append("")
        lines.append(
            "| # | File | Setting | Default → Pack | Why (as recorded or inferred) | Source | Conf. |"
        )
        lines.append("|---|---|---|---|---|---|---|")
        for t in gaps:
            lines.append(
                f"| {t.get('id')} | `{t.get('file')}` | `{md_cell(t.get('key'))}` | "
                f"{md_cell(t.get('default'))} → **{md_cell(t.get('pack_value'))}** | "
                f"{md_cell(t.get('why'))} | {md_cell(t.get('why_source'))} | {t.get('confidence')} |"
            )
        lines.append("")
    unver = [t for t in tweaks if t.get("verification") in ("unverified", "stale")]
    if unver:
        lines.append("## Unverified or stale defaults")
        lines.append("")
        lines.append(
            "| # | File | Setting | Default → Pack | Default source | Verification | Notes |"
        )
        lines.append("|---|---|---|---|---|---|---|")
        for t in unver:
            lines.append(
                f"| {t.get('id')} | `{t.get('file')}` | `{md_cell(t.get('key'))}` | "
                f"{md_cell(t.get('default'))} → **{md_cell(t.get('pack_value'))}** | "
                f"{md_cell(t.get('default_source'))} | {t.get('verification')} | {md_cell(t.get('related'))} |"
            )
        lines.append("")

    zero = [f for f in files if int(f.get("tuned_count") or 0) == 0]
    if zero:
        lines.append("## Files shipped without value changes")
        lines.append("")
        lines.append(
            "These files are deliberately staged (verbatim generated copies or explicit defaults) but "
            "no shipped value differs from the mod default at this snapshot. Audit note: verbatim copies "
            "still need refresh on mod upgrades; see each row's notes."
        )
        lines.append("")
        lines.append("| File | Owner | Verification | Why it still ships | Notes |")
        lines.append("|---|---|---|---|---|")
        for f in zero:
            lines.append(
                f"| `{f.get('file')}` | {md_cell(f.get('owner_mod'))} | {md_cell(f.get('verification'))} | "
                f"{md_cell(f.get('shipped_reason'))} | {md_cell(f.get('notes'))} |"
            )
        lines.append("")

    lines.append("## Findings, stale risks and follow-ups")
    lines.append("")
    if data.get("findings"):
        for note in data["findings"]:
            lines.append(f"- {note}")
    else:
        lines.append("- No seam findings reported.")
    lines.append("")

    lines.append("## Method and validation")
    lines.append("")
    lines.append(
        "- **Scope**: every tracked config reference at HEAD — `overrides/config/**` (excluding "
        "`overrides/config/openloader/**`, which is datapack content), `overrides/kubejs/config/web_server.json`, "
        "`defaultconfigs/*.toml`, `side-overrides/client/config/**`, `side-overrides/client/options.txt`. "
        "`overrides/config/openloader/**` and `overrides/openloader/**` are copied recipe/loot/worldgen datapacks, "
        "not config settings, and are tracked separately."
    )
    lines.append(
        "- **Defaults**: in-file NeoForge `# Default:` comments, pinned JAR bytecode/resources/source, "
        "exact upstream source for the pinned version, our own `mineaero-core` source, or boot-generated "
        "configs only for files the pack does not stage. Prior 2026-12-14/16 audits were used as pointers only; "
        "every value was re-checked at HEAD."
    )
    lines.append(
        "- **Independent validator** (`build_audit.py`): checks scope coverage, duplicate/missing rows, "
        "`tuned_count` consistency, that every audited key exists in the shipped file and the shipped value "
        "matches `pack_value`, and re-runs a TOML `# Default:` comment diff against the claimed tuned set. "
        f"Result on this snapshot: {len(meta['validation']['errors'])} errors, {len(meta['validation']['warnings'])} warnings."
    )
    lines.append(
        "- **Limits**: value/default verification is only as strong as the cited source. JSON5/YAML/store "
        "formats with no comment defaults (Quark, Tectonic, sable_beyond, ServerCore, APT, Chunksmith, Spark) "
        "rely on pinned source/JAR inspection; where a default could not be proven it is marked `unknown`/"
        "`unverified`. Balance/perf effects are not re-tested here; this is a static config audit (no JVM boot)."
    )
    lines.append("")
    lines.append("### Out of scope: copied content overrides (datapacks, not config)")
    lines.append("")
    lines.append(
        "These tracked overrides change recipes/loot/worldgen/particle data rather than config settings; "
        "provenance and notice obligations are recorded in [OVERRIDE-NOTICES.md](../../licenses/OVERRIDE-NOTICES.md)."
    )
    lines.append("")
    lines.append("| Pack | Files | Purpose |")
    lines.append("|---|---:|---|")
    for pack, purpose in OUT_OF_SCOPE_PACKS:
        try:
            count = len(git("ls-tree", "-r", "--name-only", REV, "--", pack).splitlines())
        except Exception:
            count = 0
        lines.append(f"| `{pack}` | {count} | {md_cell(purpose)} |")
    lines.append("")

    (out_dir / "README.md").write_text("\n".join(lines) + "\n")


def write_dashboard(data: dict, out_dir: Path) -> None:
    """Self-contained interactive HTML dashboard; data is embedded inline."""
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    doc = DASHBOARD_TEMPLATE.replace("__DATA__", payload)
    (out_dir / "dashboard.html").write_text(doc)


DASHBOARD_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mineaeronatics config audit</title>
<style>
  :root { color-scheme: light dark; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: var(--font-sans, system-ui, -apple-system, "Segoe UI", sans-serif); color: var(--foreground, #1f2328); font-size: 14px; line-height: 1.45; }
  #app { width: 100%; }
  h1 { font-size: 22px; margin: 0 0 4px; }
  h2 { font-size: 16px; margin: 0 0 10px; }
  h3 { font-size: 13px; margin: 0 0 8px; text-transform: uppercase; letter-spacing: .04em; color: var(--muted-foreground, #6b7280); }
  .sub { color: var(--muted-foreground, #6b7280); font-size: 12px; margin-bottom: 16px; }
  .grid { display: grid; gap: 16px; }
  .kpis { grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); margin-bottom: 16px; }
  .card { background: var(--card, #fff); color: var(--card-foreground, var(--foreground, #1f2328)); border: 1px solid var(--border, #d0d7de); border-radius: 10px; padding: 14px 16px; min-width: 0; }
  .kpi .num { font-size: 26px; font-weight: 650; letter-spacing: -.02em; }
  .kpi .lbl { font-size: 12px; color: var(--muted-foreground, #6b7280); }
  .kpi .hint { font-size: 11px; color: var(--muted-foreground, #6b7280); margin-top: 4px; }
  .charts { grid-template-columns: 1.35fr 1fr; align-items: start; margin-bottom: 16px; }
  @media (max-width: 900px) { .charts { grid-template-columns: 1fr; } }
  .barchart { display: flex; flex-direction: column; gap: 6px; }
  .barrow { display: grid; grid-template-columns: minmax(150px, 240px) 1fr 42px; gap: 8px; align-items: center; font-size: 12px; }
  .barrow .name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .track { background: var(--secondary, #eef1f4); border-radius: 4px; height: 16px; overflow: hidden; display: flex; }
  .bar { height: 100%; background: var(--chart-1, #4e79a7); }
  .bar.t2 { background: var(--chart-2, #f28e2b); }
  .bar.t3 { background: var(--chart-3, #59a14f); }
  .bar.t4 { background: var(--chart-4, #e15759); }
  .bar.t5 { background: var(--chart-5, #b07aa1); }
  .barrow .n { text-align: right; font-variant-numeric: tabular-nums; }
  .legend { display: flex; flex-wrap: wrap; gap: 10px; font-size: 11px; color: var(--muted-foreground, #6b7280); margin-top: 8px; }
  .swatch { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; }
  table { border-collapse: collapse; width: 100%; font-size: 12px; }
  th, td { text-align: left; vertical-align: top; padding: 6px 8px; border-bottom: 1px solid var(--border, #d8dee4); }
  th { position: sticky; top: 0; background: var(--card, #fff); z-index: 1; font-size: 11px; text-transform: uppercase; letter-spacing: .03em; color: var(--muted-foreground, #6b7280); }
  tr:hover td { background: var(--accent, #f6f8fa); }
  code, .mono { font-family: var(--font-mono, ui-monospace, SFMono-Regular, Menlo, monospace); font-size: 11.5px; }
  .key { overflow-wrap: anywhere; }
  .val { white-space: normal; }
  .why { min-width: 280px; max-width: 520px; }
  .tag { display: inline-block; padding: 1px 6px; border-radius: 999px; font-size: 10.5px; border: 1px solid var(--border, #d0d7de); white-space: nowrap; }
  .tag.ok { background: var(--success-surface, #e8f5e9); color: var(--success, #1b5e20); border-color: transparent; }
  .tag.warn { background: var(--warning-surface, #fff4e5); color: var(--warning, #8a4b00); border-color: transparent; }
  .tag.mut { color: var(--muted-foreground, #6b7280); }
  .tag.bad { background: var(--destructive-surface, #fdecea); color: var(--destructive, #b42318); border-color: transparent; }
  .tabs { display: flex; gap: 6px; flex-wrap: wrap; margin: 0 0 10px; }
  button.tab { font: inherit; font-size: 12px; padding: 6px 12px; border-radius: 8px; border: 1px solid var(--border, #d0d7de); background: var(--card, #fff); color: inherit; cursor: pointer; }
  button.tab.active { background: var(--primary, #1f6feb); color: var(--primary-foreground, #fff); border-color: transparent; }
  .filters { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 8px; margin-bottom: 10px; }
  input[type=search], select { font: inherit; font-size: 12px; padding: 6px 8px; border-radius: 7px; border: 1px solid var(--border, #d0d7de); background: var(--background, #fff); color: inherit; width: 100%; }
  .count { font-size: 12px; color: var(--muted-foreground, #6b7280); margin: 6px 0; }
  .tablewrap { overflow: auto; max-height: 560px; border: 1px solid var(--border, #d0d7de); border-radius: 8px; }
  .tablewrap table { min-width: 1650px; table-layout: fixed; }
  .tablewrap.files table { min-width: 1250px; table-layout: fixed; }
  #tweaks-table td:nth-child(1) { width: 44px; }
  #tweaks-table td:nth-child(2) { width: 210px; overflow-wrap: break-word; }
  #tweaks-table td:nth-child(3) { width: 190px; overflow-wrap: break-word; }
  #tweaks-table td:nth-child(4) { width: 150px; }
  #tweaks-table td:nth-child(5) { width: 80px; }
  #tweaks-table td:nth-child(6) { width: 360px; min-width: 0; max-width: none; }
  #tweaks-table td:nth-child(7) { width: 190px; overflow-wrap: break-word; }
  #tweaks-table td:nth-child(8) { width: 86px; }
  #tweaks-table td:nth-child(9) { width: 112px; }
  #tweaks-table td:nth-child(10) { width: 190px; overflow-wrap: break-word; }
  #files-table td:nth-child(2) { width: 210px; overflow-wrap: break-word; }
  #files-table td:nth-child(5) { width: 170px; }
  #files-table td:nth-child(9) { width: 230px; }
  #files-table td:nth-child(10) { width: 260px; }
  #files-table td:nth-child(4) { width: 130px; }
  .section { margin-bottom: 16px; }
  .note { font-size: 12px; color: var(--muted-foreground, #6b7280); }
  .findings li { margin-bottom: 4px; }
  .view { display: none; }
  .view.active { display: block; }
  .stack { display: flex; height: 14px; border-radius: 4px; overflow: hidden; background: var(--secondary, #eef1f4); }
  .stack > span { display: block; height: 100%; }
  .mini { margin-top: 12px; }
  details ul { margin: 6px 0 0; padding-left: 18px; }
  details li { margin-bottom: 3px; }
</style>
</head>
<body>
<div id="app">
  <div class="section">
    <h1>Mineaeronatics deliberate-config audit</h1>
    <div class="sub" id="subtitle"></div>
  </div>

  <div class="grid kpis" id="kpis"></div>

  <div class="grid charts">
    <div class="card">
      <h3>Audited settings by file (top 18)</h3>
      <div class="barchart" id="chart-files"></div>
      <div class="legend" id="legend-theme"></div>
    </div>
    <div class="card">
      <h3>Why &amp; verification mix</h3>
      <div id="mix"></div>
    </div>
  </div>

  <div class="tabs" id="tabs">
    <button class="tab active" data-view="tweaks">Settings (audited rows)</button>
    <button class="tab" data-view="files">All shipped files</button>
    <button class="tab" data-view="attention">Needs review / findings</button>
    <button class="tab" data-view="method">Method &amp; limits</button>
  </div>

  <div class="view active" id="view-tweaks">
    <div class="card">
      <div class="filters">
        <input type="search" id="q" placeholder="Search file, key, default, pack value, why, source…">
        <select id="f-theme"><option value="">All themes</option></select>
        <select id="f-file"><option value="">All files</option></select>
        <select id="f-change"><option value="">All change types</option></select>
        <select id="f-conf"><option value="">All confidence</option></select>
        <select id="f-ver"><option value="">All verification</option></select>
      </div>
      <div class="count" id="tweaks-count"></div>
      <div class="tablewrap">
        <table id="tweaks-table">
          <thead><tr>
            <th>#</th><th>File</th><th>Setting</th><th>Default → Pack</th><th>Change</th>
            <th>Why</th><th>Why source</th><th>Conf.</th><th>Verif.</th><th>Related / notice</th>
          </tr></thead>
          <tbody></tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="view" id="view-files">
    <div class="card">
      <div class="filters">
        <input type="search" id="qf" placeholder="Search files, owner, reason, notes…">
        <select id="ff-theme"><option value="">All themes</option></select>
        <select id="ff-tuned"><option value="">All</option><option value="yes">With value changes</option><option value="no">Zero value changes</option></select>
      </div>
      <div class="count" id="files-count"></div>
      <div class="tablewrap files">
        <table id="files-table">
          <thead><tr>
            <th>#</th><th>File</th><th>Ships</th><th>Theme</th><th>Owner (pinned)</th>
            <th>Keys / audited</th><th>Kind</th><th>Verification</th><th>Why shipped</th><th>Notes</th>
          </tr></thead>
          <tbody></tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="view" id="view-attention">
    <div class="card">
      <h2>Settings needing review</h2>
      <p class="note">Filtered slices: inferred or no recorded rationale, unverified/stale defaults, and non-tuned change types (disabled/preset/added/no-op). Use the Settings tab to search further.</p>
      <div id="attention"></div>
    </div>
    <div class="card" style="margin-top:12px">
      <h2>Seam findings</h2>
      <ul class="findings" id="findings"></ul>
    </div>
  </div>

  <div class="view" id="view-method">
    <div class="card" id="method">
      <h2>Method &amp; limits</h2>
      <p><strong>Scope:</strong> every tracked config reference at HEAD: <code>overrides/config/**</code> (excluding
      <code>overrides/config/openloader/**</code>, copied datapack content), <code>overrides/kubejs/config/web_server.json</code>,
      <code>defaultconfigs/*.toml</code>, <code>side-overrides/client/config/**</code>, <code>side-overrides/client/options.txt</code>.</p>
      <p><strong>Defaults:</strong> in-file NeoForge <code># Default:</code> comments, pinned JAR bytecode/resources/source,
      exact upstream source for the pinned version, <code>mineaero-core</code> source, or boot-generated configs only for
      unstaged files. Prior 2026-12-14/16 audits were pointers only; values were re-checked at HEAD.</p>
      <p><strong>Validation:</strong> build script checks scope coverage, duplicates, <code>tuned_count</code> consistency,
      every key exists and matches <code>pack_value</code> in the shipped file, and re-runs the TOML default-comment diff.
      Result: <span id="m-errors"></span> errors, <span id="m-warnings"></span> warnings.</p>
      <div id="m-warning-details"></div>
      <p><strong>Limits:</strong> static config audit only (no JVM boot). JSON5/YAML/store formats without comment defaults rely on
      pinned source/JAR inspection; where a default could not be proven it is marked <code>unknown</code>/<code>unverified</code>.
      Balance and performance effects are not re-tested here.</p>
      <p><strong>Out of scope:</strong> copied datapack/content overrides (<code>overrides/openloader/**</code>,
      <code>overrides/config/openloader/**</code>) change recipes/loot/worldgen/particle data, not config settings; provenance is in
      <code>licenses/OVERRIDE-NOTICES.md</code>.</p>
      <p><strong>Files:</strong> <code>config-tweaks.csv</code> (one row per setting), <code>config-files.csv</code> (one row per
      shipped file), <code>data.json</code> (full dataset incl. validation report), <code>README.md</code> (markdown tables),
      <code>build_audit.py</code> (merge + validator + generator), <code>evidence/</code> (seam JSON fragments + evidence notes).</p>
    </div>
  </div>
</div>

<script id="audit-data" type="application/json">__DATA__</script>
<script>
(function() {
  const data = JSON.parse(document.getElementById('audit-data').textContent);
  const meta = data.meta, files = data.files, tweaks = data.tweaks;

  function el(tag, opts, children) {
    const node = document.createElement(tag);
    if (opts) {
      if (opts.className) node.className = opts.className;
      if (opts.text != null) node.textContent = String(opts.text);
      if (opts.title) node.title = String(opts.title);
      if (opts.style) Object.assign(node.style, opts.style);
      if (opts.attrs) for (const k of Object.keys(opts.attrs)) node.setAttribute(k, opts.attrs[k]);
    }
    for (const child of (children || [])) {
      if (child == null) continue;
      node.appendChild(typeof child === 'string' ? document.createTextNode(child) : child);
    }
    return node;
  }
  function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
  function replace(node, children) { clear(node); for (const c of children) { if (c == null) continue; node.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); } }
  function tag(text, cls) { return el('span', {className: 'tag ' + cls, text}); }
  function fillSelect(id, values) {
    const sel = document.getElementById(id);
    for (const v of values) sel.appendChild(el('option', {text: v, attrs: {value: v}}));
  }

  const themeClass = {};
  const themeColors = ['t1','t2','t3','t4','t5'];
  meta.themes.forEach((t, i) => { themeClass[t] = themeColors[i % themeColors.length]; });

  replace(document.getElementById('subtitle'), [
    'Snapshot ', el('code', {text: meta.head.slice(0,12)}), ' · ' + meta.head_subject + ' · generated ' + meta.generated +
    (meta.scope_dirty ? ' · SCOPED CONFIG DIFFERS FROM SNAPSHOT COMMIT' : ' · config read from snapshot commit') +
    ' · validation: ' + meta.validation.errors.length + ' errors / ' + meta.validation.warnings.length + ' warnings'
  ]);

  const c = meta.counts;
  function kpi(num, lbl, hint) {
    return el('div', {className: 'card kpi'}, [
      el('div', {className: 'num', text: num}),
      el('div', {className: 'lbl', text: lbl}),
      el('div', {className: 'hint', text: hint})
    ]);
  }
  replace(document.getElementById('kpis'), [
    kpi(c.files, 'shipped config files', c.files_with_changes + ' with real changes · ' + c.files_zero_tweaks + ' zero-deviation · ' + c.files_noop_only + ' no-op only'),
    kpi(c.tweak_rows, 'audited settings', 'one row per changed/preset key'),
    kpi(c.documented, 'documented why', c.inferred + ' inferred · ' + c.no_rationale + ' none recorded'),
    kpi(c.stale_or_unverified, 'unverified / stale', 'default not confirmed from pinned source')
  ]);

  // chart by file (top 18)
  const byFile = {};
  for (const t of tweaks) byFile[t.file] = (byFile[t.file] || 0) + 1;
  const fileRows = Object.entries(byFile).sort((a,b) => b[1]-a[1]).slice(0,18);
  const maxN = Math.max(1, ...fileRows.map(r => r[1]));
  const fileTheme = {};
  for (const f of files) fileTheme[f.file] = f.theme;
  replace(document.getElementById('chart-files'), fileRows.map(([file, n]) => {
    const th = fileTheme[file] || '';
    const bar = el('div', {className: 'bar ' + (themeClass[th] || 't1'), style: {width: (n / maxN * 100).toFixed(1) + '%'}});
    return el('div', {className: 'barrow', title: th + ' · ' + file}, [
      el('div', {className: 'name', text: file.replace('overrides/config/','').replace('side-overrides/client/','client/')}),
      el('div', {className: 'track'}, [bar]),
      el('div', {className: 'n', text: n})
    ]);
  }));
  replace(document.getElementById('legend-theme'), meta.themes.map(th => {
    const idx = themeColors.indexOf(themeClass[th]) + 1;
    const sw = el('span', {className: 'swatch'});
    sw.style.background = 'var(--chart-' + idx + ', #888)';
    return el('span', {}, [sw, th]);
  }));

  // mix: confidence & verification
  const conf = {documented:0, inferred:0, none:0};
  const ver = {};
  for (const t of tweaks) {
    conf[t.confidence] = (conf[t.confidence] || 0) + 1;
    ver[t.verification] = (ver[t.verification] || 0) + 1;
  }
  const total = tweaks.length || 1;
  const verEntries = Object.entries(ver).sort((a,b) => b[1]-a[1]);
  const confStack = el('div', {className: 'stack'}, [
    el('span', {title: 'documented ' + conf.documented, style: {width: (conf.documented/total*100) + '%', background: 'var(--chart-3,#59a14f)'}}),
    el('span', {title: 'inferred ' + conf.inferred, style: {width: (conf.inferred/total*100) + '%', background: 'var(--chart-2,#f28e2b)'}}),
    el('span', {title: 'none ' + conf.none, style: {width: (conf.none/total*100) + '%', background: 'var(--chart-4,#e15759)'}})
  ]);
  const mixNodes = [
    el('div', {style: {fontSize: '12px', marginBottom: '4px'}, text: 'Confidence'}),
    confStack,
    el('div', {className: 'legend'}, [
      el('span', {text: 'documented ' + conf.documented}),
      el('span', {text: 'inferred ' + conf.inferred}),
      el('span', {text: 'none recorded ' + conf.none})
    ]),
    el('div', {style: {fontSize: '12px', margin: '12px 0 6px'}, text: 'Verification of default'})
  ];
  for (const [k, n] of verEntries) {
    mixNodes.push(el('div', {className: 'barrow', style: {gridTemplateColumns: '150px 1fr 36px'}}, [
      el('div', {className: 'name', text: k}),
      el('div', {className: 'track'}, [el('div', {className: 'bar', style: {width: (n/total*100).toFixed(1) + '%'}})]),
      el('div', {className: 'n', text: n})
    ]));
  }
  replace(document.getElementById('mix'), mixNodes);

  // tabs
  document.querySelectorAll('button.tab').forEach(btn => btn.addEventListener('click', () => {
    document.querySelectorAll('button.tab').forEach(b => b.classList.toggle('active', b === btn));
    document.querySelectorAll('.view').forEach(v => v.classList.toggle('active', v.id === 'view-' + btn.dataset.view));
  }));

  fillSelect('f-theme', meta.themes);
  fillSelect('f-file', [...new Set(tweaks.map(t => t.file))].sort());
  fillSelect('f-change', [...new Set(tweaks.map(t => t.change_type))].sort());
  fillSelect('f-conf', [...new Set(tweaks.map(t => t.confidence))].sort());
  fillSelect('f-ver', [...new Set(tweaks.map(t => t.verification))].sort());
  fillSelect('ff-theme', meta.themes);

  const confTag = v => tag(v, v === 'documented' ? 'ok' : v === 'inferred' ? 'warn' : 'bad');
  const verTag = v => tag(v, ['jar-verified','source-verified','comment-verified','boot-verified'].includes(v) ? 'ok' : v === 'stale' ? 'bad' : 'warn');
  const changeTag = v => tag(v, v === 'tuned' ? 'ok' : v === 'no-op' ? 'mut' : 'warn');

  function tweakRow(t) {
    const rel = [t.related, t.notice].filter(Boolean).join(' · ');
    return el('tr', {}, [
      el('td', {className: 'mono', text: t.id}),
      el('td', {className: 'mono key', title: t.owner_mod, text: t.file}),
      el('td', {className: 'mono key', text: t.key}),
      el('td', {className: 'val'}, [
        el('span', {className: 'mono', text: t.default}),
        ' → ',
        el('strong', {className: 'mono', text: t.pack_value})
      ]),
      el('td', {}, [changeTag(t.change_type)]),
      el('td', {className: 'why', text: t.why}),
      el('td', {className: 'key', text: t.why_source}),
      el('td', {}, [confTag(t.confidence)]),
      el('td', {}, [verTag(t.verification)]),
      el('td', {className: 'key', text: rel})
    ]);
  }

  function renderTweaks() {
    const q = document.getElementById('q').value.toLowerCase();
    const ft = document.getElementById('f-theme').value;
    const ff = document.getElementById('f-file').value;
    const fc = document.getElementById('f-change').value;
    const fcf = document.getElementById('f-conf').value;
    const fv = document.getElementById('f-ver').value;
    const rows = tweaks.filter(t =>
      (!ft || t.theme === ft) && (!ff || t.file === ff) && (!fc || t.change_type === fc) &&
      (!fcf || t.confidence === fcf) && (!fv || t.verification === fv) &&
      (!q || [t.id,t.file,t.owner_mod,t.key,t.default,t.pack_value,t.change_type,t.why,t.why_source,t.related,t.notice].join(' ').toLowerCase().includes(q))
    );
    document.getElementById('tweaks-count').textContent = rows.length + ' of ' + tweaks.length + ' audited settings';
    const body = document.querySelector('#tweaks-table tbody');
    replace(body, rows.length ? rows.map(tweakRow) : [el('tr', {}, [el('td', {attrs: {colspan: '10'}, className: 'note', text: 'No rows match.'})])]);
  }
  ['q','f-theme','f-file','f-change','f-conf','f-ver'].forEach(id => {
    const node = document.getElementById(id);
    node.addEventListener('input', renderTweaks);
    node.addEventListener('change', renderTweaks);
  });
  renderTweaks();

  function fileRow(f) {
    return el('tr', {}, [
      el('td', {className: 'mono', text: f.id}),
      el('td', {className: 'mono key', text: f.file}),
      el('td', {text: f.side}),
      el('td', {text: f.theme}),
      el('td', {}, [
        f.owner_mod,
        el('br'),
        el('span', {className: 'note mono', text: f.owner_id + ' ' + (f.owner_version || '')})
      ]),
      el('td', {className: 'mono', text: f.key_count + ' / ' + f.tuned_count}),
      el('td', {className: 'mono', text: f.format + ' · ' + f.file_kind}),
      el('td', {text: f.verification}),
      el('td', {className: 'why', text: f.shipped_reason}),
      el('td', {className: 'why', text: f.notes || ''})
    ]);
  }
  function renderFiles() {
    const q = document.getElementById('qf').value.toLowerCase();
    const ft = document.getElementById('ff-theme').value;
    const tuned = document.getElementById('ff-tuned').value;
    const rows = files.filter(f =>
      (!ft || f.theme === ft) &&
      (!tuned || (tuned === 'yes' ? (f.tuned_count | 0) > 0 : (f.tuned_count | 0) === 0)) &&
      (!q || [f.id,f.file,f.owner_mod,f.owner_id,f.owner_version,f.shipped_reason,f.notes,f.verification,f.related].join(' ').toLowerCase().includes(q))
    );
    document.getElementById('files-count').textContent = rows.length + ' of ' + files.length + ' shipped config files';
    const body = document.querySelector('#files-table tbody');
    replace(body, rows.length ? rows.map(fileRow) : [el('tr', {}, [el('td', {attrs: {colspan: '10'}, className: 'note', text: 'No files match.'})])]);
  }
  ['qf','ff-theme','ff-tuned'].forEach(id => {
    const node = document.getElementById(id);
    node.addEventListener('input', renderFiles);
    node.addEventListener('change', renderFiles);
  });
  renderFiles();

  // attention view
  function miniTable(title, rows) {
    const wrap = el('div', {className: 'tablewrap mini', style: {maxHeight: '320px'}});
    const table = el('table');
    const thead = el('thead', {}, [el('tr', {}, ['#','File','Setting','Default → Pack','Change','Why','Source','Conf.','Verif.'].map(h => el('th', {text: h})))]);
    const tbody = el('tbody', {}, rows.length ? rows.map(t => el('tr', {}, [
      el('td', {className: 'mono', text: t.id}),
      el('td', {className: 'mono key', text: t.file}),
      el('td', {className: 'mono key', text: t.key}),
      el('td', {}, [el('span', {className: 'mono', text: t.default}), ' → ', el('strong', {className: 'mono', text: t.pack_value})]),
      el('td', {}, [changeTag(t.change_type)]),
      el('td', {className: 'why', text: t.why}),
      el('td', {className: 'key', text: t.why_source}),
      el('td', {}, [confTag(t.confidence)]),
      el('td', {}, [verTag(t.verification)])
    ])) : [el('tr', {}, [el('td', {attrs: {colspan: '9'}, className: 'note', text: 'None.'})])]);
    table.appendChild(thead); table.appendChild(tbody); wrap.appendChild(table);
    return [el('h3', {className: 'mini', text: title + ' (' + rows.length + ')'}), wrap];
  }
  const inferred = tweaks.filter(t => t.confidence !== 'documented');
  const unverified = tweaks.filter(t => t.verification === 'unverified' || t.verification === 'stale');
  const preset = tweaks.filter(t => t.change_type !== 'tuned');
  replace(document.getElementById('attention'), [
    ...miniTable('Inferred or no recorded rationale', inferred),
    ...miniTable('Unverified or stale defaults', unverified),
    ...miniTable('Preset / non-tuned change types', preset)
  ]);
  replace(document.getElementById('findings'), (data.findings || []).length
    ? data.findings.map(f => el('li', {text: f}))
    : [el('li', {className: 'note', text: 'No seam findings reported.'})]);

  document.getElementById('m-errors').textContent = String(meta.validation.errors.length);
  document.getElementById('m-warnings').textContent = String(meta.validation.warnings.length);
  if (meta.validation.warnings.length) {
    const details = el('details', {}, [
      el('summary', {text: 'Validation warnings'}),
      el('ul', {}, meta.validation.warnings.map(w => el('li', {text: w})))
    ]);
    document.getElementById('m-warning-details').appendChild(details);
  }
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    sys.exit(main())
