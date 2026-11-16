#!/usr/bin/env python3
"""Install the pinned experimental server core into a new empty directory.

Requires Java 21, Python 3, and network access. Does not accept Minecraft's EULA.
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
INSTALLER = 'https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.266/neoforge-21.1.266-installer.jar'
INSTALLER_SHA256 = '4f312ec39ff935c661f4053ef398056a8f946057b04be1c1eebf0518a18b2ba2'


def fetch(url, path, algorithm, digest):
    h = hashlib.new(algorithm)
    with urllib.request.urlopen(url, timeout=120) as response, path.open('wb') as out:
        while chunk := response.read(1024 * 1024):
            h.update(chunk)
            out.write(chunk)
    if h.hexdigest() != digest:
        path.unlink()
        raise ValueError(f'Checksum mismatch for {url}')


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: JAVA_HOME=/path/to/java21 python3 install.py NEW_EMPTY_DIRECTORY')
    target = pathlib.Path(sys.argv[1]).resolve()
    if target.exists() and any(target.iterdir()):
        raise SystemExit('Refusing to write into a nonempty directory')
    target.mkdir(parents=True, exist_ok=True)
    import os
    java_home = os.environ.get('JAVA_HOME')
    if not java_home:
        raise SystemExit('Set JAVA_HOME to a Java 21 installation')
    java = pathlib.Path(java_home) / 'bin' / ('java.exe' if os.name == 'nt' else 'java')
    version = subprocess.run([str(java), '-version'], capture_output=True, text=True, check=True).stderr
    if 'version "21.' not in version:
        raise SystemExit(f'Expected Java 21, found: {version}')
    lock = json.loads((HERE / 'mods.lock.json').read_text())
    mods = target / 'mods'
    mods.mkdir()
    for mod in lock['files']:
        print('Downloading', mod['filename'], flush=True)
        fetch(mod['url'], mods / mod['filename'], 'sha512', mod['sha512'])
    installer = target / 'neoforge-installer.jar'
    print('Downloading NeoForge installer', flush=True)
    fetch(INSTALLER, installer, 'sha256', INSTALLER_SHA256)
    subprocess.run([str(java), '-jar', str(installer), '--installServer', str(target)], check=True)
    print('Installed. Review Minecraft EULA yourself before starting the server.')


if __name__ == '__main__':
    main()
