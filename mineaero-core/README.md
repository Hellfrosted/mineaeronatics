# mineaero-core

Pack-compat core mod for the Mineaero NeoForge 1.21.1 pack. Built with
ModDevGradle (`net.neoforged.moddev`), NeoForge 21.1.266, Parchment
2024.11.17 mappings. Java 21. Build: `./gradlew build`.

## Structure distance gradient

Vanilla/modded structure placement uses a uniform random-spread grid:
density is the same at spawn as 15,000 blocks out. With ~30 structure
mods stacked, density sums to overwhelming levels (measured: 16
structure starts in the frozen sample area vs 64 with all big structure
mods staged — see `research/candidate-trials/worldgen-audit-2026-12-06.md`).

`StructurePlacementMixin` gates `StructurePlacement.isStructureChunk`:
a start is accepted with probability given by a smoothstep ramp over
distance from world origin (0,0):

- at/below `ramp_start_blocks` (default 1000): probability = `surface_floor` (default 0.25)
- rising smoothly to 1.0 at `ramp_end_blocks` (default 15000)
- multiplied by `global_density_scale` (default 1.0; ±20% tuning knob
  at full density), and by `underground_multiplier` (default 0.7) for
  structure sets listed in `underground_structure_sets`

Rolls are deterministic per (world seed, structure set id, chunk pos),
so generation is reproducible. Natural cave carving/features are not
touched — only structure starts are gated.

Config: `config/mineaero_core-common.toml` (generated on first run).

## Verification (2026-12-07)

Same seed/area as the worldgen audit control world (frozen pack only,
5,500 chunks): structure starts dropped 16 → 7 with the gradient at
defaults, heightmap stats identical (236.7 → 236.6 mean), confirming
the gate is active near origin and terrain is untouched.

## Status

Scaffold v0.1.0: gradient gate implemented and verified near-origin.
**Not shipped:** this jar is in no pack list the canonical build reads
(not the Pakku lock/manifest, not `export-pins.json`, not
`overrides.sha256`), so packs build without it until it is wired into
the embedded pins like the patched Alternate Current jar. CI compiles
it on every push so a compile break is visible, but nothing depends
on the jar yet.
Pending: distance-bucket density measurements at 5k/15k+ (needs a
far-field generation run), per-mod underground set classification
defaults, pack-side config tuning, then the pin wiring above.
