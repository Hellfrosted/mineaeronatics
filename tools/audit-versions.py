#!/usr/bin/env python3
"""Report pinned pack mods that are behind their newest upstream release.

Offline by default in the sense that it never downloads mod artifacts; it only asks the
Modrinth API for each project's version list and compares ids. Exits non-zero when any
pinned mod is behind, so it can gate a scheduled run.

This reports drift. It does not decide whether a newer version is safe to adopt.
"""
import argparse
import json
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'pack' / 'mods'
API = 'https://api.modrinth.com/v2/project/{id}/version'
UA = {'User-Agent': 'Mineaeronatics-version-audit/1.0'}
GAME_VERSION = '1.21.1'
GAME_VERSION_FALLBACK = '1.21'
LOADERS = ('neoforge',)


def newest_for_target(versions, exact='1.21.1', fallback='1.21'):
    """Newest version that supports the pack's MC version and loader.

    An exact MC-version match is preferred over the ``fallback`` prefix, because several
    projects publish a ``1.21`` build alongside a ``1.21.1`` build and the ``1.21`` one is
    not necessarily newer. Within the preferred set the newest publication date wins;
    version strings are never compared, since pack mods use date and MC-prefixed schemes.
    """
    def matching(accepted):
        return [v for v in versions
                if any(g in v.get('game_versions', []) for g in accepted)
                and any(loader in v.get('loaders', []) for loader in LOADERS)]

    for accepted in ((exact,), (fallback,)):
        candidates = matching(accepted)
        if candidates:
            return max(candidates, key=lambda v: v.get('date_published', ''))
    return None


def fetch(project_id, timeout, cache):
    if project_id in cache:
        return cache[project_id]
    request = urllib.request.Request(API.format(id=project_id), headers=UA)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        cache[project_id] = json.load(response)
    return cache[project_id]


def audit(timeout=30.0, only=None):
    rows = []
    cache = {}
    for path in sorted(ROOT.glob('*.pw.toml')):
        mod = tomllib.loads(path.read_text(encoding='utf-8'))
        modrinth = mod.get('update', {}).get('modrinth', {})
        pinned = modrinth.get('version')
        project = modrinth.get('mod-id')
        name = mod.get('name', path.stem)
        row = {'file': path.name, 'name': name, 'pinned': pinned, 'project': project,
               'filename': mod.get('filename')}
        if not project:
            row['status'] = 'not-modrinth'
            rows.append(row)
            continue
        if only and project not in only:
            continue
        try:
            versions = fetch(project, timeout, cache)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            row['status'] = 'error'
            row['detail'] = str(exc)
            rows.append(row)
            continue
        newest = newest_for_target(versions, GAME_VERSION, GAME_VERSION_FALLBACK)
        if newest is None:
            row['status'] = 'no-target-version'
            rows.append(row)
            continue
        row['latest'] = newest['version_number']
        row['latest_id'] = newest['id']
        row['latest_type'] = newest.get('version_type')
        row['latest_date'] = newest.get('date_published', '')[:10]
        row['status'] = 'current' if newest['id'] == pinned else 'behind'
        rows.append(row)
    return rows


def report(rows, as_json=False):
    if as_json:
        print(json.dumps(rows, indent=1, sort_keys=True))
    else:
        behind = [r for r in rows if r['status'] == 'behind']
        other = [r for r in rows if r['status'] not in ('current', 'behind')]
        for r in behind:
            print(f"BEHIND  {r['name']}\n        pinned {r['filename']} ({r['pinned']})\n"
                  f"        latest {r['latest']} ({r['latest_type']}, {r['latest_date']})")
        for r in other:
            detail = f": {r['detail']}" if r.get('detail') else ''
            print(f"{r['status'].upper():16s} {r['name']}{detail}")
        current = sum(1 for r in rows if r['status'] == 'current')
        print(f"\n{len(rows)} pinned mods: {current} current, {len(behind)} behind, "
              f"{len(other)} not checked against Modrinth.")
        if behind:
            print('\nNewer versions exist. Review changelogs and test before adopting; '
                  'this report does not approve an update.')
    return 1 if any(r['status'] == 'behind' for r in rows) else 0


def drift_key(rows):
    """Stable fingerprint of the currently-behind set.

    Used to tell genuinely new drift from drift already reported on an earlier run, so a
    recurring check does not repeat the same finding indefinitely.
    """
    return sorted(f"{r['project']}:{r['pinned']}->{r['latest_id']}"
                  for r in rows if r['status'] == 'behind')


def stale_state(path, max_age_seconds, now=None):
    """True when a state file is missing, unreadable, or older than ``max_age_seconds``."""
    if max_age_seconds is None:
        return True
    now = time.time() if now is None else now
    try:
        return (now - path.stat().st_mtime) >= max_age_seconds
    except OSError:
        return True


def load_state(path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', action='store_true', help='machine-readable output')
    parser.add_argument('--timeout', type=float, default=30.0)
    parser.add_argument('--only', action='append', metavar='PROJECT_ID',
                        help='limit to these Modrinth project ids (repeatable). Mods that '
                             'are not Modrinth-sourced are still listed so they stay visible.')
    parser.add_argument('--state', metavar='PATH',
                        help='remember the last reported drift here, to mark new findings')
    parser.add_argument('--max-age', type=float, metavar='SECONDS', default=None,
                        help='with --state, skip the network audit unless the state file is '
                             'older than this. Keeps a frequent scheduler from re-querying '
                             'the API every run.')
    parser.add_argument('--quiet-if-unchanged', action='store_true',
                        help='with --state, print nothing when no new drift appeared')
    args = parser.parse_args(argv)

    state_path = Path(args.state) if args.state else None
    if state_path is not None and not stale_state(state_path, args.max_age):
        if not args.quiet_if_unchanged:
            print('Audit skipped: state file is still fresh.')
        return 0

    rows = audit(timeout=args.timeout, only=args.only)
    behind = drift_key(rows)

    if state_path is not None:
        previous = set(load_state(state_path).get('behind', []))
        new = [k for k in behind if k not in previous]
        # Persist before any early return. Otherwise a first run that is quiet and finds
        # nothing would leave no state file, and every later run would look stale and
        # re-query the whole pack.
        state_path.parent.mkdir(parents=True, exist_ok=True)
        state_path.write_text(json.dumps(
            {'behind': behind, 'checked': len(rows),
             'recorded_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
            indent=1, sort_keys=True) + '\n', encoding='utf-8')
        if new and not args.json:
            print('NEW DRIFT since the last audit:')
            for k in new:
                print(f'  {k}')
            print()
        elif args.quiet_if_unchanged and not new:
            return 0

    return report(rows, as_json=args.json)


if __name__ == '__main__':
    sys.exit(main())
