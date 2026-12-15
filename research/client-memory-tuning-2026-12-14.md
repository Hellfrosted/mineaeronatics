# Client memory tuning — 2026-12-14

Status: COMPLETE. No lever won — pristine baseline reaches the atlas at true 6G (once heap is actually applied; see launch bug below). Nothing shipped, no branch; this report is the deliverable and is uncommitted.

> Raw evidence: `/var/opencode-tmp/client-tune-backup/` (per-arm `logs/<arm>-latest.log`, `.out`, `.heapinfo.log`, pristine copies, `static-footprint-all.csv`, `merged-footprint.csv`, `distinct-models.csv`). Boots ran 19:27–22:03 PST 2026-12-14 behind the mob-spawn and density flock holders, one heavy JVM at a time, each boot's JVM reaped afterward.

- Instance: `/var/opencode-tmp/client-test-029/` (build-029, mods at HEAD~ except two datapack overrides; `-Xms512M`, username PackPilot via `/var/opencode-tmp/client_tune_gate.py`, launch pattern from `client_gate_029.py`, `xvfb-run -a`, llvmpipe).
- Host: 19 GiB RAM, no swap. RAM protocol: `flock -w 5400` on `/tmp/opencode/mineaeronatics/heavy-jvm.lock` per boot, holder file written, boot only if `pgrep java` empty and MemAvailable >= Xmx+3 GiB.
- Reframe (coordinator addendum): judged at **Xmx6G first** (end-user viability), not 8G. Arms: baseline, BBE jar removed, Fusion jar removed (no config toggle exists — see below), ModernFix toggles one at a time, EntityCulling tickCulling off, then combined lever at 6G, then combined at 10G for heap-headroom evidence. Stop at first arm reaching textures-atlas/title.

## Prior evidence (pre-existing, not this run)

- Build-029 client OOM at both 8G and 10G during ModelBakery resource reload: `[BBE-Logger] Resource reload future completed exceptionally / java.lang.OutOfMemoryError: Java heap space at ModelBakery.wrapOperation$...$stitch$loadModel -> bakeModels` (16:41:39 in the pre-existing `latest.log`), after `ModernFix: Dynamic model bakery loading finished, with 5248 permanent top level models` (16:40:57). Synchronous work queue completed exceptionally in 3.614 min. **Caveat found this pass: those "8G/10G" boots were launched via the same launcher-lib gate whose `jvm_arguments` are silently dropped — effective heap was ~3960 MB (see launch bug). Treat prior heap labels as unverified.**
- Animation's build-016 client passed at 8G. Veil Bonk / Iris Bonk load cleanly already proven — this pass is purely memory.

## Lever inventory (checked before boots)

- **BBE** (`bbe-neoforge-1.3.4+mc1.21.1.jar`): static footprint zero models/blockstates/textures (106 classes, 0.17 MB) — if it contributes, mechanism is code-side retention/retained block-entity renderers, not asset volume. Its logger wraps the reload exception.
- **Fusion** (`fusion-1.3.17-neoforge-mc1.21.1.jar`): **no config file exists** in the instance `config/` and no config-backed connected-textures toggle in the jar (lang file has no such option; connected textures are driven per-resource-pack by model/texture metadata). Closest faithful test of "Fusion baking is the hog" is jar removal for one boot. If that lever wins, the shipped equivalent is a mod-removal decision, not a config override — flagged as such, nothing removed from the pack by this pass.
- **ModernFix** (`modernfix-mixins.properties`, tracked at `overrides/config/modernfix-mixins.properties`): user overrides already `mixin.perf.dynamic_resources=true`, `mixin.perf.faster_item_rendering=true`. Model-bake related toggles tested one at a time: `model_optimizations=false`, then `dynamic_resources=false`, then `compact_entity_models=false`.
- **EntityCulling**: no config in pristine instance (`config/entityculling.json` absent; mod generates it on first boot, default `tickCulling=true` per examples). Arm seeds it from a known-good example (`run/candidate-intake/candidate-194-2hndogsu/client/config/entityculling.json`, configVersion 9) with only `tickCulling:false` changed. Static footprint zero models (49 classes) — tick culling is runtime behavior, unlikely to affect bake-phase heap; tested last per brief.
- **MoreCulling**: `config/moreculling.toml` already present (CHECK leaves mode, etc.); not a lever in this pass.

## Top-50 memory contributors (static-proxy, measured 2026-12-14)

Method (static-proxy; no per-mod heap histogram was captured — see inference note):
678 jars in `/var/opencode-tmp/client-test-029/mods/` (1.7 GB total). Per jar via `zipfile` listings: jar size, `.class` count, `assets/<ns>/blockstates/*.json` count, blockstate **variants** (`len(variants)` + multipart entries, parsed JSON), `assets/<ns>/models/**/*.json` count, distinct model locations referenced from blockstates (`"model": "..."` strings, union per jar/namespace), texture PNG count + uncompressed bytes, entity-model subset, `data/**/*.json` count, native lib presence.
Rank score `bake_units = variants + model_jsons` (static proxy for retained baked-quad volume at the ModelBakery phase where the OOM occurs). Totals: **531,510 blockstate variants, 156,804 model JSONs, 35,053 blockstate files, 78,664 textures, 97,533 distinct referenced model locations (union by namespace)** across all jars.

Attribution caution (important): ModernFix reported only **5,248 permanent top-level models**, far fewer than 97.5k distinct referenced locations. The permanent set is evidently a filtered subset (models the dynamic bakery keeps resident vs. lazily loaded / shared / not-yet-registered). So the ranking below is a **static-proxy correlation** with bake load, *not* a literal attribution of the 5,248. The dominant mechanism column is likewise inferred from asset mix. Dynamic evidence from this pass is limited to per-arm peak RSS + periodic `jcmd GC.heap_info` snapshots (no histogram — a safepoint histogram during bake was judged too disturbing; marked as not checked).

| # | Jar | MB | Classes | Blockstates | Variants | Model JSONs | Distinct ref models | Textures (MB) | Mechanism (static-proxy) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `rechiseled-1.3.0-neoforge-mc1.21.jar` | 13.9 | 136 | 4047 | 59432 | 15451 | 11394 | 718 (0.8) | blockstate-variant baked models |
| 2 | `handcrafted-neoforge-1.21.1-4.0.3.jar` | 7.1 | 81 | 267 | 60921 | 12394 | 12016 | 1009 (1.3) | blockstate-variant baked models |
| 3 | `createfood-neoforge-1.21.1-3.2.0.jar` | 12.6 | 349 | 1987 | 66442 | 6737 | 3861 | 2175 (2.1) | blockstate-variant baked models |
| 4 | `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar` | 18.7 | 968 | 1440 | 40873 | 11175 | 7143 | 4221 (3.8) | blockstate-variant baked models |
| 5 | `chipped-neoforge-1.21.1-4.0.2.jar` | 15.0 | 62 | 6981 | 20500 | 16832 | 9827 | 12311 (4.3) | blockstate-variant baked models |
| 6 | `trafficcraft-neoforge-1.21.1-beta-1.2.0+4.jar` | 4.9 | 243 | 1342 | 24003 | 5419 | 5329 | 1056 (1.2) | blockstate-variant baked models |
| 7 | `mcw-roofs-2.3.2-mc1.21.1neoforge.jar` | 1.8 | 23 | 605 | 18812 | 2683 | 2041 | 32 (0.0) | blockstate-variant baked models |
| 8 | `bits_n_bobs-2.3.5.jar` | 2.4 | 395 | 150 | 14245 | 651 | 442 | 407 (0.3) | blockstate-variant baked models |
| 9 | `Design-n-Decor-1.21.1-2.2b.jar` | 6.3 | 166 | 846 | 10451 | 3123 | 1642 | 2513 (2.5) | models + textures |
| 10 | `dawnoftimebuilder-neoforge-1.21.1-1.6.8.jar` | 3.4 | 200 | 638 | 10478 | 2501 | 1817 | 527 (0.6) | blockstate-variant baked models |
| 11 | `pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar` | 2.0 | 324 | 101 | 12378 | 370 | 229 | 43 (0.1) | blockstate-variant baked models |
| 12 | `extradelight-2.7.2.jar` | 11.6 | 620 | 843 | 7705 | 3947 | 2213 | 2037 (7.6) | models + textures |
| 13 | `another_furniture-neoforge-4.0.3.jar` | 2.4 | 82 | 177 | 9325 | 1629 | 1355 | 1223 (0.5) | blockstate-variant baked models |
| 14 | `create-1.21.1-6.0.10.jar` | 19.1 | 2692 | 643 | 8231 | 2684 | 1459 | 1293 (2.7) | models + large code/data |
| 15 | `garnished-2.1.9.2+1.21.1-neoforged.jar` | 3.7 | 426 | 707 | 7580 | 2606 | 1432 | 809 (0.4) | blockstate-variant baked models |
| 16 | `mcw-mcwwindows-2.4.2-mc1.21.1neoforge.jar` | 1.3 | 39 | 328 | 8030 | 1887 | 1491 | 164 (0.0) | blockstate-variant baked models |
| 17 | `BetterNether-21.0.34.jar` | 26.8 | 608 | 680 | 6459 | 2382 | 1517 | 1223 (1.2) | blockstate-variant baked models |
| 18 | `Quark-4.1-490.jar` | 13.8 | 980 | 809 | 5646 | 2542 | 1417 | 997 (3.9) | blockstate-variant baked models |
| 19 | `tfmg-1.21.1-1.3.3a-community.jar` | 5.6 | 783 | 466 | 5746 | 2307 | 1031 | 928 (1.2) | blockstate-variant baked models |
| 20 | `createdeco-2.1.3.jar` | 3.3 | 62 | 389 | 6239 | 1359 | 893 | 589 (0.5) | blockstate-variant baked models |
| 21 | `createframed-1.21.1-1.8.2.jar` | 2.9 | 35 | 569 | 5101 | 2025 | 1364 | 902 (0.5) | blockstate-variant baked models |
| 22 | `electroenergetics-1.21.1-1.1.4.jar` | 4.8 | 564 | 96 | 6027 | 627 | 265 | 194 (0.4) | blockstate-variant baked models |
| 23 | `supplementaries-1.21.1-4.1.6-neoforge.jar` | 13.9 | 1253 | 291 | 3984 | 1851 | 1334 | 1214 (1.7) | models/blockstates |
| 24 | `create_train_parts-0.6.1-1.21.1-6.0.10-281.jar` | 1.3 | 168 | 21 | 4932 | 476 | 48 | 12 (0.0) | blockstate-variant baked models |
| 25 | `create_dual_guage_track-2.0.1-neoforge-1.21.1.jar` | 1.0 | 62 | 35 | 4354 | 854 | 616 | 35 (0.2) | blockstate-variant baked models |
| 26 | `trainutilities-neoforge-3.1.0.jar` | 5.1 | 49 | 64 | 4308 | 672 | 589 | 420 (1.8) | blockstate-variant baked models |
| 27 | `refinedstorage-neoforge-2.0.9.jar` | 4.4 | 1508 | 352 | 4028 | 781 | 279 | 684 (1.7) | blockstate-variant baked models |
| 28 | `srtg-1.0.1+1.21.1-neoforge.jar` | 16.7 | 158 | 162 | 2213 | 2453 | 2021 | 404 (0.7) | native libs + models |
| 29 | `create_engines-2.9.0-1.21.1.jar` | 4.9 | 983 | 90 | 3941 | 693 | 419 | 108 (0.2) | models/blockstates |
| 30 | `displaydelight-1.7.0.jar` | 1.1 | 44 | 399 | 3553 | 959 | 562 | 326 (0.2) | models/blockstates |
| 31 | `bountifulfares-neoforge-1.21.1-3.1.2.jar` | 8.3 | 416 | 331 | 3059 | 1277 | 731 | 932 (0.5) | models/blockstates |
| 32 | `mythicupgrades-neoforge-1.21.1-5.1.1.jar` | 2.2 | 112 | 232 | 2320 | 1880 | 432 | 333 (0.1) | models/blockstates |
| 33 | `VanillaBackport-neoforge-1.21.1-1.2.2.jar` | 63.9 | 814 | 259 | 2854 | 1136 | 550 | 631 (0.3) | models/blockstates |
| 34 | `create_geology-6.0.2-neoforge-1.21.1.jar` | 4.4 | 1189 | 325 | 2501 | 1329 | 617 | 666 (0.4) | models/blockstates |
| 35 | `sta-0.7.0.jar` | 11.9 | 781 | 91 | 2340 | 1461 | 995 | 270 (2.3) | models/blockstates |
| 36 | `alexscaves-2.0.10.jar` | 74.9 | 1340 | 354 | 2342 | 1284 | 645 | 1263 (1.8) | models/blockstates |
| 37 | `pipeorgans-0.9.2.2+1.21.1.jar` | 7.1 | 344 | 49 | 2820 | 746 | 492 | 101 (0.1) | models/blockstates |
| 38 | `deep_aether-1.21.1-1.1.5.1.jar` | 46.2 | 375 | 304 | 2285 | 1184 | 631 | 439 (0.6) | models/blockstates |
| 39 | `SkyLands-Reimagined-NeoForge-1.21.1-v0.9.5.1.jar` | 25.6 | 410 | 263 | 2113 | 1084 | 481 | 485 (0.7) | models/blockstates |
| 40 | `Jadens-Nether-Expansion-2.4.1.jar` | 21.1 | 432 | 260 | 2070 | 1075 | 666 | 1130 (0.7) | models/blockstates |
| 41 | `create_connected-1.3.4-mc1.21.1.jar` | 6.8 | 406 | 109 | 2322 | 488 | 340 | 74 (0.1) | models/blockstates |
| 42 | `thaumaturge-1.21.1-NeoForge-1.1.0.jar` | 33.8 | 2877 | 310 | 1489 | 1256 | 514 | 1147 (22.7) | models + very large texture set |
| 43 | `planetary_expansion-1.0.5.1.jar` | 7.3 | 394 | 205 | 1926 | 792 | 449 | 366 (3.1) | models/blockstates |
| 44 | `mcw-bridges-3.1.2-mc1.21.1neoforge.jar` | 0.7 | 29 | 145 | 1893 | 734 | 534 | 10 (0.0) | models/blockstates |
| 45 | `mcw-mcwfences-1.2.1-mc1.21.1neoforge.jar` | 0.7 | 19 | 180 | 1741 | 854 | 468 | 59 (0.0) | models/blockstates |
| 46 | `moderntrainparts-0.2.5-neoforge-mc1.21.1-cr6.0.10.jar` | 1.0 | 77 | 8 | 1925 | 611 | 533 | 85 (0.2) | models/blockstates |
| 47 | `glow_sticks-neoforge-1.21.1-7.5.1.jar` | 0.4 | 41 | 66 | 2434 | 85 | 13 | 6 (0.0) | models/blockstates |
| 48 | `rechiseledcreate-1.1.1-neoforge-mc1.21.jar` | 1.0 | 19 | 242 | 1705 | 752 | 512 | 200 (0.2) | models/blockstates |
| 49 | `ars_nouveau-1.21.1-5.14.0.jar` | 20.0 | 5971 | 200 | 1473 | 870 | 417 | 899 (0.4) | models + large code/data |
| 50 | `cbc_at_Neoforge_1.21.1_0.1.4c.jar` | 1.4 | 228 | 207 | 1778 | 557 | 270 | 105 (0.1) | models/blockstates |

Levers' own static footprints (all zero bake_units — their effect, if any, is code-side retention at bake time, which is exactly what the one-lever boots test): BBE 106 classes/0.17 MB, Fusion 472 classes/0.95 MB, ModernFix 340 classes/0.64 MB, EntityCulling 49 classes/1.5 MB, Sodium/Iris/veil_bonk/iris_bonk also 0 distinct referenced models.

Headline static finding: the top of the ranking is dominated by **variant-explosion furniture/decor mods** (ReChiseled, Handcrafted, Chipped, CreateFood, Railways, TrafficCraft, MCW roofs/windows/fences, another_furniture…) whose blockstates multiply a few hundred blocks into tens of thousands of variants/models. If 6G proves impossible with all config levers, the smallest removal/disable set (user decision, not taken here) is drawn from the top of this table — see the 6G-viability section once boots complete.

## Critical launch bug found mid-pass (invalidates all prior heap labels)

`/var/opencode-tmp/clientgate-venv`'s `minecraft-launcher-lib` **silently drops `MinecraftOptions.jvm_arguments`** for this version: offline reconstruction of `get_minecraft_command('neoforge-21.1.266', ...)` with `jvm_arguments=['-Xms512M','-Xmx6G']` and with `-Xmx10G` produced a 57-arg command containing **no `-Xmx` at all** in either case. Every client boot launched through `client_gate_029.py` (the coordinator's prior "OOM at 8G and 10G" evidence, and Series 1 below) therefore ran at the JVM-default heap: GA2 logs `heap …% of 3960 MB after GC` in **every** arm log regardless of nominal heap, and `jcmd GC.heap_info` shows the same committed range (`total 4055040K`) at nominal 6G and 10G. Heap used climbs 1.55 GB → ~4.0 GB (committed cap) within ~5 min of boot, Metaspace ~838 MB, then `OutOfMemoryError: Java heap space`.

Consequences, stated honestly:
- Series 1 arm *comparisons* remain valid (all arms ran at the same effective ~3960 MB heap, one lever each). Heap *labels* do not. "OOM at 8G/10G" prior evidence is actually "OOM at ~4G effective".
- The gate was patched to inject `-Xms512M -Xmx<N>G` directly after the java binary (asserted in-process), and Series 2 re-runs the decisive arms at true heap. Verification marker for Series 2 logs: GA2 should report `of 6144 MB` at 6G (as the density server's 6G boot does).
- Any other boot on this host launched via launcher-lib `jvm_arguments` should be re-checked the same way (print the constructed command).

## Arms (one lever per boot)

Series 1 — nominal heap as requested, **effective heap ~3960 MB for all rows** (see launch bug above). Peak RSS is the gate-sampled VmRSS of the launcher JVM pid (30 s `jcmd GC.heap_info` snapshots in `/var/opencode-tmp/client-tune-backup/logs/<arm>.heapinfo.log`).

| Arm | Nominal Xmx | Lever (exact diff) | Result | Peak RSS (MB) | Phase at failure |
|---|---|---|---|---|---|
| baseline6 | 6G | none (pristine) | OOM `Java heap space` | 7472 | Resource reload from 19:30:31; ModernFix dynamic bakery finished 19:33:30 (5248 permanent top-level models), OOM in bake/shape allocation immediately after; heap used ~4.0 GB of 3960 MB cap |
| bbe-removed6 | 6G | `rm mods/bbe-neoforge-*.jar` | OOM | 7498 | same reload/bake phase; BBE removal changes nothing measurable |
| fusion-removed6 | 6G | `rm mods/fusion-*.jar` (no config toggle exists) | OOM | 7412 | same; Fusion removal changes nothing measurable |
| mf-modelopt-off6 | 6G | append `mixin.perf.model_optimizations=false` | OOM | 7603 | same |
| mf-dynres-off6 | 6G | `dynamic_resources=true→false` | OOM, faster (~3.8 min vs ~6.4) | 6244 | **Earlier, different phase**: texture-atlas `SpriteLoader`/`DirectoryLister.listResources` — dynres OFF is worse; dynamic resources ON helps progress |
| mf-compact-off6 | 6G | append `mixin.perf.compact_entity_models=false` | OOM | 7420 | same as baseline |
| entitycull-tickoff6 | 6G | seed `config/entityculling.json` (example config, only `tickCulling:false`) | OOM | 7311 | same; tick culling is runtime behavior, no bake-phase effect (as expected) |
| combo6 | 6G | BBE+Fusion jars removed, `model_optimizations=false`, `dynamic_resources=false`, tickCulling off | OOM, fast | 6194 | dynres-off confound: fails at texture-listing phase before bake |
| combo10 | 10G | same combo | OOM | 7462 | same effective heap as 6G rows (launch bug) — **not** evidence about true 10G |

Series 2 — true heap (gate injection fixed; verified in-log: GA2 `of 6144 MB`, heap range `[0x680000000, 0x800000000)` = 6 GiB span, 4 MiB G1 regions):

| Arm | Xmx | Lever | Result | Peak RSS (MB) | Evidence |
|---|---|---|---|---|---|
| baseline6t | 6G true | none | **FAIL — not OOM**: `ConcurrentModificationException` in Architectury `EventFactory` on `ClientHooks.fireClientTickPost` (20:34:11), crash rc=255 | 9514 | Passed dynamic bakery loading (5248) + initial baking (5389 baked models, 20:33:03); heap used 5.57 GB / 6.29 GB total at last snapshot. Death is a tick-event race, not heap exhaustion — but n=1, see rerun below |
| comboB6t | 6G true | BBE+Fusion jars removed, `model_optimizations=false`, tickCulling off, dynamic_resources **on** | **Reached textures-atlas creation, no OOM in 12 min gate window** (gate TIMEOUT-killed while alive) | 11402 | `Created: 16384x8192x4 minecraft:textures/atlas/blocks.png-atlas` 20:42:09 (+ signs/banner/armor/chest atlases); initial baking finished 20:37:18; heap used ~6.11 GB / 6.29 GB (97%) at last snapshot — alive but essentially no headroom |
| top6removed6t | 6G true | remove top-6 bake_units jars | **INVALID test**: FATAL at +20 s, mandatory deps broken (`moretraffic requires trafficcraft`, `rechiseledcreate requires rechiseled`, `create_dual_guage_track requires railways ≥0.3.0-alpha.2`), JVM hung post-crash until gate timeout | 2290 | Removal set must include those dependents; corrected set tested in top9removed6t below |

Final diagnostics (true 6G, gate winner-pattern corrected to `Created: … png-atlas`):

| Arm | Xmx | Lever | Result | Peak RSS (MB) | Evidence |
|---|---|---|---|---|---|
| baseline6t2 | 6G true | none (rerun of baseline6t) | **ATLAS REACHED** — gate `ATLAS Created png-atlas`, runner WINNER/STOP | 10608 | Initial baking finished 21:59:26 (5389 baked); `Created: 16384x8192x4 minecraft:textures/atlas/blocks.png-atlas` 22:03:32; heap used ~5.98–6.07 GB of 6.29 GB at last snapshots. The baseline6t CME therefore did **not** recur: 1 crash in 2 baseline attempts at 6G (flake, non-memory), atlas in the other |
| top9removed6t | 6G true | top-6 + mandatory dependents (9 jars) | **NOT RUN** — runner stopped on the baseline6t2 winner per brief ("if an arm reaches atlas, STOP"). Static share of this valid 9-jar set: 348,084 bake_units = **50.6%** of the pack total (see 6G section) | — | — |

Cross-arm note on the CME: `ConcurrentModificationException` at `Architectury EventFactory$1.handleInvocation ← ClientHooks.fireClientTickPost ← Minecraft.tick` occurred once (baseline6t, first tick after initial baking). It did not recur in baseline6t2 or in comboB6t's full 12 min. Treated as a flaky mod race, not a memory lever; flagged here because at n=1 per arm it is indistinguishable from a lever effect — which is why the baseline rerun mattered.

## 6G viability (end-user: launch with only 6 GiB heap)

**Verdict: 6G reaches the texture atlas / title approach on this VM — with essentially zero headroom, and with one non-memory flake in three 6G boots.**

Evidence at true Xmx6G (heap verified in-log):
- baseline6t: passed bake (5389 models), died on Architectury CME at heap 91% used. Not OOM.
- baseline6t2 (identical config): `Created: 16384x8192x4 …/blocks.png-atlas`, heap 5.98–6.07 GB used at the gate stop. Peak RSS 10,608 MB.
- comboB6t (BBE+Fusion removed, model_optimizations off, tickCulling off): all atlases created, still lazily loading blockstate models at gate kill (+12 min), no OOM, heap 6.11 GB used (97%). Peak RSS 11,402 MB.

Honest limits of this verdict:
- "Title" itself was not directly captured: no `Sound engine started`/title-screen log line appears in any headless arm (also absent in comboB's 12 min survival). The brief's established gate criterion (atlas **or** sound-engine = title-reached, per `client_gate_029.py`) is met via the atlas line. Joining a dedicated server was **not** tested this pass.
- Heap used at atlas is 95–97% of the 6 GiB cap. In-world play (chunk meshing, entity rendering) allocates beyond title-screen levels; 6G end-user viability for actual play is **not proven** by these boots, only launch-to-atlas/title-approach. Users at 6G should expect GC pressure (GA2 already reducing caches at 88%).
- At the (accidental) effective ~3960 MB heap, *every* arm including all-lever combo OOMed in reload/bake. The step from ~4G to 6G is what crosses the line — no config lever tested measurably changes the live set (Series-1 peak RSS spread across levers: 7311–7603 MB, i.e. noise; dynamic_resources **off** is worse, failing earlier at texture listing).

If more headroom at 6G is wanted, config levers are the wrong tool (measured: no effect); the lever is asset volume. Smallest *dependency-valid* removal set by static bake share (user decision — **not** taken, and its boot was not run because baseline already reached atlas):

| Jar | bake_units | Distinct ref models | Why it must be grouped |
|---|---|---|---|
| rechiseled-1.3.0 | 74,883 | 11,394 | + rechiseledcreate (mandatory dep) |
| handcrafted-4.0.3 | 73,315 | 12,016 | — |
| createfood-3.2.0 | 73,179 | 3,861 | — |
| railways-0.3.0-beta.2 | 52,048 | 7,143 | + create_dual_guage_track (mandatory dep) |
| chipped-4.0.2 | 37,332 | 9,827 | — |
| trafficcraft-beta-1.2.0+4 | 29,422 | 5,329 | + moretraffic (mandatory dep) |
| **Total (9 jars incl. dependents)** | **348,084 = 50.6% of pack bake_units** | | removing the bare top-6 breaks the pack (measured: FATAL mandatory-dep errors at +20 s) |

Next candidates by the same table if a larger cut is ever needed: mcw-roofs (21,495), bits_n_bobs (14,896), Design-n-Decor (13,574), dawnoftimebuilder (12,979), pantographsandwires (12,748), extradelight (11,652) — cumulative top-12 ≈ 62%.

## Shipped config / branch

**Nothing applied. No branch. No commits** (per brief: branch only if a lever wins). Reasoning:
- No single lever won. The pristine baseline itself reaches the atlas at true 6G (baseline6t2), and at the accidental ~4G effective heap no lever — singly or combined — avoided OOM. There is no winning config diff to ship.
- The one deliverable with pack-wide consequence is the launch bug above: every launcher-lib gate on this host that sets heap via `MinecraftOptions.jvm_arguments` has been running at the ~3960 MB default regardless of its nominal `-Xmx`. Fix pattern (used in Series 2): inject `-Xms512M -Xmx<N>G` into the constructed command right after the java binary and assert its presence; verify via the GA2 `heap …% of <N> MB` line or `jcmd GC.heap_info` range. Coordinator should re-check other gates' past "8G/10G" verdicts under this lens.
- Instance `/var/opencode-tmp/client-test-029/` was restored to pristine after every arm (678 jars, tracked configs byte-identical, no `entityculling.json`); pristine copies remain in `/var/opencode-tmp/client-tune-backup/pristine/`. No pakku lock/manifest touched; `build_mod_registry` not run.
- This report is intentionally **uncommitted** in the main checkout (`research/client-memory-tuning-2026-12-14.md`).

## Skipped / not checked

- No per-mod heap histogram (jcmd safepoint during bake judged too disturbing; dynamic evidence is peak RSS + 30 s `GC.heap_info` snapshots only). Static Top-50 is marked static-proxy throughout; the 5,248 permanent-model count could not be literally attributed per mod (97.5k distinct referenced locations ≫ 5,248 permanent — the permanent set is a filtered subset).
- Title screen itself and dedicated-server join at 6G not captured/tested (headless env emits no Sound-engine/title line; join out of boot scope).
- top9removed6t boot not run (stopped on baseline winner per brief); its 50.6% share is static evidence only.
- Fusion "connected-textures off" as a config flip does not exist (no config in instance or jar); tested as jar removal instead, at effective-4G only. ComboB at true 6G also removed Fusion, but baseline6t2 reaching atlas without that removal shows Fusion is not required to explain 6G behavior.
- CME flake rate at 6G is n=1-in-3 boots; not characterized further.

## Addendum 2026-12-15: Crash Assistant "AzureLib dependencies" dialog = false positive

A workstation launch produced Crash Assistant's AzureLib analysis dialog
(242 deps in azurelibarmor 3.1.3, 13 in epic-fight, 12 in Iceberg vs
azurelib 3.2.11). Verified against the pinned JARs:

- **azurelibarmor 3.1.3 is a standalone fork** (mods.toml declares no
  azurelib dependency) shipping all 343 of its classes under
  `mod/azure/azurelibarmor/…`, including the 242 listed. Crash Assistant
  checks refs against the azurelib jar only — wrong jar, false positive.
- **epic-fight's 13** are all azurelibarmor-namespace classes, present in
  the azurelibarmor jar (spot-checked AzBakedModel/AzBone/AzProvider/
  AzArmorRenderer/RenderUtils families). False positive.
- **Iceberg's 12** are removed Geo*/rewrite classes referenced only from
  compat mixin classes. Local client log (`baseline6t2-latest.log`): the
  two `@Mixin target … GeoArmorRenderer was not found` WARNs at 21:57,
  boot continued to texture atlas at 22:03; zero
  `NoClassDefFoundError: mod/azure` in the log.
- **Upstream disposition:** FTB #11441 (same dialog, Iceberg 1.3.2 vs
  azurelib 3.1.3) — FTB staff: azurelib not to blame, pack starts fine,
  logs ending abruptly points to OOM; closed completed "Fixed in Dev"
  (pack-side). MellishCrashAssistant-style heuristic, not a crash cause.
- **Separate unverified check:** azurelibarmor **3.1.4** (not our 3.1.3)
  had an armor-render ClassCast crash (#26, fixed by downgrade to 3.1.2;
  maintainer removed 3.1.4 and retired the standalone line, repo archived
  2026-04-26). No 3.1.3 armor-render failure reproduced locally; needs an
  in-world equip test if azurelib-armor armors are used. No pin change made.
- The dialog itself is post-crash analysis; the actual fatal exception
  lives in the client `latest.log` tail (OOM in bake at insufficient heap
  is the established failure mode for this pack, per above).

### Same scanner, Create target (2026-12-15)

A second Crash Assistant dialog ("Analysis of Create Dependencies",
create 6.0.10) flagged create_vibrant_vaults 0.3.2 (3 classes) and OBE
1.2.16 (6 vanillin classes):

- **vibrant_vaults:** the 3 refs (`ProcessingRecipeBuilder$ProcessingRecipeFactory`,
  `ProcessingRecipeSerializer`, `CreateRecipeProvider$GeneratedRecipe`)
  are genuinely absent from Create 6.0.10 (renamed to
  `ProcessingRecipe$Factory` / `StandardProcessingRecipe$Serializer`),
  but the only referencing classes are its `data/…RecipeProvider`
  **datagen** classes; the mod main class does not reference them, and
  datagen never loads during gameplay (shipped recipe JSONs are used).
  Real API drift, dev-time only. Zero `NoClassDefFoundError` for them in
  local client/server logs.
- **OBE/vanillin:** `dev/engine_room/vanillin/*` belongs to the separate
  Vanillin mod (not the Create jar — wrong-jar check again), which is not
  in the pack. OBE's compat mixin produces one `Error loading class …
  ClassNotFoundException` WARN at startup (`baseline6t2-latest.log`
  21:57:11) and boot continues to atlas. Absent-optional-mod compat, benign.
- No upstream report found for this specific dialog (web search
  2026-12-15); Crash Assistant's deps analysis is a static Jdeps scan —
  it flags datagen-only and absent-mod refs by construction.

## Addendum 2026-12-15 (later): FPS/TPS spark session on build-032

Workstation client032 (RTX 4070, 3440×1349, RD5/Fast/VSync) joined the
VM dedicated server (Xmx8G) repeatedly; server spark via RCON
(`--force-java-sampler` — async engine captures zero samples on this VM,
no perf counters; shipped config now sets `backgroundProfilerEngine:
"java"`, c18be07).

- **Client FPS:** 39 fps stationary at spawn (fully visible), 45 fps
  post-teleport underwater, death-screen captures volatile 20–81 fps.
  Heap **98–100% pinned at 14336M cap in every in-world sample**,
  allocation rate 243–395 MB/s, GPU utilization only 23–24% in normal
  in-world play → client is GC/CPU-bound at the 14G ceiling, not
  GPU-bound. BetterF3 was still present in build-032 (removed from repo
  same day, 7055202 — its overlay overhead is inside these numbers).
- **Server TPS:** idle/no-player healthy (20.00 TPS, MSPT med 6.46ms —
  profile `B4Mg0h5rKm` metadata; its async tree is empty, superseded by
  java-sampler test `lOLkrrRMKw`). With player stationary at spawn:
  can't-keep-up every ~25s, ticks 661–724ms, derived avg tick ≈50ms
  (avg = duration/(1+pct/100)) — saturated. Profile `OEV4p9YITR`.
  Window 2 `zFBdX9p2x7` = blocked-W walk + zombie death, no generation.
  Teleport-step generation (8 steps east): worst ticks **20.8s**,
  server fell 129s behind; profile `Qj2rkE1INZ` (19MB, verified).
  Tickmonitor (`--threshold-tick 100`) logs corroborate throughout.
- **Server crash 06:09:15:** heap OutOfMemoryError ticking an
  alexsmobs elephant at spawn with **2598 chunks loaded** (chunk
  retention bloat at view-distance 8 / sim-distance 6) — shutdown then
  hung in chunk unload with workers OOMing. Separate from TPS stalls;
  needs its own investigation (ticket retention / SSRD range requests).
- Disconnects: client timeouts at 05:39:04 (stall window), elephant
  OOM crash 06:09:22, plus refused/whitelist attempts during restarts.
