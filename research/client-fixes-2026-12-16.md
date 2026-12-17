# Client smoke fixes — configs + Backported Spellbooks — 2026-12-16

Status: private candidate inputs updated, fenced, built, and fresh-dedicated-boot
verified. Workstation client smoke retest requested for the exact new client archive;
results not yet reported. No publication approval; distribution gate remains blocked.

## What changed

### 1. Backported Spellbooks 0.1.2 removed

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

### 2. Generated configs canonicalized; YAMO structure scan disabled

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

### 3. Issues resolved by earlier removals / left as known noise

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

## Candidate artifacts (2026-12-16, log-fixes2)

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

## Verification

### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid;
  CSV schemas valid (5 files).
- `/var/opencode-tmp/venv/bin/python tools/check.py --self-test && ... --check`:
  Ruff, export pins/checksums, Pakku metadata, CSV schemas, 69 unit tests passed.

### Dedicated server, fresh world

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

### Dedicated server, restart (also serving LAN join test)

- Receipt/log/state: `restart-boot.receipt`, `timeline-restart.txt`,
  `server-restart.out`, `restart-state.txt`.
- Launch 2026-12-16T22:07:29Z (log clock 14:07:29), gate MemAvailable
  12,479,216 kB; `Done (35.052s)` at 14:10:51 (22:10:51Z); Tailcraft ready at
  14:11:05 (22:11:05Z); server left running for the workstation LAN join test.
  Runtime state: Java RSS 10,124,276 kB; helper RSS 26,912 kB; TCP+UDP 25565
  listening. Tailcraft key hash stable (`7543f601...`), address prefix stable.
  No YAMO structure scan; no removed jar scanned.

### Workstation client smoke retest (failed on Diorama freezes + 14 GB heap)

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

## Diorama removal (2026-12-16)

### Why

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

### Pack and artifact changes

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

### Dedicated server verification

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

### 16 GB workstation trial (resumed by background clicks; UAC still up)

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

## Known limits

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
