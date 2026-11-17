# Candidate audit batch 12

Date: 2026-11-16  
Scope: the next **ten exact, artifact-backed candidates** after batch 11 that were not covered by batches 03–11, prioritized for Create/Aeronautics gameplay, logistics, performance, worldgen, and client UX. Rows without an exact primary artifact were not counted toward the ten (including Vanilla Backport compatibility rows and Steam 'n' Rails, for which no 1.21.1 NeoForge release was verified). No pack files were modified.

## Recommendation summary

- **Recommend runtime-gated experiments:** Flerovium; ImmediatelyFast; Colorwheel; Not Enough Recipe Book; EMI Recipe Sharing; Extra Mod Integrations; Create: Deep Seas – Lava Fix.
- **Recommend only after dependency/identity checks:** Create Aeronautics: Tournament; Create: Northstar-Aeronautics Compatibility.
- **Hold:** Create: Continuum, because it depends conceptually on the already-held Vanilla Backport stack and has no meaningful value without that stack.

## Create: Continuum (Vanilla Backport Integration)

- **Exact artifact:** Modrinth project `qGSCOjVE`, release `B6xXrx6O`, version `1.0.0`, file `create_continuum-1.0.0-1.21.1-neoforge.jar`; SHA-512 `0fa8561169103e728ef3fdbcc651e302b1242bf990c38031787c85cd4f72a815459d4dcbd0cb9a22760b8725d4301af15c832eea8c7735303e21ee9f652eef55`.
- **Evidence:** The project says it bridges Create and Vanilla Backport with recipes using backported vanilla features. The jar targets Minecraft 1.21.1 and NeoForge >=21.1.190, both sides, and declares no Create or Vanilla Backport dependency. The project metadata and jar say the license is not permissive/clear (`All Rights Reserved` in Modrinth; `Not specified` in the jar); the artifact was made with MCreator and exposes no official source repository.
- **Disposition:** **Hold outside the baseline.** It is only useful if Vanilla Backport and its required Platform dependency are deliberately adopted, yet that broad backport is already held because the pack is native 1.21.1. The absent dependency declarations also make recipe compatibility uncertain.
- **Recommendation:** **Do not promote; revisit only with a specific Vanilla Backport feature requirement, exact dependency pins, and redistribution clearance.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/qGSCOjVE), [release](https://api.modrinth.com/v2/version/B6xXrx6O), [artifact](https://cdn.modrinth.com/data/qGSCOjVE/versions/B6xXrx6O/create_continuum-1.0.0-1.21.1-neoforge.jar).

## Create Aeronautics: Tournament

- **Exact artifact:** Modrinth project `cBLjBt5l`, release `Q9aNXMIX`, version `0.0.1_normal_pressure`, file `create-aeronautics-tournament-0.0.1_normal_pressure.jar`; SHA-512 `e6eb66b9efeabfa1dcf46806e55ac0841a2a486c0a03102815f1fa4585558afccfba3f8abc6cc8e18228c891e5ac544fb0c043c8c809fc825109911474c1dfd8`.
- **Evidence:** The official README describes six-way redstone thrusters, six-way spinners, and tournament flaps for Sable aircraft; force/torque multipliers are configurable through block NBT. The jar requires Minecraft 1.21.1, NeoForge, and Sable >=1.0.6 on both sides. The Modrinth page says Apache-2.0, while the inspected jar says `All Rights Reserved`; this license conflict must be resolved. The release changelog calls this a “normal pressure” build and says not to update the version, indicating an unusual/experimental release process.
- **Disposition:** **Hold pending license reconciliation and physics testing.** The functionality is directly relevant to Aeronautics vehicle control, but arbitrary NBT multipliers and new force/torque blocks can destabilize flight, griefing, or server performance.
- **Recommendation:** **Test only in a disposable branch/world after confirming the license and current Sable API; measure propulsion, torque, chunk unload, redstone scaling, and multiplayer synchronization before any promotion.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/cBLjBt5l), [release](https://api.modrinth.com/v2/version/Q9aNXMIX), [official source/README](https://github.com/goodHCT/sable_tournament).

## Flerovium

- **Exact artifact:** Modrinth project `4Rh1Mobu`, release `PHD5rYo3`, version `1.2.0`, file `flerovium-neoforge-1.21.1-1.2.0-all.jar`; SHA-512 `b19e348d01ab4c059b5a5277b4e7caea828a9e2e7d49871ae3a0c495d76a473865126fa6a10a6044f67742221fb3dd1ff25fffc0c85eacac8a52a95adc37824f`.
- **Evidence:** The project describes client-only rendering optimizations for items, particles, and entities, and explicitly says the 1.21.1 NeoForge build requires Sodium. The jar targets Minecraft 1.21.1, NeoForge >=21.1.0, and Sodium [0.8.13,0.9) on the client; it declares no server dependency. The release adds `disableSoundDistanceCull` and startup optimizations. License is LGPL-3.0-only.
- **Disposition:** **Recommend as a client-only performance experiment, gated on the pack's Sodium version.** It could improve factory-heavy rendering, but it overlaps other client render mixins and must not be assumed safe with Iris/Flywheel/Colorwheel.
- **Recommendation:** **Pin only after confirming Sodium's exact API range; benchmark Create contraptions, Aeronautics ships, particles, entity-heavy scenes, and shader-disabled startup against a baseline.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/4Rh1Mobu), [release](https://api.modrinth.com/v2/version/PHD5rYo3), [source](https://github.com/MoePus/Flerovium).

## ImmediatelyFast

- **Exact artifact:** Modrinth project `5ZwdcRci`, release `EJzmEPZV`, version `1.6.15+1.21.1-neoforge`, file `ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar`; SHA-512 `c115cad7b060373fc597aae08c685e2d56f173b88b792a4a2c229e222f8da293b99865e9553cf716483d3c3d6a18f31c51c5dd55be22d4625ed2c962d7b94fd0`.
- **Evidence:** The official project optimizes immediate-mode rendering. The exact jar is client-only, targets Minecraft 1.21/1.21.1 and NeoForge >=21.0.0, and has no required mod dependencies. The release specifically fixes rendering of Iron's Spells 'n Spellbooks cooldowns and Cosmetica screens. License is LGPL-3.0-or-later; official source is RaphiMC/ImmediatelyFast.
- **Disposition:** **Recommend as a low-risk client performance trial.** It is relevant to Create/Aeronautics HUD and GUI rendering, but it changes broad rendering paths and should be tested alongside Sodium, Iris, Flywheel, and client overlays.
- **Recommendation:** **Benchmark GUI, item/entity/particle rendering, Create displays, Aeronautics camera views, Iris shaders, and resource reloads before enabling it in the client profile.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/5ZwdcRci), [release](https://api.modrinth.com/v2/version/EJzmEPZV), [source](https://github.com/RaphiMC/ImmediatelyFast).

## Colorwheel

- **Exact artifact:** Modrinth project `BzHgFoGz`, release `lV874ox8`, version `1.3.2+mc1.21.1`, file `colorwheel-neoforge-1.3.2+mc1.21.1.jar`; SHA-512 `235137566db5f245b27f6db73153d1dac3f40286dc353e2dc7541c5c080ba08e6bb2b94cf0f71248e5b7c182efb84366a23d55e4dc7af90c076473dce60a005f`.
- **Evidence:** The official README says Colorwheel supplies an Iris-compatible Flywheel backend and an optional indirect backend intended to improve FPS in large Create scenes. The jar is client-only, requires Iris >=1.8.0, optionally integrates with Sable, Vanillin, and Colorwheel Patcher, and is incompatible with Iris Flywheel Compat (`irisflw`) because of mixin conflicts. Release 1.3.2 fixes a buffer overflow; 1.3.1 fixed a server crash and Create: Connected interaction. License is LGPLv3, but shaderpack patches have separate terms and the project notes AGPL-licensed glsl-transformer implications.
- **Disposition:** **Recommend as a client-only shader experiment, not a default baseline addition.** It is high-value for Create-heavy visuals, but compatibility depends on Iris version, shaderpack support, and avoiding Iris Flywheel Compat.
- **Recommendation:** **Test with the exact Iris/Create/Flywheel stack, Create: Connected, Aeronautics moving sub-levels, and representative shaderpacks; explicitly exclude `irisflw` if promoted.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/BzHgFoGz), [release](https://api.modrinth.com/v2/version/lV874ox8), [official source/README](https://github.com/djefrey/Colorwheel), [documentation](https://djefrey.github.io/colorwheel/).

## Not Enough Recipe Book (NERB)

- **Exact artifact:** Modrinth project `bQh7xzFq`, release `JxnUIrYz`, version `0.6.2+1.21.1`, file `nerb-neoforge-0.6.2+1.21.1.jar`; SHA-512 `5a743ecb42bce83e473f85b8765c832e79fb77999f167b651f649cdff8b7849c39647b95cdfcd829ac320c6cf41cfa6fcfc73bbf1a4818280c281b880f5a6f8c`.
- **Evidence:** The project removes the vanilla recipe book rather than merely hiding its button, reducing player recipe-book data. The jar requires Minecraft 1.21.1, NeoForge >=21.1.219, and ShatterLib/OctoLib (`octolib` >=0.6.2) on both sides. The pack must audit and pin that required library separately. The artifact says All Rights Reserved; the project source is now under Octo-Studios/nerb, but no permissive redistribution license was verified.
- **Disposition:** **Hold pending redistribution permission and OctoLib dependency review.** The data-size/UX benefit is plausible for a large pack, but removing the vanilla recipe book is a deliberate UI behavior change and may interact with EMI/JEI/TMRV expectations.
- **Recommendation:** **If permission is obtained, test recipe discovery, `/data get entity`, new-player unlock behavior, EMI/JEI/TMRV navigation, and server/client save compatibility before promotion.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/bQh7xzFq), [release](https://api.modrinth.com/v2/version/JxnUIrYz), [artifact](https://cdn.modrinth.com/data/bQh7xzFq/versions/JxnUIrYz/nerb-neoforge-0.6.2%2B1.21.1.jar), [source](https://github.com/Octo-Studios/nerb).

## EMI Recipe Sharing (EMIRS)

- **Exact artifact:** Modrinth project `hAwuJJg9`, release `1ZPkYzR8`, version `1.21.1-1.0.4`, file `emirecipesharing-neoforge-1.21.1-1.0.4.jar`; SHA-512 `d81134e722a74f09263554fde7e5568806eadefbcce9d5a4dc2db36a8385c5e9a3a7f669341dd141ec148c324b1b73f419699eafaf33cef704480102f893c2c1`.
- **Evidence:** The project adds a chat “Share Recipe” button to EMI. The exact jar requires EMI >=1.1.20+1.21.1, NeoForge >=21.1.200, and Minecraft 1.21.1 on both sides; the pack must already have a compatible EMI build. The release fixes missing share buttons for recipes with null IDs. License is MIT and the official source is starforcraft/EMI-Recipe-Sharing.
- **Disposition:** **Recommend as a small client/server UX experiment after confirming the pack's EMI version.** It adds useful multiplayer logistics/recipe communication with limited gameplay risk, but recipe chat payloads should be tested with Create and addon recipes.
- **Recommendation:** **Test sharing Create, Aeronautics, storage, and worldgen recipes between clients, including null-ID recipes, long recipe outputs, permissions/chat visibility, and dedicated-server compatibility.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/hAwuJJg9), [release](https://api.modrinth.com/v2/version/1ZPkYzR8), [source](https://github.com/starforcraft/EMI-Recipe-Sharing).

## Extra Mod Integrations (ExMI)

- **Exact artifact:** Modrinth project `bpRHnWUb`, release `bxgGyUjY`, version `1.0.3+1.21.1.neoforge`, file `extra-mod-integrations-all-neoforge-1.0.3+1.21.1.jar`; SHA-512 `9267359eefc56bdb1eca2992cba12363f54f974f27ca2031ecb0677ba4c3bcd1d563db94dd569bbdf085a8b890cd7aa681ae6f485859051565b6a2cf50adc4c8`.
- **Evidence:** ExMI is an EMI addon that adds recipe-tree support for multiple mods. The jar requires EMI, NeoForge, and a set of bundled companion modules (`extra_mod_integrations_core`, Actually Additions, Chipped, Farmer's Delight, Iron's Spellbooks, PneumaticCraft, Rechiseled, and Reliquary integrations), all on both sides. The 1.0.3 changelog fixes EMI accidentally being included in ExMI. License is MIT; official source is Kneelawk/extra-mod-integrations.
- **Disposition:** **Hold pending dependency-surface audit.** The artifact is exact and useful for recipe/logistics UX, but the numerous required companion mod IDs make it unsuitable for blind promotion; several may not be present in this pack and may force unwanted content dependencies.
- **Recommendation:** **Resolve whether the “all” jar truly requires every companion module at runtime; if so, prefer a smaller integration set or reject it rather than add unrelated mods solely for recipe support.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/bpRHnWUb), [release](https://api.modrinth.com/v2/version/bxgGyUjY), [source](https://github.com/Kneelawk/extra-mod-integrations).

## Create: Northstar-Aeronautics Compatibility

- **Exact artifact:** Modrinth project `Mit4b2tJ`, release `IJ4dKEhW`, version `2.0.0`, file `create-northstar-aeronautics-bridge-2.0.0.jar`; SHA-512 `07c4e53a3532ce6cc325a47a6f05624dcc77083be2604317c51e5c55f1ed7f2e57c93fc517eb4730e5c2af20b12d947081d12cd5032c3e91c73b96d948ff902a`.
- **Evidence:** The project adds a Dimensional Drive that teleports Aeronautics physics crafts and players between Create: Northstar planets. The jar declares mod id `cnbridge`, but the release metadata and artifact disagree: Modrinth release 2.0.0 declares required Create, Sable, Northstar, and Aeronautics Bundled dependencies, while the jar's embedded metadata reports version 1.0.0 and an issue tracker at `github.com/example/...`. The artifact requires Minecraft 1.21.1 and NeoForge >=21.1.219. License is MIT, but no credible source repository is exposed and the placeholder issue URL weakens provenance.
- **Disposition:** **Hold pending artifact provenance and dependency identity verification.** The feature is highly relevant to Aeronautics/worldgen, but a release/jar mismatch in a cross-dimensional physics addon is a serious integrity and save-corruption risk.
- **Recommendation:** **Do not promote until the author publishes a matching source/release, verifies Northstar and Aeronautics Bundled versions, and demonstrates safe cross-dimension ship/player transfer on a disposable world.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/Mit4b2tJ), [release](https://api.modrinth.com/v2/version/IJ4dKEhW), [artifact](https://cdn.modrinth.com/data/Mit4b2tJ/versions/IJ4dKEhW/create-northstar-aeronautics-bridge-2.0.0.jar).

## Create: Deep Seas – Lava Fix

- **Exact artifact:** Modrinth project `NgqP2RZb`, release `9LUKMhCi`, version `1.0.1`, file `submarinefix-1.0.1.jar`; SHA-512 `e16494197df88afd076f73ea75ad055167e15ec7c3433aa3a137df34a3c4bb611f1eb956a37ef2fe3378caa6312eae37e8104335d0e9a4621657a946602c91c0a`.
- **Evidence:** The official description says it fixes fire/lava damage and the fire overlay for players inside sealed Create: Deep Seas submarines submerged in lava. The jar targets Minecraft 1.21.1 and NeoForge >=21.1.0 on both sides; Create: Deep Seas (`create_submarine` >=2.0) is optional and the fix safely does nothing without it. It uses a mixin and explicitly notes that some Deep Seas issues cannot be fixed without changing the base mod. License is MIT; official source is Diyksfol/create-deep-seas-lava-fix.
- **Disposition:** **Recommend as a narrowly scoped runtime-gated fix.** The pack already treats Create: Deep Seas as an experimental candidate, so this is a logical safety/UX complement rather than a new gameplay system. Validate that the mixin does not suppress legitimate fire/lava damage outside sealed submarine compartments.
- **Recommendation:** **Test sealed and breached submarines, lava entry/exit, fire overlay, climbing out, multiplayer damage events, and behavior when Deep Seas is absent before promotion.**
- **Primary sources:** [Modrinth project](https://api.modrinth.com/v2/project/NgqP2RZb), [release](https://api.modrinth.com/v2/version/9LUKMhCi), [source/README](https://github.com/Diyksfol/create-deep-seas-lava-fix).

## Batch conclusion

**The best immediate client-performance opportunities are ImmediatelyFast and Flerovium, while Colorwheel is the higher-value but higher-risk Create/Iris option. EMI Recipe Sharing is the cleanest UX addition. Create: Deep Seas – Lava Fix is the most narrowly scoped gameplay-safety candidate. Tournament and Northstar compatibility should remain isolated experiments until their physics and artifact provenance are proven.**
