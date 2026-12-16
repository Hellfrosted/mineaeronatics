#!/usr/bin/env python3
"""Read-only semantic comparison of client/server Modrinth MRPACK archives."""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

SIDES = ('client', 'server')


def fail(message):
    raise ValueError(message)


def digest(data):
    return hashlib.sha512(data).hexdigest()


def load_archive(path):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            fail(f'duplicate ZIP entries in {path}')
        if 'modrinth.index.json' not in names:
            fail(f'missing modrinth.index.json in {path}')
        try:
            index = json.loads(archive.read('modrinth.index.json'))
        except (KeyError, json.JSONDecodeError) as exc:
            raise ValueError(f'invalid modrinth.index.json in {path}: {exc}') from exc
        if not isinstance(index, dict):
            fail(f'invalid modrinth.index.json in {path}: expected a JSON object')
        entries = index.get('files', [])
        if not isinstance(entries, list):
            fail(f'invalid modrinth.index.json in {path}: files must be a list')
        refs = {}
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get('path'), str):
                fail(f'invalid reference entry in {path}: {entry!r}')
            name = entry['path']
            folded = name.casefold()
            if folded in (key.casefold() for key in refs):
                fail(f'duplicate reference path in {path}: {name}')
            hashes = entry.get('hashes', {})
            downloads = entry.get('downloads', [])
            env = entry.get('env', {})
            if (not isinstance(hashes, dict) or not isinstance(downloads, list)
                    or not isinstance(env, dict)):
                fail(f'invalid reference entry in {path}: {entry!r}')
            refs[name] = {
                'sha512': hashes.get('sha512'),
                'sha1': hashes.get('sha1'),
                'fileSize': entry.get('fileSize'),
                'downloads': downloads,
                'env': env,
            }
        overrides = {}
        for name in names:
            if name == 'modrinth.index.json':
                continue
            if not name.startswith('overrides/'):
                fail(f'unexpected archive entry in {path}: {name}')
            if name.endswith('/'):
                continue
            relative = name[len('overrides/'):]
            folded = relative.casefold()
            if folded in (key.casefold() for key in overrides):
                fail(f'duplicate override path in {path}: {relative}')
            overrides[relative] = digest(archive.read(name))
        return {'index': index, 'refs': refs, 'overrides': overrides}

def compare(reference, candidate, reference_paths=None):
    differences = []
    for side in SIDES:
        expected = load_archive(reference / f'{side}.mrpack')
        actual = load_archive(candidate / f'{side}.mrpack')
        e_refs, a_refs = expected['refs'], actual['refs']
        if reference_paths is not None:
            e_refs = {name: value for name, value in e_refs.items() if name in reference_paths}
        for path in sorted(e_refs.keys() | a_refs.keys()):
            if path not in e_refs:
                differences.append(f'{side} ref EXTRA {path}')
            elif path not in a_refs:
                differences.append(f'{side} ref MISSING {path}')
            else:
                for key in ('sha512', 'sha1', 'fileSize', 'downloads', 'env'):
                    if e_refs[path][key] != a_refs[path][key]:
                        differences.append(f'{side} ref {key} {path}: {e_refs[path][key]!r} != {a_refs[path][key]!r}')
        e_over, a_over = expected['overrides'], actual['overrides']
        for path in sorted(e_over.keys() | a_over.keys()):
            if path not in e_over:
                differences.append(f'{side} override EXTRA {path} sha512={a_over[path]}')
            elif path not in a_over:
                differences.append(f'{side} override MISSING {path}')
            elif e_over[path] != a_over[path]:
                differences.append(f'{side} override SHA-512 {path}: {e_over[path]} != {a_over[path]}')
        for key in ('formatVersion', 'game', 'dependencies'):
            if expected['index'].get(key) != actual['index'].get(key):
                differences.append(f'{side} index {key}: {expected["index"].get(key)!r} != {actual["index"].get(key)!r}')
    return differences


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference', type=Path, help='directory containing client.mrpack and server.mrpack')
    parser.add_argument('candidate', type=Path, help='directory containing client.mrpack and server.mrpack')
    parser.add_argument('--reference-path', action='append', help='limit reference to these installed paths; candidate extras still fail')
    args = parser.parse_args(argv)
    try:
        differences = compare(args.reference, args.candidate, args.reference_path)
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile, json.JSONDecodeError) as exc:
        print(f'Comparison failed: {exc}', file=sys.stderr)
        return 2
    if differences:
        print('\n'.join(differences))
        print(f'\n{len(differences)} semantic difference(s)')
        return 1
    scope = 'Selected reference paths' if args.reference_path else 'Full archives'
    print(f'{scope}: client/server references, hashes, sizes, URLs, sides, game/loader metadata and override bytes match.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
