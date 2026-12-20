# mineaero-core

Pack-compat core mod for the Mineaero NeoForge 1.21.1 pack. Built with
ModDevGradle (`net.neoforged.moddev`), NeoForge 21.1.266, Parchment
2024.11.17 mappings. Java 21. Build: `./gradlew build`. License:
LGPL-3.0-or-later (module metadata matches the repository root README/LICENSE).

## Structure distance gradient

Vanilla/modded structure placement uses a uniform random-spread grid:
density is the same at spawn as 15,000 blocks out, while the pack stacks ~30
structure mods. `StructurePlacementMixin` gates
`StructurePlacement.isStructureChunk`: a start is accepted with probability
given by a smoothstep ramp over distance from world origin (0,0):

- at/below `ramp_start_blocks` (default 1000): probability = `surface_floor` (default 0.25)
- rising smoothly to 1.0 at `ramp_end_blocks` (default 15000)
- multiplied by `global_density_scale` (default 1.0; ±20% tuning knob
  at full density), and by `underground_multiplier` (default 0.7) for
  structure sets listed in `underground_structure_sets`

Rolls are deterministic per (world seed, structure set id, chunk pos), so
generation is reproducible. Natural cave carving/features are not touched —
only structure starts are gated. Defaults stand as measured; `surface_floor`
and `global_density_scale` are the tuning knobs.

Config: `config/mineaero_core-common.toml` (generated on first run).

## C2ME density-function-compiler debug dumps

C2ME's density-function compiler (`com.ishland.c2me.opts.dfc.common.gen.GenDumper`)
unconditionally writes compiled `.class` files and Graphviz `.gv` dumps to
`./cache/c2me-dfc` on every world load. `C2meGenDumperMixin` targets that class
by name and HEAD-cancels `dumpClass` and `dumpDot` while leaving compilation
active; `GenDumper.<clinit>` still clears the old cache directory once.

## NTGL datapack listing cache

NTGL 3.2.0 `ConfigUtils.getConfigMap` calls `ResourceManager.listResources`
once per registry entry, so `NetworkEquipmentManager` scans every pack for
every registered item and `NetworkChassisManager` does the same for every
entity type (upstream issue Jetug/NukaTeamGunLib#22). The pinned upstream
release has no fix yet.

`NtglConfigUtilsMixin` (`@Mixin(targets = "com.nukateam.ntgl.modules.datapack.ConfigUtils")`,
remap=false) HEAD-returns from private static `getJsonResources` using
`ListingCache`: list all `.json` files under a `(ResourceManager, path)` once
per resource reload (weak owner key), then apply the original
`path.endsWith(id.getPath() + ".json")` suffix filter locally. Results and
fallback order match the original method; cache entries disappear with the
reload's `ResourceManager`.

## Spark temp directory

`spark.useOsTmpDir=true` is set during mod construction so spark 1.10.124 uses
the OS temp directory on both client and server JVMs (spark reads only the
system property, not its config JSON). All other behavior is unchanged.

## Shipping and pin

Wired into the embedded pins like the patched Alternate Current jar:
`export-pins.json` embedded sha512, `overrides.sha256` line, jar vendored at
`vendor/mineaero-core/`, pack config shipped at
`overrides/config/mineaero_core-common.toml` with the expanded underground set
list. Unit tests cover `DistanceGradient`.

### Pin (v0.1.3)

`vendor/mineaero-core/mineaero_core-0.1.3.jar` (12,998 bytes) SHA-256
`224f70be09c8923ddfa4699dbcf70e81b9d7aed52f60758a33fc2afccec14281`,
SHA-512
`cdcb1e3f386e85d91785f3c140adc695abb11eb30f11e05106953334735ba921b256a1788aacc717fa1a7cc2203c4ca704e2aec693127ee71c43bb666a7378be`.
