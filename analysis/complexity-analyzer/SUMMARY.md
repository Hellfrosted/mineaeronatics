# Complexity Analyzer on the Mineaeronatics pack — extraction attempt + restore proof

**Verdict in one paragraph:** Complexity Analyzer 0.9.6-alpha boots cleanly on this pack
**without** AllTheLeaks (both attempts reached `Done`), and its boot-time analysis makes real
progress (483 machines registered; 54,705 of 55,298 recipes harvested; both cache files written).
But at the default thread count (`maxThreads=0` → 8 compute threads on this 10-core box) the
engine **never reaches READY**: in both runs the server died by hang-watchdog (single tick
> 180 s, `max-tick-time=180000`) while CA analysis was running, before `system stats`,
`cache info`, any export, any `analyze` sample, or geoscan ever executed. The briefed
`system reload` was additionally shown unsafe during the boot build (run 1: reload orphaned a
compute thread). The normal mod set was then restored and **proven bootable** (Done + clean
exit 0, hashes match server-027). No exports, top-20 lists, or geoscan data exist from this
pack — claiming any would be fabrication; what exists is documented below with primary evidence.

## Provenance (source snapshot, jars, commands)

| Item | Value |
|---|---|
| Base pack | `/var/opencode-tmp/server-027.zip` sha256 `dc3b4bcfad9cdb648bb895bea074d12a716ee2bd3c5b7053842c53ba46cbd892` (634 mod jars) |
| Test instance | fresh extract → `/var/opencode-tmp/server-test-ca/` (re-extracted between run 1 and run 2; never reused 025/026/027 dirs) |
| CA jar | `complexity-analyzer-0.9.6-alpha-1.21.1.jar` sha1 `a15962bd9ef1f02707ac2d452a4c4fb5b590fe8c` (matches brief), sha256 `c9744e07181a7425fdc9a4edd79ecfe94fe5fa5b0a02e1ae1c7682bb39f98023`, 8.3 MB from Modrinth CDN |
| ATL jar (in pack) | `alltheleaks-1.1.16-1.21.1-neoforge.jar` sha256 `05dea4e7a7ca3c6e11804adc79cee3534eb3f2ef1ea49bbf9afb839227e3bba5` — identical when read straight out of the zip (`unzip -p … \| sha256sum`) and after restore |
| Incompatibility (primary artifact) | CA `META-INF/neoforge.mods.toml`: `[[dependencies."complexityanalyzer"]] modId="alltheleaks" type="incompatible" reason="Incompatible with AllTheLeaks due to multithreaded recipe harvesting conflicts."` |
| JVM | `-Xms6G -Xmx6G` per brief (zip ships 8G; its comment warns 6G OOMed in datapack load on 2026-12-13 — did **not** happen in either CA boot; Xmx6G worked here). Kept `-XX:-UseBASE64Intrinsics`. OpenJDK 25.0.5.1, 10 cores |
| Config | untouched defaults, snapshot in `config/complexityanalyzer-common.toml` (`system.maxThreads = 0`, `enableCache = true`) |
| Drivers | `/var/opencode-tmp/ca_harness.py` (v1), `/var/opencode-tmp/ca_harness2.py` (v2, sequencing fix); full logs `/var/opencode-tmp/ca-run.log` (202 MB), `ca-run2.log` (247 MB) — too big to commit, curated excerpts in `ca-run-excerpts.log` |

RAM protocol held for both runs: flock on `/tmp/opencode/mineaeronatics/heavy-jvm.lock` held for
the whole run, holder file written, boots only with no other `java` and MemAvailable ≥ 9 GiB,
lock released + holder removed at end of each run (verified by independent `flock -n` probe +
`pgrep java` + holder absence after each run — see kernel-state section).

Commands actually sent (console stdin; all `/complexity …`):

- **Run 1 (v1):** `system status`, `system reload`, then `system status` ×21 polls (server died; 22nd send hit broken pipe — harness bug, fixed in v2).
- **Run 2 (v2):** `system status`, `system status` ×41 boot-build polls (**reload deliberately skipped**: boot build never READY), `system stats`, `system cache info`, `export items json all` (queued behind a wedged server thread; never executed). Geoscan / remaining exports / analyze samples: **never sent** (server dead).

## Headline engine numbers (only reachable before death; identical registries in both runs)

```
[GameRegistryManager] Initialized in 81ms.  Blocks: 56709, Items: 64185, Fluids: 870,
RecipeTypes: 236, EntityTypes: 1736, Professions: 30        (run 1, 10:55:53; run 2: 155ms, same counts)
[MachineRegistry] Total registered 483 machines             (run 2, 11:45:42)
[Harvest] Starting runtime recipe scan (Total: 55298 recipes)...   (run 2, 11:45:45)
[Harvest] Runtime scan complete: 55298 scanned, 54705 harvested, 593 rejected, 0 failed   (run 2, 11:50:29)
[Harvest] Autonomous dynamic probe complete: discovered 0 new recipes across 0 dynamic type(s).
```

Cache files CA wrote before dying (run 2; timestamps match the phase lines above):

- `cache/machine_registry.bin` — 4,114 bytes, mtime 11:45, sha256 `5bd9d60830858f6c477e4f881878260cfe60929dd53a78d629a3a07c188e5d35`
- `cache/recipe_graph.bin` — 1,123,496 bytes, mtime 11:50, sha256 `9711893e4dbda3a610492ffb9339adfbf4b350f6aa5d69a59918dccc4a230cb8`

No other CA outputs exist: no export files were written (the only new files during the run-2
export attempt were yammo/structure `.nbt` caches under `cache/structures/`), engine stats beyond
the lines above were never printed (`Statistics unavailable` while ANALYZING), and per-world cache
in run 1 was never written (build died in machine-registry phase).

Log-noise anomaly (primary, counted by streaming the raw logs): CA’s reflection scan on this
**dedicated server** hammered client-only classes — `RuntimeDistCleaner/DISTXFORM: Attempted to
load class … for invalid dist DEDICATED_SERVER` — **630,771 lines in run 1 and 1,070,356 lines in
run 2**, >97% a single class (`net/minecraft/client/renderer/RenderType`, from `Complexity-Compute-1`).
That is a large continuous CPU + log-IO sink competing with the server thread.

## Timeline

### Run 1 — briefed order as written (reload fired during boot build) → watchdog death

- 10:48:42 lock acquired (holder written; `pgrep java` empty; MemAvailable 11 GiB); boot pid 758224.
- 10:55:19 `Done (100.848s)!` in log + process alive and answering (two sources) → **CA-only boot clean**.
- 10:55:53 CA engine init (34 s *after* Done): `Starting full build on 8 threads…`, `Initializing MachineRegistry…`.
- 10:55:39/10:56:05 my `system status` + `system reload` executed back-to-back on the server thread, ~12 s into the boot build. Reload: `Clearing all analysis caches…`, `ComputePool did not terminate gracefully. Forcing shutdownNow…`, **`1 worker threads still active after shutdown (Compute: 1, ForkJoin: 0) — will terminate with JVM`**, then a second build started — i.e. reload orphaned the boot-build compute thread and ran two builds at once.
- 10:56:05–11:12:38: 21 status polls, all `⏳ Engine State: ANALYZING`; CA compute threads stuck in `MachineReflectionScanner.findRecipeTypeDeep` recursion (crash-report stacks); server thread intermittently in yammo `StructureTemplateCache.runScanSync` structure loads (6 `Couldn't load structure …` errors).
- 11:12:38 `A single server tick took 180.30 seconds … Considering it to be crashed, server will forcibly shutdown.` Crash report 11.13.14: server thread RUNNABLE inside yammo scan → `StructureTemplateManager.load` → DFU `ListCodec.encode`. JVM exited; later verified reaped (`pgrep java` empty, defunct zombie cleared by init), lock released.
- Geoscan/exports/stats: never reached.

### Run 2 — corrected sequencing (no reload until READY) → same watchdog death, later phase

- 11:16:43 lock acquired; fresh extract; boot pid 785518. 11:23:10 `Done (86.793s)!` + alive/answering → **CA-only boot clean**.
- 11:23:46 build start on 8 threads. 41 status polls over 25 min all `ANALYZING` (`Statistics unavailable`) → boot-build wait **TIMEOUT**, reload **skipped by design** (sending it would repeat run 1’s orphaning).
- 11:45:42 machine registry complete (483 machines); 11:45:45 harvest scan starts; 11:50:29 harvest complete (54,705/55,298). Progress was real: kernel CPU-time samples climb steadily (+170–240 CPU-s per ~37 s wall ≈ 5–6.5 cores busy throughout — see evidence excerpts), log size grows monotonically — **progressing, not wedged; just never finishing before the next stall**.
- 11:44–11:48 server output continues (statuses answered); from ~11:49:24 the server thread produces no output at all (`system stats` / `system cache info` sent, zero response lines; totals frozen).
- 11:53:28 watchdog: tick 180.26 s → crash report 11.53.42. Server-thread stack in that report: TIMED_WAITING in `BlockableEventLoop.managedBlock` ← sync chunk loads `[-196,656]`, `[-449,558]`, `[1249999,1249999]` (1–3 min elapsed) ← `Level.getBlockState` ← **`org.complexityanalyzer.resource.providers.PlantSimulator.ensurePlatform(PlantSimulator.java:414)`** ← `simulateAll` ← `FarmingSource.initialize` ← `SourceManager` (CA farming-source init, running on the server-thread executor). In plain terms: CA asked the server thread to synchronously generate/load far-away chunks for farm-platform simulation; chunk generation needing the server thread stalled with the server thread itself waiting, tick exceeded 180 s, watchdog killed the server.
- One foreign **light** JVM appeared at 11:48:59 (`pakku … export`, pid 818756 — not ours, not killed; gone by boot 2).
- Restore + boot 2 (see below) then ran clean under the same lock hold.

## Prototype verdicts (prediction → observed → recommendation)

**(a) CA-only (ATL removed) boots clean?**
Prediction: yes — CA only declares incompatibility with ATL’s presence; absent ATL it should load.
Observed: **yes, twice.** Run 1 `Done (100.848s)` 10:55:19 pid 758224; run 2 `Done (86.793s)` 11:23:10 pid 785518. Two sources each time: log `Done (` **and** process alive + answering console commands (`Engine State` replies). Note the engine itself only initializes ~34 s after Done — “Done” ≠ analysis started.
Recommendation: treat CA as bootable in a CA-only test instance; never infer engine readiness from Done.

**(b) Default-thread (8) full reload + exports complete without deadlock?**
Prediction (from brief order): reload after Done, poll to READY, then export.
Observed: **no on both counts.**
Reload: in run 1 reload ran during the boot build and **orphaned a compute thread** (`shutdownNow` failed, “will terminate with JVM”) while a second build started — two harvesting builds concurrently, exactly the conflict class CA’s mods.toml warns about with ATL. Reload is only safe once the engine reports READY (run-2 design), and READY never arrived.
Exports/READY at default threads: boot build still ANALYZING after 25 min (run 2 cap); it progressed through machine registry (483) and recipe harvest (54,705/55,298) but died in the next phase (farming plant simulation, above) at ~30 min into analysis. Run 1 died earlier under duplicate-build contention. Both deaths: watchdog tick >180 s during CA analysis.
Recommendation: **do not run CA at default `maxThreads=0` on this pack/box, and never reload while ANALYZING.** If CA value is wanted, prototype `maxThreads=1`–`2` (config-only change in a throwaway instance; see preference flag below) and wait for boot-build READY before any reload; also expect the 1M+-line DISTXFORM `RenderType` spam to shrink only if reflection scanning changes — it is inherent to this scan on a dedicated server.

**(c) Geoscan `normal` completes within 25 min or yields usable partial data?**
Prediction: start after exports, monitor to cap, stop cleanly.
Observed: **not testable — never started.** The server died during analysis in both runs, before exports, so geoscan was never sent. No geoscan database/status exists from this run; partial-data claim would be invented. (Geoscan itself loads/generates chunks by design; given run 2’s chunk-load stall in a much smaller CA phase, geoscan `normal` on this pack at default threads is unlikely to survive either — unproven, flagged as risk.)
Recommendation: only attempt geoscan inside the same reduced-thread prototype as (b), with the 25-min cap and `geoscan stop` on expiry.

**(d) Restored ATL-only set boots clean?**
Prediction: removing CA + restoring ATL 1.1.16 returns the verified build-027 set.
Observed: **yes.** After run 2: CA jar removed, ATL copied back, sha256 `05dea4e7…bba5` = zip-entry hash = expected; boot pid 823572 `Done` in log **and** alive, `save-all` + `stop` via stdin → **exit code 0**. Two independent sources agree (log Done + exit 0; jar hash + mods listing shows ATL present, CA absent).
Recommendation: the pack’s normal set is intact after a CA test; restore procedure (swap jars in a scratch instance) is safe and repeatable. Nothing was changed on main (no pin edits, no merges).

## Errors / anomalies (complete list)

1. Run 1 watchdog death 11:12:38 (tick 180.30 s); server thread in yammo structure-scan DFU encode. Contributing: duplicate CA builds (orphaned thread) + 8-thread saturation + DISTXFORM spam.
2. Run 2 watchdog death 11:53:28 (tick 180.26 s); server thread stalled in CA `PlantSimulator` sync chunk loads (see stack above).
3. Run 1 reload orphaned compute thread (`shutdownNow` failure) — see Timeline.
4. DISTXFORM spam: 630,771 (run 1) / 1,070,356 (run 2) lines, >97% `RenderType` from `Complexity-Compute-1`.
5. Yammo `Couldn't load structure …` errors ×6 per run during CA analysis (idas collectors_museum ×2, taxtg giant_jungle_tree, dungeons_arise keep_kayra/kisegi ×3) — server-thread time sinks under contention; absent as a theme in the clean ATL boot.
6. Harness v1 died on BrokenPipe after server death (traceback in run-1 tail); lock correctly released in `finally`, zombie java verified reaped before run 2. Fixed in v2 (dead-process guards) — run 2 handled the second death cleanly and continued to restore/boot.
7. Foreign light JVM (`pakku export`, pid 818756) appeared 11:48:59 during run 2; not ours, left alone, gone before restore boot.

What was **not** obtained (brief steps 2–3 partial): `system stats` numbers, `system cache info` report, all six exports, top-20 complex items, top-20 dangerous mobs, `analyze item` samples (netherite pick was computed but the command was never successfully sent), and geoscan (never started). Engine never reached READY, so none of these could legitimately be produced.

## Kernel-state evidence (start / mid / end; full samples in `evidence-excerpts.log`)

Method per addendum: at start/mid/end of long phases the harness sampled `pgrep -a java`,
`ps -o pid,ppid,stat,etime,time,pcpu,pmem`, truncated `pstree -aps <pid>` ancestry,
`/proc/<pid>/cmdline` + `cwd` symlink, `utime+stime` from `/proc/<pid>/stat`, an independent
`flock -n` probe, holder-file contents, MemAvailable, and run-log size/mtime.

- Run 2 start: lock acquired, holder `… server Xmx6G … pid=<harness>`; boot-just-started pid 785518, ancestry `… opencode-pty → bash → python3 ca_harness2.py → java @user_jvm_args.txt @libraries/…/unix_args.txt nogui`, cwd `/var/opencode-tmp/server-test-ca`, CPU 0.00 s at fork → 1,386.82 CPU-s by 11:23:49 (boot+init) → 8,594.04 CPU-s by 11:48:59 (last pre-death sample): monotonically increasing ⇒ progressing under load, not blocked-on-lock, not idle-wedged. `flock -n` probe exit 1 (HELD by us) at every sample.
- Run 1: same pattern (pid 758224; pstree ancestry through harness v1; flock probe HELD throughout; after death `pgrep` showed `[java] <defunct>` then EMPTY on re-check, holder absent, `flock -n` FREE — reaped + released, two sources).
- End of run 2: after-stop sample pid 823572 `poll=0`, `pgrep java: EMPTY`; final independent check 12:01:33: `NO_JAVA`, `LOCK_FREE`, holder absent, MemAvailable 12 GiB.

## Preference choices left to the user (not decided here)

1. **Permanent ATL-vs-CA swap in the pack** — product decision. Evidence for the user: CA-only boots but its default-thread analysis does not complete on this pack (two watchdog deaths, never READY, no exports); ATL-only set boots and stops cleanly (proven again post-restore).
2. **Repacked CA jar with the `alltheleaks` incompatibility stripped, plus `maxThreads=1`** — acceptability is the user’s call. Note stripping the declaration does not remove the underlying “multithreaded recipe harvesting conflicts” the declaration cites; run 1 showed CA’s own reload can orphan a harvesting thread even without ATL. My recommendation: before any repack decision, run one throwaway-instance prototype at `maxThreads=1` and `maxThreads=2` (config only, no repack needed for the test), require boot-build READY + all six exports + geoscan-stop behaviour, all under the heavy-JVM lock. Only if that passes cleanly is a repacked coexistence jar worth discussing.

## Committed artefacts (this directory; 2.4 MB total)

| File | Bytes | sha256 |
|---|---:|---|
| `SUMMARY.md` | — | (this file) |
| `crash-2026-12-14_11.13.14-server.txt` | 358,653 | `8c6fc8e2e8c2916557e7782b4a812708545c10c94f117266c940a23a3edfb726` |
| `crash-2026-12-14_11.53.42-server.txt` | 657,519 | `3581e4a7a598c3eeb7f3861715b729c5b9914dd181e900371ff44f31b2de2c06` |
| `cache/machine_registry.bin` | 4,114 | `5bd9d60830858f6c477e4f881878260cfe60929dd53a78d629a3a07c188e5d35` |
| `cache/recipe_graph.bin` | 1,123,496 | `9711893e4dbda3a610492ffb9339adfbf4b350f6aa5d69a59918dccc4a230cb8` |
| `config/complexityanalyzer-common.toml` | 3,368 | `35a9ccaf4d8cbf2cc3e96949653f1720e131cbf1826beddf994d555ad5281467` |
| `ca-run-excerpts.log` | 110,621 | `7f5ea6e55b534e5cf7c3c93b2d8330efac686a5100859a7ca7c842724630b62c` |
| `evidence-excerpts.log` | 88,856 | `f0cf60b9a020262d1ff181e52fdd87801598e3217206cb57509e285b72faba53` |
| `ca-results-run1.json` | 153 | `3425cee8d3dd87bb8072ca77c2f8cb607b056c02fe8f548c3eb7cad304d7b303` |
| `ca-results-run2.json` | 36,456 | `9ea7ca4b7fd9e08b8c95aa852e43ddecf6b807f116ad885d849b1330138d125b` |

Original artefact locations: cache → `server-test-ca/world/data/complexityanalyzer/`; config →
`server-test-ca/config/`; crash reports → `server-test-ca/crash-reports/`. Full raw logs
(202 MB + 247 MB) remain at `/var/opencode-tmp/ca-run.log` / `ca-run2.log` with evidence logs
`ca-evidence.log` / `ca-evidence2.log` — referenced, not committed. No pakku pins edited, nothing
merged, no PR opened; only this `analysis/complexity-analyzer/` directory is committed.
