# Pack catalog and work orders

## Pack direction

[Pack direction](learn.md#pack-direction): why this pack exists, and the constraints below are judged against.

## Work order

1. Run the authenticated two-player flight, docking and reconnect checks in the [playtest checklist](../research/current-pack-verification-20261124.md#human-playtest-acceptance), starting from the current 0.1.5 pair ([0.1.4/0.1.5 receipt](../research/promotions.md#trial-promotion-2026-12-13-014)). Local rendered joins and command-driven motion are not human flight tests ([why](learn.md#verification-and-evidence)).
2. Test survival progression separately with the [exact-JAR Geology alias trial](../research/current-pack-verification-20261124.md#recipe-defect-and-isolated-mitigation). Stock Geology 6.0.2 skips 75 uppercase recipe paths; four restored actions do not prove full progression. [Pin history](../research/archive/nov-2026-receipts.md#w3-geology-and-tfmg-pin-history)
3. Measure frame pacing, optional shaders, new terrain generation and 10–15-player load. [Chunk workload evidence](../research/current-pack-verification-20261124.md#stock-dedicated-chunk-workload) does not establish a GA2 speedup or stall-free flight.

Freeze candidates during the controls. Defer Windows transport, voice and publication. (Create Deco shipped in 0.1.3; Simulated Copycats was removed again in 0.1.5 — see the [0.1.4/0.1.5 receipt](../research/promotions.md#trial-promotion-2026-12-13-014).) [Candidate decisions](../research/candidate-decisions.md) · [Mod registry (all evaluated mods, in-pack marks)](../research/mod-registry.csv) · [Current pack mod list](../research/pack-mods.csv)

<a id="data-warnings-at-startup"></a>
<a id="playtest-status"></a>

## Known issues

- Keep Joy of Creation; do not add ScalableLux (Sable incompatibility), standalone JEI or Ars Nouveau. EMI/TMRV is the chosen stack; TMRV's advanced adapter showed zero recipes. [Recipe viewer checks](../research/archive/nov-2026-receipts.md#emi-and-tmrv-compatibility-2026-11-17)
- [OpenLoader guards](../research/archive/nov-2026-receipts.md#openloader-datapack-evidence-2026-11-16) suppress 16 Connected catalyst errors without Dye Depot; the present-item drop branch remains untested. Aether: Basic Ores was removed. [Accessories control](../research/archive/nov-2026-receipts.md#w9-accessories-renderer-ab-2026-11-17)
- [Tectonic #377](https://github.com/Apollounknowndev/tectonic/issues/377) treats the matching overlay warning as informational, not an explanation for same-seed terrain variation. Exact dispositions are still missing for the C2ME client-module warning on dedicated and Lithium/ModernFix `getTemperature` overlap. [Benchmark](../research/archive/nov-2026-receipts.md#w2-c2me-throughput-and-create-probe-2026-11-17) · [compatibility evidence](../research/archive/nov-2026-receipts.md#tectonic-overlay-and-dedicated-startup-warnings-2026-11-1617)

## Configuration

How sides and overrides work: [Sides and overrides](learn.md#sides-and-overrides). The tracked files themselves live in [config references](../overrides/config/) — Connected restrictions, Sparse Structures spacing, Tectonic height changes, generated ServerCore defaults — and [server defaults](../defaultconfigs/README.md), which spell out the separate Create and physics limits. [GA2](../research/archive/nov-2026-receipts.md#generator-accelerator-2-trial) stays CPU-first with takeover disabled; its experimental settings live in `config/` on both sides.
