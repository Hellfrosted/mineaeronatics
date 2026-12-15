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
**Shipping (2026-12-14):** wired into the embedded pins like the patched
Alternate Current jar — `export-pins.json` embedded sha512,
`overrides.sha256` line, jar vendored at `vendor/mineaero-core/`, pack
config shipped at `overrides/config/mineaero_core-common.toml` with the
expanded underground set list. Unit tests cover `DistanceGradient`.
Measured 2026-12-15 (seed 20261124): origin 48×48 = 8 starts
(target ≤24 PASS), far ring ~15k ≈35 scaled — see
`research/structure-density-audit-2026-12-14.md` Phase 2 section.
Defaults stand as measured; `surface_floor`/`global_density_scale`
are the tuning knobs if playtest wants a different curve.
