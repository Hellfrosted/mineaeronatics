# Terrain + structures worldgen deep audit (2026-12-06)

Three generated worlds at fixed seed 20261124, same forceloaded
48×48-chunk area (~5,500 saved chunks each), analysed from region files
(heightmaps, biome palettes, structure starts):
`research/candidate-trials/wg_audit.py` (generator) +
`wg_analyze.py` (analyser; `wg_audit.py` itself is not in the
repository — only the analyser survives). Worlds retained under
`run/candidate-intake/control-101-a1b2c3d4` (control),
`control-102-a1b2c3d4` (verified), `control-103-a1b2c3d4` (big).

- **A control** — frozen 0.1.2 only
- **B verified** — A + verified worldgen mods: 234 Atmospheric,
  389 Nature's Spirit, 218 Alex's Caves, 319 Farmers Structures,
  407 Project Vibrant Journeys, 575 Blooming Nature (+Foundation/Biolith),
  625 Spelunkery, 595 Mythic Upgrades
- **C big** — B + 490 Repurposed Structures, 296 Dungeons and Taverns,
  452/453 When Dungeons Arise (+Seven Seas), 432 Structory,
  352 Integrated Villages, 434 Structure Generation Improver,
  441 Terraphilic (+Terralith staged), 442 Tidal Towns, 334 Galosphere,
  497 Amplified Nether, 599 Nullscape, 476–488 YUNG's series
  (+YUNG's API, TerraBlender staged), 501/502 biome blends, 638 Roads

## Measured results (same seed, same area)

| Metric | A control | B verified | C big |
|---|---:|---:|---:|
| Chunks parsed | 5,500 | 5,500 | 5,476 |
| Height mean (stored units) | 236.7 | 236.4 | 220.2 |
| Height std | 61.6 | 61.7 | 55.5 |
| Distinct biomes (section palettes) | 14 | 20 | 35 |
| Structure-start chunks | 16 | 47 | 64 |
| Distinct structures | 8 | 11 | 25 |
| Server log ERROR lines | 162 | — | 166 |

## Findings

1. **Base terrain is stable under B.** Heights are statistically
   identical control→verified (236.7→236.4 mean, same std); Tectonic's
   noise settings still govern. No terrain corruption from Atmospheric /
   Nature's Spirit / Alex's Caves / Blooming Nature at this seed/area.
2. **C lowers and flattens terrain** (mean −16 units, std 61.6→55.5).
   Attribution is not isolated — candidates are Terraphilic (data-pack
   noise presets), SGI's carving mixins, and the biome blends. If the
   pack's terrain identity matters, Terraphilic in particular changes
   the world vs the Tectonic baseline: flag for decision.
3. **Biome diversification is large but additive:** 14 → 20 → 35
   distinct biomes; plains share stays dominant, frozen-peaks sections
   fall as Nature's Spirit/Terralith biomes take over peaks. No biome
   load failures; log error counts are at parity (162 vs 166, all
   pre-existing frozen noise — Create Geology tag refs etc.).
4. **Structure density roughly quadruples** (16 → 47 → 64 starts in the
   same area). None of Repurposed Structures / Dungeons and Taverns /
   When Dungeons Arise / YUNG's override vanilla structure sets (no
   `data/minecraft/worldgen/structure*` overrides in any of them) —
   they add *parallel* sets with independent spacing, so densities sum.
   In the C sample the big mods contributed only 1–7 starts each
   (large spacings), except:
   - `alexscaves:underground_cabin` — 22 (B) / 19 (C) starts: by far the
     densest generator in the stack. Check its spacing config before
     keeping Alex's Caves.
   - YUNG's Better Dungeons 7 starts; `spelunkery:cinnabar_wire` 6.
5. **Cave/carving stack is the main unmeasured risk.** SGI (434),
   YUNG's Better Caves (476), YUNG's Cave Biomes (487), Alex's Caves
   (218) and Mythic Upgrades (595) all mixin into NoiseChunk/carving/
   BiomeSource alongside frozen Lithostitched + GeneratorAccelerator2 +
   C2ME. Surface heightmaps can't see carving changes; a cave-focused
   sample (deep chunks / cave-biome counts) is still needed before
   adopting SGI or the YUNG cave pair.
6. **Ore overrides:** Spelunkery (625, already verified) ships 28
   vanilla ore-feature overrides — ore distribution changes pack-wide.
   Accepted in its pass; listed here because it is a worldgen change,
   not just items.
7. **Dimensions unmeasured:** Amplified Nether (497, 54 vanilla nether
   overrides), Nullscape (599, end-islands override), YUNG's Nether
   Fortresses / Better End Island only affect DIM-1/DIM1, which this
   audit did not generate samples for. Separate dimension audit needed
   before adopting any of them.
8. **Pre-existing frozen warning (both worlds):** Chunksmith logs
   `tfmg:oil_deposit` and `create_geology:rutile_vein` placed features
   refused for writing into far chunks (clipped at chunk boundaries).
   Present in control — not caused by candidates.

## Static inventory (worldgen-significant)

Frozen: Tectonic (393 data, NoiseSettings mixins), Lithostitched,
Geophilic (31 biome overrides), Create Geology (58 biome overrides,
BiomeSource mixins), GeneratorAccelerator2 + C2ME, Aether/Deep Aether,
Supplementaries, Iron's (293 structure files).

Verified adds: Nature's Spirit (847 data), Atmospheric (338),
Alex's Caves (221 + BiomeSource mixins), Blooming Nature (512),
Vibrant Journeys (75 biome modifiers), Farmers Structures, Spelunkery
(ore overrides), Mythic Upgrades (BiomeSource mixins).

Not-yet-trialled big candidates: Repurposed Structures (2,350 data /
3,727 structure files), Dungeons and Taverns (686 / 3,583 + 85 vanilla
overrides in its own datapack paths), When Dungeons Arise (984),
Integrated Villages (844 village variants), Structory (298), YUNG's
series (15–278 files each, all additive), Galosphere, Tidal Towns.

## Recommendations (flags for user decision)

1. **Do not adopt all structure sets at default spacing.** Density
   already 4× at full stack in-sample; pick a subset (e.g. one of
   RS / D&T / WDA as the main dungeon set, YUNG's as vanilla-structure
   replacements) or retune spacings via configs after individual trials.
2. **Alex's Caves underground_cabin spacing** — verify config; it
   dominates structure counts in both B and C.
3. **Terraphilic (441)** changes base terrain vs Tectonic — decision,
   ideally after an isolation run.
4. **SGI (434) + YUNG cave pair (476/487)** — hold pending a
   cave-focused generation sample.
5. **497 Amplified Nether / 599 Nullscape** — hold pending a
   dimension-focused audit.
