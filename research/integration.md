# Integration and configuration investigation

Snapshot: 2026-11-16. Latest means the newest **Modrinth-listed compatible release** returned for Minecraft 1.21.1 and NeoForge, unless marked beta. Version metadata is a candidate filter, not a compatibility test; these have not been installed or tested together. Check other distribution channels and re-query before freezing a build.

## Recipe and item browsing

| Candidate | Latest observed | Recommendation and overlap |
| --- | --- | --- |
| [EMI](https://modrinth.com/mod/emi/version/5sIPA1To) | 1.1.24+1.21.1+neoforge release | Core viewer. Preserve the explicit no-JEI requirement. |
| [TMRV](https://modrinth.com/mod/tmrv/version/pEhG9g9P) | 0.9.0+mc.21.1 release | Requires EMI and declares JEI incompatible. It runs supported JEI plugins with EMI; plugin support is not a guarantee for every integration. Version 0.9.0 adds asynchronous plugin loading and per-plugin configuration: test recipe categories, duplicates and client startup with the final pack. |
| [EMI++](https://modrinth.com/mod/emixx/version/AwvnugPB) | 2.1.0 **beta**; no release-labelled NeoForge 1.21.1 file in API result | Promising candidate: configurable collapsible item groups and villager trades in one mod, which makes a separate trades mod redundant unless a test shows missing coverage. Requires EMI and [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge), already present in the current manifest. Listing states rebalanced trades are unsupported. Evaluate beta stability and custom grouping configuration; default group quality has not been validated. |
| [EMI Ores](https://modrinth.com/mod/emi-ores/version/V2MXZKsX) | 1.3+1.21.1+neoforge release | Candidate for ore distributions. Verify actual datapack/modded ore definitions and Tectonic settings against generated world; displayed info is not proof of actual distribution. |
| [EMIffect](https://modrinth.com/mod/emiffect/version/S6Q6duUj) | 2.1.6+mc1.21.1 release | Candidate for status-effect information. Verify magic effects and EMI categories. |
| [EMI Recipe Sharing](https://modrinth.com/mod/emi-recipe-sharing/version/1ZPkYzR8) | 1.21.1-1.0.4 release | Candidate for multiplayer; test chat links and permissions on the chosen client/server versions. |
| [EMI Trades Reborn](https://modrinth.com/mod/jbECV090) | Compatible listing | Hold: trades overlap EMI++. Consider only if it covers meaningful missing cases with EMI++ trade view disabled. |
| [EMI Loot](https://modrinth.com/mod/emi-loot/version/0.7.9%2B1.21%2Bneoforge) | 0.7.9+1.21+neoforge | Optional. Shows loot tables; evaluate whether revealing loot and extra category volume improves onboarding. Verify any loot-script modifications actually appear before relying on it. |

No dependency list above should be taken as complete: inspect each selected jar's NeoForge metadata and transitive requirements, including its client/server side, before installation.

## Terrain and structures

[ Tectonic 3.0.28 for NeoForge 21.1](https://modrinth.com/datapack/tectonic/version/n4iyW7aB) requires [Lithostitched](https://modrinth.com/mod/lithostitched); API reports latest compatible release 1.8.1-neoforge-21.1. The actual Tectonic jar also declares Apollib >=1.1.6, and contains Apollib 1.1.6 as a nested jar. Avoid adding a second copy without resolving the effective dependency graph. Do not rely solely on platform dependency metadata.

The upstream [config source](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/common/main/java/dev/worldgen/tectonic/config/ConfigState.java) documents `global_terrain.vertical_scale` (above-sea-level terrain stretching; default 1.125) and `global_terrain.elevation_boost` (boosts mountains/plateaus more strongly than lowlands; default 0). Its [holder](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/common/main/java/dev/worldgen/tectonic/Tectonic.java) names `tectonic.json`. This source checkout is 3.0.25, not proven identical to the 3.0.28 release: verify generated 3.0.28 config and choose a modest elevation boost through seeded comparison, mountain clipping and playable-build-height tests. Do not confuse maximum build height with mountain elevation, or claim a numerical setting achieves 'slightly' higher mountains without visual comparison.

[Sparse Structures 3.0](https://modrinth.com/mod/qwvI41y9/version/MoJZpi20) supports NeoForge 1.21.1 and declares NeoForge >=21.1.162. Its [documentation](https://modrinth.com/mod/qwvI41y9) identifies `config/sparsestructures.json5` and `spreadFactor`, which scales structure spacing and separation; set `spreadFactor: 1.25` after generating the exact version's config. This is a **linear spacing** multiplier, not a promise of exactly 25% fewer structures. The project also documents `customSpreadFactors`, `/dumpstructuresets`, and an Alex's Caves exception that uses factor 1. Verify against actual selected structures and source version, and test new chunks after configuration is finalized; existing chunks will not be retroactively regenerated.

## Create: Connected

[Create: Connected 1.3.3](https://modrinth.com/mod/create-connected/version/Xe7EqzfQ) declares Minecraft [1.21.1,1.22), NeoForge >=21.1.200, Create >=6.0.10 in its shipped `META-INF/neoforge.mods.toml`. The inspected [source](https://github.com/hlysine/create_connected/blob/be43db74eec507325aa29c19cdef11e25f7d02c1/src/main/java/com/hlysine/create_connected/config/CFeatures.java) generates feature keys using registry paths under `features`; its [block and item registrations](https://github.com/hlysine/create_connected/blob/be43db74eec507325aa29c19cdef11e25f7d02c1/src/main/java/com/hlysine/create_connected/registries/CCBlocks.java) indicate `six_way_gearbox`, `redstone_link_wildcard`, and `empty_fan_catalyst`. Fan catalyst variants depend on the empty catalyst feature. Candidate setting is `[features]` with each of those three keys set to `false` in the generated common TOML. The common config says server values override clients. Verify generated filename, exact jar/source match and effectiveness in recipes, EMI, creative tabs, existing items, and multiplayer before considering the user's requested removal complete. Setting the separate `allowDualWildcardLink` flag alone does not disable wildcard links.

## Shaders

[Complementary Reimagined r5.9.3](https://modrinth.com/shader/complementary-reimagined/version/Bqen1mJX) and [Euphoria Patches 1.10.5-r5.9.3](https://modrinth.com/mod/euphoria-patches/version/QMsRXtSJ) are a matching latest release pair in the queried API. [Iris 1.8.14-beta.1](https://modrinth.com/mod/iris/version/KduFYu4t) is marked release in the API despite the beta suffix and explicitly references Sodium 0.8.13. Verify the Iris jar's actual version range and test the full renderer combination; Aeronautics reports known Iris visual problems. Test moving blocks/ships, water, transparency, HUD and performance; distribute shaders as opt-in, initially disabled. Confirm shader redistribution terms before packaging.

## Distribution

AutoModpack is out of scope. The supported end-user path is a published reference-only Modrinth pack, with CurseForge publication considered separately. Modrinth archive references point clients at the official Modrinth CDN URLs, so the pack does not rehost third-party jars. Validate clean installation, updates, rollback, client/server separation and preservation of user settings through the selected launcher or platform before publication.
