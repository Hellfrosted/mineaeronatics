# Pack catalog and work orders

This page owns gameplay direction, candidate decisions, and work orders. The [Pakku manifest and lock](../research/w10-pakku-slice/full-source/) define the active build; the [configuration map](../openwiki/architecture/game-configuration.md) explains where changes take effect. Trial outcomes below apply only to the snapshots cited. The [candidate reconsideration ledger](../research/candidate-reconsideration-ledger-2026-11-22.csv) is authoritative for dispositions; [candidate decisions](../research/candidate-decisions.md) is the human-readable entry point and [candidate intake](../research/candidates.csv) preserves the original requests.

<a id="pack-direction"></a>

## Pack direction

Create and Aeronautics anchor engineering, exploration and logistics. Keep basic flight approachable without programming, avoid redundant storage and backpack addons, and watch for loot that skips progression. Target 10–15 players and a five-year-old gaming laptop. Complementary shaders are optional and off by default. [Gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/)

<a id="known-issues"></a>
<a id="data-warnings-at-startup"></a>
<a id="playtest-status"></a>

## Decisions and open issues

| Area | Decision and evidence |
| --- | --- | --- |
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

The authoritative [candidate reconsideration ledger](../research/candidate-reconsideration-ledger-2026-11-22.csv) has 647 dispositions: 88 ADD, 384 TRIAL, 149 CONSOLIDATE, 6 HOLD and 20 REJECT. The older 492-row W11 intake ledger is frozen evidence. `ADD` is permission to stage an exact artifact for an isolated trial, not a pack pin. Select candidates by gameplay value, exact compatibility and overlap; a technical pass qualifies a candidate for the combined trial.

| Candidate | Technical outcome |
| --- | --- | --- |
| Another Furniture 4.0.3 | **Pinned for private playtest.** Combined client and dedicated-server startup passed. Furniture, moving-contraption and multiplayer behavior remain untested. Resource rights remain a release review item. |
| Create Train Lights 1.2.0 | **Pinned for private playtest.** Combined startup passed. Light, train assembly/direction/network behavior untested. Track AGPL obligations before release. |
| Create: Vibrant Vaults 0.3.2 | Hold. Dedicated-server boot and client initialization passed. An open report identifies a placement crash with this exact version and Create 6.0.10. [Upstream #20](https://github.com/ZLT9/create-vibrant-vaults/issues/20) |
| Create: Sound of Steam 0.9.2.1 | **Pinned for private playtest.** Combined startup passed; the Open Loader alias prevents the previously observed haunted-whistle texture warning. Gameplay and older Schematicannon/Tracker Bar reports remain untested. [Combined trial](../research/w4-combined-candidate-trial-20261117.md) |
| Create: Copycats+ 3.0.11 | **Pinned for private playtest.** Combined startup passed. A private Open Loader override corrects the Sable selector to the existing `copycats:copycat_board`; in-world catwalk physics remain untested. [Upstream #437](https://github.com/copycats-plus/copycats/issues/437) |
| Aeronautics: Simulated Copycats 1.3.2 | **Defer from this build.** The isolated trial passed dedicated startup, placement of five representative blocks, and client resource loading. It did not exercise the assembly physics and flight balance that justify the addon. No combined trial or pin. [Isolated trial](../research/w4-sim-copycats-trial-20261118.md) |
| Create: Geology | **6.0.2 active; 6.0.1 owner-playtested.** The exact 6.0.1 build passed owner playtest, agent dedicated boot, separate-client in-world join, representative terrain and crafting, save, and cleanup; it accounted for 43 recipe parse failures, including 17 `create_geology`/`tfmg` IDs, and the crafting check did not establish full progression. The active pack pins 6.0.2 with TFMG Community Edition 1.3.3a and a shared recipe-fix datapack; the follow-up server reported zero `create_geology` parse failures. [Geology pin history](../research/w3-geology-pin-history.md). Neither pin is permanent nor automatically latest; review compatible releases, pin exact deterministic builds, and run normal boot/worldgen/recipe regression tests before adopting. Historical acceptance applies to 6.0.1; delivered W5 archive predates Geology. |
| Create Deco 2.1.3 | **Defer from this build.** The narrow placard recipe override registered and two isolated client starts passed; crafting, assembly, and unassisted server exit remain unverified. [Isolated trial](../research/w4-deco-addon-trial.md) |

The four promoted candidates completed a combined startup trial in a GA2-free snapshot based on `6e9d8ca`, with `131` client and `102` server mod references. The server reached `Done (12.326s)` and cleanly stopped; the client completed resource initialization in `45.553s`. Exact archive hashes, install verification, startup diagnostics and limitations are in the [combined trial report](../research/w4-combined-candidate-trial-20261117.md). The receipt does not cover later optimization, compatibility-layer or GA2 work.

The three Create candidates were each previously tested in their own overlay with all 113 client and 92 dedicated-server baseline JARs verified by SHA-512. Their clients completed resource loading with the OpenAL null backend. No client opened a world. Exact pins, upstream dispositions and logs are recorded in the local trial receipt at `run/trial-create/results.json`.

## Work order

The delivered W5 build passed clean install, dedicated boot, registration, and offline localhost in-world testing on the agent machine. The current pack also carries Create: Geology and passed the agent checks below. The delivered copy is unchanged. The remaining work concentrates on candidate validation and targeted fixes when a concrete defect is found. Pakku is authoritative; no publication or player-guide work is needed during private development. Closed workstreams are indexed below.

| ID | Workstream | Status and next gate |
| --- | --- | --- |
| **W3** | Pack integration | The exact Geology 6.0.1 build passed client join, representative worldgen and crafting. An isolated 6.0.2 trial fixed the pickaxe tag but reproduced all 43 recipe failures; the active development pack now pins Geology 6.0.2 and TFMG Community Edition 1.3.3a on both sides, with a shared datapack that fixes the Svack result ID, restores original Create recipes, and removes obsolete Geology overrides. The follow-up server loaded with zero recipe parse errors. [Geology pin history](../research/w3-geology-pin-history.md). No W5 replacement is proposed. |
| **W4** | Candidate consolidation and tests | Revisit candidates only when they add a genuine capability or consolidate overlapping ones. Use exact artifact/dependency checks and isolated trials, then record pin/defer. Create Deco and Simulated Copycats need behavior/assembly checks. |
| **W5** | Playtest baseline | Human-reported Geology acceptance belongs in follow-up evidence; do not overwrite the delivered archive until a new snapshot is validated. Keep delivery reproducible across version updates. |
| **W9** | Dedicated-server multiplayer | Agent-only dedicated join, save, shutdown, and cleanup passed for the current Pakku archives. Windows transport and voice are deferred, not passed. Keep the historical watchdog investigation closed. [Closeout receipt](../research/w9-current-voice-gate-20261119.md). |
| **W10** | Pakku cutover | Complete. Exact parity, dedicated runtime, GitHub-hosted CI and private Prism first acquisition passed. Live Prism update and save-preserving rollback remain optional and unverified. [Cutover evidence](../research/w10-pakku-cutover-20261119.md) |
| **W11** | Candidate consolidation follow-up | Full source audit complete. Revisit only promising or problematic candidates. Prefer fewer mods when they cover the same need (under 50,000 downloads is skepticism, not automatic exclusion), with exact compatibility and behavior checks. [Consolidation review](../research/w11-consolidation-review.md). |

## Closed workstreams

Closed work stays here rather than being repeated in the main work order. New, concrete defects become new targeted entries on the original workstream; completed evidence does not mean ongoing maintenance of every candidate.

| ID | Closed scope | Evidence |
| --- | --- | --- |
| W1 | Compatibility baseline: referenced startup problems controlled, cauldron/EMI checks completed. | [Recipe checks](../research/recipe-viewer-conflict.md), [Accessories control](../research/w9-accessories-control.md) |
| W2 | Fixed-region benchmark and GA2 fixed-workload comparison; no GA2 speedup claim. | [Benchmark](../research/w2-throughput-followup-20261117.md), `run/w2-ga2/ab-driver.log` |
| W3 | Baseline integration: startup, registration and selected feature probes. | [Feature probes](../research/w3-current-feature-probes.md) |
| W5 | Baseline archives rebuilt byte-identically; clean install, dedicated boot, registration and offline localhost join passed. Private client archive delivery and its SHA-256 check are recorded in the receipt. | [Validation receipt](../research/w5-playtest-validation-20261118.md) |
| W10 | Pakku cutover: exact build parity, dedicated runtime, hosted CI and private Prism first acquisition passed. Live update and save-preserving rollback remain unverified. | [Cutover evidence](../research/w10-pakku-cutover-20261119.md) |
| W11 | Four source-audit shards (492 intake rows) completed and accepted; alias/issue limitations preserved in row-specific evidence. Superseded for dispositions by [the 2026-11-22 reconsideration](../research/candidate-reconsideration-2026-11-22.md). | [Consolidation review](../research/w11-consolidation-review.md) |

The delivered baseline does not automatically include later candidate pins. Prism import and human playtest belong to the user and are not agent completion claims. W6 publication clearance and W8 player guide are deferred while this is a private development pack, not hidden active tasks.

## User playtest checklist

The verified client archive is ready to import from Downloads on DSKT-Quang via **Prism Launcher → Add Instance → Import**. No workstation import or game launch has been verified. The user will evaluate gameplay, progression, balance, controls, visuals and shaders, authenticated joins, and multiplayer load. Record user findings as follow-up issues. Flight, routes, cauldron brewing, machine behavior, frame times, save migration and launcher updates are useful playtest checks.

[Build and verification commands](building.md).
