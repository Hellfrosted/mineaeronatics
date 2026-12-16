#!/usr/bin/env python3
"""Add licensing_status/license/project_url/licensing_notes to mod-registry.csv + pack-mods.csv.
Run after build_mod_registry.py (regen drops these cols). Recomputes the 4 cols from scratch.
Inputs: pakku lock/export pins, candidate ledgers, Modrinth API, cached JARs in
run/candidate-intake/artifacts + /var/opencode-tmp/mrcheck caches (refetch if missing)."""
import csv
import json
import re
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TMP = Path('/var/opencode-tmp/mrcheck')
CHECKED = '2026-12-14'

lock = json.load(open(ROOT / 'pakku/full-source/pakku-lock.json'))['projects']
exp = json.load(open(ROOT / 'pakku/full-source/export-pins.json'))
if (TMP / 'jar-licenses.json').exists():
    jarlic = json.load(open(TMP / 'jar-licenses.json'))
else:
    import zipfile as _zf
    jarlic = {}
    for _r in exp['external_refs']:
        _fn = _r['path'].split('/')[-1]
        _p = ROOT / 'run/candidate-intake/artifacts' / _fn
        _lic = None
        if _p.exists():
            _z = _zf.ZipFile(_p)
            for _n in _z.namelist():
                if _n in ('META-INF/neoforge.mods.toml', 'META-INF/mods.toml'):
                    _m = re.search(r'^\s*license\s*=\s*["\']([^"\']+)["\']', _z.read(_n).decode('utf-8', 'replace'), re.M)
                    if _m:
                        _lic = _m.group(1)
                    break
        jarlic[_fn] = {'license_in_jar': _lic, 'modids': []}
    TMP.mkdir(parents=True, exist_ok=True)
    json.dump(jarlic, open(TMP / 'jar-licenses.json', 'w'))
if (TMP / 'modrinth-610.json').exists():
    mr610 = json.load(open(TMP / 'modrinth-610.json'))
else:
    import urllib.request as _u
    mr610 = {}
    _ids = [list(p['id'].values())[0] for p in lock]
    for _i in range(0, len(_ids), 50):
        _q = urllib.parse.urlencode({'ids': json.dumps(_ids[_i:_i+50])})
        _req = _u.Request(f'https://api.modrinth.com/v2/projects?{_q}', headers={'User-Agent': 'mineaeronatics-licensing'})
        with _u.urlopen(_req, timeout=60) as _r:
            for _pr in json.load(_r):
                mr610[_pr['id']] = {'license': _pr.get('license'), 'slug': _pr.get('slug'), 'status': _pr.get('status'), 'title': _pr.get('title')}
    TMP.mkdir(parents=True, exist_ok=True)
    json.dump(mr610, open(TMP / 'modrinth-610.json', 'w'))

def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())

# --- candidate url map (authoritative CF/Modrinth project urls scraped in intake) ---
cand_url = {}
for r in csv.DictReader(open(ROOT / 'research/candidates.csv')):
    u = (r.get('url') or '').strip()
    if u.startswith('http') and 'pastebin' not in u:
        cand_url[norm(r['candidate'])] = u.split('/version/')[0]

# queue row -> file, and registry detail row -> file, for matching external rows
queue_file = {}
for line in open(ROOT / 'research/candidate-trials/queue.jsonl'):
    if line.strip():
        j = json.loads(line)
        queue_file[j['row']] = j.get('file', '')

ARR_FILES = {
 'shield_generators-1.4.0.jar','cbcaeronauticsmissiles-0.2.0.jar','aerowarptics-1.3.0.jar',
 'CA_Ship_Front_Decorations_1.21.1(v.1.2).jar','Cca-2.3.jar','shipmanager-1.1.jar',
 'sable-trees-neoforge-1.21.1-1.3.0.jar','aeronautical_explorations-1.0.3-neoforge-1.21.1.jar',
 'thaumic_aeronautics-1.21.1-1.0.3.jar','thaumaturge-1.21.1-NeoForge-1.1.0.jar',
 'thaumaturge_null_field-1.21.1-1.0.0.jar','casters_gauntlet-1.21.1-1.2.1.jar',
 'thaumicbases-3.6.023.5-1.21.1.jar','create_dual_guage_track-2.0.1-neoforge-1.21.1.jar',
 'let_it_walk-0.1.5.jar','visual_keybinder-1.21.1-0.1.13-neoforge.jar',
 'VanillaBackportXNET-1.21-v1.0.jar','backportedspellbooks-0.1.2.jar',
 'FarmersStructures-1.0.6-1.21.1_neoforge.jar','ftb-quests-neoforge-2101.1.41.jar',
 'ftb-teams-neoforge-2101.1.12.jar','AstralSorcery-2.0.3.59.jar','ftb-library-neoforge-2101.1.41.jar',
 'cupboard-1.21.1-4.2.jar','structureessentials-1.21.1-5.1.jar','chunksending-1.21-4.1.jar',
 'clientcrafting-1.21-2.1.jar','fastasyncworldsave-1.21-2.6.jar','recipeessentials-1.21.1-4.7.jar',
 'sta-0.7.0.jar','alex-mobs-tweaks-omni-1.3.7.jar','cosmeticarmorreworked-1.21.1-v1-neoforge.jar',
}

MANUAL = {  # filename -> (status, license, project_url, notes)
 'toomanyrecipeviewers-0.9.4-mc.21.1.jar': ('osl_ready','OSL-3.0','https://modrinth.com/mod/tmrv',
   'OSL-3.0 in pinned JAR; project on Modrinth (0.9.0) but pinned 0.9.4 file is CurseForge-only'),
 'KineticGrip-1.21.1-1.0.5.jar': ('on_modrinth_auto_ready','MIT','https://modrinth.com/mod/create-kinetic-grip',
   'pinned file SHA-512 matches a Modrinth file; export pin happens to use CurseForge URL'),
 'ExtremeSoundMuffler-3.57_NeoForge-1.21.jar': ('on_modrinth_auto_ready','LGPL-3.0-only','https://modrinth.com/mod/extreme_sound_muffler',
   'pinned file SHA-512 matches a Modrinth file; JAR license line reads GNU LESSER GENERAL PUBLIC LICENSE'),
 'create_engines-2.9.0-1.21.1.jar': ('permission_in_description_ready','MIT','https://github.com/R-unic/create-engines',
   'GitHub README: "Use it, change it, ship it in modpacks, no permission needed" (checked '+CHECKED+')'),
 'boids-1.21.1-NeoForge-1.0.5.jar': ('unknown','MIT','https://modrinth.com/mod/boids',
   'project on Modrinth but pinned file is not (hash-checked vs version list); no modpack statement in Modrinth body (checked '+CHECKED+')'),
 'configured-neoforge-1.21.1-2.6.3.jar': ('unknown','GNU Lesser General Public License v3.0','https://modrinth.com/mod/configured',
   'project on Modrinth (license there: MIT) but pinned file is not; JAR license says LGPL-3.0; no modpack statement in Modrinth body (checked '+CHECKED+')'),
 'expandability-12.0.0.jar': ('unknown','MIT','https://modrinth.com/mod/expandability',
   'project on Modrinth but pinned file is not (hash-checked); no modpack statement in Modrinth body (checked '+CHECKED+')'),
 'createoxidized-neoforge-1.21.1-1.0.0.jar': ('unknown','MIT','https://modrinth.com/mod/create_oxidized',
   'project on Modrinth (X9kjRZeX) but pinned file is not (hash-checked); no modpack statement in Modrinth body (checked '+CHECKED+')'),
 'createsky-0.1.2.jar': ('unknown','','https://www.curseforge.com/minecraft/mc-mods/createsky',
   'license unverified: JAR not in local artifact cache; no Modrinth project found ('+CHECKED+')'),
 'generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar': ('unknown','','https://github.com/DenisMasterHerobrine/GeneratorAccelerator',
   'license unverified: JAR not in local artifact cache; GitHub repo license NOASSERTION; no modpack statement in README (checked '+CHECKED+')'),

  'aerowarptics-1.3.0.jar': ('permission_in_description_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/create-aerowarptics',
    'CurseForge description: "Happy for you to use it in your modpacks... Please go ahead and add it to modpacks!" (screenshot proof 2026-12-14)'),
  'alex-mobs-tweaks-omni-1.3.7.jar': ('permission_in_description_ready','BRSSLA','https://www.curseforge.com/minecraft/mc-mods/amt',
    'BRSSLA license text: "Non-commercial modpacks may use and distribute covered BlackRift Studios software" (screenshot proof 2026-12-14); non-commercial condition'),
  'AstralSorcery-2.0.3.59.jar': ('permission_in_description_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/astral-sorcery',
    'CurseForge Modpack policy: use in packs allowed if no monetization beyond Mojang TOS and link back to the page (screenshot proof 2026-12-14)'),
  'backportedspellbooks-0.1.2.jar': ('permission_in_description_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/backported-spells-irons-spells-x-vanilla-backport',
    'CurseForge description: "Fell free to add to modpacks" (screenshot proof 2026-12-14)'),
  'CA_Ship_Front_Decorations_1.21.1(v.1.2).jar': ('permission_in_description_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-ship-front-decorations',
    'CurseForge description Modpacks section: "Yeah, you can use it in your modpack!" (screenshot proof 2026-12-14)'),
  'thaumic_aeronautics-1.21.1-1.0.3.jar': ('permission_in_description_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/thaumic-aeronautics',
    "CurseForge description: free to include in any modpack as long as pack downloads it directly from the page (CurseForge/Modrinth) and does not ship or re-host a copy (screenshot proof 2026-12-14); reference-only condition"),
  'visual_keybinder-1.21.1-0.1.13-neoforge.jar': ('permission_in_description_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/raws-visual-keybinder',
    'CurseForge description: "Use in modpack is allowed without asking" (screenshot proof 2026-12-14)'),
  'Cca-2.3.jar': ('permission_granted_ready','All Rights Reserved','https://www.curseforge.com/minecraft/mc-mods/create-creative-assembly',
    'CurseForge author Lucien_gaming granted permission by comment reply to pack author (2026-12-15, screenshot proof): "permission to include create: creative assembly in your Modrinth modpack as long as you credit me and link back to my CurseForge page"; scope is Modrinth distribution; credit + CurseForge linkback required; no CurseForge redistribution granted'),
  'cosmeticarmorreworked-1.21.1-v1-neoforge.jar': ('open_license_ready','Minecraft Mod Public License 1.0.1','https://www.curseforge.com/minecraft/mc-mods/cosmetic-armor-reworked/license',
    'MMPL section 6 allows redistribution included in a distribution; conditions: provide source means at no cost, remain under MMPL (license text supplied by user 2026-12-14)'),
  'thaumicbases-3.6.023.5-1.21.1.jar': ('open_license_ready','MIT','https://www.curseforge.com/minecraft/mc-mods/thaumic-bases-unofficial/license',
    'CurseForge license page: MIT License (screenshot proof 2026-12-14); pinned JAR mods.toml says All Rights Reserved (discrepancy)'),
  'VanillaBackportXNET-1.21-v1.0.jar': ('open_license_ready','MIT','https://www.curseforge.com/minecraft/mc-mods/vanilla-backport-x-not-enough-trials/license',
    'CurseForge license page: MIT License (screenshot proof 2026-12-14); pinned JAR mods.toml says All Rights Reserved (discrepancy)'),
  'overloadedarmorbar-neoforge-1.21-2.jar': ('open_license_ready','MIT','https://www.curseforge.com/minecraft/mc-mods/overloaded-armor-bar/license',
    'CurseForge license page: MIT License (screenshot proof 2026-12-14); pinned JAR mods.toml says CC0-1.0 (discrepancy)'),
  'sta-0.7.0.jar': ('open_license_ready','GPL-3.0','https://github.com/multyfora/Split-the-Atom?tab=License-1-ov-file',
    'GitHub repo license: GPLv3 (user directive 2026-12-14); pinned JAR mods.toml says code GPL-3.0, assets All Rights Reserved'),
  'create_dual_guage_track-2.0.1-neoforge-1.21.1.jar': ('rejected_arr_cant_redistribute','All Rights Reserved','https://modrinth.com/mod/create-dual-gauge-track',
    'project now on Modrinth (v2.0.0 1.21.1 NeoForge) but pinned CF 2.0.1 file hash not on Modrinth (checked 2026-12-14); switching pin to the Modrinth file would make it auto-ready'),
  'FarmersStructures-1.0.6-1.21.1_neoforge.jar': ('rejected_arr_cant_redistribute','All Right Reserved','https://modrinth.com/mod/aures-farmers-structures',
    'project on Modrinth as Aures - Farmers Structures (1.0.2) but pinned CF 1.0.6 file hash not on Modrinth (checked 2026-12-14)'),
}

def external_info(ref):
    fn = ref['path'].split('/')[-1]
    if fn in MANUAL:
        return MANUAL[fn]
    lic = (jarlic.get(fn) or {}).get('license_in_jar') or ''
    dl = ref['downloads'][0]
    host = urllib.parse.urlparse(dl).netloc
    if 'github.com' in host:
        m = re.search(r'github\.com/([^/]+)/([^/]+)/releases', dl)
        url = f"https://github.com/{m.group(1)}/{m.group(2)}" if m else dl
        notes = 'no Modrinth project found; no modpack statement in GitHub README (checked '+CHECKED+')'
        if fn == 'AstralSorceryKJS-2101.1.1-NeoForge.jar':
            notes = 'no Modrinth project found; GitHub repo README not found at release URL (checked '+CHECKED+')'
    elif 'maven' in host:
        url = dl
        notes = 'no Modrinth project found; FTB Maven pin (checked '+CHECKED+')'
    else:
        url = dl  # replaced by registry/candidate slug below when matched
        notes = 'no Modrinth project found by search/slug lookup ('+CHECKED+'); CurseForge description not checked (403)'
    status = 'rejected_arr_cant_redistribute' if fn in ARR_FILES else 'unknown'
    return (status, lic, url, notes)

ext_info = {r['path'].split('/')[-1]: external_info(r) for r in exp['external_refs']}

REMOVED_INFO = {  # filename -> licensing tuple; rows are flipped to in_pack=no in process()
 'cupboard-1.21.1-4.2.jar': ('rejected_arr_cant_redistribute', 'ARR', 'https://edge.forgecdn.net/files/8889/50/cupboard-1.21.1-4.2.jar', 'removed from pack 2026-12-14 (user directive: Cupboard + all Someaddon mods out); license from pinned JAR'),
 'fastasyncworldsave-1.21-2.6.jar': ('rejected_arr_cant_redistribute', 'ARR', 'https://edge.forgecdn.net/files/6935/204/fastasyncworldsave-1.21-2.6.jar', 'removed from pack 2026-12-14 (user directive: Fast Async World Save + all Someaddon mods out); license from pinned JAR'),
 'chunksending-1.21-4.1.jar': ('rejected_arr_cant_redistribute', 'ARR', 'https://edge.forgecdn.net/files/9051/336/chunksending-1.21-4.1.jar', 'removed from pack 2026-12-14 (user directive); license from pinned JAR'),
 'structureessentials-1.21.1-5.1.jar': ('rejected_arr_cant_redistribute', 'ARR', 'https://edge.forgecdn.net/files/9278/578/structureessentials-1.21.1-5.1.jar', 'removed from pack 2026-12-14 (user directive: all Someaddon mods out); license from pinned JAR'),
 'recipeessentials-1.21.1-4.7.jar': ('rejected_arr_cant_redistribute', 'ARR', 'https://edge.forgecdn.net/files/8463/998/recipeessentials-1.21.1-4.7.jar', 'removed from pack 2026-12-14 (user directive: all Someaddon mods out); license from pinned JAR'),
 'clientcrafting-1.21-2.1.jar': ('rejected_arr_cant_redistribute', 'ARR', 'https://edge.forgecdn.net/files/7920/161/clientcrafting-1.21-2.1.jar', 'optional mod users add on their own (user directive 2026-12-14); removed from pack pins; license from pinned JAR'),
 'let_it_walk-0.1.5.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/9540/966/let_it_walk-0.1.5.jar', 'removed from pack 2026-12-14 (user directive); license from pinned JAR'),
 'shield_generators-1.4.0.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/8427/886/shield_generators-1.4.0.jar', 'removed from pack 2026-12-14 (user directive: Create Aeronautics Shield Generators out); license from pinned JAR'),
 'shipmanager-1.1.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/8281/390/shipmanager-1.1.jar', 'removed from pack 2026-12-14 (user directive: Create Aeronautics Ship Manager out); license from pinned JAR'),
 'thaumaturge_null_field-1.21.1-1.0.0.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/9611/882/thaumaturge_null_field-1.21.1-1.0.0.jar', 'removed from pack 2026-12-14 (user directive); license from pinned JAR'),
 'sable-trees-neoforge-1.21.1-1.3.0.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/10027/901/sable-trees-neoforge-1.21.1-1.3.0.jar', 'replaced by Tree Physics (Modrinth) 2026-12-14 (user directive); license from pinned JAR'),
 'ftb-quests-neoforge-2101.1.41.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/10134/835/ftb-quests-neoforge-2101.1.41.jar', 'replaced by FTBChecker (Modrinth, CLIENT) 2026-12-14: FTB mods cannot be hosted on Modrinth directly; license from pinned JAR'),
 'ftb-teams-neoforge-2101.1.12.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://edge.forgecdn.net/files/9434/81/ftb-teams-neoforge-2101.1.12.jar', 'replaced by FTBChecker (Modrinth, CLIENT) 2026-12-14: FTB mods cannot be hosted on Modrinth directly; license from pinned JAR'),
 'ftb-library-neoforge-2101.1.41.jar': ('rejected_arr_cant_redistribute', 'All Rights Reserved', 'https://maven.ftb.dev/releases/dev/ftb/mods/ftb-library-neoforge/2101.1.41/ftb-library-neoforge-2101.1.41.jar', 'replaced by FTBChecker (Modrinth, CLIENT) 2026-12-14: FTB mods cannot be hosted on Modrinth directly; license from pinned JAR'),
}
REMOVED_NOTES = {
 'cupboard-1.21.1-4.2.jar': 'removed from pack 2026-12-14 (user directive: Cupboard + all Someaddon mods out)',
 'fastasyncworldsave-1.21-2.6.jar': 'removed from pack 2026-12-14 (user directive: Fast Async World Save + all Someaddon mods out)',
 'chunksending-1.21-4.1.jar': 'removed from pack 2026-12-14 (user directive)',
 'structureessentials-1.21.1-5.1.jar': 'removed from pack 2026-12-14 (user directive: all Someaddon mods out)',
 'recipeessentials-1.21.1-4.7.jar': 'removed from pack 2026-12-14 (user directive: all Someaddon mods out)',
 'clientcrafting-1.21-2.1.jar': 'optional mod users add on their own (user directive 2026-12-14); removed from pack pins',
 'let_it_walk-0.1.5.jar': 'removed from pack 2026-12-14 (user directive)',
 'shield_generators-1.4.0.jar': 'removed from pack 2026-12-14 (user directive: Create Aeronautics Shield Generators out)',
 'shipmanager-1.1.jar': 'removed from pack 2026-12-14 (user directive: Create Aeronautics Ship Manager out)',
 'thaumaturge_null_field-1.21.1-1.0.0.jar': 'removed from pack 2026-12-14 (user directive)',
 'sable-trees-neoforge-1.21.1-1.3.0.jar': 'replaced by Tree Physics (Modrinth) 2026-12-14 (user directive)',
 'ftb-quests-neoforge-2101.1.41.jar': 'replaced by FTBChecker (Modrinth, CLIENT) 2026-12-14: FTB mods cannot be hosted on Modrinth directly',
 'ftb-teams-neoforge-2101.1.12.jar': 'replaced by FTBChecker (Modrinth, CLIENT) 2026-12-14: FTB mods cannot be hosted on Modrinth directly',
 'ftb-library-neoforge-2101.1.41.jar': 'replaced by FTBChecker (Modrinth, CLIENT) 2026-12-14: FTB mods cannot be hosted on Modrinth directly',
}
for _fn, _info in REMOVED_INFO.items():
    ext_info.setdefault(_fn, _info)
ext_by_lower = {k.lower(): v for k, v in ext_info.items()}

# lock slug -> (license, url)
lock_info = {}
for p in lock:
    pid = list(p['id'].values())[0]
    slug = list(p['slug'].values())[0]
    lic = ((mr610.get(pid) or {}).get('license') or {}).get('id', '')
    lock_info[slug.lower()] = (lic, f'https://modrinth.com/mod/{slug}', pid)

# lock file (version) id -> (license, url): registry rows matched by slug often have blank
# project_id/source, but version_pin carries the Modrinth version id from the lock.
lock_by_version = {}
for p in lock:
    pid = list(p['id'].values())[0]
    slug = list(p['slug'].values())[0]
    lic = ((mr610.get(pid) or {}).get('license') or {}).get('id', '')
    lock_by_version[p['files'][0]['id']] = (lic, f'https://modrinth.com/mod/{slug}')

lock_by_compact = {}
for _slug, (_lic, _url, _pid) in lock_info.items():
    lock_by_compact.setdefault(norm(_slug), (_lic, _url))

SPECIAL = {  # registry slug -> (status, license, url, notes)
 'toomanyrecipeviewers': MANUAL['toomanyrecipeviewers-0.9.4-mc.21.1.jar'],
 'magiclib': ('unknown','LGPL-3.0-only','https://modrinth.com/mod/magiclib',
   'embedded locally repacked JAR (malilib-extra dropped, see promotions.md); pinned bytes are not the Modrinth file'),
 'tree-physics': ('on_modrinth_auto_ready','LicenseRef-All-Rights-Reserved','https://modrinth.com/mod/tree-physics',
   'pinned file hosted on Modrinth (external pin, Modrinth CDN); replaces Sable Trees (user directive 2026-12-14)'),
  'ftbchecker': ('on_modrinth_auto_ready','MIT','https://modrinth.com/mod/ftbchecker',
   'CLIENT-only on Modrinth; prompts players to download FTB mods (FTB mods cannot be hosted on Modrinth directly); replaces FTB Quests/Teams/Library pins (user directive 2026-12-14)'),
 'alternate current': ('unknown','','https://modrinth.com/mod/alternate-current',
   'embedded mineaeronatics repack (alternate_current-...-mineaeronatics.jar), not a Modrinth file reference'),
}

def matched_filename(row):
    """registry row -> external filename or None"""
    m = re.search(r'row (\d+)', row.get('detail', ''))
    if m and queue_file.get(int(m.group(1)), '').lower() in ext_by_lower:
        return queue_file[int(m.group(1))]
    if row.get('name', '').lower() in ext_by_lower:
        return row['name']
    return None

def cf_url(row):
    for key in (norm(row.get('slug', '')), norm(row.get('name', ''))):
        if key in cand_url:
            return cand_url[key]
    slug = re.sub(r'[^a-z0-9-]', '-', (row.get('slug') or '').lower()).strip('-')
    slug = re.sub(r'-+', '-', slug)
    if slug and ' ' not in (row.get('slug') or ''):
        return f'https://www.curseforge.com/minecraft/mc-mods/{slug}'
    return ''

def enrich_row(row):
    slug_l = (row.get('slug') or '').lower()
    fn = matched_filename(row)
    if row.get('in_pack') == 'yes' and fn and row.get('name', '').lower() != 'magiclib':
        status, lic, url, notes = ext_by_lower[fn.lower()]
        if fn not in MANUAL and row.get('source') == 'curseforge' and (not url.startswith('https://www.curseforge') or 'forgecdn' in url):
            u = cf_url(row)
            if u:
                url = u
        if norm(url) == norm(fn) or 'forgecdn' in url:
            u = cf_url(row)
            if u:
                url = u
        if status == 'unknown' and lic and lic.startswith(OPEN_PREFIXES):
            status = 'open_license_ready'
            notes = notes + '; open license per user rule MIT/GPL/Apache/LGPL/MPL/CC0 = good to go (2026-12-14)'
        return status, lic, url, notes
    if slug_l in SPECIAL and row.get('in_pack') == 'yes':
        return SPECIAL[slug_l]
    if row.get('name') == 'mineaero-shipregistry-shim-1.0.0.jar':
        return ('unknown','','','own local embedded shim JAR (not third-party)')
    if row.get('name') == 'Tailcraft':
        return ('local_source_build', 'BSD-3-Clause', 'https://github.com/Hellfrosted/tailcraft',
                'private source build at c00a0c7; JAR embeds license and dependency notices; distribution gate blocked')
    if row.get('in_pack') == 'yes' and row.get('version_pin') in lock_by_version:
        lic, url = lock_by_version[row['version_pin']]
        notes = 'OSL-3.0 but pinned file is Modrinth-hosted, so on-Modrinth status governs' if lic == 'OSL-3.0' else ''
        return ('on_modrinth_auto_ready', lic, url, notes)
    if row.get('in_pack') == 'yes' and norm(slug_l) in lock_by_compact:
        lic, url = lock_by_compact[norm(slug_l)]
        notes = 'OSL-3.0 but pinned file is Modrinth-hosted, so on-Modrinth status governs' if lic == 'OSL-3.0' else ''
        return ('on_modrinth_auto_ready', lic, url, notes)
    if row.get('source') == 'modrinth' and slug_l in lock_info:
        lic, url, pid = lock_info[slug_l]
        notes = ''
        if lic == 'OSL-3.0':
            notes = 'OSL-3.0 but pinned file is Modrinth-hosted, so on-Modrinth status governs'
        if row.get('in_pack') != 'yes':
            notes = (notes + '; not in current pack').strip('; ')
            return ('unknown', lic, url, notes)
        return ('on_modrinth_auto_ready', lic, url, notes)
    if row.get('project_id') and row.get('project_id') in mr610:
        m = mr610[row['project_id']]
        lic = (m.get('license') or {}).get('id', '')
        return ('unknown', lic, f"https://modrinth.com/mod/{m.get('slug','')}", 'not in current pack' if row.get('in_pack') != 'yes' else '')
    if row.get('source') == 'curseforge':
        return ('unknown', '', cf_url(row), 'not in current pack' if row.get('in_pack') != 'yes' else 'no license data recorded')
    return ('unknown', '', '', 'not in current pack' if row.get('in_pack') != 'yes' else 'no license data recorded')

OPEN_PREFIXES = ('MIT', 'Apache-2.0', 'GPL-', 'LGPL', 'MPL-2.0', 'CC0-1.0', 'GNU', 'Minecraft')

NEWCOLS = ['licensing_status', 'license', 'project_url', 'licensing_notes']

ADDITIONS = {  # slug -> full registry row (Modrinth-CDN external pins added 2026-12-14)
 'tree-physics': dict(category='World Generation', parent_mod='Sable', name='Tree Physics',
                      slug='tree-physics', project_id='AlVH5pr8', source='modrinth',
                      version_pin='nRQrvQIW', side='BOTH', in_pack='yes', status='in-pack',
                      detail='replaces sable-trees (user directive 2026-12-14); external pin (export-pins.json, Modrinth CDN)',
                      licensing_status='on_modrinth_auto_ready', license='LicenseRef-All-Rights-Reserved',
                      project_url='https://modrinth.com/mod/tree-physics',
                      licensing_notes='pinned file hosted on Modrinth (external pin); replaces Sable Trees'),
 'ftbchecker': dict(category='Quality of Life & Utility', parent_mod='', name='FTB Checker',
                    slug='ftbchecker', project_id='ocEZ7tc1', source='modrinth',
                    version_pin='LGU6sxeX', side='CLIENT', in_pack='yes', status='in-pack',
                    detail='replaces FTB Quests/Teams/Library pins (user directive 2026-12-14); external pin (export-pins.json, Modrinth CDN)',
                    licensing_status='on_modrinth_auto_ready', license='MIT',
                    project_url='https://modrinth.com/mod/ftbchecker',
                    licensing_notes='CLIENT-only; prompts players to download FTB mods (FTB mods cannot be hosted on Modrinth directly)'),
}

def process(path, append_missing):
    rows = list(csv.DictReader(open(path)))
    fields = list(rows[0].keys())
    for c in NEWCOLS:
        if c not in fields:
            fields.append(c)
    have_slugs = {(r.get('slug') or '').lower() for r in rows}
    is_pack_file = path.name == 'pack-mods.csv'
    kept = []
    for r in rows:
        fn = matched_filename(r)
        if fn and fn in REMOVED_NOTES:
            if is_pack_file:
                continue  # pack-mods.csv is the in-pack subset only
            st, lic, url, notes = REMOVED_INFO[fn]
            r['licensing_status'], r['license'], r['project_url'] = st, lic, url
            r['licensing_notes'] = notes
            r['in_pack'] = 'no'
            r['status'] = 'removed'
            if REMOVED_NOTES[fn] not in r.get('detail', ''):
                r['detail'] = (r.get('detail', '') + '; ' + REMOVED_NOTES[fn]).strip('; ')
            kept.append(r)
            continue
        st, lic, url, notes = enrich_row(r)
        r['licensing_status'], r['license'], r['project_url'], r['licensing_notes'] = st, lic, url, notes
        kept.append(r)
    rows = kept
    for slug, arow in ADDITIONS.items():
        if slug not in have_slugs:
            rows.append(dict(arow))
            have_slugs.add(slug)
    if append_missing and 'complexity-analyzer' in lock_info and 'complexity-analyzer' not in have_slugs:
        lic, url, pid = lock_info['complexity-analyzer']
        rows.append(dict(category='Content', parent_mod='', name='Complexity Analyzer',
                         slug='complexity-analyzer', project_id=pid, source='modrinth',
                         version_pin='cQQnqbqd', side='BOTH', in_pack='yes', status='in-pack',
                         detail='pack dependency/core pin (not a candidate row)',
                         licensing_status='on_modrinth_auto_ready', license=lic, project_url=url,
                         licensing_notes=''))
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print(path.name, len(rows), Counter(r['licensing_status'] for r in rows if r['in_pack'] == 'yes'))
    return rows

reg = process(ROOT / 'research/mod-registry.csv', append_missing=True)
pack = process(ROOT / 'research/pack-mods.csv', append_missing=True)

# markdown table of the 80 external + embedded specials, for chat
out = []
for fn, (st, lic, url, notes) in sorted(ext_info.items(), key=lambda kv: (kv[1][0], kv[0].lower())):
    disp = fn
    out.append(f'{disp} | {st} | {lic or "—"} | {url}')
open(TMP / 'external-table.txt', 'w').write('\n'.join(out))
for slug, (st, lic, url, notes) in SPECIAL.items():
    print('SPECIAL', slug, st, lic, url)
print('wrote', TMP / 'external-table.txt')
