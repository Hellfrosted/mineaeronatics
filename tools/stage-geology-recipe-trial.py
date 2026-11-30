#!/usr/bin/env python3
"""Stage a private lowercase-path recipe experiment from the exact Geology JAR."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

SHA512 = (
    'daed3c9215bbaee9b44db4c23b9edc689cc96232eb7bab003a47c0d4ac1f761406f'
    '68f1d131eed2da1283c7d59eae9b97b2b500b8adc77d0e59fbd90615c030c'
)
RECIPE = re.compile(r'data/create_geology/recipe/(?:[a-z0-9_-]+/)*[a-z0-9_.-]+\.json')


def recipe_aliases(jar: ZipFile) -> dict[str, bytes]:
    names = jar.namelist()
    aliases = {}
    for source in sorted(names):
        target = source.lower()
        if source == target or not RECIPE.fullmatch(target):
            continue
        if target in names or target in aliases:
            raise ValueError(f'lowercase path collision: {source} -> {target}')
        data = jar.read(source)
        if not isinstance(json.loads(data), dict):
            raise ValueError(f'expected recipe object: {source}')
        aliases[target] = data
    return aliases


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jar', type=Path)
    parser.add_argument('new_dir', type=Path, help='new pack directory under scratch config/openloader/packs or world/datapacks')
    args = parser.parse_args()
    try:
        with args.jar.open('rb') as stream:
            if hashlib.file_digest(stream, 'sha512').hexdigest() != SHA512:
                raise ValueError('expected the SHA-512 of Create: Geology 6.0.2 (fEowlQGd)')
            stream.seek(0)
            with ZipFile(stream) as jar:
                aliases = recipe_aliases(jar)
        if len(aliases) != 75:
            raise ValueError(f'expected 75 recipe aliases, found {len(aliases)}')
        args.new_dir.mkdir()
        (args.new_dir / 'pack.mcmeta').write_text(json.dumps({'pack': {
            'pack_format': 48, 'description': 'Private Geology lowercase recipe path trial',
        }}) + '\n', encoding='utf-8')
        for name, data in aliases.items():
            path = args.new_dir / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    except (OSError, ValueError, BadZipFile) as exc:
        print(f'Geology recipe trial: {exc}', file=sys.stderr)
        return 1
    print(f'Staged {len(aliases)} recipe aliases in {args.new_dir}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
