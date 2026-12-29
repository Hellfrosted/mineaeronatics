"""Project a native Pakku MRPACK and its sibling export-pins.json into two MRPACKs."""

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

SIDES = ("client", "server")


def add(entries, name, value):
    if any(part in ("", ".", "..") for part in name.split("/")) or "\\" in name:
        raise ValueError(f"unsafe destination: {name}")
    if name.casefold() in entries:
        raise ValueError(f"duplicate destination: {name}")
    entries[name.casefold()] = (name, value)


def validate_pins(pins):
    if (
        not isinstance(pins, dict)
        or not isinstance(pins.get("external_refs"), list)
        or not isinstance(pins.get("embedded"), dict)
    ):
        raise ValueError("export-pins.json must contain external_refs and embedded objects")
    if any(not isinstance(pin, dict) for pin in pins["external_refs"]):
        raise ValueError("invalid external pin: non-object entry")
    for pin in pins["external_refs"]:
        if pin.get("side") not in ("CLIENT", "SERVER", "BOTH"):
            raise ValueError(f"invalid external pin: {pin!r}")
        path = pin.get("path")
        downloads = pin.get("downloads")
        hashes = pin.get("hashes")
        file_size = pin.get("fileSize")
        if (
            not isinstance(path, str)
            or not path.startswith("mods/")
            or not isinstance(file_size, int)
            or isinstance(file_size, bool)
            or file_size <= 0
            or not isinstance(downloads, list)
            or len(downloads) != 1
            or not isinstance(downloads[0], str)
            or not downloads[0].startswith("https://")
            or not isinstance(hashes, dict)
            or not isinstance(hashes.get("sha512"), str)
            or not re.fullmatch("[0-9a-f]{128}", hashes["sha512"])
            or not isinstance(hashes.get("sha1"), str)
            or not re.fullmatch("[0-9a-f]{40}", hashes["sha1"])
        ):
            raise ValueError(f"invalid external pin: {pin!r}")
    split = pins.get("modrinth_split", [])
    if not isinstance(split, list) or any(not isinstance(path, str) for path in split):
        raise ValueError("export-pins.json modrinth_split must be a list of paths")
    if len(set(split)) != len(split):
        raise ValueError("export-pins.json modrinth_split has duplicate paths")
    external_paths = {pin["path"] for pin in pins["external_refs"]}
    unknown = [path for path in split if path not in external_paths]
    if unknown:
        raise ValueError(f"modrinth_split entry is not an external pin: {unknown[0]!r}")
    channel_entries = {}
    for key in ("modrinth_overrides", "modrinth_override_removals"):
        entries = pins.get(key, [])
        if not isinstance(entries, list) or any(
            not isinstance(path, str)
            or not path
            or path.startswith("/")
            or any(part in ("", ".", "..") for part in path.split("/"))
            or any(char in path for char in "\\:\x00")
            for path in entries
        ):
            raise ValueError(f"export-pins.json {key} has an invalid override path")
        if any(path.split("/", 1)[0].casefold() == "mods" for path in entries):
            raise ValueError(f"export-pins.json {key} may not target mods/")
        if len({path.casefold() for path in entries}) != len(entries):
            raise ValueError(f"export-pins.json {key} has duplicate paths")
        channel_entries[key] = set(entries)
    if channel_entries["modrinth_overrides"] & channel_entries["modrinth_override_removals"]:
        raise ValueError(
            "export-pins.json modrinth_overrides and modrinth_override_removals overlap"
        )


def native_refs(index):
    if not isinstance(index, dict):
        raise ValueError("native Modrinth index must be a JSON object")
    files = index.get("files")
    if not isinstance(files, list):
        raise ValueError("native Modrinth index files must be a list")
    refs = []
    for ref in files:
        if not isinstance(ref, dict) or not isinstance(ref.get("path"), str):
            raise ValueError(f"invalid native ref: {ref!r}")
        env = ref.get("env")
        if (
            not isinstance(env, dict)
            or set(env) != set(SIDES)
            or set(env.values()) - {"required", "unsupported"}
        ):
            raise ValueError(f"unsupported native env: {ref!r}")
        refs.append((ref, tuple(side for side in SIDES if env[side] == "required")))
    return refs


def project(source, native, output, modrinth_target=False):
    try:
        pins = json.loads((source / "export-pins.json").read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f"invalid export-pins.json in {source}") from exc
    validate_pins(pins)
    split = set(pins.get("modrinth_split", [])) if modrinth_target else set()
    modrinth_entries = {}
    modrinth_removals = []
    if modrinth_target:
        for path in pins.get("modrinth_overrides", []):
            source_file = source / ".pakku" / "modrinth-overrides" / path
            try:
                modrinth_entries[path] = source_file.read_bytes()
            except OSError as exc:
                raise ValueError(f"missing modrinth override: {path}") from exc
        modrinth_removals = list(pins.get("modrinth_override_removals", []))
    try:
        with zipfile.ZipFile(native) as archive:
            names = [name for name in archive.namelist() if not name.endswith("/")]
            if len(set(names)) != len(names):
                raise ValueError("duplicate native ZIP entries")
            try:
                index = json.loads(archive.read("modrinth.index.json"))
            except (ValueError, KeyError, zipfile.BadZipFile) as exc:
                raise ValueError(f"invalid Modrinth index in {native}") from exc
            overlays = [
                (name, archive.read(name)) for name in names if name != "modrinth.index.json"
            ]
    except zipfile.BadZipFile as exc:
        raise ValueError(f"invalid native archive in {native}") from exc
    refs = native_refs(index)
    for pin in pins["external_refs"]:
        if pin["path"] in split:
            continue
        ref = dict(pin)
        side = ref.pop("side")
        membership = {"CLIENT": ("client",), "SERVER": ("server",), "BOTH": SIDES}[side]
        refs.append((ref, membership))
    results = {}
    for side in SIDES:
        files, entries = [], {}
        for ref, membership in refs:
            if side in membership:
                add(entries, ref["path"], None)
                files.append(
                    dict(ref, env={s: "required" if s == side else "unsupported" for s in SIDES})
                )
        embedded = {}
        for name, data in overlays:
            prefix, _, dest = name.partition("/")
            if prefix not in ("overrides", "client-overrides", "server-overrides"):
                raise ValueError(f"unknown native archive entry: {name}")
            if prefix in ("overrides", f"{side}-overrides"):
                add(entries, dest, data)
                if dest.lower().endswith(".jar"):
                    embedded[dest] = hashlib.sha512(data).hexdigest()
        if embedded != pins["embedded"]:
            raise ValueError(f"{side}: embedded JAR paths or hashes differ from approved pins")
        if modrinth_target:
            for path, data in modrinth_entries.items():
                entries[path.casefold()] = (path, data)
            for path in modrinth_removals:
                if entries.pop(path.casefold(), None) is None:
                    raise ValueError(f"modrinth override removal not found: {path}")
        results[side] = (dict(index, files=sorted(files, key=lambda f: str(f["path"]))), entries)
    output.mkdir()
    for side, (manifest, entries) in results.items():
        with zipfile.ZipFile(output / f"{side}.mrpack", "w") as archive:
            archive.writestr(
                zipfile.ZipInfo("modrinth.index.json"), json.dumps(manifest, sort_keys=True)
            )
            for name, data in sorted(entries.values()):
                if data is not None:
                    archive.writestr(zipfile.ZipInfo(f"overrides/{name}"), data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("source", "native", "output"):
        parser.add_argument(arg, type=Path)
    parser.add_argument(
        "--modrinth-target",
        action="store_true",
        help="omit export-pins.json modrinth_split external pins from the projected pair",
    )
    args = parser.parse_args()
    project(args.source, args.native, args.output, modrinth_target=args.modrinth_target)
