# Server screening — 2026-11-16

Historical recommendations, not results. [Current build and operator steps](../docs/building.md) · [Load evidence](current-pack-verification-20261124.md#stock-dedicated-chunk-workload)

- [ServerCore](https://github.com/Wesley1808/ServerCore/blob/main/docs/config/OPTIMIZED.md): the optimized example trades vanilla behavior for speed. Test activation ranges and dynamic distances with farms, remote machines and moving entities before changing defaults.
- [C2ME NeoForge](https://github.com/RelativityMC/C2ME-neoforge/issues/76): alpha parallel generation, loading and I/O; custom-generator interaction needs an isolated seeded comparison.
- [Chunksmith](https://github.com/Kishku7/Chunksmith): NeoForge pregeneration with optional client LOD. Validate all intended dimensions, disk use and restart after worldgen settings are final.
- [Spark](https://github.com/lucko/spark): compare idle, exploration, machines and simultaneous vehicles. Record median/p95/p99 tick times against the 50 ms budget, peak stalls, CPU, heap/GC and active players. Profile client renderers separately.
