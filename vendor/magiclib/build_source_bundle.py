#!/usr/bin/env python3
"""Build the MagicLib corresponding-source bundle for the repacked embedded JAR.

Downloads the immutable upstream source archive at commit
e3415015670294479745f7ae9cc319ba4ddefe2a, verifies its SHA-256, and writes a
deterministic ZIP containing the upstream source tree, the local repack recipe
and metadata files, and the LGPL/MIT license texts. The resulting archive is the
corresponding source for mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar.
"""

import argparse
import hashlib
import io
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
COMMIT = "e3415015670294479745f7ae9cc319ba4ddefe2a"
ARCHIVE_URL = (
    "https://github.com/Hendrix-Shen/MagicLib/archive/"
    f"{COMMIT}.tar.gz"
)
ARCHIVE_SHA256 = "4405ab75645e0713c32372ed8a0524c74e97725aac3b50772a097475d817b5c9"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new corresponding-source ZIP path")
    parser.add_argument("--archive", type=Path, help="already-downloaded upstream archive")
    args = parser.parse_args()
    if args.output.exists():
        print(f"refusing to overwrite {args.output}", file=sys.stderr)
        return 1
    if args.archive:
        archive = args.archive.read_bytes()
    else:
        request = urllib.request.Request(ARCHIVE_URL, headers={"User-Agent": "mineaeronatics-magiclib-source/1.0"})
        with urllib.request.urlopen(request, timeout=120) as response:
            archive = response.read()
    if hashlib.sha256(archive).hexdigest() != ARCHIVE_SHA256:
        print("upstream source archive hash mismatch", file=sys.stderr)
        return 1
    entries = []
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.isfile():
                continue
            relative = member.name.split("/", 1)[1]
            entries.append((f"upstream/{relative}", tar.extractfile(member).read()))
    local = [
        ("local/repack.py", (HERE / "repack.py").read_bytes()),
        ("local/build_source_bundle.py", (HERE / "build_source_bundle.py").read_bytes()),
        ("local/README.md", (HERE / "README.md").read_bytes()),
        ("local/metadata/META-INF/MANIFEST.MF", (HERE / "metadata/META-INF/MANIFEST.MF").read_bytes()),
        ("local/metadata/META-INF/mods.toml", (HERE / "metadata/META-INF/mods.toml").read_bytes()),
        ("local/metadata/META-INF/neoforge.mods.toml", (HERE / "metadata/META-INF/neoforge.mods.toml").read_bytes()),
        ("licenses/MagicLib-LGPL-3.0.txt", (ROOT / "licenses/MagicLib-LGPL-3.0.txt").read_bytes()),
        ("licenses/MixinExtras-MIT.txt", (ROOT / "licenses/MixinExtras-MIT.txt").read_bytes()),
        ("licenses/MagicLib-CORRESPONDING-SOURCE.md", (ROOT / "licenses/MagicLib-CORRESPONDING-SOURCE.md").read_bytes()),
    ]
    manifest = (
        "MagicLib 0.8.882 (MC 1.21.1 NeoForge) corresponding source\n"
        f"Upstream source: https://github.com/Hendrix-Shen/MagicLib/tree/{COMMIT}\n"
        f"Upstream archive: {ARCHIVE_URL}\n"
        f"Upstream archive SHA-256: {ARCHIVE_SHA256}\n"
        "Pinned publisher JAR (Modrinth t8Km6ejk): "
        "ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3\n"
        "Local repack output JAR SHA-256: "
        "c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002\n"
        "Local modification: remove magiclib-malilib-extra.mixins.json, "
        "top/hendrixshen/magiclib/entrypoint/malilib/ and its MagicLibNeoForge.class; "
        "replace META-INF/MANIFEST.MF, META-INF/mods.toml and META-INF/neoforge.mods.toml "
        "as tracked under local/metadata/.\n"
    ).encode()
    entries.extend([("SOURCE-MANIFEST.txt", manifest)])
    with zipfile.ZipFile(args.output, "w", compression=zipfile.ZIP_DEFLATED) as out:
        for name, data in entries:
            info = zipfile.ZipInfo(name, date_time=(1980, 2, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            info.create_system = 3
            out.writestr(info, data)
    result = args.output.read_bytes()
    print(f"source bundle {len(result)} bytes entries {len(entries)} sha256 {hashlib.sha256(result).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
