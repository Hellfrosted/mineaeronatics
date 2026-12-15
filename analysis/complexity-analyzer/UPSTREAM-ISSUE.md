# Complexity Analyzer 0.9.6-alpha-1.21.1 — issue details pack (draft for maintainer filing)

Pack: Mineaeronatics, NeoForge 21.1.266, Minecraft 1.21.1, 634 mods, dedicated server,
Xmx6G (test instance), OpenJDK 25.0.5.1, 10-core host, `max-tick-time=180000`.
CA jar sha1 `a15962bd9ef1f02707ac2d452a4c4fb5b590fe8c`. AllTheLeaks removed in all runs
(CA declares it incompatible; not present). Full evidence: `SUMMARY.md` in this directory;
crash reports referenced by filename below are committed alongside it.

## 1. Reload during initial build orphans a compute thread

At `system reload` issued ~12 s into the boot build (after `Starting full build on 8 threads…`):
`ComputePool did not terminate gracefully. Forcing shutdownNow…` then
`1 worker threads still active after shutdown (Compute: 1, ForkJoin: 0) — will terminate with JVM`,
then `RELOAD Phase 3: Restart` starts a second build while the orphaned thread keeps harvesting.
Two concurrent builds then contend for the remaining ~17 min until watchdog death.
Expected: reload queues behind / cleanly cancels the running build, or refuses while ANALYZING.

## 2. Server-thread sync worldgen probes stall the tick (>180 s) at 1, 2 and 8 threads

Resource-source initialization periodically executes chunk/biome generation **on the server
thread executor** (`managedBlock` waits on `getChunk` → `structure_starts`/`full` stages that
themselves need the server thread), exceeding the 180 s hang-watchdog in four separate runs:

- 8 threads: `PlantSimulator.ensurePlatform` → `Level.getBlockState` → sync chunk loads
  (crash `crash-2026-12-14_11.53.42-server.txt`).
- 1 thread (warm cache): server thread in C2ME DFC density-function noise sampling ← biome
  sampling after MobDropSource init (crash `crash-2026-12-14_12.33.12-server.txt`).
- 1 thread, geoscan-only: watchdog 180.17 s starting ~immediately after `geoscan start normal`
  (crash `crash-2026-12-14_13.10.14-server.txt`); geoscan never emitted one status line.
- 8 threads + reload: server thread in yammo structure-scan DFU encode (crash `…_11.13.14-…`).

Progress between stalls is real (483 machines; 54,705/55,298 recipes harvested; all sources
initialize), but any single probe can consume a whole 180 s tick budget.

## 3. Heap OOM in finalization immediately after READY (Xmx6G)

At `maxThreads=2` with warm cache the engine reached `Engine State: READY`
(Items with recipes: 30459 · Total recipes: 54668 · Base resources: 0), then within seconds:
`Description: Exception in server tick loop — java.lang.OutOfMemoryError: Java heap space`
(crash `crash-2026-12-14_13.19.03-server.txt`), shutdown hung unloading 841+650 chunks,
watchdog crash `…_13.24.27-server.txt`. Commands sent after READY (`system stats`, exports)
never executed. Heap at 86% after GC was already logged minutes earlier. Is 8G+ sufficient
headroom expected, or is finalization leaking/holding the graph + chunk structures together?

## 4. Dedicated-server log spam from reflection scan

Machine-registry reflection scanning on a dedicated server repeatedly attempts client-only
classes: 630,771 (run 1) and 1,070,356 (run 2) lines of
`RuntimeDistCleaner/DISTXFORM: Attempted to load class net/minecraft/client/renderer/RenderType
for invalid dist DEDICATED_SERVER` (>97% one class), from `Complexity-Compute-N` threads.
Near-zero in cache-warm runs (233/402 lines), so it is the cold registry scan path.

## 5. `Base resources: 0` at READY

With 64,185 items / 54,668 recipes analyzed, status reports zero base resources — every item
appears rooted in drop/farm/loot/trade sources. On a pack this coarse, complexity scores for
gated items reachable by drops/trades will be systematically underpriced. Intended?

## 6. Geoscan unusable on this pack/worldgen stack

`geoscan start normal` (32 chunks/biome default) watchdog-killed the server before the first
status response (see §2). `cabin/latest.cabin` created so far only holds
`{"scanPhase":"RECONNAISSANCE"}` geo-data from analysis-phase chunk scans, 0 dimensions loaded.

## Reproduction sketch

Dedicated server, CA-only (no AllTheLeaks), ≥600-mod NeoForge 1.21.1 pack, Xmx6G,
`maxThreads` 0/1/2, wait for `Starting full build…`, then poll `complexity system status`
every ~30 s. Cold: dies in machine-registry/farming probes (§2/§4). Warm cache (run once to
3810+ recipes harvested): reaches READY @2 threads, then OOM (§3).

## 7. Simulation percent semantics (post-hoc decode, 2026-12-14)

Decoding `universal_loot.bin` after the runs: some `percent` attachments exceed 1000%
(e.g. `netherexp:wraithing_flesh` 1266.6% in archeology tables vs 0.1075 expected count
per activation computed analytically from the jar loot table). If percent means expected
count×100 across multi-roll tables this is explainable, but archeology brush rolls make
the gap ~100×. Clarifying the exact normalization (per activation? per simulation batch?
per roll?) would help pack authors trust the numbers. Related: mob `avgYield` values
above 10 for several bosses (e.g. 95.99) suggest the same normalization question.
