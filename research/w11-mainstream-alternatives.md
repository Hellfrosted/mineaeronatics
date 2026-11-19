# Mainstream suite alternatives for 1.21.1 NeoForge

Research snapshot: 2026-11-18. Scope is identifying broader, established projects that could replace clusters of small feature candidates. Version claims below refer to exact published 1.21.1 NeoForge releases when available; project totals are project-level totals, not sums across mirrors or file releases. No runtime compatibility claim is made.

## Existing pack coverage

The current pins already include substantial suites: Sophisticated Storage `1.21.1-1.6.19.2234`, Sophisticated Backpacks `1.21.1-3.26.21.2249`, and Sophisticated Core `1.21.1-1.5.38.2484`; Supplementaries `1.21.1-4.1.1-neoforge` with Moonlight Lib `1.21.1-3.8.3-neoforge`; Another Furniture `4.0.3`; Create: Copycats+ `3.0.11+mc.1.21.1`; plus Sparse Structures `3.0`, Tectonic `3.0.28`, and Create Aeronautics Structures `1.3`.

This means the useful question is marginal coverage: whether a suite adds a genuinely distinct capability or fills a gap, rather than counting the same drawers/furniture/structures again. The pack already has a broad building and storage base. Potential gaps visible at this level are a second compact drawer ecosystem with item-display/storage integration, cohesive multi-category furniture and decorative blocks, and a large biome/structure exploration suite.

## Storage and inventory

| Project / exact 1.21.1 release | Coverage and fit | Dependencies / side | Project scale |
|---|---|---|---|
| Functional Storage `1.21.1-1.5.7` ([FWnouoF2](https://modrinth.com/mod/functional-storage/version/FWnouoF2), already pinned) | Drawer-style bulk storage, compacting/downgrading, item display, controller and upgrades. Overlaps Sophisticated Storage's drawer and upgrade space; potentially useful only if the distinct controller/display workflow is desired. | NeoForge, client + server. Needs Titanium; check the chosen file's dependency declaration. | Official Modrinth project page reports about 1.1M downloads (project total, not release downloads). |
| Sophisticated Storage `1.21.1-1.6.19.2234` (already pinned) | Broad storage suite: chests, barrels, shulker boxes, backpacks integration, upgrades and automation. Already more directly covers this cluster than a set of tiny inventory add-ons. | Sophisticated Core required; common game content, client/server. | Existing pin; do not add duplicate mirror counts. |
| Sophisticated Backpacks `1.21.1-3.26.21.2249` (already pinned) | Portable storage with upgrade ecosystem. | Sophisticated Core required; client/server. | Existing pin. |

Functional Storage and the Sophisticated suite are both already pinned. Compare their unique workflows before adding another storage mod; do not assume either is a safe removal from existing worlds. Its own project listing describes an alternative drawer solution, supports Forge/NeoForge on 1.21–1.21.1, and reports 1.1M project downloads. It does not replace general inventory QoL functions such as crafting grid movement or trash slots. If assessing a candidate cluster of these, split storage mechanics from inventory-interface conveniences.

## Building and decor

| Project / exact 1.21.1 release | Coverage and fit | Dependencies / side | Project scale |
|---|---|---|---|
| Supplementaries `1.21.1-4.1.1-neoforge` (already pinned) | Broad vanilla-styled utility decor: shelves, signs, jars, faucets, rope, cages, redstone and storage-adjacent blocks. | Moonlight Lib required; client/server. | Existing pin. |
| Macaw's suite, e.g. Furniture `1.21.1-3.3.0` (exact current file to confirm) | Coherent focused modules for furniture, doors, windows, roofs, bridges, fences, lights, paths and paintings. Better at covering multiple decorative categories than isolated one-feature mods; overlaps Another Furniture on furniture and Supplementaries on some decor. | Mod modules may be independently installed; inspect per-module dependencies. NeoForge, client/server. | Main project pages expose project-wide downloads; never aggregate module mirrors as distinct audience. |
| Chipped `4.0.2` (1.21.1 NeoForge release) | Large block-variant catalog and workstation-based reskins; can subsume many small decorative-block additions but provides variants more than functional furniture. | NeoForge; client/server. Check release dependencies (commonly Athena) for exact build. | Distinct project-level catalog; do not sum CurseForge and Modrinth mirrors. |
| Another Furniture `4.0.3` (already pinned) | Narrow furniture range with configurable combinations; already fills the basic furniture niche. | NeoForge, client/server. | Existing pin. |

The strongest suite-shaped candidate is Macaw's modular family when the target is breadth across architectural categories. It is not a single mega-mod: count the chosen modules as projects only once each, and compare actual intended categories against current Supplementaries/Another Furniture/Copycats coverage. Chipped is a different kind of breadth: many appearances for blocks, with a library dependency, rather than new furniture or structural shapes. Neither is automatically additive value if the current aesthetic already meets the goal.

## Structures and world generation

| Project / exact 1.21.1 release | Coverage and fit | Dependencies / side | Project scale |
|---|---|---|---|
| Regions Unexplored `0.6.3-neoforge-21.1` (Modrinth version ID `M9SMxdTX`) | 64 new Overworld/Nether biomes plus blocks and items. A broad biome suite, distinct from Tectonic's terrain shaping and Sparse Structures' placement frequency. | Lithostitched 1.7.9+; NeoForge, client/server. Pack already pins Lithostitched `1.8.1-neoforge-21.1`. | Project page reports 1.21–1.21.1 and all supported platforms; official 1.21.1 release page lists the exact build. |
| When Dungeons Arise `2.1.68` | Large hostile roguelike dungeons and structures; substantial exploration/loot content. Complements biome additions but raises structure density/loot balance considerations alongside existing structure mods. | NeoForge 1.21–1.21.1; listed server-side/singleplayer, so clients need not install in multiplayer. No dependency stated on the release page. | Exact published release is 2.1.68; use project totals rather than adding version download counts. |
| Tectonic `3.0.28-neoforge-21.1` (already pinned) | Terrain shape and height generation, not a biome catalog or structure pack. | NeoForge; worldgen is server/world configuration concern. | Existing pin. |
| Sparse Structures `3.0` and Aeronautics Structures `1.3` (already pinned) | Sparse Structures controls spacing/density; Aeronautics Structures adds themed structures. They do not replace a biome suite. | Sparse Structures is a server/worldgen mod; Aeronautics Structures follows the Aeronautics/Create dependency family. | Existing pins. |

Regions Unexplored is the clearest broad gap filler: its exact 1.21.1 NeoForge release is `0.6.3-neoforge-21.1`, and its project describes 64 biomes. Its required Lithostitched dependency is already present in this pack. When Dungeons Arise gives a very different, structure-centric payoff and is server-side in multiplayer. Avoid treating either as a drop-in replacement for existing terrain or spacing controls; new biome and structure content changes world generation and should be evaluated on new chunks/worlds.

## Research sources

- Functional Storage project listing and compatibility/dependency overview: https://modrinth.com/mod/functional-storage
- Regions Unexplored project listing (biome count, platform, environments, dependency summary): https://modrinth.com/mod/regions-unexplored
- Regions Unexplored exact 1.21.1 NeoForge build `0.6.3-neoforge-21.1`, version ID `M9SMxdTX`: https://modrinth.com/mod/regions-unexplored/version/0.6.3-neoforge-21.1
- When Dungeons Arise exact release `2.1.68`: https://modrinth.com/mod/when-dungeons-arise/version/XIRJSFQ0
- Macaw's Furniture project page (supported versions, platforms, supported environments and scope): https://modrinth.com/mod/macaws-furniture
- Pack pin manifests: `pack/mods/sophisticated-storage.pw.toml`, `sophisticated-backpacks.pw.toml`, `sophisticated-core.pw.toml`, `supplementaries.pw.toml`, `another-furniture.pw.toml`, `copycats.pw.toml`, `sparsestructures.pw.toml`, `tectonic.pw.toml`, `aeronautics-structures.pw.toml`, and `lithostitched.pw.toml`.

The Macaw's release identifier above is a screening lead, not a verified pin. Confirm the exact file's 1.21.1 NeoForge loader and dependencies before considering them. The upstream listings are dynamic; the version-specific Regions Unexplored and When Dungeons Arise pages are the precise release evidence cited here.
