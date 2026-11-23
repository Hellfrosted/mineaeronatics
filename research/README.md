# Research and test evidence

`research/` holds dated investigations, candidate audits and test receipts. Every record applies only to the versions, artifacts and environment it names. The authoritative build inputs are the [Pakku manifest and lock](w10-pakku-slice/full-source/); current priorities and closed work live in the [pack catalog](../docs/pack-catalog-and-work-orders.md).

Authority rules:

- The [candidate reconsideration ledger](candidate-reconsideration-ledger-2026-11-22.csv) is authoritative for all 647 dispositions. If a report disagrees with it, the ledger wins.
- `ADD` means stage an exact artifact for an isolated trial. It is not a pack pin and not baseline approval.
- Frozen ledgers and dated reports below are traceability records. Later decisions supersede their wording without rewriting it.
- A boot or install proves only startup. Terrain, gameplay, multiplayer and performance claims need separate evidence.

## Current decisions and acceptance

- [Candidate reconsideration — 2026-11-22](candidate-reconsideration-2026-11-22.md): owner-directed dispositions, ranked shortlist, staged overlay proposal and gates.
- [HOLD resolution — 2026-11-23](hold-resolution-2026-11-23.md): exact artifacts, binary sources and remaining gates for the former HOLD rows.
- [Pakku cutover](w10-pakku-cutover-20261119.md): build parity, dedicated runtime, hosted CI and private Prism acquisition.
- [W3 Geology pin history](w3-geology-pin-history.md): consolidated upstream review, 6.0.1 runtime, 6.0.2 trial and the TFMG CE combined trial that set the active pins.
- [GA2 final client world join](ga2-final-client-world-join.md), [generator-accelerator-2](generator-accelerator-2.md): experimental optimizer and its unmet performance gates.
- [W9 current voice gate](w9-current-voice-gate-20261119.md): W9 closeout; Windows transport and voice deferred.
- [Hands-on Delight addition](hands-on-delight-addition-20261120.md): scoped addition record.

## Candidate pipeline

Start with [candidate decisions](candidate-decisions.md): it defines the authority rules, disposition counts, canonical data files and reading order. The [authoritative ledger](candidate-reconsideration-ledger-2026-11-22.csv) holds all 647 dispositions; [intake](candidates.csv) preserves the original requests.

- **Reasoning and evidence:** [reconsideration](candidate-reconsideration-2026-11-22.md), [hold resolution](hold-resolution-2026-11-23.md), [trial receipts](candidate-trial-receipts-2026-11-22.md) (runtime evidence only), [discovery](candidate-discovery-2026-11-22.md) (historical provenance).
- **Preserved topic screens:** [W11 consolidation review](w11-consolidation-review.md), [mainstream alternatives](w11-mainstream-alternatives.md), [YUNG investigation](yung.md), [candidate promotion audit](candidate-promotion-audit.md).
- **Superseded audit layers** (older ledgers, inventory sweep, audit batches, expansion batches and Modrinth fallback report) were retired from the tree; they are listed in [candidate decisions](candidate-decisions.md) and recoverable from Git history.

## Workstream receipts

- **W2 performance:** [fixed-region benchmark](w2-performance-benchmark-20261117.md), [throughput follow-up](w2-throughput-followup-20261117.md), [coordinator cleanup](coordinator-cleanup-20261117.md). No GA2 speedup established.
- **W3 integration:** [feature probes](w3-current-feature-probes.md), [Geology pin history](w3-geology-pin-history.md).
- **W4 candidates:** [combined trial](w4-combined-candidate-trial-20261117.md), [deco addon trial](w4-deco-addon-trial.md), [simulated copycats trial](w4-sim-copycats-trial-20261118.md), [storage screen](w4-storage-screen-20261118.md).
- **W5 baseline:** [playtest validation](w5-playtest-validation-20261118.md), [independent server ZIP](w5-independent-server-zip-20261118.md).
- **W9 multiplayer:** [Tailcraft port](w9-tailcraft-port.md), [Accessories control](w9-accessories-control.md), [bounded repeat](W9-bounded-repeat.md), [unexpected approval](w9-unexpected-approval.md), [multiplayer smoke](multiplayer-smoke.md), [current development join](current-development-join.md).
- **W10/W11:** [Pakku cutover](w10-pakku-cutover-20261119.md), [consolidation review](w11-consolidation-review.md).

## Gameplay and compatibility

- **Flight and engineering:** [Aeronautics](aeronautics.md), [flight](flight.md), [Create optimization](create-optimization.md), [integration](integration.md), [enchantment industry](enchantment-industry.md), [Joy of Creation verification](joy-verification.md).
- **World and systems:** [Aether and magic](aether-magic.md), [combat](combat-compat.md), [server testing](server.md), [optimizations](optimizations.md), [TerraFirmaGreg reference study](terrafirmagreg-modern.md), [reference packs](reference-packs.md).
- **Client and data:** [client feasibility](client-feasibility.md), [desktop test](desktop-test.md), [recipe viewer conflict](recipe-viewer-conflict.md), [datapack delivery](datapack-delivery.md), [Fabric overlay comparison](fabric-overlay-comparison.md), [current expanded server test](current-expanded-server-test.md).
- **Version audits:** [latest version audit](latest-version-audit.md), [pack version audit](pack-version-audit-20261117.md).

## Build and distribution

- [Build/install archive check](client-mrpack-check.md), [server ZIP evidence](../server-baseline/evidence/server-zip-validation.md), [distribution review](distribution-review.md), [expanded inventory](distribution-expanded-inventory.md), [platform scope](distribution-platform-scope.md), [override provenance](expanded-override-rights.md), [TMRV rights](tmrv-094-distribution-rights.md), [TMRV fork installation](tmrv-fork-archive-install.md). These are historical inputs to the [release gate](../docs/distribution-release-gate.md), not clearance for a new snapshot.

## Pre-Pakku historical snapshots

Retained for comparison only. They describe Packwiz-era manifests and tools that no longer exist:

- [Frozen full-server test](full-server-test.md), [post-change server test](postchange-server-test.md), [0.1.0 version audit](pack-version-audit-20261117.md), [latest-version audit](latest-version-audit.md), [datapack delivery](datapack-delivery.md).

The remaining files are preserved as scoped evidence and working notes. Search by filename or topic; do not treat an older result as current without checking its artifact hashes and follow-up reports.
