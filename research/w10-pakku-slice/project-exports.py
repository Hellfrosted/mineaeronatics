"""Project a native Pakku MRPACK and its sibling export-pins.json into two MRPACKs."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

SIDES = ('client', 'server')


def add(entries, name, value):
    if any(part in ('', '.', '..') for part in name.split('/')) or '\\' in name:
        raise ValueError(f'unsafe destination: {name}')
    if name.casefold() in entries:
        raise ValueError(f'duplicate destination: {name}')
    entries[name.casefold()] = (name, value)


def project(source, native, output):
    try:
        pins = json.loads((source / 'export-pins.json').read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f'invalid export-pins.json in {source}') from exc
    with zipfile.ZipFile(native) as archive:
        names = [name for name in archive.namelist() if not name.endswith('/')]
        if len(set(names)) != len(names):
            raise ValueError('duplicate native ZIP entries')
        try:
            index = json.loads(archive.read('modrinth.index.json'))
        except (ValueError, KeyError) as exc:
            raise ValueError(f'invalid Modrinth index in {native}') from exc
        overlays = [(name, archive.read(name)) for name in names if name != 'modrinth.index.json']
    refs = [(ref, tuple(side for side in SIDES if ref['env'][side] == 'required'))
            for ref in index['files']]
    for ref in index['files']:
        if set(ref['env'].values()) - {'required', 'unsupported'}:
            raise ValueError(f'unsupported native env: {ref}')
    for pin in pins['external_refs']:
        ref = dict(pin)
        side = ref.pop('side')
        membership = {'CLIENT': ('client',), 'SERVER': ('server',), 'BOTH': SIDES}[side]
        if (not ref['path'].startswith('mods/') or ref['fileSize'] <= 0
                or len(ref['downloads']) != 1 or not ref['downloads'][0].startswith('https://')
                or not re.fullmatch('[0-9a-f]{128}', ref['hashes']['sha512'])
                or not re.fullmatch('[0-9a-f]{40}', ref['hashes']['sha1'])):
            raise ValueError(f'invalid external pin: {ref}')
        refs.append((ref, membership))
    results = {}
    for side in SIDES:
        files, entries = [], {}
        for ref, membership in refs:
            if side in membership:
                add(entries, ref['path'], None)
                files.append(dict(ref, env={s: 'required' if s == side else 'unsupported' for s in SIDES}))
        embedded = {}
        for name, data in overlays:
            prefix, _, dest = name.partition('/')
            if prefix not in ('overrides', 'client-overrides', 'server-overrides'):
                raise ValueError(f'unknown native archive entry: {name}')
            if prefix in ('overrides', f'{side}-overrides'):
                add(entries, dest, data)
                if dest.lower().endswith('.jar'):
                    embedded[dest] = hashlib.sha512(data).hexdigest()
        if embedded != pins['embedded']:
            raise ValueError(f'{side}: embedded JAR paths or hashes differ from approved pins')
        results[side] = (dict(index, files=sorted(files, key=lambda f: f['path'])), entries)
    output.mkdir()
    for side, (manifest, entries) in results.items():
        with zipfile.ZipFile(output / f'{side}.mrpack', 'w') as archive:
            archive.writestr(zipfile.ZipInfo('modrinth.index.json'), json.dumps(manifest, sort_keys=True))
            for name, data in sorted(entries.values()):
                if data is not None:
                    archive.writestr(zipfile.ZipInfo(f'overrides/{name}'), data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('source', 'native', 'output'):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    project(args.source, args.native, args.output)
