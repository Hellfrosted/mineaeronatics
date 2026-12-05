# Trial promotion — 2026-12-04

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
