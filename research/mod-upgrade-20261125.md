# Private pack upgrade to 0.1.2 — 2026-11-25

Audit of 0.1.1: 134 current, 10 newer matching, four non-Modrinth. Verified all ten candidates against official SHA-512; adopted eight, leaving 142 current and two held. No change to Minecraft 1.21.1 / NeoForge 21.1.266, side scopes, overrides, external or embedded pins, or W5.

| Project | 0.1.1 pin | 0.1.2 pin | Scope |
| --- | --- | --- | --- |
| OctoLib | `bhZqwctG` | 0.6.3.3 `aIleBDMN` | Both |
| Create: Cyber Goggles | `n6rRMglY` | 8.8.5 `b39ZaMYw` | Client |
| Curios API | `KJsZIQrT` | 9.6.1 `8lywiRts` | Both |
| Sophisticated Core | `URsV4WGl` | 1.5.43.2504 `h272jVeM` | Both |
| Sophisticated Storage | `t9QwDIi8` | 1.6.22.2244 `LpU1yDLJ` | Both |
| Aeronautics Structures | `lwgkR66t` | 1.4 `NGkhoehn` | Both |
| Diegesis API | `NtPfqNAL` | beta.19.3 `qdHilqgt` | Both |
| Hands-on Delight | `QYD6Cuyd` | 1.7.2 `YeyKY46N` | Both |

## Held together: Sodium and Flerovium

The all-latest 0.1.2 client reached server login but failed while loading the world. The client logged `Critical injection failure` for `bufferNormal` in `veil.neoforge.mixins.json:compat.sodium.DefaultFluidRendererMixin`; the server did not see Sable UDP authentication. This is a different failure from the [0.1.1 Sodium beta.1 trial](mod-upgrade-20261124.md).

Sable 2.0.6 ships Veil 4.3.2. The exact nested JAR injects at `ModelQuadView.getTexV(I)F` inside `DefaultFluidRenderer.writeQuad`. That call is present in Sodium 0.8.13, but the 0.8.14-beta.2 JAR calls `ModelQuadView.sodium$getTexV(I)F`. The newest published Veil 4.5.2 still targets the old name. Official Veil and Sodium issue searches found no matching report for this exact failure; the [Sodium changelog](https://modrinth.com/mod/sodium/version/bTgVRS6I) warns that its mixin rename can break other mods.

Keep Sodium 0.8.13 (`uMOpc5uV`) and Flerovium 1.2.0 (`PHD5rYo3`) together. Flerovium 1.2.1 (`Qb7RuLp3`) explicitly requires Sodium `[0.8.14-beta.2,0.9)`. Do not remove Sable or override Veil to chase a rendering prerelease; retest when a compatible release exists. The all-latest and held server archives are identical because the two held mods are client-only.

## Verification and limits

Local evidence: `run/mod-upgrade-followup.lDr2lj/` and `run/mod-upgrade.iwg8kV/` (0.1.1 save test). The AllTheLeaks target `OctoRenderManager` has a different package in both OctoLib pins; the warning and missing mitigation remain.

The [Cyber Goggles fix](https://github.com/ForgeStove/CreateCyberGoggles/issues/115) names the exact 8.8.4 / Aeronautics 1.3.3 / Sable 2.0.6 combination and the invalid-packet disconnect on releasing the staff hotkey. In `held-fresh-staff-aim/`, bound the hotkey, grabbed a two-block Sable body with physics enabled, then released the hotkey while the mouse button was still down. Screenshots show the staff beam before release and the original hotbar item restored after release; the server still listed the player, saved and exited 0. This clears the reported hold/release path for this fixture, not every staff action. Hands-on Delight's [bottle issue](https://github.com/Pocky-l/handson-delight/issues/62) describes a different mod combination and does not establish a local behavior change.

Verified 147 client refs/JARs and 113 server ZIP JARs. Repeated the [0.1.1 rendered fresh and shader replay tests](mod-upgrade-20261124.md#runtime-checks): Sable UDP, body mass 4.25 and saved position within 0.001 blocks on replay, save and exit 0. The same llvmpipe GLSL warning remains.

The 0.1.1 and 0.1.2 server ZIPs independently opened copies of a populated 0.1.0 fixture. Each preserved 17 amethyst shards in a Sophisticated Storage barrel, moved all 17 through a hopper to a vanilla barrel, and retained them there after save and restart. CC: Tweaked preserved computer ID 41 and ran its existing `startup.lua`, incrementing a persistent counter 1 → 2 → 3 across the two boots. The 0.1.2 server also placed both Aeronautics Structures balloon variants with `/place structure`; saved chunk palettes contain the envelope blocks. Forced placement does not measure natural frequency or terrain fit.

## Private artifacts

The canonical rebuild matched all three tested artifacts byte-for-byte.

| Path under `run/mod-upgrade-followup.lDr2lj/canonical-0.1.2/` | SHA-256 |
| --- | --- |
| `pair/client.mrpack` | `3ef238b9310c1e01e512b58d695b95a9952cdb53c191a80e25e0202fb410aae8` |
| `pair/server.mrpack` | `5cb7de9c30e478fb4d92bc910a539fbe1909ba0cceb0613a997e475dfca248b0` |
| `server.zip` | `52d7b69e0688b3dcb639d3a1b63b1dfcdce010ab939caae7e497a515ffae12a8` |

[Fresh install and rollback precautions](../docs/building.md) · [Geology defects](current-pack-verification-20261124.md#recipe-defect-and-isolated-mitigation) · [Human playtest gates](current-pack-verification-20261124.md#human-playtest-acceptance)
