# Private pack mod upgrade — 2026-11-24

**0.1.1**, superseded by [0.1.2](mod-upgrade-20261125.md): 20 mods and one shader updated; Minecraft 1.21.1, NeoForge 21.1.266, scopes, overrides and W5 unchanged.

## Pin decisions

Official Modrinth audit: 122 current, 21 updated, one held; no release-to-beta pins. Filter: Minecraft 1.21.1 / NeoForge (Iris for the shader).

| Project | Old ID | New ID | New version |
| --- | --- | --- | --- |
| AsyncParticles | `LyxMDfQT` | `3Svh1w9H` | 21.1.4.14 |
| Euphoria Patches | `QMsRXtSJ` | `fqKNZqvM` | 1.11.2-r5.10 |
| CC: Tweaked | `KNdTEfUA` | `2jhB1Ii4` | 1.122.0 |
| Create: Aeronautics | `44pLdPGg` | `demX2roU` | 1.3.3 |
| Throwable Rope Connector | `xWhHGjw5` | `appTe0Pt` | 0.5.1 |
| Create: Cyber Goggles | `ESGzkVjz` | `n6rRMglY` | 8.8.4 |
| Curios | `yohfFbgD` | `KJsZIQrT` | 9.6.0 |
| Entity Culling | `DDaDZQ47` | `8uamSG2K` | 1.12.2 |
| GeckoLib | `Grwn5rUB` | `nxAPSFAR` | 4.9.4 |
| Immersive Optimization | `h2tTmurt` | `8pYXaw9M` | 0.3.0 |
| Iron's Lib | `dgH7P81J` | `26w23ufT` | 2.4.0 |
| Iron's Spells 'n Spellbooks | `slKLosTb` | `Gzh2DpBL` | 3.16.4 |
| Moonlight Lib | `yBea1yLM` | `FhoIf5nd` | 3.8.5 |
| Sophisticated Backpacks | `tJnK2DE1` | `8YikAvYD` | 3.26.23.2263 |
| Sophisticated Core | `hhok4NTk` | `URsV4WGl` | 1.5.42.2496 |
| Sophisticated Storage | `acJAaBrG` | `t9QwDIi8` | 1.6.20.2239 |
| Supplementaries | `ry2Njtnv` | `JuYIXjpy` | 4.1.4 |
| Create: Towed | `lyPZNTBl` | `cVpH244Y` | 1.3.0 |
| Complementary Reimagined | `Bqen1mJX` | `RKfUB9VC` | r5.10 |
| Diegesis API | `gc2Jh01U` | `NtPfqNAL` | 1.0.0-beta.19 |
| Hands-on Delight | `VJO4zGaI` | `QYD6Cuyd` | 1.7.1 |

**Sodium stays on 0.8.13 (`uMOpc5uV`).** With all 22 newer files, Sodium 0.8.14-beta.1 (`qk9r3MKW`) failed before a client join (exit 255): `@Shadow method sodium$getSprite in sodium-neoforge.mixins.json:core.model.quad.BakedQuadMixin from mod sodium was not located in the target class net.minecraft.client.renderer.block.model.BakedQuad. No refMap loaded.` Reverting only Sodium restored the rendered join; the server MRPACK was byte-identical between arms. [Iris `KduFYu4t`](https://modrinth.com/mod/iris/version/KduFYu4t) names 0.8.13 as its dependency. The [Sodium beta notes](https://modrinth.com/mod/sodium/version/qk9r3MKW) and [#3955](https://github.com/CaffeineMC/sodium/pull/3955) describe mixin changes; neither identifies which interaction caused this pack's crash. The related reports [Iris #3233](https://github.com/IrisShaders/Iris/issues/3233), [Iris #3243](https://github.com/IrisShaders/Iris/issues/3243) and [Sodium #3861](https://github.com/CaffeineMC/sodium/issues/3861) involve different errors or versions and do not establish a fix for this exact combination.

External pins held: publishers listed GA2 `2.0.21.259` and TMRV `0.9.4`; a CurseForge index mirror (official page inaccessible) listed AllTheLeaks `1.1.16`. Unpatched Alternate Current `PCNyL6v4` advertises 1.21.1, but its loader metadata excludes it.

## Runtime checks

Local evidence: `run/mod-upgrade.iwg8kV/`. Verified 147 client refs (size, SHA-1 and SHA-512), 147 installed client JARs and 113 matching server ZIP JARs.

- `compatible-fresh`: Java 21, offline loopback, Xvfb/llvmpipe, scratch-only warning bypass. Rendered join with Sable UDP, gold/wool body mass 4.25, save and exit 0.
- `compatible-replay-shaders-retry.log`: copied 0.1.0 body `1f15a06d-3b4c-4443-be77-498b3ba0e699` retained mass 4.25 and position within 0.001 blocks. Sable UDP, rendered Complementary r5.10 + Euphoria 1.11.2, save and exit 0. llvmpipe logged `GLSL 4.60 is not supported` and compiler warnings; no target-GPU claim.
- [Geology](current-pack-verification-20261124.md#recipe-defect-and-isolated-mitigation) defects remained; no alias overlay. Do not reuse 0.1.0 recipe totals.

## Private artifacts

All three rebuilt byte-identically; 55 repository tests and `git diff --check` passed.

| Path under `run/mod-upgrade.iwg8kV/canonical/` | SHA-256 |
| --- | --- |
| `pair/client.mrpack` | `60853da2479ff6db6ce1ccef3af202d8dec38486baf24eaa47bb3577d7d6dc94` |
| `pair/server.mrpack` | `f8d7df89930cdcd46ba32a26932b6e7c48903fcc56caa40b474495af5da2986f` |
| `server.zip` | `7c0b7158456f8a7484ba8b86db1568549ece5e06da003e761ea17a11a4935325` |

[Fresh install and rollback precautions](../docs/building.md) · [Human playtest gates](current-pack-verification-20261124.md#human-playtest-acceptance)
