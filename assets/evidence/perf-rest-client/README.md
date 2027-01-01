# Remaining client performance mods — stable-world A/B (pre.11)

Method: Mineaeronatics pre.11 client, fresh instance, matched online account, Java 21 16G ZGC +
AlwaysPreTouch + StringDedup −UseBASE64Intrinsics, 1920x1080, shaders off, prebuilt rig world
restored fresh per arm, same teleport/camera, EMI/TMRV reload + settle gate (no `Can't keep up`,
no “Waiting for chunk”, stable chunk/BE counts), 3 F3 captures + 60 s JFR per arm, clean exit rc=0,
alternating order per suspect. All arms verified jar presence/absence (603 vs 602 jars).

| Suspect | Order | FPS p/a | p50 p/a | p99.5 p/a | F3 alloc MB/s p/a | F3 Mem MB p/a | JFR ES p/a | Render/Server user% p/a | JFR alloc MB/s p/a | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| **BadOptimizations** 3.0.3 | A→B | 73.7 / 67.0 (+10.0%) | 90.7 / 79.7 | 31.3 / 28.3 | 425 / 497 (−14.5%) | 10866 / 11659 | 5132 / 4796 | 6.71/3.73 vs 6.71/4.56 | 3493 / 3729 | **KEEP** (provisional Low–Med; high shot variance, cold-start confound) |
| **ModernFix** 5.29.2 | B→A | **78.0 / 50.3 (+55.0%)** | **92.7 / 57.0** | **34.3 / 2.7** | 558 / 1182 (−52.7%) | 11161 / 16301 (absent 99% full) | 4322 / 6014 | 6.75/3.26 vs 6.79/3.73 | 3491 / 6013 (−42%) | **KEEP (High)**; absent menu 144.7 vs 91.7 s, world resources 204.4 vs 153.5 s, EMI 236.8 vs 117.6 s, join 416.3 vs 253.8 s; shot1 collapsed to 22 fps / 100 ms server tick / 16.3 GB heap |
| **ImmediatelyFast** 1.6.16 (jar) | A→B | 76.7 / 80.7 (−5.0%) | 94.3 / 102.3 (−7.8%) | 34.3 / 34.3 | 547 / 619 (−11.7%) | 11982 / 11776 | 5227 / 4749 | 6.72/3.08 vs 6.71/3.40 | 3749 / 3578 (+4.8%) | **KEEP jar** with shipped `experimental_screen_batching=false`; no in-world gain measured (slight negative within noise), GUI/HUD-screen benefit not exercised in this in-world scene (Low–Med) |
| **FerriteCore** 7.0.3 | B→A | 76.7 / **boot hang** | 91.3 / — | 34.3 / — | 589 / — | 13565 / — | 5301 / — | 6.54/3.26 vs — | 3870 / — | **KEEP (required)**; removing jar hangs NeoForge loading 2/7 with PAPI mixin `putapluginit.ferritecore.table.FastMap.with(...)` NPE (`papi$globalTable is null`) — same class of registry/boot failure as the server-side test |
| **Krypton** 0.2.28.1 | A→B | 73.3 / 69.3 (+5.8%) | 89.0 / 89.0 | 32.3 / 32.0 | 532 / 528 (+0.8%) | 11543 / 11996 | 5696 / 5720 | 6.75/3.30 vs 6.66/3.72 | 3849 / 4010 (−4.0%) | **KEEP** (neutral/no risk; loopback singleplayer has no network path; 0 `kfnp` ES frames; network benefit needs multiplayer traffic) |

Notes:
- FerriteCore's absent client arm never reached title (hang at loading 2/7; killed after >6 min); no absent F3/JFR/heap values claimed; present arm clean (GC 0.224 ms/21 pauses, post-GC ZHeap used 10982M/16384M, Metaspace used 1007225K). Server-side absent arm also failed registry init (unbound keys) — FerriteCore is runtime-required despite no declared mandatory dependency.
- ImmediatelyFast in-world A/B used `experimental_screen_batching=false` both arms; jar batching was active (JFR `BatchingBuffers.runBatched` stacks) but 3-shot in-world FPS/p50 showed no gain; GUI/inventory/EMI screen scene was not retested jar-absent, so the stable HUD/font/map batching value remains unproven here. No pack change (jar kept, experimental flag false from PR #101).
- BadOptimizations: present FPS/p50/alloc/server-tick better but 3 shots have high variance and first-arm cold-start confound; JFR Server user CPU −0.83pp; provisional keep.
- Krypton: no singleplayer win claimed/needed; zero-risk keep; network effects untested without real traffic.
- Caveats: single pair per suspect (no per-suspect ABBA), n=3 F3 + one 60 s JFR per arm, GPU telemetry non-diagnostic; screenshots/summary/JFR retained in benchmark archive.

Server-side remaining results (FerriteCore required, Krypton neutral, AI Improvements/Redirected/RandomOptimization kept) are in `assets/evidence/server-suspects/README.md`; Sable pruning F→T→T→F is in `assets/evidence/sable-pruning/README.md`.
