"""Report read-only drift from the reviewed Pakku lock and external-pin policy."""
import argparse
import json
import runpy
import urllib.error
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SOURCE = TOOLS.parent / 'research/w10-pakku-slice/full-source'
AUDIT = runpy.run_path(str(TOOLS / 'audit-versions.py'))


def inventory(source):
    try:
        lock = json.loads((source / 'pakku-lock.json').read_text())
        policy = json.loads((source / 'export-pins.json').read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f'invalid Pakku audit inputs in {source}') from exc
    rows = []
    for project in lock['projects']:
        file, = project['files']
        if file['type'] != 'modrinth':
            raise ValueError(f"unsupported native audit source: {file['type']}")
        rows.append(dict(filename=file['file_name'], name=project['slug']['modrinth'],
                         project=file['parent_id'], pinned=file['id']))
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
    cache = {}
    for row in rows:
        if 'project' not in row:
            continue
        try:
            latest = AUDIT['newest_for_target'](AUDIT['fetch'](row['project'], 30, cache))
        except (urllib.error.URLError, OSError, ValueError) as exc:
            row.update(status='error', detail=str(exc))
            continue
        if latest is None:
            row['status'] = 'no-target-version'
        else:
            row.update(status='current' if latest['id'] == row['pinned'] else 'behind',
                       latest=latest['version_number'], latest_id=latest['id'])
    result = AUDIT['report'](rows, as_json=True)
    return 2 if any(row['status'] == 'error' for row in rows) else result


if __name__ == '__main__':
    raise SystemExit(main())
