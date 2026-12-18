# December 2026 snapshots and verification (consolidated 2026-12-17)

Consolidated dated snapshot records; each section preserves its original source path and heading anchors. Applies only to the inputs and conditions named in that section.

<!-- consolidated from research/apt-distance-config-2026-12-15.md -->

<a id="apt-adaptive-distance-configs-2026-12-15"></a>
## APT adaptive distance configs — 2026-12-15

Status: shipped in tracked overrides and private inputs; fresh dedicated server boot verified. Player-present behavior not tested.

### What changed

- Added `overrides/config/adaptive_performance_tweaks/view_distance.cfg` and `sim_distance.cfg` (pinned APT 12.10.0 defaults, with `enabled=false` in both). Mirrored the files into the canonical private witness `/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/adaptive_performance_tweaks/` and added both SHA-256 lines to `pakku/full-source/overrides.sha256`.
- **Why:** `research/server-lag-apt-2026-12-15.md` showed APT `adaptive_view_distance` caused continuous 4–10 watch-distance flapping with zero players (200 post-`Done` changes vs 2 with it off). APT also logged a ServerCore simulation-distance conflict (`expected simulation distance to be 6 but found 7`), while ServerCore's tracked config already owns dynamic `VIEW_DISTANCE` and `SIMULATION_DISTANCE`. Disabling both APT distance features leaves ServerCore as the single dynamic owner.
- No other APT features changed; no ServerCore config changes.

### Verification

- Isolated boot on `/var/opencode-tmp/server-lagtest2` with both APT config files from this change, SSRD baseline unchanged, Java 21 `-Xmx8G`, zero players: `Done`, then 120 s samples, save-all flush, clean stop exit 0. `Changing watch distance` post-`Done`: **2** (all to 8 vs baseline 200 cycling 8,7,6,5,4). No `adaptive_view_distance` / `adaptive_simulation_distance` / `expected simulation distance` warning lines.
- Final pack built after `7632255` (39 mod updates): `tools/build-pakku.sh` pair + `tools/build-server-zip.py` server ZIP (618 server mods, 1021 entries, 1767.7 MB). Packed configs confirmed `enabled=false` for both; TryItOut 0.3.0-beta present; no Map Atlases. Fresh extracted server boot under runtime lock: `Done (60.211s)`, saved, clean stop, exit 0; no APT distance warning lines.
- Fence: `tools/check.py --self-test` and `tools/check.py` green.
- Not tested: player-present sessions and client frame pacing under disabled APT, long sessions, in-game ServerCore dynamic distance behavior, client join. Artifacts under `/var/opencode-tmp/apt-fix-20261215/`.

### Receipts

#### Receipt - APT adaptive view and simulation distance disabled — dedicated boot

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/view_distance.cfg /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/sim_distance.cfg /var/opencode-tmp/apt-fix-20261215/boot-both-off.out; cat /var/opencode-tmp/apt-fix-20261215/boot-both-off.json; echo "== Done/save/stop"; grep -aE "Done \(|Saved the game|Stopping server" /var/opencode-tmp/apt-fix-20261215/boot-both-off.out | head -5; echo "== APT distance lines"; grep -aE "Adaptive view distance|adaptive_simulation_distance|adaptive_view_distance|expected simulation distance" /var/opencode-tmp/apt-fix-20261215/boot-both-off.out | head -10 || true; echo "== enabled flags"; grep -nE "^enabled=" /var/opencode-tmp/server-lagtest2/config/adaptive_performance_tweaks/{view_distance,sim_distance}.cfg'
```

Output:

```text
a73f7283431a59f1dcab0129ab2caab38e7e021b54e2158716c8d9a846c6f430  /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/view_distance.cfg
ea13bca91674dd55584569a0b6da3320575c75fc52edd790190e0ef18aadbaf8  /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/sim_distance.cfg
b68066627cdc52fdd74208d82c46fd18c4a5433b61042c6e602637575b6ce464  /var/opencode-tmp/apt-fix-20261215/boot-both-off.out
{
  "done": true,
  "boot_seconds": 360.1,
  "rss_done_mb": 9952.3,
  "samples": [
    {
      "t": 0.0,
      "rss_mb": 9952.3,
      "memavail_mb": 4565.4
    },
    {
      "t": 10.0,
      "rss_mb": 9966.7,
      "memavail_mb": 4517.3
    },
    {
      "t": 20.0,
      "rss_mb": 9969.8,
      "memavail_mb": 4509.2
    },
    {
      "t": 30.0,
      "rss_mb": 10036.6,
      "memavail_mb": 4445.3
    },
    {
      "t": 40.0,
      "rss_mb": 10094.2,
      "memavail_mb": 4374.6
    },
    {
      "t": 50.0,
      "rss_mb": 10119.1,
      "memavail_mb": 4484.9
    },
    {
      "t": 60.0,
      "rss_mb": 10137.3,
      "memavail_mb": 4354.7
    },
    {
      "t": 70.0,
      "rss_mb": 10156.0,
      "memavail_mb": 4192.9
    },
    {
      "t": 80.0,
      "rss_mb": 10157.1,
      "memavail_mb": 4183.4
    },
    {
      "t": 90.0,
      "rss_mb": 10157.0,
      "memavail_mb": 4300.9
    },
    {
      "t": 100.0,
      "rss_mb": 10157.3,
      "memavail_mb": 4302.5
    },
    {
      "t": 110.0,
      "rss_mb": 10157.8,
      "memavail_mb": 4341.0
    }
  ],
  "exit": 0,
  "total_seconds": 488.2,
  "watch_changes_total": 24,
  "watch_changes_post_done": 2,
  "watch_values": {
    "8": 24
  },
  "apt_lines": [
    "\u001b[m[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Initializing Adaptive Performance Tweaks (NeoForge) ...",
    "[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Add new logger config for APTweaks with level INFO ...",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Warning: The log level for APTweaks is set to ALL. This logs all debug information and may cause performance issues. This is expected in a developer environment or during large-scale troubleshooting. To mitigate this, debug mode has been automatically adjusted to info level. Use /aptweaks debug <module> to re-enable debug mode.",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Feature 'items' remains enabled, but mod 'servercore' may overlap with this functionality.",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Feature 'experience_orbs' auto-disabled: mod 'clumps' already handles this functionality.",
    "[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Player login protection enabled (max 60 secs).",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Feature 'spawn' remains enabled, but mod 'servercore' may overlap with this functionality.",
    "[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Register Adaptive Performance Tweaks Feature Registry (common) ...",
    "[22:45:10] [Server thread/INFO] [APTweaks/]: Server starting ...",
    "[22:46:33] [Server thread/INFO] [APTweaks/]: \u2191 Server load changed from NORMAL (avg. 50.0ms) to VERY_HIGH (avg. 253.6ms)",
    "[22:46:43] [Server thread/INFO] [APTweaks/]: \u2193 Server load changed from VERY_HIGH (avg. 253.6ms) to VERY_LOW (avg. 10.8ms)",
    "[22:48:05] [Server thread/INFO] [APTweaks/]: Server stopping ..."
  ],
  "sim_warn": [],
  "rss_max_mb": 10157.8,
  "rss_mean_mb": 10088.4,
  "memavail_min_mb": 4183.4
}== Done/save/stop
[22:45:58] [Server thread/INFO] [minecraft/DedicatedServer]: Done (49.477s)! For help, type "help"
[22:48:00] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
[22:48:05] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
== APT distance lines
== enabled flags
/var/opencode-tmp/server-lagtest2/config/adaptive_performance_tweaks/view_distance.cfg:27:enabled=false
/var/opencode-tmp/server-lagtest2/config/adaptive_performance_tweaks/sim_distance.cfg:25:enabled=false
```

#### Receipt - APT distance configs final pair build + fresh dedicated boot

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/apt-fix-20261215/pair/client.mrpack /var/opencode-tmp/apt-fix-20261215/pair/server.mrpack /var/opencode-tmp/apt-fix-20261215/server.zip /var/opencode-tmp/apt-fix-20261215/final-run/boot.log; echo "== zip configs"; unzip -l /var/opencode-tmp/apt-fix-20261215/server.zip | grep -E "adaptive_performance_tweaks|tryitout|map_atlases" || true; echo "== packed configs"; unzip -p /var/opencode-tmp/apt-fix-20261215/server.zip config/adaptive_performance_tweaks/view_distance.cfg | grep "^enabled="; unzip -p /var/opencode-tmp/apt-fix-20261215/server.zip config/adaptive_performance_tweaks/sim_distance.cfg | grep "^enabled="; echo "== boot"; cat /var/opencode-tmp/apt-fix-20261215/final-run/boot.json; grep -aE "Done \(|Saved the game|Stopping server" /var/opencode-tmp/apt-fix-20261215/final-run/boot.log | head -4; echo "== APT distance lines (expected none when disabled)"; grep -aE "Adaptive view distance|adaptive_simulation_distance|adaptive_view_distance|expected simulation distance" /var/opencode-tmp/apt-fix-20261215/final-run/boot.log | head -5 || true'
```

Output:

```text
b807b35337cb22321b4e6bd141a571e89f51eb46506a6f001f6dab3708ce00bb  /var/opencode-tmp/apt-fix-20261215/pair/client.mrpack
0ab9a321a2d3e485360323f58d11ddae6b7d9ec01d3247c14b8ac1e6c44d5e12  /var/opencode-tmp/apt-fix-20261215/pair/server.mrpack
6c967763b876ae0909b16b6300d0df5aba968207a8f4206ed7831a9985609424  /var/opencode-tmp/apt-fix-20261215/server.zip
46293143e1611aadccc19a023cb281355de1d4a14800f665817b80fa557ccfbc  /var/opencode-tmp/apt-fix-20261215/final-run/boot.log
== zip configs
     2402  1980-01-01 00:00   config/adaptive_performance_tweaks/sim_distance.cfg
     2399  1980-01-01 00:00   config/adaptive_performance_tweaks/view_distance.cfg
   496835  1980-01-01 00:00   mods/adaptive_performance_tweaks-neoforge-1.21.1-12.10.0.jar
   583908  1980-01-01 00:00   mods/tryitout-neoforge-0.3.0-beta.jar
== packed configs
enabled=false
enabled=false
== boot
{
  "done": true,
  "exit": 0,
  "secs": 316.3
}[23:12:18] [Server thread/INFO] [minecraft/DedicatedServer]: Done (60.211s)! For help, type "help"
[23:12:48] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
[23:12:48] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
== APT distance lines (expected none when disabled)
```


<!-- consolidated from research/diorama-map-2026-12-15.md -->

<a id="diorama-map-replacement-2026-12-15"></a>
## Diorama map replacement — 2026-12-15

Status: pack inputs, candidate pair, server ZIP, and dedicated-server boot/restart verified on Debian. Client rendered join, human flight/map use, and frame pacing remain untested (workstation/deferred playtest).

### Comparison and choice

Replaced the Xaero map stack (Xaero's Minimap, Xaero's World Map, Create - Xaero's map, Xaero Train Map) with Diorama 0.14.0 for NeoForge 1.21.1. Diorama is MIT, actively maintained, renders Create trains/contraptions/Aeronautics/Sable craft, and adds radar, waypoints import/export, drawing, server waypoints, and an optional web map (off by default in this boot: `web-map` in `config/diorama-server.properties`). IsoMap was a much smaller minimalist map with no Create integration, no releases, and an open snow-side bug. Map Atlases and 3D Maps remain; Diorama does not replace their held atlas item or framed 3D map extras. JourneyMap had already been removed in `c814948`.

Known upstream risk tracked for later playtest: Diorama perf issue #553 (CaveSight frame spikes during fast flight in large packs); #507/#513 Sable lag was fixed before 0.14.0. No gameplay/perf claim is made from this dedicated boot.

### Pack changes

- `pakku/full-source/pakku.json`: removed `xaeros-minimap`, `xaeros-world-map`, `create-xaeros-map`, `xaero-train-map`; added `diorama-map` as `BOTH` with `update_strategy: NONE`.
- `pakku/full-source/pakku-lock.json`: pinned Diorama Modrinth project `kwpTgbCk`, version `Yy4C9tjR`, file `diorama-0.14.0+neoforge-1.21.1.jar`, size 2,034,910 bytes, SHA-512 `c9467e855560f3c2ceb3630fb254b4fc9828b7c866fb9c4ecf0e9f5fb4e3b230029812edb20ab630b56dcdd0028f54dc26da9f1c076ab2e3836a878339e55f83`; removed the four Xaero lock entries.
- `research/pack-mods.csv`, `research/mod-registry.csv`: updated with the same pin/removal records. No stale `build_mod_registry.py` regeneration was run (its dry run dropped registry licensing columns).
- No tracked config, side-override, defaultconfig, embedded JAR, or external-pin changes.

### Build and artifacts

Canonical `tools/build-pakku.sh` exports the Modrinth profile successfully, then exits 1 in Pakku's serverpack profile because many serverpack CDN downloads fail (`FATAL [serverpack profile] Failed to download './build/.cache/serverpack/mods/...'`; local and historical logs show the same Pakku OkHttp timeout behavior). The pack has no `SERVER` projects and no `server-overrides` (`BOTH` 553, `CLIENT` 44). A full Pakku export native and a `--no-server` export native were compared: identical 597 index files and identical contents for all 420 zip entries (only archive timestamps differed). The candidate pair below was produced by `pakku/project-exports.py` from the saved full native export, the same projection step `build-pakku.sh` runs after export.

| Local artifact under `/var/opencode-tmp/diorama-20261215/` | SHA-256 |
| --- | --- |
| `native-full.mrpack` (full Pakku export) | `b1ab5fd45b3a8ed495a8da1c980586f42da0decb0e1e62c8fa3a15e58eff321a` |
| `pair/client.mrpack` | `ee27e88deb67cbb6eaaf6223e75d247272dd5e945cab3f3abae84150b73b4f32` |
| `pair/server.mrpack` | `02181595e76b2f9bbc8aa520f615eb4528b1d3aab61740b64406a20a4f4537f1` |
| `server.zip` (built by `tools/build-server-zip.py` with Java 21) | `3a9f798529213b57a3a23e0b7021db70de336b22321a0d3369b8e82825b2d7d2` |

`server.zip`: 619 server mods, 1020 entries, 1759.7 MB. Compared with the earlier build-034 pair, expected semantic deltas are Diorama added, the four Xaero mods removed, and newer-HEAD removals (WorldWeaver, Alex's Caves, etc.).

### Dedicated server boot

Fresh extraction of `server.zip` into `/var/opencode-tmp/diorama-20261215/server-run/`, EULA accepted, Java 21 (`/usr/lib/jvm/java-21-openjdk-amd64/bin/java`), `@user_jvm_args.txt` (Xmx8G), exclusive runtime lock held for each boot. Logs are local (`boot1.log`, `boot2.log`).

- Fresh boot: `Done (62.932s)` (mod loading made wall time 357.1s); `save-all flush`, clean `stop`, exit 0 (total 393.3s). World generated (`world/level.dat`, region files).
- Restart on same world: `Done (47.265s)` (wall 339.4s; an earlier start cut off at a 300s wait just before Done was killed and then retried); `save-all flush`, clean `stop`, exit 0 (total 375.0s), all dimensions saved.
- Diorama logged server load OK: `Diorama on the server: players with Diorama see their team (Open Parties and Claims) from any distance`, drawing sharing and visited-land sharing enabled, `Diorama's web map is off`. No crash. Log warnings/errors are the existing baseline mod-mixin/optimizer noise, not a new boot blocker.

### Verification and limits

- Full fence with pinned Ruff 0.17.5 in a temporary uv venv: `check.py --self-test` passed; `check.py` passed (Ruff, export pins/checksums, CSV schemas, Pakku metadata, 56 unit tests).
- Not run: client construction/rendered join, real two-player flight/map use, Diorama #553 frame-pacing measurement, web map, publication gate. This is a structural/boot verification, not gameplay or distribution clearance.

### Receipts

#### Receipt - Diorama candidate pair/server.zip identity and map-stack contents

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

#### Receipt - Full verification fence with pinned Ruff 0.17.5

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

#### Receipt - Diorama dedicated boot and restart log checks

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


<!-- consolidated from research/map-atlases-removal-2026-12-15.md -->

<a id="map-atlases-removal-2026-12-15"></a>
## Map Atlases removal — 2026-12-15

Status: removed from pack inputs; fresh export, server ZIP, dependency scan, and dedicated boot verified on Debian. Client join/playtest not run.

### What changed

- Removed **Map Atlases [Forge] 1.21-7.0.1** (`map_atlases-1.21-7.0.1-neoforge.jar`, Modrinth project `4hwXMFif`, version `ecuMnNO4`, side BOTH, GPL-3.0-only) from `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, `research/pack-mods.csv`, and marked removed in `research/mod-registry.csv`.
- Pinned JAR metadata (`META-INF/neoforge.mods.toml`) shows its only required dependency besides NeoForge/Minecraft is **Moonlight Lib** (`moonlight`, version `[1.21.1-3.6.10,)`, side BOTH). Lock/SHA-512 matched the pinned artifact `28146573…87861b`.
- Dependency scan over all lock projects found **zero** projects requiring `map_atlases`. **Moonlight Lib (`moonlight-1.21.1-3.9.6-neoforge.jar`) is required by 8 retained mods** — Supplementaries, Vista TV, Amendments, Every Compat, MmmMmmMmmMmm, Fast Paintings, Spelunkery, and Labels — so it is retained as a shared library, not a Map Atlases-only dependency. No other library was exclusive to Map Atlases.
- `side-overrides/client/config/immediatelyfast.json` retains `"map_atlas_generation": true`; that is ImmediatelyFast's own per-feature config key, unrelated mod config, and harmless without Map Atlases.
- No tracked override, recipe, config, side-override, or external-pin changes were needed.

### Verification

- Full Pakku export from the canonical private witness inputs succeeded (`native-full.mrpack`, 596 files, no `map_atlases`, Moonlight present) and `pakku/project-exports.py` produced the client/server pair; `tools/build-server-zip.py` produced a 618-mod server ZIP (1019 entries, 1759.0 MB) with no `map_atlases` and with Moonlight.
- Fresh extraction of the server ZIP, EULA accepted, Java 21, `-Xmx8G`, runtime flock held: `Done (77.962s)`, `Saved the game`, clean stop, exit 0 (total 417.7 s). No Map Atlases or missing-dependency error; normal existing pack warnings only.
- Full fence (`tools/check.py --self-test` + `tools/check.py`) run after edits.
- Artifacts under `/var/opencode-tmp/map-atlases-removal-20261215/` (logs, MRPACK pair, server ZIP, boot script). Not run: client rendered join/gameplay, long-running world with existing Map Atlases items removed, publication gates.

### Receipts

#### Receipt - Map Atlases removal build, dependency scan, and fresh dedicated boot

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/map-atlases-removal-20261215/native-full.mrpack /var/opencode-tmp/map-atlases-removal-20261215/pair/client.mrpack /var/opencode-tmp/map-atlases-removal-20261215/pair/server.mrpack /var/opencode-tmp/map-atlases-removal-20261215/server.zip /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log; python3 - <<"PY"
import zipfile,json
z=zipfile.ZipFile("/var/opencode-tmp/map-atlases-removal-20261215/native-full.mrpack"); idx=json.loads(z.read("modrinth.index.json")); ps=[f["path"] for f in idx["files"]]
print("native_files",len(ps),"map_atlases",[p for p in ps if "map_atlases" in p.lower() or "map-atlases" in p.lower()],"moonlight",[p for p in ps if "moonlight" in p.lower()])
sz=zipfile.ZipFile("/var/opencode-tmp/map-atlases-removal-20261215/server.zip"); sn=sz.namelist(); print("server_zip_entries",len(sn),"map_atlases",[x for x in sn if "map_atlases" in x.lower() or "map-atlases" in x.lower()],"moonlight",[x for x in sn if "moonlight" in x.lower()])
PY
grep -aE "Done \(|Saved the game|Stopping server|All chunks are saved" /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log | head -3; grep -aE "All chunks are saved" /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log | tail -1; cat /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.json'
```

Output:

```text
9bc07345f3b2ce36bc9d3e0240858e600c4848be7e6f10aa35c5d6888d2bbc6c  /var/opencode-tmp/map-atlases-removal-20261215/native-full.mrpack
62a093f83598ad856529e153a9986f6371dc46ec669aeaa2d379a1fca0cb4b8f  /var/opencode-tmp/map-atlases-removal-20261215/pair/client.mrpack
6abe13d274652163f153e17e55cb3a5db5748a6a8c7d6679a115960ef4a0f1d8  /var/opencode-tmp/map-atlases-removal-20261215/pair/server.mrpack
40cbdedbac44a9138714913925a2c47761c188b815c9d9c4b8b44d141e6891b6  /var/opencode-tmp/map-atlases-removal-20261215/server.zip
2112c1456803180f486e5d232b71ab417f0fc5bcc9f372955798e8a7510a9750  /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log
native_files 596 map_atlases [] moonlight ['mods/moonlight-1.21.1-3.9.6-neoforge.jar']
server_zip_entries 1019 map_atlases [] moonlight ['mods/moonlight-1.21.1-3.9.6-neoforge.jar']
[22:28:07] [Server thread/INFO] [minecraft/DedicatedServer]: Done (77.962s)! For help, type "help"
[22:28:38] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (world): All chunks are saved
[22:28:38] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (fulgor): All chunks are saved
[22:28:39] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (bedrock): All chunks are saved
{
  "done": true,
  "exit": 0,
  "secs": 417.7
}
```

#### Receipt - Map Atlases dependency scan

- Exit: 0

Command:

```sh
python3 -
```

Output:

```text
lock projects with required dep on Map Atlases: []
lock projects with required dep on Moonlight (8):
  ('supplementaries', 'BOTH', 'supplementaries-1.21.1-4.1.6-neoforge.jar')
  ('vista_tv', 'BOTH', 'vista-1.21.1-6.1.0-neoforge.jar')
  ('amendments', 'BOTH', 'amendments-1.21-2.3.6-neoforge.jar')
  ('every-compat', 'BOTH', 'everycomp-1.21-2.11.64-neoforge.jar')
  ('mmmmmmmmmmmm', 'BOTH', 'dummmmmmy-1.21-2.1.2-neoforge.jar')
  ('fast-paintings', 'BOTH', 'fastpaintings-1.21-1.3.1-neoforge.jar')
  ('spelunkery', 'BOTH', 'spelunkery-1.21.1-0.4.5-neoforge.jar')
  ('labels', 'BOTH', 'labels-neoforge-1.21-2.1.1.jar')
```


<!-- consolidated from research/pack-integration-2026-12-15.md -->

<a id="pack-integration-tailcraft-manned-cannons-photon-hold-2026-12-1516"></a>
## Pack integration — Tailcraft, Manned Cannons, Photon hold (2026-12-15/16)

Status: integrated pair built and dedicated-boot verified; server launch profile captured and analyzed. Client join/gameplay untested.
No publication approval; distribution gate remains blocked. Local artifacts are
under `/var/opencode-tmp/`, outside Git.

### Decisions and inputs

- **Photon Editor held at 2.1.4** on the user's instruction while AeroIE's Photon
  dependency excludes 2.2.x. Verified in `pakku/full-source/pakku-lock.json`:
  Photon Editor `gzevkJbM` is pinned to `photon-neoforge-1.21.1-2.1.4.jar`
  (version `BfedmtpL`, sha512 `05a65123…3498a7`), and AeroIE `5A304hpb` is
  `AeroIE-1.1.0.jar` (`peQmIZcG`). No pack change; no 2.2.x pin exists.
- **Create: Manned Cannons stays at 0.1.5; 2.0.1 retry reproduced the known
  failure.** 2.0.1 (Modrinth `6271Jjkt`, sha512 `d48b94f4…bbc`) failed
  dedicated-server startup: NeoForge enforced its optional dependency range —
  `Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and
  below 0.33 / Currently, openpartiesandclaims is 0.34.1` — so the server never
  reached Done. This matches the hold already recorded in commit `7632255`
  (`- Held Manned Cannons 2.0.1: openpartiesandclaims optional range <0.33 vs
  installed 0.34.1`). Modrinth shows 2.0.1 is still the latest Manned Cannons
  release (5 versions total); OPAC 0.32.7 exists only as an older NeoForge
  1.21.1 build, and scanning all 619 server-mod JARs found no other mod needing
  >0.32.7/0.33 (only `aeroclaims` optional `[0,)`). Downgrading the pack's
  claims mod for an optional addon is rejected; the lock was restored to 0.1.5
  (`gJpN7C6L`, `manned_cannons-0.1.5.jar`, sha512
  `ee6e229f0c5d7fadb4b98929edabd5c35bc0b057dbae6c234024b76970d3f6b74ae1c11d846fa97fda848f85907cb209803b5cc5f4008a38728c513f928bfe7d`,
  required `B3pb093D`, `9sJ2Gcnx`, `GWp4jCJj`, 104,198 bytes), restoring HEAD's
  lock exactly, and the registry CSVs were regenerated. Boot verification of
  the rolled-back build is below.
- **Tailcraft integrated** on user approval after reviewing the isolated test
  record (`research/tailcraft-test-2026-12-15.md`). Embedded JAR on both sides:
  `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` from private source build
  `/home/debian/.t3/projects/tailcraft` at HEAD
  `c00a0c7354ba0f444f3b4a73eb6d45381babfb52` (upstream RefinedChicken/tailcraft
  `31328bf18bc54f8b42b27efbeb6e23624eea9c80`); sha256
  `c6695c70817eea09f21e7c8667e03d3c31e19b445d6d92c70ce91adc7eb8c466`, sha512
  `89cb86ee8d8958af1be407449f27cc1e93a088c39eef4b1b5fe076c47b5c185866800fafde0ccfc00a5b4fabaaae5f33ce940fcd50a0f5d740b0f841f6fa64b5`,
  45,860,786 bytes. BSD-3-Clause; JAR embeds `META-INF/LICENSE-tailcraft.txt`
  and `META-INF/TAILCRAFT-NOTICES.txt`. Added `licenses/Tailcraft-BSD-3-Clause.txt`
  (sha256 `733b3ccf…c0da`), notice entry in `licenses/OVERRIDE-NOTICES.md`
  (tracked and private), `export-pins.json` embedded sha512, `overrides.sha256`
  line, private mirror JAR/license, and registry rows in both CSVs. Server
  auto-creates `config/tailcraft.json` (enabled true) and
  `config/tailcraft/server.key` on first boot; no per-server address/key is
  committed. Known limitation from the isolated test: helper tunnels TCP only,
  so Sable's separate UDP authentication cannot traverse a Tailcraft address.
  Client GUI join and live lower-permission denial remain untested; isolated
  single-player/LAN sharing, TCP tunnel ping, restart stability and UDP gap are
  recorded in the test record.
- User also requested the queued server boot profile; results are below. No
  shipped config was changed for profiling (test copy only).

### Builds and hashes

Built from the private witness `/var/opencode-tmp/diorama-20261215/private` with
`run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar` (rolled-back pair at
`/var/opencode-tmp/integration-retry-20261215/`); an earlier 2.0.1 pair built in
`/var/opencode-tmp/integration-20261215/` failed startup as above and is not a
candidate. Both MRPACK profiles contain `manned_cannons-0.1.5.jar`, the embedded
Tailcraft JAR and Tailcraft license.

- `client.mrpack` — 660 files, 48,463,019 bytes, sha256
  `32c201e9453aa4d397619a3b9dab6fe3a8cf34c4e18a4da8e3205d633b1bd9a8`
- `server.mrpack` — 615 mod files, 48,440,772 bytes, sha256
  `ce7ee3f4c5634b91cccf6093d9f96857163066bf86fbc418483e917fc1ff2e07`
- `server.zip` — 619 server mods, 1,023 entries, 1,813,542,316 bytes, sha256
  `37b65edecf1cdc4f35215bf857836f5d0b6934bd60865f23aeac97d6a6caaebb`

Registry CSVs regenerated (785 registry rows, 667 pack rows); `tools/check.py`
self-test and full fence passed.

#### Receipts

#### Receipt - Manned Cannons 2.0.1 boot failure

- Exit: 0

Command:

```sh
bash -c 'grep -nE '"'"'Failed to start|Mod manned_cannons only supports|Currently, openpartiesandclaims'"'"' /var/opencode-tmp/integration-20261215/server.out'
```

Output:

```text
2316:[00:07:51] [main/FATAL] [ne.ne.fm.ModLoader/CORE]: Error during pre-loading phase: Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
2317:Currently, openpartiesandclaims is 0.34.1
2335:	Failure message: Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
2336:		Currently, openpartiesandclaims is 0.34.1
2394:[00:07:51] [main/ERROR] [minecraft/Main]: Failed to start the minecraft server
2396:	- Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
2397:	  Currently, openpartiesandclaims is 0.34.1
```


#### Receipt - integrated pair build after Manned Cannons rollback (Tailcraft + Manned 0.1.5)

- Exit: 0

Command:

```sh
bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/integration-retry-20261215/pair
```

Output:

```text
/home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar: OK
export pins and override checksums valid
.pakku/client-overrides/config/immediatelyfast.json: OK
.pakku/client-overrides/config/moreculling.toml: OK
.pakku/client-overrides/options.txt: OK
.pakku/overrides/config/chunksmith/config.json: OK
.pakku/overrides/config/create_connected-common.toml: OK
.pakku/overrides/config/modernfix-mixins.properties: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_amber_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_aqua_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_beige_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_coral_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_forest_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_ginger_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_indigo_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_maroon_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_mint_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_navy_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_olive_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_rose_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_slate_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_tan_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_teal_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_verdant_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/pack.mcmeta: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/ambush/loot_table/chests/illager_cannon_loot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/bedouin_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/black_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/black_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/blank_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/blue_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/blue_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/brown_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/brown_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/channel_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/creeper_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/cyan_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/cyan_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/diamond_crossbeams.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/diamond_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/dreamcatcher_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/eagle_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/golden_crossbeams.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/golden_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/golem_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/gray_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/gray_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/green_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/green_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/hope_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/indlu_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/iron_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_bedouin_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_indlu_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_shamiyana_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_tepee_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_blue_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_blue_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_gray_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_gray_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/lime_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/lime_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/magenta_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/magenta_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/magic_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/obsidian_crossbeams.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/obsidian_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/orange_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/orange_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/pink_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/pink_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/purple_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/purple_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/radial_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/rain_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/red_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/red_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/rigid_dirt.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/shamiyana_section2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/space_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/stone_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/sun_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/triforce_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/wedge_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/white_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/yellow_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/yellow_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/yurt_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/zigzag_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/rocketnautics/recipe/splashing/crushed_raw_titanium.json: OK
.pakku/overrides/config/openloader/packs/sound-of-steam-texture-alias/haunted_whistle_particle.png: OK
.pakku/overrides/config/openloader/packs/sound-of-steam-texture-alias/pack.mcmeta: OK
.pakku/overrides/config/servercore/config.yml: OK
.pakku/overrides/config/servercore/optimizations.yml: OK
.pakku/overrides/config/spark/config.json: OK
.pakku/overrides/config/sparsestructures.json5: OK
.pakku/overrides/config/tectonic.json: OK
.pakku/overrides/defaultconfigs/create-server.toml: OK
.pakku/overrides/defaultconfigs/create_submarine-server.toml: OK
.pakku/overrides/mineaeronatics-licenses/Create-Connected-AGPL-3.0.txt: OK
.pakku/overrides/mineaeronatics-licenses/GPL-3.0.txt: OK
.pakku/overrides/mineaeronatics-licenses/LGPL-3.0.txt: OK
.pakku/overrides/mineaeronatics-licenses/OVERRIDE-NOTICES.md: OK
.pakku/overrides/mineaeronatics-licenses/ServerCore-MIT.txt: OK
.pakku/overrides/mineaeronatics-licenses/SparseStructures-MIT.txt: OK
.pakku/overrides/mineaeronatics-licenses/Tailcraft-BSD-3-Clause.txt: OK
.pakku/overrides/mods/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar: OK
.pakku/overrides/mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar: OK
.pakku/overrides/config/mods_optimizer/mods-database-override.json: OK
.pakku/overrides/config/create_fantasizing-server.toml: OK
.pakku/overrides/config/createnuclear-server.toml: OK
.pakku/overrides/config/electroenergetics-server.toml: OK
.pakku/overrides/config/thaumaturge-common.toml: OK
.pakku/overrides/config/sable-common.toml: OK
.pakku/overrides/config/sable-server.toml: OK
.pakku/overrides/config/simulated-server.toml: OK
.pakku/overrides/config/adaptive_performance_tweaks/sim_distance.cfg: OK
.pakku/overrides/config/adaptive_performance_tweaks/view_distance.cfg: OK
.pakku/overrides/config/aeronautics-server.toml: OK
.pakku/overrides/config/createpropellers-server.toml: OK
.pakku/overrides/config/offroad-server.toml: OK
.pakku/overrides/config/sablefloaters-common.toml: OK
.pakku/overrides/config/cablecars-server.toml: OK
.pakku/overrides/config/sable_beyond/common.json: OK
.pakku/overrides/config/sable_beyond/dynamic-mass.json: OK
.pakku/overrides/config/sable_beyond/entity-mass.json: OK
.pakku/overrides/config/sable_beyond/neoforge-compatibility.json: OK
.pakku/overrides/config/sable_beyond/other.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aerocables/recipe/ae_cable.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aerocompact/recipe/small_airplane_engine.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_coal_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_copper_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_diamond_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_emerald_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_gold_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_iron_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_lapis_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_redstone_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/bigtires/recipe/motorcycle_wheel_mount.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/cutting/rocket_pod_breech_cast_mould.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/cutting/rocket_pod_rail_cast_mould.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/cutting/twin_autocannon_barrel_cast_mould.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/munition/rocket/rocket_fuzing.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cmpackagecouriers/recipe/deploying/jar_plane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/mixing/dough_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/sandpaper_polishing/polished_rose_quartz_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_copper_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_gold_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_iron_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_zinc_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/galosphere/crushed_raw_silver_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/wheat_flour_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_creative_assembly/recipe/creative_thruster.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_creative_assembly/recipe/creative_vector_thruster.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/createdeco/recipe/placard.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/createfood/recipe/brewinandchewin/fermenting/vinegar_from_fermenting.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/createtreadmill/recipe/maid_motor.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/cherry_cream_soda.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/escargot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/passion_aloe_nectar.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/pickerelweed_juice.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/pike_with_beetroot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/slabdish.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/autumnity/cooking/foul_soup.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/culturaldelights/cooking/eggplant_parmesan_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/culturaldelights/cooking/poached_eggplants.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/drinks/liveroot_beer.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/drinks/trollber_chutney.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/meals/aurora_ice_cream.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/misc/meef_wellington.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/farmersdelight/corn_chowder.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/farmersdelight/melon_lime_glazed_chicken.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/neapolitan/cooking/adzuki_curry.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/neapolitan/cooking/adzuki_stew.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/dragonsteel/recipe/star_alloy_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/dragonsteel/recipe/star_alloy_block_to_ingot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/dungeonsdelight/recipe/integration/aether/smoker/ae_cooked_marbled_meat_from_smoking.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/framed_glass.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/framed_glass_pane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/glass_shard.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/shingles.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/stool.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/framed_glass.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/framed_glass_pane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/glass_shard.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/shingles.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/stool.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/corundum.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/corundum_cluster.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/corundum_pane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/crystal_lamp.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/waxed_corundum.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/justenoughbreeding/recipe/transformation/netherexp/false_carcass.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/minecraft/recipe/dough.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/moretraffic/recipe/light.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/cooking/iron_nugget_from_iron_scrap.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/cooking/iron_nugget_from_iron_scrap_blasting.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/igneous_reeds_orange_dye.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/stonecutting/from_pale_soul_slate/indented.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/warphopper_fur_paper.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/pack.mcmeta: OK
.pakku/overrides/config/mixinhelper.json: OK
.pakku/overrides/config/mineaero_core-common.toml: OK
.pakku/overrides/mods/mineaero_core-0.1.0.jar: OK
.pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar: OK

❯❯❯ [modrinth profile] exported to './build/modrinth/W10 full candidate-0.1.0.mrpack' (45.4 MB) in 2s
❯❯❯ [serverpack profile] exported to './build/serverpack/W10 full candidate-0.1.0.zip' (1.2 GB) in 2m 10s
[stderr]
WARNING: A restricted method in java.lang.System has been called
WARNING: java.lang.System::load has been called by com.sun.jna.Native in an unnamed module (file:/home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar)
WARNING: Use --enable-native-access=ALL-UNNAMED to avoid a warning for callers in this module
WARNING: Restricted methods will be blocked in a future release unless native access is enabled
```


#### Receipt - integrated server zip after Manned Cannons rollback

- Exit: 0

Command:

```sh
python3 tools/build-server-zip.py --source /var/opencode-tmp/integration-retry-20261215/pair/server.mrpack --output /var/opencode-tmp/integration-retry-20261215/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java
```

Output:

```text
/var/opencode-tmp/integration-retry-20261215/server.zip: 619 server mods, 1023 entries, 1813.5 MB
```


### Dedicated boot and launch profile results

- Fresh extracted `server.zip` under `/var/opencode-tmp/integration-retry-20261215/server-run2` booted on Java 21 with `-Xmx8G` under the runtime flock: reached `Done` (57.939s), created `config/tailcraft.json` and `config/tailcraft/server.key`, started the helper, and stopped cleanly (exit 0).
- Spark launch profiler captured with ModernFix launch profiling enabled in the test copy only (not shipped): `/var/opencode-tmp/integration-retry-20261215/server-run2/spark-modernfix/profile-launch-2026-12-16_00.38.37.sparkprofile`.
- Profile analysis: the largest single mod-associated costs in the fresh-world boot were C2ME/DFC worldgen (`ImprovedNoise.noise` 53.6s + noise mixins 10.1s), Geology/Tectonic terrain sampling (~21s), Mixin class transformation (~45s), Sable block-state property loading (~9s), and resource-path regex/validation (~50s sampled, including RandomOptimization's resource-index scan). Full boot time is dominated by shared classloading/data reload work rather than one mod.
- Runtime profiles from the earlier pre-APT build showed VMP entity tracking, C2ME chunk-system wait, Sable physics, Better Caves worldgen, Railways Untold, and Chunksmith LOD as the largest mod-associated costs during saturated player-present ticks; APT view-distance flapping was disabled in `1208ad6`.
- Not run: client join/gameplay after Tailcraft integration; full end-to-end Tailcraft client tests; publication gates.


### Workstation single-player smoke (2026-12-16, preliminary client only)

After the main menu (27m47s under workstation paging at 12 GB heap; not representative), the user clicked Create New World and the world reached gameplay on the preliminary `client-with-aero.mrpack` (48,532,047 bytes; predates the final redundancy cleanup and is not the final `client.mrpack`):

- `saves/New World/` created (3 MB); Sable physics pipelines started for all dimensions; player `Crunchmybeloved` joined at `(138.5, 78.0, -87.5)`.
- ModernFix: "Time from main menu to in-game was 317.042 seconds" and "Total time to load game and open world was 1978.52 seconds" (includes ~4.7 min Create World screen datapack load).
- No crash report, no OOM, no disconnect at last read (03:49:11Z). Non-fatal: one 42.5 s first-tick/modernfix watchdog warning around EMI recipe plugin reload, Simple Voice Chat reconnects, EMI `ModItems` ClassNotFoundException during repair-recipe registration, Tectonic fabric overlays metadata, Paxi duplicate-pack, LMFT broken tags, Epic Fight webserver ConnectException, missing Ars Nouveau `doc_data.json`.
- Memory: ~3.06 GB available and ~49.9 GB committed of 31.9 GB physical RAM on the workstation; 14 GB heap not safe with user apps open.
- Untested: F3 readout, server join, Sable UDP authentication, final client `.mrpack` import/playtest. No GUI automation was used during this world test; Prism and Minecraft were left running on the user's desktop.

#### Follow-up: world first tick stalled (preliminary client)

At 03:58–04:03Z the same preliminary single-player world stalled on its first integrated-server tick (ModernFix watchdog: 708 s growing to 939 s by 04:02:32; "Back to Game" appeared to do nothing). Thread dump: `StreamsReflowing` waiting on structure planning near `(-22, 2658)`; Server thread in `Railways Untold VillageLayoutPredictor.computeLayout` → structure template read → `brewinandchewin` `BnCDataFixer.updateWithFixers`. EMI reload finished after 808 s; player connected, no crash report, log 7.85 MB. This preliminary client predates the final redundancy cleanup, so final-pack reproduction/retest is pending.

#### Follow-up: re-entry heap exhaustion (preliminary client)

After quitting to the menu (04:03:59–04:04:16) and re-entering (~04:14:10), the preliminary client spent 04:15:30–04:16:56 creating Sable physics pipelines, joined 04:18:07, and ModernFix reported 340 s menu→in-game / 2001.5 s total. `jcmd` showed ZGC heap 12288M/12288M used; Metaspace 1.08 GB; AllTheLeaks at 04:20:58 warned 90% memory with IntegratedServer, LocalPlayer, ServerPlayer, 23 ServerLevels, LevelChunk retained. Watchdog 40 s tick (04:20:16); "Can't keep up! Running 201941ms or 4038 ticks behind" (04:22:42); server thread in Cable Cars `GondolaConstraintManager.schedule/restoreGondolas`. No crash report; workstation had 3.17 GB RAM free / 52.3 GB commit. Full second-load behavior on final pack remains untested.


<!-- consolidated from research/cablecars-railways-removal-2026-12-16.md -->

<a id="create-cablecars-railways-untold-removal-2026-12-16"></a>
## Create Cablecars + Railways Untold removal — 2026-12-16

Status: removed from pack inputs; candidate pair rebuilt on top of the seven-mod addition commit `841f690`; fresh dedicated boot, restart persistence, and a workstation client join were tested. **The client join session ended in a server watchdog crash (`HostileSkies` Lookout sub-level + Sable entity collision), so gameplay verification is not clean** — details below. No publication approval; distribution gate remains blocked.

### What changed

- Removed **Railways Untold 1.2.2** (`railwaysuntold-1.21.1-neoforge-1.2.2.jar`, Modrinth `R7r9n6Wu`, version `guWxFvi4`, side BOTH, sha512 `36f7f2f6…e308`, sha1 `a6ca8ffa…07a48`, 1,725,755 bytes) from `pakku/full-source/pakku.json` and `pakku/full-source/pakku-lock.json`.
- Removed **Create Cablecars 1.1.2** (`cablecars-1.1.2.jar`, CurseForge project `1691619`, CF file `9849211`, side BOTH, sha512 `3b910053…93f8`, sha1 `ccc90e05…0a7`, 2,120,554 bytes) from `pakku/full-source/export-pins.json` external refs.
- Removed the tracked and private `overrides/config/cablecars-server.toml` and its `.pakku/overrides/config/cablecars-server.toml` mirror line from `pakku/full-source/overrides.sha256`.
- Updated `research/mod-registry.csv` rows to removed and dropped both rows from `research/pack-mods.csv` (CSV written through Python's CSV writer).
- Kept Create Steam 'n' Rails (`railways-0.3.0-beta.2+neoforge-mc1.21.1.jar`), which is a separate mod. No retained JAR in the server set declares a dependency on either removed mod (checked all `mods.toml`/`neoforge.mods.toml` and lock dependency lists). This also removes `create_railways_navigator` (already removed earlier) and `railways`-adjacent references remain only for Steam 'n' Rails.
- Preserved the seven additions from commit `841f690` (Exposure: Polaroid 1.1.6, Scholar 1.2.11, Horseman 1.5.15, Chalk 2.0.6, Chalk: Chars 1.0.1, Sooty Chimneys 1.3.5, Thief 1.2.7).

### Candidate artifacts (2026-12-16)

Built with `tools/build-pakku.sh` from `/var/opencode-tmp/diorama-20261215/private` using the pinned Pakku 1.5.0 JAR; local artifacts are under `/var/opencode-tmp/cable-rail-removal-20261216/` (outside Git).

- Client MRPACK: 48,468,005 bytes, SHA-256 `46b6582d30edc139ba3938e5967192746d84545c1f0e38a8036e6a53e5cb944c`, 658 mod files.
- Server MRPACK: 48,445,296 bytes, SHA-256 `6664208d38d83cd606776982d482af12f314c57e716ddc37b03622d45aed5ac1`, 612 mod files.
- Server ZIP: 1,790,850,337 bytes, SHA-256 `7d2eb7cf2d3473d407e6140139ac9b168cdd19474e89cbe3df1027af2ecd1770`.
- Pair inspection (`pair-check.receipt`): `cablecars` and `railwaysuntold` absent from both `modrinth.index.json` and override entries; Cablecars config absent; Steam 'n' Rails `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar` present; all seven additions present on both sides.

### Verification

#### Dedicated server, fresh world (boot 1)

- Full receipt/log: `/var/opencode-tmp/cable-rail-removal-20261216/timeline.txt`, `server.out` (copied to `boot1-crash.out`), `crash1.txt`.
- Launch gate `MemAvailable` 12,657,360 kB. `Done (81.855s)` at 12:42:55Z; Tailcraft ready at 12:43:05Z; TCP+UDP 25565/24454 listening; helper RSS ~27 MB. Host had ~3.6 GB available while Java RSS reached ~10.6 GB (inside the 11 GiB gate only at launch).
- Server loaded the expected mod set (658 client JARs; Cablecars and Railways Untold absent; Steam 'n' Rails and all seven additions present). No Tailcraft or removal-related boot exceptions.
- `online-mode=false` was used only on the isolated local test copy; production default remains `online-mode=true` in the server ZIP. The test server temporarily had whitelist enabled; the Windows client's offline UUID (`90519b34-…`) did not match the whitelist entry (`ffd60dc0-…`), so the test operator disabled `white-list` for this isolated test (`05:25:13Z`). This is not a pack change.
- **First registered join succeeded**: client connected over LAN `192.168.0.71:25565` at 05:26:14Z; Login Protection validated after 5 s; Sable `UDP authentication complete` for `/192.168.0.209` at 05:26:28Z; Chunksmith hello arrived with no LOD renderer; SSRD requested 128 chunks; no missing-mod/Sable-UDP failures.
- One server tick stall at initial join: `Can't keep up! Running 51034ms or 1020 ticks behind` at 05:27:21Z (during initial chunk generation/login).
- **Live session later ended in a server crash**: server tick stopped ~05:33:15Z; Watchdog reported `A single server tick took 180.00 seconds` and `ServerHangWatchdog detected that a single server tick took 180000000.00 seconds` at 05:36:15Z; process exited 05:36:30Z (not a clean stop). Crash report: `/var/opencode-tmp/cable-rail-removal-20261216/server-run/crash-reports/crash-2026-12-16_05.36.17-server.txt` (copied to `crash1.txt`). Server thread stack: `ServerLevel.tick → ItemEntity.tick → Entity.move → Sable redirect collideRedirect → SubLevelEntityCollision.collide → LocoNautics skipCutBlocks → LevelAccelerator.getBlockState → LevelChunkSection.getBlockState → PalettedContainer.get` (RUNNABLE). Crash snapshot shows a HostileSkies raid sub-level `Lookout` (uuid `a1735f7e-f5ed-4b16-89df-81bbd928f9b0`, center `-66.69,117.91,-338.16`, `bodyValid=true`, added at tick 54001); HostileSkies spawned the Lookout raid at 05:30:02Z. This points to a Sable/LocoNautics/HostileSkies entity-collision stall rather than the removed mods, but was not isolated further; no fix was attempted.
- Workstation client side (separate agent): menu reached in 765.841 s, 778 mods footer, no Cablecars popup and no FTB/WorldWeaver screens; mod list matched; first join loaded terrain; after respawn at `39.34, 69.88, -360.50` (river biome) F3 showed 31 fps at 99% heap (`14228/14336 MB`, +309 MB/s allocation), no client crash/OOM. Client timed out (`Client disconnected with reason: Timed out`) at 05:35:15Z because the server was already stalled, and got `Connection refused` when it later tried to rejoin the dead server. Second-load (quit-to-title/rejoin) and single-player tests were not completed.

#### Dedicated server, restart (boot 2)

- Receipt/log: `/var/opencode-tmp/cable-rail-removal-20261216/timeline-restart.txt`, `server-restart.out`, `server-restart.exit`.
- Gate `MemAvailable` 14,230,156 kB. `Done (40.458s)` at 13:46:04Z; Tailcraft ready at 13:46:13Z; clean stop exit 0 at 13:46:22Z; HostileSkies `Saved 0 raid(s)`; no watchdog/crash. Restart persisted world, configs, and Tailcraft helper address/key setup; confirms the crash was tied to the live Lookout/entity collision, not a boot-time failure.

#### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid.
- Fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py --self-test && ... tools/check.py`): passed before the final record edit; rerun after this edit.

### Known limits / follow-ups

- Client join was verified once; second-load/rejoin and single-player were skipped and the session crashed on the server watchdog. Do not call the pair gameplay-clean.
- The crash is likely an existing Sable + LocoNautics + HostileSkies interaction exposed by a hostile airship spawn; isolate/reproduce separately before relying on long survival sessions. EMI also logged `ClassNotFoundException: com.blackgear.vanillabackport.common.registries.ModItems` while registering repair recipes on the client (non-fatal; unrelated to the removed mods, worth a separate check).
- Distribution gate remains blocked; these are private candidate inputs only.


<!-- consolidated from research/chipped-removal-2026-12-16.md -->

<a id="chipped-purge-athena-removal-and-everycompat-rechiseled-blacklist-2026-12-16"></a>
## Chipped purge, Athena removal, and EveryCompat Rechiseled blacklist — 2026-12-16

Status: Chipped and its Chipped-only library Athena are removed from pack inputs; EveryCompat is configured to skip Rechiseled modules. Fresh export, server ZIP, dependency scan, and dedicated boot verified on Debian. Client join/playtest not run.

### What changed

- Removed **Chipped 4.0.2** (`chipped-neoforge-1.21.1-4.0.2.jar`, Modrinth project `BAscRYKm`, version `eqVowbGc`, side BOTH) and **Athena 4.0.6** (`athena-neoforge-1.21.1-4.0.6.jar`, Modrinth project `b1ZV3DIJ`, version `dJgL278E`, side BOTH, MIT) from `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, and `research/pack-mods.csv`; both are marked removed in `research/mod-registry.csv`.
- Dependency check found no retained mod requiring Chipped or Athena. Athena is Chipped's connected-textures library and was removed as Chipped-only; Resourceful Lib and other shared libraries remain for their other dependents.
- Added tracked `overrides/config/everycomp-hazardous.toml` (mirrored to the private `.pakku/overrides/config/everycomp-hazardous.toml`, checksum updated in `pakku/full-source/overrides.sha256`, SHA-256 `be1788a88766237b2dd56cb7534877a3ef0132d90ca42346be53f56d3f86dbc7`). It sets EveryCompat's module blacklist to `["rechiseled"]`; EveryCompat filters modules by the target mod id (`chipped` and `rechiseled`). With Chipped purged from the pack, only Rechiseled needs the blacklist entry.
- Updated `research/candidate-trials/build_mod_registry.py` and regenerated the tracked mod lists; no hand-written CSV edits.

### Verification

- Canonical Pakku pair export succeeded from the private witness inputs; `tools/build-server-zip.py` produced a 614-mod server ZIP (1019 entries, 1793.3 MB). Neither the pair nor the ZIP contains Chipped or Athena paths.
- Fresh extraction of the server ZIP, EULA accepted, Java 21, runtime flock held, fresh world: `Done (85.176s)`, world chunks saved, clean stop, exit 0 (~341 s total). The shipped server config has `blacklist = ["rechiseled"]`.
- EveryCompat module registration log lists Another Furniture, Bountiful Fares, Create, Create: Storage, Dawn Of Time, Farmer's Delight, Friends&Foes, Functional Storage, Handcrafted, Macaw's Bridges/Fences/Roofs/Windows, Quark, Storage Delight, Storage Drawers, and VanillaBackport — no Chipped or Rechiseled modules. `athena` is absent from the log; the only `chipped` string matches are the local scratch directory path `/var/opencode-tmp/chipped-removal-20261216/`.
- Full fence (`tools/check.py --self-test` + `tools/check.py`) run after edits; result in the fence receipt below.
- Not run: client rendered join/gameplay, performance measurement after removal, existing-world migration for removed Chipped blocks/items, publication gates.

### Receipts

#### Receipt - Chipped/Athena pair export and server ZIP build

- Exit: 0

Commands:

```sh
bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/chipped-removal-20261216/pair
python3 tools/build-server-zip.py --source /var/opencode-tmp/chipped-removal-20261216/pair/server.mrpack --output /var/opencode-tmp/chipped-removal-20261216/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java
```

Key output:

```text
server.zip: 614 server mods, 1019 entries, 1793.3 MB
```

#### Receipt - Chipped/Athena removal dedicated boot and artifact verification

- Exit: 0

Commands (abbreviated; full log in local `/var/opencode-tmp/chipped-removal-20261216/receipts.md`):

```sh
sha256sum /var/opencode-tmp/chipped-removal-20261216/pair/client.mrpack /var/opencode-tmp/chipped-removal-20261216/pair/server.mrpack /var/opencode-tmp/chipped-removal-20261216/server.zip
```

Output:

```text
4e0cc3c6bdf381d449a750d17a09f55d639b4f044f5baeba729c18a94ea8e493  /var/opencode-tmp/chipped-removal-20261216/pair/client.mrpack
9df02e228d93b94e29f23e7457aa845ca7cfa1181582186ea5eae5bddbf48f2d  /var/opencode-tmp/chipped-removal-20261216/pair/server.mrpack
b69550473c2c3cc6fe3f03917bab32a05a14f56050ceeaf858b7b65556dd2ed3  /var/opencode-tmp/chipped-removal-20261216/server.zip
server-run mods: no chipped/athena jars
[02:15:29] [Server thread/INFO] [minecraft/DedicatedServer]: Done (85.176s)! For help, type "help"
exit=0
server_zip_entries 1019 chipped_or_athena []
client.mrpack files 655 chipped_or_athena []
server.mrpack files 610 chipped_or_athena []
```

EveryCompat modules logged during that boot:

```text
Another Furniture @ everycomp
Bountiful Fares @ everycomp
Create @ everycomp
Create: Storage @ fxntstorage
Dawn Of Time @ everycomp
Farmer's Delight @ everycomp
Friends&Foes @ everycomp
Functional Storage @ everycomp
Handcrafted @ everycomp
Macaw's Bridges @ everycomp
Macaw's Fences and Walls @ everycomp
Macaw's Roofs @ everycomp
Macaw's Windows @ everycomp
Quark @ everycomp
Storage Delight @ everycomp
Storage Drawers @ everycomp
VanillaBackport @ everycomp
```

#### Receipt - fence after Chipped/Athena edits

- Exit: 0

Command:

```sh
PATH=/var/opencode-tmp/venv/bin:$PATH python3 tools/check.py --self-test && PATH=/var/opencode-tmp/venv/bin:$PATH python3 tools/check.py
```

Output:

```text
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
Ran 56 tests in 0.520s

OK
```


<!-- consolidated from research/client-fixes-2026-12-16.md -->

<a id="client-smoke-fixes-configs-backported-spellbooks-2026-12-16"></a>
## Client smoke fixes — configs + Backported Spellbooks — 2026-12-16

Status: private candidate inputs updated, fenced, built, and fresh-dedicated-boot
verified. Workstation client smoke retest requested for the exact new client archive;
results not yet reported. No publication approval; distribution gate remains blocked.

### What changed

#### 1. Backported Spellbooks 0.1.2 removed

The 13:06 workstation smoke log (`mineaeronatics-train-smoke`) showed five EMI
repair-recipe failures with the same cause:

```text
java.lang.NoClassDefFoundError: com/blackgear/vanillabackport/common/registries/ModItems
  at backportedspellbooks@0.1.0/...ModExtendedWeaponTiers.java:22
  at ...ModExtendedArmorMaterials.java:32
  at ...emi...VanillaPlugin.addRepair(...)
```

Installed `VanillaBackport-neoforge-1.21.1-1.2.2.jar` moved the class to
`com/blackgear/vanillabackport/common/registries/items/ModItems.class`.
`backportedspellbooks-0.1.2.jar` (CurseForge project 1543731, file 8158731) was
checked against the CurseForge files API: 0.1.2 (2026-05-28) is still the newest
file. No retained JAR declares a dependency on `backportedspellbooks` (scanned
all 600+ server JARs' `mods.toml` metadata; 0 hits).

- Removed the external pin `mods/backportedspellbooks-0.1.2.jar` from
  `pakku/full-source/export-pins.json`.
- Added the removal to `research/candidate-trials/build_mod_registry.py` and
  regenerated `research/mod-registry.csv` / `research/pack-mods.csv`
  (pack 651 = lock + external refs + embedded; 651 expected rows).
- Pair check confirms the JAR is absent from both MRPACKs and `server.zip`.

#### 2. Generated configs canonicalized; YAMO structure scan disabled

The client smoke showed FML rewriting seven configs on the workstation instance
(quark, mineaero_core, create_connected, thaumaturge, electroenergetics,
aeronautics, create_fantasizing). Replaced tracked overrides with the exact
canonical files emitted by the pinned JARs during the fresh server boot
(`/var/opencode-tmp/macos-optional-20261216/server3-run/config`), preserving all
configured values; old custom balance provenance comments were dropped because
FML treats them as obsolete file format. Added the two previously-unshipped
generated files:

- `overrides/config/quark-common.toml` (canonical).
- `overrides/config/yammo-common.toml` with `lazyDFU = true`,
  `autoStructureUpgrade = false`, `asyncStructureUpgrade = false`,
  `displayStructureUpgradeMessage = true`, `fixMemoryIssues = true`,
  `removeFunctionDatapacks = []`. The `autoStructureUpgrade = false` gate stops
  YAMO's synchronous "15,305 structures" join scan that coincided with the
  42.3s/40.0s server tick stalls in the smoke run. With async=false and lazy
  auto-scan off, the auto structure-scan path is skipped (verified in the pinned
  1.0.6 JAR: `StructureTemplateCache` defers upgrade to the
  `autoStructureUpgrade`/`asyncStructureUpgrade` gates; `runScanSync` requires
  `!asyncStructureUpgrade` but is reached only from a started scan).

Updated `pakku/full-source/overrides.sha256` and synced the private mirror
`/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/`. Canonical values
were otherwise unchanged (diff only comments/existing generated keys).

#### 3. Issues resolved by earlier removals / left as known noise

- ExMI Rechiseled plugin failure `NoClassDefFoundError:
  com/supermartijn642/rechiseled/chiseling/ChiselingRecipes` was an old ExMI
  integration compiled against a different Rechiseled package. Rechiseled,
  Rechiseled: Create, Handcrafted, Create: Food, Extra Delight were already
  removed by the perf-cut snapshot; ExMI skips the integration when Rechiseled
  is absent. Confirmed absent from the new pair.
- Expected/non-fatal noise not changed: C2ME `Static binding violation ...
  getBuryContribution` visibility warning; LMFT "some tags are a bit cooked"
  (16 missing IDs across mod tags); Epic Fight offline web-server
  `ConnectException`; Tectonic `fabric:overlays` unknown `tectonic:config`
  condition; `MC3-Zouzs-Edition-1.0.zip` missing `pack.mcmeta`.
- Cosmonautics/Sable first-join world-border prompt is a client chat prompt, not
  config (no server-side world-size config); answer [Yes] in singleplayer or
  `/worldborder set 40000`. No pack change.

### Candidate artifacts (2026-12-16, log-fixes2)

Built with `tools/build-pakku.sh` from `/var/opencode-tmp/diorama-20261215/private`
with Pakku 1.5.0 JAR; artifacts outside Git under
`/var/opencode-tmp/log-fixes2-20261216/`.

- Client MRPACK: 48,465,147 bytes (647 index files, 647 jars; 651 entries incl.
  non-mod index files), SHA-256
  `5f948aea07eea45fc8e18f467875ece721e2ca022203f262d3c20e7f4b3ad78a`.
- Server MRPACK: SHA-256
  `380ab2450ea221c8f5e35f4ebebfc8a7d39a47151826336771b9bb923147de8c`
  (599 jars).
- Server ZIP: 1,737,017,716 bytes, SHA-256
  `decaf24f7fa5bd33e7f3d4b921f2c9e159e5968cd2ae3b1a209ecb0bc03ff762`
  (603 server mods, 1012 entries).
- Pair check (`pair-check.receipt`): removed Backported Spellbooks + six perf-cut
  mods + seven train-consolidation mods absent; Tailcraft, Loconautics, Train
  Parts 0.7.0, Steam 'n' Rails, Blocks & Bogies, Train Lights, Rail Grinding
  present; all 8 config overrides inside both MRPACKs byte-match tracked
  `overrides/`.
- Receipts: `build.receipt`, `server-zip.receipt`, `pair-check.receipt`,
  `fence.receipt`, `fresh-boot.receipt`.

### Verification

#### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid;
  CSV schemas valid (5 files).
- `/var/opencode-tmp/venv/bin/python tools/check.py --self-test && ... --check`:
  Ruff, export pins/checksums, Pakku metadata, CSV schemas, 69 unit tests passed.

#### Dedicated server, fresh world

- Receipt/log/state: `fresh-boot.receipt`, `timeline.txt`, `server.out`,
  `state.txt`, `exit`.
- Launch 2026-12-16T22:00:28Z (log clock 14:00:28), gate MemAvailable
  12,086,908 kB (~11.53 GiB); `Done (76.665s)` at 14:05:06 (22:05:07Z);
  Tailcraft ready at 14:05:16 (22:05:16Z), creating
  `config/tailcraft.json` (enabled true, 154-char address) and
  `config/tailcraft/server.key` (421 B, mode 600); save/stop exit 0 at 14:05:24
  (22:05:24Z). Runtime state: Java RSS 10,129,096 kB; Tailcraft helper RSS 26,964 kB;
  TCP+UDP 25565 listening.
- No YAMO structure-scan/upgrade activity in `server.out`; no scanned jar from the
  removed list. All 8 modified config files in `server-run/config/` are
  byte-identical to tracked `overrides/config/` after boot.
- The fresh boot still logs expected `is not correct. Correcting` for the two
  partial `defaultconfigs/` files (`create-server.toml`,
  `create_submarine-server.toml`, NeoForge merges the partial defaults) and for
  three generated-first-boot configs not tracked in overrides
  (`netherexp-common.toml`, `ntgl-server.toml`,
  `create_enchantment_industry-server.toml`); none are tracked override
  rewrites.
- Existing unrelated error noise matches earlier boots (`MixinHelper` field
  introspection, `RuntimeDistCleaner` client-class probes, KubeJS/item parse
  warnings); no watchdog/OOM and no Tailcraft failure. Test copy used
  `online-mode=false` and `white-list=false`; server ZIP defaults remain
  `online-mode=true`, `white-list=true`.

#### Dedicated server, restart (also serving LAN join test)

- Receipt/log/state: `restart-boot.receipt`, `timeline-restart.txt`,
  `server-restart.out`, `restart-state.txt`.
- Launch 2026-12-16T22:07:29Z (log clock 14:07:29), gate MemAvailable
  12,479,216 kB; `Done (35.052s)` at 14:10:51 (22:10:51Z); Tailcraft ready at
  14:11:05 (22:11:05Z); server left running for the workstation LAN join test.
  Runtime state: Java RSS 10,124,276 kB; helper RSS 26,912 kB; TCP+UDP 25565
  listening. Tailcraft key hash stable (`7543f601...`), address prefix stable.
  No YAMO structure scan; no removed jar scanned.

#### Workstation client smoke retest (failed on Diorama freezes + 14 GB heap)

- New client archive served at `http://192.168.0.71:8765/client.mrpack`
  (48,546,056 B, SHA-256 `5f948aea...`); imported into a fresh Prism instance at
  14:06:34, 647 top-level jars, Zulu 21.0.13, `-Xmx14336m`. Title screen
  14:17:45 (10m38s, previously ~28 min); singleplayer New World joined 14:25:25.
- Fixed: YAMO structure scan absent (grep 0 after join); ExMI Rechiseled plugin
  failure gone (0 errors); Backported Spellbooks/ModItems repair errors gone (0);
  EMI in-world reload completed (`Baked 208,964 recipes in 30,809ms`).
- Blocker 1 (Diorama 0.14.0): 29 "Can't keep up!" warnings; six >20s stalls
  (23.7s, 24.0s, 41.8s, 64.4s, 87.4s, 31.0s) and baseline 2–4s stalls aligning
  with Diorama "GPU baked N tiles" batches (25→600 tiles, each 25-tile batch
  19–30s; mesh 0.73–2.43s/tile, submit-to-pixels 487–2,816ms, Render/GPU
  kernels ~1–1.5ms; baker thread 3.4–4.7s/tile). F3 0 fps at 14:34:46.
  Old instance's log had the same correlation (612s/146s/157s/35s stalls with
  Diorama bakes 25→100 tiles).
- Blocker 2 (heap): F3 93% 13,446/14,336 MB at 14:32; 99.7% at 14:34 with
  allocation rate 3,695 MB/s; jcmd ZHeap 14,238/14,336 MB (99.3%), Metaspace
  ~1.04 GB, OS-used 40 GB, no OOM/crash (ZGC thrashing). AllTheLeaks startup
  WARN on `CitadelServerData.dataMap` VarHandle/constructor failure.
- Unverified manually: EMI browser categories (TMRV/JEI category errors logged
  during in-world reload), Cosmonautics border prompt.
- Follow-up: A/B using the same instance/world with ONLY
  `diorama-0.14.0+neoforge-1.21.1.jar` removed plus live `jcmd GC.class_histogram`
  at 3–5 min. Upstream review: issue #451 "Severe stutters / RAM fully used since
  installing Diorama" was fixed in 0.12.0/0.13.0 (packed unloaded chunks + bake
  memory improvements), so 0.14.0 freezing in this large pack is a fresh
  finding; compare selected fixes after v0.14.0 (PRs #547/#548/#555) — 0.14.0 is
  the latest Modrinth release. Server/HTTP stopped after the failed join; no LAN
  test was performed.

### Diorama removal (2026-12-16)

#### Why

- Upstream: the GitHub repository redirects to `SunkenInTime/diorama`; latest
  Modrinth release is v0.14.0 (2026-12-13); master is ~31 commits ahead with
  post-release fixes (PR #547 saved-chunk shutdown, #548 GPU Vulkan/sky corner
  optimization, #555 CaveSight tick cap). Issue #451 ("Severe stutters / RAM fully
  used since installing Diorama") was closed fixed in 0.12.0/0.13.0, so the
  v0.14.0 freezes in this pack are a fresh finding. No retained jar's metadata
  declares a dependency on `diorama` (client/server JAR scan; 0 dependents).
- Client A/B with only `diorama-0.14.0+neoforge-1.21.1.jar` removed (same
  `mineaeronatics-retest-1400` instance/world, 646 jars, 14 GB heap): menu 8m24s,
  joined 15:07:25, observed 9m24s. "Can't keep up" dropped 29 -> 6; no Diorama
  GPU bake logs; recurring Diorama-correlated 16-20s baseline stalls stopped
  after 15:10:22 (zero thereafter except the jcmd-induced 6.36s stall at 15:12:00).
  One 102.282s/2045-tick stall at 15:09:45 remained during EMI/TMRV indexing
  while the heap was at 100% (no thread dump; likely heap-pressure/ZGC allocation
  and/or EMI/TMRV sync). Heap after reload: 83% (12,025/14,336 MB) at ~3m30,
  alloc 214 MB/s, 34 fps, server 17.6/50ms; 81% (11,696/14,336 MB) at ~6m36,
  alloc 498 MB/s, 58 fps, server 14.8/50ms. `jcmd GC.heap_info`: ZHeap
  11,740/14,336 MB (81.9%), Metaspace 1,051,228K. `GC.class_histogram`
  (15:11:46-15:12:03, saved `retest2/class-histogram-nodiorama.txt`, 24.9 MB)
  shows 7,636,381,584 shallow live bytes (~7.28 GiB after induced GC); top
  classes: Object[] 1,045.6 MB, BlockState 762.1 MB (3.996M instances), byte[]
  449.2 MB, int[] 419.2 MB, String 246.0 MB, VoxelShape[] 225.8 MB; module
  grouping: java.base 3,482 MB, minecraft 2,222.8 MB, fastutil 336.9 MB, ASM
  209.4 MB, EMI 114.6 MB, FerriteCore 94.1 MB. No new error classes; the
  pre-existing TMRV/JEI category/plugin errors and Epic Fight offline
  ConnectException remained. Conclusion: removing Diorama fixes the recurring
  GPU-bake freezes, but 14 GB still hits a major EMI/TMRV/heap stall; user
  directed a 16 GB trial next.
- User directive: get the pack working first (try 16 GB heap), optimize later.
  Removed Diorama from the pack while the 16 GB workstation trial runs.

#### Pack and artifact changes

- Removed `"diorama-map"` from `pakku/full-source/pakku.json`, removed lock entry
  `pakku_id 1lLIZ8QR37iheKeL` (Modrinth `kwpTgbCk`, version `Yy4C9tjR`, jar
  `diorama-0.14.0+neoforge-1.21.1.jar`, side BOTH) from
  `pakku/full-source/pakku-lock.json`; not in `export-pins.json` or overrides.
- Added the jar to `REMOVED` in `research/candidate-trials/build_mod_registry.py`
  and regenerated `research/mod-registry.csv` (791 rows) and
  `research/pack-mods.csv` (650 rows; expected 650). `validate-pack.py` valid.
- Built pair with `tools/build-pakku.sh` (receipt `build.receipt`):
  `/var/opencode-tmp/diorama-removal-20261216/pair/client.mrpack`
  48,545,608 B SHA-256 `fb08eaa948c97376491a12a0826b7a14f8f0ad49f4c39e0b049def032771cb2e`;
  `server.mrpack` 48,522,046 B SHA-256
  `f8f2a970e29c70f970c1b0a7bfc83f85075677ed12cb5e8f9e6e4d02a30b4ad2`.
  `compare-pack-archives.py` vs the prior `log-fixes2` pair reports only the
  expected removal of `mods/diorama-0.14.0+neoforge-1.21.1.jar` on both sides
  (`pair-check.receipt`). Pair inventories: 646 client files, 598 server files.
- Server ZIP: `/var/opencode-tmp/diorama-removal-20261216/server.zip`
  1,734,982,652 B SHA-256
  `455c49e6f245439ab4bd259da7516fbb65b2548c0848273bd6fdf3bc70159030`
  (602 server mods, 1011 entries; no diorama jar). Build log `server-zip.log`;
  `build-server-zip.py` exit 0.

#### Dedicated server verification

- Fresh boot receipts/logs: `fresh-boot.receipt`, `build.receipt`,
  `server-zip.log`, `timeline.txt`, `server.out`, `state.txt`, `exit`.
  Launch 2026-12-16T23:30:33Z (log clock 15:30:33) under
  `tools/heavy-jvm.py` with gate MemAvailable 12,021,540 kB; `Done (64.456s)` at
  15:34:56 (23:34:56Z); Tailcraft ready 15:35:07 (23:35:07Z), creating
  `config/tailcraft.json` (enabled true, 154-char address) and
  `config/tailcraft/server.key` (421 B, mode 600); save/stop exit 0 at 15:35:15
  (23:35:15Z). Runtime: Java RSS 9,971,452 kB; Tailcraft helper RSS 27,600 kB;
  TCP+UDP 25565 listening. No YAMO structure scan; no diorama mod lines and no
  jar from the removed list scanned; all 8 modified tracked configs byte-identical
  after boot. The only config correction warnings are the same expected partial
  defaultconfigs/generated files (`create-server.toml`,
  `create_submarine-server.toml`, `netherexp-common.toml`,
  `ntgl-server.toml`, `create_enchantment_industry-server.toml`); error loggers
  match earlier boots (`minecraft:root / minecraft:item` 1064, `MixinHelper` 795,
  `RuntimeDistCleaner` 122, `KubeJS` 48, etc.), no watchdog/OOM/Tailcraft error.
  Fresh boot used default `online-mode=true` and `white-list=true`.
- Restart boot receipts/logs: `restart-boot.receipt`, `timeline-restart.txt`,
  `server-restart.out`, `restart-state.txt`. Test copy then set
  `online-mode=false` and `white-list=false` for the offline Windows LAN test.
  Launch 2026-12-16T23:35:56Z with gate MemAvailable 12,308,076 kB;
  `Done (34.053s)` at 15:39:24 (23:39:25Z); Tailcraft ready 15:39:34
  (23:39:34Z), key SHA-256 `3415bb79...` and address prefix `tcpGFwWCCyTW5zuIxK95`
  stable; Java RSS 10,151,000 kB; helper RSS 26,856 kB; TCP+UDP 25565 listening.
  Server left running on `192.168.0.71:25565` for LAN join verification.
- Built pair served at `http://192.168.0.71:8765/client.mrpack`
  (48,545,608 B, SHA-256 `fb08eaa9...`) via `diorama-http` and join server via
  `diorama-join`.

#### 16 GB workstation trial (resumed by background clicks; UAC still up)

- Workstation directive from user: try 16 GB heap; get the pack working first,
  optimize later. Same no-Diorama instance/world (`mineaeronatics-retest-1400`,
  646 jars) with `MinMemAlloc`/`MaxMemAlloc` raised 14336->16384 MB; JVM args
  unchanged (`-XX:+UseZGC -XX:+AlwaysPreTouch -XX:+UseStringDeduplication`).
- Launch 15:19:14 -> title 15:27:42 (~8m18s); world click 15:29:37 -> joined
  15:32:05 (2m28s); ModernFix main-menu->in-game 98.9s. `jcmd VM.flags` confirmed
  max heap 16,384 MB. Workstation UAC dialog ("User Account Control — allow
  Windows PowerShell 5.1", consent.exe PID 46160, fg hwnd 3541910) appeared on
  the secure desktop at 15:35:10, triggered by another concurrent bash process
  running `Start-Process powershell -Verb RunAs -File
  C:\Users\nguco\AppData\Local\Temp\setup_sshd.ps1` (not the test agent's
  command; requester PID 5664 killed, consent.exe remains). Agent found cua
  background clicks still reach Minecraft's window, clicked "Back to Game" at
  15:48:21, and resumed; UAC was still up at report time (keyboard overlay
  unavailable, so F3 was not captured; jcmd used instead). World resume
  15:48:21-15:57:03 (~8m42), graceful WM_CLOSE quit and all dimensions saved at
  15:57:07; total in-world ~8m27 before the quit pause, 13m11s UAC pause.
- Full 16 GB run outcome: 8 "Can't keep up" total: seven during EMI/TMRV plugin
  load (15:31:58 3431ms/68t, 15:32:22 3600ms/72t, 15:32:41 2185ms/43t,
  15:33:03 3540ms/70t, 15:33:22 3158ms/63t, 15:33:40 2846ms/56t,
  15:34:03 2184ms/43t) plus one at resume 15:48:25 2014ms/40t (catch-up after
  forced pause, plus mod Login Protection timeout warning at 15:48:21).
  ZERO keep-up warnings 15:34:04-15:35:10 and 15:48:25-15:57:03 (~8m20s clean);
  NO 102s stall (14 GB had 102,282ms/2045t); world ticked normally post-resume
  (HostileSkies tick 18001, storm events). jcmd heap: 15:35:23
  12,576/16,384 MB (76.8%), Metaspace 1,038M; 15:50:40 11,588/16,384 (70.7%),
  Metaspace 1,051M; 15:52:43 13,542/16,384 (82.7%), Metaspace 1,052M;
  15:53:47 13,270/16,384 (81.0%), Metaspace 1,052M. No OOM/Watchdog/GC-overhead.
  Free physical RAM 1.1-2.1GB during run; WS ~50GB with AlwaysPreTouch/pagefile.
  After-join errors: 13, all known TMRV/JEI/EpicFight startup noise
  15:32:05-15:33:50; zero after 15:33:50. Artifacts in workstation `retest2/`:
  `latest-16g-inworld.log`, `latest-16g-afterquit.log`, `heap-info-16g-*.txt`,
  `state_16g_end.png`. Verdict: 16 GB removes the 102s stall and is stable after
  EMI reload (~8m20s clean, 81% heap); loading still has seven brief 2-3.6s
  stalls during EMI/TMRV plugin load. Not yet optimized.
- LAN archive verification: downloaded `http://192.168.0.71:8765/client.mrpack`
  48,545,608 B, SHA-256 `fb08eaa948c97376491a12a0826b7a14f8f0ad49f4c39e0b049def032771cb2e`
  matches; 646 files (642 index jars + 4 override jars), all 646 jars
  byte-identical (SHA-1) to the 16 GB instance mods, Diorama absent, 308
  override files. TCP 25565 and 8765 open; UDP 25565 to be verified via Sable
  auth on join. LAN join launched 15:57:57 via
  `prismlauncher.exe --launch mineaeronatics-retest-1400 --server 192.168.0.71:25565`
  (javaw PID 47276), with test-only options `pauseOnLostFocus:false`,
  `skipMultiplayerWarning:true`, `onboardAccessibility:false`.
- LAN join server-side confirmation (`lan-join.receipt`): joined the game
  16:06:42; Login Protection logged in 16:06:42 / validated after 3s at
  16:06:46; Sable `UDP authentication complete with /192.168.0.209:49298, UDP
  routing to /192.168.0.209:55108` at 16:06:53; client accepted server config
  16:06:54. Server logged initial join `Can't keep up! Running 2066ms or 41 ticks
  behind` at 16:06:44 and a 48,955ms/979-tick stall at 16:07:48 during initial
  spawn/chunk generation; no further keep-up, timeout, or disconnect lines
  through 16:13:08 (server Java RSS ~10.6 GB, Tailcraft helper RSS 24 MB,
  TCP+UDP 25565 listening). Server stopped 16:15:04 via SIGTERM after console
  stdin commands proved nonfunctional in this wrapper: `Crunchmybeloved lost
  connection: Disconnected` / `left the game` at 16:15:04, systemd unit
  inactive, ports closed, `world/level.dat` saved 16:15 (`shutdown.receipt`).
- Workstation client-side LAN report: >6 min in-world via `192.168.0.71:25565`
  (launch 15:57:57 -> title/connect 16:06:28 = 8m31; ModernFix "Game took
  512.366s"; in-world ~16:06:55-16:07:00; screenshots at 16:07:50, 16:12:04,
  16:13:09); Sable client `Client UDP channel active` 16:06:29 and
  `Received UDP authentication request, sending response over UDP to
  192.168.0.71/192.168.0.71:25565` 16:06:50.762. Client logs showed zero
  disconnects/timeouts/Watchdog/OOM/"Can't keep up"; window Responding=True
  throughout. Post-join EMI/TMRV reload took ~2m02s total (TMRV plugins
  21,049ms, EMI reload finished 16:08:57), no 102s block observed. `jcmd
  GC.heap_info`: 16,384M/16,384M (100%, transient during post-join EMI reload)
  -> 14,398M (87.9%) -> 10,310M (62.9%) -> 10,582M (64.6%) -> 10,488M (64.0%);
  Metaspace ~0.98-1.00G; free physical RAM dipped to 853MB at 16:09 but client
  stayed responsive. UAC prompt still blocked F3/keyboard injection, so FPS
  and frame timing remain untested. Workstation client closed gracefully
  16:15:01-03 (`taskkill /PID 47276` WM_CLOSE; log `Stopping!` -> `Exiting
  event polling thread.`), no javaw/Prism processes left, workstation idle.
- Nonfatal warnings from the LAN client log: Sable startup ERROR `Error while
  loading physics block properties entry: DataResult.Error['Not a JSON object:
  [{"selector":"aether:enchanted_gravitite",...` (array where Sable expects an
  object); RightClickHarvest hello-packet timeout 16:12:16 (~5m25 after join,
  no kick; initial hello at 16:06:51); Simple Voice Chat authentication never
  completed (voice UDP port 24454 was not exposed on the test server); known
  TMRV/JEI broken recipes/Paxi/Epic Fight errors (14 ERROR lines after connect,
  none after 16:08:14); shader/MC3/patchouli warning noise.

### Known limits

- Working configuration for this candidate: Diorama removed + 16 GB client
  heap (`-Xmx16384m`) + 16 GB workstation trial and LAN join both stable after
  the post-join EMI/TMRV reload (heap settles 62-64%; 8m31 startup + ~2m EMI
  reload; seven 2.2-3.6s load stalls). 14 GB still hit a 102s
  EMI/TMRV/heap-pressure stall during loading; 16 GB is the verified minimum
  for this test. Startup remains slow and is the next optimization target.
- Untested/known limits: F3 FPS/frame timing blocked by the Windows UAC prompt;
  Simple Voice Chat UDP 24454 not exposed/tested (auth did not complete);
  Sable physics-properties JSON-array startup error and RightClickHarvest
  hello timeout are nonfatal follow-ups; initial server join spawn/chunk
  generation logged one 48.9s stall; server shutdown here used SIGTERM (wrapper
  stdin unavailable), level.dat saved 16:15, no clean-stop exit marker.
- Other client log follow-ups in `research/client-log-followups-2026-12-16.md`
  (Chunksmith/StreamsReflowing worldgen warnings, EMI initial reload slowness,
  AllTheLeaks 90% heap warning, Diorama tile bake timings) were not changed by
  this pass.
- Private candidate only; distribution gate remains blocked.


<!-- consolidated from research/macos-client-optional-mods-2026-12-16.md -->

<a id="optional-macos-client-mods-2026-12-16-user-request"></a>
## Optional macOS client mods — 2026-12-16 (user request)

Status: pins, candidate pair, server ZIP, archive checks, fence, and fresh + restart dedicated boots complete on top of `6c9f7b3` (train consolidation plus client perf cuts). macOS client behavior not testable on this Linux host. No publication approval; distribution gate remains blocked. Local artifacts are under `/var/opencode-tmp/macos-optional-20261216/`, outside Git.

### Decision and pins

User requested adding two Modrinth mods as optional for macOS players: GLA and Slipstream. Both are pinned on the `CLIENT` side only with `update_strategy: NONE` and no required dependencies. The Pakku/Modrinth pack format has no per-file `optional` flag: each file's `env` is `required` or `unsupported` per side. They therefore ship in the client archive (the only way to deliver them through this pack) and are self-gating off macOS; users may delete either JAR if desired. Windows/Linux behavior is inert by code inspection:

- **GLA** is a NeoForge early-window/OpenGL bootstrapper for Apple Silicon macOS 15.4+. `GlaLoader.load()` returns immediately when `os.name` is not Mac or `os.arch` is not `aarch64`, before touching `libgla.dylib`.
- **Slipstream** replaces frame presentation with the macOS compositor. `GlPresentation`/`GlPresenter` fail closed off macOS; the window/render mixins fall through to vanilla swap/present behavior. It still loads its mixin config on all client platforms.

| Mod | Project ID | Version (version ID) | File | License | Notes |
| --- | --- | --- | --- | --- | --- |
| GLA | `I8Eiesvj` | `1.2.0` (`3y0lo8dU`) | `gla-1.2.0.jar` | LicenseRef-All-Rights-Reserved (JAR `fabric.mod.json` also says All Rights Reserved) | Apple Silicon macOS 15.4+; early window/OpenGL layer |
| Slipstream | `XDGYMuZ6` | `0.2.0` (`cWsuowVF`) | `slipstream-1.21.1-neoforge-0.2.0.jar` | MIT | macOS compositor frame presentation; optional `MTL_HUD_ENABLED` env var; no config |

Exact URLs, SHA-512 and SHA-1 values are in `pakku/full-source/pakku-lock.json`:

- GLA: `https://cdn.modrinth.com/data/I8Eiesvj/versions/3y0lo8dU/gla-1.2.0.jar`, 4,203,582 bytes, sha512 `d13573c33a5aad2d1c8d6bf81cd70c4ecbe1be0e3d7488a284dcd49ec745850c1164e9220550115748b844ff9ce3c2f982d95e564383087de06112f0127e7e75`.
- Slipstream: `https://cdn.modrinth.com/data/XDGYMuZ6/versions/cWsuowVF/slipstream-1.21.1-neoforge-0.2.0.jar`, 198,846 bytes, sha512 `fccf1d715168c8311b16d4110114ce7f957a22f3a6afa77ab743e7b0735619df423b0f47968003485de766c23f78009b569e73066043c3edd00071331006c215`.

Inputs changed on base `6c9f7b3`: `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, `research/candidate-trials/build_mod_registry.py` (direct-add provenance in `DIRECT_FILES`), and the regenerated `research/mod-registry.csv` / `research/pack-mods.csv`. No override or config change.

### Verification

- `python3 tools/validate-pack.py`: `export pins and override checksums valid`.
- Fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py --self-test && /home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py`): exit 0; self-test passed, Ruff passed, export pins/checksums valid, CSV schemas valid (5 files), Pakku metadata, 61 unit tests OK. Receipt: `fence.receipt`.
- Pair build (`JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 bash tools/build-pakku.sh /var/opencode-tmp/macos-optional-20261216/private-clean3 /home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/macos-optional-20261216/pair3`): exit 0. Private inputs were reconstructed from HEAD `6c9f7b3` `overrides.sha256` (280 paths) in `private-clean3` because the shared private directory was concurrently updated by the perf-cuts side chat. `client.mrpack` 644 mods, 48,461,915 bytes, sha256 `a9c76be67611aae27edccc98b482167702d2edcc18325fd5a5d6b4582bf5acb0`; `server.mrpack` 600 mods, 48,438,353 bytes, sha256 `2f0cb9364ed39b57e967fdbda0d1140c5c914e6878e2a2437247acf66f2bf4de`. Pair contains Train Parts 0.7.0, none of the seven train-consolidation removals, and none of the four perf-cut removals (Rechiseled, Handcrafted, Create Food, ExtraDelight).
- Server ZIP (`python3 tools/build-server-zip.py --source pair3/server.mrpack --output /var/opencode-tmp/macos-optional-20261216/server3.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`): 604 server mods, 1011 entries, 1737.1 MB, sha256 `63b1e341c9eb185a0e7de0b5c1f432277a24f740da5e316394ada712278016e5`. Byte-identical to the perf-cuts server ZIP already booted on the base snapshot. ZIP contains neither GLA nor Slipstream.
- Archive inspection: GLA and Slipstream appear only in `client.mrpack` with `env.client=required`, `env.server=unsupported` and matching sha512 values; `server.mrpack` contains neither JAR.
- Fresh dedicated boot (launched under `tools/heavy-jvm.py` in a detached `systemd-run --user` unit because earlier attempts were cut short by T3 server restarts; 11,780,056 kB available at launch): `Done (90.138s)` at 21:18:01Z; Tailcraft ready 21:18:13Z; TCP+UDP 25565 listening; `save-all flush` then `stop` exit 0 at 21:18:25Z with all dimensions saved. State check confirmed neither GLA nor Slipstream in server mods, all train/perf removals absent, and Create Train Parts 0.7.0 + Steam 'n' Rails + Loconautics present. Receipt: `fresh3-boot.receipt`.
- Restart dedicated boot (same `server3-run`, existing world persisted; `tools/heavy-jvm.py` in detached `systemd-run --user` unit; 12,634,392 kB available at launch): `Done (33.516s)` at 21:22:23Z; Tailcraft ready 21:22:33Z; TCP+UDP 25565 listening; world persisted with `world/level.dat`; `save-all flush` then `stop` exit 0 at 21:22:41Z; neither GLA nor Slipstream present. Receipt: `restart3-boot.receipt`.

### Untested / limits

- No macOS client launch or rendering test was possible on this Linux host; GLA/Slipstream macOS behavior and performance are unverified.
- The byte-identical perf-cuts server ZIP also passed fresh and restart boots on `6c9f7b3`.
- Publication/distribution gate remains blocked; GLA's All Rights Reserved notice and Slipstream's MIT notice must be included in any future distribution review.


<!-- consolidated from research/mod-additions-2026-12-16.md -->

<a id="mod-additions-2026-12-16-user-request"></a>
## Mod additions — 2026-12-16 (user request)

Status: pair built and fresh dedicated-server boot verified. Client join/GUI/gameplay untested. No publication approval; distribution gate remains blocked. Local artifacts are under `/var/opencode-tmp/mods-add-20261216/`, outside Git.

### Decision and pins

User requested adding these Modrinth mods (all 1.21.1 NeoForge, `BOTH` sides, `update_strategy: NONE`; exact version, URL, sha512 and sha1 in `pakku/full-source/pakku-lock.json`):

| Mod | Project ID | Version | File | License | Notes |
| --- | --- | --- | --- | --- | --- |
| Exposure: Polaroid | `WEWiqYkW` | `1.1.6` (`WfVyzdJL`) | `exposure_polaroid-neoforge-1.21.1-1.1.6.jar` | MIT | Requires Exposure (`hB899VmG`), already pinned at 1.9.21 |
| Scholar | `fX4dIQCo` | `1.2.11` (`HyAU2rtB`) | `scholar-neoforge-1.21.1-1.2.11.jar` | GPL-3.0-only | |
| Horseman | `qIv5FhAA` | `1.5.15` (`DIRZhymX`) | `horseman-neoforge-1.21.1-1.5.15.jar` | MIT | |
| Chalk | `YWGP4Y1d` | `2.0.6` (`PQDWhBtq`) | `chalk-neoforge-1.21.1-2.0.6.jar` | MIT | |
| Chalk: Chars | `YnpOJT0H` | `1.0.1` (`xDozkIFm`) | `chalk-chars-1.0.1.jar` | MIT | Body requires Chalk 2.0+ (installed 2.0.6); Modrinth 1.0.1 metadata has no required dependency entry |
| Sooty Chimneys | `b3w1XM9H` | `1.3.5` (`prx2oU0O`) | `sootychimneys-neoforge-1.3.5.jar` | MIT | |
| Thief | `dGtSkt4t` | `1.2.7` (`ktolTeGZ`) | `thief-neoforge-1.21.1-1.2.7.jar` | GPL-3.0-only | |

Not added: Exposure Catalog (user: "no catalog"), Monobank (user: "skip Monobank also"), Envelope (deferred for a separate logistics/balance trial). Existing Exposure (`hB899VmG`, 1.9.21) was already in the pack.

Inputs changed: `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, `research/candidate-trials/build_mod_registry.py` (direct-add provenance and parent overrides), and the regenerated `research/mod-registry.csv` / `research/pack-mods.csv`. No override or config change.

### Verification

- `python3 tools/validate-pack.py`: `export pins and override checksums valid`.
- Fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py --self-test && ... tools/check.py`): self-test passed, Ruff passed, export pins/checksums valid, CSV schemas valid (5 files), 56 unit tests passed.
- Pair build (`tools/receipt.py --label "seven mod additions pair build"`):
  `bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private /home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/mods-add-20261216/pair`
  - `client.mrpack`: 660 mod files, 48,469,916 bytes, sha256 `10d5b06cb4d29db055e3f1251ca72c75b2da5ddc43197ef570a4942c4adb901e`
  - `server.mrpack`: 614 mod files, 48,447,207 bytes, sha256 `7ae4625fbec7b4b7f634b35f174131ce0a3b5dd875155f1626ec51c01d693e65`
  - Both archives contain all seven new JARs with matching sha512 prefixes and no catalog/monobank/envelope files.
- Server ZIP (`python3 tools/build-server-zip.py --source pair/server.mrpack --output server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`): 618 server mods, 1027 entries, 1794.7 MB, sha256 `a29b5e512c0f014831e8e774b635008f9d4695fc8c1286a28ed06c31b9d0255c`.
- Fresh dedicated boot (`tools/receipt.py --label "seven mod additions fresh dedicated boot" -- bash /var/opencode-tmp/mods-add-20261216/boot.sh`): gate `MemAvailable` 12,625,652 kB; `Done (73.366s)` at `04:32:46`; Tailcraft ready at `04:32:57`; `save-all flush` saved all dimensions; clean stop `SERVER_EXIT=0` at `04:33:08`; exit code 0. All seven mods appeared in the loaded mod list (`chalk`, `chalk_chars`, `exposure_polaroid`, `horseman`, `scholar`, `sootychimneys`, `thief`). `Mods Optimizer` printed a non-fatal "Unable to read manifest" warning for `chalk-chars-1.0.1.jar`; it still loaded and reported its mod id. Existing log noise (Integrations/API, Curios, KleeSlabs, Trying/Out etc.) appeared as before; no boot failure from the new mods.

### Untested / limits

- Client join, menu/creative-tab rendering, recipe/book UI, Chalk/Chars glyph rendering, Thief witness/reputation behavior, and dedicated multiplayer gameplay were not run.
- Publication/distribution gate remains blocked; these are private candidate inputs only.


<!-- consolidated from research/perf-cuts-2026-12-16.md -->

<a id="client-heap-perf-cuts-rechiseled-handcrafted-create-food-extradelight-2026-12-16"></a>
## Client-heap perf cuts: Rechiseled, Handcrafted, Create: Food, ExtraDelight — 2026-12-16

Status: private candidate inputs updated and verified with fresh and restart dedicated
server boots. Client 8 GB heap/full-join verification remains untested (workstation
boundary). No publication approval; distribution gate remains blocked.

### What changed

Per user directive (2026-12-16) to cut client decor/food footprint toward a <=8 GB
client heap allocation, removed five BOTH-side mods from `pakku/full-source/pakku.json`
and `pakku/full-source/pakku-lock.json`:

| Mod | JAR (removed) | Modrinth project / version pin | Size | Footprint inside JAR |
| --- | --- | --- | ---: | --- |
| Rechiseled | `rechiseled-1.3.0-neoforge-mc1.21.jar` | `B0g2vT6l` / `h8HUQt7K` | 13,882,705 B | 15,451 models, 4,047 blockstates, 719 PNG |
| Rechiseled: Create | `rechiseledcreate-1.1.1-neoforge-mc1.21.jar` | `E6867niZ` / `VnOezhJR` | 983,177 B | 752 models, 242 blockstates, 201 PNG |
| Handcrafted | `handcrafted-neoforge-1.21.1-4.0.3.jar` | `pJmCFF0p` / `JfqnpP2Z` | 7,132,842 B | 12,394 models, 267 blockstates, 1,010 PNG |
| Create: Food | `createfood-neoforge-1.21.1-3.2.0.jar` | `4HnO3el1` / `EiBkEYIv` | 12,645,700 B | 6,750 models, 1,987 blockstates, 2,219 PNG |
| ExtraDelight | `extradelight-2.7.2.jar` | `yRrY3XII` / `QQ4o8Xu6` | 11,569,224 B | 3,947 models, 843 blockstates, 2,198 recipes, 67 worldgen JSON |

Combined removed footprint: 46,213,648 B jars, 39,294 models, 7,386 blockstates,
2,757 recipes, 6,186 PNG, 111.3 MB assets, 12.9 MB data (67 worldgen JSON).

Kept:
- **Display Delight 1.7.0** (Modrinth `display-delight`): its `mods.toml` declares only
  an optional `farmersdelight` dependency; no hard dependency on ExtraDelight.
- **Farmer's Delight**, **Create**, **Supermartijn642 Core/Config Lib**, **Fusion**,
  **Resourceful Lib**, and **Curios** remain for their other dependents.
- Chipped and Athena were already removed earlier in commit `6b149e7`.
- TrafficCraft and Create: Pantographs & Wires were **not** touched in this batch per
  Coordinator coordination (TrafficCraft intentional keep; Pantographs decision pending
  with the user). The train consolidation batch (`1f5234e`) is separate.

### Overrides and tracked metadata

- Removed `overrides/openloader/minea-recipe-fixes/data/createfood/recipe/brewinandchewin/fermenting/vinegar_from_fermenting.json`
  and its `createfood` filter entry in `overrides/openloader/minea-recipe-fixes/pack.mcmeta`.
- Reset `overrides/config/everycomp-hazardous.toml` `[module] blacklist` from
  `["rechiseled"]` to `[]`.
- Synced the canonical private mirror `/var/opencode-tmp/diorama-20261215/private/.pakku/`
  for both overrides and updated `pakku/full-source/overrides.sha256`.
- Updated `research/candidate-trials/build_mod_registry.py` with the five removals (and
  keep-visible removed entries in `REMOVED`/`REMOVED_SLUG`/`REMOVED_EXTRA`), then
  regenerated `research/mod-registry.csv` and `research/pack-mods.csv` (790 registry rows,
  650 pack rows, expected pack 650). All five show `removed`; Display Delight stays
  `in-pack`.

### Verification

- `python3 tools/validate-pack.py`: `export pins and override checksums valid`.
- Fence: `.venv` lacked ruff; ran with `/var/opencode-tmp/venv/bin/python` (Ruff 0.17.5):
  `tools/check.py --self-test` passed and `tools/check.py` passed (ruff, export pins,
  CSV schemas, Pakku metadata, 61 unit tests). Receipt: `fence.receipt`.
- Pair build from `/var/opencode-tmp/diorama-20261215/private` with pinned Pakku 1.5.0:
  receipts `build.receipt`, `server-zip.receipt` in `/var/opencode-tmp/perf-cuts-20261216/`.
- Pair contents (`pair-check.receipt`): client MRPACK 646 mod files, server MRPACK 600
  mod files; zero removed JARs present; `displaydelight-1.7.0.jar` present; server ZIP
  604 mods (1,011 entries); zero server-ZIP entries matching `createfood`, `rechiseled`,
  `handcrafted`, `extradelight`; `config/everycomp-hazardous.toml` present.
- Prompt-less dependency scan (`dep-scan.receipt`): all 604 server-ZIP JARs inspected;
  602 `mods.toml` parsed with 0 errors (2 have no `mods.toml`: `kotlinforforge-5.13.0-all.jar`,
  `mezz_config-1.21.1-neoforge-0.7.4-standalone.jar`); **zero retained dependencies** on
  `rechiseled`, `rechiseledcreate`, `handcrafted`, `createfood`, or `extradelight`
  (mandatory or optional).
- Fresh dedicated boot (Java 21, Xmx8G, gate avail 12,758,028 kB, launched
  2026-12-16T20:18:32Z): `Done (79.217s)` at 20:22:32Z (wall ~4m00s), Tailcraft ready at
  20:22:46Z, `save-all flush` + `stop`, exit 0 at 20:22:58Z, all chunks saved. Server RSS
  sample 10,058,272 kB, helper 27,852 kB, TCP/UDP 25565 bound. Receipt:
  `fresh-boot.receipt`; timeline `timeline.txt`, state `boot-state.txt`, log `server.out`.
  No removed-mod JARs loaded and Display Delight present.
  - Non-fatal observations vs pre-cut train boot: 28 pre-existing `IntegratedAPI`
    `Missing key ... map_decoration_type` errors and ~641 pre-existing `Mixin Helper`
    field errors remain; one new optional compat mixin class-absence warning for
    `earth/terrarium/handcrafted/common/blocks/CounterBlock` (harmless, boot clean); the
    `extra-mod-integrations` JAR-in-JAR metadata still advertises an optional Rechiseled
    integration but loads without the mod. Pre-existing TryItOut SableCompat
    `ClientLevel` on DEDICATED_SERVER error remains unrelated.
- Restart dedicated boot: restart dedicated boot (same world, gate avail 11,751,112 kB, launched
  2026-12-16T20:28:38Z): `Done (37.706s)` at 20:32:49Z (wall ~4m11s), Tailcraft ready at
  20:33:00Z, Tailcraft key stable (`key_stable=YES`), TCP `127.0.0.1:25565` OK, TCP+UDP
  25565 bound, `save-all flush` + `stop`, exit 0 at 20:33:09Z. Server RSS sample
  9,960,108 kB, helper 26,900 kB. Receipt: `restart-boot.receipt`; timeline
  `timeline-restart.txt`, state `restart-state.txt`, log `server-restart.out`.

### Artifacts (outside Git)

- Client MRPACK: 48,461,062 B, SHA-256
  `7020ee67581fabacd1793845be9faf5ef7c58a06ea95f81bca712b8679f6278f`, SHA-512
  `d23bbca1091a00aa11a50e01b1e3ca8d24499da44bd14d6f70fe21f25ef5dd299a9a7e40ba5685bedb7bed18c7801dbc2a4953d1e9e90da6022f5b1e1ff87068`.
- Server MRPACK: 48,438,353 B, SHA-256
  `2f0cb9364ed39b57e967fdbda0d1140c5c914e6878e2a2437247acf66f2bf4de`, SHA-512
  `3308391a976d2e80abe1085a9bfc797dca655c8d3a9f2a7930386a6f4db08ff0b36d8675752981b489e19ea5ff8e71dc17492f613d831dd1617191916e7fcd54`.
- Server ZIP: 1,737,143,208 B, SHA-256
  `63b1e341c9eb185a0e7de0b5c1f432277a24f740da5e316394ada712278016e5`, SHA-512
  `29bf0dea7e6f10d8439db992bfd03dfb3fbd0fc53eccedfdeee376644aeb1d03a1ac3ffab83cbc32cbf630d5d3d10162b54062d0e9f3d4354e5b374258d6c5b7`.
- All artifact paths, receipts, logs, and boot scripts are under
  `/var/opencode-tmp/perf-cuts-20261216/` (not in Git).

### Untested

- Actual 8 GB client heap allocation/join: **not tested here**; this cut is a footprint
  reduction toward that target, not proof it reaches 8 GB. Full client join remains the
  workstation/user test.
- In-game recipe/asset behavior after removing the five mods was not human-playtested.
- No publication approval; distribution gate remains blocked.


<!-- consolidated from research/redundancy-removal-2026-12-16.md -->

<a id="redundant-performance-mods-apt-feature-cleanup-2026-12-16"></a>
## Redundant performance mods + APT feature cleanup — 2026-12-16

Status: pack inputs, registry, and APT config overrides updated; combined final pair/ZIP built and verified by fresh and restart dedicated boots on 2026-12-16. Client join and GUI gameplay remain untested.

### Approved changes

User approved the recommendations after reviewing overlap evidence:

- **Removed Graphene 2.1.1** (`!!!Graphene-2.1.1-1.21-1.21.1-NeoForge.jar`, Modrinth `rmZ2S4Yi` / `tJWeR9F1`, BOTH). Its particle, entity, and item optimizations overlapped the kept particle stack and pack performance mods; its author directs optimization users to OptiTritium. Kept **AsyncParticles 21.1.4.14**, which adds particle culling with Create/Sable/Polytone/Photon/EpicFight compatibility and had no conflict with the pack.
- **Removed Particle Core 0.3.3** (`particle_core-0.3.3+1.21+neoforge.jar`, Modrinth `RSeLon5O` / `2QF4NhZD`, BOTH). Kept AsyncParticles as the particle optimizer. Particle Core's configuration was mostly defaults and its useful type-specific reductions were unused.
- **Removed No See, No Tick 2.0.0** (`noseenotick-2.0.0.jar`, Modrinth `G3Ib70DM` / `jfiXrYaK`, BOTH). ServerCore already owns activation range; No See, No Tick is an older (Aug 2024) overlapping mob-freeze tweak that only activates with at least two nearby players.
- **Fixed stale Better Block Entities rows** in the mod lists. BBE 1.3.4 was already removed from the pack in commit `4e10f46` in favor of OBE 1.2.16; only stale CSV rows remained. OBE covers the vanilla BE set broadly, and both hook the same renderer/BE dispatcher paths, so keeping both would add double work with no marginal gain.
- **Disabled four remaining Adaptive Performance Tweaks automatic performance features**: `items`, `spawn`, `experience_orbs`, and `gamerules`. Their configs from the pinned APT 12.10.0 (`enabled=false`) replace the defaults; `sim_distance` and `view_distance` were already disabled. This removes the ServerCore feature overlaps logged at startup and the automatic high-load gamerule changes the pack does not want. Kept `arrows` and the protective features.

### Files changed

- `pakku/full-source/pakku.json` — removed project entries `graphene`, `particle-core`, `no-see-no-tick`.
- `pakku/full-source/pakku-lock.json` — removed the three lock projects; dropped the stale `RSeLon5O` entry from Fzzy Config's lock `required_dependencies` metadata (no retained JAR declares a Particle Core dependency; Particle Core depends on Fzzy Config, not the reverse).
- `research/candidate-trials/build_mod_registry.py` — added the four removed jars to `REMOVED` so registry regeneration keeps them marked removed.
- `research/mod-registry.csv` — regenerated; the four entries are `in_pack=no`, `status=removed`.
- `research/pack-mods.csv` — regenerated; all four removed entries are absent; pack rows match 588 lock projects + external/embedded expected count (657).
- `overrides/config/adaptive_performance_tweaks/{items,spawn,experience_orbs,gamerules}.cfg` — tracked APT configs with `enabled=false`.
- `/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/adaptive_performance_tweaks/` — private mirror for the same four files.
- `pakku/full-source/overrides.sha256` — four matching checksum lines added.

No tracked config, defaultconfig, or override referenced Graphene, Particle Core, No See No Tick, or Better Block Entities. No retained server JAR declared a dependency on any removed modid. Mod list regeneration/validation and override staging were run on the shared tree; the Coordinator thread will rebuild the combined pair/server ZIP and run the combined fresh boot to confirm removal + APT behavior together.

### Verification

#### Receipt - Redundancy removal and APT config verification

- Exit: 0

Command:

```sh
bash -c 'python3 /var/opencode-tmp/redundancy-20261216/verify.py && python3 tools/validate-pack.py && /var/opencode-tmp/ruffenv/bin/python tools/check.py --self-test && /var/opencode-tmp/ruffenv/bin/python tools/check.py'
```

Output:

```text
manifest projects 588 removed present []
lock projects 588 removed present []
stale Particle Core dependency refs []
pack-mods rows for removed []
registry removed rows [('graphene', 'no', 'removed', 'user directive 2026-12-16: remove Graphene (redundant particle/entity optimizations)'), ('no-see-no-tick', 'no', 'removed', 'user directive 2026-12-16: remove No See, No Tick (ServerCore covers activation range)'), ('particle core', 'no', 'removed', 'user directive 2026-12-16: remove Particle Core (keep AsyncParticles)'), ('bbe', 'no', 'removed', 'user directive 2026-12-16: remove Better Block Entities (keep OBE)')]
APT configs tracked+private mirrored with enabled=false: 4
overrides.sha256 has all 4 new APT config entries
removed jars in baseline scan [('!!!Graphene-2.1.1-1.21-1.21.1-NeoForge.jar', ['graphene']), ('noseenotick-2.0.0.jar', ['noseenotick']), ('particle_core-0.3.3+1.21+neoforge.jar', ['particle_core'])]
retained jars declaring dependency on removed modids []
export pins and override checksums valid
SELF-TEST passed: failing check refused (exit 7), later checks skipped
== ruff ==
All checks passed!
== export pins and checksums ==
export pins and override checksums valid
== csv schemas ==
CSV schemas valid (5 files)
== pakku metadata ==
== unit tests ==
........................................................
----------------------------------------------------------------------
Ran 56 tests in 0.746s

OK
```

`bash pakku/stage-private-inputs.sh /var/opencode-tmp/diorama-20261215/private <tmp>/source` also completed successfully and staged all six APT config files (`sim_distance`, `view_distance`, plus the four new ones).

### Combined final build and dedicated verification (Coordinator, 2026-12-16)

The shared tree combined this cleanup with the Chipped/Athena removal, VMP/Sable VMP/Create Railways Navigator removal, Tailcraft 0.1.0, the EveryCompat Rechiseled blacklist, and the Aeronautical Explorations client-side external pin fix. `tools/build-pakku.sh` now runs Pakku's Modrinth export with `--no-server`: the native serverpack download is unused (the runnable server ZIP is built from the projected `server.mrpack`), and the manifest has 0 `SERVER` projects, so the exported native index still contained all 588 lock files in the tested build.

- **Pair:** `/var/opencode-tmp/final-removal-20261216/pair/` — `client.mrpack` 48,466,823 bytes, SHA-256 `daabb9eb8502b8a9cd2074bac900b94d6e220b708161080abd48f7b5ba2ccd84` (653 files); `server.mrpack` 48,444,114 bytes, SHA-256 `ab738098fefab0d274401230d58accb483c22b3077e0120ca0ac88bc47b87fdd` (607 files). Both contain embedded `tailcraft-0.1.0-neoforge.1.21.1.jar`, `mineaero_core-0.1.0.jar`, `alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar`, and `MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar`; all 6 APT configs ship with `enabled=false`; `aeronautical_explorations` is present on client and server; removed mods/pins are absent (the retained `railways-0.3.0-beta.2` jar is Create Steam 'n' Rails, not Create Railways Navigator).
- **Server ZIP:** `/var/opencode-tmp/final-removal-20261216/server.zip` 1.7 GB, SHA-256 `9583611ad4ac51fb788f59d1ed199c0831cb3e9b80df5d95191aefbf269f22cb`; fresh unzip to `server-run`, `online-mode=false` set only in that local test copy (not a shipped config).
- **Boot 1 (fresh world):** launch 2026-12-16T03:29:26Z, `Done (68.622s)` at 03:33:44Z, `Tailcraft is ready` at 03:33:53Z, clean `save-all flush` + `stop`, exit 0 at 03:34:05Z. Tailcraft created `config/tailcraft.json` (enabled=true, address) and 421-byte `config/tailcraft/server.key` (mode 600); helper RSS ~27 MB; sockets TCP 25565/25566 and UDP 25565/24454 listening; Java RSS ~10.0 GB while running; `Changing watch distance` lines: 0; EveryCompat Chipped/Rechiseled module mentions: 0; no removed-mod dependency errors. The pre-existing TryItOut 0.3.0-beta SableCompat `ClientLevel` classload exception in `tickChildren` remains unrelated.
- **Boot 2 (restart):** launch 2026-12-16T03:34:38Z, `Done (41.061s)` at 03:38:38Z, Tailcraft ready 03:38:47Z; address and key SHA-256 unchanged (`addr_stable=YES key_stable=YES`); helper restarted, clean stop exit 0 at 03:40:38Z. Again 0 `Changing watch distance` lines and APT logged no items/spawn overlap or gamerule-change messages.
- **Client status:** not verified on final combined pair. A preliminary workstation menu smoke test on the earlier `client-with-aero.mrpack` reached the main menu cleanly with no FTB/WorldWeaver prompt and Tailcraft/Aeronautical Explorations present, but took ~27m47s under severe host paging (12 GB heap was unsafe with user apps open; 14 GB also unsafe on that 31.9 GB workstation), reached the Create New World screen after a 4.7-minute datapack load, and did not create a world before GUI automation was stopped at the user's request. No final client import, server join, Sable UDP authentication, or F3/gameplay test was performed.

#### Receipt - Combined removal final pair and server ZIP build

- Exit: 0 (canonical `bash tools/build-pakku.sh ...` and `python3 tools/build-server-zip.py ...`; outputs retained under `/var/opencode-tmp/final-removal-20261216/`, local artifacts not committed).

#### Receipt - combined removal boot1

- Exit: 0

Command:

```sh
bash /var/opencode-tmp/final-removal-20261216/boot1.sh
```

Output:

```text
gate avail_kb=14638044
SERVER_EXIT=0 TC_READY=1
[03:34:03] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (mars): All chunks are saved
```

#### Receipt - combined removal restart boot2

- Exit: 0

Command:

```sh
bash /var/opencode-tmp/final-removal-20261216/boot2.sh
```

Output:

```text
gate avail_kb=14557864
SERVER2_EXIT=0 TC_READY=1
persist addr_stable=YES key_stable=YES tc_ready=1
[03:40:36] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (mars): All chunks are saved
```


<!-- consolidated from research/sable-fix-2026-12-16.md -->

<a id="sable-data-fix-fifo-console-runner-and-log-noise-dispositions-2026-12-16"></a>
## Sable data fix, FIFO console runner, and log-noise dispositions — 2026-12-16

Status: private candidate inputs updated, fenced, built, and fresh + restart
dedicated-server verified at both `-Xmx8G` and `-Xmx6G` on Java 25. Zero Sable
physics-properties or `sable:bouncy` errors. Workstation client 8 GB heap SP
verification remains deferred (workstation unavailable until 05:00 PST Dec 17);
no publication approval; distribution gate remains blocked.

### What changed

#### 1. Sable data fix (OpenLoader pack)

`sablephysicscompat-1.3.0.jar` (Modrinth `sZbcIrJb`, latest; no newer release,
`All Rights Reserved`, no tracker URL) ships two malformed datapack entries for
Sable 2.0.6:

- `data/sable/physics_block_properties/float.json` is a JSON **array** of 13
  selectors. Sable 2.0.6 `PhysicsBlockPropertiesDefinitionLoader` expects one
  JSON **object** per file; the whole entry fails with
  `Error while loading physics block properties entry: DataResult.Error['Not a
  JSON object: [{"selector":"aether:enchanted_gravitite",...` and the file is
  dropped. The array also names `aether:chromatic_aercloud` (nonexistent; the
  real block is `deep_aether:chromatic_aercloud`), and the compat jar separately
  ships `float_*.json` tag-based definitions overlapping most of the array
  entries at equal priority. Because the broken array was never loaded, restoring
  its 13 entries would be an untested gameplay change (and Sable's equal-priority
  sort for separately loaded files is not stable).
- `data/sable/tags/block/bouncy.json` has malformed JSON (trailing comma), logged
  as `Couldn't read tag list sable:bouncy from sable:tags/block/bouncy.json in
  data pack mod/sablephysicscompat`.

Fix in `overrides/openloader/minea-sable-fixes/` (same OpenLoader filter pattern
as the Geology recipe fix; the pack has higher priority than mod data packs once
filtered):

- `pack.mcmeta` filter hides `^tags/block/bouncy\.json$` and
  `^physics_block_properties/float\.json$` from namespace `sable`.
- `data/sable/tags/block/bouncy.json` replaces the hidden tag, preserving
  Sable 2.0.6's own `minecraft:slime_block` plus the 7 compat entries:
  `galosphere:stranded_membrane_block`, `the_bumblezone:royal_jelly_block`,
  `netherexp:magma_cream_block`, `ironfurnaces:million_furnace`,
  `alexscaves:sundrop`, `moresnifferflowers:corrupted_sludge`,
  `enderscape:drift_jelly_block` (all `required: false`).

Housekeeping: added the `overrides/openloader/minea-sable-fixes/` →
`.pakku/overrides/config/openloader/packs/minea-sable-fixes/` mapping in
`tools/validate-pack.py`, refreshed `pakku/full-source/overrides.sha256`
(`pack.mcmeta` `3905ebcd55c6f8b04fd3c30f557b4f5a4f18e264ed4192b1a645fd94db5cfe6d`;
`bouncy.json` `bae9ef5a537c1e3ddfc9f6cead73637231ff61f3a2d78cd38db0a4d24c3714b8`), and synced the private mirror
`/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/openloader/packs/minea-sable-fixes/`.
`python3 tools/validate-pack.py` reports export pins and override checksums valid.

#### 2. Test-server console stdin (FIFO runner)

The old test wrapper used `< <(tail -f -n0 "$RUN/cmds")`; `tail` block-buffers
on a pipe, so short console commands (`save-all flush`, `stop`) were never
delivered to Java and the server had to be SIGTERM'd. Replacement runner
`/var/opencode-tmp/sable-fix-20261216/run-server.sh` (local test apparatus,
outside Git) uses `mkfifo` + `exec 3<>"$FIFO"` (holds both ends open so Java
never sees EOF) and writes commands with `printf ... >&3`. Verified with a stub
process and on all four real boots below: `save-all flush` then `stop` reached
the console, `Stopping server` + `All chunks are saved`/`All dimensions are
saved` appeared, and each process exited 0.

#### 3. Nonfatal log items dispositioned

- **RightClickHarvest 4.7.2** `Server has RightClickHarvest installed, but the
  hello packet was not received before timeout`: client-side `WARN` logged at
  most once per session (`RightClickHarvestClient` bytecode: fires when 100
  client-level ticks elapse with the server channel registered and no
  `HelloPacket`; delay resets to 100 on disconnect). On the slow workstation
  join it coincided with multi-minute client stalls; no kick, disconnect, or
  harvest failure was observed. Left at default `showServerWarning=true`;
  `config/rightclickharvest.json5` is generated by JamLib and the exact key
  (`"showServerWarning": false`) can suppress the message if a pack-level
  suppression is later wanted.
- **TMRV / JEI / Paxi / Epic Fight**: known nonfatal client startup noise
  already recorded in `research/client-fixes-2026-12-16.md` — TMRV duplicate
  EMI categories/broken recipes and JEI optional-mixin target warnings, Paxi
  unreadable dev `refmap.json` warnings (standard production-jar message), and
  Epic Fight's offline web-server `ConnectException`. No pack changes.
- **Tailcraft leftovers**: removed the untracked MMT test runtime directories
  `.mmt/` and `.runs/` from `/home/debian/.t3/projects/tailcraft` (generated by
  the Dec 15–16 Tailcraft test runs); that repository is clean again.

### Artifacts (2026-12-17 UTC, local test dirs outside Git)

Pair built with Pakku 1.5.0 JAR (SHA-256
`4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201`) from the
private mirror:

- `client.mrpack` — 48,546,956 bytes, SHA-256
  `1813cadc857cdf5e443ed8d8bbb8fb6d164d52aaae1ea8d5d365318cec268135`
- `server.mrpack` — 48,523,394 bytes, SHA-256
  `b414032455872c8b5b0a6ca386b3e4b724f07b6af9aee4b6ede31bfd4ed91627`
- `/var/opencode-tmp/sable-fix-20261216/server.zip` — 1,734,983,960 bytes,
  SHA-256 `07c3fb4fa86e07913267baab2b64e78d0ac6525fcdf78fcde6189e499a1b3772`

`tools/compare-pack-archives.py` against the previous diorama-removal pair
reports only the 4 expected extra override entries (Sable fix files on both
sides). Receipts: `/var/opencode-tmp/sable-fix-20261216/build.receipt`,
`server-zip.receipt`.

### Dedicated-server boot evidence

All boots: fresh extraction of `server.zip`, EULA accepted in the fresh test
directory, Java 25.0.5.1, one heavy JVM at a time through
`tools/heavy-jvm.py` with `MemAvailable >= 14 GiB`, and clean stop via FIFO
stdin. Logs/receipts under `/var/opencode-tmp/sable-fix-20261216/`.

| Boot | Heap | Launch (UTC) | Done line (server `Done` duration) | Tailcraft ready | Exit |
| --- | --- | --- | --- | --- | --- |
| Fresh | 8G | 03:27:31Z | 19:30:51 local (49.348s) | 03:31:01Z | 0 |
| Restart | 8G | 03:31:25Z | 19:34:43 local (33.121s) | 03:34:52Z | 0 |
| Fresh | 6G | 03:36:02Z | 19:39:12 local (45.381s) | 03:39:20Z | 0 |
| Restart | 6G | 03:39:37Z | 19:42:49 local (34.444s) | 03:42:58Z | 0 |

- Every boot loaded `minea-sable-fixes` as a data pack and logged **0**
  occurrences of `Error while loading physics` / `sable:bouncy` / `Not a JSON
  object: [{"selector"` (previous baseline logged 2+ Sable errors per boot).
- No OOM, watchdog, or crash; world saved and reloaded across restarts;
  Tailcraft started and stopped with each boot.
- Wall time launch → `Done` was ~191–200 s on fresh boots and ~191–198 s on
  restarts (`ModernFix` reports `Dedicated server took 200.203 seconds to
  load`); internal `Done (Xs)` is 33–49 s. So the under-3-minute startup target
  is not yet met on this host even though 6 GB heap now boots cleanly.
- `server-run/config/modernfix-mixins.properties` is rewritten by the pinned
  ModernFix jar on boot (adds newer default keys/comments, preserves the two
  pack overrides `mixin.perf.dynamic_resources=true` and
  `mixin.perf.faster_item_rendering=true`).

### Known limits

- Workstation client 8 GB heap single-player/menu/FPS/startup verification is
  deferred to the workstation window (after 05:00 PST Dec 17); local rendered
  joins are not human flight tests.
- 6 GB dedicated heap booted fresh and restart cleanly on an empty world, but
  long-play memory headroom with 10–15 players is unverified. The server ZIP
  template still ships `-Xmx8G` pending that decision.
- Startup wall clock (~200 s) is still slightly above the 3-minute target.
- Simple Voice Chat setup remains skipped; distribution gate blocked.


<!-- consolidated from research/train-consolidation-2026-12-16.md -->

<a id="train-consolidation-2026-12-16"></a>
## Train consolidation — 2026-12-16

Status: private candidate inputs updated and verified with fresh and restart dedicated
server boots, plus a workstation client smoke test (title screen, creative world creation,
clean close). Gameplay/precise train-feature checks remain open. No publication approval;
distribution gate remains blocked.

### What changed

- Updated **Create Train Parts** from 0.6.1 (`hIS9Wkk7`) to **0.7.0**
  (`create_train_parts-0.7.0-1.21.1-6.0.10-281.jar`, Modrinth version `KSmAPzBl`,
  sha512 `9284b4fbd94af348e390a20cc1723b218535961980440889be91c25986048761a425038e5d6979921152c655e585f77044c9a5d58c32847c0bb2d140420e146d`,
  sha1 `369292fd77f4078ebc15c0a8f1d2e4a5eac9326b`, 1,630,977 bytes, side BOTH) in
  `pakku/full-source/pakku.json` and `pakku/full-source/pakku-lock.json`.
- Removed seven train/rail addons from `pakku/full-source/pakku.json` and
  `pakku/full-source/pakku-lock.json` (Create Dual Gauge Track also removed from the
  external refs in `pakku/full-source/export-pins.json`):
  - **Create: Threaded Trains** `createthreadedtrains-neoforge-1.21.1-1.0.0.jar`
    (Modrinth `ry1hvo4l`; thread-safety/freeze risk).
  - **Track API** `TrackAPI-1.21.1-neoforge-1.3.jar` (Modrinth `HUL3JKm5`; unused
    library).
  - **Create: Immersive Signals** `extended-signals-common-1.9.35-beta-git-70c423f-t2026-10-24T12-12-05.127942200Z-1.21.1.jar`
    (Modrinth `cxiA1g35`; no content pack installed).
  - **Modern Train Parts** `moderntrainparts-0.2.5-neoforge-mc1.21.1-cr6.0.10.jar`
    (Modrinth `l2cuppxH`; pantograph role now covered by Create Train Parts 0.7.0).
  - **Create Train Utilities (Create Train Doors)** `trainutilities-neoforge-3.1.0.jar`
    (Modrinth `MeF3ulWd`; overlapping passenger-stock addon).
  - **Create Dual Gauge Track** `create_dual_guage_track-2.0.1-neoforge-1.21.1.jar`
    (external pin; CurseForge `CF 9516609`; narrow-gauge niche, ARR notice).
  - **Create: Parallel Tracks** `create_parallel_tracks-1.0-SNAPSHOT.jar` (Modrinth
    `AKVCHOkH`; snapshot jar, provenance-thin).
- Kept **Create**, **Create: Steam 'n' Rails** `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar`,
  **Create: Loconautics** `loconautics-0.1.4BETA.jar`, **Create Train Parts 0.7.0**,
  **Create: Blocks & Bogies**, **Create: Train Lights**, and **Create: Rail Grinding**.
- Updated `research/mod-registry.csv` and `research/pack-mods.csv` through
  `research/candidate-trials/build_mod_registry.py` (also restored the existing
  Cablecars/Railways Untold removal entries into the generator so regeneration does not
  revert them; corrected a nullable slug read for the type checker).
- Scanned every JAR in the 609-JAR server set (`mods.toml`/`neoforge.mods.toml`
  dependency blocks): **zero retained dependents** on the seven removed mod ids.
  `architectury` is still required by 15 remaining mods and `dragonlib` by 2; neither is
  orphaned by this removal.

### Candidate artifacts (2026-12-16)

Built with `tools/build-pakku.sh` from `/var/opencode-tmp/diorama-20261215/private`
using the pinned Pakku 1.5.0 JAR; local artifacts are under
`/var/opencode-tmp/train-consolidation-20261216/` (outside Git).

- Client MRPACK: 48,464,699 bytes, SHA-256
  `a3d0160863da819c775efaece8fdd238efb6251643721ae1a8db39226e60b6e4`,
  647 mod files (+4 resource/shader index files; 651 index files total).
- Server MRPACK: 48,441,990 bytes, SHA-256
  `ab3be95f2ab15c89860403a1063c34ba588d1f4045d10b3f6b43309eb75d01c7`,
  605 mod files.
- Server ZIP: 1,783,359,011 bytes, SHA-256
  `d75f6ac4e9ed290d2f3f0e1a34bbcff197111cebee203326a3e2a0dd698cfc3b`
  (609 server mods after embedded overrides, 1017 entries).
- Receipts: `build.receipt`, `server-zip.receipt`, `pair-check.receipt` in the artifact
  directory. Pair inspection confirms all seven removed JARs are absent from both
  MRPACKs; Create Train Parts 0.7.0, Loconautics, Steam 'n' Rails, Blocks & Bogies,
  Train Lights, Rail Grinding, and Pantographs & Wires are present.

### Verification

#### Dedicated server, fresh world (boot 1)

- Receipt/log/state: `fresh-boot.receipt`, `timeline.txt`, `server.out`,
  `boot-state.txt`, `server.exit`.
- Gate `MemAvailable` 12,400,184 kB (≈11.83 GiB) at launch 2026-12-16T19:53:49Z;
  `Done (68.937s)` at 19:58:40Z; Tailcraft ready at 19:58:51Z; clean save/stop with exit
  code 0 at 19:59:00Z.
- Runtime state at ready: Java RSS 10,257,364 kB; Tailcraft helper RSS 27,308 kB;
  TCP 25565 and UDP 25565 listening. Tailcraft created `config/tailcraft.json` and
  `config/tailcraft/server.key` (mode 600). No removed-mod references or
  removal-related boot exceptions in `server.out`.
- Test server copy used `online-mode=false` for the isolated local run; the built server
  ZIP default remains `online-mode=true`. All workshop dimensions saved; no watchdog or
  out-of-memory event.

#### Dedicated server, restart (boot 2)

- Receipt/log/state: `restart-boot.receipt`, `timeline-restart.txt`,
  `server-restart.out`, `restart-state.txt`, `server-restart.exit`.
- Gate `MemAvailable` 11,832,336 kB (≈11.28 GiB) at launch 2026-12-16T20:03:57Z;
  `Done (44.897s)` at 20:08:35Z; Tailcraft ready at 20:08:45Z; clean stop exit 0 at
  20:08:55Z.
- Runtime state: Java RSS 10,098,456 kB; Tailcraft helper 27,136 kB; TCP 25565 connect OK;
  TCP+UDP 25565 listening. Tailcraft server key hash stable
  (`495c9e90c17969d14139ca50be65b1cf134ad9cd4aaae813ccc67ed3fb424a4b` before and after).
  World and Tailcraft config persisted; no removed-mod references or boot exceptions.

#### Workstation client smoke test (exact client archive)

- Exact client MRPACK `a3d01608…e6b4` (SHA-256 prefix/suffix) was imported into a fresh
  Prism instance (`mineaeronatics-train-smoke`) at 14 GB heap. JVM start 12:19:57
  (Azul Zulu 21.0.13.1); title screen first visually confirmed 12:33:53 (~13m56s after
  JVM start; 771 mods in footer). Single-player Creative world created, player joined,
  first world render 12:48:11, clean window-close/save/exit 13:03:36. No crash, FATAL,
  OOM, or mixin apply failure.
- Mod presence confirmed in instance: Train Parts 0.7.0, Blocks & Bogies 1.0.8,
  Loconautics 0.1.4BETA, Rail Grinding 1.2.2, Steam 'n' Rails 0.3.0-beta.2, Train Lights
  1.2.0. Removed mods absent: Threaded Trains, Track API, Immersive Signals, Modern Train
  Parts, Train Utilities, Dual Gauge Track, Parallel Tracks. `Create Train Parts` tab
  registration is confirmed from the jar and items appeared in EMI search; a clean
  screenshot of the dedicated creative tab was not captured (open gap).
- New severe-world flags observed during the smoke: YAMO synchronous structure scan of
  15,305 structures (2% after ~6 min, projected ~4.8 h) coincided with tick stalls and
  two ~40s ModernFix server watchdog errors; EMI in-world reload took ~9m43s (search NPE
  while index unready); heap hit 90% warning at 14 GB; Cosmonautics/Sable world-size
  prompt appeared unanswered; Chunksmith/StreamsReflowing worldgen warnings. Log details
  are queued in `research/client-log-followups-2026-12-16.md`. No pack inputs changed for
  these flags.

#### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid.
- Full fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python
  tools/check.py --self-test && ... tools/check.py`): run and recorded in
  `fence.receipt` after the final record/changelog edit.

### Known limits / follow-ups

- Client join / single-player gameplay for this exact pair is tracked below
  (workstation smoke test). Dedicated boots prove startup and persistence, not gameplay.
- **Create: Pantographs & Wires 1.21.1-beta-0.2.3-C6** (`pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar`,
  Modrinth `VzdCnMqW`) remains installed. It was discovered after the approved removal
  list and overlaps Create Train Parts 0.7.0's catenary/pantograph feature; it was not
  removed because it was outside the approved directive. Decide separately whether to
  remove it.
- Train Parts 0.7.0's new catenary/electrification features and the retained train mods
  have not been exercised in gameplay; only server/client load verification is done.
- Distribution gate remains blocked; these are private candidate inputs only.


<!-- consolidated from research/vmp-railways-removal-2026-12-16.md -->

<a id="vmp-sable-vmp-compatibility-create-railways-navigator-removal-2026-12-16"></a>
## VMP / Sable VMP Compatibility / Create Railways Navigator removal — 2026-12-16

Status: removed from pack inputs; standalone export/server ZIP/dedicated boot verified in the receipts below, and the final combined pair (including these removals, the Chipped/Athena purge, redundancy cleanup, APT configs, and Tailcraft) passed fresh and restart dedicated boots. See [combined verification](research/archive/snapshots-2026-12.md#redundant-performance-mods-apt-feature-cleanup-2026-12-16). Client join/gameplay untested.

### What changed

- Removed **Very Many Players (NeoForge) 0.2.0+beta.7** (`vmp-neoforge-mc1.21.1-0.2.0+beta.7-neoforge.jar`, Modrinth project `Qm8qDPDy`, version `21419Ub4`, side SERVER, MIT) from `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, and `research/pack-mods.csv`; marked removed in `research/mod-registry.csv`.
- Removed **Sable VMP Compatibility 1.0.0** (`vmp_sable_compat-1.0.0.jar`, Modrinth project `RuZTms4v`, version `UD1oU2dl`, side BOTH, MIT), its companion patch.
- Removed **Create Railways Navigator 0.10.1-beta** (`createrailwaysnavigator-0.10.1-beta+mc1.21.1-neoforge.jar`, Modrinth project `Dq3STxps`, version `RE5hZMo7`, side BOTH, LGPL-3.0-or-later).
- User requested removal after boot/runtime profiling identified VMP entity tracking and Create Railways Navigator route planning as large runtime costs. Dependency scan over the server JAR set showed **zero retained jars depending on any of the three removed modids**. No tracked configs or overrides referenced them.
- Single-player fix (worktree): `pakku/full-source/export-pins.json` external pin for **Aeronautical Explorations 1.0.3** changed `side` from `SERVER` to `BOTH` so it ships in `client.mrpack` as well as `server.mrpack`; a server-side external pin was the only server mod missing from the client export. `tools/validate-pack.py` passes. (Previously the 15 Pakku-lock `SERVER` projects already shipped in `client.mrpack` because the manifest side is `BOTH`; this was the one true client-export gap.)
- Kept `research/candidate-trials/build_mod_registry.py` removals (`REMOVED`/`REMOVED_EXTRA`/`REMOVED_SLUG`) so future registry regen preserves the removal history.

### Receipts

#### Receipt - VMP and Create Railways Navigator dependency scan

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

### Export and server ZIP

Built canonical pair with `bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/removal-20261216` and server ZIP with `python3 tools/build-server-zip.py --source /var/opencode-tmp/removal-20261216/server.mrpack --output /var/opencode-tmp/removal-20261216/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`.

#### Receipt - VMP/Railways removal export and server ZIP verification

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

<!-- added 2026-12-17: work order W-49/W-50 and data-pack follow-up fixes -->

<a id="data-pack-fixes-and-current-head-verification-2026-12-17"></a>
## Data-pack fixes and current-HEAD verification — 2026-12-17

Status: tracked overrides, private witness mirror, and `overrides.sha256` updated;
pair/ZIP rebuilt; fresh and restart dedicated boots passed at Java 21. Client
resource reload/visual checks remain under the work order (W-07). This build also
covers the CarryOnAeroCompat (`fdd49dc`) and MoreCulling/QoL-trio (`7ce1d32`)
removals that had no prior build/boot receipt.

### What changed

Extended `overrides/openloader/minea-recipe-fixes/` (tracked reference + private
`.pakku` mirror + `pakku/full-source/overrides.sha256`), keeping the existing
OpenLoader filter pattern:

- **Bountiful Fares 3.1.2 milling recipe**: filter and replace
  `data/bountifulfares/recipe/rice_from_rice_panicle_milling.json` (shipped in
  the mod's auto-loaded `farmersdelight_dat` resource pack with obsolete
  `result`/`result_count` keys; `MillingRecipe$Serializer` requires `primary` +
  `primary_category`). Replacement: 2 `farmersdelight:rice` from
  `farmersdelight:rice_panicle`, category `materials`, group `rice`.
- **IDA 2.1.3 map trades**: filter and replace
  `data/integrated_api/integrated_structure_map_trades/idas_maps.json` with the
  14 uppercase `BANNER_*` `mapIcon` values lowercased (invalid
  `ResourceLocation`s caused IntegratedAPI map-decoration key errors).
- **Advancement parents** (filter + corrected parent):
  - `dungeons-and-taverns-v4.4.4`: `wander_add_map` and
    `give_quest_trader_trade` `minecraft:root` → `nova_structures:root`.
  - `DungeonsArise-1.21.1-2.1.68-release`: `find_fishing_hut` and
    `find_thornborn_towers` missing `find_small_prairie_house` parent →
    `dungeons_arise:wda_root`.
  - `Jadens-Nether-Expansion-2.4.1`: `big_brain_time` parent →
    `netherexp:nether/brain_food`.

### Verification

Artifacts (local, outside Git, `/var/opencode-tmp/wo2-20261217/`):

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` (641 index files) | `0eeff8e48407987df2190cc40a53be587de7cc1bdaf673d2dec23892e5b282c0` |
| `pair/server.mrpack` (594 index files) | `7fd0cd8dc1bbe877a09f4c5c1b6e81d0f2359836c8f787a90f9a071343a6a50e` |
| `server.zip` (598 server mods, 1016 entries) | `c6966c1b8e2ea55edb2c873a9013f4fd4bfcaffe2642fc1f93ce00371f98d4ff` |

- Fresh extracted `server.zip`, isolated test copy, Java 21 `-Xmx8G`, runtime
  lock held: `Done (72.076s)`, Tailcraft ready, `save-all flush` + `stop`,
  exit 0, `stopping=yes`, `chunks_saved=yes`.
- Restart same world: `Done (33.153s)`, Tailcraft ready, save + stop, exit 0,
  `stopping=yes`, `chunks_saved=yes`.
- Fresh-log error counts after the fixes: `rice_from_rice_panicle` 0 (was
  logged per reload), `map_decoration_type / null` 0 (was 14 per reload),
  `Couldn't load advancements` 0 (was 4 per reload). Remaining
  `Integrated API Error ... idas:dread_citadel` is the untouched Ice-and-Fire
  spawner list (W-54).
- Removals absent from pair: `moreculling`, `easy-anvils`, `easy-magic`,
  `visual-workbench`, `carryonaerocompat`; `puzzleslib` and Tailcraft retained.
- Test-copy-only port workaround: the host's separate `amp` server holds UDP
  24454 and TCP/UDP 25566; the isolated test copy used `voicechat` port 24455
  and Chunksmith `lodBackchannelPort` 25568. Pack configs were not changed.
- Earlier build of the removal-only HEAD (`/var/opencode-tmp/wo-20261217/`,
  before these data-pack fixes) also passed fresh `Done (86.112s)` and restart
  `Done (34.690s)` with exit 0; client.mrpack SHA-256
  `e740838aec39323682c88121cd090ecb622cd1e9642acd56206c2f6cbc669f36`,
  server.mrpack `203e26f721dadc8c5a0795dcd9bb629255ebbf577a5da888872483190b9e703e`,
  server.zip `26f00aa601c355e51b6407bdf1ed0c43a2fd08774112ea9d099ad05e60e457c8`.
- Not run: client resource-reload/visual verification, gameplay; fence result
  recorded with the commit.

<!-- added 2026-12-18: work order W-61 Chunksmith LOD config change -->

<a id="chunksmith-lod-disabled-2026-12-18"></a>
## Chunksmith LOD disabled — 2026-12-18

Status: tracked config + private witness mirror + `overrides.sha256` updated;
pair/ZIP rebuilt; fresh and restart dedicated boots passed at Java 21 with LOD
generation explicitly off. No game renderer in the current pack consumes the
CSLOD store (Distant Horizons/Xaero were removed), so this removes wasted
dedicated-server LOD extraction and pregen overhead identified by W-58/W-61.

### What changed

- `overrides/config/chunksmith/config.json`: `"lodEnabled": "auto"` →
  `"lodEnabled": "false"` (minimal change; `worldEnterPregen` stays `false`;
  throttle values remain 5.1.1 defaults). Mirrored into the private
  `.pakku/overrides/config/chunksmith/config.json`; checksum line updated in
  `pakku/full-source/overrides.sha256` (config SHA-256
  `8609a7b2c463e66bcbf0dc1181650211230405f7e63028d9d7eaa1ca93d8e4f1`).
- Why: Chunksmith `lodEnabled="auto"` enables the LOD store on dedicated
  servers without a renderer, and `lodFromExploredChunks=true` synchronously
  extracts LODs on explored chunk save/unload; upstream measures roughly half
  pregen throughput with LOD store enabled. `lodEnabled=false` disables the
  store, extraction and LOD backchannel/index.

### Verification

Artifacts (local, outside Git, `/var/opencode-tmp/wo5-20261218/`):

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` | `2f143f865015512196dbda4d520bc7dd45ca2a3c551283d2a35fd56100c09b56` |
| `pair/server.mrpack` | `c54f80e3b89f649db3bb38d36889edc66ab170198406e3f23783432493d6c62c` |
| `server.zip` (598 server mods, 1016 entries) | `0bd4b94f8e5a1021af93f8eb007f897d5881430cdc00f8758dbcd881024b5201` |

- Fresh extracted `server.zip`, isolated test copy, Java 21 `-Xmx8G`: `Done
  (105.069s)`, Tailcraft ready, save + stop, exit 0, `stopping=yes`,
  `chunks_saved=yes`.
- Restart same world: `Done (38.706s)`, save + stop, exit 0, `stopping=yes`,
  `chunks_saved=yes`.
- Both boots logged `Chunksmith: LOD generation off (lodEnabled=false set
  explicitly in the config)` and `Chunksmith: LOD is disabled; not serving
  LODs`; no LOD store directory created under `world/`. Packed
  `config/chunksmith/config.json` in the server ZIP has `"lodEnabled": "false"`.
- Test-copy-only port workaround unchanged: host `amp` server holds UDP 24454;
  isolated test copy used `voicechat` port 24455 (pack config untouched).
- Not run: live 6 GB pregen throughput comparison (still W-20); if an optional
  LOD consumer is later intended, revisit `lodEnabled` (or keep it enabled with
  `lodFromExploredChunks:false`).

<!-- added 2026-12-18: work order W-60 C2ME DFC debug dump suppression -->

<a id="c2me-dfc-dump-suppression-2026-12-18"></a>
## C2ME DFC debug dump suppression — 2026-12-18

Status: shipped in embedded mineaero-core 0.1.1; pair/ZIP rebuilt; fresh and
restart dedicated boots passed at Java 21. Client-side in-world verification
remains under W-07. Resolves work-order W-60.

### What changed

- Added `mineaero-core/src/main/java/io/mineaero/core/mixin/C2meGenDumperMixin.java`:
  targeted `@Mixin(targets = "com.ishland.c2me.opts.dfc.common.gen.GenDumper")`
  HEAD-cancels `dumpClass(Ljava/lang/String;[B)Ljava/nio/file/Path;` (returns
  null) and `dumpDot(Ljava/lang/String;Ljava/nio/file/Path;Ljava/util/Map;Ljava/util/function/Function;)V`
  while leaving `GenDumper.<clinit>` and C2ME's DFC compilation active.
- Registered `C2meGenDumperMixin` in `mineaero_core.mixins.json`; bumped
  `mineaero-core` version to 0.1.1 in both `gradle.properties` and
  `META-INF/neoforge.mods.toml`; updated `mineaero-core/README.md`.
- Replaced `vendor/mineaero-core/mineaero_core-0.1.0.jar` with the Gradle-built
  `mineaero_core-0.1.1.jar` (9,854 bytes, SHA-256
  `246f503c9277359d46d48bbb9e914bdd6a7d8176a9740b3a8536d25719c59aa0`,
  SHA-512 `f1fb3308077cb2f934c4f4487eb4c2a957aa1431cdecee3c0c567cd3bf5a765f6fb96d29eb46b48405c8d2e2fc830fb2d41e05f64a2ca62cf1dc2c5bb3f99384`);
  updated `pakku/full-source/export-pins.json` embedded sha512/path,
  `pakku/full-source/overrides.sha256`, private witness mirror, and
  `licenses/OVERRIDE-NOTICES.md`.
- Why: C2ME's `BytecodeGen.finalizeCompilation` unconditionally wrote debug
  `.class`/`.gv` dumps to `./cache/c2me-dfc` (26 compiles/78 files/6.2 MB in
  the fresh-boot profile, ~2.65 s `dumpDot` self); baseline old jar produced 75
  files / 6.26 MB.

### Verification

- Gradle build (`mineaero-core`, Java 21, under `tools/heavy-jvm.py`) passed
  including unit tests; jar metadata confirms `modId = "mineaero_core"`,
  `version = "0.1.1"` and contains `C2meGenDumperMixin.class`.
- Rebuilt pair/ZIP under `/var/opencode-tmp/c2me-dfc-pack2-20261218/`:

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` | `45ecb3bd785d9ad34ce6d52be6c881b5e47be4c32b514ce23df5fc7f147fb5d4` |
| `pair/server.mrpack` | `c80c33da3b9d198951b8a970f51e7ea1d23bf1b6391e7ea4a53b60c3ef4180ed` |
| `server.zip` (598 server mods, 1016 entries) | `8cb110a25a05280c7ef99e564a4d591bb3fd4f3adde059c4c6b2bc6e3131d0a9` |

- Fresh extracted `server.zip` (isolated test copy, Java 21 `-Xmx8G`, runtime
  lock held): `Done (51.266s)`, Tailcraft ready, save + stop, exit 0,
  `stopping=yes`, `chunks_saved=yes`; 25 `Density function compilation
  finished` lines; `cache/c2me-dfc` absent; no `C2meGenDumperMixin`/mineaero
  mixin errors.
- Restart same world: `Done (31.923s)`, save + stop, exit 0, 25 DFC lines,
  `cache/c2me-dfc` absent, no mixin errors.
- Test-copy-only port workaround unchanged: host `amp` server holds UDP 24454;
  isolated test copy used voicechat port 24455.
- MMT `start-check` passed the source-change test build (before metadata version
  bump); not rerun after bump. Client-side world load remains untested.

<!-- added 2026-12-18: work order W-53 create:wrench_pickup tag fix -->

<a id="wrench-pickup-tag-fix-2026-12-18"></a>
## create:wrench_pickup tag fix — 2026-12-18

Status: tracked OpenLoader pack, private witness mirror, and `overrides.sha256`
updated; pair/ZIP rebuilt; fresh and restart dedicated boots passed at Java 21.
Clears W-53.

### What changed

- `overrides/openloader/minea-recipe-fixes/pack.mcmeta`: added filter entry
  `{"namespace": "create", "path": "^tags/block/wrench_pickup\\.json$"}` (78 → 79
  block filters). The OpenLoader pack filter hides every mod-provided
  `data/create/tags/block/wrench_pickup.json` resource before the replacement
  tag is layered in, matching the working `minea-sable-fixes` bouncy-tag
  pattern; the earlier tag `remove` overlay with empty `values` did not clear
  the missing-reference error.
- Added `overrides/openloader/minea-recipe-fixes/data/create/tags/block/wrench_pickup.json`
  (`replace: true`, 938 values), the exact union of current server-pack JAR
  contributors minus `create_delete_and_repeat:copper_coghweel`. Derived from
  the current `server.zip`/lock inputs (not removed audit JARs). 15 contributors:
  CA Ship Front Decorations (7), Design n' Decor (7), AeroWarpics (16), Create
  6.0.10 (23), Create More Girder (1), Create BB (31), Create Compressed (5),
  Create: Delete and Repeat (7 raw, 6 after dropping the typo), Create
  Fantasizing (11), Create More Envelopes (4), Create Wings Plus (4),
  FXN TStorage (7), Planetary Expansion (11), Railways (800), TFMG (5). Kept
  the six `required: false` entry objects and five tag references
  (`#minecraft:buttons`, `#minecraft:pressure_plates`, `#minecraft:rails`,
  `#fxntstorage:storage_box`, `#fxntstorage:simple_storage_box`).
- Mirrored both changes into the isolated private copy
  `/var/opencode-tmp/w53-20261218/private` (canonical
  `/var/opencode-tmp/diorama-20261215/private` untouched) and refreshed
  `pakku/full-source/overrides.sha256`. Also corrected two pre-existing
  LF/CRLF hashes (`give_quest_trader_trade.json`, `wander_add_map.json`, whose
  private copies were CRLF while Git stores LF) so tracked files, private copy,
  and checksums agree and `validate-pack.py` passes.

### Verification

Artifacts (local, outside Git, `/var/opencode-tmp/w53-20261218/`):

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` | `f3637910c0320abd1f6d13fc6c136600f0c23098285af258849fd07e1bba78e4` |
| `pair/server.mrpack` | `2bb535080fdc8cbe0dc7907e2f3d81ec432620499e520cbfb9fe45382c40d362` |
| `server.zip` (598 server mods, 1017 entries) | `f4bf91985c98c03a3e663847604c91628316bed71d6e828d543211dc9bbf96f8` |
| merged wrench tag | `138bc01d0505530d6388f34d5db970a5ce86ed473264454157f4e7ac154f66f4` |
| `pack.mcmeta` | `475a32c0686a72d57e5e8d1a2be3c194f035d4e8a8563505a6e6d8ab513fe1cd` |

- Built with `bash tools/build-pakku.sh /var/opencode-tmp/w53-20261218/private <pakku-1.5.0.jar> /var/opencode-tmp/w53-20261218/pair` (Pakku 1.5.0 JAR checksum verified, Java 25) and `python3 tools/build-server-zip.py --source .../pair/server.mrpack --output .../server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`. Packed server ZIP contains the new filter entry and 938-value replacement tag.
- Fresh extracted `server.zip`, isolated test copy, Java 21 `-Xmx8G`, under `tools/heavy-jvm.py`: launch `02:22:29Z` (`MemAvailable` 15,973,840 kB), `Done (55.424s)` at `02:27:17Z`, Tailcraft ready `02:27:27Z`, `save-all flush` + `stop`, exit 0 at `02:27:37Z`, `stopping=yes`, `chunks_saved=yes`.
- Restart same world (shared runtime lock): launch `03:09:30Z` (`MemAvailable` 16,254,708 kB), `Done (35.706s)` at `03:12:55Z`, Tailcraft ready `03:13:05Z`, `save-all flush` + `stop`, exit 0 at `03:13:13Z`, `stopping=yes`, `chunks_saved=yes`.
- Fresh and restart logs both contain 0 lines matching `wrench_pickup` or `copper_coghweel`: 0 `Load My F***ing Tags` wrench warnings, 0 `KubeJS` `Couldn't load tag create:wrench_pickup` errors, and 0 `Not all defined tags ... create:wrench_pickup` entries (tag loads; the remaining block line lists only `cataclysm:*`, `create_geology:iron_host`, and `netherexp:fossil_ore_convertible`). Total KubeJS ERROR lines dropped from 48 on the prior W-61 build to 46 on both boots (the two wrench_pickup errors removed; remaining lines are unrelated missing tags). Both boots loaded the `minea-recipe-fixes` OpenLoader data pack and logged the expected test-copy state (`voicechat` port 24455, Chunksmith LOD disabled).
- Test-copy-only port workaround: host `amp` server holds UDP 24454; isolated test copy used `voicechat` port 24455 (pack config untouched).
- Fence (`/var/opencode-tmp/ruffenv/bin/python tools/check.py --self-test` then `... tools/check.py`, Ruff 0.17.5): self-test passed; Ruff, export pins/checksums, CSV schemas, Pakku metadata, and 69 unit tests OK.
- Not run: client resource-reload/visual checks; gameplay untouched.

<!-- added 2026-12-18: work order W-15/W-20 6 GB boot and bounded pregen -->

<a id="w15-w20-6gb-boot-pregen-2026-12-18"></a>
## W-15/W-20 6 GB boot and bounded Chunksmith pregen — 2026-12-18

Status: fresh boot, bounded live pregen and clean stop verified at 6 GB with
Chunksmith LOD disabled. Clears W-20's live-load check; W-15 remains open
because long play and 10–15-player headroom were not simulated, heap reached
90–92% after the pregen with an AllTheLeaks 90% notice, and the server ZIP
template still ships `-Xmx8G`.

### Snapshot and test setup

- Tested snapshot: the verified W-61 build in `/var/opencode-tmp/wo5-20261218/`,
  built from `8151c51` inputs. At test start branch HEAD `998922b` differed only
  in `docs/work-order.md`, and `pakku/full-source/{pakku.json,pakku-lock.json,export-pins.json}`
  plus Chunksmith config SHA-256 all matched the wo5 staged inputs (receipt
  below). Later main commits W-53/W-60 are outside this test snapshot.
- Reused artifacts (unchanged from W-61): `pair/client.mrpack` SHA-256
  `2f143f865015512196dbda4d520bc7dd45ca2a3c551283d2a35fd56100c09b56`;
  `pair/server.mrpack` `c54f80e3b89f649db3bb38d36889edc66ab170198406e3f23783432493d6c62c`;
  `server.zip` `0bd4b94f8e5a1021af93f8eb007f897d5881430cdc00f8758dbcd881024b5201`;
  packed `config/chunksmith/config.json` SHA-256
  `8609a7b2c463e66bcbf0dc1181650211230405f7e63028d9d7eaa1ca93d8e4f1`
  (`"lodEnabled": "false"`, throttle values 5.1.1 defaults unchanged).
- Test copy `/var/opencode-tmp/w20-20261218/server/`: fresh extraction of
  `server.zip`, EULA accepted, Java 25, `user_jvm_args.txt` with `-Xms6G`,
  `-Xmx6G`, `-XX:-UseBASE64Intrinsics`; `server-port=25565`; test-copy-only
  `voicechat` port `24455` (host `amp` holds UDP 24454; pack config untouched).
  Launched through `tools/heavy-jvm.py` with canonical shared lock
  `/home/debian/.t3/projects/mineaeronatics/run/candidate-intake/.runtime.lock`
  from a detached user unit after waiting behind other worktree boots.
- Chunksmith 5.1.1 syntax verified from the pinned JAR and local source: the
  default selection is `minecraft:overworld`, shape `square`, center `0,0`,
  radius `500`, pattern `region`; `/cs radius 512` sets both radii; `/cs start`
  starts the current selection; progress/status/debug/pause/cancel are
  `/cs progress`, `/cs status`, `/cs debug`, `/cs pause`, `/cs cancel` and
  `/cs confirm`.

### Timeline (UTC, 2026-12-18)

- `03:13:13Z` launch (`MemAvailable` 16,258,516 kB).
- `03:16:43Z` fresh `Done (48.902s)` (boot wall 211 s); `03:16:53Z` Tailcraft
  ready; `03:16:55Z` Chunksmith logged `LOD generation off (lodEnabled=false set
  explicitly in the config)` and `LOD is disabled; not serving LODs`; voicechat
  server started at port `24455`.
- `03:17:05Z` `/cs status`: `Chunksmith 5.1.1`, `Pre-generation: nothing
  running.`, `LOD: not available on this platform`. `/cs selection` at
  `03:17:06Z` confirmed overworld/square/0,0/radius 500; `/cs radius 512` at
  `03:17:08Z`; `/cs debug` baseline at `03:17:07Z`: `heap=5115MB of 6144MB
  (83 pct)`, `Dispatch: no generation task running`, auto-pause enabled.
- `03:17:10Z` `/cs start`: `Task started in minecraft:overworld for the square
  region centered at 0, 0 with radius 512.` Selection is 65×65 = 4,225 chunks;
  pre-scan found 49 already-generated chunks in 26 ms (skipped without loading).
- `03:17:10Z–03:20:10Z` bounded pregen (180 s cap): processed 3,186 chunks
  (75.41%), 49 skipped, 3,137 newly generated; overall average 17.7 processed
  cps / 17.4 new cps; reported rates ramped from 0.4 cps to 18–31 cps, final
  `Rate: 21.2 cps`, ETA `0:00:48` at cap.
- `03:20:11Z` `/cs pause`; `03:20:14Z` `/cs cancel`; `03:20:16Z` `/cs confirm`
  logged `Cancelling all tasks.`; `03:20:21Z` `Task stopped for
  minecraft:overworld.`; post-status at `03:20:26Z` showed nothing running.
- `03:20:29Z` FIFO `save-all flush`, then `stop`; `Saved the game`, `Stopping
  server`, every dimension `All chunks are saved`; exit 0 at `03:20:37Z` (total
  wall 444 s); 15 overworld region files, 56 MB region / 62 MB world.

### Memory and throttle observations

- RSS / host MemAvailable sampled every 5 s (`memory.csv`): post-boot RSS
  7,912–7,929 MB (host available 8,069–8,083 MB); pregen RSS 7,964–8,158 MB,
  mean 8,058.7 MB (host available min 7,665 MB, mean 7,940.7 MB); post-pregen
  peak RSS 8,168 MB (host available min 6,557 MB before process exit); whole-run
  RSS mean 7,446.7 MB; no `OutOfMemory` entries. Host MemAvailable is
  host-wide (includes the unrelated amp server and agents), not server-only
  headroom.
- Heap reported by `/cs debug`: boot 5,115/6,144 MB (83%); pregen samples up to
  5,549/6,144 MB (90%) at `19:18:37` and 5,422 MB (88%) at `19:20:09`;
  post-pregen `19:20:28` 5,630/6,144 MB (92%). At `19:20:29Z` AllTheLeaks
  logged `You reached 90% memory usage...` (one `BlockTestLevel` object; 2,092
  `LevelChunk` entries) before save; no crash. This tight headroom is why W-15
  stays open and the server ZIP template keeps `-Xmx8G`.
- Throttle (defaults: `ioThrottle=true`, `throttleTargetMspt=150`,
  `throttleMaxChunkMillis=750`, `throttleMaxQueuedWrites=800`,
  `throttleMaxAddedChunks=0`, `throttleMaxHeapPercent=85`,
  `throttleTickBudgetMillis=25`, `throttlePlayerReserveMillis=20`,
  `throttleCeilingMillis=150`, `autoPauseOnOverload=true`,
  `autoPauseGraceSeconds=120`, `dispatchMaxConcurrent=200`,
  `pregenSettle=true`): width started 200/200 with 199/200 dips and recoveries.
  At `19:18:29` (80 s in) tick budget showed `baseline=50.0ms ourCost=34.0ms
  allowance=68.0ms target=118.0ms`; at `19:18:30` width dropped `199→98`
  (`I/O throttle rate set to 98/200`), `knownGood=98`. Width held 97–98/200
  through the cap (last debug `inFlight=98 width=98 of 200 knownGood=98
  rendererQueue=0`); 18 throttle-rate events total; post-pause drain set
  47/200 at `03:20:12Z`. Auto-pause stayed `enabled=true autoPaused=false
  repeats=0` with 0 `AUTO-PAUSED` log lines. Four `Can't keep up!` warnings
  occurred: 2,367 ms/47 ticks at `03:16:58Z`; 7,612 ms/152 ticks at
  `03:18:29Z`; 2,134 ms/42 ticks at `03:19:17Z`; 2,575 ms/51 ticks at
  `03:20:32Z` during save.
- Chunksmith `worldgen overreach` warnings were diagnostic-only: two at boot
  (`tfmg:oil_deposit` 23 blocks; `create_geology:rutile_vein` 2,963 blocks) and
  one during pregen (`create_geology:rutile_vein` 30 blocks at `19:20:20Z`);
  plus the start info line for overreach diagnostics. No other Chunksmith
  warnings; no `AUTO_PAUSED`.

### LOD-off, StreamsReflowing and error checks

- No LOD store/index: both boot logs show LOD disabled/not serving; `/cs
  status` reports `LOD: not available on this platform`; no backchannel bind or
  LOD lines; filesystem scan of `server/world` finds no `chunksmith`, `lod` or
  `cslod` store directory/file (only `config/chunksmith/config.json` and the
  cancelled task state `config/chunksmith/tasks/minecraft/overworld.properties`).
- StreamsReflowing: 0 `fell back` / `preload wait` / `generating on` lines in
  this boot/pregen; only pre-existing biome mob-category warnings for
  `quark:stoneling` and `quark:toretoise` (unrelated).
- Existing fixed errors remain 0: `rice_from_rice_panicle` 0,
  `map_decoration_type` 0, `Couldn't load advancements` 0; baseline items
  remain (`idas:dread_citadel` 2, `clipboardslot` 6, `wrench_pickup` 5 on this
  pre-W-53 wo5 snapshot); `Failed to start` 0.
- Evidence artifact hashes under `/var/opencode-tmp/w20-20261218/`: `server.out`
  `0204d0fd2e93d876066a204c0c187db4eaa18947bd8a0062cfe7ac33d71a7551`;
  `timeline.txt` `fe8d8b4b5b63847667ba3bad84233fce017ab047efba3ae69e041f94a7cf6fa6`;
  `memory.csv` `d15e539d17093dd73358344fc67e06043f690816175e655720095d27ebb3ff88`;
  `server/config/chunksmith/config.json` `8609a7b2…`;
  `server/config/voicechat/voicechat-server.properties`
  `daa9114bc769651b572073ada1baf9f20ac5752f3bcc503c28733e4abdf3fcf7`;
  `server/world/level.dat`
  `513d5d594c4bf52f23dcf2c0ab2408495cfbc62648cb7aa3b6f1411c4f30a52a`.
  Two earlier attempts under `failed-run1/` and `failed-run2/` were discarded
  after host contention and session restarts interrupted boot; only this
  completed clean run is evidence.
- Limits: zero players, bounded pregen stopped at 75.4% by the 180 s cap, no
  client join, no long-play or 10–15-player simulation; W-15 remains open.

### Receipts

### Receipt - W-15/W-20 input and artifact identity (W-61 wo5 build; branch inputs 8151c51/998922b)

- Exit: 0
- Recorded: 2026-12-18T03:23:13Z
- Working directory: /home/debian/.t3/worktrees/projects/work-order-w20-6gb-0c6534924145331d/mineaeronatics
- Platform: Linux-7.3.4+deb13-amd64-x86_64-with-glibc2.41
- Python: 3.13.5
- Git: 3c03ee84d33ac855d8181bf0e97034e3ec3ea4ad (clean)

Command:

```sh
bash /var/opencode-tmp/w20-20261218/identity_check.sh
```

Output:

```text
bfbf84d970f18fc4dc8f3b5cdefbb7236e255e637821c759c6616f86c383acff  pakku/full-source/pakku.json
ed235b11cb8e3fdaf40ef61540837a53853f425b934a5cf5e59b2123d397b9cc  pakku/full-source/pakku-lock.json
9421b18100a97ed0ee0fc73c3bea6d1427b16547d9853447d7ed55bb69a7fb70  pakku/full-source/export-pins.json
8609a7b2c463e66bcbf0dc1181650211230405f7e63028d9d7eaa1ca93d8e4f1  overrides/config/chunksmith/config.json
bfbf84d970f18fc4dc8f3b5cdefbb7236e255e637821c759c6616f86c383acff  /var/opencode-tmp/wo5-20261218/source/pakku.json
ed235b11cb8e3fdaf40ef61540837a53853f425b934a5cf5e59b2123d397b9cc  /var/opencode-tmp/wo5-20261218/source/pakku-lock.json
9421b18100a97ed0ee0fc73c3bea6d1427b16547d9853447d7ed55bb69a7fb70  /var/opencode-tmp/wo5-20261218/source/export-pins.json
8609a7b2c463e66bcbf0dc1181650211230405f7e63028d9d7eaa1ca93d8e4f1  /var/opencode-tmp/wo5-20261218/source/.pakku/overrides/config/chunksmith/config.json
2f143f865015512196dbda4d520bc7dd45ca2a3c551283d2a35fd56100c09b56  /var/opencode-tmp/wo5-20261218/pair/client.mrpack
c54f80e3b89f649db3bb38d36889edc66ab170198406e3f23783432493d6c62c  /var/opencode-tmp/wo5-20261218/pair/server.mrpack
0bd4b94f8e5a1021af93f8eb007f897d5881430cdc00f8758dbcd881024b5201  /var/opencode-tmp/wo5-20261218/server.zip
8609a7b2c463e66bcbf0dc1181650211230405f7e63028d9d7eaa1ca93d8e4f1  -
docs/work-order.md
tests/test_validate_pack.py
tools/validate-pack.py
```

### Receipt - W-15/W-20 6 GB fresh boot, bounded pregen, memory, LOD absence and warnings

- Exit: 0
- Recorded: 2026-12-18T03:23:16Z
- Working directory: /home/debian/.t3/worktrees/projects/work-order-w20-6gb-0c6534924145331d/mineaeronatics
- Platform: Linux-7.3.4+deb13-amd64-x86_64-with-glibc2.41
- Python: 3.13.5
- Git: 3c03ee84d33ac855d8181bf0e97034e3ec3ea4ad (clean)

Command:

```sh
python3 /var/opencode-tmp/w20-20261218/summarize.py
```

Output:

```text
0bd4b94f8e5a1021af93f8eb007f897d5881430cdc00f8758dbcd881024b5201 /var/opencode-tmp/wo5-20261218/server.zip
2f143f865015512196dbda4d520bc7dd45ca2a3c551283d2a35fd56100c09b56 /var/opencode-tmp/wo5-20261218/pair/client.mrpack
c54f80e3b89f649db3bb38d36889edc66ab170198406e3f23783432493d6c62c /var/opencode-tmp/wo5-20261218/pair/server.mrpack
8609a7b2c463e66bcbf0dc1181650211230405f7e63028d9d7eaa1ca93d8e4f1 /var/opencode-tmp/w20-20261218/server/config/chunksmith/config.json
0204d0fd2e93d876066a204c0c187db4eaa18947bd8a0062cfe7ac33d71a7551 /var/opencode-tmp/w20-20261218/server.out
fe8d8b4b5b63847667ba3bad84233fce017ab047efba3ae69e041f94a7cf6fa6 /var/opencode-tmp/w20-20261218/timeline.txt
d15e539d17093dd73358344fc67e06043f690816175e655720095d27ebb3ff88 /var/opencode-tmp/w20-20261218/memory.csv
---
LOG [19:16:43] [Server thread/INFO] [minecraft/DedicatedServer]: Done (48.902s)! For help, type "help"
LOG [19:16:55] [Server thread/INFO] [Chunksmith/]: Chunksmith: LOD generation off (lodEnabled=false set explicitly in the config)
LOG [19:16:55] [Server thread/INFO] [Chunksmith/]: Chunksmith: LOD is disabled; not serving LODs
LOG [19:16:55] [VoiceChatServerThread/INFO] [voicechat/]: [voicechat] Voice chat server started at port 24455
LOG [19:17:10] [Server thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] Task started in minecraft:overworld for the square region centered at 0, 0 with radius 512.
LOG [19:20:11] [Server thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] Task paused for minecraft:overworld.
LOG [19:20:16] [Server thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] Cancelling all tasks.
LOG [19:20:21] [Chunksmith-minecraft:overworld Thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] Task stopped for minecraft:overworld.
LOG [19:20:32] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
LOG [19:20:34] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
PROGRESS first ('19:17:20', 2, 0.05, 0.4, 0, 2) last ('19:20:10', 3186, 75.41, 21.2, 49, 3137) avg_processed_cps 17.7 avg_new_cps 17.4 max_reported 31.2
THROTTLE events 18
THROTTLE [19:18:30] [Server thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] I/O throttle rate set to 98/200
THROTTLE [19:19:20] [Chunksmith-minecraft:overworld Thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] I/O throttle rate set to 98/200
THROTTLE [19:19:42] [Chunksmith-minecraft:overworld Thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] I/O throttle rate set to 98/200
DISPATCH first [19:17:21] [Server thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] Dispatch: inFlight=200 width=200 of 200 (ceiling) knownGood=none yet rendererQueue=0 on=dedicated
DISPATCH last [19:20:09] [Server thread/INFO] [minecraft/MinecraftServer]: [Chunksmith] Dispatch: inFlight=98 width=98 of 200 (ceiling) knownGood=98 rendererQueue=0 on=dedicated
AUTOPAUSE autoPaused_true 0 AUTO_PAUSED_lines 0
COUNT "Can't keep up" 4
COUNT 'java.lang.OutOfMemory' 0
COUNT 'You reached 90% memory usage' 1
COUNT 'worldgen overreach:' 3
COUNT 'Failed to start' 0
CHECK 'rice_from_rice_panicle' 0
CHECK 'map_decoration_type' 0
CHECK "Couldn't load advancements" 0
STREAMS_FALLBACK 0
MEM all_rss_max 8168.0 mean 7446.7 min_host_avail 6557.0
MEM post_boot n 3 rss_min 7912.0 rss_max 7929.0 rss_mean 7920.7 avail_min 8069.0
MEM pregen n 38 rss_min 7964.0 rss_max 8158.0 rss_mean 8058.7 avail_min 7665.0
MEM post_pregen n 3 rss_min 8165.0 rss_max 8168.0 rss_mean 8167.0 avail_min 6557.0
LOD_WORLD_DIRS []
TASK_FILES ['server/config/chunksmith/config.json', 'server/config/chunksmith/tasks/minecraft/overworld.properties']
WORLD_REGION 15
```

<!-- added 2026-12-18: work order W-55 Create: Engineering Curios fixes -->

<a id="create-engineering-curios-fixes-2026-12-18"></a>
## Create: Engineering Curios fixes — 2026-12-18

Status: tracked overrides, private witness mirror, and `overrides.sha256` updated;
pair/ZIP rebuilt; fresh and restart dedicated boots passed at Java 21. Client
resource-reload/visual checks were not run.

### What changed

Extended `overrides/openloader/minea-recipe-fixes/` (tracked reference + private
`.pakku` mirror + `pakku/full-source/overrides.sha256`), keeping the existing
OpenLoader filter pattern:

- **Create: Engineering 1.0.0 `clipboardslot`**: filter and replace
  `data/createengenieering/curios/slots/clipboardslot.json` (shipped 0 bytes;
  caused `Couldn't parse data file createengenieering:clipboardslot` and
  `clipboardslot is not a registered slot type!`). Replacement uses only keys
  accepted by Curios 9.6.1 `CuriosSlotManager.fromJson` (`size`, `icon`,
  `add_cosmetic`) with the built-in `curios:slot/empty_curio_slot` icon.
- **Suit item tag**: filter and replace
  `data/createengenieering/curios/tags/item/suit.json` with the registered
  `createengenieering:engenieerssuit` item id (was misspelled
  `createengineering:`). Curios 9.6.1 loads item tags through the vanilla
  `data/curios/tags/item/<tag>.json` path (`curios:tag` validator checks
  `curios:<slot>` / `curios:curio`); the upstream
  `data/createengenieering/curios/tags/item/...` path is not a loaded tag, so a
  canonical `data/curios/tags/item/suit.json` with the same corrected item id was
  added in the same pack.
- Also aligned the two pre-existing W-52 advancement checksum entries
  (`give_quest_trader_trade.json`, `wander_add_map.json`) with the tracked LF
  files and normalized those two files in this branch's private copy, so
  `validate-pack.py` and `stage-private-inputs.sh` pass on the branch.

### Verification

Artifacts (local, outside Git, `/var/opencode-tmp/w55-20261218/`):

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` (641 index files) | `8542ba15ce4226b18a550da618c94b93b8b52ec3e0dea3e5034c855c3c3e9095` |
| `pair/server.mrpack` (594 index files) | `392a03c9ba5e7d74cc5d6c6ccf50ecb80989babdda7533af577efeac453602ae` |
| `server.zip` (598 server mods, 1019 entries, 1734.6 MB) | `7df9c95118fae570c022dc00fade19f51594e614cc80cd8dc1fa43a6ec188288` |

- Fresh extracted `server.zip`, isolated test copy, Java 21 `-Xmx8G`, runtime
  lock held: `Done (48.741s)`, Tailcraft ready, `save-all flush` + `stop`,
  exit 0, `stopping=yes`, `chunks_saved=yes`; `fresh/server.out` SHA-256
  `079494ed03c0d4ee113b3384780f7e14ac90f76a599c8901cae8b39556688784`.
- Restart same world, Java 21 `-Xmx8G`, runtime lock held: `Done (39.545s)`,
  Tailcraft ready, `save-all flush` + `stop`, exit 0, `stopping=yes`,
  `chunks_saved=yes`; `restart/server.out` SHA-256
  `c9e9be1b759c1836fecf23e5cff94f9c33e857fd421bd263cd1ca7ed9794dfaf`.
- Fresh and restart logs: `Loaded 27 curio slots` (baseline 26) in both reload
  passes; `Couldn't parse data file createengenieering:clipboardslot` 0 and
  `clipboardslot is not a registered slot type` 0; `createengineering` mentions
  0.
- Test-copy-only runtime probe placed `createengenieering:engenieerssuit` in a
  chest and matched it with `execute if items block ...` predicate:
  `W55_SUIT_TAG_OK` (tag `#curios:suit`) and `W55_SUIT_ITEM_OK` both logged in
  fresh and restart boots.
- Test-copy-only port workaround: host `amp` server holds UDP 24454; isolated
  test copy used `voicechat` port 24455 (`Voice chat server started at port
  24455`); pack configs were not changed.
- Packed server ZIP contains the three replacement files under
  `config/openloader/packs/minea-recipe-fixes/data/...` with the corrected
  values.
- Not run: client resource-reload/visual or gameplay checks; fence result is
  recorded with the commit.

<!-- added 2026-12-18: work order W-17 world backup/restore test -->

<a id="world-backup-restore-2026-12-18"></a>
## World backup/restore test (W-17) — 2026-12-18

Status: complete. A fresh-dedicated-boot world was clean-stopped, its complete
`world/` copied off-instance to a backup directory, and only that backup restored
into a fresh same-build server directory. The old server and untouched save were
kept together for rollback. The restored world booted to `Done`, and the marker
block plus command-storage marker persisted; save + clean stop exited 0.

### Inputs and test layout

All test data stayed outside Git under `/var/opencode-tmp/w17-20261218/`; the
canonical private witness `/var/opencode-tmp/diorama-20261215/private` was not
modified. The server ZIP reused from the W-61 receipt was verified against the
current pack inputs (`pakku.json`, `pakku-lock.json`, `export-pins.json` identical
to the W-61 staged source; staged `chunksmith/config.json` matches the reviewed
override hash; commits since the W-61 build changed only docs/tooling):

| Artifact | SHA-256 |
| --- | --- |
| `server.zip` (from `/var/opencode-tmp/wo5-20261218/`) | `0bd4b94f8e5a1021af93f8eb007f897d5881430cdc00f8758dbcd881024b5201` |
| `old-srv/world/level.dat` (before backup) | `51b4bb9c739076e1665066a6b9d0535f64d67c010a5eade0a5f0c0072445e406` |
| `backup/world/level.dat` (= old after backup) | `51b4bb9c739076e1665066a6b9d0535f64d67c010a5eade0a5f0c0072445e406` |
| `fresh-srv/world/level.dat` (restored, before boot) | `51b4bb9c739076e1665066a6b9d0535f64d67c010a5eade0a5f0c0072445e406` |
| `fresh-srv/world/level.dat` (after clean stop) | `355d0227ffdf6036ad193f07a661a796bf8bcf53a68151f581e5e13a892e700a` |
| `backup/world/data/command_storage_w17.dat` | `98a5328c54b91e2bca7779af8429fed4bdc6baf5b679069f1a153b5e01812b0d` |
| `fresh-srv/world/data/command_storage_w17.dat` | `98a5328c54b91e2bca7779af8429fed4bdc6baf5b679069f1a153b5e01812b0d` |
| `backup/world/region/r.0.0.mca` | `a74acb48b9d5b495d6967c03ca023ab31645c5bfcf587be5a9a96d7d33a5b7ca` |
| `backup/world/entities/r.0.0.mca` | `423e45cb1d6c4eaf4e0d05ebe031025e5e38270d0441d047f3b91398fd839ed0` |
| `backup/world.sha256` (258-file manifest) | `c78d35af28952f160942c9a371635aa6b1dcb598236d79ac6009ca74390f815b` |

Both test copies accepted the EULA locally and used the test-copy-only
`voicechat` port 24455 (the host `amp` server holds UDP 24454 and TCP/UDP 25566;
the fresh boot logged `Voice chat server started at port 24455`; pack config was
not changed). Boots ran under `tools/heavy-jvm.py` with Java 25 and the template
`-Xmx8G`; the restore boot used the main-project shared runtime lock
`/home/debian/.t3/projects/mineaeronatics/run/candidate-intake/.runtime.lock`.

### Procedure and evidence

1. **Old server clean stop.** Extracted the verified `server.zip` to
   `old-srv/`, accepted EULA, set the test-copy port, booted under the runtime
   gate. `Done (54.388s)` at `2026-12-18T02:31:46Z`, Tailcraft ready
   `02:31:55Z`. Via console FIFO: `forceload add 0 0` (logged `Marked chunk
   [0, 0] in Overworld to be force loaded`), `setblock 0 250 0
   minecraft:diamond_block` (logged `Changed the block at 0, 250, 0`), and
   `data merge storage w17:marker {token:"w17-20261218-restore-test",
   block:"minecraft:diamond_block", pos:"0 250 0"}` (logged `Storage w17:marker
   has the following contents: {pos: "0 250 0", token:
   "w17-20261218-restore-test", block: "minecraft:diamond_block"}`). Then
   `save-all flush` + `stop`: exit 0 at `02:32:14Z`, `stopping=yes`,
   `chunks_saved=yes` (44 `All chunks are saved` lines). Logs/timeline:
   `evidence/old/`.
2. **Off-instance backup.** After the clean stop, copied `old-srv/world` with
   `cp -a` to `backup/world` and generated `backup/world.sha256` (258 files,
   8,381,895 bytes); `sha256sum --quiet -c backup/world.sha256` from `old-srv/`
   passed, proving the backup matched the untouched old save. `old-srv/` and its
   world remain together and unchanged (`old-srv/world/level.dat` still
   `51b4bb9c…`) for rollback.
3. **Fresh restore.** Extracted the same `server.zip` into a new `fresh-srv/`,
   accepted EULA, applied only the test-copy port, and copied only
   `backup/world` to `fresh-srv/world`. The pre-boot manifest check passed and
   `fresh-srv/world/level.dat` matched the backup hash. Booted to `Done
   (33.617s)` at `2026-12-18T04:22:44Z`, Tailcraft ready `04:22:54Z`. Via console
   FIFO: `data get storage w17:marker` returned `{block:
   "minecraft:diamond_block", pos: "0 250 0", token:
   "w17-20261218-restore-test"}`; `execute if block 0 250 0
   minecraft:diamond_block run say W17_MARKER_BLOCK_PRESENT` logged
   `W17_MARKER_BLOCK_PRESENT`; `forceload query 0 0` logged `Chunk at [0, 0] in
   Overworld is marked for force loading`. `save-all flush` + `stop`: exit 0 at
   `2026-12-18T04:23:09Z`, `stopping=yes`, `chunks_saved=yes` (44 `All chunks
   are saved` lines). Logs/timeline: `evidence/fresh/`.
4. **Persistence checks.** Parsed `fresh-srv/world/level.dat` as gzip NBT: valid
   end-of-file, `LevelName="world"`, `DataVersion=3955`, spawn `336/68/-336`,
   `LastPlayed` advanced to `1797567787586`; OpenLoader datapack paths refreshed
   to the `fresh-srv` path. `command_storage_w17.dat` was byte-identical to the
   backup (`98a5328c…`) and decompressed strings contain the token, block and
   position. The post-boot `level.dat` hash change is expected from the clean
   save (`LastPlayed` update), while the old/backup `level.dat` stayed unchanged.

- Note: an attempted extra armor-stand entity marker (`summon minecraft:armor_stand
  0 251 0 {Tags:["w17_marker"],NoGravity:1b}`) logged `Summoned new Armor Stand`
  on the old boot but did not verify after restore; the persisted block at `0 250 0`
  and `w17:marker` command-storage record are the verified markers.
- Not covered: client join/gameplay and in-place Prism/server updates; this test
  proves clean-stop off-instance backup and fresh same-build restore only.
- Fence result recorded with the commit.

<!-- added 2026-12-18: work order W-73 combined snapshot verification -->

<a id="combined-snapshot-verification-2026-12-18"></a>
## Combined snapshot verification after W-53/W-55/W-60 — 2026-12-18

Status: rebuilt pair/ZIP from merged `main` (includes mineaero-core 0.1.1 C2ME
DFC dump suppression, `create:wrench_pickup` replacement tag, Create:
Engineering Curios slot/tag fixes, Chunksmith LOD disabled, and data-pack
fixes); fresh and restart dedicated boots passed at Java 21. Client-side
reload/visual checks remain under W-07.

### Artifacts

Built from canonical private witness staged to
`/var/opencode-tmp/combined-20261218/`:

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` | `d1dffe51ec6004641e0a8a94f4b744eb46e7fc2f0916ea8bb4879aaabe97414c` |
| `pair/server.mrpack` | `5df74e66ceea46ef67fa651e470139a22b1b27233519480d451589e12f682c54` |
| `server.zip` (598 server mods, 1020 entries) | `02e40cd26ddcc78dd9ba2a936db949c8afbb157870c2376e2073805560225706` |

### Verification

- Fresh extracted `server.zip`, isolated test copy, Java 21 `-Xmx8G`: `Done
  (56.091s)`, Tailcraft ready, save + stop, exit 0, `stopping=yes`,
  `chunks_saved=yes`.
- Restart same world: `Done (31.533s)`, save + stop, exit 0,
  `stopping=yes`, `chunks_saved=yes`.
- Both boots: **25** `Density function compilation finished` lines, **0**
  `wrench_pickup`/`copper_coghweel` lines, **0** `clipboardslot` lines, **0**
  `createengineering` typo lines, **0** `rice_from_rice_panicle` lines, **0**
  `map_decoration_type / null` lines, **0** `Couldn't load advancements`
  lines; Curios logged `Loaded 27 curio slots`; `cache/c2me-dfc` absent;
  0 C2meGenDumperMixin/mineaero mixin errors. Packed mods include
  `mineaero_core-0.1.1.jar`; packed `minea-recipe-fixes` has the wrench filter,
  merged tag and Curios overrides.
- Test-copy-only port workaround: host `amp` server holds UDP 24454; isolated
  test copy used voicechat port 24455.
- Not run: client resource-reload/visual/gameplay checks; distribution gate
  remains blocked.

<!-- added 2026-12-18: work order W-16 current-candidate boot profile and NTGL listing-cache fix -->

<a id="ntgl-listing-cache-w16-2026-12-18"></a>
## NTGL datapack listing-cache fix and server boot A/B (W-16) — 2026-12-18

Status: shipped in embedded `mineaero-core` 0.1.2; rebuilt pair/ZIP and final
fresh + restart dedicated boots passed at Java 21. Controlled A/B cut
fresh launch-to-Done from 251 s to 164 s and restart from 201 s to 153 s;
final rebuilt snapshot booted in 176 s fresh and 153 s restart, meeting the
under-3-minute W-16 target. Client-side launch/world-join impact and in-game
Create Gunsmithing/NTGL equipment/chassis behavior remain under W-07; the
distribution gate is unchanged.

### Current-candidate server boot profile (before change)

- Profile:
  `/var/opencode-tmp/w16-profile-20261218/srv/spark-modernfix/profile-launch-2026-12-17_21.02.05.sparkprofile`
  (87,386,137 bytes, SHA-256
  `a8c28e5839bbf910d6f253d750c4885198ee5bc3b79301082c3ea9d97357785d`).
  Captured in a test copy only: ModernFix
  `mixin.feature.spark_profile_launch=true` plus JVM
  `-Dmodernfix.allowSparkProfiling=true -Dmodernfix.profileSaveToFile=true`,
  Java 21, `-Xmx8G`, isolated voicechat port 24455; no tracked pack config
  changed.
- Timings (profile run): launch 2026-12-18T04:57:22Z (20:57:22 local) ->
  `Done (58.033s)` at 21:01:31 local = 249 s; ModernFix reported 262.992 s
  server load. Profiling adds overhead (the
  earlier non-profile combined fresh log ran first-line-to-Done in 219 s);
  sampled sums below are summed thread time, not wall clock.
- Phase markers: ModernFix bootstrap 31.22 s; vanilla bootstrap 10.641 s;
  first initial datapack load 46.70 s (modloading-worker-0); second initial
  datapack load 41.84 s (main); server setup `Done` 58.033 s (the last
  3.659 s was spawn-area preparation; the rest is multi-dimension/structure
  setup). Mod construct ran from about 20:58:04 to 20:59:01 (~57 s).
- Dominant sampled costs: NTGL `NetworkEquipmentManager.prepare` took
  33.116 s in the first reload window and 27.356 s in the second (Worker-Main
  flat-node times), with `NetworkChassisManager.prepare` adding 6.112 s in
  the first window. Stacks ran through `ConfigUtils.getConfigMap` ->
  `getJsonResources` -> `MultiPackResourceManager.listResources` /
  `PathPackResources...listResources` (50.34 s inclusive sampled on Worker-Main
  paths, including `PackResourcesIndex.listResources` 23.22 s and regex path
  checks). Other large sampled costs: `ImprovedNoise.noise` 79.20 s
  (worldgen), `MixinLaunchPluginLegacy.handlesClass` 51.52 s self +
  `processClass` 22.33 s, `ClassLoader.defineClass1` 47.08 s,
  `FileInputStream.readBytes` 72.08 s, Geology `TectonicField.boundary`
  9.96 s (Geology total 15.47 s).
- Cause: NTGL 3.2.0 `NetworkEquipmentManager.prepare` passes predicate
  `v -> true` over all registered items and `NetworkChassisManager.prepare`
  does the same over all entity types; `ConfigUtils.getConfigMap` calls
  `ResourceManager.listResources(path, fileName -> fileName.getPath().endsWith(id.getPath() + ".json"))`
  once per registry entry. The current pack ships only 7 equipment JSON files
  and 1 chassis JSON file (all in `ntgl-1.21.1-3.2.0.jar`), yet every item
  and entity type rescans all packs. Upstream issue
  [Jetug/NukaTeamGunLib#22](https://github.com/Jetug/NukaTeamGunLib/issues/22)
  is open (reported 2026-09-07; maintainer comment 2026-11-11; 3.2.0 remained
  the latest release on 2026-12-18).

### Fix

- Added
  `mineaero-core/src/main/java/io/mineaero/core/mixin/NtglConfigUtilsMixin.java`
  and `ListingCache.java`: a `@Mixin(targets = "com.nukateam.ntgl.modules.datapack.ConfigUtils", remap = false)`
  HEAD-returns from private static `getJsonResources`, caches one list of all
  `.json` resources per `(ResourceManager, path)` in a weakly keyed
  `ListingCache` (one listing per reload), and applies the original
  `endsWith(id.getPath() + ".json")` suffix filter locally. Registered the
  mixin; added `ListingCacheTest`; bumped `mineaero-core` to 0.1.2 in
  `gradle.properties`/`neoforge.mods.toml`; updated the module README, vendor
  mirror, private witness, `export-pins.json`, `overrides.sha256`, notices,
  and `build_mod_registry.py` category key.
- Built jar: `vendor/mineaero-core/mineaero_core-0.1.2.jar`, 12,906 bytes,
  SHA-256 `cbb6bc53cb0a8e5cecca3fc1d73e0b7b79d4f8d0c58b7810f6c258e40d6c45d9`,
  SHA-512 `471e0cf7cda4ec7f17d0572fe7caa33dbe66b1326ecb592b10576281904d3fe1e345f132919b01df7365244496720f57a29c7119ee920c6e3c47a4b566b7dfdb`.
  `./gradlew build` (Java 21 under `tools/heavy-jvm.py`) passed including unit
  tests.

### Controlled A/B (same ZIP/script/config, Java 21, `-Xmx8G`)

| boot | jar | launch UTC | Done UTC | launch->Done | `Done (...)` | initial datapack loads | ModernFix load |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| fresh | 0.1.1 | 05:11:19 | 05:15:30 | 251 s | 85.060 s | 41.72 + 35.57 s | 262.594 s |
| fresh | 0.1.2 | 05:08:01 | 05:10:45 | 164 s | 46.587 s | 16.97 + 10.71 s | 175.475 s |
| restart | 0.1.1 | 05:18:49 | 05:22:10 | 201 s | 31.620 s | 42.05 + 36.36 s | 211.426 s |
| restart | 0.1.2 | 05:15:57 | 05:18:30 | 153 s | 31.395 s | 17.82 + 11.17 s | 163.509 s |

- Fresh `Done`/spawn varies with the random fresh seed; the two initial
  datapack loads drop consistently from 77.3/78.4 s to 27.7/29.0 s, and the
  same-world restart `Done` is essentially unchanged (31.620 -> 31.395 s),
  isolating the ~48-50 s gain to the NTGL listing cache. All four runs exited
  0 with Tailcraft ready, save-all flush and clean stop (`stopping=yes`,
  `chunks_saved=yes`).

### Final rebuilt snapshot

Built from `/var/opencode-tmp/ntgl-fix-snapshot-20261218/`:

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` (48,604,339 bytes) | `2569261e90dbed91f2b4ff176beeb4320064c5bba8e6d37b0321abc4204752f1` |
| `pair/server.mrpack` (48,581,910 bytes) | `a0567551b9b287934f9fffa3dcaf84e977f2b382a9af6197b48e5778b016790f` |
| `server.zip` (598 server mods, 1020 entries, 1,734,598,898 bytes) | `1a72a9a58b5f82e9f9e84b3396adb3e1f97105e0fda16a774df1dd08162337cd` |

- Fresh extracted `server.zip` (isolated test copy, voicechat port 24455):
  launch 05:27:31 -> `Done (55.617s)` 05:30:27 = 176 s; datapack loads
  18.20 + 11.08 s; ModernFix load 187.555 s; Tailcraft ready, save + stop,
  exit 0.
- Restart same world: launch 05:30:50 -> `Done (32.505s)` 05:33:23 = 153 s;
  datapack loads 17.57 + 11.25 s; ModernFix load 163.678 s; clean stop exit 0.
- Both final boots: 25 `Density function compilation finished` lines, no
  `cache/c2me-dfc`, packed `mineaero_core-0.1.2.jar` and no 0.1.1 jar;
  `logs/debug.log` records `Mixing NtglConfigUtilsMixin from mineaero_core.mixins.json into com.nukateam.ntgl.modules.datapack.ConfigUtils`
  and the injector uses its `CallbackInfoReturnable`; no
  `NtglConfigUtilsMixin`/`mineaero` errors. Receipt:
  `/var/opencode-tmp/receipt-w16.md`.
- Limits: one run per arm; fresh `Done`/spawn varies by seed; profile run
  carries profiler overhead; server-only test (no client launch, no in-game
  gun/equipment/chassis interaction); distribution gate remains blocked.
- Not run: client resource reload/visual/gameplay under W-07; repeat boot
  timing distribution; 6 GB server variant after this fix.

<!-- added 2026-12-18: work order W-54 IDAS Ice-and-Fire optional-compat gating -->

<a id="idas-ice-and-fire-gating-2026-12-18"></a>
## IDAS Ice-and-Fire optional-compat gating (W-54) — 2026-12-18

Status: five IDAS chest loot tables and the `dread_citadel` spawner list
gated/neutralised via `minea-recipe-fixes`; private witness mirror and
`overrides.sha256` updated; pair/ZIP rebuilt; fresh and restart dedicated
boots passed at Java 21 with zero Ice-and-Fire parse errors. Clears W-54.
Client/gameplay checks not run; distribution provenance stays under W-39.

### Decision and what changed

- IDAS 1.14.0 ships optional Ice-and-Fire content while the pack does not
  contain Ice and Fire. Its structure definitions are already gated
  (`integrated_api:optional_dependency_structure` `required_mods:
  "iceandfire"` for `dread_citadel`/`sirens_cove`, and
  `mod_adaptive_structure` `change_pool_mods: "iceandfire"` for
  `haunted_manor`/`labyrinth`), but vanilla still parses the five chest loot
  tables unconditionally and Integrated API parses the spawner list
  unconditionally.
- Rather than stripping items or removing the optional data, added
  top-level `"neoforge:conditions": [{"type": "neoforge:mod_loaded", "modid": "iceandfire"}]`
  to five copies of the original IDAS loot tables (all original entries
  preserved); NeoForge's `ConditionalOps` skips each table when the mod is
  absent, and if Ice and Fire is added later the original tables load
  unchanged:
  - `data/idas/loot_table/chests/dread_citadel/dread_citadel.json`
  - `data/idas/loot_table/chests/dread_citadel/dread_citadel_library.json`
  - `data/idas/loot_table/chests/dread_citadel/dread_citadel_throne.json`
  - `data/idas/loot_table/chests/haunted_manor/if_haunted_manor.json`
  - `data/idas/loot_table/chests/labyrinth/if_labyrinth_tomb.json`
- Integrated API's `MobSpawnerManager` is a Gson listener with no condition
  support, so replaced `data/idas/integrated_structure_spawners/dread_citadel.json`
  with `{"mobs": []}`; the Dread Citadel structure cannot generate without
  Ice and Fire, and its original spawner list contained only `iceandfire:*`
  mobs. If Ice and Fire is ever added, revisit this override to restore its
  spawner mobs.
- Added six `idas` filter entries to
  `overrides/openloader/minea-recipe-fixes/pack.mcmeta` (81 → 87 filters)
  and updated its description; mirrored `pack.mcmeta` and the six data files
  into `/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/openloader/packs/minea-recipe-fixes/`;
  refreshed seven `overrides.sha256` entries (six under `data/idas/` plus
  `pack.mcmeta`). `stage-private-inputs.sh` checksum check passed.
- Override hashes:
  - `pack.mcmeta`: `d819b1ad22d5da16bb9645233fa7926d1b10852d439d28e7a59d1df11c71646d`
  - `integrated_structure_spawners/dread_citadel.json`:
    `f4f75f6922adbfefa0cb2217d5c483376bb93ae9b63c5ddb0c89e977237c9f1d`
  - `dread_citadel/dread_citadel.json`:
    `2049c3907ff4e6dd147d2bef69a256405ccdbb8a393b0d322d0d00572da984f5`
  - `dread_citadel/dread_citadel_library.json`:
    `52318470a71f89e223c3207ae9c67ffcdf7a0a9864db3577edcc667d84a8a937`
  - `dread_citadel/dread_citadel_throne.json`:
    `56a7bbcf6691c729b150029a2ec25bc5c1f44ab90ad6de60891d7ff3b298379c`
  - `haunted_manor/if_haunted_manor.json`:
    `7c6255590b57cd736a8bd425f7be3f4bf8e7436229b4b656eed493b03db19090`
  - `labyrinth/if_labyrinth_tomb.json`:
    `1013388658dc39c6a5477f8928134c9915c133a02d20fc14ee0d6b82615af1b5`

### Verification

Artifacts (local, outside Git, `/var/opencode-tmp/w54-20261218/`):

| Artifact | SHA-256 |
| --- | --- |
| `pair/client.mrpack` (48,653,480 bytes) | `5d10c6d0bd6a7580aae60038d53750a9cffbe275564f8da260d74cbc17734eaa` |
| `pair/server.mrpack` (48,631,051 bytes) | `0257da9ce85a8d6a661b653fdb59cb1227af53cfc142ab6a6985ef5e2f7253af` |
| `server.zip` (598 server mods, 1026 entries, 1,734,647,919 bytes) | `40820e9ef8bb1f38be7eaf3c91fb8e77276959d1700f7ff7dfa079894b6d3a6a` |

- Built with `tools/build-pakku.sh` (Pakku 1.5.0, Java 25) and
  `tools/build-server-zip.py` (Java 21); packed ZIP contains all six IDAS
  files and updated `pack.mcmeta` plus `mineaero_core-0.1.2.jar` from W-16.
- Fresh extracted `server.zip`, isolated test copy, Java 21 `-Xmx8G`:
  launch `05:39:14Z` -> `Done (58.636s)` `05:42:11Z` (177 s), datapack loads
  18.24 + 10.73 s, ModernFix load 187.369 s; Tailcraft ready, save + stop,
  exit 0, `stopping=yes`, `chunks_saved=yes`.
- Restart same world: launch `05:42:52Z` -> `Done (31.606s)` `05:45:24Z`
  (152 s), datapack loads 17.41 + 11.31 s, ModernFix load 162.637 s; clean stop
  exit 0, `stopping=yes`, `chunks_saved=yes`.
- Both boots: 0 `Couldn't parse element ... idas:chests ... iceandfire`
  lines, 0 `Couldn't parse spawner mob list idas:dread_citadel` /
  `iceandfire:dread_lich is not a valid entity ID` lines, 0 `idas:chests`
  parse errors; 25 `Density function compilation finished` lines,
  `cache/c2me-dfc` absent, no mineaero mixin errors; OpenLoader logged loading
  `packs/minea-recipe-fixes` in both reload passes. Receipt:
  `/var/opencode-tmp/receipt-w54.md`.
- Test-copy-only port workaround: host `amp` server holds UDP 24454; isolated
  test copy used voicechat port 24455.
- Limits / follow-ups: client resource reload and gameplay not checked
  (W-07); IDAS is All Rights Reserved while these are modified data copies in
  a private snapshot, so distribution provenance remains under W-39 and the
  distribution gate stays blocked; if Ice and Fire is added later, restore
  the full `dread_citadel` spawner list and drop/adjust the overrides.
