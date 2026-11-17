# Candidate audit batch 11

Date: 2026-11-16  
Scope: the next ten ledger candidates after batch 10 (ledger rows 157–166), selected in ledger order. The audit uses primary Modrinth project/release records, downloaded official Modrinth artifacts, and official source repositories/license files. **No pack files were modified.**

## Recommendation summary

- **Recommend experimental promotion after dependency/runtime checks:** Observable.
- **Retain as an existing experimental utility, runtime-gated:** spark; ServerCore; TrashSlot.
- **Hold outside the baseline:** Long NBT Killer; Streamotes; Trash Cans; Vanilla Backport.
- **Hold pending exact primary evidence:** Shtreimel Sable Server Utility; Geophilic Backport + Vanilla Backport Compact.

## Observable

- **Exact artifact:** Modrinth project `VYRu7qmG`, release `f8lSH3bs`, version `5.4.4+neoforge`, file `observable-5.4.4.jar`; SHA-512 `e594ed3a4a211158db1282202a48ded9b824d2f326e985d86116ad1709b6111cf41eba3f6ad9a4a84a8053bc8a641f955c1d4090b5776bfb9448580c26816185`.
- **Purpose/compatibility:** Observable is a server-lag inspection tool. The release is declared required on both client and server and targets NeoForge 1.21.1. The jar requires NeoForge `>=21.0`, Architectury API `>=8`, and Kotlin for Forge `>=1.11.0` (the Kotlin dependency is present in the jar metadata as a commented optional-looking block, while Modrinth declares Kotlin and Architectury as required; resolve this discrepancy at startup).
- **Dependencies/overlap:** Kotlin for Forge is already in the pack; Architectury is not. Observable complements rather than duplicates spark: Observable is an in-world lag visualizer, while spark provides profiling/health commands. It should be evaluated alongside, not instead of, spark.
- **License/source:** MPL-2.0 in Modrinth and the official `tasgon/observable` repository. The repository's license file confirms Mozilla Public License 2.0.
- **Disposition:** **Recommend experimental promotion after adding/pinning Architectury API and validating the dependency discrepancy.** Test client/server startup, lag visualization on Create contraptions and Aeronautics sub-levels, and whether its instrumentation affects tick time or render performance.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/VYRu7qmG), [release](https://api.modrinth.com/v2/version/f8lSH3bs), [artifact](https://cdn.modrinth.com/data/VYRu7qmG/versions/f8lSH3bs/observable-5.4.4.jar), [official source/license](https://github.com/tasgon/observable).

## spark

- **Exact artifact:** Modrinth project `l6YH9Als`, release `v5qtqRQi`, version `1.10.124-neoforge-1.21.1`, file `spark-1.10.124-neoforge.jar`; SHA-512 `f86ce34f2759c69df82578c397ff55b666c84626229a98f598458b960c21b38c95d6bfef4772af7f963c4f4868e5e2d9aef6b99c1d51bab55bf45e0e6e6b5ed4`.
- **Purpose/compatibility:** Official documentation describes CPU profiling, memory/heap inspection, GC monitoring, TPS/health reporting, and command-driven diagnostics. Modrinth marks client and server optional; the NeoForge jar requires NeoForge `>=20` and has no mod dependencies. This exact artifact is a manually backported 1.21.1 build, so profiler command and async-profiler behavior should be checked on the pack's Java/runtime combination.
- **License/source:** GPL-3.0-only; official source is `lucko/spark`, whose repository contains the GPL license.
- **Disposition:** **Retain the existing manifest entry as the pack's primary diagnostic utility; runtime-gate only.** Keep it available on the server and use it to measure Sable/Create tick cost, C2ME interactions, worldgen, and backup windows. It is complementary to Observable, not a reason to add duplicate profilers blindly.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/l6YH9Als), [release](https://api.modrinth.com/v2/version/v5qtqRQi), [artifact](https://cdn.modrinth.com/data/l6YH9Als/versions/v5qtqRQi/spark-1.10.124-neoforge.jar), [official source/license](https://github.com/lucko/spark).

## Long NBT Killer

- **Exact artifact:** Modrinth project `rWOcJQI6`, release `tT7Jlien`, version `NeoForge-1.21.3-1.0.0`, file `LongNBTKiller-NeoForge-1.21.3-1.0.0.jar`; SHA-512 `2ae78186dea87f9d407a3d8454524ea42986399b2cf2eb9cba51d371faf2735373d20702e4ca18f2ec62e37f806bf92a8fa713ca210c29d287a81271907e9296`.
- **Purpose/compatibility:** The official description is narrowly defensive: prevent crashes caused by deeply nested NBT. The only exact release returned is explicitly named for NeoForge 1.21.3, not 1.21.1. Its metadata uses loader version `[4,)` and does not provide a 1.21.1 Minecraft dependency, which is not sufficient evidence for this pack's 1.21.1 baseline.
- **Dependencies/licensing:** No declared mod dependencies. The artifact and Modrinth use the Nova Relay License 1.0; the official repository license is custom and must not be treated as an open-source license.
- **Disposition:** **Hold outside the 1.21.1 baseline; do not promote a 1.21.3-only artifact as a compatibility fix.** Revisit only if the author publishes an exact 1.21.1 NeoForge release or source evidence demonstrates compatibility. If later tested, use malformed/deep-NBT fixtures and confirm it does not mask data-corruption problems.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/rWOcJQI6), [release](https://api.modrinth.com/v2/version/tT7Jlien), [artifact](https://cdn.modrinth.com/data/rWOcJQI6/versions/tT7Jlien/LongNBTKiller-NeoForge-1.21.3-1.0.0.jar), [official source/license](https://github.com/Nova-Committee/LongNbtKiller).

## Streamotes

- **Exact artifact:** Modrinth project `IAJz3K09`, release `cfEBcwJi`, version `1.2.15+1.21`, file `streamotes-NEOFORGE-1.2.15+1.21.jar`; SHA-512 `ac7b6ffbf326cc9d4e8c31de6b4c5a7c26e246ffbf2b061150b28996071f3d832ba90bf3f0184151e6df2021bdf4a274e3b4a785a2a8a7b77063b77a468b267d`.
- **Purpose/compatibility:** Adds Twitch/BTTV/FFZ/7TV emote integration. The jar targets Minecraft `[1.21,1.21.2)`, NeoForge `>=21.0.167`, and requires YetAnotherConfigLib v3. Modrinth declares client required and server optional; it is therefore a client-facing chat utility, not a server gameplay dependency.
- **Dependencies/overlap:** YACL is not currently established in the pack and must be pinned separately if this is ever tested. It has no meaningful Create/Aeronautics overlap, but network/chat privacy and external-service behavior deserve operator review.
- **License/source:** Modrinth and the jar say All Rights Reserved. No source URL is exposed by the Modrinth project; the linked issues repository does not establish redistribution permission.
- **Disposition:** **Hold outside the reproducible baseline pending explicit redistribution permission and an offline/failure-mode review.** Do not ship it merely because the artifact loads on 1.21.1; the license and external emote-service behavior are unresolved.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/IAJz3K09), [release](https://api.modrinth.com/v2/version/cfEBcwJi), [artifact](https://cdn.modrinth.com/data/IAJz3K09/versions/cfEBcwJi/streamotes-NEOFORGE-1.2.15%2B1.21.jar), [official issue repository](https://github.com/XspeedPL/Streamotes/issues).

## ServerCore

- **Exact artifact:** Modrinth project `4WWQxlQP`, release `6N9hXiRa`, version `1.5.19+1.21.1`, file `servercore-neoforge-1.5.19+1.21.1.jar`; SHA-512 `55b97df4cc46f52db85b96487188d73c62d511229d98859991c115414c5f1ab37f2f40a0f2edb5692220aa94d6c48b392b0a2d8593b3c3381b1fcbde2a728c8f`.
- **Purpose/compatibility:** Official documentation describes server optimizations for chunk ticking, mob spawning, item frames, lag spikes, and configurable entity processing. The release requires Minecraft `[1.21,)` and NeoForge `[20.2.86,)`, is server-only in Modrinth metadata, and has no declared mod dependencies. Its README says behavior-changing options are disabled by default, but configuration can materially alter gameplay.
- **Overlap/risk:** The current pack already contains this exact entry. It overlaps the performance surface of ModernFix, Lithium, C2ME, and Chunksmith; do not enable aggressive ServerCore options without measuring tick behavior and entity/AI correctness.
- **License/source:** MIT; official source is `Wesley1808/ServerCore`.
- **Disposition:** **Retain the existing entry, but keep it runtime-gated and configuration-reviewed.** Establish a documented baseline before changing ServerCore settings; test Aeronautics moving sub-levels, Create contraptions, mobcaps, chunk generation, and dedicated-server shutdown/restart.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/4WWQxlQP), [release](https://api.modrinth.com/v2/version/6N9hXiRa), [artifact](https://cdn.modrinth.com/data/4WWQxlQP/versions/6N9hXiRa/servercore-neoforge-1.5.19%2B1.21.1.jar), [official source](https://github.com/Wesley1808/ServerCore).

## Shtreimel Sable Server Utility

- **Primary-source status:** No exact Modrinth project/release or official source repository was found for the named candidate. Modrinth search returned no exact project, and the available official GitHub repository search found no matching source.
- **Compatibility/dependencies:** The candidate's Minecraft/NeoForge version, Sable/Aeronautics dependency range, side declaration, features, and interaction with the pack's server utilities cannot be verified without the exact artifact.
- **Licensing:** No artifact or authoritative license text was verified.
- **Disposition:** **Hold pending an exact primary artifact or official source.** Do not infer identity from similarly named Sable/Aeronautics projects or from a modpack listing.
- **Primary sources searched:** [Modrinth search](https://api.modrinth.com/v2/search?query=Shtreimel%20Sable%20Server%20Utility&limit=10), [GitHub repository search](https://api.github.com/search/repositories?q=Shtreimel+Sable).

## TrashSlot

- **Exact artifact:** Modrinth project `vRYk0bv7`, release `HY8Ybozd`, version `21.1.11+neoforge-1.21.1`, file `trashslot-neoforge-1.21.1-21.1.11.jar`; SHA-512 `4d3b7e5a103829d4cc5adafa18e05071f59ed1eb16ef198890b615e000aaa2d8447f9651a60c981886cbeb137c96abace32e235527f9d818b06ff7ae473d9cd2`.
- **Purpose/compatibility:** Adds a draggable trash slot to inventory screens. The exact jar requires Minecraft `[1.21,)`, NeoForge `[21-beta,)`, and Balm `[21.0.39,)`, on both sides. The current pack already contains the exact TrashSlot release and Balm `21.0.67`.
- **Overlap/risk:** It overlaps functionally with Trash Cans only at the “void an item” outcome; TrashSlot is an inventory-screen convenience and does not add world blocks, fluid voiding, or energy voiding. The release fixes a crash when pressing Delete over an invalid slot; still test keybind conflicts and accidental deletion policy.
- **License/source:** All Rights Reserved. The official permissions page, not an open-source license, governs redistribution. Official source is `TwelveIterations/TrashSlot`; its repository also contains an All Rights Reserved license.
- **Disposition:** **Retain the existing experimental entry, subject to the author's permissions terms and a client GUI regression test.** Do not describe it as freely redistributable; verify the T key/Delete behavior and inventory-screen compatibility with JEI/EMI and the pack's keybinds.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/vRYk0bv7), [release](https://api.modrinth.com/v2/version/HY8Ybozd), [artifact](https://cdn.modrinth.com/data/vRYk0bv7/versions/HY8Ybozd/trashslot-neoforge-1.21.1-21.1.11.jar), [official source](https://github.com/TwelveIterations/TrashSlot), [permissions](https://mods.twelveiterations.com/permissions).

## Trash Cans

- **Exact artifact:** Modrinth project `4QrnfueM`, release `TbzPls06`, version `1.1.2-neoforge-mc1.21`, file `trashcans-1.1.2-neoforge-mc1.21.jar`; SHA-512 `77596fa36ed03564bdd290871d4987f8e7b24a626de99b1e23536a00e6400d0c6d4a6c528462338c88554817e7963308b0be97d1a2d55c9c138083a54ca2f36c`.
- **Purpose/compatibility:** Adds item, fluid, energy, and ultimate trash cans. The jar targets Minecraft `[1.21,1.21.2)`, NeoForge `>=21.0.78-beta`, and requires SuperMartijn642's Core Lib `[1.1.24,1.2.0)` plus Config Lib `[1.1.6,)`; Mekanism is optional. Those required libraries are not currently present in the pack.
- **Overlap/risk:** It is broader than TrashSlot and can irreversibly void fluids, gases, and energy. The 1.1.2 changelog fixes item-slot decrement behavior; earlier releases addressed deleted-item recovery and Mekanism gas interaction. Any promotion needs explicit operator policy and config review, especially for nuclear waste.
- **License/source:** All Rights Reserved in Modrinth and the jar. Official source is `SuperMartijn642/TrashCans`; no permissive redistribution license was verified.
- **Disposition:** **Hold outside the baseline pending redistribution permission and dependency-chain audit.** If cleared, test only in a disposable world, verify recovery/config behavior, and document that it is not equivalent to the safer client-only TrashSlot utility.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/4QrnfueM), [release](https://api.modrinth.com/v2/version/TbzPls06), [artifact](https://cdn.modrinth.com/data/4QrnfueM/versions/TbzPls06/trashcans-1.1.2-neoforge-mc1.21.jar), [official source](https://github.com/SuperMartijn642/TrashCans).

## Vanilla Backport

- **Exact artifact:** Modrinth project `6xwxDTgf`, release `mGS7BxD4`, version `1.2.2`, file `VanillaBackport-neoforge-1.21.1-1.2.2.jar`; SHA-512 `89b0fbe66fb26cbc74d8ba55d2e6c76ea9652a0812582a955b1f32604a1d033f2be59f06df7cd4232520b8edba6074ac724525136d5ceaa1cfce88a53ab7d9`.
- **Purpose/compatibility:** Backports modern Minecraft features and requires Platform `[1.4,)`, NeoForge `[21.1,)`, and Minecraft `[1.21.1,)` on both sides. The artifact is approximately 64 MB and the current pack does not contain Platform. Its feature surface is very broad and may overlap vanilla 1.21.1 content, Create integrations, and other backport/compat candidates.
- **Dependencies/licensing:** Platform is required and would need a separate exact audit. Modrinth identifies a custom `VBL` license; the official repository license is “Vanilla Backport License 1.0” and All Rights Reserved, not a conventional open-source license.
- **Disposition:** **Hold outside the 1.21.1 baseline; do not add a broad backport whose target version is already the pack's native Minecraft version.** Only revisit for a specifically needed feature, with Platform and every compatibility addon audited and redistribution terms confirmed.
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/6xwxDTgf), [release](https://api.modrinth.com/v2/version/mGS7BxD4), [artifact](https://cdn.modrinth.com/data/6xwxDTgf/versions/mGS7BxD4/VanillaBackport-neoforge-1.21.1-1.2.2.jar), [official source/license](https://github.com/ItsBlackGear/VanillaBackport).

## Geophilic Backport + Vanilla Backport Compact

- **Primary-source status:** No exact Modrinth project/release or official source repository was verified for the named compatibility candidate. Modrinth has separate projects for Geophilic and Geophilic Backport, but neither search result identifies the exact “Geophilic Backport + Vanilla Backport Compact” artifact from the ledger row. GitHub repository search likewise returned no exact source.
- **Compatibility/dependencies:** The candidate's exact worldgen patch, supported Geophilic/Vanilla Backport versions, loader, side, and interaction with the pack's other worldgen mods cannot be established. This is especially important because Vanilla Backport itself is currently held.
- **Licensing:** No exact artifact or authoritative license text was verified.
- **Disposition:** **Hold pending an exact primary artifact/source; do not infer compatibility from the standalone Geophilic or Geophilic Backport projects.** If found, test fresh-world biome placement and existing-world safety before promotion.
- **Primary sources searched:** [Modrinth search](https://api.modrinth.com/v2/search?query=Geophilic%20Backport%20Vanilla%20Backport%20Compact&limit=10), [Geophilic project search](https://api.modrinth.com/v2/search?query=Geophilic&limit=10), [GitHub repository search](https://api.github.com/search/repositories?q=Geophilic+Backport+Vanilla+Backport+Compact).

## Batch conclusion

**The actionable performance candidates are Observable, spark, and ServerCore, but Observable needs Architectury and runtime validation while spark and ServerCore are already present. The storage candidates are not automatic additions: TrashSlot is already present under an All Rights Reserved permissions regime, while Trash Cans is held because it adds irreversible world utilities, missing required libraries, and unresolved redistribution terms. The 1.21.1 baseline should not absorb Long NBT Killer's 1.21.3 artifact or Vanilla Backport's broad backport layer.**
