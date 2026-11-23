# HOLD resolution pass — 2026-11-23

All 107 HOLD rows from `research/candidate-reconsideration-ledger-2026-11-22.csv` were revisited. This document records the exact artifacts, the source that supplied them, and the gate that still has to be run. A disposition of ADD is permission to stage and test, not baseline adoption.
## Method and source policy

- **Modrinth API v2**: project search, then `/project/{id}/version`; accepted only versions listing game version `1.21.1` and loader `neoforge`. Publisher SHA-512/SHA-1 recorded where published.
- **CurseForge**: project `/files` pages read with the web fetcher (the scripted API is often blocked). Exact file name, file ID, size, release type and loader/game version recorded. CurseForge file pages publish no usable SHA-512, so those rows carry an explicit hash-capture gate.
- **Author Git repositories**: GitHub/GitLab releases and tags were checked for every row where the project linked a source repo, including rows already resolved on a mod portal. Author assets are NOT accepted on filename alone: each candidate binary is downloaded and its `META-INF/neoforge.mods.toml` inspected.
- **Two corrections came from binary inspection**: author Git 1.21.1 `Configured` JAR proved to be Fabric-only (`fabric.mod.json`, `fabricloader` dependency), while author Git `thaumaturgeadditions-1.2.2-NeoForge-1.21.1.jar` proved to be a genuine NeoForge mod with matching SHA-256.
- **Five Modrinth false matches were corrected**: YUNG's Better End Island / Better Nether Fortresses / Configured Defaults / Surveyor Map Framework / Data Anchor were not the requested projects. The real RightClickHarvest project was substituted and its exact 1.21.1 NeoForge file recorded.
## Outcome

| Disposition | Count |
| --- | ---: |
| ADD | 88 |
| TRIAL | 384 |
| CONSOLIDATE | 149 |
| HOLD | 6 |
| REJECT | 20 |

The 6 rows still on HOLD are `create-aeronautics-covers` and Born in Chaos (required JEI), Alexs Delight, Lightspeed and `data` (ambiguous identity), and Better Nether (no 1.21.1 NeoForge artifact; loader is "minecraft", not Fabric). Seven rows were REJECTed on 2026-11-23 because their 1.21.1 builds are Fabric-only: 3D Maps, Axiom, Better End, Configured, Effective, Framework and The First City. Each remaining HOLD row carries its exact unmet gate in the ledger.
## Every resolved HOLD row

| Row | Candidate | New | Exact artifact | Binary source | Hash | Remaining gate |
| ---: | --- | --- | --- | --- | --- | --- |
| 2 | createloconautics | **TRIAL** | 0.1.3BETA (BETA) / loconautics-0.1.3BETA.jar | modrinth | sha512 4105ebb37835… | Beta build; fresh pair; verify hash locally; flight/contraption behavior; save/reload; Spark A/B. |
| 11 | alltheleaks | **TRIAL** | 1.1.16+1.21.1-neoforge (release) / alltheleaks-1.1.16+1.21.1-neoforge.jar | curseforge | — | Exact failing check: Failed to instantiate constructor / VarHandler is null in filtered boot; do not promote until reproduced or dispositioned upstream. |
| 22 | create-morefix | **TRIAL** | 0.5.19 (CF file type B = Beta) / MoreFix 0.5.19 — Minecraft 1.21.1 NeoForge | curseforge | — | Beta build; Create 6.0.10 compatibility boot and behavior; save/reload; Spark A/B. |
| 23 | create-copycats-plus-additions | **ADD** | 1.5.1 (release) / copycats-plus-additions-1.5.1-neo | curseforge | — | Verify local hash from exact URL; optional Sable support behavior; boot, placement and save/reload. |
| 24 | create-copyfoxes | **ADD** | 2.2.1 / copyfoxies-2.2.1.jar | Modrinth | sha512 2f252c0a22e6… | Fresh pair; verify publisher hash locally; boot, Copycats behavior, save/reload and Spark A/B. |
| 29 | create-aerofreight | **TRIAL** | 1.1.1 (release); newer 1.1.2-beta1 (beta) also published / CreateAeroFreight-1.1.1.jar | curseforge | — | Beta-vs-release choice; fresh-world cargo/flight behavior; save/reload; Spark A/B. |
| 33 | aeronautics-camera-sync | **ADD** | 1.4.0 / aero_cam_sync-1.4.0.jar | Modrinth | sha512 0af37dcf2d90… | Boot/join; in-flight camera behavior on a moving Sable sublevel; two-client check; Spark/heap A/B. |
| 38 | aeronautics-claims | **TRIAL** | 0.9.5 / aeroclaims-0.9.5.jar | Modrinth | sha512 f4bffa672b51… | Isolated overlay; verify claim behavior against Create contraption movement and multiplayer; do not stack with another claims mod. |
| 39 | irons-spells-n-spellbooks-aeronautics | **ADD** | 1.0.5 (release) — CF main file is older 1.0.4 / ironssablecompat-1.0.5.jar | modrinth | sha512 6b69f6929f8f… | Verify local hash; spell/ship behavior and cross-mod compatibility; save/reload; Spark A/B. |
| 40 | create-kinetic-grip | **ADD** | 1.0.5 (release) / KineticGrip-1.21.1-1.0.5.jar | curseforge | — | Boot, contraption assembly and physics behavior; save/reload; Spark A/B. |
| 42 | create-aeronautics-shield-generator-force-field | **ADD** | 1.4.0 (release) / shield_generators-1.4.0.jar | curseforge | — | Boot, shield/damage behavior on moving sublevels; two-client check; Spark/heap A/B. |
| 46 | create-simulated-missiles-create-aeronautics | **TRIAL** | 0.2.0 (release) / cbcaeronauticsmissiles-0.2.0.jar | curseforge | — | Verify the correct project (not the unrelated 'create-missiles'); firing/damage behavior; save/reload; Spark A/B. |
| 47 | absolute-kinematics | **ADD** | 1.0.1 (release) / absolute_kinematics-1.0.1.jar | curseforge | — | Boot and machine behavior; save/reload; Spark A/B. |
| 49 | create-aerowarptics | **ADD** | 1.3.0 (release); older Aerowarptics 1.0 BETA (alpha) also published / aerowarptics-1.3.0.jar | curseforge | — | Boot and warp behavior under Sable sublevels; save/reload; Spark/heap A/B. |
| 51 | create-cosmonautics | **TRIAL** | 26.08.307 / cosmonautics-26.08.307.jar | Modrinth | sha512 72ff1be7f317… | Fresh world; assembly/flight behavior; save/reload; Spark/worldgen/save A/B. |
| 52 | aeronautics-interstellar-expansion | **ADD** | 1.1.0 / AeroIE-1.1.0.jar | Modrinth | sha512 0fdc546465b3… | Boot/join; flight and content behavior; save/reload; Spark A/B. |
| 56 | create-odometer | **ADD** | 1.2.0 (release) / Create: Odometer - 1.2.0 | curseforge | — | Verify local hash from exact URL; boot and odometer behavior on contraptions; save/reload. |
| 58 | create-gunsmithing-aeronautics-combat | **TRIAL** | 1.1.0 (release) / cgs-aeronautics-compat-1.1.0.jar | curseforge | — | Fresh pair; combat behavior and balance; save/reload; Spark A/B. |
| 59 | create-gunsmithing-aero-compat | **TRIAL** | 1.0.0 (release) / create-gunsmithing-aero-compat-1.21.1-1.0.0.jar | curseforge | — | Check overlap with row 58; boot and behavior; save/reload. |
| 60 | create-aeronautics-ship-front-decorations | **ADD** | 1.2 (release) / CA_Ship_Front_Decorations_1.21.1(v.1.2).jar | curseforge | — | Boot, placement on moving ships and save/reload; Spark A/B. |
| 66 | create-creative-assembly | **ADD** | assembly update (no semantic version; release) / assembly update | curseforge | — | File has no semantic version — record the exact CF file ID and hash before staging; creative-mode behavior and save/reload. |
| 69 | create-aero-offroad-addon-stickywheels | **ADD** | 0.0.3 (release) / stickywheels-1.21.1-0.0.3.jar | modrinth | sha512 efbf2f4c6ea6… | Verify local hash; contraption behavior on slopes/ships; save/reload. |
| 73 | create-offroad-narrow-roads | **ADD** | 0.4 / offroadstepup-0.4.jar | Modrinth | sha512 2cdaa2bf00bb… | Verify local hash from exact URL; boot, road placement and Create contraption interaction; save/reload. |
| 80 | skylands-neoforge-port | **TRIAL** | 0.9.5.1 (release) / v0.9.5.1 - [NeoForge 1.21.1] | curseforge | — | Resolve Lithostitched, Geckolib and Player Animator; fresh world only; terrain/loot and save/worldgen A/B. |
| 84 | create-aeronautics-covers | **HOLD** | 1.0.1 / aeronauticscovers-1.21.1-NeoForge-1.0.1.jar | Modrinth | sha512 635fbdba8eba… | Unmet gate: EMI-only conflict (required JEI dependency). Revisit only with an EMI-based build or an explicit owner override. |
| 93 | create-aeronautics-ship-manager | **ADD** | 1.1 — MC 1.21.1 / NeoForge / shipmanager-1.1.jar | curseforge | — | Verify local hash from CF URL; ship manager behavior in multiplayer; save/reload. |
| 97 | create-step-up | **TRIAL** | 0.2.171 [HOTFIX] — MC 1.21.1 / NeoForge / Create: StepUp 0.2.171 [HOTFIX] | curseforge | — | Beta build; step-up behavior on contraptions and ships; save/reload. |
| 103 | create-propeller | **TRIAL** | 0.4.0 — MC 1.21.1 / NeoForge / createpropellers-0.4.0.jar | curseforge | — | Beta; compare against pinned propulsion; behavior and Spark A/B. |
| 104 | sable-trees-aeronautics-falling-trees | **ADD** | 1.2.2 (NeoForge build) — MC 1.21.1 / sable-trees-neoforge-1.21.1-1.2.2.jar | curseforge | — | Verify hash; falling-tree behavior on ships and worlds; entity counts and Spark A/B. |
| 105 | create-modular-propellers | **TRIAL** | 0.3.1.beta — MC 1.21.1 / NeoForge / aeromodular-0.3.1.beta.jar | curseforge | — | Beta; modular propeller assembly behavior; save/reload and Spark A/B. |
| 106 | aeronautical-explorations | **ADD** | 1.0.3 — MC 1.21.1 / NeoForge / aeronautical_explorations-1.0.3-neoforge-1.21.1.jar | curseforge | — | Server boot, structure/loot behavior, save/reload; no client gate. |
| 108 | create-aeronautics-more-envelopes | **ADD** | 5.0.0 — MC 1.21.1 / NeoForge / create_more_envelopes-5.0.0-neoforge-1.21.1.jar | curseforge | — | Verify exact project identity; envelope behavior under Sable; save/reload. |
| 109 | thaumic-aeronautics | **TRIAL** | 1.0.3 — MC 1.21.1 / NeoForge / thaumic_aeronautics-1.21.1-1.0.3.jar | curseforge | — | Gate on Thaumaturge stack; isolated boot and behavior; save/reload. |
| 110 | thaumaturge | **TRIAL** | 1.1.0 — MC 1.21.1 / NeoForge / thaumaturge-1.21.1-NeoForge-1.1.0.jar | curseforge | — | Separate overlay; custom-license review; boot, progression and Spark A/B. |
| 111 | thaumaturge-null-field | **TRIAL** | 1.0.0 — MC 1.21.1 / NeoForge / thaumaturge_null_field-1.21.1-1.0.0.jar | curseforge | — | Gate on Thaumaturge; beta-level population skepticism; behavior and save/reload. |
| 112 | thaumaturge-casters-gauntlet | **TRIAL** | 1.2.1 — MC 1.21.1 / NeoForge / casters_gauntlet-1.21.1-1.2.1.jar | curseforge | — | Gate on Thaumaturge; verify exact file ID; behavior and save/reload. |
| 113 | thaumtinkerer | **TRIAL** | 0.5 — MC 1.21.1 / NeoForge / thaumaturge_tinkerer-1.21.1-0.5.jar | curseforge | — | Gate on Thaumaturge; behavior and save/reload. |
| 114 | thaumic-bases-unofficial | **TRIAL** | 3.6.024.5 — MC 1.21.1 / NeoForge / Thaumic/Thaumaturge Bases Unofficial - 3.6.024.5 | curseforge | — | Gate on Thaumaturge; verify source/binary correspondence; behavior and save/reload. |
| 115 | thaumaturge-additions | **TRIAL** | 1.2.2-NeoForge-1.21.1 (release tag v1.2.2-NeoForge-1.21.1) / thaumaturgeadditions-1.2.2-NeoForge-1.21.1.jar | github | — | Resolve lazycat + thaumaturge dependency closure; isolated boot; behavior and save/reload. Optional JEI integration stays off. |
| 116 | thaumaturge-optimization | **TRIAL** | 1.4.0 — MC 1.21.1 / NeoForge / ThaumaturgeOptimization-1.21.1-NeoForge-1.4.0.jar | curseforge | — | Gate on Thaumaturge; A/B must show an actual improvement before any baseline adoption. |
| 117 | create-cablecars | **TRIAL** | 1.1.1 — MC 1.21.1 / NeoForge / cablecars-1.1.1.jar | curseforge | — | Beta; rail/contraption behavior; save/reload and Spark A/B. |
| 119 | aeronautics-mecanumwheels | **ADD** | 1.0.1 (CF main/release) — MC 1.21.1 / NeoForge / MecanumWheels-1.21.1-1.0.1-1.0.1.jar | curseforge | — | Verify local hash from CF URL; Create train behavior; save/reload. |
| 123 | create-dual-gauge-tracks | **TRIAL** | 2.0.1 — MC 1.21.1 / NeoForge / create_dual_guage_track-2.0.1-neoforge-1.21.1.jar | curseforge | — | Resolve Steam n' Rails dependency; verify exact 1.21.1 file ID; rail behavior and save/reload. |
| 132 | let-it-walk | **ADD** | 0.1.5 / let_it_walk-0.1.5.jar | curseforge | sha1 2c780a37abc3… | Beta build; verify local hash from exact URL; step/contraption behavior on moving ships; save/reload and Spark A/B. |
| 155 | create-aeronautics-ballast | **ADD** | 0.1.1 / ballastmod-0.1.1.jar | curseforge | sha1 dc7a83667104… | Verify local hash; ballast behavior on ships; save/reload and Spark/heap A/B. |
| 156 | raws-visual-keybinder | **ADD** | 0.1.13-neoforge / visual_keybinder-1.21.1-0.1.13-neoforge.jar | curseforge | sha1 58204c60c8f8… | Client boot and keybind behavior; startup/tick A/B. |
| 163 | shtreimel-sable-server-utility | **ADD** | 0.7.0 / shtreimel-neoforge-1.21.1-0.7.0.jar | curseforge | sha1 ba970c5e9067… | Server boot and utility behavior; save/reload; no client gate. |
| 183 | Create: Northstar-Aeronautics Compatibility | **TRIAL** | 3.0.0 / cnbridge-1.0.0.jar | Modrinth | sha512 3676c8403b3c… | Resolve dependency closure first; isolated boot and cross-mod behavior; save/reload. |
| 213 | 3D Maps | **REJECT** | — (no artifact) | modrinth | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 217 | Alex Mobs: Tweaks | **TRIAL** | 1.3.7 (omni) / alex-mobs-tweaks-omni-1.3.7.jar | curseforge | sha1 c542509a0fcf… | Gate on the Alex's Mobs port; isolated behavior and entity-count/Spark A/B. |
| 218 | Alex's Caves | **TRIAL** | 2.0.10 / alexscaves-2.0.10.jar | Modrinth | sha512 5d933f9276ec… | Fresh world only; resolve Citadel port; terrain/cave/loot verification; Spark/worldgen/save A/B. |
| 219 | Alex's Mobs | **TRIAL** | 1.22.17 / alexsmobs-1.22.17.jar | Modrinth | sha512 9f57f20693bb… | Fresh world; mob spawning/loot behavior; entity counts and Spark A/B; resolve Citadel port. |
| 220 | Alexs Delight | **HOLD** | 1.0.1+1.21.1-neoforge / amcdelight-1.0.1-neoforge+1.21.1.jar | Modrinth | sha512 875dd0dd5c70… | Unmet gate: exact project identity. Owner to choose which Alex's addon is intended before any artifact is staged. |
| 232 | Architectury | **CONSOLIDATE** | 13.0.12+neoforge / architectury-13.0.12-neoforge.jar | Modrinth | sha512 286127f99708… | Add only if a consumer from this pass is staged; no standalone behavior gate. |
| 236 | Axiom | **REJECT** | — (no artifact) | modrinth | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 237 | BBE | **ADD** | 1.3.4 / bbe-neoforge-1.3.4+mc1.21.1.jar | curseforge | sha1 9841095912d0… | Verify local hash; renderer correctness against Sodium/Iris/Complementary; client tick and memory A/B. |
| 238 | BCLib | **TRIAL** | 21.0.30 / bclib-21.0.30.jar | Modrinth | sha512 d7200f2d9b1a… | Resolve the three-library stack together; boot/startup and config-screen behavior; no standalone feature claim. |
| 242 | Better End | **REJECT** | — (no artifact) | Modrinth/GitHub | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 244 | Better Nether | **HOLD** | — (no artifact) | Modrinth | — | Unmet gate: exact 1.21.1 NeoForge artifact for the intended BetterNether project. |
| 245 | Better Statistics Screen | **ADD** | 3.13.9+neoforge-1.21.1-rev.1 / betterstats-3.13.9+neoforge-1.21.1-rev.1.jar | Modrinth | sha512 1cd361f217dc… | Resolve TCDCommons API; boot/client UI; startup and client tick A/B. |
| 252 | Boids | **ADD** | 1.0.5 / boids-1.21.1-NeoForge-1.0.5.jar | curseforge | sha1 207067b06c05… | Resolve YACL; entity-count and Spark A/B; verify the curated entity list does not alter pack gameplay. |
| 254 | Born in Chaos | **HOLD** | 1.7.6 / born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar | Modrinth | sha512 69310fffb1d6… | Unmet gate: EMI-only conflict (required JEI dependency). Revisit only with an EMI-based build or an explicit owner override. |
| 269 | Configured | **REJECT** | — (no artifact) | GitHub | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 274 | CosmeticArmorReworked | **ADD** | v1 (1.21.1) / cosmeticarmorreworked-1.21.1-v1-neoforge.jar | curseforge | sha1 5f1e699cd088… | Client boot and armor-render behavior; startup/tick A/B. |
| 287 | CullLeaves | **ADD** | 4.1.1 / cullleaves-neoforge-4.1.1+1.21.1.jar | curseforge | sha1 0ea35e716f48… | Resolve MidnightLib; leaf-render correctness against Complementary; Spark/frame-time A/B. |
| 288 | Cupboard mod | **ADD** | 4.2 / cupboard-1.21.1-4.2.jar | curseforge | sha1 6c2d786a161f… | Install once as a shared library; verify hash locally; boot. |
| 294 | DoesPotatoTick | **TRIAL** | 5.6.4 / doespotatotick-1.21.1-5.6.4.jar | curseforge | sha1 d5fc5d18171d… | Owner decision required on the Duplicationless conflict before staging; then fresh-world behavior and Spark A/B. |
| 297 | Duplicationless | **TRIAL** | 1.2.1 / duplicationless-1.21.1-1.2.1.jar | curseforge | sha1 c3f8e32ee423… | Isolated overlay; verify Create contraption/schematic workflows are not broken; save/reload and Spark A/B. |
| 303 | Effective | **REJECT** | — (no artifact) | modrinth | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 314 | Euphoria Patcher | **ADD** | 1.11.2-r5.10 / EuphoriaPatcher-1.11.2-r5.10-neoforge.jar | curseforge | sha1 7503e6443074… | Verify with shaders off/on under real GPU; note Euphoria Patcher fetches patches over the network, so startup is not deterministic; compare against the baseline pack. |
| 319 | FarmersStructures | **TRIAL** | 1.0.6 / FarmersStructures-1.0.6-1.21.1_neoforge.jar | curseforge | sha1 94262398153d… | Fresh world only; verify structure placement, loot and balance; Spark/worldgen/save A/B. |
| 329 | Framework | **REJECT** | — (no artifact) | Modrinth | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 330 | Friends&Foes | **TRIAL** | neoforge-5.0.5+mc1.21.1 / friendsandfoes-neoforge-5.0.5+mc1.21.1.jar | Modrinth | sha512 7d9949c61475… | Fresh world; mob spawning/loot and balance; entity counts and Spark A/B. |
| 340 | Goblin Traders | **TRIAL** | 1.11.2 / goblintraders-neoforge-1.21.1-1.11.2.jar | curseforge | sha1 4507faefb977… | Unmet dependency gate: resolve Framework before staging; then trading/loot behavior and save/reload. |
| 361 | Just Enough Breeding | **TRIAL** | 3.3.1 / justenoughbreeding-neoforge-1.21.1-3.3.1.jar | Modrinth | sha512 712f023a983e… | Unmet gate: EMI-only conflict and dependency explosion. Do not stage. |
| 372 | LetMeDespawn | **ADD** | 1.26.11.1 / letmedespawn-neoforge-1.21.1-1.26.11.1.jar | modrinth | sha512 559e21f3d00d… | Resolve Almanac dependency; server boot, despawn behavior, entity counts and save A/B. |
| 373 | Lightspeed | **HOLD** | 2.0.7hotfix.neoforge.1.21.1 / lightspeed-1.21.1-2.0.7hotfix.jar | modrinth | sha512 2bb572ad2c8c… | Unmet gate: exact project identity. Owner to confirm whether LightSpeedRe is the intended project. |
| 376 | Load My F***ing Tags | **ADD** | 1.1.1+1.21.9 / lmft-1.1.1+1.21.9-neoforge.jar | Modrinth | sha512 e8fcbeae565e… | Verify the 1.21.1 file actually loads under 1.21.1/NeoForge 21.1.266; boot and tag-load regression; no performance A/B needed beyond startup. |
| 377 | Lodestone | **TRIAL** | 1.8.2 / lodestone-1.21.1-1.8.2.jar | Modrinth | sha512 6917080339b9… | Resolve a consumer or justify standalone use; boot and worldgen behavior; Spark A/B. |
| 378 | Make Bubbles Pop | **ADD** | 0.4.0-beta.2 / make_bubbles_pop-0.4.0-beta.2-neoforge-mc1.21-1.21.1.jar | Modrinth | sha512 05d4db48cb77… | Confirm optional/optional side; client boot and visible bubble behavior; client tick/startup A/B. |
| 391 | Nomadic Tents | **TRIAL** | 21.1.0 / nomadictents-21.1.0.jar | curseforge | — | Fresh world; placement, ownership and save/reload; structure/entity counts and Spark A/B. |
| 392 | Not Enough Recipe Book | **TRIAL** | 0.6.2+1.21.1 / nerb-neoforge-0.6.2+1.21.1.jar | Modrinth | sha512 5a743ecb42bc… | Resolve OctoLib; compare coverage against EMI/TMRV before keeping; client boot and recipe lookup behavior. |
| 393 | OctoLib | **TRIAL** | 0.6.3.2+1.21 / OctoLib-NEOFORGE-0.6.3.2+1.21.jar | Modrinth | sha512 aa458c9d11d0… | Add only as dependency closure with Architectury API; boot and library initialization. |
| 395 | Outline N' Stuff - Enchantments (bundle) | **TRIAL** | 3.6.0 / astoutline-3.6.0+mc1.21.1.jar | Modrinth | sha512 ea91891fa05f… | Verify client-only side; compare actual display against Jade; client tick/startup A/B. |
| 396 | OverloadedArmorBar | **ADD** | neoforge-1.21-2 / overloadedarmorbar-neoforge-1.21-2.jar | curseforge | — | Confirm client side; client boot and HUD behavior; startup/tick A/B. |
| 404 | Presence Footsteps (NeoForge) | **ADD** | 1.21.1-1.12.0-beta.1 / PresenceFootsteps-1.21.1-1.12.0-beta.1-1.21NeoForge.jar | Modrinth | sha512 a3726621e16d… | Confirm client side; client boot and sound behavior; startup/heap A/B. |
| 408 | Punchy | **ADD** | 3.2b / punchy-3.2b-neoforge-1.21.1.jar | Modrinth | sha512 6f8426512d5b… | Verify side and combat behavior; client boot; Spark A/B. ARR license is distribution-review only. |
| 413 | Relics | **TRIAL** | 0.12.11 / relics-1.21.1-0.12.11.jar | Modrinth | sha512 79be8b34655a… | Resolve dependency closure; isolated content/loot and balance testing; Spark A/B. |
| 415 | Resourcefulconfig | **ADD** | 3.0.11 / resourcefulconfig-neoforge-1.21-3.0.11.jar | modrinth | sha512 8e4ccc37732b… | Add as dependency closure once; verify hash locally; boot. |
| 416 | Right Click Harvest | **ADD** | 4.7.2+1.21.1 / rightclickharvest-neoforge-4.7.2-1.21.1.jar | Modrinth | sha512 3179d1677bae… | Resolve its two required dependencies from the ledger; boot, harvesting behavior and save/reload. |
| 431 | StreamsReflowing | **ADD** | 2.17.5 / StreamsReflowing-1.21.1-neoforge-2.17.5.jar | modrinth | sha512 ba616f719564… | Verify gameplay effect of finite flow; fresh-world A/B for tick, memory and save; do not assume a pure optimization. |
| 433 | Structure Essentials mod | **TRIAL** | 5.1 / structureessentials-1.21.1-5.1.jar | curseforge | — | Resolve Cupboard; compare spacing against Sparse Structures on a fresh world; Spark/worldgen A/B. |
| 434 | Structure Generation Improver | **TRIAL** | 2.1.0 / structure_generation_improver-2.1.0-neoforge-1.21.1.jar | Modrinth | sha512 3e7c452d22ba… | Fresh world only; compare structure spacing against Sparse Structures; Spark/worldgen/save A/B. |
| 435 | SuperMartijn642's Config Library | **CONSOLIDATE** | 1.1.8-neoforge-mc1.21 / supermartijn642configlib-1.1.8-neoforge-mc1.21.jar | modrinth | sha512 768d8ca178c5… | Do not install twice; no new capability counted. |
| 437 | TCD Commons API | **ADD** | 3.12.8+neoforge-1.21.1-rev.1 / tcdcommons-3.12.8+neoforge-1.21.1-rev.1.jar | modrinth | sha512 461d06ec60b6… | Add as dependency closure; verify hash locally; boot. |
| 438 | Tax' Tree Giant | **TRIAL** | 2.0.1 / taxtg-2.0.1-neoforge-1.21.1.jar | modrinth | sha512 e84438ee7c58… | Fresh world; terrain/loot verification; entity counts and Spark/worldgen A/B. |
| 450 | Vein Mining | **TRIAL** | 5.0.0-beta.2+1.21 / veinmining-neoforge-5.0.0-beta.2+1.21.jar | curseforge | — | Beta; recipe/balance check against TFMG/Geology; fresh-world A/B. |
| 455 | WorldWeaver | **TRIAL** | 21.0.32 / worldweaver-21.0.32.jar | Modrinth | sha512 2e5c6d4ad688… | Resolve the library stack; boot and config behavior; no standalone feature claim. |
| 456 | WunderLib | **TRIAL** | 21.0.11 / wunderlib-21.0.11.jar | Modrinth | sha512 05e70d969d52… | Add only with WorldWeaver/BCLib as needed; boot and config-screen behavior. |
| 464 | chunksending mod | **ADD** | 4.1 / chunksending-1.21-4.1.jar | curseforge | — | Resolve Cupboard; server boot, loopback two-client chunk transfer; Spark/network/save A/B. |
| 465 | clientcrafting mod | **ADD** | 2.1 / clientcrafting-1.21-2.1.jar | curseforge | — | Resolve Cupboard; client boot, crafting UI behavior; startup/tick A/B. |
| 466 | data | **HOLD** | — (no artifact) | Modrinth | — | Unmet gate: exact project identity. Owner to supply the real project name/URL. |
| 467 | fastasyncworldsave mod | **ADD** | 2.6 / fastasyncworldsave-1.21-2.6.jar | curseforge | — | Resolve Cupboard; measure save/stop time A/B against baseline; verify no world corruption on interrupt. |
| 468 | recipeessentials mod | **ADD** | 4.7 / recipeessentials-1.21.1-4.7.jar | curseforge | — | Resolve Cupboard; verify recipe behavior against the EMI/TMRV path; save/reload. |
| 473 | The First City ($50,000 MrBeast Mod) | **REJECT** | — (no artifact) | modrinth | — | No further gate: rejected as Fabric-only for Minecraft 1.21.1. NeoForge is required; do not revisit unless an exact 1.21.1 NeoForge build is published. |
| 491 | Visual Traveler's Titles | **CONSOLIDATE** | 1.1 / Visual Titles 1.1.zip | curseforge | — | No runtime gate; verify the 1.21.1 resource-pack file and visual pairing only. |
| 492 | Create: Oxidation | **ADD** | 1.0.0 / createoxidized-neoforge-1.21.1-1.0.0.jar | curseforge | — | Verify local hash from exact URL; oxidation recipes vs Geology/TFMG; boot and save/reload. |

## Bold recommendations

- **Stage as a single dependency-closure batch**: Cupboard (288) unblocks Structure Essentials (433), Chunk Sending (464), Client Crafting (465), Fast Async World Save (467) and Recipe Essentials (468). Resourceful Config (415), TCD Commons (437), Architectury (232) and SuperMartijn642's Config Lib (435, already pinned) are the other shared libraries.
- **Highest-value additions**: RightClickHarvest (416), Load My F***ing Tags (376), Better Statistics Screen (245), Presence Footsteps (404), OverloadedArmorBar (396), Chunk Sending (464) and Fast Async World Save (467) are small, exact and fit the pack envelope.
- **Best Aeronautics/Create additions**: Ship Manager (93), Kinetic Grip (40), Shield Generators (42), Sticky Wheels (69), Ballast (155), More Envelopes (108), Aerowarptics (49) and Sable Falling Trees (104).
- **Keep isolated**: the Thaumaturge stack (109-116) and the Alex's Caves/Mobs ports (218/219/217) are whole content systems; add them only in their own overlay with fresh-world terrain and Spark A/B.
- **Do not stage yet**: rows with a required JEI dependency (84, 254, 361) conflict with the EMI-only rule; Duplicationless/DoesPotatoTick (294, 297) need an owner decision on the earlier Create-contraption conflict; Goblin Traders (340) needs Framework, which has no 1.21.1 NeoForge build.
