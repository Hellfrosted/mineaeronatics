# Hammer upgrade and side audit

Snapshot: 2026-11-16; [Hammer manifest](hammer-modrinth.index.json), [Modrinth API versions endpoint](https://docs.modrinth.com/api/operations/getprojectversions/), filtered by `1.21.1` and `neoforge`. The table names newest result by publish ordering and does **not** establish compatibility or performance. A version ID uniquely identifies the candidate and links to the official project version. No client launch or benchmark was performed. Where the latest result is alpha, that is called out rather than silently choosing an older file. Check hashes, metadata, exact requirements and the complete selected set at installation time.

## Incompatibilities and cautions

- **Do not add ScalableLux** to the Sable pack on either side. The [Sable 2.0.6 jar](https://cdn.modrinth.com/data/T9PomCSv/versions/fg9dTRz9/sable-neoforge-1.21.1-2.0.6.jar) has `[[dependencies.sable]] modId = "scalablelux"; type = "incompatible"` in `META-INF/neoforge.mods.toml` with no version restriction. No override or bypass. This is a direct binary constraint, not an inferred performance risk.
- The same jar declares Sodium versions below `0.8.12-alpha.2+mc1.21.1` incompatible. The API's latest 0.8.13 is a candidate, not proof of rendering correctness; see the [reported Sodium/Sable issue](https://github.com/CaffeineMC/sodium/issues/3668). Validate exact Sodium, Iris, Flywheel and Sable combinations, including shader-off flights.
- C2ME 0.4.0-alpha.0.124 is the latest returned and is an alpha. A [reported C2ME/Sable crash](https://github.com/RelativityMC/C2ME-neoforge/issues/79) merits a controlled A/B reproduction; it does not prove that every version crashes. Hold C2ME from a release build until chunk generation, save/reload and flying-sublevel stress tests pass.
- Sable's `neoforge.mods.toml` supplies Lithium mixin overrides for entity cramming, chunk access/ticking and tick scheduler. Preserve those overrides and inspect logs; do not assume all Lithium optimizations are active or compatible without flight tests.
- Hammer specifies files marked both-side even where current project metadata says `server_side=required, client_side=unsupported` (e.g. ServerCore). Its full pack is client-side and such files can serve the integrated server. Do not translate Modrinth project-level "unsupported" mechanically into packwiz server-only. The table shows the **original Hammer file flags**, not a verified final deployment assignment. Inspect selected jar metadata and exercise both dedicated and integrated server. [Packwiz metadata](https://packwiz.infra.link/reference/pack-format/mod-toml/) defines server as dedicated server, client as client including integrated server, and both as all installations; pack exporters and AutoModpack must be tested, including optional components and dependency closure.
- Better Block Entities latest lists Sodium as required; Fzzy Config lists Kotlin for Forge; Particle Core requires both; Structure Layout Optimizer requires Resourceful Config. These are API dependency edges only; inspect jar metadata and versions too.
- Hammer shipped overrides in its `.mrpack` under `overrides/config/modpack_defaults/`, plus Crash Assistant config. Review or migrate them deliberately; blindly copying them to regular config paths may change first-launch behavior. Its FerriteCore default includes a commented warning concerning a threading-detector optimization. No overrides have been adopted by this research.

## Candidate mapping

`C` and `S` are the original manifest client/server flags (`required` or `unsupported`); they are not independent validation of supported installation sides. [Version links](https://docs.modrinth.com/api/operations/getversion/) identify exact API results.

| Project | Hammer file | C / S | Newest compatible-filter result |
| --- | --- | --- | --- |
| Config Manager | `ConfigManager-neoforge-1.21.x-1.0.1.jar` | required / required | [1.0.1 (release)](https://modrinth.com/mod/configmanager/version/PoltHx1P) |
| Crash Assistant | `CrashAssistant-neoforge-1.20.6-1.21.4-1.11.11.jar` | required / unsupported | [1.11.12 (release)](https://modrinth.com/mod/crash-assistant/version/18SR4EJw) |
| ImmediatelyFast | `ImmediatelyFast-NeoForge-1.6.11+1.21.1.jar` | required / unsupported | [1.6.15+1.21.1-neoforge (release)](https://modrinth.com/mod/immediatelyfast/version/EJzmEPZV) |
| Ixeris | `Ixeris-4.6.0+1.21.1-neoforge.jar` | required / unsupported | [4.6.11+1.21.1-neoforge (release)](https://modrinth.com/mod/ixeris/version/SMNtHcH8) |
| Kerria | `Kerria-1.3.2+1.21.1-neoforge.jar` | required / unsupported | [1.4.0+1.21.1-neoforge (release)](https://modrinth.com/mod/kerria-opt/version/POBg9RhE) |
| ScalableLux | `ScalableLux-neoforge-0.3.0-alpha.0.6-all.jar` | required / required | [0.3.0-alpha.0.8+1.21.1 (alpha)](https://modrinth.com/mod/scalablelux/version/9KuFoPhC) — **exclude: Sable conflict** |
| Async Logger | `asynclogger-2.2.1+1.21.1-neoforge.jar` | required / unsupported | [2.2.3+1.21.1-neoforge (release)](https://modrinth.com/mod/asynclogger/version/z6QoWGKq) |
| Better Block Entities | `bbe-neoforge-1.3.4-beta.3+mc1.21.1.jar` | required / unsupported | [1.3.4+mc1.21.1 (release)](https://modrinth.com/mod/better-block-entities/version/JgYqDEaQ) |
| Concurrent Chunk Management Engine (NeoForge) | `c2me-neoforge-mc1.21.1-0.4.0-alpha.0.116.jar` | required / required | [0.4.0-alpha.0.124+1.21.1 (alpha)](https://modrinth.com/mod/c2me-neoforge/version/VACgDPOc) — **hold: alpha and interaction report** |
| Cloth Config API | `cloth-config-15.0.140-neoforge.jar` | required / required | [15.0.140+neoforge (release)](https://modrinth.com/mod/cloth-config/version/izKINKFg) |
| Dynamic FPS | `dynamic-fps-3.11.4+minecraft-1.21.0-neoforge.jar` | required / unsupported | [3.11.4 (release)](https://modrinth.com/mod/dynamic-fps/version/T238FZpQ) |
| Entity Culling | `entityculling-neoforge-1.10.5-mc1.21.1.jar` | required / unsupported | [1.12.1 (release)](https://modrinth.com/mod/entityculling/version/DDaDZQ47) |
| FerriteCore | `ferritecore-7.0.3-neoforge.jar` | required / required | [7.0.3-neoforge (release)](https://modrinth.com/mod/ferrite-core/version/x7kQWVju) |
| Fzzy Config | `fzzy_config-0.7.6+1.21+neoforge.jar` | required / required | [0.7.7+fix1+1.21+neoforge (release)](https://modrinth.com/mod/fzzy-config/version/jRuOkBAG) |
| Kotlin for Forge | `kotlinforforge-5.12.0-all.jar` | required / required | [5.13.0 (release)](https://modrinth.com/mod/kotlin-for-forge/version/9ZlVvei8) |
| Lithium | `lithium-neoforge-0.15.4+mc1.21.1.jar` | required / required | [mc1.21.1-0.15.4-neoforge (release)](https://modrinth.com/mod/lithium/version/DDUrRVCA) |
| ModernFix | `modernfix-neoforge-5.27.20+mc1.21.1.jar` | required / required | [5.27.27+mc1.21.1 (release)](https://modrinth.com/mod/modernfix/version/ZDZENbHH) |
| Particle Core | `particle_core-0.3.3+1.21+neoforge.jar` | required / unsupported | [0.3.3+1.21+neoforge (release)](https://modrinth.com/mod/particle-core/version/2QF4NhZD) |
| Resourceful Config | `resourcefulconfig-neoforge-1.21-3.0.11.jar` | required / required | [3.0.11 (release)](https://modrinth.com/mod/resourceful-config/version/lSbyRD6v) |
| ServerCore | `servercore-neoforge-1.5.19+1.21.1.jar` | required / required | [1.5.19+1.21.1 (release)](https://modrinth.com/mod/servercore/version/6N9hXiRa) |
| Sodium | `sodium-neoforge-0.8.12+mc1.21.1.jar` | required / unsupported | [mc1.21.1-0.8.13-neoforge (release)](https://modrinth.com/mod/sodium/version/uMOpc5uV) |
| Structure Layout Optimizer | `structure_layout_optimizer-neoforge-1.0.12.jar` | required / required | [1.0.13+1.21.1-neoforge (release)](https://modrinth.com/mod/structure-layout-optimizer/version/cn0D1llp) |
| Fast Noise | `zfastnoise-1.0.13+1.21.1+neoforge.jar` | required / required | [1.0.13+1.21.1+neoforge (release)](https://modrinth.com/mod/zfastnoise/version/9vSFkDAr) |

## Verification needed

Resolve direct and transitive dependencies using artifact metadata, add only justified optimizations, verify content hashes, and run a clean dedicated-server boot and isolated client playtest. Compare A/B startup, frame-time, p95/p99 server ticks, memory and save integrity with the same seed and workloads. Check generated configs on both sides and per-world overrides, then test ships crossing chunks, physics, lighting, and reconnect/restart. A loader launch alone does not establish compatibility for 10–15 players.
