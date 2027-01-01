# Suspect performance mods — stable-world client A/B matrix

Method: Mineaeronatics pre.8 client, fresh instance, matched online account, Java 21.0.13.1,
16 GB heap, `-XX:+UseZGC -XX:+AlwaysPreTouch -XX:+UseStringDeduplication -XX:-UseBASE64Intrinsics`,
1920x1080, shaders off, identical options, pre-built Create rig world restored fresh per arm,
same teleport/camera. Each arm waited through EMI/TMRV reload and settled (no `Can't keep up`, no
“Waiting for chunk”, stable chunk counts) before 3 F3 captures + 60 s JFR; alternating arm order
across suspects counterbalanced position drift. Reggadium 1.3-beta was present in every arm.
All measured arms exited rc=0 (except one pre-existing TMRV×ApprenticeCodex logout crash after
measurements completed; documented below).

## Consolidated results (present mean vs absent mean)

| Suspect | Order | FPS | p50 | p98 | p99.5 | F3 server ms | JFR ES | Render/Server user CPU% | Alloc rate MB/s (JFR) | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---|---:|---|
| Saturn 0.1.5 | A→B | 67.3 / 68.3 (−1.5%) | 91.7 / 85.3 (+7.4%) | 35.7 / 33.3 (+7.0%) | 30.3 / 27.3 (+11.0%) | 20.6 / 24.7 (−16.5%) | 4676 / 4721 (−1.0%) | 6.62/6.93 vs 6.93/4.12 | 3574 / 3670 (−2.6%) | **KEEP** (Medium) |
| AllTheLeaks 2.0.0 | B→A | 60.7 / 68.3 (−11.2%)* | 85.3 / 92.7 (−7.9%) | 34.3 / 35.3 | 29.7 / 32.3 | 29.7 / 21.4 (+38.6%)* | 5484 / 5744 (−4.5%) | 6.82/6.78 vs 6.78/3.69 | 3483 / 3751 (−7.1%) | **KEEP** (Low–Medium) |
| Immersive Optimization 0.3.1 | A→B | 71.0 / 69.0 (+2.9%) | 88.7 / 84.3 (+5.1%) | 34.7 / 35.0 | 30.7 / 31.7 | **23.0 / 34.7 (−33.7%)** | 4695 / 5716 (−17.9%) | 6.74/6.73 vs 6.73/5.46 | 3631 / 3888 (−6.6%) | **KEEP** (High server / Medium client) |
| ImmediatelyFast `experimental_screen_batching` true vs false | B→A | 67.0 / 70.0 (−4.3%) | 81.0 / 90.0 (−10.0%) | 34.3 / 33.0 | 29.3 / 27.7 | 34.5 / 34.9 | 5993 / 6058 (−1.1%) | 6.82/7.10 vs 6.82/6.46 | 4169 / 4265 (−2.3%) | **KEEP jar; set config false** (Low–Medium) |
| Dynamic Surroundings 0.4.9 | A→B | **69.7 / 78.7 (−11.4%)** | 89.0 / 95.3 (−6.6%) | 36.0 / 35.7 | 32.3 / 31.0 | 35.9 / 33.9 (+6.1%) | 5348 / 5351 (−0.1%) | 6.83/6.85 vs 6.85/5.57 | 4085 / 4315 (−5.3%) | **REMOVE** (Medium) |
| EntityCulling 1.12.3 | B→A | **69.7 / 57.3 (+21.5%)** | 85.7 / 82.0 (+4.5%) | 35.7 / 26.0 (+37.2%) | 33.0 / 22.3 (+47.8%) | 20.2 / 21.4 (−5.6%) | 5217 / 3976 (+31.2%; Cull 809 vs 2) | 6.52/7.13 vs 7.13/3.62 | 3840 / 3518 (+9.2%) | **KEEP** (High) |
| AsyncParticles 21.1.4.14 | A→B | 72.3 / 68.0 (+6.4%) | 90.3 / 82.0 (+10.2%) | 35.7 / 36.3 | 32.0 / 31.3 | **21.6 / 25.7 (−15.9%)** | 5070 / 5614 (−9.7%) | 6.87/6.91 vs 6.91/3.59 | 3885 / 3734 (+4.1%) | **KEEP** (Medium) |

\* AllTheLeaks present-arm dip came from one 45.7 ms server-tick shot with a world-state jump;
other two present shots matched absent; JFR CPU flat, ES −4.5%, Cull ES −11.4%, alloc −7.1% →
no confirmed harm, low confidence (ABBA repeat advisable).

**ImmediatelyFast GUI scene (inventory+EMI, 2 shots):** HUD FPS 13.5 true vs 14.5 false; p50
51.0 vs 53.0; p98 28.5 vs 31.0; p99.5 24.0 vs 27.5 → experimental batching shows no gain; set false.

**EntityCulling deviation:** pure jar removal fails boot because shipped `nowheel 2.1.1` hard-requires
`entityculling [1.11.2,)` and injects into its classes. Absent arm kept the jar with EntityCulling's
own config switches `skipEntityCulling=true`, `skipBlockEntityCulling=true`, `tickCulling=false`;
F3/CullThread (2 vs 809 ES) verified culling functionally off. Keep jar forced by dependency.

Not tested here: server-only suspects C2ME/Sable substeps/TryItOut/ServerCore (need dedicated-server tick rig);
SSRD sub-level config (needs airship/sub-level scene); LMFT (verified needed), Vista/Veil Bonk (already removed).

Caveats: single sequential present/absent pair per suspect with alternating order (no per-suspect
ABBA repeat), n=3 F3 captures over 60 s, one JFR 60 s per arm; GPU telemetry non-diagnostic;
Dynamic Surroundings present shot3 gained rendered entities (6 vs 0) and present arm ran first yet
was slower; remove only if ambience is not required. Evidence screenshots/summary/JFR retained in
benchmark archive.

## Changes in this PR
- Removed Dynamic Surroundings 0.4.9 from `pakku.json`/`pakku-lock.json` (client+server refs).
- Set `experimental_screen_batching=false` in `side-overrides/client/config/immediatelyfast.json`
  (local override; notice + checksum updated).
- Kept Saturn, AllTheLeaks, Immersive Optimization, EntityCulling, AsyncParticles, Reggadium enabled.
