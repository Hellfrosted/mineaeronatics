# Nov 2026 Receipts (consolidated 2026-12-14)

Merged verbatim from the dated source files listed per section; each section heading is the source file's original title. Consolidation commit: see `research/README.md` layout note.


## Client archive install and menu — 2026-11-16

_Source: `research/client-mrpack-check.md` (pre-consolidation path)._

`minecraft-launcher-lib` 8.0 installed Minecraft 1.21.1 / NeoForge 21.1.266 and 32 mod refs in a clean directory; size, SHA-1 and SHA-512 matched and three overrides were byte-identical. Archive SHA-256 `22999318f8a6ea3c4e157c1026bc9c7eb307394d000621f24f5e92aa2a53b67e`.

Java 21/Xvfb/llvmpipe with a placeholder identity reached accessibility setup then the main menu (49 loaded mods with nested components; 94.617 s) and quit with code 0. Mesa lacked GLSL 4.60; Euphoria Patcher downloaded patches during startup. No world, real GPU or authentication tested. [Later offline join](#first-offline-client-join-2026-11-16)

Notice-bearing archive SHA-256 `dc085d56655da0986087315582b1994816fa4ce0e51035e291690d8d6c258261`: fresh directory, all 32 refs and all eight overrides (three configs, five notices) verified. Game/loader install and boot were not repeated.


## Flight and vehicle screen — 2026-11-16

_Source: `research/flight.md` (pre-consolidation path)._

Historical listing/source review, not current pins or runtime evidence. Aeronautics bundles Simulated assembly, flight and Offroad; test those before adding overlapping systems. [Later dispositions](candidate-decisions.md) · [Deep Seas and Tilting Controls artifact audit](promotions.md#deep-seas-and-flight-controls-screen-2026-11-16)

- Deep Seas 3.4.8 beta adds hulls, pressure and oxygen. [Reviewed BoatManager](https://github.com/Maxenonyme/Create-Deep-Seas/blob/44d3e780e23ac415a741277f267dacc173d9ee09/src/main/java/com/maxenonyme/highseas/BoatManager.java) schedules hull surveys across sublevels; actual cost was not measured.
- Tilting Controls 0.9.0 was first control trial (joystick, bidirectional throttle, gimbal, documented swivel-bearing limitation). Compact Controls has eight joystick signals and pedals, but its invisible flap and small engine compress design tradeoffs. Tweaked Controllers' gamepad support addresses a distinct accessibility need. Avionics/CC peripherals are optional depth, not the beginner path.
- Loconautics 0.1.3 beta turns each carriage into a Sable body and deep-mixes Create/Sable/Simulated. Test schedules, rail add-ons, save/restart and passengers against stock trains. AeroEngine 1.3.0's modular kerosene turbines would need late-game fuel and thrust balance. Compare modular and fixed propeller add-ons rather than adding both; Lift Patch 1.1.0 reports Wind Tunnel incompatibility and a Copycat Sails interaction.
- [Sable Floaters source](https://github.com/MrPavl1nus/Sable-Floaters/blob/bcf4c7bd123d6a6825eb6931340bf0dd766e9791/src/main/java/com/pixelwasd/sablefloaters/blocks/entities/BaseFloaterBlockEntity.java) appears to apply `totalForce` twice; `(int)` casts may choose the wrong fluid cell at negative fractional positions. Hypotheses only: confirm exact JAR and test measured force before promoting.
- StickyWheels adds wall/ceiling traction, Big Tires adds some buoyant wheels, and Step Up spans legs, mining and inter-sublevel hoses. Evaluate overlap and unintended early progression before trial.

Use the same balloon, plane, truck, ship, submarine and train for single-addon comparisons. Check build cost, handling, claims/passengers, unload/restart/restore, and physics-step and client frame-time under load.


## Joy of Creation 1.2.1 — server probes (2026-11-16)

_Source: `research/joy-verification.md` (pre-consolidation path)._

[Release `Z7bLLekT`](https://modrinth.com/mod/aeronautics-joy-of-creation/version/Z7bLLekT), SHA-512 `c001fa514007988b3f986f33436da7193798a8691be0b8f34b054c1b91d33bb8e4c78b77f568495083dd23ae53cec56fe4e6eb25af0bbacd4ebac20c690b7eee`. NeoForge 21.1.266, Java 21, disposable dedicated world with a private trial datapack.

- [Registrations and recipe](../server-baseline/evidence/joc-gameplay-proof.log): 36 registered blocks placed (16 balloons, 16 cross sails, four machines/seats), nine items verified in a chest. The asset names `player_direction` and `symmetric_cross_sail` were not registered blocks. A powered crafter consumed gray seat + gyroscopic mechanism and produced one gyroscopic seat without a player. 3,723 recipes and 3,179 advancements loaded.
- [Disabled feature control](../server-baseline/evidence/joc-feature-disabled-clean.log): `gyroscopicSeat = false` removed one recipe and one advancement. Identical pulse left both inputs and produced nothing. Recipe-book criteria are not a hard crafting progression gate.
- [Idle machines](../server-baseline/evidence/joc-machine-ticks.log): seeker, seeker table, shatter assembler and gyroscopic seat retained their block entities after ten seconds. No active machine operation.
- Create: Thrusters compatibility plugin selects mixins only if `createthrusters` loads; absent in this test. Main rope/shears mixins are required at priority 2000. Neither path was behavior-tested.

[Separate offline join](#first-offline-client-join-2026-11-16) rendered two Joy assets and unlocked `joc:root` after an operator-given seeker. Neither test proves earned progression, flight, shaders or multiplayer load.


## First offline client join — 2026-11-16

_Source: `research/multiplayer-smoke.md` (pre-consolidation path)._

Agent loopback, Java 21, NeoForge 21.1.266, 27 server references, fresh world. The [previously installed client](#client-archive-install-and-menu-2026-11-16) also used hash-verified OpenLoader/Prickle, an offline profile and Xvfb/llvmpipe (~1–4 fps, not a hardware benchmark).

Terrain and HUD rendered; operator commands placed `joc:black_balloon` and held `joc:logic_core`. Giving a seeker unlocked `joc:root`. [Assets in world](evidence/client-joc-balloon-and-core.png) · [HUD](evidence/client-multiplayer-ingame.png). TMRV reported EMI already owned `joc:balloon_blowing`; eight Connected catalyst models lacked textures. Iris initialized and Flywheel compiled 77 shader sources; shaders were off.

First session disconnected during the five-minute autosave at `Saving sub-levels ...`; port closed, server process stayed alive and needed SIGKILL. Server log was overwritten. Two later six/seven-minute sessions did not reproduce it, one spanning two autosaves. No stability clearance, real flight, hardware GPU, authenticated multiplayer or load proof.


## Corrected ServerCore paths — dedicated boot (2026-11-17)

_Source: `research/current-expanded-server-test.md` (pre-consolidation path)._

Minecraft 1.21.1 / NeoForge 21.1.266. Historical Packwiz snapshot with corrected `config/servercore/` paths.

| Input | SHA-256 |
| --- | --- |
| `pack/pack.toml` | `9e805f9f9bf5b427e299f55ec82ccf9a5b4f47dadb3cc9767c96975d787d2777` |
| `pack/index.toml` | `272e58d9b315361f924336dc3207cb6108f1cf1e2ee18042236a2d70572b0348` |
| Client MRPACK (113 refs, 28 overrides) | `b833884f7f9ee8faaf2878d419587afe4edb5202a4cced4bd4e5ca56622b58a7` |
| Server MRPACK (91 refs, 28 overrides) | `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8` |

Fresh `mrpack-install` installed all 91 refs and 28 overrides, including both ServerCore YAML files. Java 21, loopback, one player maximum, view/simulation distance 3. `Done (11.567s)`, `minea-connected` enabled, no Connected catalyst parse errors, save and clean stop. No loot, terrain, flight or capacity check. [Full log](../server-baseline/evidence/current-servercore-path-boot.log), SHA-256 `1074819274128f538786d0a31ed96220cd4138e7d48373c95cb062b8dab190de`. [Tectonic and C2ME warnings](#tectonic-overlay-and-dedicated-startup-warnings-2026-11-1617)

The subsequent TMRV 0.9.4 client export left this server archive byte-identical. [Client install](distribution.md#tmrv-fork-private-development-archive-install) · [recipe-viewer findings](#emi-and-tmrv-compatibility-2026-11-17)


## OpenLoader datapack evidence — 2026-11-16

_Source: `research/datapack-delivery.md` (pre-consolidation path)._

- **Shipped Connected-only folder:** [`minea-connected`](../overrides/config/openloader/packs/minea-connected/) puts 16 adapted catalyst tables above `mod_data`; game-root `data/` did not load. [Fresh dedicated log](../server-baseline/evidence/connected-folder-datapack-boot.log): `Done (17.960s)`, clean stop and no catalyst errors with Dye Depot absent. True branch and actual drops untested. The old test's eight Aether: Basic Ores recipe errors are separate; that mod was removed.
- **Historical operator-only ZIP:** [`tools/compat-generate.py`](../tools/compat-generate.py) verifies exact Aether: Basic Ores 1.0.0 and Connected 1.3.3 JAR hashes, corrects crushing results and adds item-exists guards. It produces a deterministic new ZIP without fetching assets or overwriting the destination. Never include or reference this ZIP in MRPACKs; it includes adapted ARR material.
- **Loader:** [OpenLoader 21.1.5](https://modrinth.com/mod/open-loader/version/Szobbnyh) needs [Prickle 21.1.11](https://modrinth.com/mod/prickle/version/EE1FHDyD), not Bookshelf. [Inspected source](https://github.com/Darkhax-Minecraft/Open-Loader/blob/c058704abb5c3a211705af301f728a3b311691ab/common/src/main/java/net/darkhax/openloader/common/impl/packs/OpenLoaderRepositorySource.java): global required packs use absolute path IDs; source-to-JAR equivalence unverified.

With the historical ZIP under `config/openloader/packs/`, the same world went from 3,715 recipes / 24 data errors to 3,723 / no ERROR lines. Fresh and same-machine relocated copies also loaded 3,723 and saved cleanly; relocation warned about the old pack ID, then enabled the new one. Local logs: `/tmp/minea-compat-existing-{before,after}.log`, `/tmp/minea-compat-new.log`, `/tmp/minea-compat-relocated.log`. These prove data loading, not outputs, singleplayer, cross-machine migration or pack coexistence.

[Notices](../licenses/OVERRIDE-NOTICES.md) · [Distribution gate](../docs/distribution-release-gate.md)


## Tectonic overlay and dedicated startup warnings — 2026-11-16–17

_Source: `research/fabric-overlay-comparison.md` (pre-consolidation path)._

Tectonic 3.0.28 (JAR SHA-256 `cf188c70e7dd94f6e3a81cef9fe99f1151f13217809f7576aaedb0c3e6547ae1`) ships both `fabric:overlays` and `neoforge:overlays`. With Forgified Fabric API 0.116.15+2.3.6 and Do a Barrel Roll 3.7.3, the Fabric parser rejects the NeoForge-specific `tectonic:config` condition. The root Tectonic datapack still loads; overlay selection and terrain parity are not established.

| Dedicated comparison | Observed result |
| --- | --- |
| [Original](../server-baseline/evidence/current-full-pack-boot.log) | `Couldn't load fabric:overlays metadata`, unknown `tectonic:config`. |
| [Remove both](../server-baseline/evidence/no-fabric-server-comparison.log) | `Done (18.537s)`, warning absent; not a single-variable test. |
| [Remove only Fabric API](../server-baseline/evidence/tectonic-barrel-no-fabric.log) | Mandatory `fabric_api` missing, no `Done` despite exit 0. |
| [Remove only Barrel Roll](../server-baseline/evidence/tectonic-fabric-no-barrel.log) | `Done (13.293s)`, warning persists. |

[Tectonic #377](https://github.com/Apollounknowndev/tectonic/issues/377) calls the matching warning harmless on a different version/loader; [#482](https://github.com/Apollounknowndev/tectonic/issues/482) reports it with Forgified API on NeoForge. Treat the log as informational, not proof of terrain behavior. [Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) says omitting its server half loses other players' roll visuals; no side change tested in multiplayer. [Later A/B terrain results](w2-performance-benchmark-20261117.md#terrain-comparison)

- **C2ME 0.4.0-alpha.0.124:** nested `c2me_client_uncapvd` declares `clientSideOnly=true`, deps `side="CLIENT"`; dedicated scanning logs absent `Options`/`LevelRenderer`. Boots completed, no exact maintainer disposition found for either this or the separate `getBuryContribution` static-binding warning.
- **Lithium 0.15.4 / ModernFix 5.27.27:** older logs show `SortedArraySet.removeIf` overwrite conflicts; the [corrected-path server](#corrected-servercore-paths-dedicated-boot-2026-11-17) logs separate `getTemperature` conflicts. [Lithium #698](https://github.com/CaffeineMC/lithium/issues/698) closed will-not-fix for `removeIf` on 0.15.1/5.25.1 with reverse order. Related, not exact-version clearance; no matching `getTemperature` disposition or local behavior test.


## GA2 merged snapshot — offline rendered join (2026-11-17)

_Source: `research/ga2-final-client-world-join.md` (pre-consolidation path)._

Revision `063ea60`, Minecraft 1.21.1 / NeoForge 21.1.266 / Java 21. These are test hashes, not a release lock.

| Archive | SHA-256 | Index |
| --- | --- | --- |
| Client MRPACK | `f88cd9ddecd19371373b174f722af7e60f49a57a07a7b0286eedba51585b42eb` | 137 files, 136 mod refs |
| Server MRPACK | `927950a6f266ffda83e3a7e732b0d068253812d0e18f513b0c408a50541913ab` | 107 mod refs |

`mc/` installer logged `Modrinth lookup failed, packstate.json records no ids: http status 404`, installed no dependencies and left one JAR. Instead reused only the installed loader/runtime/assets/libraries, matched 134 local JARs and downloaded AsyncParticles 21.1.4.13 and Flerovium 1.2.0 from their pinned URLs. All 136 matched archive SHA-1 before overlaying config, defaults and notices.

Loopback dedicated `Done (5.421s)`; `PackTest joined the game`, Sable UDP authenticated and Artifacts/Barrel Roll exchanged config. Xvfb with Mesa llvmpipe rendered terrain, HUD and minimap. Normal disconnect and server stop. Local evidence: `run/guide-full-client/final-world-joined.png`, `run/guide-full-client/final-client/logs/latest.log`, `run/guide-full-server-join.log`.

AeroBlender's [double-slash update URL](https://github.com/RazorDevs/AeroBlender//raw/1.21.1-1.0/update.json) returned 404 HTML and NeoForge's version checker logged `Expected BEGIN_OBJECT but was STRING at line 9 column 1 path $`. [Upstream context](#w2-c2me-throughput-and-create-probe-2026-11-17). Citadel won the BadOptimizations sky-angle redirect; visuals untested. Optional missing mixin targets, unavailable OpenAL and profile-key 401 did not prevent joining.

No signed-in account, hardware GPU, shaders, flight, terrain equivalence or load test.


## Generator Accelerator 2 trial

_Source: `research/generator-accelerator-2.md` (pre-consolidation path)._

Owner-requested alpha trial, 2026-11-17. NeoForge 1.21.1 build `2.0.21.259` from [tag v2.0.21.1](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/releases/tag/v2.0.21.1), not the moving dev branch. SHA-256 `b007fd6bad28580b0f9958909997166abb336c995102f77ba3c416863fb1e638`; exact pin, size and SHA-512 in the [Pakku source](../pakku/full-source/). PolyForm Shield 1.0.0; private publisher reference, not mirror permission.

## Overlap and controls

Tagged `Takeover.java` uses MixinSquared to cancel selected C2ME (noise, aquifer, structure sampling, surface, ore and chunk I/O), ModernFix (surface/cache) and Lithium (palette serialization) mixins, not whole mods. No confirmed Aether/Deep Aether/Aeronautics structure adapters; that is not proof of incompatibility.

Both archives use global [GA2 config references](../overrides/config/generatoraccelerator2/): `takeOver = false` keeps overlapping paths with the existing mods; read before config load, so restart to change it. `worldgenWarnings = "all"` preserves diagnostics. GPU and biome OpenCL off. Check generated config on the exact archive; test takeover and GPU separately.

## Evidence

- First merged dedicated smoke (6e9d8ca + GA2): Java 21, 99 refs, server MRPACK SHA-256 `4b3d6835b053c20827b7d61ef1da2c379b03fb5cc070f8d8b51dd374613f483a`, Aether loaded, `Done (14.878s)!`; settings persisted and GA2 skipped overlapping hooks.
- [Later rendered client join](#ga2-merged-snapshot-offline-rendered-join-2026-11-17) passed on a different merged snapshot. Neither establishes a benefit, save equivalence or live capacity.
- [#76](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/76) concerns older 2.0.20.255 Lithium/ModernFix behavior; [#93](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/93) and [#100](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/100) do not match this pack.

Compare fresh worlds with/without GA2 across repeated seeds, keeping the rest fixed. Check caves/aquifers, structures, Aether, flight, unload/reload and restart; measure pregen, frontier stalls and heap. Drop the trial if it regresses behavior or offers no worthwhile gain.


## EMI and TMRV compatibility — 2026-11-17

_Source: `research/recipe-viewer-conflict.md` (pre-consolidation path)._

Keep EMI and TMRV Updated; no standalone JEI. A 118-JAR top-level metadata scan found no remaining hard JEI dependency after removing JEI and standalone MezzConfig; nested mods were not fully audited. Original TMRV 0.9.0 advertised synthetic JEI 19.27.0.343, below optional dependency minima in Sophisticated Core (19.32.0.359) and Polymorph (19.52.0.421). [#84](https://github.com/Nolij/TooManyRecipeViewers/issues/84) and duplicate [#88](https://github.com/Nolij/TooManyRecipeViewers/issues/88) are about this mismatch, not recipe extraction. Don't spoof the stub or install both TMRV variants.

- Fork 0.9.2 advertised JEI 19.57.0.450 and passed [menu startup](../server-baseline/evidence/tmrv-updated-client-menu.log); 0.9.4 advertises 19.70.0.469 and passed full-override [world and plugin startup](../server-baseline/evidence/tmrv-0.9.4-full-client-excerpt.log) without real JEI. These were offline, llvmpipe tests.
- The private pack references official [CurseForge file 9600357](https://www.curseforge.com/minecraft/mc-mods/tmrv-updated/files/9600357) on the client only. The maintainer release matches its bytes; the [rights note](distribution.md#tmrv-updated-094-version-specific-distribution-evidence) records exact hashes, tag and the unresolved source/license and Modrinth host checks. The original manual replacement was a diagnostic, not the normal install path.

## JEI-requiring candidates on a dedicated server (2026-12-12)

The pinned JAR's `neoforge.mods.toml` declares a second mod entry, `modId = "jei"`
version `19.70.0.469`, displayName `TMRV JEI Stub`, description `Provides JEI for mods
that require JEI`, with no dependency block of its own. FML registers that id on both
distributions; the `@Mod(dist=CLIENT)` in `TooManyRecipeViewersMod` only governs whether
the runtime class is constructed on a server. So a dedicated server carrying this jar does
satisfy a `side="BOTH"` jei dependency, and rows 363/364/617/665 need no patch or fork.
Their earlier HOLDs came from the frozen pair being asymmetric: TMRV is in
`pair/client.mrpack` and absent from `pair/server.mrpack`. Full matrix and logs:
[tmrv-jei-server-side.md](distribution.md#tmrv-and-jei-requiring-candidates-the-hold-premise-was-wrong-2026-12-12).

## Live EMI lookup on the isolated client

EMI 1.1.24, TMRV Updated 0.9.4 and Iron's Spells 3.16.3: EMI loaded 26,973 recipes, but `TypedRecipeManagerPluginAdapter` extracted zero from `AlchemistCauldronAdvancedHandler`. That matches the [documented extraction limit](https://github.com/Nolij/TooManyRecipeViewers); Iron's [#1281](https://github.com/iron431/Irons-Spells-n-Spellbooks/issues/1281) concerns the anvil and does not fix it.

The Alchemist Cauldron category opened at page 1 of 162; Icy Fang usages showed 250 mB Ice Venom from one fang and 250 mB water, matching `brew_ice_venom.json` in the pinned JAR. Logs/screenshots: `run/w1-cauldron-live/`. One recipe lookup passed, not full lookup coverage or brewing; no config fix warranted.


## W2 — Fixed-window C2ME benchmark (2026-11-17)

_Source: `research/w2-performance-benchmark-20261117.md` (pre-consolidation path)._

**No pack-inclusion decision.** Six fresh dedicated runs (09–14, A/B/B/A/B/A) reached `Done`, generated terrain, and stopped cleanly. The 120-second window measured **post-load ticks**, not generation speed. [Direct completion test](#w2-c2me-throughput-and-create-probe-2026-11-17)

The verified 366/365-file input trees differed only by C2ME `0.4.0-alpha.0.124` (JAR SHA-256 `a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd`). Earlier runs 01–08 are excluded: hardlinks allowed metadata changes before the source was restored. Minecraft 1.21.1, NeoForge 21.1.266, Spark 1.10.124, Java 21.0.13+9, i9-12900HK (10 vCPUs), 23.47 GiB, `-Xms4G -Xmx6G -XX:+UseG1GC -XX:+ParallelRefProcEnabled`. Seed `2026111702`; Tectonic 3.0.28, `elevation_boost=0.05`, `vertical_scale=1.125`.

After boot: local Spark profile, `/forceload add -120 -120 120 120` (256 tickets), wait 120 s, `spark tps`, stop. All saved 1,764 Overworld chunk records including spawn. C2ME on/off: 20 TPS and 1% process CPU both; median startup 12.638/11.465 s, tick median/p95 2.6/3.5 vs 2.9/4.0 ms. `spark health show` was rejected; no health-report data.

## Terrain comparison

Seed, WorldGenSettings, config, coordinates, chunk status and biome payloads matched. Same-treatment differences prevent attribution to C2ME:

| Comparison | Different chunks / 1,764 | Normalized block differences | Different heightmaps |
| --- | ---: | ---: | ---: |
| 09 on vs 10 off | 550 | 369,881 | 196 |
| 10 off vs 11 off | 498 | 239,762 | 131 |
| 12 on vs 14 on | 563 | 373,610 | 198 |

This is not a visual terrain check, vehicle/load test or laptop measurement. [Startup warning dispositions](#tectonic-overlay-and-dedicated-startup-warnings-2026-11-1617) · [Spark's expected Java-agent warning](https://spark.lucko.me/docs/misc/Java-agent-warning)

Local evidence under `run/w2-benchmark/`: `strict-inputs/SHA256SUMS.txt`, `strict-inputs/benchmark-environment.txt`, `run-workload.py`, `compare-{terrain,blockstates}.py`, `results/strict-run-summary.csv` and `results/strict-results-sha256.txt`.


## W2 — C2ME throughput and Create probe (2026-11-17)

_Source: `research/w2-throughput-followup-20261117.md` (pre-consolidation path)._

The [fixed-window A/B](#w2-fixed-window-c2me-benchmark-2026-11-17) measured post-load ticks. This follow-up measures a synthetic fresh region, not player exploration, a pack-wide speedup or a reason to change pins.

## Fresh-region completion

Same hashed strict inputs (731 entries verified before/after); only C2ME differs. Independent copies, seed `2026111702`, empty world each run. Forceload chunk X/Z 128–143, poll all center blocks once per second with `/execute if loaded`, time command flush to `W2_COMPLETE count=256`. Audit requires 256/256 saved `minecraft:full` chunks, sentinel, clean exit and one local Spark profile.

| Treatment | Runs and elapsed seconds | Median | Chunks/s |
| --- | --- | ---: | ---: |
| C2ME on | 33: 9.544; 36: 9.300; 37: 8.789 | 9.300 s | 27.53 |
| C2ME off | 34: 14.559; 35: 14.058; 38: 13.558 | 14.058 s | 18.21 |

About 1.51× for this workload; timing includes scheduling and up to one second of poll granularity. The primary wrapper sampled the wrong PID, invalidating all six CPU readings. Corrected ABBA runs 39–42 measured mean Java CPU 91.325 vs 102.940 s (two noisy samples per side). Same-treatment same-seed block payloads differed in 96/256 and 75/256 chunks with C2ME, 34/256 and 36/256 without it. No terrain parity or causal attribution.

## Create ticking

Create 6.0.10 bundles `create:gametest/contraptions/controls` and `…/roller_filling`; pinned NeoForge gates GameTest in production, so `/test run` and `/test runall` did not run tests. The C2ME-on probe placed the templates, powered the control via `/setblock` and read the bearing at `(20,67,20)`: `Angle: 0.0f, Running: 0b` → `Angle: -89.99999f, Running: 1b` after six seconds. That proves command-driven Create ticking. A Spark `currentJob` null NPE prevented saving the probe profile. No Create A/B or Aeronautics comparison.

AeroBlender's exact nested JAR (SHA-256 `85739c5737ae2d3a289022aaa2834c4889838a3e6c53125a5334535c12ae7588`) has a double-slash update URL returning 404 HTML. NeoForge caught the JSON parse failure in its version checker; [FML #275](https://github.com/neoforged/FancyModLoader/issues/275) was closed not planned, without an exact maintainer disposition. Separate from chunk throughput.

Local evidence under `run/w2-benchmark/`: `run-throughput-primary-v1.py` (primary), `run-throughput.py` (corrected), `audit-throughput.py`, `run-create-template-probe.py`; `throughput-results/` contains `throughput-tool-and-input-hashes.txt`, `throughput-summary.csv`, `completion-audit.json`, `same-treatment-terrain-audit.json` and the Create probe logs.


## W3 — Automated Logistics registration probe (2026-11-17)

_Source: `research/w3-current-feature-probes.md` (pre-consolidation path)._

[Server MRPACK](#corrected-servercore-paths-dedicated-boot-2026-11-17) SHA-256 `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8`; source `pack.toml` `ca7f950d5f42687a785f78abd179d9ca7b4b1fb7388948410a9ac790425d0753` and `index.toml` `7841590708571643c170afc8d82ba4b8491b8b7b810800822d0cef601d8e8f3f` (SHA-256). Minecraft 1.21.1 / NeoForge 21.1.266 / Java 21.

Fresh world reached `Done (5.481s)`. RCON confirmed six placed blocks in the `create_aeronautics_automated_logistics` namespace: `airship_station`, `train_station`, `ship_transponder`, `logistics_terminal`, `drive_module`, `advanced_transponder`. `minea-connected` enabled; clean save and stop. [Log](../server-baseline/evidence/w3-current-automated-logistics-probe.log), SHA-256 `e20087679ee29fec5d8b32a4588f56dc2cbdf3e700b2d5dcb0b221ed957444c7`.

Registration only; no player placement, station UI, routes, docking, cargo, unattended travel or performance. [Separate Joy tests](#joy-of-creation-121-server-probes-2026-11-16)


## W3 — Geology and TFMG pin history

_Source: `research/w3-geology-pin-history.md` (pre-consolidation path)._

Minecraft 1.21.1, NeoForge 21.1.266, Create [`UjX6dr61`](https://modrinth.com/mod/create/version/UjX6dr61) (6.0.10). Both sides pin [Geology 6.0.2 `fEowlQGd`](https://modrinth.com/mod/create-geology/version/fEowlQGd) and [TFMG CE 1.3.3a `o8aSx7yp`](https://modrinth.com/mod/tfmg-community-edition/version/o8aSx7yp). TFMG CE requires this exact Create release and declares original TFMG incompatible. Do not downgrade Geology across 6.0's tectonics/strata/deposits boundary on an existing world.

## 6.0.1 — 2026-11-19

`zCYakOlg`, SHA-512 `9b8b502604d239e15824acc403417456e81a0934908d6c68d3a97bcd9cd1dbdfddf6c4cfaff03a150e262088ba1edb1f0b73ca9927ffac684b49cd93a2d2937a`. Requires MC 1.21.1, NeoForge ≥21.1.232 and Create ≥6.0.9, not TFMG. 6.0.0 had identical parsed JSON for all 43 failing files; 5.1.1 shared 41 and used lowercase `svackingot`. This is not a safe downgrade test.

`run/geology.fV16bI/build/` added Geology only to W5. Client SHA-256 `785cf177d17d135e1eb29e88c7901d677446ae45daa79c6da32f86aa447c5e36`; server `d2058241ccd31e1a343f89ae97f16fdf4526430a20de9a4154ae075397c2bba3`. Owner reported this exact build played successfully. Agent run `run/w3-geology-runtime.Apcr18/`: seed `6111903`, rendered join and 1 aluminium ingot → 9 `aluminiumnugget`. `???` tooltip is from `unknown_nuggets.json` / `ClientTooltipHandler`, not failure to craft. 289 FULL Overworld chunks saved; dedicated exit 0.

43 failed paths in `run/geology.fV16bI/server-smoke.log:1250-1292` (26 Create, 11 TFMG, six Geology): 26 empty `{}` with `Input does not contain a key [type]` (23 shadowed Create paths); 14 missing TFMG serializers/items/fluids; two mixing codec errors (`etched_circuit_board`, `copper_sulfate` use `{"id":…}`); one invalid result ID `create_geology:OFFsvackingot`. Installing TFMG cannot fix the empty resources or codec shapes. 6,988 recipes vs W5's 6,433 did not establish progression parity.

No public Geology source/tracker or matching maintainer disposition verified (private inquiry form only). Create [#10736](https://github.com/Creators-of-Create/Create/issues/10736) duplicates [#10156](https://github.com/Creators-of-Create/Create/issues/10156), where the maintainer distinguishes non-crashing from valid; [#10167](https://github.com/Creators-of-Create/Create/pull/10167) addresses Galosphere, not Geology. Original TFMG [#263](https://github.com/DrMango14/Create-The_Factory_Must_Grow/issues/263), [#178](https://github.com/DrMango14/Create-The_Factory_Must_Grow/issues/178) and [#360](https://github.com/DrMango14/Create-The_Factory_Must_Grow/issues/360) were open different setups, not exact clearance. [NeoForge guards](https://docs.neoforged.net/docs/1.21.1/resources/server/conditions/) can skip invalid data but do not restore shadowed recipes.

## 6.0.2 and TFMG CE — 2026-11-20 onward

- Exact 6.0.1→6.0.2 JAR diff: metadata version and pickaxe tag only; all 719 recipe resources byte-identical. Isolated trial `run/followup-20261120.zxcUz3/geology-6.0.2-trial/`: pickaxe warning gone, amphibolite bricks matched `#minecraft:mineable/pickaxe`, rendered join, nine-nugget craft and clean stop. The same 43 recipe errors remained. Seed `6111903`: 289 FULL chunks, 22,276 `granitecassiteriteore`, 10,114 `granitegalenaore`, 5,035 `gneissrutileore`. Not a mining time or yield test.
- `run/tfmg-geology.b0HmgG/`: combined pins and two datapack files, nothing else changed (140/110 client/server refs, 41/39 overrides). The datapack fixes `OFFsvackingot` → `svackingot`. Join, pickaxe membership, craft, Geology blocks in 289 FULL chunks and clean shutdown passed. Parse errors 43→28 (24 Create, four TFMG), all Geology-supplied.
- `run/geology-recipe-fix.ACcoPG/`: [shipped OpenLoader pack](../overrides/openloader/minea-geology-fixes/) restores 23 exact Create 6.0.10 recipes with original conditions, filters `ochrum.json.json` and four bad TFMG overrides; TFMG CE's native vat and lead routes are untouched. Both MRPACKs include it. 7,671→7,684 recipes, zero parse errors, rendered join, nine-nugget craft, save and exit 0.
- [November 24 control](current-pack-verification-20261124.md#recipe-defect-and-isolated-mitigation) found 75 ignored uppercase paths despite zero parse errors. The separate lowercase alias trial restores four representative actions, not missing tags or full progression.


## W4 — Four-candidate trial (2026-11-17)

_Source: `research/w4-combined-candidate-trial-20261117.md` (pre-consolidation path)._

GA2-free snapshot based on `6e9d8caffa7962c50fa4f174af320a43a9c0765b`. Archive SHA-256: client `c0e5320ad7adbb14ee291cc2c47856dee1ce4bf6006c2c75e0179d5d531e7c4f`, server `b3921127c33bc833f63792a2a789b93fa8a078fdea247c94e30cb5c9b03ec0ba`. Both installed into fresh side directories with archive digest checks. ImmediatelyFast/ModernFix only reformatted their config; JARs did not change.

- **Both sides:** Copycats+ 3.0.11 `zLlVJXf0`, Sound of Steam 0.9.2.1 `mv1qcsse`, Another Furniture 4.0.3 `cugGiMKt`, Train Lights 1.2.0 `nZ2FO2DF`.
- **OpenLoader fixes:** Sound of Steam texture alias removes the missing haunted-whistle particle warning. Catwalk uses `copycats:copycat_board` to avoid `Unknown block: copycats:copycat_catwalk`; the shared backing block also gives the board `sable:mass` and `sable:volume` of `0.25`. No physics parity claim.
- **Runtime:** NeoForge 21.1.266 / Temurin 21.0.13+9. Server `Done (12.326s)`, clean stop; Xvfb client started in 45.553 s. Same archives later passed one offline loopback join and save. First Quick Play attempt stalled on a loader warning with an extra runtime symlink in staging; the archives were unchanged.
- **Still open:** AllTheLeaks `1.1.16+1.21.1-neoforge` skipped the Citadel `CitadelServerData.dataMap` patch (`RuntimeException: VarHandler is null`); no matching maintainer disposition. Sound of Steam schematic/audio and train-light behavior, furniture placement, Sable physics, authenticated play and load untested.

Local inputs, installed-file digests, logs and join receipt at `run/w4-current-combined/evidence/`.


## W4 — Simulated Copycats 1.3.2 (2026-11-18)

_Source: `research/w4-sim-copycats-trial-20261118.md` (pre-consolidation path)._

[Exact artifact `6zbD44Qe`](https://modrinth.com/mod/simulated-copycats/version/6zbD44Qe), SHA-512 `ee11cfd6f3616effd4dc2ec5c5cb3532e4f5155eb0684c07976ca11bfc673e7844b3834360d389db74e225cff4934f5ab0bb550f09adcfb39726e98ce889689c`. Single-candidate overlay on frozen revision `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`, no Create Deco. Exactly one extra JAR per side (139 vs 138 client, 110 vs 109 server). JAR has no mixins, depends on both-side NeoForge ≥21.1.228, Create [6.0.10,6.1.0), Sable/Aeronautics [1.1.0,3.0.0), Copycats+; loads after the latter three. JAR ARR vs Modrinth GPL-3.0-or-later unresolved.

Dedicated `Done (8.866s)` and exit 0; Xvfb client reached resource reload/atlas and started in 48.619 s, no join. `setblock`/block checks passed for sticky block, slab, stairs, envelope and levitite. The [#1](https://github.com/multyfora/sim-copycats/issues/1) unknown slab registry key and recipe failures (closed, fixed in 1.1.5) did not recur. [#5](https://github.com/multyfora/sim-copycats/issues/5) module export clash was fixed by 1.3.1 namespace rename; [#3](https://github.com/multyfora/sim-copycats/issues/3) hardness feedback remains open. No candidate-only ERROR lines versus W5.

Deferred. Registry probes do not prove Sable handling, balance or authenticated play. Local evidence: `run/w4-sim-copycats-20261118/` (`EVIDENCE.md`, `results.json`, server/client logs).


## W5 independent server ZIP reconstruction

_Source: `research/w5-independent-server-zip-20261118.md` (pre-consolidation path)._

At clean worktree revision `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`, independently rebuilt W5's server ZIP on the agent machine. Full local evidence: `run/w5-zip-rebuild-20261118/`. W5's source was `7aae49fd05027bf0ca2abc5966994e93d9fd3ece`. There are no changes between those revisions under `pack/`, `side-overrides/` or `defaultconfigs/`. Builder changes are a `NoReturn` annotation/import in the snapshot builder, import ordering, explicit `check=False` on the Java version subprocess, and removal of an unused variable in `tools/build-server-zip.py`.

- The independent MRPACK rebuild succeeded. Client SHA-256 `c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba` and server SHA-256 `4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf` match W5 byte-for-byte.
- `python3 tools/build-server-zip.py --source /home/debian/.t3/projects/mineaeronatics/run/w5-zip-rebuild-20261118/build/server.mrpack --output /home/debian/.t3/projects/mineaeronatics/run/w5-zip-rebuild-20261118/build/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java` succeeded with Debian OpenJDK `21.0.13+9-1-deb13u2`. ZIP SHA-256 `d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557` also matches W5 byte-for-byte. Each of 253 entry paths, sizes, SHA-256 hashes and modes matches, including generated libraries, 109 mod JARs and overrides; no installer-library variation occurred in this run. `compare.py` checked all 108 mrpack references against every declared hash and size and all 37 overrides against the ZIP. No EULA file is bundled. System `unzip` extracted all entries with matching bytes, sizes and modes, including executable `run.sh` (`0755`). Per-entry inventories and comparison are in `old-entries.tsv`, `new-entries.tsv`, and `compare.log`.
- In the disposable extract only, set EULA acceptance and loopback `127.0.0.1:25575`, offline mode. NeoForge 21.1.266 reached `Done (3.908s)`; after force-loading chunk 0,0, `setblock 0 100 0 create_aeronautics_automated_logistics:airship_station` returned `Changed the block at 0, 100, 0`. Stop logged `All dimensions are saved`, and the process exited 0. An initial probe parsed but hit an unloaded position; the second boot supplied the successful placement. See `boot-first.log`, `boot.log`, and `runtime*.log`. No client was launched.
- Installer Java PID 222705, server Java PIDs 223595 and 224655 (wrappers 223594 and 224654); no display. Each runtime held the existing `candidate-trial-runtime.lock`, after checking for other Java/Xvfb/Prism processes and, for server tests, a free port. Both stopped without killing unrelated processes. `cleanup.log` records no owned PIDs or listener and successful reacquisition/release of the lock.

The AllTheLeaks `1.1.16+1.21.1-neoforge` shutdown watcher warned `Seems like server is stuck while trying to close` after world saves; the owned process subsequently exited 0 without a signal. The earlier [AllTheLeaks #48](https://github.com/pietro-lopes/AllTheLeaks/issues/48) concerns 1.0.4/NeoForge 21.1.209: its maintainer attributed that report to a hanging thread requiring investigation; it was closed stale, not fixed. It is not an exact-version disposition or proof of this warning's cause. Other previously documented startup diagnostics remain separate, including the unresolved Citadel leak-fix error in [W4](#w4-four-candidate-trial-2026-11-17). This bounded reconstruction does not establish long-running shutdown reliability, gameplay, terrain, performance, authenticated joins, or multiplayer load; it does not repeat the settled client campaign.


## W5 private playtest archive validation

_Source: `research/w5-playtest-validation-20261118.md` (pre-consolidation path)._

Agent-machine evidence for pack snapshot `7aae49fd05027bf0ca2abc5966994e93d9fd3ece` (Minecraft 1.21.1, NeoForge 21.1.266). Java 21.0.13. Full local receipt: `run/w5-20261117/REPORT.md`.

| Artifact | SHA-256 | Verified contents |
| --- | --- | --- |
| `client.mrpack` | `c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba` | 138 references, 39 overrides |
| `server.mrpack` | `4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf` | 108 references, 37 overrides |
| `server.zip` | `d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557` | 253 entries, 109 mod JARs, no EULA acceptance file |

The coordinator rebuilt both `.mrpack` files independently using the same reviewed inputs; both matched byte-for-byte (`run/coordinator-20261118/rebuild.log`). A separate agent-machine rebuild at `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`, with unchanged pack and override inputs, reproduced all three artifacts byte-for-byte. The independent server ZIP entry manifests agree on all 253 paths, sizes, hashes, and modes; extraction preserved `run.sh` mode `0755` and contained no EULA acceptance file. Evidence: `run/w5-zip-rebuild-20261118/{build-pack.log,server-build.log,compare.log,*-entries.tsv}`. W5 verified all referenced file sizes and SHA-1/SHA-512 hashes and compared override bytes to source. Pack validation passed (172 files), as did 72 unit tests.

A fresh client installed through minecraft-launcher-lib 8.0 after the `mrpack-install` trial stalled. The extracted dedicated server reached `Done (3.242s)!`. A same-snapshot localhost run produced in-world client screenshots. A later retry reverified offline localhost login and config handshake but did not capture a rendered spawn. Runtime logs, install scripts, hashes and images are retained under `run/w5-20261117/`; the worker shut down the runtime before handing it to W9.

The independently rebuilt ZIP also booted from a fresh extract over loopback. Its initial probe did not place a block because the target chunk was unloaded. In a repeat on that extract, `Done (3.908s)!` was followed by a force-load and a successful `setblock` of `create_aeronautics_automated_logistics:airship_station`. Console `stop` saved all dimensions and the process exited 0 (`run/w5-zip-rebuild-20261118/{boot-first.log,boot.log,runtime.log,runtime-second.log}`). This checks registration and placement, not station behavior on an airship. See the [rebuild receipt](#w5-independent-server-zip-reconstruction) for commands and the unresolved AllTheLeaks shutdown warning.

This is not evidence of repeat-install idempotency, representative performance, terrain equivalence, gameplay or balance, authenticated joins, separate-host networking, or multiplayer load. It applies only to this snapshot and must be refreshed if candidate trials change the pack.

## Private handoff

Use the exact artifacts in `run/w5-20261117/build/`: import `client.mrpack` into a fresh client instance, and use `server.zip` for a fresh Java 21 dedicated-server extract (`server.mrpack` is the alternative installer input). Compare each artifact to the SHA-256 above before use. The server archive does not accept the EULA for the operator. See [build and launch instructions](../docs/building.md). `dskt-quang` was not used; launcher behavior there, gameplay and balance, authenticated joins, and multiplayer load are for the user playtest. The optional updater/Pakku migration is not part of this handoff.


## W9 Accessories renderer A/B — 2026-11-17

_Source: `research/w9-accessories-control.md` (pre-consolidation path)._

Two isolated clients had identical 112-JAR inputs except for the added [Tailcraft build](w9-tailcraft-port.md). Both crashed before menu in Aether 1.5.10 (`K5X5qMwG`)'s nested Accessories beta48. `EntityRenderersMixin` threw `InvalidInjectionException`: `accessories$attemptToSaveRoot1` could not find `lambda$createEntityRenderers$26`. The nested JAR SHA-256 was `a66d62a241c53478a1dfc68381f8476cfb8a6107c2c190b7710f0cdadd839405`. A/B crash hashes and logs are recorded in this file's Git history and `run/w9-accessories-control/`.

Standalone beta49 (`JrcLx7sg`) and beta54 (`dy9BbDEy`) both add the renderer aliases `lambda$createEntityRenderers$2` and `lambda$createPlayerRenderers$3` missing in beta48's [matching source](https://github.com/wisp-forest/accessories/tree/97d63df25da3220de52769fdab4f819bcc20cddd). NeoForge selected standalone over nested beta48. No exact upstream renderer issue matched. [Accessories #387](https://github.com/wisp-forest/accessories/issues/387) is a separate beta53 common-side FabricLoader call; maintainer confirmation, changelog and bytecode establish that beta54 removed it.

- **Beta49 + Tailcraft:** title screen, fresh world, integrated LAN host start and clean shutdown passed; no second client joined.
- **Beta54 without Tailcraft:** 113 JARs, title screen at 45.776s in llvmpipe, existing world loaded with 6,081 recipes and `PackTest joined the game`; exit clean. `run/acc54-client/` and `run/acc54-world.log`. Standalone JAR SHA-256 `cbecac21acbaf323349afa263b22cda67c3e836f928f6cf3f951ba460c196d15`.

Historical beta54 Packwiz exports (client 114 refs, server 92, 28 overrides each) under `run/acc54-packbuild/`: client SHA-256 `95777687952e304e9672e7cbf878dee2e4b5da42bd193e142637ac7f22450f03`, server `6dbf8519f9940d1fbf46ecdfa05f4d02be143e2f60e6f3d9edaf7071b999c8b1`. Clears that startup failure only, not authenticated play, load or Tailcraft inclusion.


## W9 — current-pack voice gate (2026-11-19)

_Source: `research/w9-current-voice-gate-20261119.md` (pre-consolidation path)._

**Windows transport and voice are deferred under the revised agent-only goal.** The verified pre-cutover Geology 6.0.1 snapshot client/server MRPACKs (`run/geology.fV16bI/build/`, hashes in the [Geology pin history](#w3-geology-and-tfmg-pin-history)) contain no voice-chat-named references or overrides. The corresponding hash-checked installations contain 139 client JARs and 110 server JARs (including the embedded server override). Inspection of those JAR paths and nested JAR entries found no Simple Voice Chat, Plasmo Voice, Mumble or proximity-voice implementation under those names. There is no voice-mod pin or shipped voice-mod config in `pack/`, `defaultconfigs/` or `side-overrides/`. If another exact build or a differently named mod was intended, identify it before choosing a port or protocol.

## Agent-only dedicated join: passed

Before the Pakku cutover, a fresh rebuild reproduced both Geology MRPACKs byte-for-byte (`run/w9-agent-closeout.7dFVGW/{build.log,archive-parity.log}`). This makes the earlier isolated runtime evidence applicable without another launch. The separate Minecraft client connected to the dedicated server on `127.0.0.1:25589` (`run/w3-geology-runtime.Apcr18/client.log:1279`); the server logged `GeologyTrial joined the game` (`run/w3-geology-runtime.Apcr18/server.log:1671`), and `run/w3-geology-runtime.Apcr18/in-world.png` captured rendered terrain and HUD. The server logged `Saved the game` and saved all dimensions at shutdown (`run/w3-geology-runtime.Apcr18/server.log:1697,1725`). The trial held `run/candidate-trial-runtime.lock` from before launch through shutdown. The server exited 0; the client was intentionally terminated after the test. `run/w3-geology-runtime.Apcr18/cleanup.log` and the closeout recheck confirm the lock is available, no trial Java or Xvfb is running, and the test port is clear.

Sable UDP authentication (`run/w3-geology-runtime.Apcr18/server.log:1673`) is not audio evidence. No Windows client was launched or reconfigured. No pin changed, no archive was distributed, and the delivered W5 archive was not replaced.

## Current Pakku build: same agent-only gate passed

The [W10 cutover runtime](../pakku/w10-pakku-cutover-20261119.md) independently joined the exact projected client to the runnable Pakku server ZIP on `127.0.0.1:25590`. It rendered terrain and HUD, listed the connected player after 94 seconds, saved, and exited 0. That run held the shared runtime lock through cleanup. The two retained Pakku builds and the active-main rebuild have identical digests, and the current snapshot `fabdb637516911591f33eff5b1986cd7a9812a85` has no build-input changes. `run/followup-20261120.zxcUz3/reconcile.log` records those hashes, the logged join/save, and the fresh under-lock check: no game JVM, Xvfb, or TCP/UDP listener on ports 25565, 25589, or 25590; lock released. No duplicate launch was needed. This does not validate authenticated joins, external hosting, sustained load, Windows transport, or voice. The historical watchdog was not reopened.
