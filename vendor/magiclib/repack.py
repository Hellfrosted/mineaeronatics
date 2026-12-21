#!/usr/bin/env python3
"""Reproduce the Mineaeronatics MagicLib 0.8.882 repack from the pinned publisher JAR.

Reads the publisher file (Modrinth version t8Km6ejk), removes the three
malilib-extra entries, replaces the three metadata entries with the tracked
files in metadata/, preserves every other entry byte-for-byte and verifies the
resulting archive hashes.
"""

import argparse
import hashlib
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_SHA512 = "ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3"
SOURCE_SIZE = 1752639
OUTPUT_SHA256 = "c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002"
OUTPUT_SHA512 = "a6fba0e6e71984e7a405155c9dcd5581b66af7c7e82590f3dfa26ecdccddb05f54d665a1184f2b65c3528dda1e89e3fb1395c09f9dc78e882c22004a091e841f"
OUTPUT_SIZE = 1730664
REMOVE = {
    "magiclib-malilib-extra.mixins.json",
    "top/hendrixshen/magiclib/entrypoint/malilib/",
    "top/hendrixshen/magiclib/entrypoint/malilib/MagicLibNeoForge.class",
}
REPLACE = {
    "META-INF/MANIFEST.MF": HERE / "metadata/META-INF/MANIFEST.MF",
    "META-INF/mods.toml": HERE / "metadata/META-INF/mods.toml",
    "META-INF/neoforge.mods.toml": HERE / "metadata/META-INF/neoforge.mods.toml",
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def sha512(data):
    return hashlib.sha512(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="pinned publisher MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar")
    parser.add_argument("output", type=Path, help="new repacked JAR path")
    args = parser.parse_args()
    source = args.source.read_bytes()
    if len(source) != SOURCE_SIZE or sha512(source) != SOURCE_SHA512:
        print("source JAR is not the pinned publisher t8Km6ejk file", file=sys.stderr)
        return 1
    if args.output.exists():
        print(f"refusing to overwrite {args.output}", file=sys.stderr)
        return 1
    with zipfile.ZipFile(args.source) as original, zipfile.ZipFile(args.output, "w") as out:
        names = set(original.namelist())
        missing = (set(REPLACE) | REMOVE) - names
        if missing:
            print(f"source JAR lacks expected entries: {sorted(missing)}", file=sys.stderr)
            return 1
        for info in original.infolist():
            if info.filename in REMOVE:
                continue
            data = REPLACE[info.filename].read_bytes() if info.filename in REPLACE else original.read(info.filename)
            entry = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            entry.compress_type = info.compress_type
            entry.external_attr = info.external_attr
            entry.create_system = info.create_system
            entry.flag_bits = info.flag_bits
            entry.extra = info.extra
            entry.comment = info.comment
            out.writestr(entry, data)
    result = args.output.read_bytes()
    if (
        len(result) != OUTPUT_SIZE
        or sha256(result) != OUTPUT_SHA256
        or sha512(result) != OUTPUT_SHA512
    ):
        print("repacked JAR does not match the pinned output hashes", file=sys.stderr)
        return 1
    print(f"repacked {len(result)} bytes sha256 {sha256(result)} sha512 {sha512(result)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
