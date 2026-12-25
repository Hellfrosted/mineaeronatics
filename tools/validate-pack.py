"""Validate tracked export pins and override checksums before a build or a test run."""

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import TypeGuard

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "pakku/full-source"

SIDES = {"CLIENT", "SERVER", "BOTH"}
SHA256 = re.compile(r"^[0-9a-f]{64}$")
SHA1 = re.compile(r"^[0-9a-f]{40}$")
SHA512 = re.compile(r"^[0-9a-f]{128}$")
ARTIFACT_URL = re.compile(r"https://[^/\s]+/\S+")


def safe_path(path: object, prefix: str) -> TypeGuard[str]:
    return (
        isinstance(path, str)
        and path.startswith(prefix)
        and not any(part in ("", ".", "..") for part in path.split("/"))
        and not any(char in path for char in "\\:\x00")
    )


def safe_override_path(path):
    return (
        isinstance(path, str)
        and bool(path)
        and not path.startswith("/")
        and not any(part in ("", ".", "..") for part in path.split("/"))
        and not any(char in path for char in "\\:\x00")
    )


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def pin_errors(policy):
    if (
        not isinstance(policy, dict)
        or not isinstance(policy.get("external_refs"), list)
        or not isinstance(policy.get("embedded"), dict)
    ):
        return ["export-pins.json requires an external_refs list and an embedded object"]

    errors = []
    paths = set()
    for pin in policy["external_refs"]:
        if not isinstance(pin, dict):
            errors.append(f"external pin must be an object: {pin!r}")
            continue
        path = pin.get("path")
        if not safe_path(path, "mods/") or path.casefold() in paths:
            errors.append(f"bad or duplicate external pin path: {path!r}")
        else:
            paths.add(path.casefold())
        side = pin.get("side")
        if not isinstance(side, str) or side not in SIDES:
            errors.append(f"bad side on {path}: {side!r}")
        hashes = pin.get("hashes")
        for name, pattern in (("sha1", SHA1), ("sha512", SHA512)):
            if not isinstance(hashes, dict) or not matches(pattern, hashes.get(name)):
                errors.append(f"bad {name} on {path}")
        size = pin.get("fileSize")
        if type(size) is not int or size <= 0:
            errors.append(f"bad fileSize on {path}")
        downloads = pin.get("downloads")
        if (
            not isinstance(downloads, list)
            or len(downloads) != 1
            or not matches(ARTIFACT_URL, downloads[0])
        ):
            errors.append(f"bad downloads on {path}: expected one HTTPS artifact URL")
    split = policy.get("modrinth_split", [])
    if not isinstance(split, list):
        errors.append("modrinth_split must be a list of external pin paths")
        split = []
    external = {
        pin.get("path"): pin.get("path")
        for pin in policy["external_refs"]
        if isinstance(pin, dict) and isinstance(pin.get("path"), str)
    }
    split_paths = [path for path in split if isinstance(path, str)]
    for path in split:
        if not isinstance(path, str):
            errors.append(f"bad modrinth_split entry: {path!r}")
        elif path not in external:
            errors.append(f"modrinth_split entry is not an external pin: {path}")
    if len({path.casefold() for path in split_paths}) != len(split_paths):
        errors.append("modrinth_split has duplicate paths")
    channel_lists = {}
    for key in ("modrinth_overrides", "modrinth_override_removals"):
        entries = policy.get(key, [])
        if not isinstance(entries, list):
            errors.append(f"{key} must be a list of override paths")
            entries = []
        seen = set()
        for path in entries:
            if not safe_override_path(path):
                errors.append(f"bad {key} entry: {path!r}")
            elif path.split("/", 1)[0].casefold() == "mods":
                errors.append(f"{key} entry may not target mods/: {path}")
            elif path.casefold() in seen:
                errors.append(f"{key} has duplicate paths: {path}")
            else:
                seen.add(path.casefold())
        channel_lists[key] = seen
    overlap = channel_lists["modrinth_overrides"] & channel_lists["modrinth_override_removals"]
    if overlap:
        errors.append(f"modrinth_overrides and modrinth_override_removals overlap: {min(overlap)}")
    for path, digest in policy["embedded"].items():
        if not safe_path(path, "mods/") or path.casefold() in paths:
            errors.append(f"bad or duplicate embedded pin path: {path!r}")
        else:
            paths.add(path.casefold())
        if not matches(SHA512, digest):
            errors.append(f"bad sha512 on {path}")

    return errors


def tracked_modrinth_errors(policy, modrinth_dir):
    if not modrinth_dir.is_dir():
        tracked = []
    else:
        tracked = _tracked_files(modrinth_dir)
    declared = policy.get("modrinth_overrides", [])
    declared_paths = declared if isinstance(declared, list) else []
    errors = []
    tracked_set = set(tracked)
    for path in declared_paths:
        if isinstance(path, str) and path not in tracked_set:
            errors.append(
                f"modrinth_overrides entry missing tracked file: modrinth-overrides/{path}"
            )
    declared_set = {path for path in declared_paths if isinstance(path, str)}
    for path in tracked:
        if path not in declared_set:
            errors.append(
                "tracked modrinth override missing from export-pins modrinth_overrides: "
                f"modrinth-overrides/{path}"
            )
    return errors


def tracked_override_target(path):
    """Map a tracked reference path to its private checksum destination."""
    for prefix, target in (
        (
            "modrinth-overrides/",
            ".pakku/modrinth-overrides/",
        ),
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
    ):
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


def _tracked_files(base):
    if not base.is_dir():
        return []
    return sorted(path.relative_to(base).as_posix() for path in base.rglob("*") if path.is_file())


def _matches_reviewed_digest(path, digest):
    data = path.read_bytes()
    # The checkout may store the reference as LF while the reviewed private
    # mirror uses CRLF, or vice versa; only try the normalized forms when the
    # exact byte hash differs (binary files can legitimately contain CRLF bytes).
    if hashlib.sha256(data).hexdigest() == digest:
        return True
    lf = data.replace(b"\r\n", b"\n")
    if hashlib.sha256(lf).hexdigest() == digest:
        return True
    return hashlib.sha256(lf.replace(b"\n", b"\r\n")).hexdigest() == digest


def checksum_errors(
    checksum_text, defaults_dir, overrides_dir=None, side_dir=None, modrinth_dir=None
):
    if overrides_dir is None:
        overrides_dir = ROOT / "overrides"
    if side_dir is None:
        side_dir = ROOT / "side-overrides"
    if modrinth_dir is None:
        modrinth_dir = ROOT / "modrinth-overrides"
    errors = []
    checksums = {}
    for line in checksum_text.splitlines():
        if not line:
            continue
        digest, sep, path = line.partition("  ")
        if not sep or not SHA256.fullmatch(digest):
            errors.append(f"bad checksum line: {line[:80]!r}")
            continue
        if not safe_path(path, ".pakku/") or ".." in path or path.casefold() in checksums:
            errors.append(f"bad or duplicate checksum path: {path!r}")
            continue
        checksums[path.casefold()] = (path, digest)

    if not defaults_dir.is_dir():
        errors.append(f"tracked defaultconfigs directory missing: {defaults_dir}")
    else:
        for default in sorted(defaults_dir.iterdir()):
            if not default.is_file() or default.name == "README.md":
                continue
            path = f".pakku/overrides/defaultconfigs/{default.name}"
            recorded = checksums.get(path.casefold())
            if not recorded or recorded[0] != path:
                errors.append(f"shared defaultconfig missing from overrides.sha256: {path}")
                continue
            if not _matches_reviewed_digest(default, recorded[1]):
                errors.append(f"tracked defaultconfig differs from reviewed hash: {default.name}")

    defaults_prefix = ".pakku/overrides/defaultconfigs/"
    for key, (path, _digest) in checksums.items():
        if not key.startswith(defaults_prefix):
            continue
        relative = path[len(defaults_prefix) :]
        if not (defaults_dir / relative).is_file() or relative == "README.md":
            errors.append(f"checksum defaultconfig missing tracked reference: {relative}")

    modrinth_prefix = ".pakku/modrinth-overrides/"
    for key, (path, _digest) in checksums.items():
        if path.startswith(modrinth_prefix):
            relative = path[len(modrinth_prefix) :]
            if not (modrinth_dir / relative).is_file():
                errors.append(f"checksum modrinth override missing tracked reference: {relative}")

    tracked = []
    for relative in _tracked_files(overrides_dir):
        tracked.append((f"overrides/{relative}", overrides_dir / relative))
    for side in ("client", "server"):
        side_base = side_dir / side
        for relative in _tracked_files(side_base):
            tracked.append((f"side-overrides/{side}/{relative}", side_base / relative))
    for relative in _tracked_files(modrinth_dir):
        tracked.append((f"modrinth-overrides/{relative}", modrinth_dir / relative))
    for label, file_path in tracked:
        mapped = tracked_override_target(label)
        if mapped is None:
            errors.append(f"tracked override has no private destination: {label}")
            continue
        recorded = checksums.get(mapped.casefold())
        if not recorded or recorded[0] != mapped:
            errors.append(f"tracked override missing from overrides.sha256: {label}")
            continue
        if not _matches_reviewed_digest(file_path, recorded[1]):
            errors.append(f"tracked override differs from reviewed hash: {label}")
    return errors


def validate(
    source=SOURCE,
    defaults_dir=ROOT / "defaultconfigs",
    overrides_dir=ROOT / "overrides",
    side_dir=ROOT / "side-overrides",
    modrinth_dir=ROOT / "modrinth-overrides",
):
    """Return errors in the export policy and reviewed override inventory."""
    try:
        policy = json.loads((source / "export-pins.json").read_text())
        checksum_text = (source / "overrides.sha256").read_text()
        return (
            pin_errors(policy)
            + tracked_modrinth_errors(policy, modrinth_dir)
            + checksum_errors(checksum_text, defaults_dir, overrides_dir, side_dir, modrinth_dir)
        )
    except (OSError, ValueError) as exc:
        return [f"unreadable validation input for {source}: {exc}"]


def main():
    errors = validate()
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"{len(errors)} configuration error(s)", file=sys.stderr)
        return 1
    print("export pins and override checksums valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
