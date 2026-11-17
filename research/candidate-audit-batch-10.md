# Candidate audit batch 10

Date: 2026-11-16

Scope: the next ten artifact-prioritized ledger candidates not substantively
covered by batches 03–09. The audit uses Modrinth project/release metadata,
official source links, and inspected jar metadata. No pack files were modified.

## Recommendation summary

**Recommend runtime-gated experiments:** Create: Towed, VS/Sable Hose
Connectors, Create: Aero Cables, and Create: Cyber Goggles.

**Hold pending licensing, dependency, or identity resolution:** Create
Cosmonautics, Create: Gunsmithing, Create: The Air War, Create Aeronautics:
Discovery, Create: Hostile Skies, and Simulated Gauges.

The strongest server-side candidates are Aero Cables and Hose Connectors.
Cosmonautics and the combat/raid candidates add substantial world or gameplay
surface area and should not be promoted from metadata alone.

## Create: Towed

- **Artifact:** Modrinth release `lyPZNTBl`, version `v1.2.0`, file
  `towed-1.2.0.jar`, NeoForge/1.21.1. SHA-512:
  `8bb89ca6c611c92e54d550b4319cdbc6343828334c53f55aa565385a819a5162a7d50fd09fdc575e4cdf6cac226672ac7237d44d3b8df8a59b3c895137eadb87`.
- **Purpose:** Physics-simulated rope couplings tether animals and other living
  entities to Sable/Create Aeronautics contraptions.
- **Compatibility/dependencies:** The jar requires NeoForge `>=21.1.225`,
  Minecraft `1.21.1`, and mod id `simulated`, on both sides. Modrinth metadata
  declares no project dependencies, while the project documentation identifies
  Sable and Create Aeronautics as the intended platform. This metadata
  discrepancy requires startup and rope-coupling tests.
- **License/source:** MIT; official source is
  [TheReal-Flo/Create-Towed](https://github.com/TheReal-Flo/Create-Towed).
- **Disposition:** **Recommend experimental promotion after runtime testing.**
  Test animal attachment/detachment, unloaded chunks, ship movement, rope
  breakage, and dedicated-server synchronization. Do not assume the `simulated`
  dependency is satisfied until the current Aeronautics jar is confirmed to
  provide that mod id.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/TAs7EWEs),
  [release](https://api.modrinth.com/v2/version/lyPZNTBl), [source](https://github.com/TheReal-Flo/Create-Towed).

## Create Cosmonautics

- **Artifact:** Modrinth release `HuCMavv8`, version `26.08.307`, file
  `cosmonautics-26.08.307.jar`, NeoForge/1.21.1. SHA-512:
  `72ff1be7f31767eb64635a5fd827428410b0899fe5431f951bb4ab2a006ed105bf1cae24b803d51a5b18b067f5f956c493bb827573b22567e204b6b2d84a0de8`.
- **Purpose:** Adds rockets, asteroids, orbital mechanics, a space dimension,
  the Moon, and a programmable Sputnik probe.
- **Compatibility/dependencies:** Jar metadata requires Create, Create
  Aeronautics, Sable `>=2.0.3`, and Dimensional Sable `>=1.0`; Minecraft is
  1.21.1 and NeoForge `>=21.1.1`. The release also contains a
  `dimensional_sable` mod entry, so duplicate/embedded loading must be checked.
  This is a major worldgen/dimension addition, not a small Create addon.
- **License/source:** GPL-3.0-or-later; official source is
  [CosmonauticsTeam/Create-Cosmonautics](https://github.com/CosmonauticsTeam/Create-Cosmonautics).
- **Disposition:** **Hold pending dependency isolation and worldgen testing.**
  Verify whether Dimensional Sable is embedded or separately required, then test
  first-world creation, portal/rocket progression, persistent contraptions, and
  dedicated-server dimension unload/reload before considering promotion.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/micg1iTH),
  [release](https://api.modrinth.com/v2/version/HuCMavv8), [source](https://github.com/CosmonauticsTeam/Create-Cosmonautics).

## Create: Gunsmithing

- **Artifact:** Modrinth release `AmBZCjMo`, version `1.4.9`, file
  `create-gunsmithing-1.21.1-1.4.9.jar`, NeoForge/1.21.1. SHA-512:
  `599e072de61ee1c0dc70da087b493948cb58752c50b511a130dde7c5e13fd88c9816de0aa06e08e56b0d020a9d3975d07a39c151756176e38c27ecea46ffbd28`.
- **Purpose:** Animated steampunk firearms and Create-machine-based crafting,
  including guns, launchers, and grenades.
- **Compatibility/dependencies:** Jar metadata requires NeoForge `>=21.1.219`,
  Minecraft `1.21.1`, Create, and `[NTGL] NukaTeam's Gun Lib`
  `>=1.21.1-3.1.7`, on both sides. NTGL is not currently established as a
  pinned pack dependency. The release's Modrinth dependency declarations are
  therefore not sufficient by themselves.
- **License/source:** Modrinth reports GPL-2.0-or-later, but the inspected jar
  says `All Rights Reserved`; this is an unresolved redistribution conflict.
  Official source: [Jetug/CreateGunMod](https://github.com/Jetug/CreateGunMod).
- **Disposition:** **Hold pending license clarification and NTGL audit.**
  If cleared, test recipe registration, gun/projectile synchronization, server
  permissions, and interactions with Create Big Cannons and other combat mods.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/7KCNsGPM),
  [release](https://api.modrinth.com/v2/version/AmBZCjMo), [source](https://github.com/Jetug/CreateGunMod).

## Create: The Air War

- **Artifact:** Modrinth release `moqz93W3`, version `5.00`, file
  `create_the_air_wars-5.00.jar`, NeoForge/1.21.1. SHA-512:
  `be45b4cfa6db193799f42620a7c13d63bfb4ff8bf583fd04617f883233a4e58225c092fb4453e728562b5adaafebf52e952c5bf232ea8188e86acd142fc96c`.
- **Purpose:** Adds missiles, rockets, mines, machine guns, and other weapons
  intended for Aeronautics air combat.
- **Compatibility/dependencies:** Jar metadata requires NeoForge `>=21.1.219`,
  Minecraft `1.21.1`, Create `>=6.0.0`, and Aeronautics `>=1.0.0`, on both
  sides. The broad Create lower bound does not prove compatibility with the
  pack's Create 6.0.10; projectile and moving-sublevel behavior need testing.
- **License/source:** Modrinth reports MIT, while jar metadata says
  GPL-3.0-only. Official source is
  [sonima-modmaker/create-the-air-war](https://github.com/sonima-modmaker/create-the-air-war).
- **Disposition:** **Hold pending license reconciliation and combat testing.**
  This adds destructive multiplayer mechanics; verify projectile ownership,
  targeting, chunk loading, damage rules, and server performance before any
  promotion.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/GMrNnOis),
  [release](https://api.modrinth.com/v2/version/moqz93W3), [source](https://github.com/sonima-modmaker/create-the-air-war).

## VS/Sable Hose Connectors

- **Artifact:** Modrinth release `2UHpqeLs`, version `0.2.2`, file
  `VS-Sable-HoseConnectors-0.2.2-1.21.1.jar`, NeoForge/1.21.1. SHA-512:
  `601e1ba5f4d25cba01bf1cfce3e55cf5ecae0f14f7b1a072742a30f59af769636edf83c49ec0eb1a4ea67a5478687df69400bfe96f48ad136c92f09923b8f9ea`.
- **Purpose:** Transfers fluids, items, rotational power, and energy between
  Valkyrien Skies ships and Sable/Aeronautics sublevels.
- **Compatibility/dependencies:** The active NeoForge metadata requires
  Minecraft `1.21.1`, NeoForge `>=21.1.0`, and Create `>=6.0.9,<6.1.0`.
  Valkyrien Skies, TFMG, Power Grid, and CC: Tweaked are optional. The jar also
  contains an older Forge metadata block, so loader selection must be checked.
  The current Create 6.0.10 is within the stated range.
- **License/source:** MIT; official source is
  [M-K2525/VS_Hose_Connectors](https://github.com/M-K2525/VS_Hose_Connectors).
- **Disposition:** **Recommend experimental promotion after integration tests.**
  Test hose linking, fluid/item/energy transfer, rotational power, ship unload,
  and operation with Sable without installing Valkyrien Skies.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/YaZEkFmd),
  [release](https://api.modrinth.com/v2/version/2UHpqeLs), [source](https://github.com/M-K2525/VS_Hose_Connectors).

## Create: Aero Cables

- **Artifact:** Modrinth release `Wn81ihHo`, version `1.21-0.4.0`, file
  `aerocables-0.4.0.jar`, NeoForge/1.21.1. SHA-512:
  `3c4fc5ef77ca99c34b97a9249b4e5def572d9d9314c75b9a4105950486900582c2f2e1919f829e13de6231b5a8f2d885f6425de61aa93c892c9212addb2c2310`.
- **Purpose:** Cable connections between simulated contraptions for energy,
  Applied Energistics 2, Refined Storage, and CC: Tweaked networks.
- **Compatibility/dependencies:** Jar metadata requires NeoForge `>=21.1.227`,
  Minecraft `1.21.1`, Create Aeronautics, and Create, on both sides. AE2,
  CC: Tweaked, Refined Storage, and another optional cable integration are
  optional. The current pack already contains Create and Aeronautics; optional
  network tests should remain separate.
- **License/source:** MIT; official source is
  [tom5454/AeroCables](https://github.com/tom5454/AeroCables).
- **Initial disposition:** **Recommend experimental promotion after cable/network tests.** This was a metadata/source recommendation before the later runtime concern was recorded.
  Test connector linking, chunk unload, energy transfer, and each optional
  storage/network integration independently. Confirm that cable connections do
  not duplicate existing Create or Aeronautics transport mechanics. Batch 13
  supersedes this recommendation with a hold pending reproduction; its cited
  batch 12 evidence does not contain Aero Cables results.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/AHTfty0S),
  [release](https://api.modrinth.com/v2/version/Wn81ihHo), [source](https://github.com/tom5454/AeroCables).

## Simulated Gauges

- **Primary-source status:** The Modrinth search result identified project
  `AwDdvIWm` (`simulated-gauges`), but the current Modrinth project endpoint
  returns HTTP 404 and no current release could be retrieved. No exact
  artifact, jar metadata, official source, or license could therefore be
  verified.
- **Compatibility/dependencies:** The candidate description suggests a
  Create: Simulated deployer-based gauge addon, but Minecraft/NeoForge version,
  Create/Aeronautics/Sable requirements, side, and overlap with Extra Gauges
  remain unknown.
- **Licensing:** Unverified because the primary project record is unavailable.
- **Disposition:** **Hold pending a live exact artifact or official source.**
  Do not infer identity from the similarly named Extra Gauges projects.
- **Sources:** [stale Modrinth project URL](https://api.modrinth.com/v2/project/AwDdvIWm),
  [Modrinth search](https://api.modrinth.com/v2/search?query=Simulated%20Gauges&limit=5).

## Create Aeronautics: Discovery

- **Artifact:** Modrinth release `bhDula1K`, version `2.2.0`, file
  `aeronauticsdiscovery-2.2.0.jar`, NeoForge/1.21.1. SHA-512:
  `05daa85e4bac2bf402a5d9a9210ee4375703690a0d40a7db71a7b1fc307430700b2ae3777aa9bb76c01bd5ab24883f32a007c6455b4aac80a80dcf75fcf3f562`.
- **Purpose:** Adds generated structures to Create Aeronautics worldgen.
- **Compatibility/dependencies:** Jar metadata requires Create `>=6.0.6,<6.1.0`,
  Aeronautics `>=1.2.1`, Minecraft `1.21.1`, and NeoForge `>=21`, on both
  sides. The current Create 6.0.10 and Aeronautics 1.3.2 satisfy the declared
  ranges, subject to worldgen testing.
- **License/source:** Jar and Modrinth metadata say All Rights Reserved.
  Official source is
  [Corvinoo/CreateAeronauticsDiscovery](https://github.com/Corvinoo/CreateAeronauticsDiscovery).
- **Disposition:** **Hold pending redistribution permission.** If cleared,
  test new-world generation, structure placement in existing terrain, loot
  tables, Aeronautics sublevel interaction, and dedicated-server chunk
  generation.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/MtpVp9HL),
  [release](https://api.modrinth.com/v2/version/bhDula1K), [source](https://github.com/Corvinoo/CreateAeronauticsDiscovery).

## Create: Hostile Skies

- **Artifact:** Modrinth release `HaZ4GxKd`, version `0.2.6`, file
  `hostile_skies-0.2.6.jar`, NeoForge/1.21.1. SHA-512:
  `aacb60d2392aa2cf36417d60f95afd4ee334e5c4e3d0a426dfd3db1c5ff09ee012cc942995bd9f89c67b08ed19cf946c467431386e97dc893199804a817d9343`.
- **Purpose:** Pillager-themed hostile airship raids.
- **Compatibility/dependencies:** Jar metadata requires NeoForge `>=21.1.228`,
  Minecraft `1.21.1`, Create `>=6.0.10`, Sable `>=2.0.3`, Aeronautics
  `>=1.3.0`, and Simulated `>=1.3.0`, all on both sides. These exact lower
  bounds match the current stack, but raid AI, moving structures, and projectile
  load need runtime validation.
- **License/source:** Mixed terms: MIT code and all-rights-reserved assets.
  Official source/license is
  [TheBlueTaco/Hostile-Skies](https://github.com/TheBlueTaco/Hostile-Skies/blob/main/LICENSE.md).
- **Disposition:** **Hold pending asset redistribution permission and raid
  testing.** If cleared, test raid spawning, ship synchronization, griefing
  rules, chunk loading, and dedicated-server performance.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/78hqRjWm),
  [release](https://api.modrinth.com/v2/version/HaZ4GxKd), [source/license](https://github.com/TheBlueTaco/Hostile-Skies/blob/main/LICENSE.md).

## Create: Cyber Goggles

- **Artifact:** Modrinth release `TSuYI4my`, version
  `1.21.1-8.8.0-neoforge`, file
  `create_cyber_goggles-1.21.1-8.8.0-neoforge.jar`, NeoForge/1.21.1.
  SHA-512:
  `5e157623aac53c1a7155a6e1512822229e48e174058a34041c75cc62bb3d25d282fba8ccbc89c24873fd7e5fb1d591af7f9545c9280f7def2ac5a4f9d4b57aec`.
- **Purpose:** Client-side modular Create assistance and information features.
- **Compatibility/dependencies:** Jar metadata requires Create and declares
  Minecraft/NeoForge on both sides, while the project describes the mod as
  client-side; Aeronautics integration is optional. Treat it as a client
  utility and do not add it to the server baseline.
- **License/source:** MIT; official source is
  [ForgeStove/CreateCyberGoogles](https://github.com/ForgeStove/CreateCyberGoogles).
- **Disposition:** **Recommend as an optional client experiment.** Test
  goggles rendering, keybind/config initialization, Create 6.0.10 overlays,
  Aeronautics moving contraptions, and compatibility with JEI/EMI before
  distributing it.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/TlQAWQCY),
  [release](https://api.modrinth.com/v2/version/TSuYI4my), [source](https://github.com/ForgeStove/CreateCyberGoogles).

