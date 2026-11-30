# Pack catalog and work orders

## Pack direction

Create and Aeronautics anchor engineering, exploration and logistics. Keep basic flight accessible without programming, avoid redundant storage and loot that skips progression, and target 10–15 players on server and a five-year-old gaming laptop on client. Shaders stay optional and off by default. [Gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/)

## Work order

1. Run the authenticated two-player flight, docking and reconnect checks in the [playtest checklist](../research/current-pack-verification-20261124.md#human-playtest-acceptance), starting from the [0.1.2 private build](../research/mod-upgrade-20261125.md). Local rendered joins and command-driven motion are not human flight tests.
2. Test survival progression separately with the [exact-JAR Geology alias trial](../research/current-pack-verification-20261124.md#recipe-defect-and-isolated-mitigation). Stock Geology 6.0.2 skips 75 uppercase recipe paths; four restored actions do not prove full progression. [Pin history](../research/w3-geology-pin-history.md)
3. Measure frame pacing, optional shaders, new terrain generation and 10–15-player load. [Chunk workload evidence](../research/current-pack-verification-20261124.md#stock-dedicated-chunk-workload) does not establish a GA2 speedup or stall-free flight.

Freeze candidates during the controls. Defer Create Deco, Simulated Copycats, Windows transport, voice and publication. Do not replace the [delivered W5 build](../research/w5-playtest-validation-20261118.md); it predates Geology and is not the current pack. [Candidate decisions](../research/candidate-decisions.md)

<a id="data-warnings-at-startup"></a>
<a id="playtest-status"></a>

## Known issues

- Keep Joy of Creation; do not add ScalableLux (Sable incompatibility), standalone JEI or Ars Nouveau. EMI/TMRV is the chosen stack; TMRV's advanced adapter showed zero recipes. [Recipe viewer checks](../research/recipe-viewer-conflict.md)
- [OpenLoader guards](../research/datapack-delivery.md) suppress 16 Connected catalyst errors without Dye Depot; the present-item drop branch remains untested. Aether: Basic Ores was removed. [Accessories control](../research/w9-accessories-control.md)
- [Tectonic #377](https://github.com/Apollounknowndev/tectonic/issues/377) treats the matching overlay warning as informational, not an explanation for same-seed terrain variation. Exact dispositions are still missing for the C2ME client-module warning on dedicated and Lithium/ModernFix `getTemperature` overlap. [Benchmark](../research/w2-throughput-followup-20261117.md) · [compatibility evidence](../research/fabric-overlay-comparison.md)

## Configuration

[Config references](../overrides/config/) include Connected restrictions, Sparse Structures spacing, Tectonic height changes and generated ServerCore defaults. [Server defaults](../defaultconfigs/README.md) explain the separate Create and physics limits. [GA2](../research/generator-accelerator-2.md) stays CPU-first with takeover disabled; its experimental settings live in `config/` on both sides.
