"""Report read-only drift from the reviewed Pakku lock and external-pin policy."""
import argparse
import json
import runpy
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SOURCE = TOOLS.parent / 'pakku/full-source'
AUDIT = runpy.run_path(str(TOOLS / 'audit-versions.py'))


def inventory(source):
    try:
        manifest = json.loads((source / 'pakku.json').read_text())
        lock = json.loads((source / 'pakku-lock.json').read_text())
        policy = json.loads((source / 'export-pins.json').read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f'invalid Pakku audit inputs in {source}') from exc
    rows = []
    sides = {'CLIENT', 'SERVER', 'BOTH'}
    locked_slugs = set()
    for project in lock['projects']:
        file, = project['files']
        if file['type'] != 'modrinth':
            raise ValueError(f"unsupported native audit source: {file['type']}")
        slug = project['slug']['modrinth']
        side = project['side']
        url = file.get('url')
        if not isinstance(url, str) or not url.startswith('https://') or '%' in url:
            raise ValueError(f'invalid percent-encoded Modrinth URL for {slug}: {url!r}')
        if slug in locked_slugs or side not in sides:
            raise ValueError(f'invalid or duplicate locked project: {slug} ({side})')
        locked_slugs.add(slug)
        loader = 'iris' if project['type'] == 'SHADER' else 'neoforge'
        rows.append(dict(filename=file['file_name'], name=slug, project=file['parent_id'], pinned=file['id'],
                         loader=loader))
    manifest_sides = {slug: project['side'] for slug, project in manifest['projects'].items()}
    # Pakku applies project config over the locked provider defaults on export.
    if manifest_sides.keys() != locked_slugs:
        raise ValueError('Pakku manifest and lock disagree on project membership')
    if invalid := {slug for slug, side in manifest_sides.items() if side not in sides}:
        raise ValueError(f'invalid configured sides for: {", ".join(sorted(invalid))}')
    for pin in policy['external_refs']:
        rows.append(dict(filename=pin['path'], name=pin['path'], status='not-modrinth'))
    for path in policy['embedded']:
        rows.append(dict(filename=path, name=path, status='not-modrinth'))
    return sorted(rows, key=lambda row: row['filename'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=SOURCE, help='override the reviewed source directory')
    parser.add_argument('--inventory', action='store_true', help='offline, list all pins without looking up drift')
    args = parser.parse_args()
    rows = inventory(args.source)
    if args.inventory:
        print(json.dumps(rows, indent=2))
        return 0
    # One blocking request per project; fetch in parallel, keep rows in order.
    cache = {}

    def lookup(row):
        try:
            return AUDIT['fetch'](row['project'], 30, cache), None
        except (urllib.error.URLError, OSError, ValueError) as exc:
            return None, exc

    targets = [row for row in rows if 'project' in row]
    with ThreadPoolExecutor(max_workers=8) as pool:
        fetched = list(pool.map(lookup, targets))
    for row, (versions, error) in zip(targets, fetched):
        if error is not None:
            row.update(status='error', detail=str(error))
            continue
        latest = AUDIT['newest_for_target'](versions, loader=row['loader'])
        if latest is None:
            row['status'] = 'no-target-version'
        else:
            row.update(status='current' if latest['id'] == row['pinned'] else 'behind',
                       latest=latest['version_number'], latest_id=latest['id'])
    result = AUDIT['report'](rows)
    return 2 if any(row['status'] == 'error' for row in rows) else result


if __name__ == '__main__':
    raise SystemExit(main())
