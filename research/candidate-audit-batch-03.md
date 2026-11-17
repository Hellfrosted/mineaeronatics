# Candidate audit batch 03

Date: 2026-11-16

This batch uses the Modrinth project/version API and the projects' linked source repositories as primary evidence. Metadata is treated as evidence, not as an absolute compatibility verdict.

## SSRD

- **Artifact:** SSRD 1.8.8, NeoForge, Minecraft 1.21.1; release `Zdhm9p2k`.
- **Purpose:** Extends the render distance of Sable physics sub-levels and integrates with Distant Horizons/Voxy.
- **Dependencies:** The exact release declares required Sodium (`AANobbMI`) and Sable (`T9PomCSv`), with Distant Horizons and Voxy optional. The project description additionally says versions 1.8+ require Sodium 0.8.
- **License/distribution:** Modrinth reports an all-rights-reserved license, but the project body explicitly permits inclusion in CurseForge and Modrinth modpacks.
- **Overlap:** It is not a backup or generic render-distance replacement. It is a Sable-specific bridge. Distant Horizons alone does not provide the physics-sub-level render path.
- **Disposition:** **Promote to experimental manifest.** The pack already contains Sodium 0.8.13 and Sable. Do not add Distant Horizons or Voxy solely for SSRD; test the optional integration separately. Runtime target is client boot plus a moving Sable structure beyond normal render distance.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/ssrd), [Modrinth release](https://api.modrinth.com/v2/project/ssrd/version/Zdhm9p2k), [source repository](https://github.com/RanoldStranold/SSRD).

## The Aether

- **Artifact:** The Aether `1.21.1-1.5.10-neoforge`, NeoForge, Minecraft 1.21.1; release `K5X5qMwG`.
- **Purpose:** Adds the Aether sky dimension, world generation, mobs, dungeons, progression, equipment, and accessory gameplay.
- **Dependencies:** The exact release requires `owo-lib`; the release also embeds Cumulus and Accessories-related components. The project is explicitly published for NeoForge 1.21.1.
- **Compatibility evidence:** The release changelog includes fixes for Create contraption movement of Blue Aerclouds, Immersive Portals, Supplementaries, JEED, and multiplayer synchronization. This is relevant to the current pack but does not replace an in-pack dimension/worldgen test.
- **License:** Modrinth reports a custom license linking to the project's license information; the project body states code is LGPL-3.0 while assets are all-rights-reserved. Distribution must retain the project's asset restrictions.
- **Overlap:** It overlaps with Deep Aether only as an expansion base; it is not redundant with Deep Aether. Deep Aether requires The Aether.
- **Disposition:** **Promote/retain in experimental manifest.** Required `owo-lib` must be present. Test portal creation, Aether worldgen, dungeon generation, multiplayer dimension travel, and interaction with Deep Aether before stable promotion.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aether), [Modrinth release](https://api.modrinth.com/v2/project/aether/version/K5X5qMwG), [source repository](https://github.com/The-Aether-Team/The-Aether).

## Batch conclusion

Both candidates are viable experimental additions, but both require runtime coverage. SSRD is specifically conditional on the pack's Sodium/Sable rendering stack; The Aether is conditional on worldgen, dimension travel, and license-compliant redistribution of assets.
