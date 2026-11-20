"""Shared Modrinth version selection and reporting for the Pakku audit."""
import json
import urllib.request

API = 'https://api.modrinth.com/v2/project/{id}/version'
UA = {'User-Agent': 'Mineaeronatics-version-audit/1.0'}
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
