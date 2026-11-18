# Pack catalog and work orders

This page owns gameplay direction, candidate decisions, and work orders. [Packwiz manifest](../pack/pack.toml) and [mod pins](../pack/mods/) define what ships; the [configuration map](../openwiki/architecture/game-configuration.md) explains where changes take effect. Trial outcomes below apply only to the snapshots cited. [Candidate intake](../research/candidates.csv), [audit ledger](../research/candidate-audit-ledger-2026-11-16.csv), and [audit reports](../research/candidate-audits.md) track what could be added.

<a id="pack-direction"></a>

## Pack direction

Create and Aeronautics anchor engineering, exploration and logistics. Keep basic flight approachable without programming, avoid redundant storage and backpack addons, and watch for loot that skips progression. Target 10–15 players and a five-year-old gaming laptop. Complementary shaders are optional and off by default. [Gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/)

<a id="known-issues"></a>
<a id="data-warnings-at-startup"></a>
<a id="playtest-status"></a>

## Decisions and open issues

| Area | Decision and evidence |
| --- | --- |
| Inclusion | Keep Joy of Creation. Envelope and its compat addon share `net.multyfora` with it. Keep EMI and TMRV, exclude standalone JEI and Ars Nouveau. Sable declares ScalableLux incompatible. |
| Accessories | Aether and Deep Aether use Accessories. Aether 1.21.1 lacks the old Curios switch. Standalone Accessories beta54 supersedes the beta48 renderer crash. [Aether #2838](https://github.com/The-Aether-Team/The-Aether/issues/2838), [crash control](../research/w9-accessories-control.md) |
| Recipes | The EMI cauldron category and Icy Fang lookup passed. TMRV's advanced adapter reported zero recipes. [Recipe viewer evidence](../research/recipe-viewer-conflict.md) |
| Data | OpenLoader suppresses 16 Connected catalyst errors when Dye Depot is absent. Present-item drops remain untested. Aether: Basic Ores was removed. [Datapack evidence](../research/datapack-delivery.md) |
| Terrain and optimizers | Experimental owner-requested GA2 2.0.21.259 trial retains other optimizers and starts CPU-only. The merged snapshot generated a disposable world and reached server `Done`; client/multiplayer and performance still require tests, no speedup is established. [GA2 review and gates](../research/generator-accelerator-2.md). Tectonic's matching overlay warning is informational per [upstream #377](https://github.com/Apollounknowndev/tectonic/issues/377). Same-seed terrain variation remains unexplained. C2ME's dedicated-server client-module warning and the Lithium/ModernFix `getTemperature` overlap lack an exact upstream disposition. [Benchmark evidence](../research/w2-throughput-followup-20261117.md), [compatibility notes](../research/fabric-overlay-comparison.md) |
| Content | Automated Logistics registered six blocks. Joy of Creation passed registration, a seat recipe probe and selected rendering and advancement checks. [Logistics log](../server-baseline/evidence/w3-current-automated-logistics-probe.log), [Joy verification](../research/joy-verification.md), [feature probes](../research/w3-current-feature-probes.md) |
| Startup and transport | The development pack passed localhost join and save. An earlier Tailcraft localhost join was followed by a watchdog crash; a later bounded repeat reached the world and ran for about 16 minutes without reproducing it. The cause and sustained multiplayer stability remain open. [Development join](../research/current-development-join.md), [Tailcraft repeat](../research/W9-bounded-repeat.md) |
| Release | Review the exact snapshot's rights and platform rules before publication. [Release gate](distribution-release-gate.md), [historical archive evidence](release-snapshot.md) |

<a id="configuration"></a>

## Configuration

- **Connected:** Disable six-sided gearboxes, redstone-link wildcards and empty fan catalysts.
- **Worldgen:** Sparse Structures uses `spreadFactor = 1.25` without the mansion override. Tectonic uses `elevation_boost = 0.05` and `vertical_scale = 1.125`.
- **ServerCore:** Use generated defaults at `config/servercore/{config,optimizations}.yml`. The upstream optimized example contains keys absent in 1.5.19. [Corrected-path boot](../research/current-expanded-server-test.md)
- **Generator Accelerator 2:** Experimental trial `2.0.21.259`; do not treat startup evidence as gameplay or performance validation. `config/generatoraccelerator2/compat.toml` sets `takeOver = false` to retain current optimization paths and `worldgenWarnings = "all"`; `config/generatoraccelerator2/gpu.toml` disables terrain and biome OpenCL for CPU-first testing. These partial overrides ship in `config/` on both sides, not `defaultconfigs/`; verify runtime loading and reconcile existing worlds. Back up worlds first. Exact pin and runtime gates: [GA2 review](../research/generator-accelerator-2.md). No speedup is established.
- **Server defaults:** Create's 1,024-block limit applies to its contraptions. Aeronautics uses the separate Sable limit. Deep Seas' 40,000-block HYBRID threshold falls back to CLASSIC above that size. [Rationale and exact keys](../defaultconfigs/README.md)
- **Backups:** Fast Async Backups exposes runtime commands. Creation, rotation and restore remain unverified.

## Candidate trials

The ledger has 492 rows for 485 labels. 180 have an assessment or decision. Select candidates by gameplay value, exact compatibility and overlap. A technical pass qualifies a candidate for the combined trial.

| Candidate | Technical outcome |
| --- | --- |
| Another Furniture 4.0.3 | **Pinned for private playtest.** Combined client and dedicated-server startup passed. Furniture, moving-contraption and multiplayer behavior remain untested. Resource rights remain a release review item. |
| Create Train Lights 1.2.0 | **Pinned for private playtest.** Combined startup passed. Light, train assembly/direction/network behavior untested. Track AGPL obligations before release. |
| Create: Vibrant Vaults 0.3.2 | Hold. Dedicated-server boot and client initialization passed. An open report identifies a placement crash with this exact version and Create 6.0.10. [Upstream #20](https://github.com/ZLT9/create-vibrant-vaults/issues/20) |
| Create: Sound of Steam 0.9.2.1 | **Pinned for private playtest.** Combined startup passed; the Open Loader alias prevents the previously observed haunted-whistle texture warning. Gameplay and older Schematicannon/Tracker Bar reports remain untested. [Combined trial](../research/w4-combined-candidate-trial-20261117.md) |
| Create: Copycats+ 3.0.11 | **Pinned for private playtest.** Combined startup passed. A private Open Loader override corrects the Sable selector to the existing `copycats:copycat_board`; in-world catwalk physics remain untested. [Upstream #437](https://github.com/copycats-plus/copycats/issues/437) |

The four promoted candidates completed a combined startup trial in a GA2-free snapshot based on `6e9d8ca`, with `131` client and `102` server mod references. The server reached `Done (12.326s)` and cleanly stopped; the client completed resource initialization in `45.553s`. Exact archive hashes, install verification, startup diagnostics and limitations are in the [combined trial report](../research/w4-combined-candidate-trial-20261117.md). The receipt does not cover later optimization, compatibility-layer or GA2 work.

The three Create candidates were each previously tested in their own overlay with all 113 client and 92 dedicated-server baseline JARs verified by SHA-512. Their clients completed resource loading with the OpenAL null backend. No client opened a world. Exact pins, upstream dispositions and logs are recorded in the local trial receipt at `run/trial-create/results.json`.

## Work order

Prepare the playtest build on the agent machine. Agent acceptance covers exact artifacts, dependencies, pack validation, archive installation, startup and content registration. The user owns gameplay and balance testing, multiplayer load and authenticated joins after the playtest build is ready.

| ID | Workstream | Agent deliverable |
| --- | --- | --- |
| **W1** | Compatibility | Reproduce technical defects, verify exact upstream artifacts and dispositions, and fix demonstrated conflicts. The live EMI cauldron sample passed. |
| **W2** | Technical benchmarks | Keep reproducible engine and world-generation diagnostics when they inform pack configuration. The [C2ME throughput comparison](../research/w2-throughput-followup-20261117.md) is complete for its fixed region. |
| **W3** | Pack integration | Verify candidate dependencies, content registration, data and configuration loading, and clean client and dedicated-server startup. Carry forward the existing Automated Logistics and Joy of Creation evidence. |
| **W4** | Candidate promotion | Select distinct gameplay additions in parallel by feature area. Pin exact artifacts and dependencies in isolated overlays, run technical pack trials, then combine successful candidates and verify the combined playtest manifest. Record candidate → trial → pinned or deferred, with reasons. The remaining catalog backlog is a source of candidates and does not gate playtest preparation. |
| **W5** | Playtest archives | At `7aae49f`, both mrpacks rebuilt byte-identically; clean install, dedicated boot, and offline localhost in-world evidence are recorded in the [W5 validation receipt](../research/w5-playtest-validation-20261118.md). Revalidate after pin changes. |
| **W6** | Distribution clearance | Before public release, review exact binary and override terms, notices and allowed hosting for the selected platform. |
| **W8** | Player wiki | Turn accumulated references into a player guide after the mod list stabilizes. |
| **W9** | Tailcraft port | The bounded localhost repeat reached the world for about 16 minutes without reproducing the earlier watchdog crash. Diagnosis and sustained multiplayer validation remain open. See the [repeat receipt](../research/W9-bounded-repeat.md) and [port report](../research/w9-tailcraft-port.md). |
| **W10** | Packwiz → Pakku evaluation | No cutover. Isolated archive parity and Prism payload checks passed; hosted CI provisioning, Prism delivery, and install/boot/join on migration output remain open. See the [migration report](../research/w10-pakku-migration.md). |
| **W11** | Candidate review | Reconcile every row in `research/candidates.csv` and record a sourced disposition. Check exact 1.21.1 NeoForge artifacts, dependencies, sides, overlap, and upstream issues; send promising candidates through W4. Prefer fewer mods when they cover the same need. Do not block playtest preparation on the remaining backlog. See the [consolidation review](../research/w11-consolidation-review.md). |

## User playtest checklist

Once the playtest build is ready, the user will evaluate gameplay, progression, balance, controls, visuals and shaders, authenticated joins, and multiplayer load. Record user findings as follow-up issues. Flight, routes, cauldron brewing, machine behavior, frame times, save migration and launcher updates are useful playtest checks.

[Build and verification commands](building.md).
