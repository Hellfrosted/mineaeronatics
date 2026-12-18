# Canonical work order checklist

This is the single living checklist of open work for the pack. Every item found
in any doc or during a task is added here when discovered; when an item is
done, tick it and record the dated evidence link or receipt path next to it.
Dated research records are evidence only, not work queues; link them here.

Status legend: `[ ]` open, `[x]` done (evidence recorded). Last updated:
2026-12-17.

## P0 — owner / workstation decisions and playtests

- [ ] **W-01 Two-player flight, docking and reconnect playtest** on the current
  pair using the [playtest checklist](../research/archive/nov-2026-receipts.md#human-playtest-acceptance).
  Local rendered joins and command-driven motion are not human flight tests.
- [ ] **W-02 Survival progression test** with the [exact-JAR Geology alias trial](../research/archive/nov-2026-receipts.md#recipe-defect-and-isolated-mitigation).
  Stock Geology 6.0.2 skips 75 uppercase recipe paths; four restored actions do
  not prove full progression.
- [ ] **W-03 Measure frame pacing, optional shaders, new terrain generation and
  10–15-player load.** Current client baseline: 16 GB heap verified, 14 GB
  stalls; [startup analysis](../research/archive/dec-2026-audits.md#boot-time-investigation-startup-profile-decode-and-levers-2026-12-16-17)
  ranks MoreCulling removal and `randomoptimization` toggle as untested levers.
- [ ] **W-04 Workstation client A/B: remove MoreCulling 1.0.11** (client-only)
  for launch speed versus in-world FPS; user/product decision, no pack change
  until measured.
- [ ] **W-05 Workstation client A/B: `randomoptimization-common.toml`
  `optimize_pack_lookup=false`** and review its two gameplay defaults
  (`predictable_item_drops`, `fix_boat_fall_damage`) on preference grounds.
- [ ] **W-06 8 GB client heap verification** after the perf cuts and Diorama
  removal; largest untested client target (`<=8 GB` heap, 16 GB currently the
  verified minimum).
- [ ] **W-07 Client join/smoke retest on the current pair** after the latest
  removals/config fixes (Diorama removed, YAMO scan off, Sable data fix,
  train/perf cuts, mod additions, train-consolidation client smoke follow-ups).
- [ ] **W-08 Simple Voice Chat `UDP 24454`**: expose/verify on the LAN test
  server; auth never completed in the 16 GB LAN session.
- [ ] **W-09 F3 FPS / frame timing** on the workstation (blocked by Windows UAC
  in the last session).
- [ ] **W-10 macOS client test** for GLA 1.2.0 and Slipstream 0.2.0
  (unverified on Linux host; inert off macOS by inspection).

## P1 — pack correctness, gameplay risks, runtime

- [ ] **W-11 Isolate/reproduce the HostileSkies Lookout + Sable/LocoNautics
  entity-collision watchdog stall** from the 2026-12-16 LAN session; do not call
  that pair gameplay-clean. See [known limits](../research/archive/snapshots-2026-12.md#create-cablecars-railways-untold-removal-2026-12-16).
- [ ] **W-12 Decide whether to remove Create: Pantographs & Wires
  1.21.1-beta-0.2.3-C6** (overlaps Train Parts 0.7.0 catenary); outside the
  approved removal list.
- [ ] **W-13 Exercise Train Parts 0.7.0 catenary/electrification and retained
  train mods in gameplay**; only load verification exists.
- [ ] **W-14 Review Create Aviate, SeedGen Vulkanite and Caves Reflowing** stay
  out until released, exact 1.21.1 NeoForge files pinned, compatibility/load
  gates pass, and the LOD path is checked (no Distant Horizons).
- [ ] **W-15 Long-play 6 GB server heap and 10–15-player memory headroom**; the
  server ZIP template still ships `-Xmx8G` until measured.
- [ ] **W-16 Server startup wall clock** ~191–200 s fresh/restart; target under
  3 minutes not yet met. Current-candidate server boot profile is not run.
- [ ] **W-17 World backup/restore test** off-instance after clean stop; keep old
  server and untouched save for rollback.
- [ ] **W-18 Fast Async Backups hardening**: it does not schedule backups and
  exposes backup/retention commands to non-ops; restrict or replace before
  admitting untrusted players.
- [ ] **W-19 CVE-2026-114938 runtime mitigation**: use a fixed vendor Java 21/25
  build or set `-XX:-UseBASE64Intrinsics` in client/HotSpot server
  `user_jvm_args.txt`; verify with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version`.
- [ ] **W-20 Chunksmith tuned throttle values live-load at 6 GB** (only empty
  world booted at 6 GB/8 GB so far); also review Chunksmith overreach warnings
  and StreamsReflowing fallback from the train smoke run.
- [ ] **W-21 Existing-world migration after removals**: removed Chipped/Athena,
  Rechiseled family, Diorama, Cablecars/Railways Untold, etc. in saved worlds.

## P2 — audits, warnings, config and log follow-ups

- [ ] **W-22 C2ME client-module warning on dedicated server**: exact
  disposition (upstream report/fix or harmless artifact); AGENTS.md still
  missing disposition. Subagent investigation in progress.
- [ ] **W-23 Lithium/ModernFix `getTemperature` overlap**: exact disposition;
  AGENTS.md still missing disposition. Subagent investigation in progress.
- [ ] **W-24 OpenLoader Connected catalyst guards**: verify 16 suppressed
  Connected catalyst errors without Dye Depot and test the present-item drop
  branch.
- [ ] **W-25 Tectonic #377 overlay warning** stays informational; document
  what still explains same-seed terrain variation (if needed).
- [ ] **W-26 Config-key audit inconclusives** (`createpropellers-server.toml`,
  `quark-common.toml`, `thaumaturge-common.toml`): prove valid vs stale against
  pinned JAR/upstream source. Audit: [config-key audit](../research/archive/dec-2026-audits.md#config-key-audit-vs-pinned-jars-2026-12-16-debian-only).
- [ ] **W-27 Client log follow-up backlog triage**: KubeJS missing
  `create:wrench_pickup` tags, `dndecor`/`idas` loot errors, `miscnetcompat`/
  `quarkxnet` unknown loot tables, `*.json_condition.json` filenames in
  `create_geology`/`railways`, TMRV/EMI duplicate categories and broken recipes,
  Bountiful Fares rice milling `"primary"`, Curios `clipboardslot`,
  IntegratedAPI/Every Compat/GeckoLib/Spelunkery/CBCGoingBallistic/Epic Fight/
  advancements. Backlog: [client log follow-ups](../research/archive/dec-2026-audits.md#client-log-follow-up-backlog-2026-12-16).
- [ ] **W-28 Confirm resolved MixinExtras / MixinSquared multi-version skew**
  in a client log when the next client session runs; also track Mezz config,
  Sable Companion and other nested jarjar version skew from the
  [per-mod audit](../research/archive/dec-2026-audits.md#per-mod-issue-audit-2026-12-17-debian-only).
- [ ] **W-29 Veil/Sodium declared incompatibility** (Sodium 0.8.15 vs Sable's
  nested Veil 4.3.2, unenforced by NeoForge): watch rendering anomalies, revisit
  when Sable updates Veil; record upstream status if checked.
- [ ] **W-30 MMT pack-check notes**: 21,600 fake-player placement errors need
  a real-player repro; 430 shared block names are player-facing confusion notes;
  VanillaBackport `start-check` clash is a forced-target-load artifact.
- [ ] **W-31 PuzzlesLib + EasyAnvils/EasyMagic/VisualWorkbench model-event
  startup cost**: decide keep/fix/remove; upstream cache/scope fix would avoid
  ~29.9 s of unbaked-model passes.
- [ ] **W-32 SRTG 1.0.2 hot path**: upstream issue
  `sprezmods/sprezs-realistic-terrain-generator#62` filed and source-verified;
  watch for fix/release decision (keep SRTG worldgen preset vs optimize/unpin).
- [ ] **W-33 LDLib2 2.2.51 startup asset scan**: keep with Photon Editor / Sable
  Photomancy / Synaxis or remove only if all three dependents go.
- [ ] **W-34 EMI/TMRV initial reload slowness and AllTheLeaks 90% heap notice**
  in the train smoke run; investigate after startup levers/W-07.
- [ ] **W-35 Cosmetic/known nonfatal noise dispositions**: RightClickHarvest
  hello timeout, Epic Fight web-server `ConnectException`, MC3/`fabric:overlays`
  metadata warnings, TMRV/JEI broken recipes, Simple Voice Chat timeout during
  watchdog stall, Cosmonautics world-border prompt.
- [ ] **W-36 Chunkgen comparison follow-ups**: repeated/multi-run variance,
  SuperChunk GPU/OpenCL and licensing/terrain parity only if reconsidered;
  current decision is keep C2ME, keep GA2 out, do not adopt SuperChunk.

## P3 — distribution / release gate (blocked)

- [ ] **W-37 Complementary shader ZIP**: do not upload; verify exact file,
  credit and platform terms; obtain exact-channel clarification or review a
  shader-free variant.
- [ ] **W-38 TMRV Updated 0.9.4**: CurseForge CDN fails Modrinth upload
  validation; resolve exact source mapping and component rights.
- [ ] **W-39 Copied config/data provenance**: Sparse Structures MIT/CC0,
  Tectonic incomplete MIT notice, Create: Connected comment/loot-table
  obligations, ServerCore and newer datapacks; update notices and review.
- [ ] **W-40 Embedded JARs**: review patched Alternate Current and every JAR in
  the runnable server ZIP as bundled material; include GLA ARR and Slipstream
  MIT notices in any future distribution review.
- [ ] **W-41 Release-gate verification for a designated snapshot**: build twice,
  compare with [`compare-pack-archives.py`](../AGENTS.md#compare-pack-archives.py), record SHA-256/SHA-512, inspect
  files/sides/hashes/notices, clean install, startup + join, then gameplay/load
  gates and human channel decision. Current gate remains **blocked**.

## P4 — deferred product/candidate items

- [ ] **W-42 Tailcraft remaining tests**: full GUI join via `tc…` address,
  server-list GUI ping, failure toast, helper idle close, single-player Open to
  LAN toggle, second remote client, Sable UDP activation through tunnel (known
  impossible with TCP-only helper), online-mode + whitelist live behavior,
  IP-ban caveat, reconnect, live lower-permission denial, client-without-JAR,
  key copy/move, client startup/RAM impact. See
  [Tailcraft tests](../research/archive/dec-2026-audits.md#tailcraft-isolated-test-2026-12-1516).
- [ ] **W-43 Manned Cannons 2.0.1** failed boot and remains rolled back to
  0.1.5; retry only on an upstream fix. **Photon Editor** held at 2.1.4.
- [ ] **W-44 Envelope** deferred for a separate logistics/balance trial;
  Exposure Catalog and Monobank stay excluded per user request.
- [ ] **W-45 Candidate ledger review**: failed/hold/update rows in
  [candidate-decisions](../research/candidate-decisions.md) (e.g. automodpack
  and Create Central Kitchen trial failures, newer releases noted for inherited
  pins, held upstream incompatibilities); revisit only on new upstream files.
- [ ] **W-46 Optional power/progression probes** noted in
  [power-balance](../research/power-balance.md) remain proposal/verification
  work only on user request.
- [ ] **W-47 Tailcraft Sable UDP limitation**: decide whether TCP-only tunnel is
  acceptable for players or needs an upstream/helper change.
