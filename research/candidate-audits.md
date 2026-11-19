# Candidate audits

<a id="intake"></a>

The [intake CSV](candidates.csv) preserves the original requests and [Pastebin](pastebin-kp0rVbiX.txt) line references. The [audit ledger](candidate-audit-ledger-2026-11-16.csv) records candidate status. The [fallback audit](modrinth-fallback-audits.md) covers Modrinth discovery when CurseForge artifacts were inaccessible. Version discovery includes alpha and beta releases.

<a id="evaluation-ledger"></a>

See the [pack catalog](../docs/pack-catalog-and-work-orders.md) for current inclusion decisions and trial status. Topic evidence includes [Aeronautics and logistics](aeronautics.md), [flight](flight.md), [combat overlap](combat-compat.md), [magic](aether-magic.md), [recipe and storage integrations](integration.md), and [structures](yung.md).

- [Candidate audit batch 01](#candidate-audit-batch-01)
- [Candidate audit batch 02](#candidate-audit-batch-02)
- [Candidate audit batch 03](#candidate-audit-batch-03)
- [Candidate audit batch 04](#candidate-audit-batch-04)
- [Candidate audit batch 05](#candidate-audit-batch-05)
- [Candidate audit batch 06](#candidate-audit-batch-06)
- [Candidate audit batch 07](#candidate-audit-batch-07)
- [Candidate audit batch 08](#candidate-audit-batch-08)
- [Candidate audit batch 09](#candidate-audit-batch-09)
- [Candidate audit batch 10](#candidate-audit-batch-10)
- [Candidate audit batch 11](#candidate-audit-batch-11)
- [Candidate audit batch 12](#candidate-audit-batch-12)
- [Candidate audit batch 13](#candidate-audit-batch-13)
- [Candidate audit batch 14](#candidate-audit-batch-14)
- [Candidate audit batch 15](#candidate-audit-batch-15)
- [Candidate audit batch 16](#candidate-audit-batch-16)
- [Candidate audit batch 17](#candidate-audit-batch-17)
- [Candidate audit batch 18](#candidate-audit-batch-18)

<a id="candidate-audit-batch-01"></a>

## Candidate audit batch 01

This is the first substantive candidate-by-candidate audit, beyond the source-reachability sweep.

| Candidate | Evidence-based disposition |
| --- | --- |
| AutoModpack | Rejected for this pack's distribution model. Packwiz/Modrinth/CurseForge distribution already supplies the pack; runtime synchronization is intentionally not delegated to an in-game downloader. |
| Create Loconautics | Held for focused overlap testing. It is an Aeronautics-adjacent content candidate, but the available CurseForge artifact/dependency evidence was not accessible from this environment. |
| Create Deep Seas | Experimental inclusion. Exact NeoForge artifact and declared Create/Aeronautics/Sable/Sodium relationships were checked; runtime/performance and redistribution review remain open. |
| SSRD | Still pending required-library resolution and a Distant Horizons/Voxy test. It is a render-distance extension for Sable physics objects, not a backup or storage mod. |
| Chunksmith | Experimental server inclusion for pre-generation/LOD transfer; no required dependencies listed in the exact version record. |
| C2ME NeoForge | Experimental server inclusion. The pinned artifact is explicitly alpha; it needs dedicated-server stability testing with Sable/Create. |
| Fast Async Backups | Experimental server inclusion. The exact artifact is the single `worldbackup` mod, with async copy/zip, lock retries and rotation; “Simple Backups” is only its version display name. |
| The Aether | Required base dependency for Deep Aether and already present in the manifest. |
| Deep Aether | Included based on the user's actual 1.21.1 boot log; declared version range remains a risk, not an automatic veto. |
| Aether: Basic Ores | Rejected: ARR material plus broken Create 6 recipe keys in the exact artifact. |
| AllTheLeaks | Pending CurseForge artifact/source review; no rejection inferred from blocked page access. |
| Create: Bits 'n' Bobs | Pending CurseForge artifact/source review; candidate is also named as a target of the Aeronautics Compatibility mod. |
| Comforts | Experimental inclusion; exact NeoForge artifact has no required dependencies in its version record. |
| Create Aeronautics: Compatibility | Added. Exact release 1.1.3 requires Sable and documents fixes for Etched, storage drawers, camera and other mods relevant to this pack. |
| Another Furniture | Pending CurseForge artifact/source review; compatibility candidate is specifically covered by Aeronautics Compatibility. |
| Etched | Experimental inclusion; exact NeoForge artifact, with Sophisticated Core integration optional. |
| CC: Tweaked | Added as the dependency and platform for Avionics/CCBR; exact 1.21.1 NeoForge artifact is beta. |
| Create: Avionics | Added as an alpha experimental candidate. Exact release requires CC: Tweaked, Create and Sable and adds ComputerCraft peripherals for Aeronautics ships. |
| Create: CCBR | Held, not added: the exact pinned release notes explicitly label version 1.2.1 “BROKEN.” |
| Create: Pattern Schematics | Added. Exact release is a listed NeoForge 1.21.1 artifact requiring Create. |
| Functional Storage Create Aero | Added. Exact beta artifact requires Functional Storage and Create; optional Sable/Aeronautics integration is relevant to the pack. |

<a id="candidate-audit-batch-02"></a>

## Candidate audit batch 02

| Candidate | Evidence-based disposition |
| --- | --- |
| Resourcify | Added as a client-only resource-pack manager. Exact release requires Kotlin for Forge, already present; no server copy is shipped. |
| TMRV | Existing inclusion confirmed as a recipe-viewer bridge. Its exact version declares JEI incompatible, so the current JEI + TMRV combination is an explicit runtime test target rather than silently assumed compatible. |
| AeroEngine | Added as a listed 1.21.1 NeoForge Create-adjacent engine expansion; exact release has no declared dependencies. |
| Create Aeronautics: Compact Controls | Added as a beta 1.21.1 NeoForge control add-on; exact artifact has no declared dependencies. |
| Sable: Floaters | Added as a listed Sable add-on; exact artifact requires Sable, already present. |
| Create: Tilting Controls | Existing inclusion confirmed. Exact release requires Sable, Create and Aeronautics; all are present. |

<a id="candidate-audit-batch-03"></a>

## Candidate audit batch 03

Date: 2026-11-16

This batch uses the Modrinth project/version API and the projects' linked source repositories as primary evidence. Metadata is treated as evidence, not as an absolute compatibility verdict.

### SSRD

- **Artifact:** SSRD 1.8.8, NeoForge, Minecraft 1.21.1; release `Zdhm9p2k`.
- **Purpose:** Extends the render distance of Sable physics sub-levels and integrates with Distant Horizons/Voxy.
- **Dependencies:** The exact release declares required Sodium (`AANobbMI`) and Sable (`T9PomCSv`), with Distant Horizons and Voxy optional. The project description additionally says versions 1.8+ require Sodium 0.8.
- **License/distribution:** Modrinth reports an all-rights-reserved license, but the project body explicitly permits inclusion in CurseForge and Modrinth modpacks.
- **Overlap:** It is not a backup or generic render-distance replacement. It is a Sable-specific bridge. Distant Horizons alone does not provide the physics-sub-level render path.
- **Disposition:** **Promote to experimental manifest.** The pack already contains Sodium 0.8.13 and Sable. Do not add Distant Horizons or Voxy solely for SSRD; test the optional integration separately. Runtime target is client boot plus a moving Sable structure beyond normal render distance.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/ssrd), [Modrinth release](https://api.modrinth.com/v2/project/ssrd/version/Zdhm9p2k), [source repository](https://github.com/RanoldStranold/SSRD).

### The Aether

- **Artifact:** The Aether `1.21.1-1.5.10-neoforge`, NeoForge, Minecraft 1.21.1; release `K5X5qMwG`.
- **Purpose:** Adds the Aether sky dimension, world generation, mobs, dungeons, progression, equipment, and accessory gameplay.
- **Dependencies:** The exact release requires `owo-lib`; the release also embeds Cumulus and Accessories-related components. The project is explicitly published for NeoForge 1.21.1.
- **Compatibility evidence:** The release changelog includes fixes for Create contraption movement of Blue Aerclouds, Immersive Portals, Supplementaries, JEED, and multiplayer synchronization. This is relevant to the current pack but does not replace an in-pack dimension/worldgen test.
- **License:** Modrinth reports a custom license linking to the project's license information; the project body states code is LGPL-3.0 while assets are all-rights-reserved. Distribution must retain the project's asset restrictions.
- **Overlap:** It overlaps with Deep Aether only as an expansion base; it is not redundant with Deep Aether. Deep Aether requires The Aether.
- **Disposition:** **Promote/retain in experimental manifest.** Required `owo-lib` must be present. Test portal creation, Aether worldgen, dungeon generation, multiplayer dimension travel, and interaction with Deep Aether before stable promotion.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aether), [Modrinth release](https://api.modrinth.com/v2/project/aether/version/K5X5qMwG), [source repository](https://github.com/The-Aether-Team/The-Aether).

### Batch conclusion

Both candidates are viable experimental additions, but both require runtime coverage. SSRD is specifically conditional on the pack's Sodium/Sable rendering stack; The Aether is conditional on worldgen, dimension travel, and license-compliant redistribution of assets.

<a id="candidate-audit-batch-04"></a>

## Candidate audit batch 04

Date: 2026-11-16

### All The Leaks

- **Artifact:** Source repository `1.21.x` branch; `gradle.properties` identifies `alltheleaks` version `1.1.16+1.21.1-neoforge`, Minecraft `[1.21.1,1.21.2)`, and NeoForge minimum `21.1.195`.
- **Purpose:** Applies targeted memory-leak fixes to Minecraft, NeoForge, and other mods; it is not an FPS renderer or generic garbage collector.
- **Important behavior:** The source contains explicit incompatibility/version gates for mods whose underlying leaks have been fixed upstream. This makes its usefulness dependent on the exact versions in the pack and means it should be retested after upgrades.
- **License:** MIT in the source metadata and README.
- **Disposition:** **Recommend experimental promotion.** It matches the pack's Minecraft/NeoForge target and addresses long-session stability, but should be tested with the current mod set for false positives and leak-fix conflicts. Record it as a stability aid, not a guaranteed performance improvement.
- **Sources:** [repository](https://github.com/pietro-lopes/AllTheLeaks), [`gradle.properties`](https://github.com/pietro-lopes/AllTheLeaks/blob/1.21.x/gradle.properties), [README](https://github.com/pietro-lopes/AllTheLeaks/blob/1.21.x/README.md).

### Create: MoreFix

- **Artifact/source:** GitHub source identifies current published release `1.5.15`, Minecraft 1.21.1, NeoForge `21.1.228+`, Java 21, and Create `6.0.10`.
- **Purpose:** Adds Create building improvements and compatibility fixes for Create Deco, Copycats, Create Encased, Steam 'n' Rails, Forgematica, Sable, and Create: Simulated.
- **Overlap:** It overlaps with several Copycats/Create Deco integration candidates, but its source describes conditional registration and compatibility adapters rather than a replacement for those mods.
- **Risk/evidence:** The project is actively developed and calls itself beta. The README reports 18,842 functional assertions plus dedicated-server/world-loading checks for its supported combinations. The source does not provide a normal Gradle build, so reproducing the artifact locally is less straightforward.
- **License:** MIT.
- **Disposition:** **Recommend experimental promotion only after exact artifact pinning.** It is a strong candidate for this pack's Copycats/Create Deco/Sable stack, but the CurseForge artifact and dependency file must be pinned before adding it. Test dedicated-server loading, schematic paste, Copycats materials, and moving docking ports.
- **Sources:** [repository](https://github.com/MontiSIk/create-morefix), [README](https://github.com/MontiSIk/create-morefix).

<a id="candidate-audit-batch-05"></a>

## Candidate audit batch 05

Date: 2026-11-16

### Create: Bits 'n' Bobs

- **Artifact/source:** Source `gradle.properties` identifies version 2.3.5 for Minecraft 1.21.1, NeoForge 21.1.236+, and Create 6.0.10.
- **Purpose:** Decorative and mechanical Create additions.
- **Dependencies/overlap:** The build lists Create, Ponder, Flywheel, Registrate, JEI, and optional integrations including CC: Tweaked, Create Connected, Slice & Dice, Create Encased, and others. It overlaps with the pack's broad Create decoration/addon layer, so recipes and registry clutter need checking rather than assuming harmlessness.
- **License:** MIT.
- **Disposition:** **Recommend experimental promotion after artifact pinning.** The source target matches the pack. Test loading with the current Create addon set and inspect duplicate/overlapping decorative blocks.
- **Sources:** [repository](https://github.com/Aztech-Modding/Create-Bits-n-Bobs), [`gradle.properties`](https://github.com/Aztech-Modding/Create-Bits-n-Bobs/blob/main/gradle.properties), [README](https://github.com/Aztech-Modding/Create-Bits-n-Bobs/blob/main/README.md).

### WeightWorks

- **Artifact/source status:** The obvious GitHub repository `sam-mcgrath123/WeightWorks` is empty. A separate repository named `Create-Aeronautics-Weightworks` exists, but it does not expose usable source or release documentation in the accessible repository.
- **Purpose from candidate name:** Expected to alter Copycats mass for Aeronautics physics.
- **Disposition:** **Hold pending exact artifact/source evidence.** Do not promote based on the name alone; mass/physics patches can materially change flight behavior and require exact version matching.
- **Sources:** [empty repository](https://github.com/sam-mcgrath123/WeightWorks), [related repository](https://github.com/GWStudios-YT/Create-Aeronautics-Weightworks).

### Copycats+ Additions

- **Artifact/source:** Source `gradle.properties` identifies version 1.5.1 for Minecraft 1.21.1 and NeoForge, with project IDs for CurseForge and Modrinth.
- **Purpose:** Adds corner slopes, inner/outer corner slope layers, wall-mounted slope layers, per-block roof texture rotation, and Sable physics block-property data.
- **Dependencies:** Requires Create and Copycats+. Sable and Sable Beyond integrations are optional; the source pins tested Copycats+ and Sable ranges.
- **License:** MIT.
- **Overlap:** It is additive to Copycats+, not a replacement. It may overlap visually with other slope/decoration candidates but has a distinct registry scope.
- **Disposition:** **Recommend experimental promotion after exact release pinning.** Test Copycats+ material application, contraption movement, Sable mass/buoyancy, and multiplayer persistence.
- **Sources:** [repository](https://github.com/Agent772/create-copycat-plus-additions), [`gradle.properties`](https://github.com/Agent772/create-copycat-plus-additions/blob/main/gradle.properties), [README](https://github.com/Agent772/create-copycat-plus-additions/blob/main/README.md).

<a id="candidate-audit-batch-06"></a>

## Candidate audit batch 06

Date: 2026-11-16

### Another Furniture

- **Artifact:** Another Furniture 4.0.3, NeoForge, Minecraft 1.21.1; release `cugGiMKt`.
- **Purpose:** Vanilla-styled chairs, tables, shelves, stools, and related furniture.
- **Compatibility:** The exact changelog says seats can be used with Sable/Create Aeronautics, directly relevant to this pack's moving-platform focus.
- **Dependencies/license:** The exact release declares no dependencies. The project reports a custom license linking to the official license file; retain its distribution terms.
- **Overlap:** Decorative furniture overlaps with Handcrafted and other decoration candidates, but it does not duplicate Create mechanics.
- **Disposition:** **Recommend experimental promotion.** Test seat interaction on moving Sable/Aeronautics structures, block placement, and recipe/visual overlap with Handcrafted.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/another-furniture), [Modrinth release](https://api.modrinth.com/v2/project/another-furniture/version/cugGiMKt), [source repository](https://github.com/starfish-studios/AnotherFurniture).

### Create: Copycats+

- **Artifact:** Copycats+ `3.0.11+mc.1.21.1-neoforge`, NeoForge, Minecraft 1.21.1; release `zLlVJXf0`.
- **Purpose:** Broad copycat block set covering decorative and functional Create-compatible shapes.
- **Dependencies/license:** The exact release declares required and optional dependencies; the project body permits modpack inclusion. Modrinth reports an all-rights-reserved license, so distribution should use the official artifact and preserve its terms.
- **Overlap:** It is the base dependency for Copycats+ Additions and several Copycats-focused candidates. It should be treated as foundational rather than evaluated as a duplicate of those addons.
- **Disposition:** **Retain/promote as an experimental base.** Test with Create, MoreFix, Copycats+ Additions, Aeronautics mass/physics behavior, and schematic copy/paste.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/copycats), [Modrinth release](https://api.modrinth.com/v2/project/copycats/version/zLlVJXf0), [source repository](https://github.com/copycats-plus/copycats).

<a id="candidate-audit-batch-07"></a>

## Candidate audit batch 07

Date: 2026-11-16

### Euphoria Patches

- **Artifact:** Euphoria Patcher `1.10.5-r5.9.3-neoforge`, Minecraft 1.21.1; Modrinth release `QMsRXtSJ`.
- **Purpose:** Client-side add-on/patcher for Complementary Reimagined and Complementary Unbound shaders. It is not a general shader engine or gameplay mod.
- **License/dependencies:** MPL-2.0; the exact release declares no loader dependencies, but the project requires an external Complementary shader pack to provide the target features.
- **Disposition:** **Hold outside the core manifest.** It may be offered as an optional client visual component, but it does not belong in the server archive and should not be treated as useful without a compatible Complementary shader pack and shader-loader setup.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/euphoria-patches), [Modrinth release](https://api.modrinth.com/v2/project/euphoria-patches/version/QMsRXtSJ), [source repository](https://github.com/EuphoriaPatches/EuphoriaPatcher).

### Resourcify

- **Artifact:** Resourcify `1.8.7 [1.21.1-neoforge]`, client-only; Modrinth release `5KyUPNjh`.
- **Purpose:** In-game browser/updater for resource packs, data packs, and shaders from Modrinth and CurseForge.
- **Dependencies/license:** Requires Kotlin for Forge; licensed LGPL-3.0-only. It is client-only and has no server role.
- **Overlap/risk:** It overlaps with launcher/pack-management workflows rather than gameplay mods. In a curated pack it can permit users to install unreviewed content in-game, so it should be optional rather than part of the reproducible baseline.
- **Disposition:** **Hold as optional client utility.** Do not include in the server archive or rely on it for pack distribution.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/resourcify), [Modrinth release](https://api.modrinth.com/v2/project/resourcify/version/5KyUPNjh), [source repository](https://github.com/DeDiamondPro/Resourcify).

### Create: Copyfoxes

- **Artifact:** Copyfoxes 2.1.0, NeoForge, Minecraft 1.21.1; Modrinth release `iJDWyDsS`.
- **Purpose:** Adds variable-geometry copycat blocks and smaller/adjustable copycat shapes.
- **Compatibility concern:** The project description references the legacy Create 0.5.1 + Copycats 2.2.1 ecosystem despite publishing a 1.21.1 release, and Modrinth reports all-rights-reserved licensing with AI-generated code/content disclosure. This requires exact runtime validation against Create 6/Copycats+ 3.
- **Disposition:** **Hold pending compatibility test and license review.** It is not safe to add merely because a 1.21.1 file exists.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-copyfoxes), [Modrinth release](https://api.modrinth.com/v2/project/create-copyfoxes/version/iJDWyDsS).

### Aeronautics Military Structures

- **Artifact:** Aeronautics Military Structures 0.0.2, NeoForge, Minecraft 1.21.1; Modrinth release `mCrajMfp`.
- **Purpose:** Adds ready-made Create/Aeronautics vehicles and structures: plane, truck, SUV, helicopter, and related vehicles.
- **Dependencies:** Exact release requires Create, Create Propulsion: Simulated, Hot's Aerostuff, Create Aeronautics, Create: Diesel Generators, Sable, Steam 'n' Rails, and Copycats+.
- **Disposition:** **Recommend experimental promotion after dependency pinning.** It is highly relevant but has a large dependency surface and very low project maturity/download history. Test structure placement, all vehicle assemblies, and dedicated-server/client synchronization.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aeronautics-military-structures), [Modrinth release](https://api.modrinth.com/v2/project/aeronautics-military-structures/version/mCrajMfp).

<a id="candidate-audit-batch-08"></a>

## Candidate audit batch 08

Date: 2026-11-16

Scope: eight unresolved or artifact-identified Create/Aeronautics candidates from
`candidate-audit-ledger-2026-11-16.csv`. These candidates were checked against
the prior batch reports 03–07 and are not covered there. No pack files were
modified.

### Hot's Aerostuff

- **Artifact:** Hot's Aerostuff `1.1.7`, NeoForge/Minecraft 1.21.1; Modrinth
  release `p1qiZ6zk`, file `hotstuff-1.1.7.jar`.
- **Purpose and compatibility:** Adds Aeronautics-oriented blocks and
  components, including link relay, redstone levitite, copycat sails,
  analog torsion spring, and link casings. The release notes specifically
  mention schematicannon, Jade, wildcard-link crash, and copycat fixes.
  Modrinth declares both client and server sides required.
- **Dependencies:** The release declares Create Aeronautics as required.
  The project metadata exposes no source repository.
- **License:** `LicenseRef-All-Rights-Reserved`; redistribution rights are not
  sufficiently clear for the pack baseline.
- **Disposition:** **Hold outside the reproducible baseline pending explicit
  redistribution permission.** It is technically relevant and should be
  re-audited if a clear license is supplied.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/hots-aerostuff),
  [Modrinth release](https://api.modrinth.com/v2/version/p1qiZ6zk).

### Create: Blueprinted

- **Artifact:** Create: Blueprinted `2.2.6+mc1.21.1-neoforge`; Modrinth
  release `NYw719l6`, file `create_blueprinted-2.2.6.jar`.
- **Purpose and compatibility:** Exports Create schematics as PNG images from
  the schematic table. The release notes state that it updates Create:
  Schematic Preview and fixes an Iris/Aeronautics rendering issue. Modrinth
  marks the client side required and server side unsupported.
- **Dependencies:** Requires Create; the release also declares Create:
  Schematic Preview as an embedded dependency. It is not a gameplay/server
  dependency.
- **License/source:** MIT; official source is
  [salem-5/Create-Blueprinted](https://github.com/salem-5/Create-Blueprinted).
- **Disposition:** **Recommend as an optional client utility**, not a server
  manifest entry. Validate rendering with the pack's Iris/shader setup before
  distributing it.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-blueprinted),
  [Modrinth release](https://api.modrinth.com/v2/version/NYw719l6),
  [GitHub source](https://github.com/salem-5/Create-Blueprinted).

### Create Aeronautics: Delivery Required

- **Artifact:** `1.0.2`, NeoForge/Minecraft 1.21.1; Modrinth release
  `NOeDEseI`, file `createdeliveryrequired-1.0.2.jar`.
- **Purpose and compatibility:** Adds buying and selling of items using
  Aeronautics contraptions. The release notes are limited to translations and
  clipboard stack-size changes. Modrinth declares both sides required.
- **Dependencies:** No dependencies are declared in the exact release,
  although the feature description implies Create Aeronautics is a runtime
  prerequisite. This discrepancy must be tested rather than assumed away.
- **License/source:** `LicenseRef-All-Rights-Reserved`; no source repository is
  exposed by Modrinth.
- **Disposition:** **Hold pending dependency and redistribution review.**
  Do not promote solely from the existence of a 1.21.1 artifact; verify
  startup with Create Aeronautics and inspect the market/contract mechanics.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-aeronautics-delivery-required),
  [Modrinth release](https://api.modrinth.com/v2/version/NOeDEseI).

### Aeronautics Camera Sync

- **Artifact:** `1.4.0`, NeoForge/Minecraft 1.21.1; Modrinth release
  `UbgVQ0qd`, file `aero_cam_sync-1.4.0.jar`.
- **Purpose and compatibility:** Adds dynamic camera tilt for Create
  Aeronautics contraptions. The release reworks aiming, adds a public API and
  suppression option, and fixes interaction with throttle-lever rods.
  Modrinth declares client required and server optional.
- **Dependencies:** Requires Sable and optionally integrates with Create
  Aeronautics. The project is therefore client-facing but still coupled to the
  pack's Aeronautics/Sable versions.
- **License/source:** CC-BY-ND-4.0; official source is
  [playsi/Aeronautics-Camera-Sync](https://github.com/playsi/Aeronautics-Camera-Sync).
  The NoDerivatives condition should be preserved in any redistribution.
- **Disposition:** **Recommend as an optional client experiment.** Keep it out
  of the server baseline and test first/third person camera behavior, throttle
  interaction, and API consumers with current Sable/Aeronautics.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aero_cam_sync),
  [Modrinth release](https://api.modrinth.com/v2/version/UbgVQ0qd),
  [GitHub source](https://github.com/playsi/Aeronautics-Camera-Sync).

### Create: Coasters Simulated

- **Artifact:** `0.1.5`, NeoForge/Minecraft 1.21.1; Modrinth release
  `PGhQoSBq`, file `simulatedcoasters-0.1.5.jar`.
- **Purpose and compatibility:** Adds physics-based rollercoasters with loops
  and jumps. The release includes critical FPS improvements, cart-link
  changes, riveted-sublevel fixes, and a safeguard against extreme track
  placement lag. Modrinth declares both sides required.
- **Dependencies:** Requires Create and Sable. Both are already central to the
  target Create/Aeronautics stack.
- **License/source:** MIT; no source URL is exposed in Modrinth project
  metadata.
- **Disposition:** **Recommend experimental promotion after runtime testing.**
  Test dedicated-server synchronization, long/invalid track placement,
  riveted sublevels, cart snapping, and interaction with Aeronautics moving
  physics objects. Do not treat the performance fixes as proof of stability.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-coasters-simulated),
  [Modrinth release](https://api.modrinth.com/v2/version/PGhQoSBq).

### Create: Aeroworks

- **Artifact:** `1.5.0+mc1.21.1`, NeoForge; Modrinth release `6kk7ruR3`,
  file `aeroworks-1.5.0.jar`.
- **Purpose and compatibility:** Adds Aeronautics controls and modules,
  including gyroscope/joystick-related blocks, control stands, copper and
  dyed steering-wheel variants, and Drive-By-Sable compatibility. Modrinth
  declares both sides required.
- **Dependencies:** Requires Sable and Create Aeronautics.
- **License/source:** `LicenseRef-Create-Aeroworks-License`; no source
  repository is exposed in Modrinth metadata. The custom license must be
  obtained and checked before redistribution.
- **Disposition:** **Hold pending license text and compatibility testing.**
  If redistribution is permitted, test control modules, copycat control
  stands, keybind behavior, and Drive-By-Sable interactions on both client and
  dedicated server.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-aeroworks),
  [Modrinth release](https://api.modrinth.com/v2/version/6kk7ruR3).

### Create Aeronautics x Curios API Compat

- **Artifact:** `2.0`, NeoForge/Minecraft 1.21.1; Modrinth release `mFcxlsvt`,
  file `createaeronauticscurios-neoforge-1.21.1-2.2.jar`.
- **Purpose and compatibility:** Adds full Curios API support to Create
  Aeronautics. The release fixes remote-typewriter escape crashes, keybinding
  initialization hazards, and missing text/sound. Modrinth declares both
  sides required.
- **Dependencies:** Requires Create Aeronautics, Curios API, and Create.
  These are explicit release dependencies.
- **License/source:** `LicenseRef-All-Rights-Reserved`; official source is
  [titammodswa/aeronautics-curios](https://github.com/titammodswa/aeronautics-curios),
  but the artifact's redistribution terms remain unclear.
- **Disposition:** **Hold outside the baseline pending redistribution
  permission.** If cleared, test Curios slot registration, remote typewriter
  mode, keybind initialization, and server/client inventory synchronization.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-aeronautics-x-curios-api-compat),
  [Modrinth release](https://api.modrinth.com/v2/version/mFcxlsvt),
  [GitHub source](https://github.com/titammodswa/aeronautics-curios).

### Create: Bits 'n' Tracks Community Edition

- **Artifact:** `3.0.3`, NeoForge/Minecraft 1.21.1; Modrinth release `u76G5vP1`,
  file `bits_n_tracks-3.0.3.jar`.
- **Purpose and compatibility:** Adds flanged cogwheels and working tank tracks
  driven by Sable physics. The release fixes ModernFix creative-tab layout,
  kinetic feedback loops that could crash a server, rotated-object particles,
  wheel/track terrain interaction, and vehicle settling.
- **Dependencies:** Requires Create, Sable, Hot's Aerostuff, and Create:
  Bits 'n' Bobs. This is a substantial dependency chain; Hot's Aerostuff is
  currently held for licensing, so the chain is not presently promotable.
- **License/source:** GPL-3.0-only; official source is
  [Atmerek/bits-n-tracks-ce](https://github.com/Atmerek/bits-n-tracks-ce).
- **Disposition:** **Hold pending the Hot's Aerostuff licensing decision and
  integrated physics testing.** If the dependency chain is cleared, test
  track grip, vehicle settling, kinetic-loop protection, ModernFix
  interaction, and dedicated-server stability.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/bits-n-tracks-ce),
  [Modrinth release](https://api.modrinth.com/v2/version/u76G5vP1),
  [GitHub source](https://github.com/Atmerek/bits-n-tracks-ce).

### Batch disposition summary

- **Optional client candidates:** Create: Blueprinted; Aeronautics Camera Sync.
- **Promising but runtime-gated:** Create: Coasters Simulated.
- **Held for licensing/redistribution:** Hot's Aerostuff; Create Aeronautics:
  Delivery Required; Create: Aeroworks; Create Aeronautics x Curios API Compat.
- **Blocked by dependency-chain licensing plus runtime risk:** Create: Bits 'n'
  Tracks Community Edition.

<a id="candidate-audit-batch-09"></a>

## Candidate audit batch 09

Date: 2026-11-16

Scope: the next eight ledger candidates not covered by batches 03–08, selected in
ledger order with priority given to Create/Aeronautics and adjacent candidates.
No pack files were modified.

### Create AeroFreight

- **Primary-source status:** No exact Modrinth project or 1.21.1 NeoForge release
  was returned by the Modrinth project search for `Create AeroFreight`; no
  official source repository was verified in the available primary-source
  searches.
- **Compatibility/dependencies:** Without an exact artifact, Minecraft/NeoForge,
  Create, Aeronautics/Sable requirements, and side declaration cannot be
  established.
- **Licensing:** No verifiable artifact license or source license.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** Do not
  promote from the CurseForge inventory name or versionless row alone.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Create%20AeroFreight&limit=5)

### Create Aeronautics: Claims

- **Artifact:** `0.9.5`, NeoForge/Minecraft 1.21.1; Modrinth release `GBQG9g6R`,
  file `aeroclaims-0.9.5.jar`. The jar declares NeoForge `>=21.1.200`, Sable
  `>=2.0.5`, and Minecraft `[1.21.1,1.22)` on both sides.
- **Purpose/compatibility:** Adds claim blocks for Aeronautics sub-levels and
  integrates optionally with FTB Teams, Open Parties and Claims, FTB Chunks, and
  Create Big Cannons. The current pack's Sable `2.0.6` satisfies the declared
  minimum; the claims/permission behavior still needs dedicated-server testing.
- **Dependencies:** Sable is required. FTB Teams, OPAC, FTB Chunks, and Create
  Big Cannons are optional according to `META-INF/neoforge.mods.toml`.
- **License:** MIT in both Modrinth metadata and the jar.
- **Disposition:** **Recommend experimental promotion after runtime testing.**
  Test claim creation on ships/aircraft, resize/refresh after structural edits,
  Create machine interaction protection, permissions, and persistence across
  unload/reload. Avoid treating optional claim integrations as required.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aeroclaims),
  [Modrinth release](https://api.modrinth.com/v2/version/GBQG9g6R),
  [jar metadata](https://cdn.modrinth.com/data/CwZ8q37q/versions/GBQG9g6R/aeroclaims-0.9.5.jar)

### Iron's Spells 'n Spellbooks Aeronautics

- **Primary-source status:** No exact Modrinth project/release or official source
  repository for the named Aeronautics compatibility candidate was verified.
  Modrinth search returns unrelated packs/projects rather than an exact addon.
- **Compatibility/dependencies:** The required Iron's Spells 'n Spellbooks,
  Create, Aeronautics, and Sable versions and client/server side are therefore
  unverified.
- **Licensing:** No exact artifact or source license was verified.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** The
  candidate must not be inferred from a modpack that merely contains both
  Create Aeronautics and Iron's Spells.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Iron%27s%20Spells%20n%20Spellbooks%20Aeronautics&limit=5)

### Create Kinetic Grip

- **Primary-source status:** No exact Modrinth project/release or official source
  repository was verified for this candidate.
- **Compatibility/dependencies:** Create/Sable/Aeronautics requirements,
  Minecraft/NeoForge target, side, and the behavior of its physics or grip
  changes cannot be established without the exact artifact.
- **Licensing:** No verifiable artifact or source license.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** Physics
  patches should not be installed based only on the candidate name.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Create%20Kinetic%20Grip&limit=5)

### Create Aeronautics Shield Generator: Force Field

- **Primary-source status:** No exact Modrinth project/release or official source
  repository was verified for the named candidate.
- **Compatibility/dependencies:** No authoritative evidence establishes its
  1.21.1 status, Create/Aeronautics/Sable dependencies, side, or interaction with
  moving sub-levels.
- **Licensing:** No verifiable artifact or source license.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** Do not
  add an unpinned force-field implementation to the baseline.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Create%20Aeronautics%20Shield%20Generator%20Force%20Field&limit=5)

### Create Big Cannons

- **Artifact:** `5.11.7`, NeoForge/Minecraft 1.21.1; Modrinth release `bOiDu0LS`,
  file `createbigcannons-5.11.7+mc.1.21.1.jar`.
- **Compatibility/dependencies:** Jar metadata requires NeoForge `21.1.228`,
  Minecraft 1.21.1, Create `[6.0.7,6.1.0)`, and Ritchie's Projectile Library
  `>=2.1.2`. Optional integrations include Copycats, FramedBlocks, Curios,
  Sable, Create: Simulated, Aeronautics, and Offroad. The current Create `6.0.10`
  fits the range; RPL is not currently present in the pack and must be added and
  audited separately before promotion.
- **Purpose:** Adds multiblock cannons, autocannons, projectiles, kinetic aiming/
  loading, fuzes, and configurable artillery systems. Release `5.11.7` includes
  Sable compatibility and fixes a Sable shell-impact `NoSuchMethodError` crash.
- **License:** Mixed licensing: source/localization under MIT; handmade textures
  and models under CC BY-NC-SA 4.0. Redistribution must preserve both terms and
  the noncommercial/share-alike asset restrictions.
- **Disposition:** **Recommend experimental promotion after dependency pinning.**
  Add only with an exact RPL release and test Create/Sable/Aeronautics loading,
  cannon assembly, projectile synchronization, schematic behavior, datapack
  materials, and dedicated-server performance. It is not a harmless decoration
  addon: it adds destructive multiplayer gameplay and significant projectile
  simulation.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-big-cannons),
  [Modrinth release](https://api.modrinth.com/v2/version/bOiDu0LS),
  [jar metadata](https://cdn.modrinth.com/data/GWp4jCJj/versions/bOiDu0LS/createbigcannons-5.11.7%2Bmc.1.21.1.jar),
  [official source](https://github.com/Cannoneers-of-Create/CreateBigCannons),
  [license](https://github.com/Cannoneers-of-Create/CreateBigCannons/blob/0b3e23456f38bac359112d82d6aad1b5430c04d1/LICENSE.md)

### Create: Rolling Tones

- **Artifact:** `rolling_tones_0.2.2`, NeoForge/Minecraft 1.21.1; Modrinth release
  `6QNmBE48`, file `rolling-tones-0.2.2.jar`.
- **Purpose/compatibility:** Client-only terrain-aware rolling and skidding sounds
  for Aeronautics wheels, with optional Create: Tracks support. Jar metadata
  requires Create `[6.0.10,6.1.0)`, Sable `[2.0.0,3.0.0)`, Offroad `>=1.3.0`,
  and SN Assets `>=1.0.0`; Tracks `1.0.1–<1.1.0` is optional. The current pack
  does not contain the required Offroad, SN Assets, or Tracks chain.
- **License:** GPL-3.0-only for code; assets are all-rights-reserved. The source
  repository is public, but asset redistribution terms must be respected.
- **Disposition:** **Hold as an optional client experiment pending dependency
  chain review.** It must stay out of the server archive; first verify the exact
  Offroad/SN Assets versions and then test sound registration, volume/config
  behavior, and Aeronautics wheel/track movement.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-rolling-tones),
  [Modrinth release](https://api.modrinth.com/v2/version/6QNmBE48),
  [jar metadata](https://cdn.modrinth.com/data/eMSbM34C/versions/6QNmBE48/rolling-tones-0.2.2.jar),
  [official source](https://github.com/SnailPerson/Create-Rolling-Tones)

### Aeronautics Wind Sound

- **Artifact:** `1.0.1`, NeoForge/Minecraft 1.21.1; Modrinth release `9p7pjRKb`,
  file `aeronautics_windsound-1.0.1.jar`.
- **Purpose/compatibility:** Adds speed- and shelter-sensitive wind audio while
  riding an Aeronautics vehicle. The jar requires Minecraft 1.21.1, NeoForge, and
  the client-side `aeronautics_bundled` module; the Modrinth release identifies
  Create Aeronautics as the required project. The current pack already contains
  Create Aeronautics `1.3.2`.
- **Licensing:** MIT. No official source repository is exposed in Modrinth
  metadata; retain the official Modrinth artifact and license notice.
- **Disposition:** **Recommend as an optional client experiment.** Keep it out of
  the server-only archive and test seated versus standing riders, sheltered
  attenuation, speed thresholds, config loading, and client behavior on moving
  Aeronautics sub-levels.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aeronautics-wind-sound),
  [Modrinth release](https://api.modrinth.com/v2/version/9p7pjRKb),
  [jar metadata](https://cdn.modrinth.com/data/XU9MYvTx/versions/9p7pjRKb/aeronautics_windsound-1.0.1.jar)

### Batch disposition summary

- **Recommend experimental promotion after testing:** Create Aeronautics: Claims;
  Create Big Cannons after adding/pinning Ritchie's Projectile Library.
- **Optional client experiment:** Aeronautics Wind Sound.
- **Hold for missing dependency chain:** Create: Rolling Tones.
- **Hold pending exact primary artifact/source evidence:** Create AeroFreight;
  Iron's Spells 'n Spellbooks Aeronautics; Create Kinetic Grip; Create
  Aeronautics Shield Generator: Force Field.

The batch found no basis for modifying pack files. The strongest actionable
candidate is Create Aeronautics: Claims because its exact release matches the
current Sable version; Create Big Cannons is technically compatible with the
current Create version but has a required, currently absent projectile-library
dependency and mixed asset licensing.

<a id="candidate-audit-batch-10"></a>

## Candidate audit batch 10

Date: 2026-11-16

Scope: the next ten artifact-prioritized ledger candidates not substantively
covered by batches 03–09. The audit uses Modrinth project/release metadata,
official source links, and inspected jar metadata. No pack files were modified.

### Recommendation summary

**Recommend runtime-gated experiments:** Create: Towed, VS/Sable Hose
Connectors, Create: Aero Cables, and Create: Cyber Goggles.

**Hold pending licensing, dependency, or identity resolution:** Create
Cosmonautics, Create: Gunsmithing, Create: The Air War, Create Aeronautics:
Discovery, Create: Hostile Skies, and Simulated Gauges.

The strongest server-side candidates are Aero Cables and Hose Connectors.
Cosmonautics and the combat/raid candidates add substantial world or gameplay
surface area and should not be promoted from metadata alone.

### Create: Towed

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

### Create Cosmonautics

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

### Create: Gunsmithing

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

### Create: The Air War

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

### VS/Sable Hose Connectors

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

### Create: Aero Cables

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

### Simulated Gauges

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

### Create Aeronautics: Discovery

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

### Create: Hostile Skies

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

### Create: Cyber Goggles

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

<a id="candidate-audit-batch-11"></a>

## Candidate audit batch 11

Date: 2026-11-16  
Scope: the next ten ledger candidates after batch 10 (ledger rows 157–166), selected in ledger order. The audit uses primary Modrinth project/release records, downloaded official Modrinth artifacts, and official source repositories/license files. **No pack files were modified.**

### Recommendation summary

- **Recommend experimental promotion after dependency/runtime checks:** Observable.
- **Retain as an existing experimental utility, runtime-gated:** spark; ServerCore; TrashSlot.
- **Hold outside the baseline:** Long NBT Killer; Streamotes; Trash Cans; Vanilla Backport.
- **Hold pending exact primary evidence:** Shtreimel Sable Server Utility; Geophilic Backport + Vanilla Backport Compact.

### Observable

- **Exact artifact:** Modrinth project `VYRu7qmG`, release `f8lSH3bs`, version `5.4.4+neoforge`, file `observable-5.4.4.jar`; SHA-512 `e594ed3a4a211158db1282202a48ded9b824d2f326e985d86116ad1709b6111cf41eba3f6ad9a4a84a8053bc8a641f955c1d4090b5776bfb9448580c26816185`.
- **Purpose/compatibility:** Observable is a server-lag inspection tool. The release is declared required on both client and server and targets NeoForge 1.21.1. The jar requires NeoForge `>=21.0`, Architectury API `>=8`, and Kotlin for Forge `>=1.11.0` (the Kotlin dependency is present in the jar metadata as a commented optional-looking block, while Modrinth declares Kotlin and Architectury as required; resolve this discrepancy at startup).
- **Dependencies/overlap:** Kotlin for Forge is already in the pack; Architectury is not. Observable complements rather than duplicates spark: Observable is an in-world lag visualizer, while spark provides profiling/health commands. It should be evaluated alongside, not instead of, spark.
- **License/source:** MPL-2.0 in Modrinth and the official `tasgon/observable` repository. The repository's license file confirms Mozilla Public License 2.0.
- **Disposition:** **Recommend experimental promotion after adding/pinning Architectury API and validating the dependency discrepancy.** Test client/server startup, lag visualization on Create contraptions and Aeronautics sub-levels, and whether its instrumentation affects tick time or render performance.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/VYRu7qmG), [release](https://api.modrinth.com/v2/version/f8lSH3bs), [artifact](https://cdn.modrinth.com/data/VYRu7qmG/versions/f8lSH3bs/observable-5.4.4.jar), [official source/license](https://github.com/tasgon/observable).

### spark

- **Exact artifact:** Modrinth project `l6YH9Als`, release `v5qtqRQi`, version `1.10.124-neoforge-1.21.1`, file `spark-1.10.124-neoforge.jar`; SHA-512 `f86ce34f2759c69df82578c397ff55b666c84626229a98f598458b960c21b38c95d6bfef4772af7f963c4f4868e5e2d9aef6b99c1d51bab55bf45e0e6e6b5ed4`.
- **Purpose/compatibility:** Official documentation describes CPU profiling, memory/heap inspection, GC monitoring, TPS/health reporting, and command-driven diagnostics. Modrinth marks client and server optional; the NeoForge jar requires NeoForge `>=20` and has no mod dependencies. This exact artifact is a manually backported 1.21.1 build, so profiler command and async-profiler behavior should be checked on the pack's Java/runtime combination.
- **License/source:** GPL-3.0-only; official source is `lucko/spark`, whose repository contains the GPL license.
- **Disposition:** **Retain the existing manifest entry as the pack's primary diagnostic utility; runtime-gate only.** Keep it available on the server and use it to measure Sable/Create tick cost, C2ME interactions, worldgen, and backup windows. It is complementary to Observable, not a reason to add duplicate profilers blindly.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/l6YH9Als), [release](https://api.modrinth.com/v2/version/v5qtqRQi), [artifact](https://cdn.modrinth.com/data/l6YH9Als/versions/v5qtqRQi/spark-1.10.124-neoforge.jar), [official source/license](https://github.com/lucko/spark).

### Long NBT Killer

- **Exact artifact:** Modrinth project `rWOcJQI6`, release `tT7Jlien`, version `NeoForge-1.21.3-1.0.0`, file `LongNBTKiller-NeoForge-1.21.3-1.0.0.jar`; SHA-512 `2ae78186dea87f9d407a3d8454524ea42986399b2cf2eb9cba51d371faf2735373d20702e4ca18f2ec62e37f806bf92a8fa713ca210c29d287a81271907e9296`.
- **Purpose/compatibility:** The official description is narrowly defensive: prevent crashes caused by deeply nested NBT. The only exact release returned is explicitly named for NeoForge 1.21.3, not 1.21.1. Its metadata uses loader version `[4,)` and does not provide a 1.21.1 Minecraft dependency, which is not sufficient evidence for this pack's 1.21.1 baseline.
- **Dependencies/licensing:** No declared mod dependencies. The artifact and Modrinth use the Nova Relay License 1.0; the official repository license is custom and must not be treated as an open-source license.
- **Disposition:** **Hold outside the 1.21.1 baseline; do not promote a 1.21.3-only artifact as a compatibility fix.** Revisit only if the author publishes an exact 1.21.1 NeoForge release or source evidence demonstrates compatibility. If later tested, use malformed/deep-NBT fixtures and confirm it does not mask data-corruption problems.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/rWOcJQI6), [release](https://api.modrinth.com/v2/version/tT7Jlien), [artifact](https://cdn.modrinth.com/data/rWOcJQI6/versions/tT7Jlien/LongNBTKiller-NeoForge-1.21.3-1.0.0.jar), [official source/license](https://github.com/Nova-Committee/LongNbtKiller).

### Streamotes

- **Exact artifact:** Modrinth project `IAJz3K09`, release `cfEBcwJi`, version `1.2.15+1.21`, file `streamotes-NEOFORGE-1.2.15+1.21.jar`; SHA-512 `ac7b6ffbf326cc9d4e8c31de6b4c5a7c26e246ffbf2b061150b28996071f3d832ba90bf3f0184151e6df2021bdf4a274e3b4a785a2a8a7b77063b77a468b267d`.
- **Purpose/compatibility:** Adds Twitch/BTTV/FFZ/7TV emote integration. The jar targets Minecraft `[1.21,1.21.2)`, NeoForge `>=21.0.167`, and requires YetAnotherConfigLib v3. Modrinth declares client required and server optional; it is therefore a client-facing chat utility, not a server gameplay dependency.
- **Dependencies/overlap:** YACL is not currently established in the pack and must be pinned separately if this is ever tested. It has no meaningful Create/Aeronautics overlap, but network/chat privacy and external-service behavior deserve operator review.
- **License/source:** Modrinth and the jar say All Rights Reserved. No source URL is exposed by the Modrinth project; the linked issues repository does not establish redistribution permission.
- **Disposition:** **Hold outside the reproducible baseline pending explicit redistribution permission and an offline/failure-mode review.** Do not ship it merely because the artifact loads on 1.21.1; the license and external emote-service behavior are unresolved.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/IAJz3K09), [release](https://api.modrinth.com/v2/version/cfEBcwJi), [artifact](https://cdn.modrinth.com/data/IAJz3K09/versions/cfEBcwJi/streamotes-NEOFORGE-1.2.15%2B1.21.jar), [official issue repository](https://github.com/XspeedPL/Streamotes/issues).

### ServerCore

- **Exact artifact:** Modrinth project `4WWQxlQP`, release `6N9hXiRa`, version `1.5.19+1.21.1`, file `servercore-neoforge-1.5.19+1.21.1.jar`; SHA-512 `55b97df4cc46f52db85b96487188d73c62d511229d98859991c115414c5f1ab37f2f40a0f2edb5692220aa94d6c48b392b0a2d8593b3c3381b1fcbde2a728c8f`.
- **Purpose/compatibility:** Official documentation describes server optimizations for chunk ticking, mob spawning, item frames, lag spikes, and configurable entity processing. The release requires Minecraft `[1.21,)` and NeoForge `[20.2.86,)`, is server-only in Modrinth metadata, and has no declared mod dependencies. Its README says behavior-changing options are disabled by default, but configuration can materially alter gameplay.
- **Overlap/risk:** The current pack already contains this exact entry. It overlaps the performance surface of ModernFix, Lithium, C2ME, and Chunksmith; do not enable aggressive ServerCore options without measuring tick behavior and entity/AI correctness.
- **License/source:** MIT; official source is `Wesley1808/ServerCore`.
- **Disposition:** **Retain the existing entry, but keep it runtime-gated and configuration-reviewed.** Establish a documented baseline before changing ServerCore settings; test Aeronautics moving sub-levels, Create contraptions, mobcaps, chunk generation, and dedicated-server shutdown/restart.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/4WWQxlQP), [release](https://api.modrinth.com/v2/version/6N9hXiRa), [artifact](https://cdn.modrinth.com/data/4WWQxlQP/versions/6N9hXiRa/servercore-neoforge-1.5.19%2B1.21.1.jar), [official source](https://github.com/Wesley1808/ServerCore).

### Shtreimel Sable Server Utility

- **Primary-source status:** No exact Modrinth project/release or official source repository was found for the named candidate. Modrinth search returned no exact project, and the available official GitHub repository search found no matching source.
- **Compatibility/dependencies:** The candidate's Minecraft/NeoForge version, Sable/Aeronautics dependency range, side declaration, features, and interaction with the pack's server utilities cannot be verified without the exact artifact.
- **Licensing:** No artifact or authoritative license text was verified.
- **Disposition:** **Hold pending an exact primary artifact or official source.** Do not infer identity from similarly named Sable/Aeronautics projects or from a modpack listing.
- **Primary sources searched:** [Modrinth search](https://api.modrinth.com/v2/search?query=Shtreimel%20Sable%20Server%20Utility&limit=10), [GitHub repository search](https://api.github.com/search/repositories?q=Shtreimel+Sable).

### TrashSlot

- **Exact artifact:** Modrinth project `vRYk0bv7`, release `HY8Ybozd`, version `21.1.11+neoforge-1.21.1`, file `trashslot-neoforge-1.21.1-21.1.11.jar`; SHA-512 `4d3b7e5a103829d4cc5adafa18e05071f59ed1eb16ef198890b615e000aaa2d8447f9651a60c981886cbeb137c96abace32e235527f9d818b06ff7ae473d9cd2`.
- **Purpose/compatibility:** Adds a draggable trash slot to inventory screens. The exact jar requires Minecraft `[1.21,)`, NeoForge `[21-beta,)`, and Balm `[21.0.39,)`, on both sides. The current pack already contains the exact TrashSlot release and Balm `21.0.67`.
- **Overlap/risk:** It overlaps functionally with Trash Cans only at the “void an item” outcome; TrashSlot is an inventory-screen convenience and does not add world blocks, fluid voiding, or energy voiding. The release fixes a crash when pressing Delete over an invalid slot; still test keybind conflicts and accidental deletion policy.
- **License/source:** All Rights Reserved. The official permissions page, not an open-source license, governs redistribution. Official source is `TwelveIterations/TrashSlot`; its repository also contains an All Rights Reserved license.
- **Disposition:** **Retain the existing experimental entry, subject to the author's permissions terms and a client GUI regression test.** Do not describe it as freely redistributable; verify the T key/Delete behavior and inventory-screen compatibility with JEI/EMI and the pack's keybinds.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/vRYk0bv7), [release](https://api.modrinth.com/v2/version/HY8Ybozd), [artifact](https://cdn.modrinth.com/data/vRYk0bv7/versions/HY8Ybozd/trashslot-neoforge-1.21.1-21.1.11.jar), [official source](https://github.com/TwelveIterations/TrashSlot), [permissions](https://mods.twelveiterations.com/permissions).

### Trash Cans

- **Exact artifact:** Modrinth project `4QrnfueM`, release `TbzPls06`, version `1.1.2-neoforge-mc1.21`, file `trashcans-1.1.2-neoforge-mc1.21.jar`; SHA-512 `77596fa36ed03564bdd290871d4987f8e7b24a626de99b1e23536a00e6400d0c6d4a6c528462338c88554817e7963308b0be97d1a2d55c9c138083a54ca2f36c`.
- **Purpose/compatibility:** Adds item, fluid, energy, and ultimate trash cans. The jar targets Minecraft `[1.21,1.21.2)`, NeoForge `>=21.0.78-beta`, and requires SuperMartijn642's Core Lib `[1.1.24,1.2.0)` plus Config Lib `[1.1.6,)`; Mekanism is optional. Those required libraries are not currently present in the pack.
- **Overlap/risk:** It is broader than TrashSlot and can irreversibly void fluids, gases, and energy. The 1.1.2 changelog fixes item-slot decrement behavior; earlier releases addressed deleted-item recovery and Mekanism gas interaction. Any promotion needs explicit operator policy and config review, especially for nuclear waste.
- **License/source:** All Rights Reserved in Modrinth and the jar. Official source is `SuperMartijn642/TrashCans`; no permissive redistribution license was verified.
- **Disposition:** **Hold outside the baseline pending redistribution permission and dependency-chain audit.** If cleared, test only in a disposable world, verify recovery/config behavior, and document that it is not equivalent to the safer client-only TrashSlot utility.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/4QrnfueM), [release](https://api.modrinth.com/v2/version/TbzPls06), [artifact](https://cdn.modrinth.com/data/4QrnfueM/versions/TbzPls06/trashcans-1.1.2-neoforge-mc1.21.jar), [official source](https://github.com/SuperMartijn642/TrashCans).

### Vanilla Backport

- **Exact artifact:** Modrinth project `6xwxDTgf`, release `mGS7BxD4`, version `1.2.2`, file `VanillaBackport-neoforge-1.21.1-1.2.2.jar`; SHA-512 `89b0fbe66fb26cbc74d8ba55d2e6c76ea9652a0812582a955b1f32604a1d033f2be59f06df7cd4232520b8edba6074ac724525136d5ceaa1cfce88a53ab7d9`.
- **Purpose/compatibility:** Backports modern Minecraft features and requires Platform `[1.4,)`, NeoForge `[21.1,)`, and Minecraft `[1.21.1,)` on both sides. The artifact is approximately 64 MB and the current pack does not contain Platform. Its feature surface is very broad and may overlap vanilla 1.21.1 content, Create integrations, and other backport/compat candidates.
- **Dependencies/licensing:** Platform is required and would need a separate exact audit. Modrinth identifies a custom `VBL` license; the official repository license is “Vanilla Backport License 1.0” and All Rights Reserved, not a conventional open-source license.
- **Disposition:** **Hold outside the 1.21.1 baseline; do not add a broad backport whose target version is already the pack's native Minecraft version.** Only revisit for a specifically needed feature, with Platform and every compatibility addon audited and redistribution terms confirmed.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/6xwxDTgf), [release](https://api.modrinth.com/v2/version/mGS7BxD4), [artifact](https://cdn.modrinth.com/data/6xwxDTgf/versions/mGS7BxD4/VanillaBackport-neoforge-1.21.1-1.2.2.jar), [official source/license](https://github.com/ItsBlackGear/VanillaBackport).

### Geophilic Backport + Vanilla Backport Compact

- **Primary-source status:** No exact Modrinth project/release or official source repository was verified for the named compatibility candidate. Modrinth has separate projects for Geophilic and Geophilic Backport, but neither search result identifies the exact “Geophilic Backport + Vanilla Backport Compact” artifact from the ledger row. GitHub repository search likewise returned no exact source.
- **Compatibility/dependencies:** The candidate's exact worldgen patch, supported Geophilic/Vanilla Backport versions, loader, side, and interaction with the pack's other worldgen mods cannot be established. This is especially important because Vanilla Backport itself is currently held.
- **Licensing:** No exact artifact or authoritative license text was verified.
- **Disposition:** **Hold pending an exact primary artifact/source; do not infer compatibility from the standalone Geophilic or Geophilic Backport projects.** If found, test fresh-world biome placement and existing-world safety before promotion.
- **Primary sources searched:** [Modrinth search](https://api.modrinth.com/v2/search?query=Geophilic%20Backport%20Vanilla%20Backport%20Compact&limit=10), [Geophilic project search](https://api.modrinth.com/v2/search?query=Geophilic&limit=10), [GitHub repository search](https://api.github.com/search/repositories?q=Geophilic+Backport+Vanilla+Backport+Compact).

### Batch conclusion

**The actionable performance candidates are Observable, spark, and ServerCore, but Observable needs Architectury and runtime validation while spark and ServerCore are already present. The storage candidates are not automatic additions: TrashSlot is already present under an All Rights Reserved permissions regime, while Trash Cans is held because it adds irreversible world utilities, missing required libraries, and unresolved redistribution terms. The 1.21.1 baseline should not absorb Long NBT Killer's 1.21.3 artifact or Vanilla Backport's broad backport layer.**

<a id="candidate-audit-batch-12"></a>

## Candidate audit batch 12

Date: 2026-11-16  
Scope: the next **ten exact, artifact-backed candidates** after batch 11 that were not covered by batches 03–11, prioritized for Create/Aeronautics gameplay, logistics, performance, worldgen, and client UX. Rows without an exact primary artifact were not counted toward the ten (including Vanilla Backport compatibility rows and Steam 'n' Rails, for which no 1.21.1 NeoForge release was verified). No pack files were modified.

### Recommendation summary

- **Recommend runtime-gated experiments:** Flerovium; ImmediatelyFast; Colorwheel; Not Enough Recipe Book; EMI Recipe Sharing; Extra Mod Integrations; Create: Deep Seas – Lava Fix.
- **Recommend only after dependency/identity checks:** Create Aeronautics: Tournament; Create: Northstar-Aeronautics Compatibility.
- **Hold:** Create: Continuum, because it depends conceptually on the already-held Vanilla Backport stack and has no meaningful value without that stack.

### Create: Continuum (Vanilla Backport Integration)

- **Exact artifact:** Modrinth project `qGSCOjVE`, release `B6xXrx6O`, version `1.0.0`, file `create_continuum-1.0.0-1.21.1-neoforge.jar`; SHA-512 `0fa8561169103e728ef3fdbcc651e302b1242bf990c38031787c85cd4f72a815459d4dcbd0cb9a22760b8725d4301af15c832eea8c7735303e21ee9f652eef55`.
- **Evidence:** The project says it bridges Create and Vanilla Backport with recipes using backported vanilla features. The jar targets Minecraft 1.21.1 and NeoForge >=21.1.190, both sides, and declares no Create or Vanilla Backport dependency. The project metadata and jar say the license is not permissive/clear (`All Rights Reserved` in Modrinth; `Not specified` in the jar); the artifact was made with MCreator and exposes no official source repository.
- **Disposition:** **Hold outside the baseline.** It is only useful if Vanilla Backport and its required Platform dependency are deliberately adopted, yet that broad backport is already held because the pack is native 1.21.1. The absent dependency declarations also make recipe compatibility uncertain.
- **Recommendation:** **Do not promote; revisit only with a specific Vanilla Backport feature requirement, exact dependency pins, and redistribution clearance.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/qGSCOjVE), [release](https://api.modrinth.com/v2/version/B6xXrx6O), [artifact](https://cdn.modrinth.com/data/qGSCOjVE/versions/B6xXrx6O/create_continuum-1.0.0-1.21.1-neoforge.jar).

### Create Aeronautics: Tournament

- **Exact artifact:** Modrinth project `cBLjBt5l`, release `Q9aNXMIX`, version `0.0.1_normal_pressure`, file `create-aeronautics-tournament-0.0.1_normal_pressure.jar`; SHA-512 `e6eb66b9efeabfa1dcf46806e55ac0841a2a486c0a03102815f1fa4585558afccfba3f8abc6cc8e18228c891e5ac544fb0c043c8c809fc825109911474c1dfd8`.
- **Evidence:** The official README describes six-way redstone thrusters, six-way spinners, and tournament flaps for Sable aircraft; force/torque multipliers are configurable through block NBT. The jar requires Minecraft 1.21.1, NeoForge, and Sable >=1.0.6 on both sides. The Modrinth page says Apache-2.0, while the inspected jar says `All Rights Reserved`; this license conflict must be resolved. The release changelog calls this a “normal pressure” build and says not to update the version, indicating an unusual/experimental release process.
- **Disposition:** **Hold pending license reconciliation and physics testing.** The functionality is directly relevant to Aeronautics vehicle control, but arbitrary NBT multipliers and new force/torque blocks can destabilize flight, griefing, or server performance.
- **Recommendation:** **Test only in a disposable branch/world after confirming the license and current Sable API; measure propulsion, torque, chunk unload, redstone scaling, and multiplayer synchronization before any promotion.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/cBLjBt5l), [release](https://api.modrinth.com/v2/version/Q9aNXMIX), [official source/README](https://github.com/goodHCT/sable_tournament).

### Flerovium

- **Exact artifact:** Modrinth project `4Rh1Mobu`, release `PHD5rYo3`, version `1.2.0`, file `flerovium-neoforge-1.21.1-1.2.0-all.jar`; SHA-512 `b19e348d01ab4c059b5a5277b4e7caea828a9e2e7d49871ae3a0c495d76a473865126fa6a10a6044f67742221fb3dd1ff25fffc0c85eacac8a52a95adc37824f`.
- **Evidence:** The project describes client-only rendering optimizations for items, particles, and entities, and explicitly says the 1.21.1 NeoForge build requires Sodium. The jar targets Minecraft 1.21.1, NeoForge >=21.1.0, and Sodium [0.8.13,0.9) on the client; it declares no server dependency. The release adds `disableSoundDistanceCull` and startup optimizations. License is LGPL-3.0-only.
- **Disposition:** **Recommend as a client-only performance experiment, gated on the pack's Sodium version.** It could improve factory-heavy rendering, but it overlaps other client render mixins and must not be assumed safe with Iris/Flywheel/Colorwheel.
- **Recommendation:** **Pin only after confirming Sodium's exact API range; benchmark Create contraptions, Aeronautics ships, particles, entity-heavy scenes, and shader-disabled startup against a baseline.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/4Rh1Mobu), [release](https://api.modrinth.com/v2/version/PHD5rYo3), [source](https://github.com/MoePus/Flerovium).

### ImmediatelyFast

- **Exact artifact:** Modrinth project `5ZwdcRci`, release `EJzmEPZV`, version `1.6.15+1.21.1-neoforge`, file `ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar`; SHA-512 `c115cad7b060373fc597aae08c685e2d56f173b88b792a4a2c229e222f8da293b99865e9553cf716483d3c3d6a18f31c51c5dd55be22d4625ed2c962d7b94fd0`.
- **Evidence:** The official project optimizes immediate-mode rendering. The exact jar is client-only, targets Minecraft 1.21/1.21.1 and NeoForge >=21.0.0, and has no required mod dependencies. The release specifically fixes rendering of Iron's Spells 'n Spellbooks cooldowns and Cosmetica screens. License is LGPL-3.0-or-later; official source is RaphiMC/ImmediatelyFast.
- **Disposition:** **Recommend as a low-risk client performance trial.** It is relevant to Create/Aeronautics HUD and GUI rendering, but it changes broad rendering paths and should be tested alongside Sodium, Iris, Flywheel, and client overlays.
- **Recommendation:** **Benchmark GUI, item/entity/particle rendering, Create displays, Aeronautics camera views, Iris shaders, and resource reloads before enabling it in the client profile.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/5ZwdcRci), [release](https://api.modrinth.com/v2/version/EJzmEPZV), [source](https://github.com/RaphiMC/ImmediatelyFast).

### Colorwheel

- **Exact artifact:** Modrinth project `BzHgFoGz`, release `lV874ox8`, version `1.3.2+mc1.21.1`, file `colorwheel-neoforge-1.3.2+mc1.21.1.jar`; SHA-512 `235137566db5f245b27f6db73153d1dac3f40286dc353e2dc7541c5c080ba08e6bb2b94cf0f71248e5b7c182efb84366a23d55e4dc7af90c076473dce60a005f`.
- **Evidence:** The official README says Colorwheel supplies an Iris-compatible Flywheel backend and an optional indirect backend intended to improve FPS in large Create scenes. The jar is client-only, requires Iris >=1.8.0, optionally integrates with Sable, Vanillin, and Colorwheel Patcher, and is incompatible with Iris Flywheel Compat (`irisflw`) because of mixin conflicts. Release 1.3.2 fixes a buffer overflow; 1.3.1 fixed a server crash and Create: Connected interaction. License is LGPLv3, but shaderpack patches have separate terms and the project notes AGPL-licensed glsl-transformer implications.
- **Disposition:** **Recommend as a client-only shader experiment, not a default baseline addition.** It is high-value for Create-heavy visuals, but compatibility depends on Iris version, shaderpack support, and avoiding Iris Flywheel Compat.
- **Recommendation:** **Test with the exact Iris/Create/Flywheel stack, Create: Connected, Aeronautics moving sub-levels, and representative shaderpacks; explicitly exclude `irisflw` if promoted.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/BzHgFoGz), [release](https://api.modrinth.com/v2/version/lV874ox8), [official source/README](https://github.com/djefrey/Colorwheel), [documentation](https://djefrey.github.io/colorwheel/).

### Not Enough Recipe Book (NERB)

- **Exact artifact:** Modrinth project `bQh7xzFq`, release `JxnUIrYz`, version `0.6.2+1.21.1`, file `nerb-neoforge-0.6.2+1.21.1.jar`; SHA-512 `5a743ecb42bce83e473f85b8765c832e79fb77999f167b651f649cdff8b7849c39647b95cdfcd829ac320c6cf41cfa6fcfc73bbf1a4818280c281b880f5a6f8c`.
- **Evidence:** The project removes the vanilla recipe book rather than merely hiding its button, reducing player recipe-book data. The jar requires Minecraft 1.21.1, NeoForge >=21.1.219, and ShatterLib/OctoLib (`octolib` >=0.6.2) on both sides. The pack must audit and pin that required library separately. The artifact says All Rights Reserved; the project source is now under Octo-Studios/nerb, but no permissive redistribution license was verified.
- **Disposition:** **Hold pending redistribution permission and OctoLib dependency review.** The data-size/UX benefit is plausible for a large pack, but removing the vanilla recipe book is a deliberate UI behavior change and may interact with EMI/JEI/TMRV expectations.
- **Recommendation:** **If permission is obtained, test recipe discovery, `/data get entity`, new-player unlock behavior, EMI/JEI/TMRV navigation, and server/client save compatibility before promotion.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/bQh7xzFq), [release](https://api.modrinth.com/v2/version/JxnUIrYz), [artifact](https://cdn.modrinth.com/data/bQh7xzFq/versions/JxnUIrYz/nerb-neoforge-0.6.2%2B1.21.1.jar), [source](https://github.com/Octo-Studios/nerb).

### EMI Recipe Sharing (EMIRS)

- **Exact artifact:** Modrinth project `hAwuJJg9`, release `1ZPkYzR8`, version `1.21.1-1.0.4`, file `emirecipesharing-neoforge-1.21.1-1.0.4.jar`; SHA-512 `d81134e722a74f09263554fde7e5568806eadefbcce9d5a4dc2db36a8385c5e9a3a7f669341dd141ec148c324b1b73f419699eafaf33cef704480102f893c2c1`.
- **Evidence:** The project adds a chat “Share Recipe” button to EMI. The exact jar requires EMI >=1.1.20+1.21.1, NeoForge >=21.1.200, and Minecraft 1.21.1 on both sides; the pack must already have a compatible EMI build. The release fixes missing share buttons for recipes with null IDs. License is MIT and the official source is starforcraft/EMI-Recipe-Sharing.
- **Disposition:** **Recommend as a small client/server UX experiment after confirming the pack's EMI version.** It adds useful multiplayer logistics/recipe communication with limited gameplay risk, but recipe chat payloads should be tested with Create and addon recipes.
- **Recommendation:** **Test sharing Create, Aeronautics, storage, and worldgen recipes between clients, including null-ID recipes, long recipe outputs, permissions/chat visibility, and dedicated-server compatibility.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/hAwuJJg9), [release](https://api.modrinth.com/v2/version/1ZPkYzR8), [source](https://github.com/starforcraft/EMI-Recipe-Sharing).

### Extra Mod Integrations (ExMI)

- **Exact artifact:** Modrinth project `bpRHnWUb`, release `bxgGyUjY`, version `1.0.3+1.21.1.neoforge`, file `extra-mod-integrations-all-neoforge-1.0.3+1.21.1.jar`; SHA-512 `9267359eefc56bdb1eca2992cba12363f54f974f27ca2031ecb0677ba4c3bcd1d563db94dd569bbdf085a8b890cd7aa681ae6f485859051565b6a2cf50adc4c8`.
- **Evidence:** ExMI is an EMI addon that adds recipe-tree support for multiple mods. The jar requires EMI, NeoForge, and a set of bundled companion modules (`extra_mod_integrations_core`, Actually Additions, Chipped, Farmer's Delight, Iron's Spellbooks, PneumaticCraft, Rechiseled, and Reliquary integrations), all on both sides. The 1.0.3 changelog fixes EMI accidentally being included in ExMI. License is MIT; official source is Kneelawk/extra-mod-integrations.
- **Disposition:** **Hold pending dependency-surface audit.** The artifact is exact and useful for recipe/logistics UX, but the numerous required companion mod IDs make it unsuitable for blind promotion; several may not be present in this pack and may force unwanted content dependencies.
- **Recommendation:** **Resolve whether the “all” jar truly requires every companion module at runtime; if so, prefer a smaller integration set or reject it rather than add unrelated mods solely for recipe support.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/bpRHnWUb), [release](https://api.modrinth.com/v2/version/bxgGyUjY), [source](https://github.com/Kneelawk/extra-mod-integrations).

### Create: Northstar-Aeronautics Compatibility

- **Exact artifact:** Modrinth project `Mit4b2tJ`, release `IJ4dKEhW`, version `2.0.0`, file `create-northstar-aeronautics-bridge-2.0.0.jar`; SHA-512 `07c4e53a3532ce6cc325a47a6f05624dcc77083be2604317c51e5c55f1ed7f2e57c93fc517eb4730e5c2af20b12d947081d12cd5032c3e91c73b96d948ff902a`.
- **Evidence:** The project adds a Dimensional Drive that teleports Aeronautics physics crafts and players between Create: Northstar planets. The jar declares mod id `cnbridge`, but the release metadata and artifact disagree: Modrinth release 2.0.0 declares required Create, Sable, Northstar, and Aeronautics Bundled dependencies, while the jar's embedded metadata reports version 1.0.0 and an issue tracker at `github.com/example/...`. The artifact requires Minecraft 1.21.1 and NeoForge >=21.1.219. License is MIT, but no credible source repository is exposed and the placeholder issue URL weakens provenance.
- **Disposition:** **Hold pending artifact provenance and dependency identity verification.** The feature is highly relevant to Aeronautics/worldgen, but a release/jar mismatch in a cross-dimensional physics addon is a serious integrity and save-corruption risk.
- **Recommendation:** **Do not promote until the author publishes a matching source/release, verifies Northstar and Aeronautics Bundled versions, and demonstrates safe cross-dimension ship/player transfer on a disposable world.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/Mit4b2tJ), [release](https://api.modrinth.com/v2/version/IJ4dKEhW), [artifact](https://cdn.modrinth.com/data/Mit4b2tJ/versions/IJ4dKEhW/create-northstar-aeronautics-bridge-2.0.0.jar).

### Create: Deep Seas – Lava Fix

- **Exact artifact:** Modrinth project `NgqP2RZb`, release `9LUKMhCi`, version `1.0.1`, file `submarinefix-1.0.1.jar`; SHA-512 `e16494197df88afd076f73ea75ad055167e15ec7c3433aa3a137df34a3c4bb611f1eb956a37ef2fe3378caa6312eae37e8104335d0e9a4621657a946602c91c0a`.
- **Evidence:** The official description says it fixes fire/lava damage and the fire overlay for players inside sealed Create: Deep Seas submarines submerged in lava. The jar targets Minecraft 1.21.1 and NeoForge >=21.1.0 on both sides; Create: Deep Seas (`create_submarine` >=2.0) is optional and the fix safely does nothing without it. It uses a mixin and explicitly notes that some Deep Seas issues cannot be fixed without changing the base mod. License is MIT; official source is Diyksfol/create-deep-seas-lava-fix.
- **Disposition:** **Recommend as a narrowly scoped runtime-gated fix.** The pack already treats Create: Deep Seas as an experimental candidate, so this is a logical safety/UX complement rather than a new gameplay system. Validate that the mixin does not suppress legitimate fire/lava damage outside sealed submarine compartments.
- **Recommendation:** **Test sealed and breached submarines, lava entry/exit, fire overlay, climbing out, multiplayer damage events, and behavior when Deep Seas is absent before promotion.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/NgqP2RZb), [release](https://api.modrinth.com/v2/version/9LUKMhCi), [source/README](https://github.com/Diyksfol/create-deep-seas-lava-fix).

### Batch conclusion

**The best immediate client-performance opportunities are ImmediatelyFast and Flerovium, while Colorwheel is the higher-value but higher-risk Create/Iris option. EMI Recipe Sharing is the cleanest UX addition. Create: Deep Seas – Lava Fix is the most narrowly scoped gameplay-safety candidate. Tournament and Northstar compatibility should remain isolated experiments until their physics and artifact provenance are proven.**

<a id="candidate-audit-batch-13"></a>

## Candidate audit batch 13

Date: 2026-11-16  
Scope: the next ten inventory candidates after batch 12, reviewed individually in inventory order. Sources were limited to Modrinth project/version APIs, Modrinth artifact metadata, official repositories/READMEs/issues, and license files or embedded metadata. No pack contents were changed.

### Disposition summary

- **Runtime-gated recommendation:** Create: Blueprinted; Create: Coasters Simulated; Coasters: Engineered (only as a paired disposable experiment); Create: Bits 'n' Tracks Community Edition.
- **Hold:** Hot's Aerostuff; Create Aeronautics: Delivery Required; Aeronautics Camera Sync; Create: Aeroworks; Create Aeronautics x Curios API Compat.
- **Hold from baseline pending reproduction:** Create: Aero Cables. A prior note reports invalid recipes and unknown registry references, but the cited batch 12 audit contains no Aero Cables test evidence and no supporting log is retained here.

### 1. Hot's Aerostuff (`hots-aerostuff`)

- **Exact 1.21.1 NeoForge artifact:** Modrinth project `UFCtLrRv`, version `p1qiZ6zk` / `1.1.7`, `hotstuff-1.1.7.jar`; SHA-512 `9bfaa27a2640a6d183470ce61b8cb931302fc4da3e928d81a71eab1752b69eb5e4803f2c9477b96013602d44a195d359f646c310b4692eb0badfda371933856d`.
- **Evidence:** Modrinth identifies the project as an Aeronautics addon and marks it **All Rights Reserved**; there is no source or issue URL in the project metadata. The release targets Minecraft 1.21.1/NeoForge and requires Create Aeronautics (`oWaK0Q19`). Embedded metadata also says All Rights Reserved and declares Create/Sable.
- **Fit/dependencies:** The levitite, sails, torsion spring, and link-casing additions fit Aeronautics, but the absence of source and redistribution permission prevents pack adoption. Dependency identity is not fully represented by the newest release metadata.
- **Disposition:** **Hold.**
- **Recommendation:** Do not distribute or add to the baseline unless the author publishes a matching source/license permission and the exact Create/Sable dependency matrix is verified.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/UFCtLrRv), [version API](https://api.modrinth.com/v2/version/p1qiZ6zk), [artifact](https://cdn.modrinth.com/data/UFCtLrRv/versions/p1qiZ6zk/hotstuff-1.1.7.jar).

### 2. Create: Blueprinted (`create-blueprinted`)

- **Exact artifact:** Project `nJM6buSc`, version `NYw719l6` / `2.2.6+mc1.21.1-neoforge`, `create_blueprinted-2.2.6.jar`; SHA-512 `58d7987f3036d9cf1929b44766374a8dd72f59ff6f1093b9c98c5ccdc36b6acda62d3f0aa80caca029f90da88c05b6623f6a41e217376cdbfeb40aeb688764af`.
- **Evidence:** MIT project with official source `salem-5/Create-Blueprinted`. The README documents high-resolution schematic-to-PNG export, orientation, fluids, background processing, and an embedded MIT Create: Schematic Preview dependency. The version targets 1.21.1 NeoForge and requires Create; Modrinth marks the preview dependency embedded.
- **Fit/dependencies:** Strong pack fit for documenting and sharing Aeronautics/Create builds; it is primarily client/UI/export functionality and does not add worldgen or server load. Export/share commands write schematic images, so multiplayer permissions and disk behavior still need testing.
- **Disposition:** **Recommend runtime-gated client/server experiment.**
- **Recommendation:** Test schematic rendering for large moving-vehicle builds, 8192px limits, fluids, resource reloads, dedicated-server join, and output-directory permissions before promotion.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/nJM6buSc), [version API](https://api.modrinth.com/v2/version/NYw719l6), [official README](https://github.com/salem-5/Create-Blueprinted), [artifact](https://cdn.modrinth.com/data/nJM6buSc/versions/NYw719l6/create_blueprinted-2.2.6.jar).

### 3. Create Aeronautics: Delivery Required (`create-aeronautics-delivery-required`)

- **Exact artifact:** Project `hSTW3jx7`, version `NOeDEseI` / `1.0.2`, `createdeliveryrequired-1.0.2.jar`; SHA-512 `2a19b78b3f6f12d3e7f60892eefaf853af75e51b68e08f6d3d3067e46ef46e252a975f0e37e55e1834727e17ba1da0f515b397561cbfef8a4c6cfa57bd0c4963`.
- **Evidence:** Modrinth describes contract delivery using Aeronautics contraptions. The project and embedded metadata say **All Rights Reserved**, with no official source repository. The newest release declares no dependencies despite the feature description and older release metadata naming Numismatics, LDLib, KubeJS, Ponder for KubeJS, Create Aeronautics, and other integrations.
- **Fit/dependencies:** The contract/currency loop is relevant, but the dependency declaration change and closed artifact make exact reproducibility and compatibility uncertain. It also introduces economy/progression and moving-contraption interaction that require gameplay testing.
- **Disposition:** **Hold.**
- **Recommendation:** Do not baseline. Revisit only after source/license clearance and a version-matched dependency manifest; then test contract persistence, currency balance, failed deliveries, chunk unload, and multiplayer permissions.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/hSTW3jx7), [version API](https://api.modrinth.com/v2/version/NOeDEseI), [artifact](https://cdn.modrinth.com/data/hSTW3jx7/versions/NOeDEseI/createdeliveryrequired-1.0.2.jar).

### 4. Aeronautics Camera Sync (`aeronautics-camera-sync`)

- **Exact artifact:** Project `ZGxtWu73`, version `UbgVQ0qd` / `1.4.0`, `aero_cam_sync-1.4.0.jar`; SHA-512 `0af37dcf2d90c262858d07861243c0800a2aa72254a18eacf093de9a07cdaa5a51f9cfd9ca5f32a7efccf9a0936cfcda0ee9fbbb252b00377db21a3af6dffb4b`.
- **Evidence:** Official source README says it rotates the camera with Sable structures, supports client-only visual tilt or synchronized client/server aiming, and provides item blacklists and compatibility diagnostics. Modrinth project license is CC-BY-ND-4.0; embedded jar metadata says MIT, a material license conflict. The release requires Sable and optionally Create Aeronautics; project source is `playsi/Aeronautics-Camera-Sync`.
- **Fit/dependencies:** Excellent Aeronautics UX fit, but synchronized look/throw/ray behavior is a high-impact interaction surface. The license mismatch must be resolved before redistribution.
- **Disposition:** **Hold pending license reconciliation and runtime test.**
- **Recommendation:** Confirm the governing license with the author; then test flight banking, potato cannon/buckets/projectiles, Create goggles, client-only/server-client modes, blacklists, and mixed-client multiplayer.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/ZGxtWu73), [version API](https://api.modrinth.com/v2/version/UbgVQ0qd), [official README](https://github.com/playsi/Aeronautics-Camera-Sync/blob/master/README.md), [artifact](https://cdn.modrinth.com/data/ZGxtWu73/versions/UbgVQ0qd/aero_cam_sync-1.4.0.jar).

### 5. Create: Coasters Simulated (`create-coasters-simulated`)

- **Exact artifact:** Project `W1ZUfWdr`, version `PGhQoSBq` / `0.1.5`, `simulatedcoasters-0.1.5.jar`; SHA-512 `1fd31aaac63755e7cdf76de1498e9c0e38973977e66aaf49e380774ec30a1b09834f1c44e3e9ccc965403d440e4cafc46bce42f83307979bf790b6689d3cfb1f`.
- **Evidence:** Modrinth marks it MIT and targets Minecraft 1.21.1 NeoForge. The project README describes loops, inversions, jumps, chain lifts, and simulated coaster physics. The exact release requires Create and Sable; no source URL is exposed in project metadata.
- **Fit/dependencies:** Strong optional Create/Aeronautics entertainment fit, but physics entities/rails and Sable moving structures are a new runtime subsystem with likely chunk, collision, and synchronization cost.
- **Disposition:** **Recommend only as a disposable runtime-gated experiment; not baseline-ready.**
- **Recommendation:** Test coaster save/load, loops/jumps, chunk borders/unload, collisions, passengers, contraption interaction, and dedicated-server performance before pairing with Coasters: Engineered.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/W1ZUfWdr), [version API](https://api.modrinth.com/v2/version/PGhQoSBq), [project README](https://modrinth.com/mod/create-coasters-simulated), [artifact](https://cdn.modrinth.com/data/W1ZUfWdr/versions/PGhQoSBq/simulatedcoasters-0.1.5.jar).

### 6. Coasters: Engineered (`coasters-engineered`)

- **Exact artifact:** Project `guKf87OB`, version `pzBMM4ER` / `1.1.1`, `coastersengineered-1.21.1-1.1.1.jar`; SHA-512 `437633b806a579fbceec72894ebaacd151b77da0f6b951a957316171c199f67310bc270c4b0206566a4cb4ed7fd2968704d4f3c63922ae6ff5ea095978e64a80`.
- **Evidence:** Modrinth marks it MIT and identifies it as a NeoForge 1.21.1 addon for Coasters Simulated. Its project description/README names linear motors, controller, observer, and splashdown scoop. The exact release requires Coasters Simulated and Create; no source URL is exposed.
- **Fit/dependencies:** Useful only with the parent coaster system; linear motors add force/braking behavior and therefore multiply the physics/runtime risk.
- **Disposition:** **Recommend only as a paired disposable experiment with Coasters Simulated.**
- **Recommendation:** Do not add independently. Test motor acceleration/braking, control permissions, redstone behavior, derailment/collision, chunk unload, and server tick cost after the parent mod is stable.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/guKf87OB), [version API](https://api.modrinth.com/v2/version/pzBMM4ER), [project page](https://modrinth.com/mod/coasters-engineered), [artifact](https://cdn.modrinth.com/data/guKf87OB/versions/pzBMM4ER/coastersengineered-1.21.1-1.1.1.jar).

### 7. Create: Aeroworks (`create-aeroworks`)

- **Exact artifact:** Project `P26k79kP`, version `6kk7ruR3` / `1.5.0+mc1.21.1`, `aeroworks-1.5.0.jar`; SHA-512 `d79435aaf9c8d8697d1cb5a95b2189ab00ac1387dcbcdc0fbd701a25a22678eba2107e55b8da47bf0089282280ee2b3ff36418d9d7bda744b210d5fa5f4ca697`.
- **Evidence:** Modrinth describes gyroscope and joystick blocks for Create Aeronautics. The release targets 1.21.1 NeoForge and requires Sable and Create Aeronautics. Embedded metadata says `MIT (code), All Rights Reserved (assets)`; the project points to a separate Aeroworks license repository but exposes no source URL.
- **Fit/dependencies:** Directly relevant to steering/flight controls, but the asset restriction blocks normal pack redistribution and the control blocks need physics/multiplayer validation.
- **Disposition:** **Hold.**
- **Recommendation:** Obtain explicit asset redistribution terms and a source/release mapping first; only then test joystick/gyroscope authority, orientation limits, redstone/input behavior, and ship save/load.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/P26k79kP), [version API](https://api.modrinth.com/v2/version/6kk7ruR3), [project README](https://modrinth.com/mod/create-aeroworks), [license reference](https://github.com/aeroworks-hangar/aeroworks-license/blob/main/LICENSE.md), [artifact](https://cdn.modrinth.com/data/P26k79kP/versions/6kk7ruR3/aeroworks-1.5.0.jar).

### 8. Create Aeronautics x Curios API Compat (`create-aeronautics-x-curios-api-compat`)

- **Exact artifact:** Project `XdeUdp2p`, version `mFcxlsvt` / `2.0`, file `createaeronauticscurios-neoforge-1.21.1-2.2.jar`; SHA-512 `b1ef38a5e9492f7b9295d8d2c4535e74e058d6c4b96fbfc8a5d8f37039f39a220e5ec162754b90ec8f2245a82c6b3ec726e6e706e0f11149ffd620ba69861f98`.
- **Evidence:** Modrinth marks the project and embedded metadata All Rights Reserved. It requires Curios, Create, and Create Aeronautics. The project source URL is `titammodswa/aeronautics-curios`, but the release version (`2.0`) conflicts with the jar filename (`2.2`), weakening artifact provenance. The README says it adds Curios slots for Aviator Goggles and Linked Typewriter.
- **Fit/dependencies:** The slot integration is useful for Aeronautics ergonomics, but the license restriction and release/filename mismatch are unacceptable for a reproducible baseline.
- **Disposition:** **Hold pending provenance and redistribution clearance.**
- **Recommendation:** Require a matching tagged source release, exact version metadata, and explicit permission; then test Curios slot behavior, keybinds, linked redstone, goggles, death/respawn, and client/server mismatch.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/XdeUdp2p), [version API](https://api.modrinth.com/v2/version/mFcxlsvt), [official source](https://github.com/titammodswa/aeronautics-curios), [artifact](https://cdn.modrinth.com/data/XdeUdp2p/versions/mFcxlsvt/createaeronauticscurios-neoforge-1.21.1-2.2.jar).

### 9. Create: Bits 'n' Tracks Community Edition (`bits-n-tracks-ce`)

- **Exact artifact:** Project `g9koB07q`, version `u76G5vP1` / `3.0.3`, `bits_n_tracks-3.0.3.jar`; SHA-512 `a0c67782bb86dafb5b49485383687b4aed9c535f801ab4ee39a0a16edb5d81a6ecb76dc01017121d2597528dd53926d0fce229674260a0e12c5ae044c1e92432`.
- **Evidence:** Official README/source (`Atmerek/bits-n-tracks-ce`) states Minecraft 1.21.1 with NeoForge >=21.1.228, Create >=6.0.10, Sable 2.0.x, Create: Bits 'n' Bobs >=2.3.5, and Create Aeronautics >=1.3.1. It documents flanged cogwheels, belts/treads, suspension, routing, and terrain grip. Modrinth and embedded metadata identify GPL-3.0-only; a sources jar is supplied.
- **Fit/dependencies:** Excellent Aeronautics/Sable vehicle fit and unusually strong primary-source evidence, but it adds collision-heavy tracked vehicles and a broad dependency chain including Bits 'n' Bobs. GPL distribution obligations must be respected.
- **Disposition:** **Recommend runtime-gated experiment, not immediate baseline promotion.**
- **Recommendation:** Pin the exact dependency set, then test track assembly, suspension, terrain grip, wide wheels, brakes, chunk unload/save, collision with players/contraptions, and server tick cost. Preserve GPL notices/source availability if distributed.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/g9koB07q), [version API](https://api.modrinth.com/v2/version/u76G5vP1), [official README/source](https://github.com/Atmerek/bits-n-tracks-ce), [license](https://github.com/Atmerek/bits-n-tracks-ce/blob/main/LICENSE), [artifact](https://cdn.modrinth.com/data/g9koB07q/versions/u76G5vP1/bits_n_tracks-3.0.3.jar).

### 10. Create: Aero Cables (`create-aero-cables`)

- **Exact artifact:** Project `AHTfty0S`, version `Wn81ihHo` / `1.21-0.4.0`, `aerocables-0.4.0.jar`; SHA-512 `3c4fc5ef77ca99c34b97a9249b4e5def572d9d9314c75b9a4105950486900582c2f2e1919f829e13de6231b5a8f2d885f6425de61aa93c892c9212addb2c2310`.
- **Evidence:** MIT project with official source `tom5454/AeroCables`. README describes FE, Applied Energistics, Refined Storage, and CC:Tweaked cables wrapped around ropes. The exact release targets 1.21.1 NeoForge and requires Create Aeronautics and Create, with optional integration dependencies.
- **Fit/dependencies:** Conceptually strong logistics fit and a cleaner license/source story than many candidates. A prior runtime note reports invalid recipes and unknown `aerocables:ae_cable` / `aerocables:rs_cable` registry references, but its cited batch 12 audit has no Aero Cables result and no supporting log is retained in the reviewed evidence. Treat the failure as unverified.
- **Disposition:** **Hold from the current baseline pending reproduction.**
- **Recommendation:** Reproduce the reported errors with the exact artifact in an isolated server, retain the full log, and verify current upstream status. If the errors are confirmed, require a fixed/new verified artifact, a clean dedicated-server boot, and cable transfer tests before reconsideration.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/AHTfty0S), [version API](https://api.modrinth.com/v2/version/Wn81ihHo), [official README/source](https://github.com/tom5454/AeroCables), [issues](https://github.com/tom5454/AeroCables/issues), [artifact](https://cdn.modrinth.com/data/AHTfty0S/versions/Wn81ihHo/aerocables-0.4.0.jar).

### Batch conclusion

The strongest candidates are Blueprinted (low-risk schematic UX) and Bits 'n' Tracks CE (excellent source/dependency evidence with substantial physics risk). Coasters and its Engineered companion are worthwhile only in a disposable paired experiment. The remaining candidates are held for licensing/provenance or dependency clarity. Aero Cables remains out of the baseline until its reported runtime failure is reproduced and documented. No pack contents were modified.

<a id="candidate-audit-batch-14"></a>

## Candidate audit batch 14

Date: 2026-11-17
Scope: first 20 pending labels in ledger order (CSV data rows 47–74; rows already audited or with other statuses were skipped). Official CurseForge project/file pages and linked official source/project pages were consulted. No mod was installed and no game was run. No player wiki was created.

### Evidence limits

CurseForge's official pages establish the selected file name, Minecraft version, loader, project license field where displayed, and author-provided descriptions. Those pages do not consistently expose file hashes or machine-readable required dependency versions. A project page/source link is not proof that a particular binary was built from that source. Unless a file page exposes a Curse Maven file ID, no artifact hash is claimed here. All runtime, client/server join, save behavior, balance, and performance remain unverified. “Retain” means worth a gated candidate experiment, not pack approval.

### Decisions

| CSV row | Candidate / category | Exact artifact and declared deps / sides | Overlap and license evidence | Decision; runtime state |
|---:|---|---|---|---|
| 47 | Create: Simulated Missiles / Create, Aeronautics combat | CurseForge file `cbcaeronauticsmissiles-0.2.0.jar`, MC 1.21.1 NeoForge (project 1654531; Aug 27 2026). The file page confirms platform, not full required dependency versions. | Guided missile parts and targeting add direct overlap with Aeronautics combat/weapon candidates; high physics, projectile, explosion, and multiplayer risk. License not exposed in inspected official page. | **Defer** pending exact dependency, license, and artifact/source audit; runtime unverified. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-simulated-missiles-create-aeronautics/files/all). |
| 48 | Absolute Kinematics / general content | Exact project and supported file could not be verified from the official listing in this pass. | Purpose, dependencies, side, overlap, and license unverified. | **Defer**; no safe inclusion recommendation without artifact identity. Runtime unverified. [Candidate page](https://www.curseforge.com/minecraft/mc-mods/absolute-kinematics). |
| 50 | Create: AeroWarptics / Aeronautics flight | `aerowarptics-1.3.0.jar`, CurseForge file 8787426, MC 1.21.1 NeoForge; client and server. Required dependency versions not published in inspected file metadata. | Warps airships, overlapping teleport/transport and ship tooling; official page says All Rights Reserved. | **Reject** from distributable pack absent explicit permission. Runtime unverified. [Official file](https://www.curseforge.com/minecraft/mc-mods/create-aerowarptics/files/8787426). |
| 51 | Create: Towed / Create addon | `Create Towed v1.2.0`, MC 1.21.1 NeoForge; client and server. Project declares Sable and Create Aeronautics required on both sides and Create required transitively. | Adds rope physics tethering entities to simulated ships; distinct but adjacent to Aeronautics rope/connector features. MIT. Author calls it early development and says alpha is not intended for regular gameplay. | **Retain** for disposable runtime trial only; early-development warning makes it unsuitable for baseline. Test entity persistence, chunk unload, rope removal, and multiplayer. Runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-towed). |
| 52 | Create Cosmonautics / Create addon, space exploration | `cosmonautics-26.08.307.jar`, file 8612744, MC 1.21.1 NeoForge, Beta, 21.5 MB. Project states Create Aeronautics is required; exact full dependency matrix not exposed in file page. | Adds rockets, asteroids, orbit, Moon, and Lua-programmable Sputnik; substantial new progression/dimension overlap with exploration content. GPL-3.0. | **Defer** pending dependency/source-to-binary verification and dimension/progression design review; runtime unverified. [Official file](https://www.curseforge.com/minecraft/mc-mods/create-cosmonautics/files/8612744), [project](https://www.curseforge.com/minecraft/mc-mods/create-cosmonautics). |
| 53 | Aeronautics: Interstellar Expansion / Aeronautics flight | `AeroIE-1.0.1.jar`, MC 1.21.1 NeoForge, client and server (Aug 7 2026). Full dependency list not shown in inspected official page. | Project describes control systems, weapons, turrets; direct overlap with other flight-combat candidates. GPL-3.0. | **Defer** until source and required Aeronautics/Sable/Create versions are verified; runtime unverified. [Official project/license](https://www.curseforge.com/minecraft/mc-mods/aeronautics-interstellar-expansion). |
| 57 | Create: Odometer / Create addon | `Create: Odometer 1.1.1`, MC 1.21.1 NeoForge, client and server. Requires Create, Create Aeronautics, and Sable. | Server-side per-ship mileage tracking and gauges; narrow, nonduplicative telemetry feature. Official license field is All Rights Reserved. | **Reject** absent redistribution permission. Runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-odometer). |
| 58 | Create: Gunsmithing (CGS) / Create addon | `create-gunsmithing-1.21.1-1.4.9.jar`, MC 1.21.1 NeoForge (July 24 2026). Dependencies were not enumerated in the inspected official project page. | Adds animated steampunk firearms; overlaps combat progression and candidate Aeronautics weapon mods. License field/source terms not established by inspected page. | **Defer** pending license, dependencies, and exact artifact/source review; runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/cgs). |
| 59 | Create: Gunsmithing Aeronautics Combat / Aeronautics combat | `cgs-aeronautics-compat-1.1.0.jar`, file 9410969, MC 1.21.1 NeoForge, 56.2 KB (Nov 2 2026). Required base-mod versions not surfaced. | Adds interaction between CGS and Sable/Aeronautics; depends conceptually on row 58, so pair is a multi-mod combat subsystem. License not displayed on inspected file page. | **Defer** with row 58 until exact dependency matrix and license are verified; runtime unverified. [Official file](https://www.curseforge.com/minecraft/mc-mods/create-gunsmithing-aeronautics-combat/files/9410969). |
| 60 | Create: Gunsmithing & Aeronautics Compat / Aeronautics compatibility | CurseForge project page confirms compatibility patch purpose; exact supported artifact/version and dependency metadata were not independently verified in this pass. | Specifically patches projectile hits, explosions, and blast impulses on Aeronautics shells; overlaps row 59's stated interaction area. License and side not established. | **Defer** pending exact file and whether it duplicates row 59; runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-gunsmithing-aero-compat). |
| 61 | Create Aeronautics: Ship Front Decorations / Aeronautics decor | `CA_Ship_Front_Decorations_1.21.1(v.1.2).jar`, MC 1.21.1 NeoForge, client and server, 261.7 KB. | Figureheads are cosmetic and overlap only other ship-decoration content. All Rights Reserved. | **Reject** absent explicit redistribution permission. Runtime unverified. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-ship-front-decorations/files/all). |
| 62 | Create: The Air War / Create addon, combat | CurseForge lists release 5.00, MC 1.21.1 NeoForge (Sep 28 2026); client and server. The audited label's 5.00 matches. Dependency details not established in file metadata. | Aerial weapons/war content overlaps Aeronautics combat candidates and raises destructive multiplayer balance concerns. MIT. | **Defer** pending exact dependency/source review and combat policy; runtime unverified. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-the-air-war/files/all). |
| 63 | VS / Sable Hose Connectors / Aeronautics utility | Exact 1.21.1 file listed as `VS-Sable-HoseConnectors-0.2.2-1.21.1.jar`, MC 1.21.1 NeoForge (Oct 12 2026); the audited version 0.2.2 matches. | Hose/electric connector utility may overlap Create Aeronautics Logistics/ship connectors. The retrieved official file page confirms a distinct 1.20.1 variant and changelog; exact 1.21.1 dependency list/license not surfaced. | **Defer** pending 1.21.1 dependency and license verification, plus connector overlap review; runtime unverified. [Official files](https://www.curseforge.com/minecraft/mc-mods/vs-hose-connectors/files/all). |
| 66 | Simulated Gauges / Create addon | Ledger pin 1.1.0; official project identifies a Deployer-based Create: Simulated gauge addon, but exact 1.21.1 file and full dependencies were not verified. | Gauges add ship/contraption telemetry adjacent to Create: Odometer. License terms not established in this pass. | **Defer** until exact supported file, source, and license are verified; runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/simulated-gauges). |
| 67 | Create: Creative Assembly / Create addon | Latest official file label “cca major update,” MC 1.21.1 NeoForge (Aug 26 2026); file page does not show a semantic version. | Adds endgame mechanical-crafting recipes for creative-only Create/addon items; recipe overlap with pack progression and potential creative-item gating. All Rights Reserved. | **Reject** absent redistribution permission. Runtime unverified. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-creative-assembly/files/all). |
| 68 | Create Aeronautics Discovery / Aeronautics exploration | Ledger pin 2.2.0, but official files list at least 2.1.3 for MC 1.21.1 NeoForge; the ledger's exact 2.2.0 was not confirmed as an available file. | Adds world-generated structures to Aeronautics; overlaps existing structure/worldgen additions and would need density/loot review. License and dependencies not verified. | **Defer** until exact 2.2.0 artifact (or corrected pin), license, and dependency metadata are verified; runtime unverified. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-discovery/files/all). |
| 69 | Create: Hostile Skies / Create addon, exploration/combat | `hostile_skies-0.2.6.jar`, MC 1.21.1 NeoForge, Beta (Sep 23 2026); requires Create, Sable, and Aeronautics. | Adds autonomous pillager airship raids, loot, capture, and progression; overlaps structures/raids and creates substantial entity, combat, and balance risk. Custom License; exact terms need review. Requires simulation distance 10 per author. | **Defer** pending license terms and focused raid/ship/multiplayer/performance tests; runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-hostile-skies). |
| 71 | Create: Cyber Goggles / client QoL | Ledger exact artifact: CurseForge file 7014987, version 1.21.1-8.8.0-neoforge; current official project page lists 8.7.0 for MC 1.21.1/Create 6.0.10 (Oct 26 2026), so the ledger pin is not confirmed current/supported. Project says client only; MIT. | Modular Create assistance, client UI/rendering; potential overlap with Create goggles and tooltip/UI mods; version compatibility is an active concern. | **Defer** until file 7014987 and Create compatibility are confirmed against the current pack pin. Runtime unverified. Official [project](https://www.curseforge.com/minecraft/mc-mods/create-cyber-goggles), [DeepWiki](https://deepwiki.com/ForgeStove/CreateCyberGoggles), and [source](https://github.com/ForgeStove/CreateCyberGoggles). |
| 72 | Schematicians Goggles / client QoL | Ledger pin 0.10.0, but exact official 1.21.1 NeoForge artifact, dependencies, side, and license not verified. | Goggles/schematic assistance may overlap Create: Cyber Goggles and schematic tooling. | **Defer** pending exact artifact/source/license review; runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/schematicians-goggles). |
| 74 | Create Offroad: Narrow Roads / Create addon | `offroadstepup-0.5.jar`, MC 1.21.1 NeoForge; server-side; MIT. The filename/version differs from ledger's blank version. Explicit required dependencies were not stated on inspected page. | Adds compact wheel mounts for smaller cars; overlaps Aeronautics Offroad vehicle construction but appears focused on wheel footprint. | **Retain** as a runtime-gated server-side experiment after verifying dependencies. Test assembly, wheel collisions, persistence, and client rendering; runtime unverified. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-offroad-narrow-roads). |

### Captured official links for later catalog use

These are project/file/source references, not a player wiki. The [Cyber Goggles DeepWiki](https://deepwiki.com/ForgeStove/CreateCyberGoggles) was captured as a reference link; it is derived documentation, so primary project/source pages remain authoritative. Relevant official project/file pages are linked inline above. Create: Towed's page documents its dependency table and configuration; Create Aeronautics' primary page documents Sable/Create dependencies and its known Iris visual issue. The pack owner should revisit source-to-binary correspondence, exact hashes, and redistribution permission before any release decision.

<a id="candidate-audit-batch-15"></a>

## Candidate audit batch 15

Date: 2026-11-17  
Scope: next 15 pending entries in ledger order: CSV rows 77, 79, 86, 87, 94, 102, 105, 107, 109, 110–115. Batch 14 was read first. Primary evidence is from official CurseForge project/file pages and official source repositories where those pages link them. Exact hashes are recorded only where an artifact source exposed one; CurseForge's page metadata commonly exposes filename/file ID but not a digest. No mods were installed and no game was run. Runtime, save/world behavior, multiplayer, balance, and performance are unverified for every candidate.

### Decisions

| CSV row | Candidate | Artifact, declared dependencies, side | Overlap and license/source evidence | Decision and runtime limits |
|---:|---|---|---|---|
| 77 | Aeronautics: Simulated Copycats | `sim_copycats-1.3.2.jar`, MC 1.21.1 NeoForge. Official description says requires Create and Create Aeronautics; side not stated. | Changes copycat mass, friction, stickiness, buoyancy, and fragility; direct overlap with aircraft construction and flight balance. Official project links [multyfora/sim-copycats](https://github.com/multyfora/sim-copycats); license field not established in inspected official listing. | **Defer** pending exact artifact hash/source license and Sable/Create version matrix. Runtime unverified; test mass/flight, collision, block breakage, and multiplayer sync. [Official project/files](https://www.curseforge.com/minecraft/mc-mods/aeronautics-simulated-copycats). |
| 79 | Create: Linear Bearing | `linearbearing-1.2.6.jar`, MC 1.21.1 NeoForge, 144.9 KB; CurseForge project 1556708. Requires Create, Create Aeronautics, and Sable. Side not declared. | Physics slider/bearing and free-moving carriage; substantial overlap with ship/sublevel physics and possible overlap with existing Create bearings. Apache-2.0. Page says axis locking and safe disassembly are planned, signaling incomplete behavior. | **Defer** from baseline until source/hash and safer axis/disassembly behavior are verified. Runtime unverified; test runaway carriage, collisions, persistence, unload, and disassembly. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-linear-bearing/files/all). |
| 86 | Climbable Ropes for Create Aeronautics | `[2.1.3] Climbable Ropes`, MC 1.21.1 NeoForge, 243.1 KB; release Aug 30 2026. Side client and server; official page does not expose required dependency versions. | Empty-hand rope climbing and Plunger Launcher interaction overlap with existing throwable-rope/connector traversal. MIT. | **Retain as runtime-gated candidate** (not approval); confirm exact Aeronautics/Sable dependency matrix. Test rope climbing, detach/fall, Plunger Launcher, controls, and mixed-client multiplayer. Runtime unverified. [Official file list](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-climbable-ropes/files/all). |
| 87 | Create Aeronautics: Dyeable Components | `dyeable-components-1.0.4+mc1.21.1.jar`, MC 1.21.1 NeoForge, 240.8 KB; client and server. Exact required dependency versions not exposed. | Cosmetic coloring of Aeronautics components; low functional overlap, with possible additional compatibility content (Dragon Plus color compat). MIT. A third-party 1.21.1 pack reports removing a dyeable-components compatibility jar due to errors; that is not evidence this base mod fails. | **Defer** pending exact dependency/source hash and compatibility check against current Aeronautics. Runtime unverified; specifically test current-version compatibility, colors across assembly/disassembly, and resource reload. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-dyeable-components/files/all). |
| 94 | Create Aeronautics: Ship Manager | `shipmanager-1.1.jar`, MC 1.21.1 NeoForge, client and server; CurseForge project 1579898. Project describes Sable and Aeronautics compatibility; formal dependency version table not exposed. | Adds ship naming, ownership, teleport/home, locate/admin commands, fragment ownership and per-player ship caps. Complements rather than duplicates Aeronautics flight, but overlaps server-management/travel utilities and creates permissions/teleport abuse surface. All Rights Reserved. | **Reject for pack inclusion/distribution absent explicit permission**; preserve as non-distributable research reference. Runtime unverified; ownership/fragment persistence, access control, teleport restrictions, and ship limits have not been tested. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-ship-manager), [license page](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-ship-manager/license). |
| 102 | Create: Manned Cannons, An Ambush Addon | Current file `manned_cannons-0.1.3.jar`, CurseForge file 8862200, MC 1.21.1 NeoForge, 83.9 KB; client and server. Requires AMBUSH, Create Big Cannons, and Create; changelog says support for AMBUSH 1.1.6. | Villagers operate CBC cannons, including on moving Aeronautics vessels, predictive firing and target detection. Strong combat overlap with existing pack's experimental/non-combat goals; high entity/projectile/destruction risk. All Rights Reserved. | **Reject absent permission and an explicit combat-design decision**. Runtime unverified; no firing accuracy, ship target, griefing, villager AI, or tick-cost tests. [Official file](https://www.curseforge.com/minecraft/mc-mods/create-manned-cannons-an-ambush-addon/files/8862200). |
| 105 | Sable Trees: Aeronautics Falling Trees | No exact 1.21.1 artifact independently verified in this pass; official project/file identity remains unresolved. | Claimed falling-tree/ship interaction would overlap world tree physics and moving-ship collision; dependencies, side, license, source, and artifact all unverified. | **Defer**; do not recommend inclusion until official artifact identity and all metadata are confirmed. Runtime entirely unverified. [Candidate project](https://www.curseforge.com/minecraft/mc-mods/sable-trees-aeronautics-falling-trees). |
| 107 | Aeronautical Explorations | `aeronautical_explorations-1.0.3-neoforge-1.21.1.jar`, MC 1.21.1 NeoForge; server side. Declared dependency versions not exposed in inspected listing. | Adds two structures intended to give early-game airship/plane starts; overlaps existing structure/worldgen additions and progression. All Rights Reserved. | **Reject absent explicit permission**; runtime unverified. No structure frequency, loot progression, worldgen compatibility, or fresh-world tests. [Official project](https://www.curseforge.com/minecraft/mc-mods/aeronautical-explorations). |
| 109 | Create Aeronautics: More Envelopes | `create_more_envelopes-4.0.0-neoforge-1.21.1.jar`, CurseForge file 8921190; requires Create Aeronautics; side not stated. | Adds transparent glass envelope blocks. Project declares All Rights Reserved on its license page. Direct namespace/package collision with Joy of Creation is already recorded in pack guidance; preserve rejection of the Envelope pair. | **Reject**: retain the existing Joy of Creation + Envelope pair rejection; no replacement or relaxation. Runtime not tested; collision is the established local pack decision, not a fresh runtime result. [Official file](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-more-envelopes/files/8921190), [dependencies](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-more-envelopes/relations/dependencies), [license](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-more-envelopes/license). |
| 110 | Thaumic Aeronautics | `thaumic_aeronautics-1.21.1-1.0.0.jar`, MC 1.21.1 NeoForge, client/server. Required dependencies: Create Aeronautics and Thaumaturge (official dependency page). | Arcane flight/engineering content directly overlaps Aeronautics and introduces a large magic progression dependency. All Rights Reserved; page calls project a work in progress and says runic shield behavior was rewritten with specific compatibility removed. | **Reject for inclusion/distribution absent permission**. Runtime unverified; verify matching dependency versions and shield, flight, research progression, and ship interactions only if permission changes. [Official project](https://www.curseforge.com/minecraft/mc-mods/thaumic-aeronautics), [dependencies](https://www.curseforge.com/minecraft/mc-mods/thaumic-aeronautics/relations/dependencies). |
| 111 | Thaumaturge | Official 1.21.1 NeoForge project exists; exact current filename/version not independently captured from its file page in this pass. Primary project is by Project8gbDeRam. | Full Thaumcraft-inspired magic progression; distinct from Iron's Spells but major systems/progression overlap and substantial content/UI/research expansion. Exact license, formal dependency matrix, side metadata and artifact hash not established here. | **Defer** pending exact file metadata, license/source and progression overlap review. Runtime unverified; no Thaumaturge progression or compatibility tests. [Official project](https://www.curseforge.com/minecraft/mc-mods/thaumaturge). |
| 112 | Thaumaturge Null Field | Official project confirms a block powered by energy that disables Thaumaturgy within a configurable radius; exact 1.21.1 file not pinned here. | Depends conceptually on Thaumaturge; niche anti-magic utility, overlapping magic balance and server protection. License, side, exact dependency and source not verified. | **Defer** pending exact artifact/dependencies/license and decision to include Thaumaturge itself. Runtime unverified; test energy, radius, persistence and multiplayer only after parent decision. [Official project](https://www.curseforge.com/minecraft/mc-mods/thaumaturge-null-field). |
| 113 | Thaumaturge Caster's Gauntlet | Candidate label appears associated with the official project by Bocha9031; listings surfaced incompatible game-version metadata (1.21.1 candidate inventory vs 26.1.2 search result), so no matching artifact was pinned. | Alternative Thaumaturge casting item; overlaps the base Thaumaturge wand/casting system. Exact license, dependency and side unverified. | **Defer** until an exact 1.21.1 NeoForge file and provenance are confirmed and base Thaumaturge is selected. Runtime unverified. [Official project search result](https://www.curseforge.com/minecraft/search?class=mc-mods&gameVersionTypeId=6&page=1&pageSize=20&search=thaum&sortBy=relevancy). |
| 114 | ThaumTinkerer | Candidate-to-project identity is ambiguous. One official 1.21.1 project, “Thaumaturge Tinkerer: Port of Thaumic Tinkerer,” lists file `thaumaturge-tinkerer-1.9-1.21.1.jar`, requires Thaumaturge, and declares CC BY-NC-SA 3.0; however the candidate URL/label does not establish that this is the intended project. | Adds Thaumic Tinkerer content; substantial magic progression overlap. Project page calls itself an unofficial port. | **Defer** pending identity confirmation and exact ledger-pin mapping; if this is intended, noncommercial/share-alike obligations apply. Runtime unverified. [Official candidate URL](https://www.curseforge.com/minecraft/mc-mods/thaumtinkerer), [possible matching project](https://www.curseforge.com/minecraft/mc-mods/thaumaturge-tinkerer-port-of-thaumic-tinkerer). |
| 115 | Thaumic Bases Unofficial | Official listing found under “Thaumic/Thaumaturge Bases Unofficial,” described as an addon for Thaumcraft 6; current search surfaced a different Thaumaturge port with distinct project identity. Exact 1.21.1 artifact and intended project not established. | Thaumic Bases content can overlap Thaumaturge progression, but title may refer to legacy Thaumcraft 6 addon rather than Thaumaturge. Side, dependencies, license and source unverified. | **Defer** pending intended project/artifact disambiguation; do not infer compatibility from the name or search result. Runtime unverified. [Candidate project](https://www.curseforge.com/minecraft/mc-mods/thaumic-bases-unofficial). |

### Batch conclusion

15 rows received explicit dispositions: 9 defer pending identity/metadata, 1 retain only as a gated candidate, and 5 reject on rights or pack-policy grounds; all runtime behavior remains unverified. In particular Joy of Creation remains retained and the Envelope pair remains rejected. Artifact hashes were not available from the inspected CurseForge pages; exact names/file IDs are recorded where surfaced. Rows 105 and 111–115 have material artifact identity/version/license gaps. No pack content was changed and no workstation action was performed.

<a id="candidate-audit-batch-16"></a>

## Candidate audit batch 16

Date: 2026-11-17  
Scope: next 15 unaudited ledger rows after batch 15: CSV rows 116–127 and 131–133. Rows 128–130 already carried detailed dispositions and were skipped. The audit used official CurseForge/Modrinth project and file records and official linked repositories where available. CurseForge listings generally expose filenames/file IDs and sizes, not cryptographic digests; no hash is claimed below unless a source exposed it. No mods were installed and no game was run. Every runtime, world/save, multiplayer, balance and performance gate below remains open.

### Decisions

| CSV row | Candidate | Exact artifact, dependencies and side | Overlap, license/source and useful links | Decision and runtime gates |
|---:|---|---|---|---|
| 116 | Thaumaturge Additions | Official listing has `1.2.1-NeoForge-1.21.1` (249.9 KB), client and server. Addon for Thaumaturge; exact required parent release/dependency metadata for this file was not established. | LGPL-3.0 on the official listing; source link is exposed there. Adds to the substantial Thaumaturge magic/research progression, which is itself not selected. [Official files](https://www.curseforge.com/minecraft/mc-mods/thaumaturge-additions/files/all) | **Defer** pending exact candidate pin, parent version/dependency matrix and source-to-binary correspondence. Runtime, progression and multiplayer untested. |
| 117 | Thaumaturge Optimization | Official project was located and described as optimization for Thaumaturge; matching exact 1.21.1 file/version was not established. | Search result lists 1.21.1 NeoForge; side, dependency, license and source details remain unresolved. Potentially relevant only if Thaumaturge is selected; claimed performance needs a profile. [Official search result](https://www.curseforge.com/minecraft/search?categories=performance&class=mc-mods&page=127&pageSize=20&search=1&sortBy=relevancy) | **Defer** pending exact file, metadata and parent decision. No performance gain is established; test regressions and representative magic workloads only after resolution. |
| 118 | Create: Cablecars | `cablecars-1.0.4.jar`, MC 1.21.1 NeoForge; client/server; MIT. Official page says movement is powered by Create Aeronautics, but does not provide a versioned dependency table. Early test release. | Adds cable routes, gondolas, supports and stations, overlapping transport/route construction and Aeronautics. Maintainer warns of low-ceiling glitches and notes a prior chunk-loading issue was improved. [Official project/files](https://www.curseforge.com/minecraft/mc-mods/create-cablecars) | **Defer** pending an exact pin and dependency check. Test chunk unload/rejoin, low ceilings, collision, station behavior and multiplayer before promotion. |
| 119 | Aeronautics Preflight Checklist | `Aeronautics Preflight Checklist 1.0.1 (NeoForge 1.21.1)`, 23.6 KB; client-only. Intended to extend the Create: Aeronautics Diagram. | All Rights Reserved. Adds an expandable checklist and preflight warnings; low overlap except with Aeronautics launch flow. [Official files](https://www.curseforge.com/minecraft/mc-mods/aeronautics-preflight-checklist/files/all) | **Reject for inclusion/distribution absent permission.** Aeronautics API/version compatibility and UI behavior were not tested. |
| 120 | Aeronautics: MecanumWheels | Official latest listing: `MecanumWheels-1.21.1-1.0.2.jar`, MC 1.21.1 NeoForge; client/server; MIT. Aeronautics Offroad addon; dependency is Create Aeronautics, which requires Sable and Create. | Adds mecanum wheels for omnidirectional/strafing/zero-turn vehicle movement; direct handling overlap with Aeronautics and existing controls. [Official project](https://www.curseforge.com/minecraft/mc-mods/aeronautics-mecanumwheels) | **Defer** pending exact row pin and compatibility matrix. Test vehicle steering, collision/physics and server synchronization. |
| 121 | Create Deco | `createdeco-2.1.3.jar`, MC 1.21.1 NeoForge, 3.2 MB; client/server. Official CurseForge license is All Rights Reserved; official source link is exposed. | Industrial/Create decoration with extensive block/item content; overlaps Design n' Decor, Handcrafted and other decoration packs. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-deco/files/all) | **Reject for inclusion/distribution absent permission.** Registration, recipe and visual overlap tests remain unrun. |
| 122 | Create Big Cannons: Going Ballistic | Project identity located (ThatLazyArtist; ballistics replacement/model); exact claimed `0.3.3` 1.21.1 NeoForge artifact filename, dependencies, side and license were not verified from the official project file record during this pass. Do not confuse it with other CBC ballistics projects. | Changes projectile trajectories in Create Big Cannons; substantial overlap with combat and the pack's experimental cannon/fire-control space. [Official project search](https://www.curseforge.com/minecraft/search?gameVersionTypeId=6&page=1&pageSize=20&search=Create+Big+Cannons&sortBy=relevancy) | **Defer** pending exact file and terms. If pursued, test trajectories, moving vessels, compatibility with other CBC trajectory/fire-control addons, and tick cost. |
| 123 | Create Railways Navigator | Ledger claims `1.21.1-beta-0.10.0-C6`; the official project currently exposes `createrailwaysnavigator-neoforge-1.21.1-beta-0.9.1-C6` as its 1.21.1 file. The claimed 0.10.0 pin is not corroborated. Requires Create; official description says versions >=0.9.0 require DragonLib. | Adds route search, train displays and schedule instructions; complements but overlaps train navigation/UI. Project links both source and a player wiki. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-railways-navigator), [official wiki](https://wiki.createrailwaysnavigator.com/) | **Hold exact pin** until 0.10.0 is independently identified or the ledger pin is corrected. Test schedule/display integration, train routing and multiplayer after resolution. |
| 124 | Create: Dual Gauge Tracks | `create_dual_guage_track-1.0-1.21.1.jar`, NeoForge, 554.6 KB; client/server. Official license All Rights Reserved. Described as extending Create and Steam n' Rails. | Adds two gauges of bogey on one track; overlaps rail infrastructure and track addons. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-dual-gauge-tracks/files/all) | **Reject for inclusion/distribution absent permission.** Gauge, bogey and Steam n' Rails interaction untested. |
| 125 | Create: Parallel Tracks | `create_parallel_tracks-1.21.1-1.0.jar`, NeoForge. Official description requires Create 6.0.10 or newer; side and license are not explicitly classified in inspected listing. | Lays configurable parallel tracks in one placement, with preview and track validation; overlaps rail-building utilities. [Official project](https://www.curseforge.com/minecraft/mc-mods/create-parallel-tracks) | **Defer** pending exact artifact/license and side review. Test curved/sloped placement, survival costs, server validation and interaction with Steam n' Rails. |
| 126 | Create: Design n' Decor | Exact 2.2b 1.21.1 NeoForge release identified; client/server. Modrinth identifies MIT code and ARR art; CurseForge reports a custom license, so exact asset/binary terms need reconciliation. | Create decoration and utility blocks; overlaps Create Deco, Handcrafted and existing pack decor. Official version has an upstream server crash fix noted in its release record. [Official Modrinth version](https://modrinth.com/mod/create-design-n-decor/version/2.2b/), [official CurseForge project](https://www.curseforge.com/minecraft/mc-mods/create-design-n-decor) | **Defer** pending binary/asset terms reconciliation. Test registration, recipes, datapack interactions, server startup and client assets. |
| 127 | Sophisticated Storage | Ledger pin `1.21.1-1.6.19.2234`; official project indicates client/server and All Rights Reserved. Requires Sophisticated Core; exact file-to-pin metadata was not independently confirmed in this pass. | Storage blocks, tiers and upgrades overlap Functional Storage and the pack's ship-storage addon. [Official project](https://www.curseforge.com/minecraft/mc-mods/sophisticated-storage) | **Reject for inclusion/distribution absent permission.** Keep the existing separate ship-storage test gate for any permitted alternative; no contraption persistence result is inferred. |
| 131 | Handcrafted | Official `4.0.3` NeoForge 1.21.1 file exists; client/server. License is Terrarium's custom license; exact terms must be reviewed before redistribution. | Broad furniture/decor overlap with Another Furniture, Supplementaries and Create decor. [Official file](https://www.curseforge.com/minecraft/mc-mods/handcrafted/files/6330030/additional-files), [official project](https://www.curseforge.com/minecraft/mc-mods/handcrafted) | **Defer** pending license review and exact pin confirmation. Test client/server registration and furniture interactions; moving-ship use is untested. |
| 132 | Create: Alloyed | Exact `Alloyed 3.0.12 for 1.21.1 NeoForge`, 862.7 KB, beta, client/server; MIT. Official page links source. | Adds steel/bronze and related processing; overlaps metallurgy and Create recipe progression. [Official files](https://www.curseforge.com/minecraft/mc-mods/create-alloyed/files/all) | **Defer** pending Create 6 compatibility and recipe/progression review. Test recipe conflicts, ore unification, balance and server behavior before trial. |
| 133 | Let it Walk! | Official latest file `let_it_walk-0.1.5.jar`, MC 1.21.1 NeoForge, beta, client/server; All Rights Reserved. The ledger had no exact version pin. Project describes itself as a Create/Sable mecha addon; formal versioned dependency table was not verified. | Buildable walkers substantially overlap Aeronautics land vehicles and control systems. [Official files](https://www.curseforge.com/minecraft/mc-mods/let-it-walk/files/all) | **Reject for inclusion/distribution absent permission.** Walker construction/control, persistence, multiplayer and performance remain untested. |

### Batch conclusion

15 rows received explicit dispositions: **7 defer**, **1 hold for exact artifact pin**, and **7 reject** (rights/distribution gate). This is a research disposition, not a runtime approval. Official wiki links were found for Create Railways Navigator; other inspected candidate listings did not expose a useful official wiki. Several rows have no exact ledger pin or no verified file/version; all such gaps are marked above. No hashes were exposed by the inspected official file listings, and no local JAR metadata was examined because these candidates are not pinned in the pack. No pack install, game run, or workstation action occurred. The standing Joy of Creation retention and Envelope-pair rejection are unchanged.

<a id="candidate-audit-batch-17"></a>

## Candidate audit batch 17

Date: 2026-11-17  
Scope: the next 15 pending ledger candidates after batch 16: CSV rows 134–143 and 145–149. Row 144 already had a detailed disposition and was skipped. Exact Modrinth version records and downloaded primary JAR metadata were checked for each resolved artifact. SHA-512 values below are from the official Modrinth version records and were verified against the downloaded JAR bytes. No game, client, server, or runtime was launched. This is a metadata-only audit.

### Decisions

| CSV row | Candidate | Exact artifact, dependencies, side, and hash | Overlap, license/source, evidence and disposition |
|---:|---|---|---|
| 134 | Create: Vibrant Vaults | `create_vibrant_vaults-0.3.2.jar`; MC 1.21.1 NeoForge; client and server. Required Create `[6.0.2,6.1.0)`, satisfied by pack Create 6.0.10. SHA-512 `3bd53097482e614dc4e5e635778af25020fa27c1c453d4928d1d8baa6767c93cb300810a5ac0c49af86813749a180e3f092ab2e65b07e7741c2b12aaebd47006`. | Adds colored item vaults and overlaps Create storage/decor content. MIT; official source [GitHub](https://github.com/ZLT9/create-vibrant-vaults). **Defer** for recipe/rendering/contraption testing; no inclusion change. [Exact release](https://modrinth.com/mod/create-vibrant-vaults/version/t17qYXjn), [version metadata](https://api.modrinth.com/v2/version/t17qYXjn). |
| 135 | Create Big Cannons: Advanced Technologies | `cbc_at_Neoforge_1.21.1_0.1.4c.jar`; MC 1.21.1 NeoForge; client and server. JAR requires Create `[6.0.9,)` and Create Big Cannons `[5.10,)`; CBC is absent from the current pack. SHA-512 `5e94655294b568e08e7d04de7ce369811baad3c01355a614e04933c5c46e6f33700cc44688e9038b61ded245c8bb1cd0c01d14ab8369898ac3a0dfb263a7deed`. | Modrinth API labels the project MIT, but this exact JAR declares `All-Rights-Reserved`; no source URL is exposed. It adds cannon technologies and overlaps combat/fire-control additions. **Defer** until exact binary/source terms are reconciled and CBC is selected. No runtime test. [Exact release](https://modrinth.com/mod/create-big-cannons-advanced-technologies/version/ds01YFge), [version metadata](https://api.modrinth.com/v2/version/ds01YFge). |
| 136 | TorchMaster | Exact 1.21.1 NeoForge release `21.1.13-release`, file `torchmaster-neoforge-1.21.1-21.1.13.jar`; client and server; no required Modrinth dependencies. SHA-512 `bfd009d48bef914c200b37395773372cec9bd2686eb8c726d2071d9799a13382f0c588c06caadfd5fce165eb9c34ddc38c91c890463e2dd9ae42b40b82feeeda`. | MIT; official source [GitHub](https://github.com/Xalcon/TorchMaster). Mob-spawn suppression overlaps lighting and spawn-control practices; world and server impact cannot be inferred from metadata. **Defer** for feature-scope and performance review. [Exact release](https://modrinth.com/mod/torchmaster/version/JmlakQNo), [version metadata](https://api.modrinth.com/v2/version/JmlakQNo), [official project](https://createmod.com/mods/torchmaster). |
| 137 | Connected Glass | `connectedglass-1.1.14-neoforge-mc1.21.jar`; supports MC 1.21–1.21.1; client and server. Requires SuperMartijn642 Core Lib `[1.1.17,1.2.0)` on both sides and Fusion `[1.2.9,)` on client; optional Rechiseled. Both required libraries are absent from this pack. SHA-512 `c0db64151d850d568386b4c287e75fa882a4590802a0a9bc0eec7d47240e56dbc3215b4edede97204d7817afc097cba5e438a66eb58b956213b2289e342823a5`. | Decorative connected glass overlaps existing decor. Exact JAR says All Rights Reserved; source [GitHub](https://github.com/SuperMartijn642/ConnectedGlass). **Defer** pending required dependencies and permission review. [Exact release](https://modrinth.com/mod/connected-glass/version/vF1S4Mfu), [version metadata](https://api.modrinth.com/v2/version/vF1S4Mfu). |
| 138 | Create: Pantographs & Wires | `pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar`; MC 1.21.1 NeoForge; client and server. Requires Create `[6.0.7,)`, DragonLib `[1.21.1-beta-3.0.28,)`, and GeckoLib `[4.8.4,)`; Create and GeckoLib satisfy current pins, DragonLib is absent. SHA-512 `25fca860cf1767aa8456a7877c44e320718dc95aa80975f66e4914a58f402af7452363cb34b98b252be3d186104f998dee8571220b99dc2c43ee4968cbbce4ef`. | Adds electric train wires and pantographs; overlaps train infrastructure and power/lighting addons. GPL-3.0-or-later; official source [GitHub](https://github.com/MisterJulsen/Create-Pantographs-and-Wires). **Defer** pending DragonLib, rail-addon interaction, and train behavior review. [Exact release](https://modrinth.com/mod/create-pantographs-and-wires/version/CbRqaEft), [version metadata](https://api.modrinth.com/v2/version/CbRqaEft). |
| 139 | Rechiseled: Create | `rechiseledcreate-1.1.1-neoforge-mc1.21.jar`; MC 1.21.1 NeoForge; client and server. Requires SuperMartijn642 Core Lib `[1.1.20,1.2.0)`, Rechiseled `>=1.2.0`, and Create `>=6.0.4`; Create is present, the two other required projects are absent. SHA-512 `ca77dea4dd3276105176578855b0ffd9f48256bed58701a86171b05db1116a29592871ca7d6d5acc9a023270a45654feb4ab7153026eb751d567e7bf892ca560`. | Decorative Create block variants overlap pack decor. Exact JAR says All Rights Reserved; official source [GitHub](https://github.com/SuperMartijn642/RechiseledCreate). **Defer** pending dependencies and permission review. [Exact release](https://modrinth.com/mod/rechiseled-create/version/VnOezhJR), [version metadata](https://api.modrinth.com/v2/version/VnOezhJR). |
| 140 | Diagonal Fences | `DiagonalFences-v21.1.1-1.21.1-NeoForge.jar`; MC 1.21.1 NeoForge; client and server. Requires Puzzles Lib `[21.1.15,)` (pack 21.1.66 satisfies it); the JAR also declares `diagonalblocks` required, which is not in the pack. Modrinth's version dependencies do not list Diagonal Blocks, so this metadata discrepancy needs resolution. SHA-512 `856e035193eb99264321e6d971881bad14baeb7196cb3ae75463457802dfb4d967eaec27a046e1290f074721fc1cd85d59adfd773a287b159a7baac1435c09d1`. | Fence/decor utility; MPL-2.0; official source [GitHub](https://github.com/Fuzss/diagonalfences). **Defer** pending dependency discrepancy and placement/save testing. [Exact release](https://modrinth.com/mod/diagonal-fences/version/bgR1e0O5), [version metadata](https://api.modrinth.com/v2/version/bgR1e0O5). |
| 141 | Visual Workbench | `VisualWorkbench-v21.1.2-1.21.1-NeoForge.jar`; MC 1.21.1 NeoForge; client and server. Requires Puzzles Lib `[21.1.48,)`, satisfied by current 21.1.66; optional Forge Config Screens. SHA-512 `3737a436143acc1c6f80d0633371dafb4e24026d585bf5afa80421e1d1d6bbd2243d040c43a70d6796377227c0762d058c27c2b16a3fb20d0c2602bd04ae2038`. | Already included at this exact pin. MPL-2.0; official source [GitHub](https://github.com/Fuzss/visualworkbench). Existing server logs establish discovery/boot only, not crafting-table behavior. **Retain existing pin**; no new runtime test. [Exact release](https://modrinth.com/mod/visual-workbench/version/3646RfLS), [version metadata](https://api.modrinth.com/v2/version/3646RfLS), [current manifest pin](../pack/mods/visual-workbench.pw.toml). |
| 142 | Rolled Homongenous: Forked | `rha-1.0.3b.jar`; MC 1.21.1 NeoForge; client and server; no declared mod dependencies. JAR declares NeoForge `[21.1.219,)` and Minecraft `[1.21.1]`. SHA-512 `b1580113fe5fd548746c976a79cf83cf70e1214b5145361b79f4a5a998a9eb9f36aec53bd4b02e702f688f833e0bf7a2f394bbb503beb6ab29db29d829099167`. | MIT; official source [GitHub](https://github.com/Nerbzzz/rha-forked). The inspected metadata did not establish its exact feature scope or overlap. **Defer** until feature scope and content/recipe overlap are documented. [Exact release](https://modrinth.com/mod/rolled-homongenous-forked/version/WODSoRtT), [version metadata](https://api.modrinth.com/v2/version/WODSoRtT). |
| 143 | Create Train Lights | `ctl-neoforge-1.2.0.jar`; MC 1.21.1 NeoForge; client and server. Requires Architectury `[13.0.8,)` and Create `[6.0.6,]`; current pins 13.0.12 and 6.0.10 satisfy both. SHA-512 `b064dc85bca4a553d17822577da5fd6b0e2a321c734b91286a141d4e89ed32613fa13ea96fa6b3ab796dbac20a91c607f85595ab4afa6eb90619d18ffa7ebed4`. | Automatic train interior/head/tail lights overlap train presentation addons. AGPL-3.0-only; official source [GitHub](https://github.com/ProgrammerLP/Create-Train-Lights). **Defer** for train assembly/direction/network testing and source/compliance review. [Exact release](https://modrinth.com/mod/create-train-lights/version/nZ2FO2DF), [version metadata](https://api.modrinth.com/v2/version/nZ2FO2DF). |
| 145 | Create: Armored Constructs | `arcon-1.0.0.jar`; MC 1.21.1 NeoForge; client and server. Requires Create `[6.0.7,6.1.0)` and Sable `[1.0.0,3.0.0)`; both fit current pins. Also requires Copycats `[3.0.0,4.0.0)` and Create Big Cannons `[5.11.0,6.0.0)`, neither in the pack; Aeronautics is optional. SHA-512 `81075936a5b68d37563be4b3e186d8148f499f2137eb30fca3bce3d28642ae9b7082aafa48dce2ab028c517c164643f9898cf227e87b1f78ec63b714409cdf3f`. | Armored vehicle constructs overlap Aeronautics and ship combat. Exact JAR says All Rights Reserved; no source URL exposed. **Defer** pending dependencies, terms, and interaction testing. [Exact release](https://modrinth.com/mod/create-armored-constructs/version/qLUonIb7), [version metadata](https://api.modrinth.com/v2/version/qLUonIb7). |
| 146 | Cooking for Blockheads | `cookingforblockheads-neoforge-1.21.1-21.1.25.jar`; MC 1.21.1 NeoForge; client and server. Requires Balm `[21.0.39,)`, absent from the pack. SHA-512 `46e666189f3120519a84a583f64ea9d3255e3d3a1a5cea71554dd9914e0fb870d7a98967b30e117f964e045201f203693e360eb9c18a8663dd71e2b1a4ff71b4`. | Cooking guide and kitchen multiblocks overlap food UI/progression. Exact JAR says All Rights Reserved; official source [GitHub](https://github.com/TwelveIterations/CookingForBlockheads), permissions [official terms](https://mods.twelveiterations.com/permissions). **Defer** pending Balm, progression scope, and permission review. [Exact release](https://modrinth.com/mod/cooking-for-blockheads/version/ZjiYlt4A), [version metadata](https://api.modrinth.com/v2/version/ZjiYlt4A). |
| 147 | Create Slice & Dice | `sliceanddice-4.3.4-neoforge.jar`; MC 1.21.1 NeoForge; client and server. Requires Kotlin for Forge `[5.8,)` and Create `[6.0.9,7.0.0)` (both current pins fit) and Atmosphere `[1.0.7,)` (absent). Farmer's Delight and Create Enchantment Industry are optional integrations; both are present. SHA-512 `18fc9c70d2958ad6a0e7106ca2a5659d664fe9d5001a02afbd0c7d6980749764fcd90203abb2b9c6d7b1c8e564e421be04dfca1aeb25974371d7deeabf4b96a3`. | Automates Farmer's Delight processing with Create, overlapping existing food/Create progression. Modrinth marks a custom license; the JAR points to the [1.21.x license](https://github.com/PssbleTrngle/SliceAndDice/blob/main/1.21.x/LICENSE.md). **Defer** pending Atmosphere and terms/recipe review. [Exact release](https://modrinth.com/mod/slice-and-dice/version/D6mQaFRW), [version metadata](https://api.modrinth.com/v2/version/D6mQaFRW), [official source](https://github.com/PssbleTrngle/SliceAndDice). |
| 148 | Create: Central Kitchen | `create-central-kitchen-2.6.2b.jar`; MC 1.21.1 NeoForge; client and server. Requires Create `[6.0.10,)` and Create Dragons Plus `[1.11.9,)`, both met by current pins; Farmer's Delight `[1.3.2,)` is optional and also met. Several other food mods are optional compat targets. SHA-512 `d4d0a383b5288a7272392ae475d67bc947cd019bc627612bd01992f5ecd702bda078fe75302b83c9619eb26a754195e9ef5f2212cb200eef802bb7d49c255358`. | Create food automation overlaps kitchen/food integrations. LGPL-3.0-or-later; official source [GitHub](https://github.com/DragonsPlusMinecraft/CreateCentralKitchen). **Defer** pending recipe balance, compatibility interactions, and feature-scope test. [Exact release](https://modrinth.com/mod/create-central-kitchen/version/qZxkZR8W), [version metadata](https://api.modrinth.com/v2/version/qZxkZR8W). |
| 149 | Create: Food | `createfood-neoforge-1.21.1-3.0.0.jar`; MC 1.21.1 NeoForge; client and server. Requires NeoForge `[21.1.238,)` (current 21.1.266 fits); Create and Farmer's Delight are optional integrations with compatible current pins. Additional optional food integrations are not present. SHA-512 `52bd5675e216e26099f91ea33e8b6adc2f1d5134239ea7ea9c66221a2ffdce079348f5a35bda318ca8c9b91c40cf20ea63f431df677efb4f1408086653ead45e`. | Adds foods and recipes, overlapping existing food content and progression. GPL-3.0-only; official source [GitHub](https://github.com/AverageAnime/create-food-multiloader). **Defer** pending recipe, item-bloat, and progression review. [Exact release](https://modrinth.com/mod/create-food/version/uaxLGKon), [version metadata](https://api.modrinth.com/v2/version/uaxLGKon). |

### Batch conclusion

15 candidates received explicit dispositions: **14 defer** and **1 retain at the existing exact pack pin** (Visual Workbench). No candidate was newly added to the manifest. Primary artifact hashes were verified for all 15 exact releases; 14 use version records from the Modrinth fallback audit, while TorchMaster's exact release was resolved from the official project API. Required-dependency and license conflicts are recorded above, including the Advanced Technologies API/JAR license mismatch and Diagonal Fences' API/JAR dependency mismatch. Runtime, client behavior, saves, multiplayer, balance, and performance were not tested. Joy of Creation remains retained; the Envelope pair remains rejected; Aether and Deep Aether remain on Accessories. No workspace-machine or user-workstation game runtime was started.

<a id="candidate-audit-batch-18"></a>

## Candidate audit batch 18

Date: 2026-11-17  
Scope: the next 15 candidates requiring substantive audit, beginning at ledger row 150 and skipping rows with prior detailed dispositions. Audited ledger rows 152–154, 171, 174, 176–179, 181–184, and 188–189. Exact Modrinth version records and primary release files were retrieved; every downloaded JAR's SHA-512 matched the official version record. Each artifact's top-level NeoForge metadata and any nested JARs/Jar-in-Jar metadata were inspected. No game, client, server, or runtime was launched.

Context7 documentation for the official [Modrinth API endpoint GET /version/{id}](https://docs.modrinth.com/api/operations/getversion) was used to interpret version records, supported game versions/loaders, dependency types, environment, direct file URLs, and published hashes. It describes API metadata; the conclusions below separately report the inspected JAR metadata.

### Decisions and artifact evidence

| Ledger row | Candidate and exact artifact | Hash, game/loader/side, JAR metadata, dependencies | Overlap, source, and disposition |
|---:|---|---|---|
| 152 | **Create: More Girder 2.3.0**, create-more-girder-2.3.0-neo.jar. [Version](https://modrinth.com/mod/create-more-girder/version/24zvpwoC) · [version record](https://api.modrinth.com/v2/version/24zvpwoC) · [source](https://github.com/Agent772/Create-More-Girder) | SHA-512 b7ef4ffc87b15dfa344373378a433f80f11eb66491b448e2b7d7e5c070a5d6ccaf3f8bc330f272b5ab1491d727e7c1e427e82d6d074157a074e0fa38b181d672. Minecraft 1.21.1, NeoForge, client and server. Top-level createmoregirder 2.3.0; MIT. JAR requires Create [6.0.0,6.1.0) and Struts [1.3.0,); optional Sable Beyond [0.5.0,). Modrinth lists required Create and Strut Your Stuff. No nested JARs. | Adds Create girder variants and strut collision behavior; overlaps Create decoration/building blocks. Pack Create 6.0.10 fits, but Struts is absent. **Defer** pending dependency decision and placement/collision/save testing. |
| 153 | **Create: Sound of Steam 0.9.2.1-1.21.1**, pipeorgans-0.9.2.1+1.21.1.jar. [Version](https://modrinth.com/mod/create-sound-of-steam/version/mv1qcsse) · [version record](https://api.modrinth.com/v2/version/mv1qcsse) · [source](https://github.com/CSOS-Team/SoundOfSteam) | SHA-512 01708cd31528f3bb93f2e68571cb54951338e5913fd828fef87a1c8fadbd82c9a378d8a47a871ac60400867cdce5fb89a80bdbce5fe803f2bd363e012ad250b1. Minecraft 1.21.1, NeoForge, client and server. Top-level pipeorgans 0.9.2.1+1.21.1; MIT. Requires Create [6.0.10,6.1.0) and NeoForge [21.1.219,); pack Create 6.0.10 matches. One nested mixinextras-neoforge-0.5.0.jar, recorded in META-INF/jarjar/metadata.json. | Adds pipe organs to Create, overlapping the pack's sound, music, and Create presentation content. **Defer** pending sound/render and contraption interaction testing. |
| 154 | **Create: Fantasizing Again 1.2.1-1.21.1**, create_fantasizing-1.21.1-1.2.1.jar. [Version](https://modrinth.com/mod/create-fantasizing-again/version/K7O1CgV2) · [version record](https://api.modrinth.com/v2/version/K7O1CgV2) · [source](https://github.com/Ironnoob73/Create-FantasizingAgain) | SHA-512 48db67ad00960e082df93847b53ea59a24bbae9446ab6369ea7b4e859ff7df23cffc65007c226764f5ac487d3a658637d028c285c6c6b79b0bdcc24497119cdc. Minecraft 1.21.1, NeoForge, client and server. Top-level create_fantasizing 1.2.1; MIT in JAR and Modrinth. Requires Create [6.0,); no nested JARs. | Adds two perpetual stress engines, tree cutting, long-range block placement/destruction, item transfer, adjustable storage, and fluid/food changes. These overlap Create utility and progression and introduce power/balance questions. **Defer** pending recipe, progression, and contraption tests. |
| 171 | **Create: Continuum (Vanilla Backport Integration) 1.0.0**, create_continuum-1.0.0-1.21.1-neoforge.jar. [Version](https://modrinth.com/mod/create-continuum-vanilla-backport-integration/version/B6xXrx6O) · [version record](https://api.modrinth.com/v2/version/B6xXrx6O) | SHA-512 0fa8561169103e728ef3fdbcc651e302b1242bf990c38031787c85cd4f72a815459d4dcbd0cb9a22760b8725d4301af15c832eea8c7735303e21ee9f652eef55. Minecraft 1.21.1, NeoForge, client and server. Top-level create_continuum 1.0.0; JAR license Not specified, no source link in Modrinth project metadata. Requires only Minecraft 1.21.1 and NeoForge [21.1.190,); no Create dependency despite its title. No nested JARs. | The JAR contains no description or scope establishing what is integrated with Create. Its author metadata identifies MCreator. **Defer** until feature scope and source/build correspondence are established; rights are a release-review note. |
| 174 | **Create Aeronautics: Tournament 0.0.1_normal_pressure**, create-aeronautics-tournament-0.0.1_normal_pressure.jar. [Version](https://modrinth.com/mod/create-aeronautics-tournament/version/Q9aNXMIX) · [version record](https://api.modrinth.com/v2/version/Q9aNXMIX) · [source project](https://github.com/goodHCT/sable_tournament) | SHA-512 e6eb66b9efeabfa1dcf46806e55ac0841a2a486c0a03102815f1fa4585558afccfba3f8abc6cc8e18228c891e5ac544fb0c043c8c809fc825109911474c1dfd8. Minecraft 1.21.1, NeoForge, client and server. Top-level sable_tournament 0.0.1; JAR says All Rights Reserved, while Modrinth declares Apache-2.0. Requires Sable [1.0.6,), present at 2.0.6. No nested JARs; no useful feature description in JAR metadata. | Candidate overlaps Aeronautics/Sable experimental content, but its behavior remains unclear. **Defer** pending feature and flight testing. Record conflicting license declarations for release review; this is not a private-testing rejection. |
| 176 | **Flerovium 1.2.0**, flerovium-neoforge-1.21.1-1.2.0-all.jar. [Version](https://modrinth.com/mod/flerovium/version/PHD5rYo3) · [version record](https://api.modrinth.com/v2/version/PHD5rYo3) · [source](https://github.com/MoePus/Flerovium) | SHA-512 b19e348d01ab4c059b5a5277b4e7caea828a9e2e7d49871ae3a0c495d76a473865126fa6a10a6044f67742221fb3dd1ff25fffc0c85eacac8a52a95adc37824f. Minecraft 1.21.1, NeoForge, client-only. Top-level flerovium 1.2.0; LGPL-3.0-only. Requires Sodium [0.8.13,0.9) on client, satisfied by pack Sodium 0.8.13. Embeds four Forgified Fabric API JARs: fabric-api-base, fabric-block-view-api-v2, fabric-renderer-api-v1, and fabric-rendering-data-attachment-v1 (versions 0.4.42, 1.0.10, 3.4.1, and 0.3.48 respectively), all enumerated by Jar-in-Jar metadata. | Rendering optimization overlaps Sodium and ImmediatelyFast. Nested Forgified Fabric API modules may overlap the pack's Forgified Fabric API bundle; exact runtime class/module interaction remains untested. **Defer** pending source/module overlap review and client rendering/performance A/B. |
| 177 | **ImmediatelyFast 1.6.15+1.21.1-neoforge**, ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar. [Version](https://modrinth.com/mod/immediatelyfast/version/EJzmEPZV) · [version record](https://api.modrinth.com/v2/version/EJzmEPZV) · [source](https://github.com/RaphiMC/ImmediatelyFast) | SHA-512 c115cad7b060373fc597aae08c685e2d56f173b88b792a4a2c229e222f8da293b99865e9553cf716483d3c3d6a18f31c51c5dd55be22d4625ed2c962d7b94fd0. Minecraft 1.21/1.21.1, NeoForge, client-only. Top-level immediatelyfast 1.6.15+1.21.1; LGPL-3.0-or-later. Nested Reflect-1.6.2.jar with Jar-in-Jar metadata; no external mod dependencies. | Already included at this exact artifact pin. Its render-path optimization overlaps Sodium and other client optimizers. **Retain existing pin**; behavior/performance is covered by W2, not established by this metadata audit. |
| 178 | **Colorwheel 1.3.2+mc1.21.1**, colorwheel-neoforge-1.3.2+mc1.21.1.jar. [Version](https://modrinth.com/mod/colorwheel/version/lV874ox8) · [version record](https://api.modrinth.com/v2/version/lV874ox8) · [source](https://github.com/djefrey/Colorwheel) | SHA-512 235137566db5f245b27f6db73153d1dac3f40286dc353e2dc7541c5c080ba08e6bb2b94cf0f71248e5b7c182efb84366a23d55e4dc7af90c076473dce60a005f. Minecraft 1.21.1, NeoForge, client-only. Top-level colorwheel 1.3.2; LGPL-3.0-only. Requires Iris [1.8.0,) (pack has 1.8.14 beta.1); optional Flywheel and Sable [1.1.1,) integrations; optional Colorwheel Patcher; incompatible with irisflw. No nested JARs. | Specifically bridges Iris shader rendering with Flywheel; the optional Sable integration is relevant to Aeronautics ships. **Defer** pending exact shader/contraption/ship rendering tests; do not install alongside its declared incompatible Iris-Flywheel bridge. |
| 179 | **Not Enough Recipe Book 0.6.2+1.21.1**, nerb-neoforge-0.6.2+1.21.1.jar. [Version](https://modrinth.com/mod/notenoughrecipebook/version/JxnUIrYz) · [version record](https://api.modrinth.com/v2/version/JxnUIrYz) · [source](https://github.com/SSKirillSS/nerb) | SHA-512 5a743ecb42bce83e473f85b8765c832e79fb77999f167b651f649cdff8b7849c39647b95cdfcd829ac320c6cf41cfa6fcfc73bbf1a4818280c281b880f5a6f8c. Minecraft 1.21.1, NeoForge, client and server per Modrinth/JAR. Top-level nerb 0.6.2; JAR says All Rights Reserved. Requires OctoLib [0.6.2,), absent from pack. No nested JARs. | Removes/optimizes the vanilla recipe book, overlapping recipe-discovery UX centered on EMI. **Defer** pending OctoLib, inventory/crafting-screen, and server behavior tests. ARR is a release note, not a private test rejection. |
| 181 | **EMI Recipe Sharing 1.21.1-1.0.4**, emirecipesharing-neoforge-1.21.1-1.0.4.jar. [Version](https://modrinth.com/mod/emi-recipe-sharing/version/1ZPkYzR8) · [version record](https://api.modrinth.com/v2/version/1ZPkYzR8) · [source](https://github.com/starforcraft/EMI-Recipe-Sharing) | SHA-512 d81134e722a74f09263554fde7e5568806eadefbcce9d5a4dc2db36a8385c5e9a3a7f669341dd141ec148c324b1b73f419699eafaf33cef704480102f893c2c1. Minecraft 1.21.1, NeoForge, client and server. Top-level emirecipesharing 1.21.1-1.0.4; MIT. Requires EMI [1.1.20+1.21.1,), satisfied by pack EMI 1.1.24. No nested JARs. | Already included at this exact pin. Adds recipe sharing in chat, extending the selected EMI interface. **Retain existing pin**; verify multiplayer/chat behavior separately. |
| 182 | **Extra Mod Integrations 1.0.3+1.21.1.neoforge**, extra-mod-integrations-all-neoforge-1.0.3+1.21.1.jar. [Version](https://modrinth.com/mod/extra-mod-integrations/version/bxgGyUjY) · [version record](https://api.modrinth.com/v2/version/bxgGyUjY) · [source](https://github.com/Kneelawk/extra-mod-integrations) | SHA-512 9267359eefc56bdb1eca2992cba12363f54f974f27ca2031ecb0677ba4c3bcd1d563db94dd569bbdf085a8b890cd7aa681ae6f485859051565b6a2cf50adc4c8. Minecraft 1.21.1, NeoForge, client-only by Modrinth. Top-level extra_mod_integrations 1.0.3+1.21.1; MIT. Requires EMI. The JAR declares its core plus seven integration modules required and embeds all eight modules: Actually Additions, Chipped, Farmer's Delight, Iron's Spells 'n Spellbooks, PneumaticCraft, Rechiseled, Reliquary, and core. | Pack has EMI, Farmer's Delight, and Iron's Spells, but not the other supported target mods; the bundle includes integrations for present and absent targets. **Defer** pending client startup/recipe-index testing and confirming absent-mod modules remain dormant. This does not displace EMI Ores, EMIffect, or EMI++. |
| 183 | **Steam 'n' Rails 0.3.0-beta.2+neoforge-mc1.21.1**, railways-0.3.0-beta.2+neoforge-mc1.21.1.jar (the 1.21.1 NeoForge port). [Version](https://modrinth.com/mod/create-steam-n-rails-1.21.1/version/czVeSmZo) · [version record](https://api.modrinth.com/v2/version/czVeSmZo) · [port source](https://github.com/Porters-of-Railways/Railway-1.21.1) | SHA-512 def5c767467bf7863e2efc1a8cc3bf3442e1090ee1504e447c4120b9ff4ff6780de93d2a7d1bf696cd19407010d465b99f00bbf780776b0a9648804fa1b45f75. Minecraft 1.21.1, NeoForge, client and server. Top-level railways 0.3.0-beta.2; LGPL-3.0-or-later. Requires Create [6.0.7,), satisfied by 6.0.10. Optional Hex Casting and Simple Voice Chat integrations. No nested JARs. | The port describes itself as an unofficial 1.21.1 port of the Create rail addon. Strong overlap with Create rail infrastructure and existing rail-related addons. **Defer** pending rail-addon compatibility, assembly, schedules, and save tests; the artifact is a beta. |
| 184 | **Create: Northstar Aeronautics Bridge 3.0.0**, file cnbridge-1.0.0.jar (artifact filename and embedded mod version differ from Modrinth version number). [Version](https://modrinth.com/mod/create-northstar-aeronautics-compatibility/version/Y91G3nhq) · [version record](https://api.modrinth.com/v2/version/Y91G3nhq) | SHA-512 3676c8403b3ce27367187f46e4e97f989168c1c0ef94111a157aa095e30f9e4420b1beae9b12ab693de6d9a4d67d10058e95c3aa7aea18d97961096d0c8c5859. Minecraft 1.21.1, NeoForge, client and server. Top-level cnbridge 1.0.0; MIT in API and JAR. Modrinth lists required Create [6.0.0,), Sable [1.2.0,), Northstar [0.5.0,), Aeronautics aeronautics_bundled [1.0.0,), and GeckoLib. The JAR requires Create, Sable, Northstar, and Aeronautics but omits GeckoLib from its metadata. Pack has all except Northstar. No source repository is linked by the Modrinth project; JAR metadata contains an example issue URL. No nested JARs. | Moves Aeronautics/Sable ships between Northstar planet dimensions; this is relevant to flight, but Northstar is absent. **Defer** until Northstar is separately selected and source/build identity is established; investigate the API/JAR GeckoLib dependency mismatch. |
| 188 | **Jade 15.10.6+neoforge**, Jade-1.21.1-NeoForge-15.10.6.jar. [Version](https://modrinth.com/mod/jade/version/eYz2YBGT) · [version record](https://api.modrinth.com/v2/version/eYz2YBGT) · [source](https://github.com/Snownee/Jade) | SHA-512 dad9755dce8d85d914fc4df2baa0211f13e5839a71c1925fdd01f69081a95e30a2934e6273f8b01f0169adebe7a9dae57a8d904de0c4cb36dc17369bb474f0f2. Minecraft 1.21.1, NeoForge; Modrinth environment prefers client and server. Top-level jade with jarVersion substitution; JAR declares CC-BY-NC-SA-4.0. JAR requires NeoForge [21.0.143,); optional Modrinth dependency is JEI, not present. No nested JARs. | Already included at this exact pack pin. Provides inspected-block/entity information. **Retain existing pin**; check Aeronautics moving-ship data and multiplayer tooltip behavior in feature testing. Record noncommercial/share-alike terms for release review only. |
| 189 | **Jade Addons 6.1.2+neoforge**, JadeAddons-1.21.1-NeoForge-6.1.2.jar. [Version](https://modrinth.com/mod/jade-addons-forge/version/O3F6Dkle) · [version record](https://api.modrinth.com/v2/version/O3F6Dkle) · [CurseForge project](https://www.curseforge.com/minecraft/mc-mods/jade-addons) | SHA-512 7fc0f413a73e11af6463cc246d9390e0cbe14ff46d0778d9893be59bb1dbbf300a745cc50731412ab4a940f7fe06e5433fa61a423a38ff64b6c6742c5ee62c7b. Minecraft 1.21.1, NeoForge; Modrinth environment prefers client and server. Top-level jadeaddons; JAR license ARR, requires Jade [15.10,), satisfied by pack 15.10.6. No nested JARs. | Adds Jade's mod-specific tooltip support, extending existing Jade. **Defer** pending scope check against the installed mod set and tooltip regression tests. ARR is a release-review item, not a private-testing rejection. |

### Batch conclusion

All 15 exact artifacts were downloaded from Modrinth CDN URLs returned by official version records; all 15 SHA-512 digests matched. Top-level NeoForge metadata was inspected for every JAR; nested artifacts and Jar-in-Jar manifests were enumerated for Sound of Steam, Flerovium, ImmediatelyFast, and Extra Mod Integrations. No runtime was launched and no client, server, save, multiplayer, balance, or performance behavior was tested.

Disposition: **12 defer** and **3 retain at existing exact pins** (ImmediatelyFast, EMI Recipe Sharing, Jade); no manifest change. The audit found present dependencies for Create/Sodium/Iris/EMI/Sable and missing dependencies for Struts, OctoLib, and Northstar. Tournament API/JAR license metadata conflicts; Continuum has no declared license/source; Jade and Jade Addons carry noncommercial/share-alike or ARR terms. These are preserved as release-review evidence and do not reject candidates for private full-feature testing.

Unresolved work: validate rendering and ship/contraption behavior for Flerovium/Colorwheel; determine whether absent-target EMI modules in Extra Mod Integrations remain dormant; test Create add-on recipes, rails, and balance; establish trustworthy source/build correspondence for Continuum and Northstar bridge; and run the appropriate dedicated-server, client, and multiplayer paths after metadata triage. Joy of Creation remains retained; Envelope and its compatibility addon remain rejected; Aether and Deep Aether remain on Accessories.

Downloaded artifacts were temporary audit inputs under /tmp/mineaero-b18-artifacts and were removed after the report was written. No game runtime was launched.

<a id="w11-candidate-shard-4-checkpoint"></a>

## W11 candidate shard 4/4 checkpoint — rows 490–491

Date: 2026-11-18. Scope is only the final two assigned rows in `research/w11-candidate-shard-4.csv`; no manifest/pins changed and no game runtime was launched.

| Row | Candidate | Disposition and evidence |
| --- | --- | --- |
| 490 | Repurposed Structures (NeoForge/Forge) | The intake's `repurposed-structures-(neoforge/forge)` Modrinth lookup was a stale/invalid slug. The official project API resolves `repurposed-structures-forge` (project `QDNS5oAT`). Exact official release `8duZuWci` is `7.5.22+1.21.1-neoforge`, game 1.21.1, NeoForge, server-only, dependencies empty ([version](https://modrinth.com/mod/repurposed-structures-forge/version/8duZuWci), [project](https://modrinth.com/mod/repurposed-structures-forge)); its official CDN metadata provides SHA-512 `cb6d22bc8d426aefda37ba63dcd0346db342157500e86782ebf142d09cc81970d4745b81b760a639e5734f91d9f3275d6430d4a8c54dfd8256e732ea682e8bd2`. This supersedes initial older-release 7.5.8 evidence. Candidate overlaps the pack's structure/worldgen additions; compare exact current 1.21.1 version against YUNG structures, Tectonic and Terralith. No matching public upstream issue report was researched/confirmed; before W4 trial, inspect linked issue/source history and current release, then test generated worlds. |
| 491 | Visual Traveler's Titles | Official Modrinth project `Z6cnZeGU` is a resource pack, not a mod; Minecraft versions include 1.21.1, and it replaces dimension-title visuals. Its metadata has no issue/source URL. Companion Traveler's Titles is a separate client-only mod; official metadata lists 1.21.1 and YUNG's API requirement, and official 1.21.1 NeoForge release 5.1.3 ([companion](https://modrinth.com/mod/travelers-titles/version/2y01mBUy)). The pack is optional and only meaningful with the companion mod; do not put it in server mods. The resource-pack project's terms state it may be modified for personal use but not distributed/reuploaded, so do not bundle it absent permission. Reopen for optional client-side acquisition/ordering and visual smoke test. |


Sources checked: official Modrinth project/version APIs and pages for Repurposed Structures, Visual Traveler's Titles and Traveler's Titles. No issue tracker report was established for rows 490–491; no runtime, dependency-pin change or world-generation test was performed. Worldgen overlap evidence and permission to redistribute the visual resource pack remain limitations/reopen criteria.

### W11 candidate shard 4/4 checkpoint — rows 370–405 (partial)

Date: 2026-11-18. Scope: source/release and upstream-report triage for rows 370–405 of `research/w11-candidate-shard-4.csv`; this is a partial checkpoint, not completion of the assigned shard. No game runtime, client/server launch, world test, or pin/manifest edit was performed.

Rows 370–390 now include row-specific evidence URLs, exact artifact metadata where verified, issue disposition, and reopen criteria. Representative scoped outcomes: KFF historical reports #154/#160/#162 concern older 5.11/5.12 releases, not exact 5.13.0; Lithium #771 is maintainer-confirmed for Create Ponder/NeoForge 21.1.248 and the exact Lithium 0.15.4 tuple; Lithostitched reports #121/#124 point to external datapack/RU Expansion conditions; More Culling #485 varies with NeoForge 21.1.252 versus 21.1.265; Nature's Compass #230 and Nature's Delight #34 remain open/under-specified; Mouse Tweaks #211 was a vanilla bundle false alarm while #150 is unresolved AE2-specific; NetherPortalFix #70 is 26.2 Fabric and not the 1.21.1 NeoForge tuple. Moonlight, MidnightLib, and other consumer reports are explicitly scoped to their older versions or integrations. Additional follow-up corrected earlier Modrinth-only gaps: row 372 Let Me Despawn has exact CF 1.26.11.1 and tracker #79; row 373 distinguishes original Lightspeed from unrelated LightSpeedRe/CF port; row 376 LMFT project identity found but exact release unresolved; row 377 Lodestone CF 1.8.2 and tracker; row 378 Make Bubbles Pop 1.21.1 plus conditional Sound Physics issue #16; row 382 Model Gap Fix's 1.21.1 support is still not proven. Evidence and URLs are row-local in the shard CSV.

Rows 391–405 are now checkpointed with these per-row findings:

| Row | Candidate | Disposition/evidence |
| --- | --- | --- |
| 391 | Nomadic Tents | CurseForge 1.21.1 NeoForge 21.1.0 identified. Open upstream #93 (void on tent entry), #99 (intermittent deconstruction/door teleport, not reproduced by author), #100 (Sable exit/sublevel suggestion) are unresolved transition risks. CurseForge dependency page returned HTTP 403; exact deps/sides remain unverified. |
| 392 | Not Enough Recipe Book | Official CurseForge file `nerb-neoforge-0.6+1.21.1.jar` and linked `SSKirillSS/nerb` repo identified. Search did not surface a matching report, but tracker extraction was incomplete and exact metadata/dependencies remain a blocker; no clean issue claim. |
| 393 | OctoLib | Official source repo is `Octo-Studios/octo-lib`; a third-party listing suggests `OctoLib-NEOFORGE-0.6.3.2+1.21.jar`, but authoritative release/dependencies and full issue review were inaccessible. Do not promote on mirrored evidence alone. |
| 394 | Open Parties and Claims | Exact 0.33.0 1.21.1 NeoForge; client optional/server required, no declared deps. #778's older 0.25.6 Rhino+Modern Industrialization datagen failure was reproduced and fixed by service-loading-order change. #900 confirms Botania mana-burst/claim-protection interaction (may not work or may permit grief); feature test remains if Botania is selected. |
| 395 | Outline N' Stuff – Enchantments bundle | Underlying client visual project and a 1.21.1 NeoForge listing identified, but intake's “bundle” does not resolve exact bundle identity/contents; standalone-vs-bundle duplication remains unresolved. |
| 396 | OverloadedArmorBar | Official project/tracker identified and NeoForge 1.21.1 file name found; exact release metadata and issue dispositions were not fully established. Reopen after inspecting linked tracker and exact artifact. |
| 397 | Particle Core | Exact 0.3.3 client-only artifact and required projects `ordsPcFz`, `hYykXjDp`. Create Dragons Plus #88 reproduces threading error in exact Particle Core version with C2ME alpha/Create airflow/CDP 1.11.2b; CDP maintainer closed as fixed Aug 12, but fixing release/commit remains unspecified. |
| 398 | Patchouli | Exact 1.21.1-93 NeoForge, both sides required. #861 closed by reporter after correcting their book's old NBT recipe schema; #857 remains open for uppercase locale path with exact release, while maintainer says lowercase language/resource paths are expected. |
| 399 | Pillager Caravans | Exact 3.0.1 1.21.1 NeoForge, both sides required, Fragmentum `49C5QgTK` required. No matching version-specific report surfaced in search; test dependency and caravan behavior. |
| 400 | Placebo | Exact 1.21.1-9.9.4 NeoForge optional library. #89 concerns older 9.4.1 plus XPlus AutoFish; maintainer declined that compatibility request. Not a current general blocker. |
| 401 | Platform | Exact 1.4.2 1.21.1 NeoForge, both sides optional. Open #20 Supplier-null report and #22 hanging-sign rendering with Optimized Block Entities; cross-project VanillaBackport #543 reports config read before load on 1.4.1/1.4.2. Risks are scoped to reproductions/integrations. |
| 402 | Player Animator | Exact 2.0.4+1.21.1 NeoForge metadata and optional dependency `aRnIEV0F`; open #181 reports Better Combat cape/torso/armor clipping. Conditional client visual test. |
| 403 | Polymorph | Exact 1.2.0+1.21.1 NeoForge. Open #331 title reports missing recipe button, but reporter found the vanilla chest recipe had been removed by another mod and restored it; not a confirmed Polymorph defect. |
| 404 | Presence Footsteps (NeoForge) | Official CurseForge NeoForge project lists `PresenceFootsteps-1.21.1-1.12.0-beta.1-1.21NeoForge.jar`. Tracker #61 is an open Aug 2025 request for a NeoForge port, predating this beta; file page returned HTTP 403, so metadata/dependencies remain unverified. |
| 405 | PrickleMC | Exact 21.1.11 1.21.1 NeoForge, required both sides, no dependencies; no actionable exact-version report surfaced in the checked official tracker/search (non-exhaustive). |

At the time of this checkpoint, rows 406–463 and 470 remained open; later checkpoints below document subsequent work. For partial/missing sources, per-row `reopen_criteria` calls out the specific artifact, upstream report, dependency or reproduction needed. No `research/candidates.csv`, catalog, manifest, pin or other shard was edited.

### W11 candidate shard 4/4 checkpoint — rows 406–415 (partial)

Date: 2026-11-18. This batch updates per-row release evidence and upstream issue dispositions in the shard CSV. It is not full shard completion. Rows 404 and 408 were both corrected from Modrinth-only lookup misses: Presence Footsteps has an official NeoForge beta artifact and Punchy's official compatibility pages confirm 1.21.1 NeoForge builds.

| Row | Candidate | Disposition/evidence |
| --- | --- | --- |
| 406 | Prism | Official 1.0.11 MC1.21.1 NeoForge client-only artifact verified. Search did not identify a project issue tracker; a Connector report was unrelated. Library should only be included for a selected consumer. |
| 407 | Project: Vibrant Journeys | Official 7.0.9 MC1.21.1 NeoForge, both sides, no deps. Changelog is upload note only; no issue-by-issue review completed; evaluate worldgen overlap. |
| 408 | Punchy | Official project/compatibility pages confirm 1.21.1 NeoForge builds; exact file/dependencies and upstream report dispositions remain open. First-person/weapon animation overlap requires testing. |
| 409 | Puzzles Lib | Official 21.1.66 MC1.21.1 NeoForge optional library. No matching confirmed blocker surfaced in checked tracker/search; crash logs listing the library are not causal. |
| 410 | Quark | Official 4.1-488 MC1.21.1 NeoForge requires Zeta. #5663 startup crash is Quark 4.1-482, so historical/nearby evidence only; verify exact current pair. |
| 411 | Reese's Sodium Options | Official 2.2.4 client-only; Sodium required, Sodium Options API/YACL optional. #172 concerns Reese 2.2.0 + Sodium 0.8.12-beta.2 + API 1.0.10; not proof exact 2.2.4 failure. |
| 412 | Regions Unexplored | Official 0.6.3 1.21.1 NeoForge requires Nature's Spirit. #66 worldgen hang used older RU beta4 and Lithostitched 1.6.3, unlike candidate releases; test exact pair if both included. |
| 413 | Relics | Official CurseForge lists `relics-1.21.1-0.12.11.jar` (2026-10-27 search listing), correcting Modrinth-only false negative. Exact file/dependencies/issues remain unresolved; row 469 Reliquified Artifacts is a separate compatibility addon, not a duplicate, and its parent tuple still needs verification. |
| 414 | Resourceful Lib | Official 3.0.12 NeoForge 1.21.1. Forestry CE #448 mentions it but attribution in discussion points to Bumblezone; not confirmed library defect. |
| 415 | Resourceful Config | Official 3.0.11 NeoForge 1.21–1.21.1; no confirmed matching blocker in checked tracker/search, not proof of no issues. |

Rows 416–463 and 470 were subsequently researched in the next checkpoint below. Certain CF artifact/dependency pages are blocked to this fetcher (HTTP 403); candidate-level unresolved metadata and report limits remain explicit in the row CSV's reopen criteria. No runtime/pin or unrelated shard edits were made.

### Additional identity-resolution checkpoint — rows 464–469

Discovery identified five shorthand candidates through official CurseForge project pages: Chunk Sending, Client Crafting, Fast Async World Save, Recipe Essentials, and Reliquified Artifacts. Their shard rows now carry distinct per-candidate purpose/risk and precise reopen criteria. No exact 1.21.1 NeoForge artifact/dependency/issues were verified; Fast Async World Save is specifically held for heightened save-integrity verification. Do not treat these discovery snippets as verified compatibility. Row 466 (`data`) remains unidentifiable: intake Pastebin line 254 provides no title/author/project URL/context, so no unique source can be safely attributed. Sources are cited per row in `research/w11-candidate-shard-4.csv`. No runtime or pin changes.

### YUNG-related candidate dispositions — rows 471–489

These 19 rows are not generic candidate leads: `research/yung.md` provides a project-by-project feature/overlap disposition, and where applicable exact 1.21.1 NeoForge release URL/version. Mapping: 471 Paxi; 472 Ribbits; 474 Traveler's Titles; 475 YUNG's API; 476–489 YUNG's Better Caves, Better Desert Temples, Better Dungeons, Better End Island, Better Jungle Temples, Better Mineshafts, Better Nether Fortresses, Better Ocean Monuments, Better Strongholds, Better Witch Huts, Bridges, Cave Biomes, Extras, Menu Tweaks, respectively. Row 473 The First City is excluded because its author says not to use on SMP and Modrinth has no matching 1.21.1 NeoForge result (`research/yung.md`). The detailed table states candidate-specific purpose and overlap gates; it explicitly does not claim exact JAR/source inspection, runtime compatibility, loot/worldgen behavior, or performance. Those remain reopen/test conditions. Exact version and dependency declarations are preserved in `research/w11-candidate-shard-4.csv`; public upstream issue review remains incomplete for this set and must be done before promotion. No manifest changes or runtime tests.

### W11 candidate shard 4/4 checkpoint — rows 416–470 (partial; metadata/issues still open)

Date: 2026-11-18. This checkpoint records official release/source searches and report dispositions where retrieved. It is not a runtime compatibility verdict and does not complete the shard. Full per-row evidence URLs, limitations, and reopen criteria are in `research/w11-candidate-shard-4.csv`.

| Row | Candidate | Disposition/evidence and remaining boundary |
| --- | --- | --- |
| 416 | Right Click Harvest | Official CF 4.7.1+1.21.1 NeoForge exists, correcting a Modrinth-only false negative; exact artifact deps and issue review remain open. |
| 417 | Sable | Exact 2.0.6+mc1.21.1; open #1645 Artifacts Mimic physics crash and #1653 Embeddium/Veil-Sodium conflict, both without comments. Avoid those pairings until resolved. |
| 418 | Searchables | Exact client-only 1.0.2 release; no matching report surfaced in checked search; library only for a selected consumer. |
| 419 | Simple Datapacks | Exact 2.9.1 covers 1.21.1; no open report seen, but a historical tracker issue was not reviewed; test exact datapack workflow. |
| 420 | Sinytra Connector | Exact beta.17 bridge; per-mod only. Connector #2300 Jankson/owo module issue and Extras #89 Soulbound Turn Battle crash are specific conditional reports. |
| 421 | Sodium | Exact 0.8.13 client-only and already the pack's exact Sodium pin; do not stage a duplicate. #3791 was server misuse of 0.8.12-beta.2, closed invalid/not planned; #3908 dev-only. |
| 422 | Sodium Extra | Exact 0.9.5 client-only requires Sodium; same request also occurs at `research/candidates.csv` row 187, so resolve as one candidate rather than duplicate jars. #586 duplicate config package traced to Radium's bundled NanoLiveConfig, not Sodium Extra alone. |
| 423 | Sophisticated Backpacks | Exact 3.26.21.2249 requires Core. Thirst Was Taken 2 #61 implicated this build with Core 1.5.35; addon maintainer says fixed, but fixed addon version must be checked. |
| 424 | Sophisticated Core | Exact 1.5.38.2484; no exact blocker established. Include only with consumer and test exact pair. |
| 425 | Sophisticated Storage | Exact 1.6.19.2234 requires Core. #839 lacks version/causal evidence; inspect full issue and test saved storage load. |
| 426 | Sophisticated Storage Create Integration | Exact 0.1.23.246; requires storage/Create chain. Issue review incomplete; conditional integration only. |
| 427 | Sophisticated Storage In Motion | Exact 0.10.38.395; requires Storage/Create. No matching report established; conditional integration. |
| 428 | Sound Physics Remastered | Exact 1.5.2 beta client. #321 concerns 1.5.1 + WorldEditCUI, not exact build. |
| 429 | Sparse Structures | Official CF 3.0 NeoForge 1.21.1 file exists; exact dependencies/issue disposition remain unresolved. |
| 430 | Spice of Life: Carrot Edition | Official CF 1.21.1 file exists; JEI/EMI tracker report found but status/thread outcome not yet retrieved. |
| 431 | Streams Reflowing | Official CF 2.17.5 NeoForge 1.21.1 artifact identified; no separate tracker surfaced; test rivers with selected terrain mods. |
| 432 | Structory | Official 1.3.17; surfaced Structory Towers/Structurify reports are separate projects, not attributable to base mod. Exact sides/deps/issue review remain open. |
| 433 | Structure Essentials | Official CF 5.1 artifact for 1.21.1 NeoForge; dependency/side and tracker dispositions unresolved. |
| 434 | Structure Generation Improver | Official project pages confirm NeoForge 1.21.1; exact release/tracker not resolved. Strong worldgen overlap requires new-world testing. |
| 435 | SuperMartijn642's Config Library | Official 1.1.8 MC1.21 release; no matching report found in checked search. Library only if a consumer requires it. |
| 436 | Supplementaries | Candidate's Modrinth 4.1.1 conflicts with repository 1.21.1 branch's 3.9.9; artifact/source identity unresolved. Several open rendering/integration reports are pairing-specific, not blanket blockers. |
| 437 | TCD Commons API | Only project slug identified; no authoritative target artifact, source, dependency chain, or tracker verified. |
| 438 | Tax' Tree Giant | Project slug identified; exact official 1.21.1 NeoForge artifact/support remains unresolved. |
| 439 | Tectonic | Exact 3.0.28; #516 Terralith biome scale, #378 1.21.1 shores, #509 older Nature's Spirit surface rule indicate conditional terrain interactions. |
| 440 | Terralith | Exact 2.6.2; open #262 concerns missing world-type options, not general terrain generation. |
| 441 | Terraphilic | Candidate 1.2.0 found; side/issues metadata unresolved; test only with chosen terrain stack. |
| 442 | Tidal Towns | Candidate 2.0+mod; creator pages direct support to Discord, no GitHub tracker found; exact file metadata and structure overlap remain open. |
| 443 | Tips | Exact 21.1.3 requires Prickle/Bookshelf; open generic “stopped working” and inventory-loop reports not tied to exact release. |
| 444 | Toast Control | Exact 9.0.1; no matching report surfaced in checked tracker search. |
| 445 | Towns and Towers | Exact 1.13.11; release notes fix snowy-taiga village crash; spacing with other structure packs still needs world test. |
| 446 | TrashSlot | Exact 21.1.11 requires Balm; issue review incomplete; destructive client workflow needs deliberate test. |
| 447 | UniLib | Exact 1.2.1+1.21.1 artifact; tracker identified but not fully reviewed; only include for a consumer. |
| 448 | Valhelsia Core | Exact 1.1.4; Sodium #3264 is Bone Piles rendering interaction on loader 21.1.209, not standalone Core failure. |
| 449 | VanillaBackport | Exact 1.2.2; #543 config-before-load report with Platform 1.4.x and older #474/#418 are conditional integration risks. |
| 450 | Vein Mining | Official CF beta `5.0.0-beta.2+1.21` listed for NeoForge 1.21.1; distinct from similarly named VeinMiner. File metadata/tracker still open. |
| 451 | Visual Workbench | Exact 21.1.2; changelog includes EMI/JEI and generated-table fixes; exact issue outcomes unreviewed. |
| 452 | When Dungeons Arise | Exact 2.1.68 server-side. No matching confirmed crash; official tracker result was unrelated advancement report; structure overlap remains. |
| 453 | Seven Seas | Exact 1.0.4 1.21.1 artifact found; dedicated addon tracker and dependencies unresolved; separate ocean density concern. |
| 454 | WITS | Exact `1.3.1+1.21-neoforge` says 1.21, not explicitly 1.21.1; support remains unverified until publisher metadata confirms. |
| 455 | WorldWeaver | Intake Modrinth slug has no exact target file. Similar CF WorldWeaver: New Dawn 21.0.31 is not proven same project; do not transfer reports absent identity proof. |
| 456 | WunderLib | Intake slug unresolved; separate WunderLib: New Dawn 21.0.11 exists for 1.21.1. Cross-project #27 Nether biome report is tentatively attributed to WorldWeaver; lineage mismatch remains. |
| 457 | XP From Harvest | Official 1.3.0 filename targets NeoForge 1.21.0, not confirmed 1.21.1; do not count as target-supported absent author confirmation. |
| 458 | XP Tome | Exact v2.4 candidate and official tracker identified; issue outcomes and exact dependency/side confirmation remain open. |
| 459 | Xaero's Minimap | Exact 26.6.0 NeoForge 1.21.1 is already the pack pin; no duplicate jar. Official CF tracker exists, matching issue outcomes not checked. |
| 460 | Xaero's World Map | Exact 1.47.0 is already the pack pin; no duplicate jar. Official tracker found, matching issue outcomes not checked; optional Minimap pairing. |
| 461 | Yeetus Experimentus | Exact 87.0.0 lists NeoForge/MC1.21, not specifically 1.21.1; support unresolved, client-side experimental flags need validation. |
| 462 | YACL | Official 3.8.2+1.21.1 NeoForge exists; intake's exact version unpinned. Sodium Extra #586 was Radium duplicate package, not YACL. |
| 463 | Zeta | Exact 1.1-40 required by Quark. #83 is a 1.21.1 startup report; adjacent Quark reports involve older versions or third-party mods, not blanket Zeta defects. |
| 470 | spark | Exact 1.10.124 NeoForge 1.21.1 is already the pack pin and duplicates direct-link candidate `research/candidates.csv` row 160; do not stage a second jar. #523 closed not planned concerned Fabric + older 1.10.109; no exact current-build issue established. |

**Audit boundary:** Rows 416–470 now have candidate-specific notes, but issue review or exact metadata is still incomplete where each row says so. The remaining assigned high-priority gap is exact source/artifact and matching upstream-report disposition for unresolved rows, not a declaration of compatibility. CF 403s and failed public API fetches are explicitly recorded, never treated as proof of absence. No client/server runtime, worldgen, multiplayer, performance tests, pin edits, or manifest edits were performed.
