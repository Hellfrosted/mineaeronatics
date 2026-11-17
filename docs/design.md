# Pack direction

Target Minecraft 1.21.1 / NeoForge, with 10–15 concurrent players, a five-year-old gaming laptop as a practical client target, and optional shaders. Create and Aeronautics should reward building and automation; basic flight should be approachable without requiring players to implement PID controllers. Depth should come from meaningful engineering, exploration, logistics and progression, not a large collection of nearly identical parts.

## Constraints

- Maintain a separate client and dedicated-server installation, auditing every selected mod and optimization for compatibility on its declared side.
- EMI and TMRV, no JEI. Evaluate grouping, ore information, trades, effects and recipe sharing against version availability and overlap.
- Iron's Spells and Spellbooks and its Aeronautics integration; no Ars Nouveau.
- Avoid backpack proliferation; investigate a vanilla-inspired storage solution.
- Evaluate structures and loot for early progression skips. Use custom Tectonic terrain and sparse structures at 1.25 only after identifying the actual versioned config and semantics.
- Create: Connected: disable six-sided gearboxes, redstone-link wildcards and fan catalysts using verified version-specific settings.
- Apply ServerCore's optimized configuration as a starting point, auditing behavior-changing settings against machines, farms and moving ships.
- Complementary and matching Euphoria Patches should be optional and version-compatible, with shaders off by default.
- Respect individual mod licenses and platform redistribution restrictions; pack source licensing does not cover third-party binaries.

## Acceptance gates

1. Track every candidate, dependency and exact version with side, source, license, features, overlap, progression implications, source review and measured performance evidence. Unknown means pending, not approved.
2. Resolve loader and dependency constraints, remove duplicate functionality and test client/server separation. Retain reproducible, pinned manifests and checksums.
3. Test fresh dedicated-server startup, world generation, joins, saves/restarts and representative ships, machines, chunk loading, combat and progression. Profile with Spark/Observable and record hardware, JVM, world, mod versions, player load and measurements. A boot alone does not establish 10–15-player capacity.
4. Validate the supported packwiz/Modrinth distribution path (and CurseForge publication if used), including clean client installation, preserving existing saves and settings, and launcher updates. Test low-spec settings and shaders separately.
5. Reassess content and progression together, including EMI clutter, loot, worldgen, interactions, configs, documentation and a lightweight player wiki.

## Useful player resources

- [Aeronautics gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/)
- [Packwiz](https://packwiz.infra.link/)
- [Modrinth modpack format](https://support.modrinth.com/en/articles/8802351-modpacks)
