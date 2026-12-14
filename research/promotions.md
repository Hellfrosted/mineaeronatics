# Promotions (consolidated 2026-12-14)

Merged verbatim from the dated source files listed per section; each section heading is the source file's original title. Consolidation commit: see `research/README.md` layout note.


## Private pack mod upgrade — 2026-11-24

_Source: `research/mod-upgrade-20261124.md` (pre-consolidation path)._

**0.1.1**, superseded by [0.1.2](#private-pack-upgrade-to-012-2026-11-25): 20 mods and one shader updated; Minecraft 1.21.1, NeoForge 21.1.266, scopes, overrides and W5 unchanged.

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


## Private pack upgrade to 0.1.2 — 2026-11-25

_Source: `research/mod-upgrade-20261125.md` (pre-consolidation path)._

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

The all-latest 0.1.2 client reached server login but failed while loading the world. The client logged `Critical injection failure` for `bufferNormal` in `veil.neoforge.mixins.json:compat.sodium.DefaultFluidRendererMixin`; the server did not see Sable UDP authentication. This is a different failure from the [0.1.1 Sodium beta.1 trial](#private-pack-mod-upgrade-2026-11-24).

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


## Trial promotion — 2026-12-04

_Source: `research/trial-promotion-20261204.md` (pre-consolidation path)._

The 0.1.2 isolated trial receipts are now pinned in the Pakku source. Nothing was downloaded or booted here; this records a manifest and lock change plus the exact pins it uses.

## Promoted

Twenty-six candidates with a passing receipt plus every required dependency that was not already locked. Sides follow the trial staging: rows 20, 79 and 372 ran server-only and stay `SERVER` in the lock, with `BOTH` in the manifest so single-player still loads them, the same convention the rest of the pack uses.

| Row | Project | Version | Lock side |
| --- | --- | --- | --- |
| 20 | Weightworks | `CFwGl4Gr` 1.0.1 | SERVER |
| 24 | Create: Copyfoxies | `3p7AS7dV` 2.2.1 | BOTH |
| 37 | Create Aeronautics × Curios API Compat | `mFcxlsvt` 2.0 | BOTH |
| 48 | Create Aeronautics Lift Patch | `b5GqYXEI` 1.1.0 | BOTH |
| 65 | Simulated Gauges | `LWK7hUmm` 1.1.0 | BOTH |
| 67 | Create Aeronautics: Discovery | `bhDula1K` 2.2.0 | BOTH |
| 69 | Sticky Wheels | `deDogNwF` 0.0.3 | BOTH |
| 73 | Create: Offroad Narrow Roads | `oArFA0XU` 0.4 | BOTH |
| 74 | Create Aeronautics: Burner Fuel | `e0B0nsFU` 1.0.2 | BOTH |
| 76 | Simulated Copycats | `6zbD44Qe` 1.3.2 | BOTH |
| 78 | Create: Linear Bearing | `8SJdnoXS` 1.3.5 | BOTH |
| 79 | Create Aeronautics: Structures | `zqu3Dyza` 1.0.0 | SERVER |
| 86 | Aeronautics: Dyeable Components | `kOW3VwPl` 1.0.4 | BOTH |
| 90 | Big Tires | `K2JKOkgi` 1.0.0-beta3 | BOTH |
| 92 | Create: Wings Plus | `NmJER9Ru` 1.4.5 | BOTH |
| 96 | Create: Docking Connectors+ | `DakIvSv7` 2.1.1 | BOTH |
| 120 | Create Deco | `qrcMVoBD` 2.1.3 | BOTH |
| 125 | Create: Design n' Decor | `uQsIRky8` 2.2b | BOTH |
| 131 | Create: Alloyed | `VtGEohEU` 3.0.12 | BOTH |
| 133 | Create: Vibrant Vaults | `t17qYXjn` 0.3.2 | BOTH |
| 135 | Torchmaster | `JmlakQNo` 21.1.13 | BOTH |
| 146 | Slice & Dice | `D6mQaFRW` 4.3.4 | BOTH |
| 151 | Create: More Girder | `24zvpwoC` 2.3.0 | BOTH |
| 165 | Trash Cans | `TbzPls06` 1.1.2 | BOTH |
| 254 | Born in Chaos | `ttcWWp3r` 1.7.6 | BOTH |
| 372 | Let Me Despawn | `83U4ROV4` 1.26.11.1 | SERVER |

Dependency-only pins, all locked because a promoted candidate lists them as required and the pack did not have them yet:

| Dependency | Version | Lock side | Needed by |
| --- | --- | --- | --- |
| Create: Deployer API | `Ft787w8j` 1.1.0 | BOTH | Simulated Gauges |
| Linear Bearings Fix | `MQ6XuOMQ` 1.0.3 | BOTH | Linear Bearing |
| Strut Your Stuff | `BOTN7zzN` 1.3.1 | BOTH | More Girder |
| SuperMartijn642's Config Lib | `qKL9jM75` 1.1.8 | BOTH | Trash Cans |
| SuperMartijn642's Core Lib | `Bmsxj5pY` 1.1.26b | BOTH | Trash Cans |
| Almanac | `hvOxynOa` 1.26.11.1 | SERVER | Let Me Despawn |

Simulated Gauges 1.1.0 does not declare Deployer in its version metadata, but the trial receipts show the JAR needs it at runtime, so Deployer is pinned and listed in the Simulated Gauges dependency set. Almanac bundles Dungeon Config (`7C0Yf4dy`) as an embedded dependency, so no separate project is locked for it.

## Not promoted

- **Rows 260 and 514 (Chunky, ChunkyBorder).** Both passed, but they are replacement-only trials: the user requirement keeps Chunksmith, which is still locked. Promoting either would add a second pregenerator.
- **Row 108 (Create: More Envelopes 10.0.0, CurseForge).** The project has no Modrinth file, so it cannot be a Modrinth lock entry. It is now an `export-pins.json` external pin (`mods/create_more_envelopes-10.0.0-neoforge-1.21.1.jar`, `BOTH`), which is the route the four existing CurseForge and GitHub pins already use.
- **Rows 125, 92 and 146 in the native score.** Their passes are the later local isolated runs, not counted run metric. They are promoted on their own receipts.

## Checks

`python3 tools/validate-pack.py` reports the export pins and override checksums valid, and `python3 tools/audit-pakku.py --inventory` accepts the manifest and lock: 176 projects on both sides, one Modrinth file each, every side in the allowed set. The three dangling required-dependency ids that the audit tolerates are unchanged and predate this change (`deep-aether` → `kkmrDlKT`, `sable-vmp-compatibility` → `wnEe9KBa` and `u58R1TMW`).

## Build and join
`bash tools/build-pakku.sh run/mod-upgrade-followup.lDr2lj/canonical-0.1.2/private <pakku-1.5.0.jar> <out>` exported the 0.1.3 pair (144 kB Modrinth profile, 313.5 MB server pack, 38s) with 181 client and 146 server files. Every one of the 26 promoted slugs is `required` on both sides, and the only extras are the five external pins. A full reference check downloaded all 181 client and 146 server `modrinth.index.json` files and matched every sha512 and size.

The dedicated server then ran from `tools/build-server-zip.py` output (147 server mods, 547.8 MB) against the client from the same pair:

| Check | Result |
| --- | --- |
| Dedicated boot | `Done (10.665s)` on the first world, `Done (3.432s)` after restart |
| Client join | `PackPilot joined the game`, Sable `UDP authentication complete` |
| Weightworks (20) | `copycats:copycat_block` assembled in Sable reports `Mass: 0.01`, not the frozen `1.0`, and still `0.01` after a dedicated restart |
| Linear Bearing (78) | `linearbearing:linear_bearing` placed and re-read |
| Trash Cans (165) | `trashcans:item_trash_can` given |
| Big Tires (90) | `bigtires:huge_tire` given |
| Create Deco (120) | `createdeco:gold_coin` ×4 given |
| Slice and Dice (146) | `sliceanddice:slicer` given |
| Design n' Decor (125) | `dndecor:granite_millstone` placed and re-read |
| Save and stop | `save-all flush`, clean `stop`, all dimensions saved |

Design n' Decor logs 256 `Couldn't parse element … dndecor:<block>` loot-table errors on every boot and has no `dndecor` item registry for those blocks, which is exactly what its isolated receipt (`candidate-125-8kpum2yk`) also logged; it is probed with `setblock` instead of `give` for that reason. The 21 `Sable: Failed to apply tag physics properties … copycat_dence/copycat_step` lines and the client's `Unable to load model` lines (`born_in_chaos_v1` tombstones, `createmoregirder` copycat segments) are likewise present in the candidate receipts for those same rows, so they are properties of those JARs rather than of this promotion.

`tools/build-server-zip.py` needed one fix to build that server pack: Pakku wrote Modrinth URLs already percent-encoded, and the downloader encoded them a second time (`alloyed-3.0.12%252B1.21.1-neoforge.jar` → HTTP 400). It now normalises `url` with `quote(unquote(...))` before fetching, which keeps the three affected pins (`create-alloyed`, `aeronautics-dyeable-components`, `borninchaos`) downloadable without editing the lock.

This is still a pin change plus a smoke test, not a gameplay verdict. The receipts cover placement, crafting, restart persistence and dedicated-server restart for each row; they do not establish a full survival progression path, general compatibility or performance. The publication gate is unchanged.


## Trial promotion — 2026-12-13 (0.1.4)

_Source: `research/trial-promotion-20261213.md` (pre-consolidation path)._

The 473-row isolated-trial index merged in PR #1 (`8447992`) is now pinned in the Pakku
source as pack **0.1.4**: 600 Modrinth lock projects (176 → 600), 79 external pins
(5 → 79), 3 embedded JARs. Client export has 678 files, server export 644 index files
plus 3 embedded JARs (647 server mods in the ZIP). Generation script (kept with the
evidence, outside git): `run/gm/2026-12-13-promote-473/promote.py`, driven by the
receipt index in [receipts.md](candidate-trials/receipts.md) — every row's
`run/candidate-intake/<receipt>/completed.json` JAR list (primary + staged
dependencies, exact SHA-512s, staged sides), cross-checked against the index pins.
The 27 rows + dependencies already promoted in 0.1.3 matched by SHA-512 and were not
re-pinned. Publication remains blocked by [the release gate](distribution-release-gate.md);
this is a private pin change plus boot tests, not a gameplay verdict.

## What was added

- **424 Modrinth pins** (414 trial primaries/deps + direct adds below) from the 473
  index: every distinct trial JAR not already in 0.1.3, staged sides mapped to Pakku
  sides (both → BOTH; the one server-only trial, row 106, → SERVER lock / BOTH manifest
  per pack convention).
- **74 external pins**: 65 CurseForge (forgecdn URLs derived from CF file ids, SHA-512
  verified against trial bytes), 6 GitHub releases, 1 FTB maven, 1 bare-CF-id, SRTG
  (GitHub). Modrinth lock URLs are stored fully decoded (the 0.1.3 alloyed convention);
  Pakku re-encodes once on export.
- **Embedded JARs** (private Pakku overrides, pattern follows Alternate Current):
  `mineaero-shipregistry-shim-1.0.0.jar` (row 93 Ship Manager dedicated-server payload
  shim, source in `research/candidate-trials/shipregistry-shim/`, trial-exact bytes) and
  `MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` (intake-repacked trial bytes:
  placeholders expanded, malilib-extra submod dropped; the publisher file now served at
  the same Modrinth version id contains an unexpanded `${mod_id}` template FML rejects).
- **TMRV flipped CLIENT → BOTH** in export pins: its `jei` provider must sit server-side
  for rows 363/364/617/665 ([evidence](distribution.md#tmrv-and-jei-requiring-candidates-the-hold-premise-was-wrong-2026-12-12)).
- **Mods Optimizer override** shipped as a private override
  (`config/mods_optimizer/mods-database-override.json`): `both` for `toomanyrecipeviewers`,
  `jei`, `photon`, `betterbiomeblend(+reblend)`, `jeresources`, `libipn`, `mafglib`,
  `malilib`, `particle_core`, `rollingtones`, `emi_create_schematics`, `emitrades` —
  BOTH-side content/libs its database misclassifies as client-only (photon is
  hard-required by AeroIE; without the override the optimizer renames JARs to
  `.jar.client` on the dedicated server and mod loading fails).
- **Server heap default raised 6 → 8 GiB** in `tools/build-server-zip.py`
  (`USER_JVM_ARGS`): 6 GiB OOMs during datapack load at this mod count; 8 GiB boots clean.

## Direct adds (user-requested 2026-12-13, not in the 473 index)

19 JARs pinned exactly and included in the boot tests: Create Electro-Energetics
1.21.1-1.1.4, Create More: Package Couriers 2.3.1, Create: Gears n' Kinetics 1.0m,
Create: Mixed Casing 1.1.1, Create: Upsizing 1.2.0 (+ required Pehkui 3.8.3),
Create: Delete and Repeat 1.3.0, Create:Treadmill 1.17, LocalizedWeather 1.4.3,
Cosmonautics: Planetary Expansion 1.0.5.1 (CF beta), Cosmonautics Low Earth Objects
1.2.1 (CF), Create Nuclear 2.0.2 (Planetary Expansion's required dep), CC: Graphics
0.2.1, CC:Tweaked Unicode Support **1.0.4** (substituted: user's linked 1.0.2 hard-pins
computercraft exactly 1.120.2, pack has 1.122.0), Advanced Peripherals 0.8.2a,
CC: HUD Glasses 0.1.4-beta, CC: Terminals 0.1.1, KubeJS Tweaks 1.0.7 (CF), SRTG
1.0.1 (GitHub). Create: Full Bloom 1.0.2 was direct-added then removed (below).
Dynamic Clouds was not added: zero 1.21.1 builds exist on any loader.

## Not promoted, and why

Detail lives in the generator's `EXCLUDED_FILES` / notes; summary:

- **Row 642** (Universal Grid): hard-pins `refinedstorage 2.0.0-beta.7` exactly;
  rows 556/607 require `[2.0.0,)`/`[2.0,)` — one RS version cannot satisfy both.
- **Rows 637/648**: need `pondererlib-0.1.2-nofw`; CF file 9747865 now serves a build
  bundling Flywheel (duplicate mod id), the -nofw bytes are unavailable.
- **Row 592** (More Wizards): compiled against spell_engine 1.8.19's Armor API, removed
  in kept 1.10.9; its RegisterEvent CNFE cascades registry failures to other mods.
- **Rows 602 + 31** (PonderJS + Delivery Required): three-way jarjar Flywheel resolution
  (Create 1.0.6 + PonderJS 1.0.5 + pre-existing Vanillin 1.0.4) resolves **1.0.4** on the
  client, breaking simulated/simulatedcoasters/synaxis (≥1.0.6). Excluding the new
  PonderJS restores the 0.1.3 resolution; Vanillin (frozen pack) stays.
- **Row 171** (vbextras): combined-pack client crash — `BabyModels` static-init failure
  via its RenderType mixin during mod construction.
- **Row 373** (Lightspeed): combined-pack crash at `SharedConstants` init
  (CNFE for its bootstrap-agent class); isolated pass stands.
- **Row 160** (LongNBTKiller): its FriendlyByteBuf mixin breaks LittleTiles' redirect.
- **Row 161** (Streamotes): JPMS split package `com.madgag.gif.fmsware`, also bundled by KubeJS.
- **Row 536** (Create Track Map): JPMS split package `com.typesafe.config.impl`, also
  bundled by TabTps (kept).
- **Row 39** (Iron's Sable Compat): `RaycastBuilderMixin` redirect finds 0 targets combined.
- **Row 502** (BetterBiomeBlend 1.4.1): same modid as kept bbrb 1.5.2 (row 501).
- **Dimensional Sable standalone** (row 52 dep): bundled inside Cosmonautics (row 51).
- **Full Bloom** (direct add): clean `stop` crashes — its config-unload handler throws
  after all dimensions save, hanging JVM exit on live worker threads.
- **Duplicate-project variant pins** (one kept per project): create-radars kept
  0.4.9.4-1.21.1 (row 46 hard range `[0.4.9.4,0.5.0)`; row 99's 5.1.1 consequently ships
  older than trialed), vanillabackport kept 1.2.2 (row 171 `[1.2,)`), creativecore kept
  2.13.57 (row 580 `[2.13.56,)`), fragmentum 5.4.0, quark 488, zeta 1.1-40, relics
  0.12.11, spell_engine 1.10.9, refinedstorage 2.0.9 (primary pins kept where ranges allow).
- **Moonlight 3.9.3** (row 625 dep): project already locked at 3.8.5; locked pin kept.
- **Publisher-replaced Modrinth files**: ponderjs (excluded), mezz_config (API now serves
  the `-standalone` file at the same version id — accepted, row 379), MagicLib (embedded
  trial repack instead, above).
- **User-requested removals** (side-chat directives, all verified absent from HEAD):
  Create: New Age, Distant Horizons (+ SeedGen direct-add dropped), Regions Unexplored,
  Nature's Spirit (+ natures_delight dependent), Atmospheric, Let's Do: BloomingNature,
  Environmental, Northstar (+ cnbridge dependent), Noisiumed (Fast Noise kept), Deep Space,
  Flowing Fluids (Streams Reflowing stays), Create: Autonavigation, Create: AeroFreight.
- Rows 260/514 (Chunky replacements) remain out; Chunksmith stays.

## Boot verification (agent machine, Java 21, dedicated)

`tools/build-server-zip.py` built a 647-mod server ZIP (1,897.6 MB) from the Pakku pair
(client.mrpack 2,240,573 B / server.mrpack 2,223,341 B). Results:

| Check | Result |
| --- | --- |
| Fresh dedicated boot | `Done (66.973s)`, all dimensions saved, clean `stop`, exit 0 |
| Restart on same world | `Done (42.517s)`, saved, exit 0 |
| SRTG preset world (`terraintool:continents`) | `Done (78.546s)`, exit 0, natives load on x86_64 Linux |
| Mods Optimizer on server | renames only 15 pure-client JARs; protected modids load |

Known non-fatal noise: 188 recipe-parse errors at datapack load, all candidate-internal
(top: delightfulcreators 34, createframed 32, garnished 30, create_compressed 16,
aether_ores 16 — the known legacy `item`-key schema, already documented for row 10).
Those specific recipes are broken until upstream/datapack fixes; the mods load.

**Client join is NOT verified for the combined pack.** The client passes mod loading
and reaches resource reload/model baking every attempt; on this 19 GiB machine it then
either heap-OOMs at 4–6 GiB (model bake) or is kernel-killed at 8–10 GiB co-resident
with the server. vbextras and the PonderJS/Flywheel resolution were the only client
mod-loading faults found and are excluded above. A rendered join on a machine with
≥8 GiB client heap (separate from the server host) remains a required pre-play gate —
see [playtest priorities](../docs/pack-catalog-and-work-orders.md).

## 0.1.5 copycat and lift-patch removal

User directive 2026-12-13: remove Create Aeronautics Lift Patch (quadratic Sable lift)
and every mod whose sole purpose is adding copycat blocks or patching the added ones.
Removed pins (595 Modrinth projects, 76 external, 639 server mods):

- `create-aeronautics-lift-patch` (modid `ldfix`; no dependents found).
- `copycats` (Copycats+), `simulated-copycats`, `create-copyfoxes` (Copycat Extension),
  `copycats-plus-additions` (CF), `weightworks` (mass-values patch for Copycats blocks).
- Forced collateral: `aeromodular` (hard-requires `copycats`) and Create MoreFix
  (hard mixin reference to `com.copycatsplus.copycats…ICopycatBlockEntity`; FATAL without
  Copycats+). No mod hard-requires either (verified by mods.toml scan).
- The minea-connected datapack selector `copycats:copycat_board` physics file was
  removed (tracked override + private input + sha256 line): with Copycats+ gone it logged
  Sable `Unknown block` errors. Remaining mentions are guarded optional-compat WARNs in
  create_connected/railwaysuntold. Follow-up same day: Create Connected's own
  `copycat_*` feature toggles and `copycats` category in
  `create_connected-common.toml` set to `false` and the dead Copycats+ migration
  settings deleted (tracked override + private input + sha256 refreshed); deleting
  the lines alone would regenerate defaults. Rebuilt and re-booted clean
  (`Done (105.417s)`, exit 0); remaining copycat log lines are the guarded WARNs.
- Lock `required_dependencies` metadata on aeronautics-structures and
  aeronautics-military-structures still lists the removed Copycats+ project id; inert
  metadata, same as the pre-existing dangling entries tolerated since 0.1.3.

Verified: Pakku pair + server ZIP rebuilt (639 server mods); fresh dedicated boot
`Done (109.091s)`, all dimensions saved, clean stop exit 0, no copycat errors.

Same-day follow-ups: `flw-vanillin` (pre-existing frozen-pack CLIENT mod) removed —
its nested Flywheel 1.0.4 (legacy `META-INF/jars/` path, artifact id `neoforge`)
races Create's jarjar Flywheel 1.0.6 in resolution and on the client resolves to
1.0.4, fatally breaking simulated/simulatedcoasters/synaxis/sable (≥1.0.6);
discovery-order dependent, hence removed for determinism. Create: Easy Schematics
1.0.0 (`cmbrowser`, CF 10139823) added CLIENT-only; absent from server MRPACK/ZIP
(verified), TwelveMonkeys 3.12.0 jarjar artifacts identical to YACL's (dedupes).
Client-only boot reaches mod construction/registry and resource reload with
Flywheel 1.0.6 resolved and cmbrowser loaded; full title/join still RAM-bound
on the agent machine (6 GiB heap OOM in model bake) as noted above.

Later same-day direct adds (user-requested): Easy Mob Farm 11.2.0, Glow Sticks
7.5.1, Wicked Hands 1.0.0 with required Easy NPC Core 7.22.2 + Easy Model Entities
2.6.0 (599 projects). Verified: present BOTH sides in both MRPACKs, fresh dedicated
boot `Done (78.219s)` saved/clean stop, client construction clean into reload
(same RAM bound as above). Create: Engine Engineer 2.9.0 (GitHub-only, `create_engines`)
added the same day as an external pin (680 pack JARs): dedicated boot
`Done (121.038s)` saved/clean stop at the Create 6.0.10 boundary, client construction
clean into reload including its client mixins and KubeJS plugin.
Client join remains unverified as above (its Copycats removal also removes the
PonderJS/Flywheel three-way conflict contributors in part — PonderJS itself was
already excluded in 0.1.4).

Later same-day direct adds (user-requested): First-person Model 2.8.0
(`UnFqHSAN`, tr7zw Protective License) and Bathymetry 1.0.5 (`MVaUr2ix`,
CC-BY-ND-4.0 per Modrinth; repo LICENSE takes precedence), both CLIENT-only
exact Modrinth pins (601 projects), sha512 verified against the downloaded
JARs. Bathymetry's required MossyLib is already pinned at 2.0.0 (needs
>=1.5.0) and optional YACL is present. Firstperson's jar hard-requires only
Minecraft/NeoForge (TRansition/TRender are jarjar-bundled); the
Modrinth-metadata required Not Enough Animations (`MPCX6s5C`, recorded in
lock `required_dependencies`) was deliberately not added — it is not
jar-required and would change third-person animations pack-wide. Verified:
rebuilt pair (678 client / 642 server files) carries both JARs client-only
and absent from the server MRPACK; client staged from the new
`client.mrpack` completes mod construction and resource reload with
`mod/firstperson` and `mod/bathymetry` packs loaded (FPM `PlayerModelMixin`
applied; `getCloak` overwrite conflict vs PlayerAnimator skipped as WARN;
GA2 disabled its `fluids.hiddenWater` hook over the
StreamsReflowing+Bathymetry `FluidTintMixin` conflict). Title/join NOT
reached: agent-machine RAM bound — at 6 GiB heap the client was host-OOM
killed (the unchanged 0.1.5 control client was killed identically the same
evening) and at 4 GiB it heap-OOM'd in the model bake/rendering overlay;
machine-wide one-heavy-JVM lock now queues any retest. Upstream issues on
record: FPM × Epic Fight camera-in-head reports and an open FPM × Sable
physics-chair offset report (tr7zw/FirstPersonModel; FPM also warns
non-vanilla player-model mods may show the inside of the head), and
Bathymetry notes some shaders overwrite/ignore its water colour.
Human playtesting of the first-person body view (Epic Fight, Sable ships)
and water tint vs Complementary remains outstanding.

Interim boot iterations (all resolved as documented above): duplicate `dimensional_sable`,
MagicLib `${mod_id}`, duplicate betterbiomeblend, Lightspeed bootstrap CNFE, spell_power
missing (dep pin recorded the project id; keeper RFCD8Aio restored), LongNBTKiller →
LittleTiles, Streamotes/KubeJS and TrackMap/TabTps JPMS split packages, morewizardsmod
registry cascade, Sable `ChunkMap.tick` wrap failure in interim sets (final set boots
with VMP present; the interim failure tracked the VMP interaction before other
exclusions landed), Full Bloom shutdown crash, optimizer renaming photon/TMRV.


## Deep Seas and flight controls screen — 2026-11-16

_Source: `research/candidate-promotion-audit.md` (pre-consolidation path)._

All three exact Modrinth artifacts targeted NeoForge 1.21.1 on both sides. Deep Seas and Tilting Controls were staged in the then-current Packwiz snapshot, not approved by this metadata check. Compare one add-on at a time in disposable worlds.

| Artifact | Reason and remaining checks |
| --- | --- |
| [Deep Seas 3.4.8 beta](https://api.modrinth.com/v2/version/ZL3n46XL) | Create, Aeronautics, Sable and client Sodium required; Fusion embedded, shader compat optional. Test boats, ballast/oxygen, breach/repair, partial-block draining, extreme positions and unload/restart before measuring mixed-vessel load. [Source](https://github.com/MaxCreateMC/Create-Deep-Seas) predates the artifact; ARR terms remain relevant. |
| [Tilting Controls 0.9.0](https://api.modrinth.com/v2/version/JA0tWO5a) | Create, Aeronautics and Sable required. Drive-by-wire excludes the swivel bearing; test that limit, redstone input and multiplayer controls. Also on [CurseForge](https://www.curseforge.com/minecraft/mc-mods/create-tilting-controls/files/9103696). The [source](https://github.com/DArtifact/create-tilting-control-bearing) stopped at 0.8 and had a template rather than a license matching the listing's MIT label. |
| [Compact Controls 1.0-pre-release](https://api.modrinth.com/v2/version/o6WSuJTg) | Deferred alternative: steering/joystick plus hidden control surface and small fuel engine. No declared dependency edges or public source/issues; exact-runtime fit and recipe/thrust balance untested. Listing credits borrowed Create/Simulated textures; the [Simulated license](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md) separates MIT code from ARR assets. |

Exact files and publisher hashes are linked above. See [flight trials](archive/nov-2026-receipts.md#flight-and-vehicle-screen-2026-11-16) and the [release gate](../docs/distribution-release-gate.md).
