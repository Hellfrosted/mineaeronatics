# mineaero-core

Pack-compat core mod for the Mineaero NeoForge 1.21.1 pack. Built with
ModDevGradle (`net.neoforged.moddev`), NeoForge 21.1.266, Parchment
2024.11.17 mappings. Java 21. Build: `./gradlew build`.

## Structure distance gradient

Vanilla/modded structure placement uses a uniform random-spread grid:
density is the same at spawn as 15,000 blocks out. With ~30 structure
mods stacked, density sums to overwhelming levels (measured: 16
structure starts in the frozen sample area vs 64 with all big structure
mods staged — see `research/archive/audits-2026-12.md`).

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

## C2ME density-function-compiler debug dumps

C2ME's density-function compiler (`com.ishland.c2me.opts.dfc.common.gen.GenDumper`)
unconditionally writes compiled `.class` files and Graphviz `.gv` dumps to
`./cache/c2me-dfc` on every world load. `C2meGenDumperMixin` targets that class
by name and HEAD-cancels `dumpClass` and `dumpDot` while leaving compilation
active; `GenDumper.<clinit>` still clears the old cache directory once.

Verified 2026-12-18 on fresh and restart dedicated boots of the final 0.1.1
jar with the pinned C2ME `0.4.0-alpha.0.124`: 25 DFC compilation lines still
ran each boot, `cache/c2me-dfc` was absent after boot (baseline old jar
produced 75 files / 6.26 MB), `Done (51.266s)` / restart `Done (31.923s)` and
clean stops passed. MMT `start-check` passed the source-change test build
(before the metadata-only version bump).

## NTGL datapack listing cache

NTGL 3.2.0 `ConfigUtils.getConfigMap` calls `ResourceManager.listResources`
once per registry entry, so `NetworkEquipmentManager` scans every pack for
every registered item and `NetworkChassisManager` does the same for every
entity type (upstream issue Jetug/NukaTeamGunLib#22; current-candidate server
boot profile measured 60.5 s of sampled Worker-Main time in `prepare`). The
pinned upstream release has no fix yet.

`NtglConfigUtilsMixin` (`@Mixin(targets = "com.nukateam.ntgl.modules.datapack.ConfigUtils")`,
remap=false) HEAD-returns from private static `getJsonResources` using
`ListingCache`: list all `.json` files under a `(ResourceManager, path)` once
per resource reload (weak owner key), then apply the original
`path.endsWith(id.getPath() + ".json")` suffix filter locally. Results and
fallback order match the original method; cache entries disappear with the
reload's `ResourceManager`.

## Verification (2026-12-07)

Same seed/area as the worldgen audit control world (frozen pack only,
5,500 chunks): structure starts dropped 16 → 7 with the gradient at
defaults, heightmap stats identical (236.7 → 236.6 mean), confirming
the gate is active near origin and terrain is untouched.

## Status

Scaffold v0.1.0: gradient gate implemented and verified near-origin.
**v0.1.1 (2026-12-18):** adds `C2meGenDumperMixin` to suppress C2ME's
unconditional DFC debug dumps; metadata bumped to 0.1.1 in
`gradle.properties` and `META-INF/neoforge.mods.toml`.
**v0.1.3 (2026-12-18):** sets `spark.useOsTmpDir=true` during mod construction so spark
1.10.124 uses the OS temp directory on both client and server JVMs (no launcher
JVM args needed); all other behavior unchanged.
**v0.1.2 (2026-12-18):** adds `NtglConfigUtilsMixin` +
`ListingCache` for NTGL 3.2.0's per-item/per-entity-type pack walks
(upstream issue #22); metadata bumped to 0.1.2.
**License (2026-12-18, W-74):** `META-INF/neoforge.mods.toml` changed from
`MIT` to `LGPL-3.0-or-later`, matching the repository root
README/`LICENSE`; the embedded JAR was rebuilt with only that metadata entry
changed and its pin/notices refreshed.
**Shipping (2026-12-14):** wired into the embedded pins like the patched
Alternate Current jar — `export-pins.json` embedded sha512,
`overrides.sha256` line, jar vendored at `vendor/mineaero-core/`, pack
config shipped at `overrides/config/mineaero_core-common.toml` with the
expanded underground set list. Unit tests cover `DistanceGradient`.
Measured 2026-12-15 (seed 20261124): origin 48×48 = 8 starts
(target ≤24 PASS), far ring ~15k ≈35 scaled — see
`research/archive/audits-2026-12.md` Phase 2 section.
Defaults stand as measured; `surface_floor`/`global_density_scale`
are the tuning knobs if playtest wants a different curve.

### Pin (v0.1.3, 2026-12-18)

`vendor/mineaero-core/mineaero_core-0.1.3.jar` (12,998 bytes) SHA-256
`224f70be09c8923ddfa4699dbcf70e81b9d7aed52f60758a33fc2afccec14281`,
SHA-512
`cdcb1e3f386e85d91785f3c140adc695abb11eb30f11e05106953334735ba921b256a1788aacc717fa1a7cc2203c4ca704e2aec693127ee71c43bb666a7378be`.
