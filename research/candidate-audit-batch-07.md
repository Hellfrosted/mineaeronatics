# Candidate audit batch 07

Date: 2026-11-16

## Euphoria Patches

- **Artifact:** Euphoria Patcher `1.10.5-r5.9.3-neoforge`, Minecraft 1.21.1; Modrinth release `QMsRXtSJ`.
- **Purpose:** Client-side add-on/patcher for Complementary Reimagined and Complementary Unbound shaders. It is not a general shader engine or gameplay mod.
- **License/dependencies:** MPL-2.0; the exact release declares no loader dependencies, but the project requires an external Complementary shader pack to provide the target features.
- **Disposition:** **Hold outside the core manifest.** It may be offered as an optional client visual component, but it does not belong in the server archive and should not be treated as useful without a compatible Complementary shader pack and shader-loader setup.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/euphoria-patches), [Modrinth release](https://api.modrinth.com/v2/project/euphoria-patches/version/QMsRXtSJ), [source repository](https://github.com/EuphoriaPatches/EuphoriaPatcher).

## Resourcify

- **Artifact:** Resourcify `1.8.7 [1.21.1-neoforge]`, client-only; Modrinth release `5KyUPNjh`.
- **Purpose:** In-game browser/updater for resource packs, data packs, and shaders from Modrinth and CurseForge.
- **Dependencies/license:** Requires Kotlin for Forge; licensed LGPL-3.0-only. It is client-only and has no server role.
- **Overlap/risk:** It overlaps with launcher/pack-management workflows rather than gameplay mods. In a curated pack it can permit users to install unreviewed content in-game, so it should be optional rather than part of the reproducible baseline.
- **Disposition:** **Hold as optional client utility.** Do not include in the server archive or rely on it for pack distribution.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/resourcify), [Modrinth release](https://api.modrinth.com/v2/project/resourcify/version/5KyUPNjh), [source repository](https://github.com/DeDiamondPro/Resourcify).

## Create: Copyfoxes

- **Artifact:** Copyfoxes 2.1.0, NeoForge, Minecraft 1.21.1; Modrinth release `iJDWyDsS`.
- **Purpose:** Adds variable-geometry copycat blocks and smaller/adjustable copycat shapes.
- **Compatibility concern:** The project description references the legacy Create 0.5.1 + Copycats 2.2.1 ecosystem despite publishing a 1.21.1 release, and Modrinth reports all-rights-reserved licensing with AI-generated code/content disclosure. This requires exact runtime validation against Create 6/Copycats+ 3.
- **Disposition:** **Hold pending compatibility test and license review.** It is not safe to add merely because a 1.21.1 file exists.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-copyfoxes), [Modrinth release](https://api.modrinth.com/v2/project/create-copyfoxes/version/iJDWyDsS).

## Aeronautics Military Structures

- **Artifact:** Aeronautics Military Structures 0.0.2, NeoForge, Minecraft 1.21.1; Modrinth release `mCrajMfp`.
- **Purpose:** Adds ready-made Create/Aeronautics vehicles and structures: plane, truck, SUV, helicopter, and related vehicles.
- **Dependencies:** Exact release requires Create, Create Propulsion: Simulated, Hot's Aerostuff, Create Aeronautics, Create: Diesel Generators, Sable, Steam 'n' Rails, and Copycats+.
- **Disposition:** **Recommend experimental promotion after dependency pinning.** It is highly relevant but has a large dependency surface and very low project maturity/download history. Test structure placement, all vehicle assemblies, and dedicated-server/client synchronization.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aeronautics-military-structures), [Modrinth release](https://api.modrinth.com/v2/project/aeronautics-military-structures/version/mCrajMfp).
