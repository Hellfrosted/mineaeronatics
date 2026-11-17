#!/usr/bin/env python3
"""Make a pinned LOCAL-ONLY client test archive; never upload it to Modrinth."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import tempfile
import zipfile

# These identify one exact independently built client archive and tested fork.
INPUT_SHA256 = '08a7ec1f78ec6986c7be797bfa7daee551fb4cc97881a59a3de25b258fcababc'
OLD_PATH = 'mods/toomanyrecipeviewers-0.9.0+mc.21.1.jar'
OLD_SHA512 = 'd3f628928fd823dd65ffdfcf8097b5af873287616e85ce3bab7e777f6db5d5edbb792f509b8ac33e786191b5a53ea6fd8e72eab1ccaa738582ea45cdfccaa0b7'
OLD_URL = 'https://cdn.modrinth.com/data/yFypjcfd/versions/pEhG9g9P/toomanyrecipeviewers-0.9.0%2Bmc.21.1.jar'
NEW_PATH = 'mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar'
NEW_URL = 'https://edge.forgecdn.net/files/9600/357/toomanyrecipeviewers-0.9.4-mc.21.1.jar'
NEW_SHA1 = 'b0f5b0a8defeb63528f048c9071d1e8e628acdc0'
NEW_SHA512 = '09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab'
NEW_SIZE = 1843232


def safe(name):
    p = PurePosixPath(name)
    return bool(name and not p.is_absolute() and '\\' not in name and ':' not in name and all(x not in ('', '.', '..') for x in name.split('/')))


def transform(source, destination):
    source, destination = Path(source), Path(destination)
    if source.is_symlink() or not source.is_file():
        raise ValueError('input must be a regular non-symlink file')
    if destination.exists() or destination.is_symlink():
        raise FileExistsError('output already exists; refusing to overwrite')
    if not destination.parent.is_dir():
        raise ValueError('output directory must already exist')
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != INPUT_SHA256:
        raise ValueError('input archive does not match the pinned, reviewed client snapshot')
    content = {}
    with zipfile.ZipFile(source) as archive:
        for info in archive.infolist():
            name = info.filename
            if not safe(name) or name in content or info.is_dir():
                raise ValueError(f'unsafe, duplicate or directory archive member: {name!r}')
            if name != 'modrinth.index.json' and not name.startswith('overrides/'):
                raise ValueError(f'unexpected archive member: {name}')
            if name.lower().endswith('.jar'):
                raise ValueError(f'bundled JAR not allowed: {name}')
            content[name] = archive.read(info)
    manifest = json.loads(content['modrinth.index.json'])
    if manifest.get('formatVersion') != 1 or manifest.get('game') != 'minecraft' or manifest.get('dependencies') != {'minecraft': '1.21.1', 'neoforge': '21.1.266'}:
        raise ValueError('unexpected manifest format or dependencies')
    files = manifest['files']
    if not isinstance(files, list) or len({f['path'].casefold() for f in files}) != len(files):
        raise ValueError('duplicate or invalid manifest entries')
    old = [f for f in files if f.get('path') == OLD_PATH]
    if len(old) != 1 or old[0].get('hashes', {}).get('sha512') != OLD_SHA512 or old[0].get('downloads') != [OLD_URL] or old[0].get('env') != {'client': 'required', 'server': 'unsupported'}:
        raise ValueError('expected exact client-only TMRV 0.9.0 reference is absent or changed')
    if any(f['path'].casefold().startswith('mods/jei-') or (f['path'] != OLD_PATH and 'toomanyrecipeviewers' in f['path'].casefold()) for f in files):
        raise ValueError('unexpected JEI or duplicate TMRV reference')
    replacement = {'path': NEW_PATH, 'hashes': {'sha1': NEW_SHA1, 'sha512': NEW_SHA512},
                   'env': {'client': 'required', 'server': 'unsupported'}, 'downloads': [NEW_URL], 'fileSize': NEW_SIZE}
    manifest['files'] = sorted([f for f in files if f['path'] != OLD_PATH] + [replacement], key=lambda f: f['path'])
    manifest['versionId'] += '-local-tmrv094'
    manifest['summary'] = 'Local-only experimental test; not for Modrinth upload or publication'
    content['modrinth.index.json'] = (json.dumps(manifest, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode()
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=destination.parent, prefix='.tmrv-archive-', delete=False) as out:
            temporary = Path(out.name)
            with zipfile.ZipFile(out, 'w', compression=zipfile.ZIP_STORED) as archive:
                for name, data in sorted(content.items()):
                    info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    archive.writestr(info, data)
        os.link(temporary, destination)  # Atomic, no overwrite.
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return hashlib.sha256(destination.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    try:
        print(f'LOCAL-ONLY, NOT FOR MODRINTH UPLOAD: {args.output} sha256={transform(args.input, args.output)}')
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        parser.exit(1, f'Transformation failed: {exc}\n')


if __name__ == '__main__':
    main()
