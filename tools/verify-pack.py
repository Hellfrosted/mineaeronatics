#!/usr/bin/env python3
"""Verify packwiz metadata and downloaded file hashes; does not prove compatibility."""
import hashlib
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'pack'

def digest(path, algorithm):
    return hashlib.new(algorithm, path.read_bytes()).hexdigest()

pack = tomllib.loads((root / 'pack.toml').read_text())
index_path = root / pack['index']['file']
errors = []
if digest(index_path, pack['index']['hash-format']) != pack['index']['hash']:
    errors.append('index hash mismatch')
index = tomllib.loads(index_path.read_text())
for entry in index['files']:
    path = root / entry['file']
    if not path.is_file() or digest(path, index['hash-format']) != entry['hash']:
        errors.append(f"index entry mismatch: {entry['file']}")
        continue
    if not entry.get('metafile'):
        continue
    mod = tomllib.loads(path.read_text())
    download = mod['download']
    if 'url' not in download:
        errors.append(f"manual or unsupported download: {entry['file']}")
        continue
    try:
        request = urllib.request.Request(download['url'], headers={'User-Agent': 'Mineaeronatics-pack-verifier/0.1'})
        h = hashlib.new(download['hash-format'])
        with urllib.request.urlopen(request, timeout=60) as response:
            while chunk := response.read(1024 * 1024):
                h.update(chunk)
        if h.hexdigest() != download['hash']:
            errors.append(f"download hash mismatch: {mod['name']}")
        else:
            print(f"OK {mod['name']}: {mod['filename']}")
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        errors.append(f"download failed: {mod['name']}: {exc}")
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f"Verified {len(index['files'])} indexed files. Runtime compatibility remains unverified.")
