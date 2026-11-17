# Candidate audit batch 04

Date: 2026-11-16

## All The Leaks

- **Artifact:** Source repository `1.21.x` branch; `gradle.properties` identifies `alltheleaks` version `1.1.16+1.21.1-neoforge`, Minecraft `[1.21.1,1.21.2)`, and NeoForge minimum `21.1.195`.
- **Purpose:** Applies targeted memory-leak fixes to Minecraft, NeoForge, and other mods; it is not an FPS renderer or generic garbage collector.
- **Important behavior:** The source contains explicit incompatibility/version gates for mods whose underlying leaks have been fixed upstream. This makes its usefulness dependent on the exact versions in the pack and means it should be retested after upgrades.
- **License:** MIT in the source metadata and README.
- **Disposition:** **Recommend experimental promotion.** It matches the pack's Minecraft/NeoForge target and addresses long-session stability, but should be tested with the current mod set for false positives and leak-fix conflicts. Record it as a stability aid, not a guaranteed performance improvement.
- **Sources:** [repository](https://github.com/pietro-lopes/AllTheLeaks), [`gradle.properties`](https://github.com/pietro-lopes/AllTheLeaks/blob/1.21.x/gradle.properties), [README](https://github.com/pietro-lopes/AllTheLeaks/blob/1.21.x/README.md).

## Create: MoreFix

- **Artifact/source:** GitHub source identifies current published release `1.5.15`, Minecraft 1.21.1, NeoForge `21.1.228+`, Java 21, and Create `6.0.10`.
- **Purpose:** Adds Create building improvements and compatibility fixes for Create Deco, Copycats, Create Encased, Steam 'n' Rails, Forgematica, Sable, and Create: Simulated.
- **Overlap:** It overlaps with several Copycats/Create Deco integration candidates, but its source describes conditional registration and compatibility adapters rather than a replacement for those mods.
- **Risk/evidence:** The project is actively developed and calls itself beta. The README reports 18,842 functional assertions plus dedicated-server/world-loading checks for its supported combinations. The source does not provide a normal Gradle build, so reproducing the artifact locally is less straightforward.
- **License:** MIT.
- **Disposition:** **Recommend experimental promotion only after exact artifact pinning.** It is a strong candidate for this pack's Copycats/Create Deco/Sable stack, but the CurseForge artifact and dependency file must be pinned before adding it. Test dedicated-server loading, schematic paste, Copycats materials, and moving docking ports.
- **Sources:** [repository](https://github.com/MontiSIk/create-morefix), [README](https://github.com/MontiSIk/create-morefix).
