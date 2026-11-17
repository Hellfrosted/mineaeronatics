# Candidate audit batch 05

Date: 2026-11-16

## Create: Bits 'n' Bobs

- **Artifact/source:** Source `gradle.properties` identifies version 2.3.5 for Minecraft 1.21.1, NeoForge 21.1.236+, and Create 6.0.10.
- **Purpose:** Decorative and mechanical Create additions.
- **Dependencies/overlap:** The build lists Create, Ponder, Flywheel, Registrate, JEI, and optional integrations including CC: Tweaked, Create Connected, Slice & Dice, Create Encased, and others. It overlaps with the pack's broad Create decoration/addon layer, so recipes and registry clutter need checking rather than assuming harmlessness.
- **License:** MIT.
- **Disposition:** **Recommend experimental promotion after artifact pinning.** The source target matches the pack. Test loading with the current Create addon set and inspect duplicate/overlapping decorative blocks.
- **Sources:** [repository](https://github.com/Aztech-Modding/Create-Bits-n-Bobs), [`gradle.properties`](https://github.com/Aztech-Modding/Create-Bits-n-Bobs/blob/main/gradle.properties), [README](https://github.com/Aztech-Modding/Create-Bits-n-Bobs/blob/main/README.md).

## WeightWorks

- **Artifact/source status:** The obvious GitHub repository `sam-mcgrath123/WeightWorks` is empty. A separate repository named `Create-Aeronautics-Weightworks` exists, but it does not expose usable source or release documentation in the accessible repository.
- **Purpose from candidate name:** Expected to alter Copycats mass for Aeronautics physics.
- **Disposition:** **Hold pending exact artifact/source evidence.** Do not promote based on the name alone; mass/physics patches can materially change flight behavior and require exact version matching.
- **Sources:** [empty repository](https://github.com/sam-mcgrath123/WeightWorks), [related repository](https://github.com/GWStudios-YT/Create-Aeronautics-Weightworks).

## Copycats+ Additions

- **Artifact/source:** Source `gradle.properties` identifies version 1.5.1 for Minecraft 1.21.1 and NeoForge, with project IDs for CurseForge and Modrinth.
- **Purpose:** Adds corner slopes, inner/outer corner slope layers, wall-mounted slope layers, per-block roof texture rotation, and Sable physics block-property data.
- **Dependencies:** Requires Create and Copycats+. Sable and Sable Beyond integrations are optional; the source pins tested Copycats+ and Sable ranges.
- **License:** MIT.
- **Overlap:** It is additive to Copycats+, not a replacement. It may overlap visually with other slope/decoration candidates but has a distinct registry scope.
- **Disposition:** **Recommend experimental promotion after exact release pinning.** Test Copycats+ material application, contraption movement, Sable mass/buoyancy, and multiplayer persistence.
- **Sources:** [repository](https://github.com/Agent772/create-copycat-plus-additions), [`gradle.properties`](https://github.com/Agent772/create-copycat-plus-additions/blob/main/gradle.properties), [README](https://github.com/Agent772/create-copycat-plus-additions/blob/main/README.md).
