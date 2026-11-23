# Research and test evidence

`research/` holds dated investigations, candidate audits, and test receipts. Each record applies only to its stated versions, artifacts, and environment. The authoritative build inputs are the [Pakku manifest and lock](w10-pakku-slice/full-source/); current priorities live in the [pack catalog](../docs/pack-catalog-and-work-orders.md). Frozen ledgers and dated reports are kept for traceability — do not edit them to match later decisions.

## Candidate decisions

- [Candidate reconsideration — 2026-11-22](candidate-reconsideration-2026-11-22.md): owner-directed dispositions for 647 candidates. The [ledger](candidate-reconsideration-ledger-2026-11-22.csv) is authoritative if report and ledger disagree. `ADD` means stage an exact artifact for an isolated trial; it is not a pack pin.
- [HOLD resolution — 2026-11-23](hold-resolution-2026-11-23.md): exact artifacts, binary sources and remaining gates for the former HOLD rows.
- [Candidate discovery](candidate-discovery-2026-11-22.md): provenance of the newly discovered candidates. Historical snapshot; not updated by later owner decisions.
- [Candidate trial receipts](candidate-trial-receipts-2026-11-22.md): runtime evidence only; never changes a disposition.
- [Hands-on Delight addition](hands-on-delight-addition-20261120.md): scoped addition record.

The [candidate intake](candidates.csv) and the [2026-11-16](candidate-audit-ledger-2026-11-16.csv) and [2026-11-22](candidate-audit-ledger-2026-11-22.csv) audit ledgers are frozen snapshots. Later dispositions supersede their wording without rewriting it.

## Current acceptance and open work

- [Pakku cutover evidence](w10-pakku-cutover-20261119.md): build parity, dedicated runtime and private Prism first acquisition.
- [W3 TFMG/Geology combined trial](w3-tfmg-geology-combined-trial.md): current pins for Geology 6.0.2 and TFMG Community Edition 1.3.3a and the recipe-parse result.
- [W5 private playtest archive validation](w5-playtest-validation-20261118.md): historical full-pack install, boot and localhost evidence; predates the current pins.
- [W9 bounded localhost repeat](W9-bounded-repeat.md): follow-up to the Tailcraft watchdog incident; sustained multiplayer remains unverified.
- [W4 combined candidate trial](w4-combined-candidate-trial-20261117.md): scope and results for the four promoted candidates.
- [Generator Accelerator 2 trial](generator-accelerator-2.md): experimental integration and its runtime/performance gates.
- [W11 consolidation review](w11-consolidation-review.md): earlier source-audit pass; superseded for dispositions by the 2026-11-22 reconsideration.
- [Distribution review](distribution-review.md), [expanded inventory](distribution-expanded-inventory.md), and [override provenance](expanded-override-rights.md): historical inputs to the current [release gate](../docs/distribution-release-gate.md), not clearance for a new snapshot.

## Topic investigations

- **Pack and compatibility:** [candidate audits](candidate-audits.md), [promotion audit](candidate-promotion-audit.md), [version audits](latest-version-audit.md), [recipe-viewer investigation](recipe-viewer-conflict.md), [datapack delivery](datapack-delivery.md), and [Fabric overlay comparison](fabric-overlay-comparison.md).
- **Gameplay and systems:** [Aeronautics](aeronautics.md), [flight](flight.md), [Aether and magic](aether-magic.md), [combat](combat-compat.md), [optimizations](optimizations.md), and [server testing](server.md).
- **Build and distribution:** [reference pack study](reference-packs.md), [platform scope](distribution-platform-scope.md), and [TMRV distribution evidence](tmrv-094-distribution-rights.md).
- **Tailcraft:** [NeoForge port and full-pack test](w9-tailcraft-port.md), [Accessories control](w9-accessories-control.md), and the [bounded repeat](W9-bounded-repeat.md).

The remaining dated files are preserved as scoped evidence and historical working notes. Search by filename or topic; do not treat an older result as current without checking its artifact hashes and follow-up reports.
