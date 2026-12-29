"""Shared Modrinth version selection and reporting for the Pakku audit."""
import json
import urllib.request

API = 'https://api.modrinth.com/v2/project/{id}/version'
UA = {'User-Agent': 'Mineaeronatics-version-audit/1.0'}


def newest_for_target(versions, exact='1.21.1', fallback='1.21', *, loader='neoforge'):
    """Newest version that supports the pack's MC version and loader.

    An exact MC-version match is preferred over the ``fallback`` prefix, because several
    projects publish a ``1.21`` build alongside a ``1.21.1`` build and the ``1.21`` one is
    not necessarily newer. Within the preferred set the newest publication date wins;
    version strings are never compared, since pack mods use date and MC-prefixed schemes.
    """
    def matching(accepted):
        return [v for v in versions
                if any(g in v.get('game_versions', []) for g in accepted)
                and loader in v.get('loaders', [])]

    # Exact pins are reviewed releases: never recommend a beta/alpha as "newest"
    # when a release for the same target exists. Fall back only if none does.
    for accepted in ((exact,), (fallback,)):
        candidates = matching(accepted)
        releases = [v for v in candidates if v.get('version_type') == 'release']
        if releases or candidates:
            return max(releases or candidates, key=lambda v: v.get('date_published', ''))
    return None


def fetch(project_id, timeout, cache):
    if project_id in cache:
        return cache[project_id]
    request = urllib.request.Request(API.format(id=project_id), headers=UA)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        cache[project_id] = json.load(response)
    return cache[project_id]


def report(rows):
    print(json.dumps(rows, indent=1, sort_keys=True))
    return 1 if any(r['status'] == 'behind' for r in rows) else 0
