#!/usr/bin/env python3
"""Reconstruct the build's private overrides witness from tracked repository files.

`tools/build-pakku.sh` expects a witness directory holding `.pakku/...` inputs
whose bytes match `pakku/full-source/overrides.sha256`. A clean clone has every
reviewed input tracked (overrides/, side-overrides/, defaultconfigs/,
modrinth-overrides/, licenses/ and the embedded JARs under vendor/). This script
maps each checksummed path to its tracked source, verifies the reviewed digest
(restoring the reviewed CRLF form where Git stores LF), and writes a new witness
directory with no untracked dependencies.

Usage:
    python3 pakku/stage-public-inputs.py NEW_WITNESS
    bash tools/build-pakku.sh NEW_WITNESS /path/to/pakku-1.5.0.jar NEW_PAIR
"""

import argparse
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKSUMS = Path("pakku/full-source/overrides.sha256")
LICENSE_PREFIX = ".pakku/overrides/mineaeronatics-licenses/"
MODS_PREFIX = ".pakku/overrides/mods/"
SHA256 = re.compile(r"^[0-9a-f]{64}$")

# Must stay in sync with tracked_override_target() in tools/validate-pack.py
# (tests/test_stage_public_inputs.py cross-checks the two functions).
OPENLOADER_PREFIXES = (
    (
        "overrides/openloader/minea-recipe-fixes/",
        ".pakku/overrides/config/openloader/packs/minea-recipe-fixes/",
    ),
    (
        "overrides/openloader/minea-geology-fixes/",
        ".pakku/overrides/config/openloader/packs/minea-geology-fixes/",
    ),
    (
        "overrides/openloader/minea-sable-fixes/",
        ".pakku/overrides/config/openloader/packs/minea-sable-fixes/",
    ),
    (
        "overrides/openloader/minea-tag-fixes/",
        ".pakku/overrides/config/openloader/packs/minea-tag-fixes/",
    ),
)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def tracked_override_target(path):
    """Map a tracked reference path to its witness destination."""
    if path.startswith("modrinth-overrides/"):
        return ".pakku/modrinth-overrides/" + path[len("modrinth-overrides/") :]
    for prefix, target in OPENLOADER_PREFIXES:
        if path.startswith(prefix):
            return target + path[len(prefix) :]
    if path.startswith("overrides/"):
        return ".pakku/overrides/" + path[len("overrides/") :]
    if path.startswith("side-overrides/client/"):
        return ".pakku/client-overrides/" + path[len("side-overrides/client/") :]
    if path.startswith("side-overrides/server/"):
        return ".pakku/server-overrides/" + path[len("side-overrides/server/") :]
    if path.startswith("defaultconfigs/"):
        return ".pakku/overrides/defaultconfigs/" + path[len("defaultconfigs/") :]
    return None


def parse_checksums(text):
    entries = {}
    seen = set()
    for line in text.splitlines():
        if not line:
            continue
        digest, separator, path = line.partition("  ")
        parts = path.split("/")
        if (
            not separator
            or not SHA256.fullmatch(digest)
            or not path.startswith(".pakku/")
            or any(part in ("", ".", "..") for part in parts)
            or any(char in path for char in "\\:\x00")
        ):
            raise ValueError(f"bad checksum line: {line[:80]!r}")
        if path.casefold() in seen:
            raise ValueError(f"duplicate checksum path: {path!r}")
        seen.add(path.casefold())
        entries[path] = digest
    return entries


def _tracked_files(base):
    if not base.is_dir():
        return []
    return sorted(path.relative_to(base).as_posix() for path in base.rglob("*") if path.is_file())


def _vendor_jar(root, name):
    vendor = root / "vendor"
    if "/" in name or not vendor.is_dir():
        return None
    matches = sorted(path for path in vendor.rglob(name) if path.is_file())
    if len(matches) > 1:
        listed = ", ".join(path.relative_to(root).as_posix() for path in matches)
        raise ValueError(f"ambiguous embedded JAR source for {MODS_PREFIX}{name}: {listed}")
    return matches[0] if matches else None


def source_map(root, checksums):
    """Return {witness path: tracked source path} for every reviewed input."""
    sources = {}

    def add(label, source):
        target = tracked_override_target(label)
        if target is None:
            raise ValueError(f"tracked override has no private destination: {label}")
        if target not in checksums:
            raise ValueError(f"tracked override missing from overrides.sha256: {label}")
        if target in sources:
            raise ValueError(f"duplicate tracked source for {target}: {label}")
        sources[target] = source

    for relative in _tracked_files(root / "overrides"):
        add("overrides/" + relative, root / "overrides" / relative)
    for side in ("client", "server"):
        base = root / "side-overrides" / side
        for relative in _tracked_files(base):
            add(f"side-overrides/{side}/{relative}", base / relative)
    for relative in _tracked_files(root / "modrinth-overrides"):
        add("modrinth-overrides/" + relative, root / "modrinth-overrides" / relative)
    defaults = root / "defaultconfigs"
    if defaults.is_dir():
        for path in sorted(defaults.iterdir()):
            if path.is_file() and path.name != "README.md":
                add("defaultconfigs/" + path.name, path)

    missing = []
    for target in checksums:
        if target in sources:
            continue
        if target.startswith(LICENSE_PREFIX):
            candidate = root / "licenses" / target[len(LICENSE_PREFIX) :]
            if candidate.is_file():
                sources[target] = candidate
                continue
        if target.startswith(MODS_PREFIX):
            name = target[len(MODS_PREFIX) :]
            candidate = _vendor_jar(root, name)
            if candidate is not None:
                sources[target] = candidate
                continue
        missing.append(target)
    if missing:
        lines = "\n".join(
            f"  {target} (expected a tracked reference, licenses/<name>, or vendor/*/<jar>)"
            for target in missing
        )
        raise ValueError(f"no tracked source for overrides.sha256 entries:\n{lines}")
    return sources


def reviewed_bytes(source, digest, target):
    """Return source bytes in the form matching the reviewed digest."""
    data = source.read_bytes()
    if sha256(data) == digest:
        return data, False
    lf = data.replace(b"\r\n", b"\n")
    for candidate in (lf, lf.replace(b"\n", b"\r\n")):
        if sha256(candidate) == digest:
            return candidate, True
    raise ValueError(
        f"tracked file {source} does not match reviewed checksum for {target} "
        "(exact, LF and CRLF forms all differ)"
    )


def stage(root, output):
    """Create a new witness directory at output from tracked files under root."""
    root = Path(root)
    output = Path(output)
    if output.exists() or output.is_symlink():
        raise ValueError(f"output already exists: {output}")
    checksums = parse_checksums((root / CHECKSUMS).read_text())
    sources = source_map(root, checksums)
    payload = {}
    normalized = 0
    for target, digest in checksums.items():
        data, changed = reviewed_bytes(sources[target], digest, target)
        payload[target] = data
        normalized += int(changed)
    output.mkdir()
    try:
        for target, data in payload.items():
            destination = output / target
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
    except OSError:
        shutil.rmtree(output, ignore_errors=True)
        raise
    return len(payload), normalized


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new witness directory to create")
    args = parser.parse_args(argv)
    try:
        count, normalized = stage(ROOT, args.output)
    except (OSError, ValueError) as exc:
        print(f"stage-public-inputs: {exc}", file=sys.stderr)
        return 1
    print(
        f"staged {count} reviewed inputs into {args.output} "
        f"({normalized} line endings restored)"
    )
    print(
        "next: bash tools/build-pakku.sh "
        f"{args.output} /path/to/pakku-1.5.0.jar NEW_OUTPUT"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
