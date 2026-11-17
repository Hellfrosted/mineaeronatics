#!/usr/bin/env python3
"""Check the committed packwiz index without downloading third-party files."""
import hashlib
import sys
import tomllib
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1] / "pack"
errors = []


def read_toml(path):
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{path}: {exc}")
        return {}


def check_hash(path, algorithm, expected):
    try:
        actual = hashlib.new(algorithm, path.read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f"{path}: {algorithm} mismatch")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(f"{path}: cannot check hash: {exc}")


pack = read_toml(ROOT / "pack.toml")
index_info = pack.get("index", {})
if index_info.get("file") != "index.toml":
    errors.append("pack.toml: expected index.toml")
check_hash(ROOT / "index.toml", index_info.get("hash-format", ""), index_info.get("hash"))
index = read_toml(ROOT / "index.toml")
seen = set()
for entry in index.get("files", []):
    name = entry.get("file", "")
    relative = PurePosixPath(name)
    if not name or relative.is_absolute() or ".." in relative.parts or name in seen:
        errors.append(f"index.toml: unsafe or duplicate path {name!r}")
        continue
    seen.add(name)
    path = ROOT / name
    if not path.resolve().is_relative_to(ROOT.resolve()):
        errors.append(f"index.toml: path escapes pack: {name}")
        continue
    check_hash(path, entry.get("hash-format", index.get("hash-format", "")), entry.get("hash"))
    if entry.get("metafile"):
        mod = read_toml(path)
        if mod.get("update", {}).get("modrinth", {}).get("mod-id") == "u6dRKJwZ":
            errors.append(f"{name}: actual JEI is excluded; use EMI and the TMRV compatibility layer")
        if mod.get("side") not in ("client", "server", "both"):
            errors.append(f"{name}: specify client, server, or both side")
        download = mod.get("download", {})
        if not download.get("hash") or not download.get("hash-format"):
            errors.append(f"{name}: missing artifact hash")
for directory in ("mods", "resourcepacks", "shaderpacks", "datapacks"):
    for path in (ROOT / directory).rglob("*.pw.toml"):
        if path.relative_to(ROOT).as_posix() not in seen:
            errors.append(f"{path}: metadata is not indexed")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"Pack index OK: {len(seen)} files; artifact downloads and runtime compatibility not checked")
