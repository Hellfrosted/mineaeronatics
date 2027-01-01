# Server-side suspect performance mods — stable-world A/B matrix

Method: current pre.9 dedicated server build (Java 21.0.13.1, 8 GB G1, NeoForge 21.1.269,
prebuilt 22-dimension world with scripted barrier pen restored fresh per arm, view 12 /
simulation 8, pause-when-empty-seconds=0, no client). Each arm: boot to `Done`, 16 s settle,
30 s idle spark profile, scripted forceload + 196 pigs at fixed pen coordinates, 12 s settle,
30 s loaded spark profile, `spark tps` tick durations, `save-all flush`, clean `stop` rc=0.
Spark profiles parsed for Server-thread active time and target method self/inclusive samples.
Alternating arm order across suspects. All 18 arms booted, measured and exited rc=0; 0 ERROR
lines; only 2 startup `Can't keep up` per arm during world load; no warnings from removed mods.

## Results (present/baseline vs absent/variant)

| Suspect | Order | Boot s | Idle tick med/p95 ms | Pigs tick med/p95 ms | Server active ms idle/pigs | Headline | Verdict |
|---|---|---:|---|---|---|---|---|
| **Sable** `sub_level_substeps_per_tick` 2→1 | 2→1 | 180.1/181.8 | 12.4/17.4 vs 12.4/22.1 | 9.8/13.3 vs **8.4/11.6** | 13816/7380 vs 14500/**5368** | `Rapier3D#step` 1876→1320 ms idle (−29.6%), 1136→872 pigs (−23.2%); `ServerSubLevelContainer#tick` 3364→2796 / 1548→1184 ms | **SET 1** (accuracy tradeoff; official range 1–10) |
| **C2ME** present vs absent | B→A | 175.6/173.3 | 12.4/22.9 vs 12.2/18.0 | 10.1/14.0 vs 9.5/13.2 | 13432/6948 vs 13560/6356 | No idle/pigs tick win in a prebuilt stable world; chunk gen/IO/net value not exercised without players | **KEEP** (no change; alpha value is load-time) |
| **TryItOut** present vs absent | A→B | 177.7/174.9 | 13.2/20.8 vs **11.3**/23.9 | 10.2/13.1 vs **8.8**/12.7 | 14776/6956 vs 13904/6624 | `DimensionDataStorage#…tryitout$testCopy` ~340 ms self/30 s present vs 0 absent; ~1.4–1.9 ms/tick (~12–14%) overhead | **REMOVED** (owner decision 2027-01-01; 0.3.1-beta was already latest, overhead not worth the pocket test room) |
| **ServerCore** present vs absent | B→A | 175.9/178.6 | **12.8**/22.8 vs 26.0/45.3 | **10.2**/13.8 vs 25.7/32.4 | 15608/7092 vs 20936/18436 | Massive tick win; remove would roughly double tick time | **KEEP** (High) |
| **Immersive Optimization** present vs absent | A→B | 177.5/178.5 | **11.0**/19.1 vs 12.5/23.6 | **9.6**/13.8 vs 10.3/14.6 | 13640/6456 vs 14876/6872 | −1.5 ms idle / −0.7 ms pigs median; matches client integrated-server result | **KEEP** (High) |
| **ModernFix** present vs absent | B→A | **177.4** vs 321.6 | **11.2**/18.5 vs 11.8/20.7 | **9.7**/12.4 vs 10.5/15.9 | 14824/6320 vs 15204/7508 | Without ModernFix boot takes +144 s and tick is worse | **KEEP** (Critical) |
| **Saturn** present vs absent | A→B | 180.1/178.7 | 11.9/20.5 vs 12.0/20.4 | 10.1/14.3 vs 9.5/13.3 | 16236/6444 vs 15148/6116 | Server tick neutral/slightly worse present; client matrix showed p50/tail wins | **KEEP** (combined with client evidence) |
| **AllTheLeaks** present vs absent | B→A | 177.3/176.9 | 12.4/22.0 vs 12.0/20.5 | 10.3/13.5 vs 9.6/14.1 | 15112/7012 vs 15068/6376 | Slight/noisy tick difference; no confirmed harm | **KEEP** |
| **Lithium** present vs absent | A→B | 176.8/179.1 | **11.1**/17.3 vs 11.9/24.9 | **9.7**/13.5 vs 10.6/14.0 | 15096/6968 vs 15608/6692 | Better idle/pigs med and idle p95 | **KEEP** (Medium) |

Notes:
- "Active ms" = Server-thread total spark samples minus `Unsafe#park`; 30 s profile windows.
- TryItOut's overhead is real and expected from its `DimensionDataStorage#computeIfAbsent`/`get`
  mixin; content is a pocket test room with `displayTest=MATCH_VERSION` (must stay consistent
  client+server); after measuring ~1.4–1.9 ms/tick overhead and confirming 0.3.1-beta was already
  the latest beta, the owner chose to remove the mod from both client and server.
- C2ME's known benefits are chunk generation/loading/IO/net under active players; a prebuilt
  stable world with no players cannot show that and only shows its small overhead; keep.
- Sable substeps=1 halves physics step/event cost and cuts 196-pig tick med/p95 ~14%, but is an
  accuracy tradeoff (Sable default 2). Tracked override sets only
  `sub_level_substeps_per_tick = 1` and `sub_level_storage_pruning = false`; revert to 2 if
  contraption stability issues appear.
- Caveats: single present/absent pair per suspect with alternating order (no per-suspect ABBA),
  one 30 s spark profile per phase, 196 scripted pigs, no real player client; boot times on same
  host; profiles/screenshots retained in benchmark archive.

## Tool fixes included
- `tools/packtools.lua` LuaJIT port of `build-server-zip`:
  - fix `tonumber((…:gsub(…)))` multi-return bug that crashed after installing NeoForge;
  - add `curl -g` (`--globoff`) so Modrinth filenames containing `[`/`]` download correctly;
  - restore generated `server.properties` defaults to `view-distance=12` / `simulation-distance=8`
    (matching SERVER-INSTALL and the pre-#97 builder; Lua port had reverted to 8/6).
  Verified by building the pre.9 server archive end-to-end (561 server mods, 1,441.2 MB).


## Remaining server performance mods (pre.11 stable-world A/B pairs, 2027-01-01)

Same method (prebuilt pen world restored fresh, 196 pigs, 30s idle/pigs spark profiles, 30s
JFR window via spark, plus `jcmd GC.run`/`GC.heap_info` + VmRSS snapshots at idle and pigs;
alternating order). All valid arms rc=0, 0 ERROR, 2 startup `Can't keep up`.

| Suspect | Order | Boot s | Idle tick med/p95 ms | Pigs tick med/p95 ms | Heap idle/pigs MB | RSS idle/pigs MB | Verdict |
|---|---|---:|---|---|---|---|---|
| **FerriteCore** 7.0.3 | absent→present | **FAIL** / 173.1 | — / 10.1/20.0 | — / 8.3/12.4 | — / 2927/2783 | — / 10476/10631 | **KEEP (required for boot)** — removing jar fails registry init with unbound block/block-entity keys; present boots/tick normal |
| **Krypton** 0.2.28.1 | present→absent | 180.6/179.6 | 11.3/20.3 vs 11.2/21.4 | 7.9/11.0 vs 7.8/11.6 | 2936/2784 vs 2929/2785 | 10445/10481 vs 10453/10520 | **KEEP** — no measurable singleplayer/no-traffic delta; network stack optimization needs player traffic |
| **AI Improvements** 0.5.3 | present→absent | 179.3/180.9 | 10.2/17.8 vs 10.4/21.3 | 8.5/11.8 vs 8.2/12.2 | 2931/2785 vs 2929/2783 | 10447/10478 vs 10420/10476 | **KEEP** — idle p95/active idle better present (−11% active ms), pig median noise; no harm |
| **Redirected** 2.0.1 | absent→present | 179.3/179.2 | 10.9/18.7 vs 11.1/23.8 | 8.7/11.4 vs 8.5/11.8 | 2923/2783 vs 2941/2782 | 10449/10535 vs 10497/10526 | **KEEP** — neutral in stable world, no harm; redirect optimizations target specific mods |
| **RandomOptimization** 1.8.0 | present→absent | 178.3/180.1 | 12.5/20.0 vs 11.9/20.8 | 8.1/11.5 vs 8.2/10.7 | 2925/2787 vs **2807/2662** | 10401/10488 vs 10508/10541 | **KEEP** — removes ~118–125 MB live heap absent, but present provides structure-locate/pack-lookup optimizations and lazy_dfu=false is pinned; RSS equal; no tick benefit in stable world |

Not covered by this stable prebuilt-world matrix (no player/chunk-gen/network/worldgen/UI path):
Krypton/Krypton FNP network effects, Chunksmith pregen/LOD, Structurify/SGI/structure layout worldgen,
FastWorkbench/FastFurnace/FastSuite recipe load, NERB/Clumps/Online Emotes/TabTPS/Packet Fixer/AsyncLogger
UI/content/logging, Observable profiling, Mods Optimizer discovery; C2ME value is also load-time. No
changes proposed for these without targeted workloads.
