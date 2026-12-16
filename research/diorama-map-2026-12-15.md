# Diorama map replacement — 2026-12-15

Status: pack inputs, candidate pair, server ZIP, and dedicated-server boot/restart verified on Debian. Client rendered join, human flight/map use, and frame pacing remain untested (workstation/deferred playtest).

## Comparison and choice

Replaced the Xaero map stack (Xaero's Minimap, Xaero's World Map, Create - Xaero's map, Xaero Train Map) with Diorama 0.14.0 for NeoForge 1.21.1. Diorama is MIT, actively maintained, renders Create trains/contraptions/Aeronautics/Sable craft, and adds radar, waypoints import/export, drawing, server waypoints, and an optional web map (off by default in this boot: `web-map` in `config/diorama-server.properties`). IsoMap was a much smaller minimalist map with no Create integration, no releases, and an open snow-side bug. Map Atlases and 3D Maps remain; Diorama does not replace their held atlas item or framed 3D map extras. JourneyMap had already been removed in `c814948`.

Known upstream risk tracked for later playtest: Diorama perf issue #553 (CaveSight frame spikes during fast flight in large packs); #507/#513 Sable lag was fixed before 0.14.0. No gameplay/perf claim is made from this dedicated boot.

## Pack changes

- `pakku/full-source/pakku.json`: removed `xaeros-minimap`, `xaeros-world-map`, `create-xaeros-map`, `xaero-train-map`; added `diorama-map` as `BOTH` with `update_strategy: NONE`.
- `pakku/full-source/pakku-lock.json`: pinned Diorama Modrinth project `kwpTgbCk`, version `Yy4C9tjR`, file `diorama-0.14.0+neoforge-1.21.1.jar`, size 2,034,910 bytes, SHA-512 `c9467e855560f3c2ceb3630fb254b4fc9828b7c866fb9c4ecf0e9f5fb4e3b230029812edb20ab630b56dcdd0028f54dc26da9f1c076ab2e3836a878339e55f83`; removed the four Xaero lock entries.
- `research/pack-mods.csv`, `research/mod-registry.csv`: updated with the same pin/removal records. No stale `build_mod_registry.py` regeneration was run (its dry run dropped registry licensing columns).
- No tracked config, side-override, defaultconfig, embedded JAR, or external-pin changes.

## Build and artifacts

Canonical `tools/build-pakku.sh` exports the Modrinth profile successfully, then exits 1 in Pakku's serverpack profile because many serverpack CDN downloads fail (`FATAL [serverpack profile] Failed to download './build/.cache/serverpack/mods/...'`; local and historical logs show the same Pakku OkHttp timeout behavior). The pack has no `SERVER` projects and no `server-overrides` (`BOTH` 553, `CLIENT` 44). A full Pakku export native and a `--no-server` export native were compared: identical 597 index files and identical contents for all 420 zip entries (only archive timestamps differed). The candidate pair below was produced by `pakku/project-exports.py` from the saved full native export, the same projection step `build-pakku.sh` runs after export.

| Local artifact under `/var/opencode-tmp/diorama-20261215/` | SHA-256 |
| --- | --- |
| `native-full.mrpack` (full Pakku export) | `b1ab5fd45b3a8ed495a8da1c980586f42da0decb0e1e62c8fa3a15e58eff321a` |
| `pair/client.mrpack` | `ee27e88deb67cbb6eaaf6223e75d247272dd5e945cab3f3abae84150b73b4f32` |
| `pair/server.mrpack` | `02181595e76b2f9bbc8aa520f615eb4528b1d3aab61740b64406a20a4f4537f1` |
| `server.zip` (built by `tools/build-server-zip.py` with Java 21) | `3a9f798529213b57a3a23e0b7021db70de336b22321a0d3369b8e82825b2d7d2` |

`server.zip`: 619 server mods, 1020 entries, 1759.7 MB. Compared with the earlier build-034 pair, expected semantic deltas are Diorama added, the four Xaero mods removed, and newer-HEAD removals (WorldWeaver, Alex's Caves, etc.).

## Dedicated server boot

Fresh extraction of `server.zip` into `/var/opencode-tmp/diorama-20261215/server-run/`, EULA accepted, Java 21 (`/usr/lib/jvm/java-21-openjdk-amd64/bin/java`), `@user_jvm_args.txt` (Xmx8G), exclusive runtime lock held for each boot. Logs are local (`boot1.log`, `boot2.log`).

- Fresh boot: `Done (62.932s)` (mod loading made wall time 357.1s); `save-all flush`, clean `stop`, exit 0 (total 393.3s). World generated (`world/level.dat`, region files).
- Restart on same world: `Done (47.265s)` (wall 339.4s; an earlier start cut off at a 300s wait just before Done was killed and then retried); `save-all flush`, clean `stop`, exit 0 (total 375.0s), all dimensions saved.
- Diorama logged server load OK: `Diorama on the server: players with Diorama see their team (Open Parties and Claims) from any distance`, drawing sharing and visited-land sharing enabled, `Diorama's web map is off`. No crash. Log warnings/errors are the existing baseline mod-mixin/optimizer noise, not a new boot blocker.

## Verification and limits

- Full fence with pinned Ruff 0.17.5 in a temporary uv venv: `check.py --self-test` passed; `check.py` passed (Ruff, export pins/checksums, CSV schemas, Pakku metadata, 56 unit tests).
- Not run: client construction/rendered join, real two-player flight/map use, Diorama #553 frame-pacing measurement, web map, publication gate. This is a structural/boot verification, not gameplay or distribution clearance.

## Receipts

### Receipt - Diorama candidate pair/server.zip identity and map-stack contents

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/diorama-20261215/native-full.mrpack /var/opencode-tmp/diorama-20261215/pair/client.mrpack /var/opencode-tmp/diorama-20261215/pair/server.mrpack /var/opencode-tmp/diorama-20261215/server.zip /var/opencode-tmp/diorama-20261215/server-run/boot1.log /var/opencode-tmp/diorama-20261215/server-run/boot2.log; python3 -c "import zipfile,json; z=zipfile.ZipFile(\"/var/opencode-tmp/diorama-20261215/native-full.mrpack\"); i=json.loads(z.read(\"modrinth.index.json\")); ps=[f[\"path\"] for f in i[\"files\"]]; print(\"native_files\",len(ps),\"diorama\",[p for p in ps if \"diorama\" in p],\"xaero\",[p for p in ps if \"xaero\" in p.lower()]); print(\"native_zip_entries\",len(z.namelist())); n=z.namelist(); print(\"native_overrides\",sum(1 for x in n if x.startswith(\"overrides/\"))); sz=zipfile.ZipFile(\"/var/opencode-tmp/diorama-20261215/server.zip\"); sn=sz.namelist(); print(\"server_zip_entries\",len(sn),\"diorama_mods\",[x for x in sn if \"diorama\" in x.lower()],\"xaero_mods\",[x for x in sn if \"xaero\" in x.lower()])"'
```

Output:

```text
b1ab5fd45b3a8ed495a8da1c980586f42da0decb0e1e62c8fa3a15e58eff321a  /var/opencode-tmp/diorama-20261215/native-full.mrpack
ee27e88deb67cbb6eaaf6223e75d247272dd5e945cab3f3abae84150b73b4f32  /var/opencode-tmp/diorama-20261215/pair/client.mrpack
02181595e76b2f9bbc8aa520f615eb4528b1d3aab61740b64406a20a4f4537f1  /var/opencode-tmp/diorama-20261215/pair/server.mrpack
3a9f798529213b57a3a23e0b7021db70de336b22321a0d3369b8e82825b2d7d2  /var/opencode-tmp/diorama-20261215/server.zip
a9c8af59840167e0c301187780bd753fa607649d33460336413fc676cc39bcec  /var/opencode-tmp/diorama-20261215/server-run/boot1.log
a7ca5a631f9faf7502eb9abf2feab43041701256489bb48dbe7ba3966be2e69d  /var/opencode-tmp/diorama-20261215/server-run/boot2.log
native_files 597 diorama ['mods/diorama-0.14.0+neoforge-1.21.1.jar'] xaero []
native_zip_entries 420
native_overrides 414
server_zip_entries 1020 diorama_mods ['mods/diorama-0.14.0+neoforge-1.21.1.jar'] xaero_mods []
```

### Receipt - Full verification fence with pinned Ruff 0.17.5

- Exit: 0

Command:

```sh
bash -c '/tmp/fence-venv/bin/python -m ruff --version && /tmp/fence-venv/bin/python tools/check.py --self-test && /tmp/fence-venv/bin/python tools/check.py'
```

Output:

```text
ruff 0.17.5
SELF-TEST passed: failing check refused (exit 7), later checks skipped
== ruff ==
All checks passed!
== export pins and checksums ==
export pins and override checksums valid
== csv schemas ==
CSV schemas valid (5 files)
== pakku metadata ==
== unit tests ==
[stderr]
........................................................
----------------------------------------------------------------------
Ran 56 tests in 0.512s

OK
```

### Receipt - Diorama dedicated boot and restart log checks

- Exit: 0

Command:

```sh
python3 -c 'import pathlib,re,hashlib; root=pathlib.Path("/var/opencode-tmp/diorama-20261215/server-run");
for name in ["boot1.log","boot2.log"]:
 t=(root/name).read_text(errors="replace"); clean=re.sub(r"\x1b\[[0-9;]*m","",t); print(name, hashlib.sha256(t.encode()).hexdigest()); print(" entries", len((root/name).read_bytes()));
 for pat in ["Done (", "Saved the game", "All chunks are saved", "Stopping server"]:
  ms=[l for l in clean.splitlines() if pat in l]; assert ms, (name,pat); print(" ",ms[-1][:180]);
 for pat in ["Diorama 0.14.0", "Diorama on the server", "Diorama\x27s web map is off"]:
  ms=[l for l in clean.splitlines() if pat in l]; assert ms, (name,pat); print(" ",ms[0][:180]);
print("world_level_dat", (root/"world/level.dat").stat().st_size, "bytes"); print("regions", len(list((root/"world/region").glob("*.mca"))))'
```

Output:

```text
boot1.log a9c8af59840167e0c301187780bd753fa607649d33460336413fc676cc39bcec
 entries 2615902
  [20:50:54] [Server thread/INFO] [minecraft/DedicatedServer]: Done (62.932s)! For help, type "help"
  [20:51:28] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
  [20:51:29] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (mars): All chunks are saved
  [20:51:29] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
  		Diorama 0.14.0+neoforge-1.21.1 (diorama)
  [20:51:18] [Server thread/INFO] [diorama/]: Diorama on the server: players with Diorama see their team (Open Parties and Claims) from any distance
  [20:51:18] [Server thread/INFO] [diorama/]: Diorama's web map is off (web-map in config/diorama-server.properties)
boot2.log a7ca5a631f9faf7502eb9abf2feab43041701256489bb48dbe7ba3966be2e69d
 entries 1937141
  [21:02:48] [Server thread/INFO] [minecraft/DedicatedServer]: Done (47.265s)! For help, type "help"
  [21:03:20] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
  [21:03:23] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (outer_lands): All chunks are saved
  [21:03:20] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
  		Diorama 0.14.0+neoforge-1.21.1 (diorama)
  [21:03:10] [Server thread/INFO] [diorama/]: Diorama on the server: players with Diorama see their team (Open Parties and Claims) from any distance
  [21:03:10] [Server thread/INFO] [diorama/]: Diorama's web map is off (web-map in config/diorama-server.properties)
world_level_dat 17099 bytes
regions 6
```

