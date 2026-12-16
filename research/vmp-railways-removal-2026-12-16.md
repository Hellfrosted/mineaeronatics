# VMP / Sable VMP Compatibility / Create Railways Navigator removal — 2026-12-16

Status: removed from pack inputs; standalone export/server ZIP/dedicated boot verified in the receipts below, and the final combined pair (including these removals, the Chipped/Athena purge, redundancy cleanup, APT configs, and Tailcraft) passed fresh and restart dedicated boots. See [combined verification](redundancy-removal-2026-12-16.md#combined-final-build-and-dedicated-verification-coordinator-2026-12-16). Client join/gameplay untested.

## What changed

- Removed **Very Many Players (NeoForge) 0.2.0+beta.7** (`vmp-neoforge-mc1.21.1-0.2.0+beta.7-neoforge.jar`, Modrinth project `Qm8qDPDy`, version `21419Ub4`, side SERVER, MIT) from `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, and `research/pack-mods.csv`; marked removed in `research/mod-registry.csv`.
- Removed **Sable VMP Compatibility 1.0.0** (`vmp_sable_compat-1.0.0.jar`, Modrinth project `RuZTms4v`, version `UD1oU2dl`, side BOTH, MIT), its companion patch.
- Removed **Create Railways Navigator 0.10.1-beta** (`createrailwaysnavigator-0.10.1-beta+mc1.21.1-neoforge.jar`, Modrinth project `Dq3STxps`, version `RE5hZMo7`, side BOTH, LGPL-3.0-or-later).
- User requested removal after boot/runtime profiling identified VMP entity tracking and Create Railways Navigator route planning as large runtime costs. Dependency scan over the server JAR set showed **zero retained jars depending on any of the three removed modids**. No tracked configs or overrides referenced them.
- Single-player fix (worktree): `pakku/full-source/export-pins.json` external pin for **Aeronautical Explorations 1.0.3** changed `side` from `SERVER` to `BOTH` so it ships in `client.mrpack` as well as `server.mrpack`; a server-side external pin was the only server mod missing from the client export. `tools/validate-pack.py` passes. (Previously the 15 Pakku-lock `SERVER` projects already shipped in `client.mrpack` because the manifest side is `BOTH`; this was the one true client-export gap.)
- Kept `research/candidate-trials/build_mod_registry.py` removals (`REMOVED`/`REMOVED_EXTRA`/`REMOVED_SLUG`) so future registry regen preserves the removal history.

## Receipts

### Receipt - VMP and Create Railways Navigator dependency scan

- Exit: 0

Command:

```sh
bash -c 'python3 - <<"PY"
import zipfile, glob, re, tomllib, os
removed_modids={"vmp","vmp_sable_compat","createrailwaysnavigator"}
removed_files=[]
hits=[]
for f in sorted(glob.glob("/var/opencode-tmp/integration-retry-20261215/server-run2/mods/*.jar")):
    fn=os.path.basename(f)
    try:
        z=zipfile.ZipFile(f)
    except Exception:
        continue
    name=None
    for n in ("META-INF/neoforge.mods.toml","META-INF/mods.toml"):
        if n in z.namelist():
            raw=z.read(n).decode("utf-8","replace")
            try:
                data=tomllib.loads(raw)
            except Exception:
                continue
            mods=[m.get("modId") for m in data.get("mods",[])]
            selfids=set(mods)
            deps=set()
            for dep in data.get("dependencies",{}).values():
                for d in dep:
                    if isinstance(d,dict) and d.get("modId"): deps.add(d["modId"])
            if selfids & removed_modids:
                removed_files.append((fn, sorted(selfids)))
            elif deps & removed_modids:
                hits.append((fn, sorted(deps & removed_modids)))
            break
print("removed jars scanned:", removed_files)
print("retained jars depending on removed modids:", hits)
PY'
```

Output:

```text
removed jars scanned: [('createrailwaysnavigator-0.10.1-beta+mc1.21.1-neoforge.jar', ['createrailwaysnavigator']), ('vmp-neoforge-mc1.21.1-0.2.0+beta.7-neoforge.jar', ['vmp']), ('vmp_sable_compat-1.0.0.jar', ['vmp_sable_compat'])]
retained jars depending on removed modids: []
```

## Export and server ZIP

Built canonical pair with `bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/removal-20261216` and server ZIP with `python3 tools/build-server-zip.py --source /var/opencode-tmp/removal-20261216/server.mrpack --output /var/opencode-tmp/removal-20261216/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`.

### Receipt - VMP/Railways removal export and server ZIP verification

- Exit: 0

Command:

```sh
bash -c 'python3 - <<"PY"
import json,zipfile,hashlib
root="/var/opencode-tmp/removal-20261216"
man=json.load(open("pakku/full-source/pakku.json")); lock=json.load(open("pakku/full-source/pakku-lock.json"))
removed=["very-many-players-neoforge","sable-vmp-compatibility","create-railways-navigator"]
print("manifest projects",len(man.get("projects",{})),"removed present",[s for s in removed if s in man.get("projects",{})])
print("lock projects",len(lock.get("projects",[])),"removed present",[p for p in lock.get("projects",[]) if p.get("slug") in removed])
for fn in ("client.mrpack","server.mrpack","server.zip"):
    path=root+"/"+fn
    h=hashlib.sha256(open(path,"rb").read()).hexdigest()
    z=zipfile.ZipFile(path)
    bad=[n for n in z.namelist() if any(k in n.lower() for k in ("very-many-players","vmp-","vmp_","sable-vmp","createrailwaysnavigator","create-railways-navigator"))]
    print(fn, "sha256",h,"entries",len(z.namelist()),"removed_entries",bad)
PY'
```

Output:

```text
manifest projects 593 removed present []
lock projects 593 removed present []
client.mrpack sha256 c0ee6810f55361be9f80bcaf5daf5ad127bbfec6c44951d090ccc3ae1f8146b8 entries 304 removed_entries []
server.mrpack sha256 4d20744f10688c823ac000081c827ae252000d9d581764869b9496153f4b2601 entries 301 removed_entries []
server.zip sha256 48c9b5f20c9ee0b8fd6c360e7e95ad656432600cf56d75bcd4f699b50d14a0ab entries 1020 removed_entries []
```



