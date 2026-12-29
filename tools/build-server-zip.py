#!/usr/bin/env python3
"""Build a bootable dedicated-server archive from the pack's server reference list.

Produces a ZIP that a fresh directory can extract and boot: NeoForge installed in place, the
client-side mods filtered out, the pack's configs and side overrides applied, and a start
script. Unlike the server `.mrpack` this is not a reference list; it contains the resolved
server mods, so it is a distribution artifact and is subject to the release gate.

The NeoForge installer is verified against a pinned SHA-256 before it is executed. Nothing is
started and the Minecraft EULA is not accepted here.
"""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath
from typing import NoReturn
from urllib.parse import quote, unquote

NEOFORGE_VERSION = "21.1.269"
INSTALLER_URL = (
    f"https://maven.neoforged.net/releases/net/neoforged/neoforge/"
    f"{NEOFORGE_VERSION}/neoforge-{NEOFORGE_VERSION}-installer.jar"
)
INSTALLER_SHA256 = "055acc0e97ab089923f47359a3d1395e11a5e571fe152ace0af1f27745d3696c"

# Paths the installer produces that must not be shipped: regenerated on the target, or local
# state. `libraries/` is deliberately kept so the archive boots without a second network step;
# it holds the patched server jar and the loader's classpath.
EXCLUDED_PREFIXES = ("cache/", "logs/", "crash-reports/", "world/", "backups/")
GENERATED_FILES = (
    "server.properties",
    "user_jvm_args.txt",
    "start.sh",
    "start.bat",
)
GENERATED_FILES_FOLDED = {name.casefold() for name in GENERATED_FILES}
EXCLUDED_FILES = {
    "eula.txt",
    "banned-ips.json",
    "banned-players.json",
    "ops.json",
    "whitelist.json",
    "usercache.json",
    "usernamecache.json",
}

SERVER_PROPERTIES = """# Minecraft server properties.
# Pack: Mineaeronatics. Edit freely; this file is a starting point, not a pinned artifact.
allow-flight=true
enforce-secure-profile=true
enable-command-block=false
difficulty=normal
gamemode=survival
level-name=world
level-type=minecraft\\:normal
max-players=15
max-tick-time=180000
motd=Mineaeronatics
online-mode=true
player-idle-timeout=0
prevent-proxy-connections=false
pvp=true
server-ip=
server-port=25565
simulation-distance=6
spawn-protection=16
sync-chunk-writes=true
view-distance=8
white-list=true
"""

START_SH = """#!/usr/bin/env sh
# Start the Mineaeronatics dedicated server.
# Reads JVM arguments from user_jvm_args.txt; edit that file to set memory.
# Accepting the Minecraft EULA is your responsibility: review https://aka.ms/MinecraftEULA
# and set eula=true in eula.txt before the first start.
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/{version}/unix_args.txt "$@"
"""

START_BAT = """@echo off
rem Start the Mineaeronatics dedicated server.
rem Edit user_jvm_args.txt to set memory. Accept the Minecraft EULA yourself before starting.
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/{version}/win_args.txt %*
pause
"""

USER_JVM_ARGS = """# JVM arguments for the dedicated server.
# A modded server needs roughly 8 GB at ~650 mods (6 GB OOMs during datapack load, verified
# 2026-12-13); the pack targets 10-15 players on a small Create base.
# -Xms and -Xmx should match to avoid resize stalls.
-Xms8G
-Xmx8G
# Interim Java4Shell (CVE-2026-114938) mitigation for OpenJDK HotSpot.
-XX:-UseBASE64Intrinsics
# spark 1.10.124 reads its temp-dir switch only from this system property, not from
# config/spark/config.json; keep spark temp files in the OS temp directory.
-Dspark.useOsTmpDir=true
"""


def fail(message) -> NoReturn:
    raise ValueError(message)


def safe(name):
    p = PurePosixPath(name)
    if (
        not name
        or p.is_absolute()
        or any(x in ("", ".", "..") for x in name.split("/"))
        or "\\" in name
        or ":" in name
    ):
        fail(f"unsafe path: {name!r}")
    return name


def fetch(url, path, algorithm, digest):
    h = hashlib.new(algorithm)
    # Some CDNs (e.g. maven.ftb.dev) refuse the default Python-urllib User-Agent.
    request = urllib.request.Request(
        url, headers={"User-Agent": "Mineaeronatics server-zip builder"}
    )
    with urllib.request.urlopen(request, timeout=180) as response, path.open("wb") as out:
        while chunk := response.read(1024 * 1024):
            h.update(chunk)
            out.write(chunk)
    if h.hexdigest() != digest:
        path.unlink()
        fail(f"checksum mismatch for {url}")


def download_url(entry):
    # Pakku percent-encodes an already percent-encoded Modrinth CDN URL, and a few
    # filenames contain characters Modrinth encodes ('+', '[]'), so decode once,
    # then re-encode with the path characters a CDN filename legitimately uses.
    decoded = unquote(entry["downloads"][0])
    return quote(decoded, safe="/:@!$&'()*+,;=~[]")


def read_mrpack(path):
    """Return (index, override entries) for a built server archive."""
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            fail(f"duplicate entries in {path}")
        try:
            index = json.loads(archive.read("modrinth.index.json"))
        except (KeyError, ValueError) as exc:
            fail(f"invalid modrinth.index.json in {path}: {exc}")
        overrides = {}
        for name in names:
            if name.endswith("/") or name == "modrinth.index.json":
                continue
            if not name.startswith("overrides/"):
                fail(f"unexpected archive entry: {name}")
            overrides[name[len("overrides/") :]] = archive.read(name)
    return index, overrides


def write_overrides(staged, overrides):
    """Write pack overrides, refusing to clobber installer or downloaded files."""
    for name, data in overrides.items():
        safe(name)
        if name.casefold() in GENERATED_FILES_FOLDED:
            fail(f"override would overwrite generated file: {name}")
        target = staged / name
        if target.exists():
            fail(f"override would overwrite existing file: {name}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def build(args):
    source = args.source.resolve()
    output = args.output.resolve()
    if not source.is_file():
        fail(f"server archive not found: {source}")
    index, overrides = read_mrpack(source)
    if index.get("dependencies", {}).get("neoforge") != NEOFORGE_VERSION:
        fail(
            f"archive targets NeoForge {index.get('dependencies', {}).get('neoforge')!r}, "
            f"this builder installs {NEOFORGE_VERSION}"
        )
    server_files = [entry for entry in index["files"] if entry["env"]["server"] != "unsupported"]
    if not server_files:
        fail("archive contains no server-side mods")

    java = Path(args.java)
    version = subprocess.run([str(java), "-version"], capture_output=True, text=True, check=False)
    if 'version "21.' not in version.stderr:
        fail(f"expected Java 21, found: {version.stderr.strip()[:80]}")

    with tempfile.TemporaryDirectory(prefix="minea-server-") as temp:
        temp = Path(temp)
        staged = temp / "server"
        staged.mkdir()
        cache = temp / "cache"
        cache.mkdir()

        installer = temp / "neoforge-installer.jar"
        fetch(INSTALLER_URL, installer, "sha256", INSTALLER_SHA256)
        subprocess.run(
            [str(java), "-jar", str(installer), "--installServer", str(staged)],
            check=True,
            capture_output=True,
        )

        # Downloads are independent and IO-bound; fetch in parallel, move in order.
        jobs = []
        for entry in server_files:
            name = safe(entry["path"])
            target = staged / name
            if target.exists():
                fail(f"mod already provided by the installer: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            cached = cache / name.replace("/", "_")
            jobs.append((entry, name, target, cached))

        def download(job):
            entry, _, _, cached = job
            fetch(download_url(entry), cached, "sha512", entry["hashes"]["sha512"])
            return job

        with ThreadPoolExecutor(max_workers=8) as pool:
            for entry, name, target, cached in pool.map(download, jobs):
                if cached.stat().st_size != entry["fileSize"]:
                    fail(f"size mismatch for {name}")
                try:
                    shutil.move(str(cached), str(target))
                except OSError as exc:
                    fail(f"could not stage {name}: {exc}")

        write_overrides(staged, overrides)

        (staged / "server.properties").write_text(SERVER_PROPERTIES)
        (staged / "user_jvm_args.txt").write_text(USER_JVM_ARGS)
        (staged / "start.sh").write_text(START_SH.format(version=NEOFORGE_VERSION))
        (staged / "start.bat").write_text(START_BAT.format(version=NEOFORGE_VERSION))
        (staged / "start.sh").chmod(0o755)

        entries = []
        for path in sorted(staged.rglob("*")):
            if path.is_symlink():
                fail(f"symlink not allowed: {path}")
            if not path.is_file():
                continue
            name = path.relative_to(staged).as_posix()
            if name in EXCLUDED_FILES:
                continue
            if any(name.startswith(prefix) for prefix in EXCLUDED_PREFIXES):
                continue
            if name == f"neoforge-{NEOFORGE_VERSION}-installer.jar":
                continue
            entries.append((name, path))

        if not any(name.startswith("libraries/net/neoforged/neoforge/") for name, _ in entries):
            fail("installer did not produce NeoForge launch libraries")

        output.parent.mkdir(parents=True, exist_ok=True)
        tmp = temp / "server.zip"
        with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, path in entries:
                info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                executable = name.endswith(".sh")
                info.external_attr = (0o100755 if executable else 0o100644) << 16
                archive.writestr(info, path.read_bytes())
        shutil.copyfile(tmp, output)
        mods = sum(1 for name, _ in entries if name.startswith("mods/") and name.endswith(".jar"))
        print(
            f"{output}: {mods} server mods, {len(entries)} entries, "
            f"{output.stat().st_size / 1e6:.1f} MB"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        type=Path,
        required=True,
        help="projected server.mrpack from tools/build-pakku.sh",
    )
    parser.add_argument("--output", type=Path, required=True, help="output .zip path")
    parser.add_argument(
        "--java",
        default="/usr/lib/jvm/java-21-openjdk-amd64/bin/java",
        help="Java 21 binary used to run the NeoForge installer",
    )
    args = parser.parse_args()
    try:
        build(args)
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.CalledProcessError,
        zipfile.BadZipFile,
    ) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
