# Canonical work order checklist

This is the single living checklist of open work for the pack. Every item found
in any doc or during a task is added here when discovered; when an item is
done, tick it and record the dated evidence link or receipt path next to it.
Dated research records are evidence only, not work queues; link them here.

Status legend: `[ ]` open, `[x]` done (evidence recorded). Last updated:
2026-12-20.

## P0 — owner / workstation decisions and playtests

- [ ] **W-01 Two-player flight, docking and reconnect playtest** on the current
  pair using the [playtest checklist](../research/archive/nov-2026-receipts.md#human-playtest-acceptance).
  Local rendered joins and command-driven motion are not human flight tests.
  No completed two-player flight/docking/reconnect session receipt exists;
  earlier LAN joins and command-driven probes do not satisfy this.
- [ ] **W-02 Survival progression test** with the [exact-JAR Geology alias trial](../research/archive/nov-2026-receipts.md#recipe-defect-and-isolated-mitigation).
  Stock Geology 6.0.2 skips 75 uppercase recipe paths; four restored actions do
  not prove full progression.
- [ ] **W-03 Measure frame pacing, optional shaders, new terrain generation and
  10–15-player load.** Current client baseline: 16 GB heap verified, 14 GB
  stalls (W-06 now shows 8 GB is not viable: saturated heap with severe
  periodic stalls; 16 GB is the practical minimum and F3 baseline on W-88 is
  86 fps / p99.5 39 fps);
  [startup analysis](../research/archive/dec-2026-audits.md#boot-time-investigation-startup-profile-decode-and-levers-2026-12-16-17)
  drove the MoreCulling/QoL-trio removal (commit `7ce1d32`); frame pacing,
  optional shaders (Iris stack restored in W-91, off by default; no shader-on
  measurement yet), terrain generation and 10–15-player load remain open under
  W-03.
- [x] **W-04 Workstation client A/B: remove MoreCulling 1.0.11** (client-only)
  — decided by user and removed in commit `7ce1d32`; no workstation A/B was run
  first, so post-removal startup/FPS measurement remains under W-07/W-49.
- [x] **W-05 Workstation client A/B: `randomoptimization-common.toml`
  `optimize_pack_lookup=false`** — completed 2026-12-20 on the W-88 fixed
  client at 16 GB (`randomoptimization-common.toml` SHA-256 `3071fc7b…` base,
  `a3fe9bef…` Arm B): Arm B ran cleanly in-world 6m52s with no crash/OOM/stall,
  but total load+open-world was 284.97 s vs 286.07 s baseline (-0.38%, ~1 s
  noise), menu→in-game 5.79 s slower, TMRV recipe dispatch 1.69 s faster, REMI
  reload 1.17 s faster, F3 85 vs 86 fps (resolution differed: 2293x892 vs
  3436x1393 in baseline, FPS comparison approximate). No measurable benefit;
  keep default `optimize_pack_lookup=true` (gameplay defaults unchanged), no
  pack change. Evidence:
  [W-05/W-06 workstation results](../research/archive/dec-2026-audits.md#w05-w06-client-ab-heap-2026-12-20).
- [x] **W-06 8 GB client heap verification** — completed 2026-12-20 on the
  W-88 fixed client: at `-Xms/-Xmx8192m` (ZGC `InitialHeapSize=MaxHeapSize
  8589934592`) it reached in-world in 6m17.3s wall and stayed 7m32.4s with no
  OOM/crash/disconnect, but the 8 GB heap saturated (jcmd 7580–8192M/8192M;
  F3 90–95%, Allocated 100%) with severe periodic render freezes/HUD 0–14 fps
  through the first ~4 min and p99.5 1–2 fps at 6–7 min; total load +88 s
  (+30.9%), menu→world 2.2x slower, TMRV recipes 3.9x, REMI reload 5.1x vs
  16 GB. Technically joinable but **not viable for normal play**; keep **16 GB
  as the practical client minimum** and do not lower heap for this pack.
  Evidence:
  [W-05/W-06 workstation results](../research/archive/dec-2026-audits.md#w05-w06-client-ab-heap-2026-12-20).
- [x] **W-07 Client join/smoke retest on the current pair** — completed
  2026-12-20 on the W-88 fixed client MRPACK (SHA-256 `c52bd21e…`, 620
  effective client mod jars): fresh Prism instance on the Windows workstation
  joined `192.168.0.71:25565`, stayed in-world 6 min 03.97 s, and closed
  gracefully with no crash/OOM/disconnect/mod-load error; Sable UDP
  authentication completed server-side. `guiScale:3` was present before launch
  and remained in the rewritten `options.txt`. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20).
  Follow-up Sable 2.0.7/Veil re-test remains W-57 (blocked by ironsable 1.3.0).
- [x] **W-09 F3 FPS / frame timing** — captured 2026-12-20 on the workstation
  W-88 pair (3440x1440 full screen, RTX 4070): F3 showed 86 fps (`T: 120 vsync`,
  GPU 33%), HUD 28 fps (3 passes, max 60), p50=110 p98=43 p99.5=31 fps; settled
  screenshot showed 88 FPS; ZGC heap used 8.0 GiB at settled. Broader frame
  pacing / 10–15-player / shader measurement remains W-03. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20).
- [x] **W-10 macOS client test** for GLA 1.2.0 and Slipstream 0.2.0 —
  moot: both client-only external references were removed in `67e6728`
  (W-76); no macOS-only test target remains.

## P1 — pack correctness, gameplay risks, runtime

- [ ] **W-11 Isolate/reproduce the HostileSkies Lookout + Sable/LocoNautics
  entity-collision watchdog stall** from the 2026-12-16 LAN session; do not call
  that pair gameplay-clean. See [known limits](../research/archive/snapshots-2026-12.md#create-cablecars-railways-untold-removal-2026-12-16).
  Static audit 2026-12-18: pinned Sable 2.0.6 `SubLevelEntityCollision.collide`
  line 270 is the four-substep block walk over the previous/current pose union;
  its guard only skips volumes over 500^3 and leaves motion unresolved; open
  upstream Sable PR #1685 documents the oversized-collision motion bug and
  related open reports #1629/#1272/#1375; no released fix (2.0.6 still latest),
  LocoNautics wrapper is a per-block cut check (not proven cause), and no
  local Sable patch/upstream contact is authorized. Live raid/ItemEntity
  reproduction and any owner-gated `enableRaidSpawns`/`enableExplosions`
  decision remain open. Evidence:
  [Sable collision audit](../research/archive/dec-2026-audits.md#w11-sable-collision-upstream-audit-2026-12-18).
- [x] **W-12 Remove Create: Pantographs & Wires 1.21.1-beta-0.2.3-C6**
  (overlaps Train Parts 0.7.0 catenary) — removed from `pakku.json` and
  `pakku-lock.json` on 2026-12-18; rebuilt artifacts/boots have 596 server mods
  and no Pantographs references. Evidence:
  [owner-approved removals](../research/archive/dec-2026-audits.md#w76-owner-removals-2026-12-18).
- [ ] **W-13 Exercise Train Parts 0.7.1 catenary/electrification and retained
  train mods in gameplay** (updated from 0.7.0 on 2026-12-18); only load
  verification exists.
- [ ] **W-14 Review Create Aviate, SeedGen Vulkanite and Caves Reflowing** stay
  out until released, exact 1.21.1 NeoForge files pinned, compatibility/load
  gates pass, and the LOD path is checked (no Distant Horizons). Reviewed
  2026-12-18: still none released/pin-eligible — Create Aviate has only an ARR
  Discord beta (no official URL; requires absent createdieselgenerators/
  dashpanels/copycats) with a reported Sable Rapier mixin crash, SeedGen
  Vulkanite is unpublished with no 1.21.1 declaration, and Caves Reflowing has
  no public official project. Keep all three out; recheck on release.
  Evidence: [W-14 review](../research/archive/dec-2026-audits.md#w14-candidate-release-review-2026-12-18).
- [ ] **W-15 Long-play 6 GB server heap and 10–15-player memory headroom**;
  zero-player 6 GB fresh boot + 180 s Chunksmith pregen passed (`Done
  (48.902s)`, clean stop, RSS peak 8,168 MB, host MemAvailable min 6,557 MB),
  but heap reached 90–92% with the AllTheLeaks 90% memory notice and four
  `Can't keep up!` warnings. Long play and 10–15 players remain unmeasured, so
  the server ZIP template still ships `-Xmx8G`. Synthetic vanilla `mineflayer`
  bots were attempted on 2026-12-18 and rejected by NeoForge 21.1.266
  (`multiplayer.disconnect.incompatible`); test-only protocol-bypass mixins
  still failed on modded payloads/login checks and are not valid pack
  evidence, so real NeoForge client load remains workstation/LAN-gated.
  Evidence: [W-15/W-20 6 GB test](../research/archive/snapshots-2026-12.md#w15-w20-6gb-boot-pregen-2026-12-18)
  and [synthetic-player blocker](../research/archive/dec-2026-audits.md#w15-synthetic-player-blocker-2026-12-18).
- [x] **W-16 Server startup wall clock** — current-candidate profile showed
  NTGL 3.2.0 `ConfigUtils` rescans (upstream #22); shipped `mineaero-core`
  0.1.2 listing cache. Controlled A/B: fresh 251→164 s, restart 201→153 s
  (datapack phases ~77→28 s); final rebuilt snapshot fresh 176 s
  (`Done (55.617s)`) / restart 153 s (`Done (32.505s)`), both under 3 minutes.
  Evidence: [NTGL listing-cache fix and boot A/B](../research/archive/snapshots-2026-12.md#ntgl-listing-cache-w16-2026-12-18).
- [x] **W-17 World backup/restore test** — complete: old world clean-stopped,
  copied off-instance, and restored into a fresh same-build server dir; marker
  block + command storage persisted, old server/world kept for rollback
  ([evidence](../research/archive/snapshots-2026-12.md#world-backup-restore-2026-12-18)).
- [x] **W-18 Remove Fast Async Backups (WorldBackup 3.0.0) for now** —
  confirmed statically `/backup` and `/backuplimit` had no permission gate,
  config contained only `backupLimit`, and no scheduler existed (receipt:
  `/var/opencode-tmp/receipt-w18.md`). Removed from `pakku.json` and
  `pakku-lock.json` on 2026-12-18; rebuilt boots have no WorldBackup JAR or
  log references. Evidence:
  [owner-approved removals](../research/archive/dec-2026-audits.md#w76-owner-removals-2026-12-18).
- [x] **W-19 CVE-2026-114938 server mitigation**: the server ZIP template
  already ships `-XX:-UseBASE64Intrinsics` ([`build-server-zip.py`](../AGENTS.md#build-server-zip.py) line 101);
  verified `UseBASE64Intrinsics = false` on installed Java 21 and 25
  (`/var/opencode-tmp/receipt-w19.md`). Existing extracted servers must be
  updated separately; client-side launch args tracked in W-48.
- [x] **W-20 Chunksmith default throttle values live-load at 6 GB** — 5.1.1
  defaults with LOD disabled passed a bounded 180 s `/cs radius 512`/`/cs
  start` pregen on a fresh 6 GB server: 3,186/4,225 chunks processed (3,137
  newly generated, ~17.4 new cps avg, 21.2 cps final), throttle narrowed
  dispatch 200→97–98/200 without auto-pause; overreach warnings were
  diagnostic-only (Geology/TFMG), no LOD store was created, and no
  StreamsReflowing fallback lines appeared. Evidence:
  [W-15/W-20 6 GB test](../research/archive/snapshots-2026-12.md#w15-w20-6gb-boot-pregen-2026-12-18).
- [x] **W-73 Combined snapshot rebuild and fresh + restart boot after
  W-53/W-55/W-60** — rebuilt pair/ZIP from merged HEAD: fresh `Done (56.091s)`
  and restart `Done (31.533s)` clean boots; each had 25 DFC compiles, no
  `cache/c2me-dfc`, 27 Curio slots, and 0 wrench/clipboardslot/
  createengineering/rice/map/advancement error lines. Evidence:
  [combined snapshot verification](../research/archive/snapshots-2026-12.md#combined-snapshot-verification-2026-12-18).
- [x] **W-77 Add Reggadium 1.3-beta client performance trial** — owner
  request 2026-12-18: added `reggadium-neoforge-1.21.1-1.3-beta.jar` (CF
  9401116, LGPL-3.0, SHA-512 `745cf3fc…`) as a **CLIENT-only external pin**
  alongside Sodium/Embeddium; it is an add-on, not a Sodium replacement.
  Registry CSVs updated (793 registry / 642 pack rows); rebuilt pair/ZIP with
  client MRPACK 638 files and server archives byte-identical to the W-72
  snapshot (596 server mods, Reggadium absent); fresh `Done (46.760s)` and
  restart `Done (32.318s)` clean boots. Client co-existence with Sodium,
  CreateBetterFps, EntityCulling/OBE, ModernFix/AllTheLeaks and Iris remains
  for W-07 client smoke. Evidence:
  [Reggadium client add](../research/archive/dec-2026-audits.md#reggadium-client-add-2026-12-18).
- [x] **W-78 Add Create: Smart Bounds 1.1.0 client-side** — owner request
  2026-12-18: added Modrinth lock project `create-smart-bounds` (`kSok4DxT`,
  version `7hxjQATG`, `smart_bounds-1.1.0.jar`, 132,904 bytes, MIT) as a
  **CLIENT-only** mod alongside Create: Better FPS; source confirms
  `@Mod(dist=CLIENT)` and all 11 mixins client-side. Lock projects 575 → 576;
  registry CSVs 794 registry / 643 pack rows. Final pair/ZIP rebuilt from HEAD
  `5c96b91` + this change: client MRPACK 639 files includes Smart Bounds and
  Reggadium; server MRPACK/ZIP byte-identical to the W-72/W-77 snapshot (596
  server mods, Smart Bounds absent); fresh `Done (60.667s)` and restart `Done
  (31.237s)` clean boots, 0 Smart Bounds server log mentions. Client
  render-bounds behavior remains W-07 client smoke. Evidence:
  [Smart Bounds client add](../research/archive/dec-2026-audits.md#smart-bounds-client-add-2026-12-18).
- [x] **W-79 Batch update release/beta pins + Just Enough Resources** — user
  request 2026-12-18: updated 34 pins (31 Modrinth lock projects + Boids 2.0.1
  and Planetary Expansion 1.0.5.2 CurseForge + Create Engines v2.9.2 GitHub;
  includes JER 1.6.0.66 alpha). Held Create: Manned Cannons at 0.1.5 (known
  boot failure, W-43) and rolled back Create: Armored Constructs
  1.05-prerelease-2.19 beta after it added 32 `arcon` recipe-parse error lines
  (16 unique recipes). Rebuilt pair/ZIP (client 629 files, server 582 files,
  server ZIP 586 mods/1,144 entries) and passed fresh `Done (61.455s)` /
  restart `Done (31.944s)` clean boots with 0 recipe/loot/dependency errors,
  25 DFC compiles each, Tailcraft ready, clean stops. Registry CSVs regenerated
  (794/633 rows). Evidence:
  [batch mod updates](../research/archive/dec-2026-audits.md#batch-mod-updates-2026-12-18).

- [x] **W-80 Config audit follow-up fixes (2026-12-18)** — applied the deliberate-config audit dispositions: restored Thaumaturge `world.taintedLandsStartingFlux` to pinned 1.1.1 default 0.35 (unintended 1.1.0 carry-over); kept Create: Connected `empty_fan_catalyst`, `redstone_link_wildcard`, `six_way_gearbox` disabled per owner direction; moved spark `useOsTmpDir` from inert config JSON to the JVM system property `spark.useOsTmpDir=true`: `-Dspark.useOsTmpDir=true` in server `user_jvm_args.txt` and set during mod construction by `mineaero-core` 0.1.3 (ships to client+server JVMs); recorded owner confirmations for `side-overrides/client/options.txt` `guiScale:3` and ModernFix `faster_item_rendering=true`; refreshed ModernFix's stale 5.27.27 comment header to the 5.28.0 generated file; removed the all-default `everycomp-hazardous.toml` override; documented the retained Quark double-door disable (Serilum Double Doors in-pack), Tectonic `elevation_boost=0.05` and KubeJS empty `auth` fail-closed choices; corrected Create: Connected/Sparse/Tectonic/KubeJS notices and stale counts/docs. Tracked overrides, private mirror and `overrides.sha256` synced; pair/ZIP rebuilt; fresh and restart dedicated boots clean. Evidence: [config audit fixes](../research/archive/dec-2026-audits.md#config-audit-fixes-2026-12-18).

- [x] **W-81 Arcon beta recipe fix + Manned Cannons retry (2026-12-18)** —
  retried Manned Cannons 2.0.1 on the final pack: the pre-load NeoForge
  dependency failure reproduced (optional `openpartiesandclaims` `[0.32.7,0.33)`
  vs installed 0.34.1), so it stays at 0.1.5 (W-43). Root-caused Create:
  Armored Constructs 1.05-prerelease-2.19's 16 failing `arcon:material`
  recipes to AlmostUnified 1.4.2's `unifyInputItem` deleting the required
  `item` key from that custom ingredient; added a pinned-schema
  `config/almostunified/unification/materials.json` override listing the 16
  recipe IDs in `ignored_recipe_ids`, re-enabled the beta, rebuilt pair/ZIP
  and passed fresh/restart dedicated boots with zero arcon recipe errors.
  Evidence:
  [Arcon/Manned audit](../research/archive/dec-2026-audits.md#w81-arcon-au-2026-12-18).

## P2 — audits, warnings, config and log follow-ups

Owner decision (2026-12-18): do not file external upstream reports now;
upstream items remain watch-only.

- [x] **W-22 C2ME client-module warning on dedicated server** — resolved as
  harmless expected log noise (nested `clientSideOnly=true` ignored by NeoForge
  21.1.266; client mixins in common list; upstream #57 closed not-planned WAI).
  Disposition recorded in [follow-up triage](../research/archive/dec-2026-audits.md#follow-up-dispositions-and-client-log-triage-2026-12-17).
- [x] **W-23 Lithium/ModernFix `getTemperature` overlap** — resolved harmless:
  ModernFix 5.28.0 applies the same `getTemperature` overwrite first, Lithium/
  Saturn identical overwrites skipped; upstream #11/#290/#698 confirm.
- [x] **W-24 OpenLoader Connected catalyst guards** — true branch verified in
  an isolated test copy with test-only Dye Depot 2.1.3 (not shipped): all 16
  catalyst blocks dropped their matching item via `loot spawn ... mine` with
  0 catalyst parse errors on fresh and restart boots; 16/16 guarded tables
  match Create Connected 1.3.4 after condition removal. Evidence:
  [Connected catalyst true-branch test](../research/archive/dec-2026-audits.md#connected-catalyst-true-branch-w24-2026-12-18).
- [x] **W-25 Tectonic #377 overlap warning** — informational (Tectonic #377;
  #482 open NeoForge report); local boots clean, no pack change.
- [x] **W-26 Config-key audit inconclusives** — all three files valid in pinned
  JARs (`createpropellers-server.toml`, `quark-common.toml`; `thaumaturge` keys
  valid in pinned 1.1.1); audit label corrected. No config change.
- [x] **W-27 Client log follow-up backlog triage** — static triage complete and
  recorded in [follow-up triage](../research/archive/dec-2026-audits.md#follow-up-dispositions-and-client-log-triage-2026-12-17);
  applied Bountiful Fares/IDA/advancement fixes (W-52), remaining items split
  into W-53..W-56 and live client checks under W-07.
- [x] **W-28 Confirm resolved MixinExtras / MixinSquared versions** — confirmed
  in real logs: MixinExtras 0.5.5, MixinSquared 0.3.9; older nested copies not
  loaded.
- [x] **W-29 Veil/Sodium declared incompatibility** — FML enforces it, but
  Veil Bonk 0.3.4 overrides it and patches old Veil/Sodium rendering; Sable
  2.0.6 nests Veil 4.3.2 (PR #1724 open for Veil 4.6.0). Revisit in W-57;
  human rendering check stays in playtest. 2026-12-20: Sable 2.0.7 nests
  Veil 4.6.0 (supports Sodium >=0.8.14-beta.3) but is blocked by ironsable
  1.3.0's `<2.0.7` range; pack stays on Sable 2.0.6 + Veil Bonk for now
  ([evaluation](../research/archive/dec-2026-audits.md#w57-sable-207-blocked-2026-12-20)).
- [x] **W-30 MMT pack-check notes** — triaged from saved MMT receipts and
  current logs: all 21,600 placement errors were one `CarryOnAeroCompat` 1.1.1
  injection failure (removed in `fdd49dc`); current 598-mod snapshot has no
  `CarryOnAeroCompat` and 0 mixin/injection errors in fresh/restart logs. The
  430 shared names are advisory player-facing confusion notes; VanillaBackport
  start-check clash is a forced-target-load artifact. Evidence:
  [MMT pack-check notes triage](../research/archive/dec-2026-audits.md#mmt-packcheck-placement-triage-w30-2026-12-18).
- [x] **W-31 PuzzlesLib + EasyAnvils/EasyMagic/VisualWorkbench model-event
  startup cost** — the three ModelEvents QoL mods were removed in commit
  `7ce1d32`; PuzzlesLib stays for DiagonalFences, EasyShulkerBoxes, FastItemFrames
  and LeavesBeGone. Validate the removal in W-49.
- [ ] **W-32 SRTG 1.0.2 hot path**: upstream issue
  `sprezmods/sprezs-realistic-terrain-generator#62` open; corrected 2026-12-18
  that pinned 1.21.1 JAR is branch `mc/1.21.1` (`3bc8ca77`) with
  `NeoGroundModel.wrapAll`, per-state 16-suffix `stands`, plus secondary join
  `allChanged()` rebuild; owner decision 2026-12-18: keep SRTG and monitor
  upstream for a fix/release (no upstream report now).
- [x] **W-33 Remove LDLib2 2.2.51 and its dependents** — closure review
  2026-12-18 confirmed the required five-project closure (LDLib2 2.2.51,
  Photon Editor 2.1.4, Sable Photomancy 1.0.1, Synaxis 1.6.3, AeroIE 1.1.0);
  KubeJS and Create Big Cannons are not dependents (stale lock metadata; JAR
  metadata/class scans clean). Removed all five from `pakku.json`/lock
  (576 → 571 projects), cleaned their IDs from remaining lock dependency
  metadata, and regenerated CSVs (pack rows 643 → 638; removed 68 → 73).
  Dropped the dead `photon` entry from the private Mods Optimizer override
  and refreshed `overrides.sha256`. Rebuilt pair/ZIP: client MRPACK 634 files,
  server MRPACK 587 files, server ZIP 591 mods (1,149 entries). Fresh
  `Done (41.885s)` / restart `Done (26.951s)` clean boots, 0 removed-mod log
  mentions, 0 mandatory dependency errors, no regression in Every
  Compat/Spelunkery/loot/Continuum/DFC checks. Client smoke/ModernFix warning
  check remains under W-07 on the workstation. Evidence:
  [closure review](../research/archive/dec-2026-audits.md#w33-ldlib2-dependency-closure-2026-12-18)
  and [removal execution](../research/archive/dec-2026-audits.md#w33-ldlib2-removal-2026-12-18).
- [x] **W-34 EMI/TMRV reload slowness and AllTheLeaks 90% heap notice** —
  static investigation complete: the old 582 s/63 s numbers came from the
  Diorama/YAMO/14 GB train-smoke run; later 16 GB join reloaded in ~2m02s
  (TMRV plugins ~21 s) with heap settling 62–64%; AllTheLeaks 90% is its
  default threshold symptom at 14 GB and `BlockTestLevel` is a weak-ref pre-GC
  summary entry, not a proven leak. Dispositions/evidence in
  [W-34/W-35 static dispositions](../research/archive/dec-2026-audits.md#w34-w35-static-log-dispositions-2026-12-17);
  current-HEAD log capture/plugin attribution split to W-70.
- [x] **W-35 Live/remaining nonfatal noise checks** — static dispositions
  recorded: RightClickHarvest timeout is a once-per-session client warning
  (optional `showServerWarning=false`), Epic Fight has
  `ingame.enable_cosmetics=false` in `config/epicfight-client.toml` to skip its
  offline web call (W-71 decision), Simple Voice Chat's 10 s keep-alive timeout
  is downstream of the watchdog stall (W-11/W-07), Cosmonautics `[Yes]` sends
  `/rn limit_world_border` (set 40,000; owner/op only) and marks itself shown
  (W-72 click check), and TMRV/JEI broken-recipe attribution still needs the
  next workstation log (W-70). Evidence:
  [W-34/W-35 static dispositions](../research/archive/dec-2026-audits.md#w34-w35-static-log-dispositions-2026-12-17).
  (MC3-Zouzs metadata is not reproducible/absent from current inputs; Tectonic
  overlay done in W-25.)
- [x] **W-70 Current-HEAD EMI/TMRV reload and broken-recipe log attribution** —
  captured the 16 GB workstation client log on the W-88 pair: TMRV initialized
  22:53:33 and locked registries 22:54:05 (about 25 s after join); slowest
  dispatch was `registerRecipes` 8,900 ms, then 810 ms categories, 215 ms
  runtime, all other stages <100 ms; EMI reloaded `toomanyrecipeviewers` in
  10,546 ms and baked 196,291 recipes in 5,445 ms (reload finished ~47 s after
  join). No 14 GB heap-pressure stall (ZGC settled 8.0 GiB used / 16 GiB max).
  Non-fatal TMRV anomalies attributed: duplicate EMI categories for
  `farmersdelight:cooking|cutting|decomposition`; 4 plugin exceptions
  (`garnished:jei_plugin` IllegalStateException, `sophisticatedstorage` and
  `sophisticatedstorageinmotion` duplicate `CraftingDisplaySpec` extension,
  `thaumaturge:jei_plugin` mixin IllegalClassLoadError); 2 Apprentice's Codex
  broken recipes (`alchemists_flask`, `spellstained_runic_tablet`). No single
  plugin dominated badly enough to justify an override; tracked as advisory
  W-89. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20).
- [x] **W-71 Optional client noise configs (verification)** — client smoke
  2026-12-20 confirmed the shipped `epicfight-client.toml`
  (`enable_cosmetics=false`, `provider=NULL`, blank tokens) was loaded and no
  Epic Fight cosmetics activity occurred. Correction to the original premise:
  the automatic-login request is **not** gated by `enable_cosmetics`;
  `AuthenticationHelperImpl.initialize()` calls `autoLogin` whenever the
  Minecraft user access token is not `"0"`, so the offline/DNS failure
  (`UnresolvedAddressException` at mod init) still logs one non-fatal WARN,
  with no retry or in-world effect. No pack-side toggle exists; accept as
  harmless noise (owner no-upstream-report decision). RightClickHarvest's
  default warning unchanged. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20),
  [Epic Fight client config](../research/archive/dec-2026-audits.md#epic-fight-client-config-2026-12-18).
- [x] **W-72 Cosmonautics world-border prompt suppressed** — client smoke
  2026-12-20 confirmed the shipped `rocketnautics-client.toml` has
  `hasShownWorldBorderWarning=true`, no world-border prompt appeared on first
  join, and the client log has zero matches for `border` (including
  `limit_world_border`); Cosmonautics loaded all 17 planets cleanly. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20),
  [Cosmonautics border-prompt suppression](../research/archive/dec-2026-audits.md#cosmonautics-border-prompt-2026-12-18).
- [x] **W-36 Chunkgen comparison follow-ups** — owner decision 2026-12-18:
  confirmed keep C2ME, keep GA2 out, do not adopt SuperChunk; no further
  variance/GPU comparison runs unless reconsidered
  ([owner decision record](../research/archive/dec-2026-audits.md#owner-decisions-2026-12-18)).

- [x] **W-83 Add Create: Lightworks 1.3.0 (BOTH-side)** — owner request
  2026-12-18: added `createlightworks-neoforge-1.21.1-1.3.0.jar` (CurseForge
  file `10255271`, project `1785136`, 777,290 bytes, SHA-512 `471f59ef…`,
  PolyForm Shield 1.0.0 with explicit modpack/server permission) as an external
  pin on both sides; external refs 63 → 64, lock projects unchanged at 567.
  Functional Create lighting with optional Sable/Curios/Radars/EntityCulling/
  Copycats+ hooks; requires Create `[6.0.0,6.1.0)` (pack 6.0.10) and NeoForge
  `[21.1.125,)` (pack 21.1.266). Registry CSVs updated (796 registry / 635 pack
  rows). Rebuilt pair/ZIP: client MRPACK 631 files, server MRPACK 583 files,
  server ZIP 587 mods/1,145 entries (SHA-256 `0aa3e9bc…`). Fresh
  `Done (61.101s)` / restart `Done (30.494s)` clean boots, 0 Lightworks errors,
  25 DFC compiles each; client rendering/shader/vehicle-light behavior remains
  W-07. Evidence:
  [Lightworks add](../research/archive/dec-2026-audits.md#createlightworks-add-2026-12-18).
- [x] **W-84 Terrain, biome-blend and graphics swaps (2026-12-19)** — owner
  requests: swapped Tectonic 3.0.28 for Lithosphere 1.9 (`U5WCfdKO`, lock
  SERVER / manifest BOTH, requires Lithostitched 1.8.1; removed
  `overrides/config/tectonic.json`); swapped Better Biome Reblend 1.5.2 for
  the newer Better Biome Blend 1.21.1-1.4.1-neoforge (`qmc1SklW`, CLIENT);
  swapped Iris 1.8.14 + Complementary Reimagined r5.10.1 and their addons
  (Iris Bonk, Euphoria Patcher, Enhanced Celestials 2: Shader Support,
  Colorwheel) for Luxium: Let there be light 2.8.6-pre-alpha (CurseForge file
  `9978520`, project `1463807`, 9,074,701 bytes, SHA-512 `b1f70d4a…`, CLIENT
  external pin; custom license permits unmodified modpack inclusion with
  credit; requires Sodium; explicitly incompatible with Iris). Lock projects
  567 → 561; external refs 64 → 65. Registry CSVs 797 registry / 630 pack
  rows. Rebuilt pair/ZIP: client MRPACK 626 files, server MRPACK 581 files,
  server ZIP 585 mods/1,142 entries, SHA-256 `2ce9b6d6…`. Fresh
  `Done (279.306s)` / restart `Done (239.711s)` clean boots (`exit 0`,
  `stopping=yes`, `chunks_saved=yes`), 25 DFC compiles each, no
  dependency/Lithosphere errors. Luxium was removed again in W-88 after a
  client dependency failure; terrain/biome swaps remain, while no client
  shader mod is currently shipped. Evidence:
  [W-84 swaps](../research/archive/dec-2026-audits.md#w84-swaps-2026-12-19).
- [x] **W-87 Add More Mouse Tweaks 1.1.1 client-side** — owner request
  2026-12-18: added Modrinth lock project `moremousetweaks` (`S8drsznD`,
  version `vsHdE5kj`, `moremousetweaks-neoforge-1.1.1+1.21.1.jar`, 115,255
  bytes, SHA-512 `5050c02c…`) as a **CLIENT-only** mod; registry CSVs updated.
  Included in the W-83/W-84 rebuilt pair/ZIP archives; client mouse behavior
  remains W-07. Evidence: commit `1ba1145`. Follow-up 2026-12-20: its lock URL
  had a percent-encoded `%2B` that Pakku exported as `%252B` (Prism import
  404); corrected to literal `+` and added [`audit-pakku.py`](../tools/audit-pakku.py) URL validation.
- [x] **W-88 Remove Luxium client pin after Sodium conflict (2026-12-20)** —
  client smoke on the W-86 pair hit a mod-load error screen: Luxium
  2.8.6-pre-alpha declares `sodium [0.8.13+mc1.21.1]` exactly, while the pack
  runs Sodium 0.8.15+mc1.21.1 required by Reeses Sodium Options 2.2.9
  (`[0.8.15+mc1.21.1]`), CreateBetterFps 1.1.6 (`[0.8.14-beta.1,)`),
  Flerovium 1.2.1 (`[0.8.14-beta.2,0.9)`) and Sable 2.0.6's minimum. Removed
  the Luxium external pin, updated registry CSVs (798/624), README and
  distribution notes; rebuilt pair (client MRPACK 40,950,736 bytes, SHA-256
  `c52bd21e…`; server MRPACK/ZIP byte-identical to W-86). No shader mod is
  currently shipped; replacement decision remains owner-facing. Evidence:
  [W-88 client packaging fix](../research/archive/dec-2026-audits.md#w88-luxium-removal-2026-12-20),
  [W-84 swaps](../research/archive/dec-2026-audits.md#w84-swaps-2026-12-19).
- [ ] **W-89 TMRV 0.9.4 advisory plugin exceptions and broken recipes** —
  observed once on the 2026-12-20 workstation client smoke (non-fatal, recipe
  bake still completed): duplicate EMI categories `farmersdelight:cooking`,
  `cutting`, `decomposition`; `garnished:jei_plugin` `registerCategories`
  IllegalStateException; `sophisticatedstorage` and
  `sophisticatedstorageinmotion` duplicate `CraftingDisplaySpec$SpecShapedRecipe`
  extension; `thaumaturge:jei_plugin` `onRuntimeAvailable` mixin
  `IllegalClassLoadError`; and two Apprentice's Codex extended-crafting
  "broken recipe" entries (`alchemists_flask`, `spellstained_runic_tablet`).
  Watch-only/advisory under the owner's no-upstream-report decision; revisit
  if a TMRV update or config override is desired. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20).
- [ ] **W-90 Client missing-tag-reference advisory warnings** — on the
  2026-12-20 W-88 client smoke, LMFT/KubeJS logged non-fatal missing tag
  references: `create_geology:metamorphic_rocks` (`minecraft:schist`),
  `create_geology:alloy_temphighener` (`create_geology:titaniumongot` typo),
  `create_geology:nitrogengases` (`nitrogendioxide`/`nitrogenoxide`),
  `create_geology:building_blocks`/`c:building_blocks`
  (`heavymineralsdust`), `c:genericstone`/`minecraft:genericstoneitem`
  (`darkgneiss`, `deepgranite`, `deeplimestone`, `deepsandstone`),
  `create_geology:iron_host` (`deepgranite`), `minecraft:undead`
  (`valiant:spectralzombie`), `minecraft:entity_type/deflects_projectiles`
  (`aero_additions:summoned_breeze`), and `idas:has_structure/*`
  optional BYG/BoP biomes. Static JAR inspection confirms stale/typo IDs in
  the pinned mod tags (e.g. Geology `titaniumongot`, `minecraft:schist`);
  non-fatal but may leave some Geology blocks/fluids outside intended tags.
  Advisory/upstream watch only under the no-upstream-report decision; no
  local tag overrides yet. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20).
- [x] **W-91 Restore pre-W-84 Iris shader stack and add Create: Nowheel (2026-12-20)**
  — owner requests: restored Iris 1.8.14-beta.1 (CLIENT), Colorwheel 1.3.3
  (CLIENT), Complementary Reimagined r5.10.1 (CLIENT reference-only,
  disabled by default), Euphoria Patcher 1.11.7-r5.10.1 (CLIENT), Enhanced
  Celestials 2: Shader Support 2.0.0.4 (BOTH) and Iris Bonk 0.1.5 (CLIENT)
  from the pre-W-84 lock, replacing removed Luxium; added Create: Nowheel
  2.1.1+1.21.1neoforge (Modrinth `c47YxuuI`/`3NKOvEei`, MIT, CLIENT, 86,568
  bytes, SHA-512 `87e71aa5…`) as a direct add over the lock; its required
  Create `[6.0.10,)`, EntityCulling `[1.11.2,)` and NeoForge `[21.1.219,)`
  are satisfied. Lock/manifest projects 555 → 562; registry CSVs 800/631.
  Rebuilt pair/ZIP: client MRPACK 626 files (40,953,948 bytes, SHA-256
  `2027cedd…`), server MRPACK 576 files (40,925,451 bytes, SHA-256
  `cea5d7ed…`), server ZIP 1,543 entries/580 mods (1,593,157,279 bytes,
  SHA-256 `db742a93…`). Fresh `Done (144.017s)` and restart `Done
  (78.957s)` clean boots, saved, exit 0; local client reached the title
  screen with Nowheel/EntityCulling and Colorwheel initialized and no
  mod-load error. Conflict check vs CreateBetterFps/Smart Bounds/EntityCulling:
  no hard mixin conflicts; workstation LAN shader-off run on `DSKT-Quang`
  joined over LAN with all four loaded and stayed in-world ~7 min, F3 73–88
  fps, no crash or mixin apply failures, clean stop. Shader-on rendering,
  placed-Create-machine culling and FPS measurement remain W-03/W-07.
  Evidence:
  [W-91 restore and Nowheel](../research/archive/dec-2026-audits.md#w91-iris-restore-and-nowheel-2026-12-20),
  [Nowheel conflict check](../research/archive/dec-2026-audits.md#nowheel-conflict-check-2026-12-20).
- [x] **W-85 Remove Vibrant Journeys, AmbientSounds and Sound Physics
  Remastered (2026-12-20)** — owner directive during biosphere/atmosphere
  consolidation review: removed Project: Vibrant Journeys 1.21.1-7.0.9
  (`Z8Xbk4yv`), AmbientSounds 6.4.0 (`fM515JnW`) and Sound Physics Remastered
  1.5.5 (`qyVF9oeo`); no kept mod required them. Lock projects 561 → 558;
  registry CSVs 797 registry / 627 pack rows. Blooming Biosphere 1.21.1
  NeoForge check on 2026-12-20: none (8 NeoForge files, lowest 1.21.5/1.21.6
  1.1.8; 1.21.1 has only 1.1.6 Fabric/Forge plus datapack `7foC4pVm`). Rebuilt
  pair/ZIP: client MRPACK 623 files, server MRPACK 578 files, server ZIP 582
  mods/1,139 entries (SHA-256 `2b0acadf…`). Fresh `Done (295.751s)` / restart
  `Done (247.091s)` clean boots, 25 DFC compiles each. Evidence:
  [W-85 removals](../research/archive/dec-2026-audits.md#w85-removals-2026-12-20).
- [x] **W-86 Swap Terralith/Geophilic/Terraphilic to Blooming Biosphere
  datapack (2026-12-20)** — owner directive: keep Lithosphere and Tree Giant;
  removed Terralith 2.6.2, Geophilic 3.7, Terraphilic (lock 558 → 555);
  added Blooming Biosphere 1.1.6 datapack (`7foC4pVm`,
  `blooming-biospshere-v1.1.6.zip`, 369,908 bytes, SHA-512 `4d022289…`,
  CC-BY-NC-SA-4.0) as an unmodified OpenLoader global pack
  (`overrides/config/openloader/packs/blooming-biosphere/`, 405 checksummed
  files), plus `zz-blooming-biosphere-lithosphere-compat` supplying a merged
  `noise_settings/overworld.json` (BB base + Lithosphere `noise`,
  `noise_router`, `spawn_target`; keeps BB surface rules) so Lithosphere
  terrain wins the file conflict. Kept Geophilic Backport (BB wins its desert
  override). Registry CSVs 798 registry / 625 pack rows. Rebuilt pair/ZIP:
  client MRPACK 620 mod files, server MRPACK 575 mod files, server ZIP 579
  mods/1,543 entries (SHA-256 `d6778469…`). Fresh `Done (161.139s)` / restart
  `Done (98.315s)` clean boots, 25 DFC compiles each, both OpenLoader packs
  auto-loaded, no new error class. Runtime KubeJS probe confirmed the winning
  `overworld` noise settings come from the Lithosphere compat pack
  (`zz-blooming-biosphere-lithosphere-compat`), `large_biomes` from
  `mod/mr_lithosphere`, live dimension height 576/logical 512, and generated
  chunks span 36 sections (Y -4..31 = 576). Streams Reflowing features
  (`river`, `water_skin`, `stream_vegetation`, `river_flow`, `snow_cleanup`)
  are attached to BB's `blooming_biosphere:rainforest` and vanilla biomes, and
  `yungscavebiomes:lost_caves`/`frosted_caves` are in the 81-biome active
  overworld source alongside all 7 BB biomes. Worldgen gameplay/client
  outcomes remain W-07. Evidence:
  [W-86 Blooming Biosphere](../research/archive/dec-2026-audits.md#w86-blooming-biosphere-2026-12-20).
- [x] **W-82 EveryCompat 2.11.64 parallel mod-construction CME under host contention** — could not reproduce on an idle host: W-88 dedicated server fresh/restart boots and a workstation client join all completed cleanly, with EveryCompat loading all 15 modules and registering 3,465 compat blocks (15.13%); one concurrent-boot CME event remains unreproduced and no upstream report is filed (owner no-upstream-report decision). Evidence: [W-88 client packaging fix](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20) and [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20).

## P3 — distribution / release gate (blocked)

- [x] **W-37 Complementary shader ZIP**: do not upload; verified exact file,
  credit and platform terms 2026-12-18: pinned r5.10.1 ZIP (`fokAwHpM`,
  567,666 bytes) SHA-512 matches the lock/CDN, embedded License Agreement 1.8
  matches upstream, client MRPACK references Modrinth CDN without bundling the
  ZIP, shader is disabled by default (no `shaderPack` selection shipped), and
  README now carries visible credit + author responsibility acknowledgement.
  License 1.2 permits Modrinth/CurseForge existing-system reference hosting
  only (no direct upload/modification); CurseForge listings must use its own
  system and no off-platform sharing/ZIP upload occurs without clarification.
  Publication gate remains blocked separately (W-41/W-74). Evidence:
  [W-37 shader review](../research/archive/dec-2026-audits.md#w37-complementary-shader-review-2026-12-18).
- [ ] **W-38 TMRV Updated 0.9.4**: CurseForge CDN fails Modrinth upload
  validation; source mapping/component-rights audit completed 2026-12-18 (pinned
  CF JAR matches maintainer `release/0.9.4` Forgejo asset; source tag
  `9b5610c` maps 84 TMRV Java sources + generated constants, 588 JEI 19.70.0.469
  classes/assets, relocated LibNolij 0.6.0-dev.2/ZSON 0.6.0-dev.4, nested
  MezzConfig 0.5.12; all OSL-3.0/MIT notices and source artifacts located).
  Modrinth latest remains 0.9.0 only and GitHub mirror has no 0.9.4; current
  edge.forgecdn.net/Forgejo host still violates Modrinth upload host rules.
  Keep pinned 0.9.4 private until owner chooses an upstream mirror request,
  whitelisted rehost/source arrangement, or trial of Modrinth 0.9.0; no pack
  changes made. Evidence:
  [W-38 TMRV audit](../research/archive/dec-2026-audits.md#w38-tmrv-source-component-audit-2026-12-18).
- [x] **W-39 Copied config/data provenance inventory (2026-12-18)** — current
  override tree inventoried (310 tracked overrides plus side/default refs):
  notices updated for Create: Connected, Sparse Structures, Tectonic,
  ServerCore, IDAS, Sable, Sound of Steam alias, Create/Create Geology
  recipes, embedded Alternate Current/MagicLib, and client GLA/Slipstream;
  restrictive/unresolved terms recorded. Remaining rights decisions split to
  W-74. Evidence: [current-snapshot provenance inventory](../research/distribution.md#current-snapshot-provenance-inventory-2026-12-18).
- [x] **W-40 Embedded and bundled JAR inventory (2026-12-18)** — reviewed
  patched Alternate Current plus the 3 other embedded JARs; added preserved
  notices for Alternate Current (MIT), MagicLib (LGPL-3 + MixinExtras MIT),
  Sable (PolyForm Shield), GLA (ARR) and Slipstream (MIT placeholder), and
  inventoried all 598 server-ZIP mod JARs (including 14 client-only jars) and
  254 nested JAR entries. Remaining rights decisions split to W-74. Evidence:
  [current-snapshot provenance inventory](../research/distribution.md#current-snapshot-provenance-inventory-2026-12-18).
- [ ] **W-41 Release-gate verification for a designated snapshot**: build twice,
  compare with [`compare-pack-archives.py`](../AGENTS.md#compare-pack-archives.py), record SHA-256/SHA-512, inspect
  files/sides/hashes/notices, clean install, startup + join, then gameplay/load
  gates and human channel decision. Current gate remains **blocked**. Owner
  decision 2026-12-18: target **Modrinth first** once the gate is unblocked.
- [ ] **W-74 Copied-data and bundled-JAR rights decisions before publication**:
  owner/channel review of the 2026-12-18 provenance inventory: unresolved
  Sparse Structures/Tectonic/Create: Connected/ServerCore notice questions;
  copied override namespaces with ARR/custom/unspecified terms (IDAS,
  delightfulcreators, create_compressed, netherexp, cbc_at, sable,
  create_geology, etc.); embedded mineaero-core license metadata resolved
  2026-12-18 (`LGPL-3.0-or-later`, matching the repository root
  README/LICENSE), MagicLib repack/LGPL obligations, Alternate Current patch
  and Tailcraft notices; client-only GLA (ARR) and Slipstream (MIT placeholder);
  and 598 bundled server JARs (2 missing license metadata, 172 restrictive/ARR
  labels, 254 nested JAR entries with 71 lacking metadata/license) plus
  `libraries/`. Distribution gate remains blocked until resolved. Owner
  decisions 2026-12-18: keep copied ARR/custom/unspecified overrides
  private-only until permissions; change `mineaero-core` metadata to LGPL-3.0
  to match the repository root license (done: `LGPL-3.0-or-later` metadata,
  embedded JAR/pin/notices updated; W-74 remains open for the other rights
  items); publish via platform modpack references only, not a bundled public
  server ZIP; GLA and Slipstream removed 2026-12-18
  ([evidence](../research/archive/dec-2026-audits.md#w76-owner-removals-2026-12-18)).
  Mineaero-core metadata-change evidence:
  [W-74 mineaero-core license](../research/archive/dec-2026-audits.md#w74-mineaero-core-license-2026-12-18).
  Embedded-JAR rights audit 2026-12-18 corrected the MagicLib notice (local
  metadata-only repack from upstream commit `e3415015…`, not the publisher
  Modrinth file) and refreshed the distribution embedded table; MagicLib exact
  grant/corresponding-source, Alternate Current/mineaero-core license packaging
  and all publication decisions remain open. Explicit owner packet:
  [W-74 owner decision packet](../research/archive/dec-2026-audits.md#w74-owner-decision-packet-2026-12-18).
  Evidence:
  [embedded-JAR rights audit](../research/archive/dec-2026-audits.md#w74-embedded-rights-audit-2026-12-18).
  Record:
  [current-snapshot provenance inventory](../research/distribution.md#current-snapshot-provenance-inventory-2026-12-18).

## P4 — deferred product/candidate items

- [ ] **W-42 Tailcraft remaining tests** — **2026-12-20 live progress:**
  completed full-pack client join through the 154-char `tc…` Tailcraft address
  via Prism CLI (`--server <tc address>`, rendered GUI in-world), **Sable UDP
  authentication through the tunnel** (server log `UDP authentication complete
  with /127.0.0.1…`; client received/answered UDP auth over helper loopback),
  reconnect on a second launch, live lower-permission denial (`/tc address`
  and `/tailcraft address` both returned client-side `Unknown or incomplete
  command` for non-op player), IP-ban caveat confirmation (server sees
  127.0.0.1 through tunnel), and client/server helper RAM/startup impact
  (server helper ~21–22 MB RSS ready 7 s after Done; Windows helper spawned
  only at join, ~33–73 MB WS / ~57 MB private, exits with client; no client
  startup change). Server-side Tailcraft config/address/key persisted and
  normal 25565 TCP/UDP remained reachable. **GUI edge smoke 2026-12-20:**
  Prism launch to title without `--server` showed 0 helper processes during
  startup and took ~4m37s from javaw start; an invalid Tailcraft address
  (last char changed `u`→`v`) spawned the helper, timed out dialing after
  10 s, showed the vanilla server-list red `Can't connect to server` (no
  Tailcraft-branded toast observed; `Tailcraft connection failed` absent from
  logs), and the helper self-exited ~59.8 s after spawn (matches 60 s idle
  timeout; exact exit not timestamped). **Remaining untested:** valid-address
  GUI Add Server server-list ping + idle-close on valid ping (only
  connect-screen server pinger path observed), Tailcraft resolve-failure toast
  path, single-player Open to LAN toggle/temporary address/chat [Copy]/
  world-close invalidation, second simultaneous remote client, online-mode=true
  + whitelist live behavior, client-without-JAR live, key copy/move live. See
  [W-42 live Tailcraft results](../research/archive/dec-2026-audits.md#w42-tailcraft-live-tunnel-2026-12-20),
  [W-42 GUI edge results](../research/archive/dec-2026-audits.md#w42-tailcraft-gui-2026-12-20)
  and [Tailcraft isolated tests](../research/archive/dec-2026-audits.md#tailcraft-isolated-test-2026-12-1516).
- [ ] **W-43 Manned Cannons 2.0.1** failed boot and remains rolled back to
  0.1.5; retry only on an upstream fix. **Photon Editor** held at 2.1.4.
  2026-12-18 upstream sweep: 2.0.1 still latest, no newer file/fix; retry on
  the current pack reproduced the same pre-load `openpartiesandclaims` range
  failure against 0.34.1, so keep 0.1.5. Evidence:
  [upstream watch sweep](../research/archive/dec-2026-audits.md#upstream-watch-sweep-2026-12-18);
  [Arcon/Manned audit](../research/archive/dec-2026-audits.md#w81-arcon-au-2026-12-18).
- [ ] **W-44 Envelope** deferred for a separate logistics/balance trial;
  Exposure Catalog and Monobank stay excluded per user request.
- [x] **W-45 Candidate ledger review** — reviewed all 65 unique
  failed/hold/update rows on 2026-12-18: all 32 update-validation rows are
  current in the lock; 59 cgs compat 1.0.1, 612 simple-backups (worldbackup
  removed), and 237 BBE (vanillin absent, but BBE removal directive stands) have
  lifted technical blockers; newer files 186/189/242/408/631 are re-trial
  candidates; remaining holds/failures documented. Four HOLD/rejected mods were
  in the lock at that time and were reconciled/removed by W-76. Evidence:
  [candidate-ledger review](../research/archive/dec-2026-audits.md#w45-candidate-ledger-review-2026-12-18).
- [x] **W-76 Reconcile candidate-ledger holds with shipped lock** — removed
  `ars-nouveau` 5.14.0 (row 211, no Ars Nouveau per AGENTS/user direction),
  `forbidden-arcanus` 2.6.1 (row 326, rejected), `ender-storage` 2.13.0.191
  (row 551, excluded) and `storagedrawers` 13.11.4 (row 629, excluded) from
  `pakku.json`/lock (571 → 566 projects), plus Ender Storage's exclusive
  `codechicken-lib` dependency; cleaned the stale `valhelsia-core` lock
  reference and kept Valhelsia Core (row 448 ADD/trial-passed). Regenerated
  CSVs (pack 638 → 633, removed 73 → 78). Added 7 `minea-recipe-fixes`
  filters (95 → 102) to hide Ars-dependent IDAS archmages-tower loot/spawner
  data and Beyond Dimensions' `ars_source_pathway` loot table; synced checksums
  and notices. Rebuilt pair/ZIP (629/582 files; ZIP 586 mods/1,144 entries) and
  passed fresh `Done (50.422s)` / restart `Done (26.792s)` clean boots with 0
  target/loot/Integrated API/dependency errors and 25 DFC compiles each.
  Evidence: [W-76 reconciliation](../research/archive/dec-2026-audits.md#w76-ledger-lock-reconciliation-2026-12-18).
- [ ] **W-46 Optional power/progression probes** noted in
  [power-balance](../research/power-balance.md): static JAR probe pass completed
  2026-12-18 without changes — AeroEngine alloy/engine chain is netherite +
  blaze-cake gated (`late`), Create Nuclear T1 pattern requires a
  `reactor_controller` (netherite/nether-star entry), Geology has no rod-lifetime
  config knob (P-cond negative), Vis Generator is research-gated with fixed
  1000 FE buffer/20 FE/t cap, and Enigmatic Engine is absent (Alex's Caves) with
  no FE generation. Remaining in-game metering/flight/submersion probes are
  workstation-blocked under W-03/W-07. Evidence:
  [W-46 static probe pass](../research/power-balance.md#w46-static-probe-pass-2026-12-18).
- [x] **W-47 Tailcraft Sable UDP limitation**: owner decision 2026-12-18:
  TCP-only tunnel not sufficient; added UDP support in Tailcraft commit
  `be68094` (host `ServedUDPPorts`/`OnUDP` forwarding to target UDP, join
  loopback TCP+UDP on the same port with per-local-source flows, datagram
  framing/reassembly for Tailcat's 1232-byte MTU, Go unit tests, helper-level
  TCP+UDP e2e pass). Rebuilt the Tailcraft JAR from `be68094`, updated the
  pack embedded pin/private witness/`OVERRIDE-NOTICES.md`, rebuilt pair/ZIP
  (client 634 files, server 587, ZIP 591 mods), and passed fresh/restart
  dedicated boots with Tailcraft ready and the new helper (`645f1b87…`)
  extracted; extracted-helper e2e passed TCP, UDP, two-client and 4096-byte
  fragmented paths. **2026-12-20:** live full-pack client join via the
  Tailcraft address confirmed server-side Sable UDP authentication complete
  through 127.0.0.1 (W-42). Evidence:
  [helper implementation](../research/archive/dec-2026-audits.md#w47-tailcraft-udp-forwarding-2026-12-18)
  and [pack embedding](../research/archive/dec-2026-audits.md#w47-tailcraft-pack-embed-2026-12-18).
- [x] **W-48 Client-side CVE-2026-114938 mitigation**: the pack does not ship
  Prism JVM args; added `-XX:-UseBASE64Intrinsics` to the client setup
  instructions (AGENTS Build and install Prism **Settings → Java → JVM
  arguments** steps, runtime caveat, and README quick-start link), with the
  exact `-XX:+PrintFlagsFinal -version` check. Verified installed Java
  21.0.13.1 and 25.0.5.1 both report `bool UseBASE64Intrinsics = false
  {product} {command line}`. Evidence:
  [client CVE flag instructions](../research/archive/dec-2026-audits.md#w48-client-jvm-flag-2026-12-18).
- [x] **W-49 Rebuild pair/ZIP and fresh + restart dedicated boot on current HEAD**
  — passed at Java 21 with data-pack fixes: fresh `Done (72.076s)`, restart
  `Done (33.153s)`, both clean stop exit 0; fixed log errors 0; hashes and caveats
  in [snapshot record](../research/archive/snapshots-2026-12.md#data-pack-fixes-and-current-head-verification-2026-12-17).
  Client smoke still W-07.
- [x] **W-50 Sync mod registry/CSV ledgers after removals** — added all five
  removed jars to `build_mod_registry.py` (`REMOVED` / `REMOVED_SLUG` /
  `SLUG_ALIAS`) and regenerated `mod-registry.csv` and `pack-mods.csv`;
  registry shows 63 removed and pack-mods has 645 rows (matches expected).
- [x] **W-51 Reconcile 16 pack files not represented by the mod-registry
  generator** — generator now derives external pins/files from
  `export-pins.json` URLs, drives embedded rows from the current embedded pins
  (adds `mineaero-core`, retires the dropped shipregistry shim), and asserts no
  missing or phantom pack rows; regenerated CSVs show 792 registry rows and
  645 pack rows matching the 645 expected pack files. Evidence and the 16-file
  pin map: [W-51 reconciliation](../research/archive/dec-2026-audits.md#w-51-mod-registry-reconciliation-2026-12-17).
- [x] **W-52 Apply clear data-pack fixes in `minea-recipe-fixes`** — Bountiful
  Fares rice milling schema, 14 IDA map icons lowercased, and five advancement
  parents fixed; verified clean fresh/restart boots with those log errors at 0.
- [x] **W-53 KubeJS `create:wrench_pickup` bad ref** — filtered all mod
  `data/create/tags/block/wrench_pickup.json` resources in `minea-recipe-fixes`
  and shipped the merged 938-value replacement tag (`replace: true`, 15
  contributors minus `create_delete_and_repeat:copper_coghweel`); fresh and
  restart dedicated boots had 0 wrench_pickup/copper_coghweel missing-ref or
  KubeJS errors. Evidence:
  [wrench_pickup tag fix](../research/archive/snapshots-2026-12.md#wrench-pickup-tag-fix-2026-12-18).
- [x] **W-54 IDAS Ice-and-Fire compat data** — resolved via OpenLoader
  overrides: five chest loot tables gated by `neoforge:mod_loaded iceandfire`
  (original entries preserved) and the all-Ice-and-Fire `dread_citadel`
  spawner list replaced with `{"mobs": []}`; tracked/private mirror and
  checksums updated. Fresh + restart boots had 0 Ice-and-Fire loot/spawner
  errors and clean stops. Evidence: [IDAS Ice-and-Fire gating](../research/archive/snapshots-2026-12.md#idas-ice-and-fire-gating-2026-12-18).
- [x] **W-55 Create: Engineering (`createengenieering`) Curios defects** — fixed
  via filtered OpenLoader overrides: valid Curios 9.6.1 `clipboardslot.json`
  slot, corrected `suit.json` tag item id, and canonical
  `data/curios/tags/item/suit.json`; fresh/restart boots clean with 27 Curios
  slots, zero clipboardslot errors, runtime tag/item probe matches and exit 0
  ([evidence](../research/archive/snapshots-2026-12.md#create-engineering-curios-fixes-2026-12-18)).
- [x] **W-56 Optional loot-table override batch**: filtered the 256 Design n'
  Decor Dye-Depot-colored loot tables and 267 Railways optional-mod track
  loot tables in `minea-recipe-fixes`/`pack.mcmeta` (87→89 filters); rebuilt
  pair/ZIP and verified fresh `Done (47.749s)` / restart `Done (31.772s)`
  clean boots with `dndecor`/`railways` loot errors 512/534 → 0 and total loot
  errors 1054 → 8. Remaining upstream/advisory notes and 4 stray broken tables
  split to W-75. Evidence:
  [optional loot overrides and W-56 triage](../research/archive/dec-2026-audits.md#optional-loot-overrides-w56-2026-12-18).
- [ ] **W-75 Remaining W-56 upstream/advisory data issues** — locally resolved
  the 4 stray broken loot tables and 2 malformed Create: Continuum recipes
  (loot errors 8 → 0, Continuum recipe errors 8 → 0), restored Spelunkery
  0.4.5's 111 missing `spelunkery:overrides/*` source files from its pinned
  JAR data (Spelunkery warnings 111 → 0; upstream #419/#423 remain open), and
  added 8 Dawn of Time oak recipe templates so Every Compat reads them
  (Every Compat recipe-template errors 8 → 0; upstream #1288). Remaining
  upstream/advisory items: GeckoLib malformed animations (Born in
  Chaos/Theurgy/Mowzie's), CBC Going Ballistic 395 log lines/boot, Railways
  two uppercase dead assets; NotEnoughTrials guarded provider refs remain
  runtime-safe with 0 log errors. Evidence:
  [stray mod-data overrides](../research/archive/dec-2026-audits.md#w75-stray-mod-data-fixes-2026-12-18),
  [Spelunkery override-source restoration](../research/archive/dec-2026-audits.md#w75-spelunkery-overrides-2026-12-18),
  and
  [Dawn of Time recipe templates](../research/archive/dec-2026-audits.md#w75-dawn-of-time-recipes-2026-12-18).
  Owner decision 2026-12-18: leave remaining GeckoLib/CBC/Railways items as
  advisory only; no further local changes unless an upstream fix changes the
  picture (no upstream reports now).
- [ ] **W-57 Revisit Sable Veil update** when Sable ships Veil >=4.5.3 (PR
  #1724 open for Veil 4.6.0); remove/re-evaluate Veil Bonk then. 2026-12-18
  sweep: standalone Veil 4.5.3/4.6.0 released, but Sable 2.0.6 still nests
  Veil 4.3.2 and PR #1724 is open/unmerged. **2026-12-20 update:** Sable
  2.0.7 (`vmXpTRHT`, `sable-neoforge-1.21.1-2.0.7.jar`, 13,035,732 bytes,
  SHA-512 `3256611d…`) released and nests Veil 4.6.0, which supports Sodium
  `>=0.8.14-beta.3+mc1.21.1` (pack has 0.8.15) so Veil Bonk 0.3.4 is no
  longer needed for the Veil/Sodium incompatibility. However a fresh
  dedicated boot with Sable 2.0.7 and Veil Bonk removed fails pre-load:
  `Mod ironsable requires sable 2.0.3 or above, and below 2.0.7`
  (ironsable 1.3.0 `META-INF/neoforge.mods.toml` range `[2.0.3,2.0.7)`;
  Modrinth 1.3.0 is still latest). Pack changes were reverted; keep Sable
  2.0.6 + Veil Bonk 0.3.4 and retry when ironsable releases a 2.0.7-compatible
  build (then also re-check createwingsplus's computed `sable_version` range).
  Evidence:
  [Sable 2.0.7 evaluation](../research/archive/dec-2026-audits.md#w57-sable-207-blocked-2026-12-20)
  and [upstream watch sweep](../research/archive/dec-2026-audits.md#upstream-watch-sweep-2026-12-18).
- [x] **W-58 Review source code for all remaining hotspot mods** from the
  client-launch, server/join and player-present profiles — completed for all
  listed mods with exact pinned revisions/verdicts recorded in the
  [hotspot source review](../research/archive/dec-2026-audits.md#hotspot-mod-source-review-2026-12-17);
  actionable follow-ups split into W-59..W-69.
- [ ] **W-59 Sable 2.0.6 repeated physics-property application**: `applyAll()`
  runs for every `ServerLevel` (25 levels), ~42.3 s exclusive server-thread self
  in fresh boot; no config toggle. File upstream issue/PR for once-per-reload
  application + pre-resolved property/override lookups; no redistributed patch
  (PolyForm Shield).
- [x] **W-60 C2ME unconditional DFC debug dumps** — fixed locally in
  `mineaero-core` 0.1.1 via `C2meGenDumperMixin` (HEAD-cancels `dumpClass`/
  `dumpDot`, keeps DFC compilation active); Gradle build + pair/ZIP rebuilt,
  fresh `Done (51.266s)` / restart `Done (31.923s)` boots each showed 25 DFC
  compiles and no `cache/c2me-dfc`. Evidence:
  [C2ME DFC dump suppression](../research/archive/snapshots-2026-12.md#c2me-dfc-dump-suppression-2026-12-18).
- [x] **W-61 Chunksmith LOD config decision** — applied `"lodEnabled": "false"`
  in tracked config + private mirror + sha; pair/ZIP rebuilt and fresh
  `Done (105.069s)` / restart `Done (38.706s)` boots logged LOD disabled and
  exited cleanly. Evidence: [Chunksmith LOD disabled](../research/archive/snapshots-2026-12.md#chunksmith-lod-disabled-2026-12-18).
  Live 6 GB pregen comparison recorded under W-15/W-20.
- [ ] **W-62 Moonlight + EveryCompat upstream performance bundle**: gate/cache
  `ResourceLocationSanityCheck.validateNamespace` (~2.7 s self), replace regex
  `PathSearchTrie.splitPath` and slow `FastSearchPathPackResources.getResource`
  (~4.4+3.8 s incl), index merged provider; ask EveryCompat to use
  `CACHED_FOLDER` instead of `REGEN_ON_EVERY_RELOAD` (1.398 s/reload).
- [ ] **W-63 LocoNautics `ColorVariantPack` upstream fix**: full 1,890-entry
  asset scan per `listResources` query with per-entry prefix concat (~2.2 s);
  upstream namespace/prefix index, hoist prefix, cache per PackType, fix empty
  prefix matching.
- [ ] **W-64 Spell Engine upstream fixes**: targeted model discovery instead of
  scanning all models (1.156 s), pre-group/cache loot fallback regex matches
  (~0.7 s), cache `Pattern` in `PatternMatching`; minor Spell Power
  `getVulnerability` allocation cleanup.
- [ ] **W-65 YUNG's Better Caves upstream fixes**: review identified
  avoidable hotspots (per-column `HashMap` thresholds, noise cubes generated to
  terrain surface instead of `top_y`, nested array allocations in `NoiseGen`,
  per-block aquifer lookup before altitude check, unbounded caches); upstream
  report was withdrawn at the user's request. Apply upstream fixes only if they
  become available; fixed-seed cave output parity required (no local patch).
- [ ] **W-66 Split the Atom runtime profile/upstream**: per-mob 40-tick
  `RadiationExposure.measure` and global `asState()` wrapper need runtime
  profiling before config/upstream action (`affectMobs`/interval only if shown).
- [ ] **W-67 VanillaBackport `EmissiveModelHandler`**: three full model-registry
  scans in `onModelBake` + per-call wrapper allocations; optional upstream issue,
  no pack config/patch without A/B.
- [ ] **W-68 Create: Geology performance report**: no public source/config;
  custom `TectonicField` sampler ~13.5 s self plus ~11 s wrapped vanilla noise in
  fresh boot; report via publisher form (fixed-seed terrain parity required),
  keep W-02 uppercase recipe issue tracked separately.
- [x] **W-69 Small source-review decisions** — client smoke 2026-12-20
  confirmed KubeJS `web_server.json` stayed `enabled=false` and the client log
  had zero KubeJS web-server/localhost/61423 lines (KubeJS loaded normally in
  79 ms); Sodium 0.8.15 rewrote `sodium-options.json` with default quality
  settings and no shader/Iris block, as documented. ModernFix
  `faster_item_rendering=true` retained per owner; stale
  bettergrass/betterbiomeblend mixin warnings noted only. Evidence:
  [fixed-client LAN smoke](../research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20),
  [KubeJS web server override](../research/archive/dec-2026-audits.md#kubejs-web-server-override-2026-12-18),
  [Sodium config audit](../research/archive/dec-2026-audits.md#w69-sodium-config-audit-2026-12-18).
