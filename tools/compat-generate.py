#!/usr/bin/env python3
"""Generate local compatibility datapack from exact, locally obtained mod jars.

Output contains transformed upstream data and must not be redistributed without
verifying permission and license obligations. This script contains no mod data.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

SOURCES = {
    'ores': ('aether_ores-1.0.0-neoforge-1.21.1.jar', 'e8b4f553c3dc418c586436ff0ea2a317fc1d9f590f67b8cd2c049352b9feaf94eca47add5212256a6bca4d1d818b354b159843cb94573b269fdc2393815df2cf'),
    'connected': ('create_connected-1.3.3-mc1.21.1.jar', '485675693980a266611669857fa9cd348e2a29140b87bf0a8ab3e13c3591422cceaa36b7a2eb90084d35ec1868c8eec9f924383bb4dada2dddcb72e9f09361b0'),
}
ORE_NAMES = ('coal', 'copper', 'diamond', 'emerald', 'gold', 'iron', 'lapis', 'redstone')
ORE_PREFIX = 'data/aether_ores/recipe/crushing/holystone_'
LOOT_PREFIX = 'data/create_connected/loot_table/blocks/'
LOOT_REGEX = re.compile(r'^data/create_connected/loot_table/blocks/dye_depot_[a-z_]+_fan_dyeing_catalyst\.json$')


def verified_archive(path, expected):
    digest = hashlib.sha512()
    with path.open('rb') as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ValueError(f'unexpected jar hash: {path.name}; update requires review')
    archive = zipfile.ZipFile(path)
    if len(archive.namelist()) != len(set(archive.namelist())):
        archive.close()
        raise ValueError(f'duplicate zip members: {path.name}')
    return archive


def transform_recipe(data):
    recipe = json.loads(data)
    if recipe.get('type') != 'create:crushing' or 'processingTime' not in recipe or 'processing_time' in recipe:
        raise ValueError('unexpected crushing recipe schema')
    results = recipe.get('results')
    if not isinstance(results, list) or not results:
        raise ValueError('missing crushing results')
    for result in results:
        if 'item' not in result or 'id' in result:
            raise ValueError('unexpected crushing result schema')
        result['id'] = result.pop('item')
    recipe['processing_time'] = recipe.pop('processingTime')
    return recipe


def transform_loot(name, data):
    loot = json.loads(data)
    if loot.get('type') != 'minecraft:block' or 'neoforge:conditions' in loot:
        raise ValueError(f'unexpected loot schema: {name}')
    item = 'create_connected:' + Path(name).stem
    entries = [entry for pool in loot.get('pools', []) for entry in pool.get('entries', [])]
    if len(entries) != 1 or entries[0].get('name') != item or entries[0].get('type') != 'minecraft:item':
        raise ValueError(f'unexpected loot item: {name}')
    loot['neoforge:conditions'] = [{'type': 'neoforge:item_exists', 'item': item}]
    return loot


def generate(mods, output):
    if output.exists():
        raise FileExistsError(f'output already exists: {output}')
    if not output.parent.is_dir():
        raise FileNotFoundError(f'output directory missing: {output.parent}')
    members = {'pack.mcmeta': {'pack': {'pack_format': 48, 'description': 'Local compatibility fixes for pinned Mineaeronatics mods'}}}
    with verified_archive(mods / SOURCES['ores'][0], SOURCES['ores'][1]) as ore:
        for name in ORE_NAMES:
            path = ORE_PREFIX + name + '_ore.json'
            members[path] = transform_recipe(ore.read(path))
    with verified_archive(mods / SOURCES['connected'][0], SOURCES['connected'][1]) as connected:
        paths = sorted(path for path in connected.namelist() if LOOT_REGEX.fullmatch(path))
        if len(paths) != 16:
            raise ValueError(f'expected 16 catalyst tables, found {len(paths)}')
        for path in paths:
            members[path] = transform_loot(path, connected.read(path))
    # Exclusive creation avoids overwriting user data. Delete partial output on failure.
    stream = output.open('xb')
    try:
        with stream:
            with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_DEFLATED) as target:
                for path, data in sorted(members.items()):
                    info = zipfile.ZipInfo(path, (1980, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o100644 << 16
                    target.writestr(info, (json.dumps(data, indent=2, ensure_ascii=False) + '\n').encode())
    except Exception:
        output.unlink(missing_ok=True)
        raise
    return len(members) - 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mods', required=True, type=Path, help='Directory containing the exact two original mod jars')
    parser.add_argument('--output', required=True, type=Path, help='New local datapack zip; never overwrites existing files')
    args = parser.parse_args()
    try:
        count = generate(args.mods, args.output)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        parser.exit(1, f'compat generation failed: {exc}\n')
    print(f'Generated {count} local data overrides: {args.output}')
    print('Contains adapted third-party data; do not redistribute without verifying rights.')


if __name__ == '__main__':
    main()
