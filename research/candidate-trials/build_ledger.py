#!/usr/bin/env python3
"""Render the intake ledger and standalone overlay manifests from saved pin metadata.

Pass the directory containing modrinth-{versions,projects}.json and
curseforge-projects.json from the intake audit. No download or game launch.
"""

import csv
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote

RESEARCH = Path(__file__).resolve().parents[1]
CONTROL = RESEARCH / "w10-pakku-slice/full-source"
MR = re.compile(r"modrinth\.com/(?:data/[^/]+/versions|version)/([A-Za-z0-9]{8})(?:/|$)")
CF = "https://www.curseforge.com/minecraft/mc-mods/"
MR_PINS = {
    19: "UcvDwdvO",
    154: "l2cuppxH",
    184: "SSm9iQek",
    242: "fs8Lo4Wq",
    244: "fefc3zcZ",
    420: "IITF0PRC",
}
CF_PINS = {
    149: ("delightful-creators-forge", 9316181, "1.2.3"),
    168: ("vanillabackport-x-farmers-delight-compat", 8392795, "1.0"),
    169: ("vanilla-backport-x-not-enough-trials", 8142579, "1.0"),
    171: ("vanilla-backport-extras", 9549996, "1.1.3"),
    172: ("backported-spells-irons-spells-x-vanilla-backport", 8158731, "0.1.2"),
    193: ("extreme-sound-muffler", 9039351, "3.57"),
    269: ("configured", 7276577, "2.6.3"),
    329: ("framework", 7530361, "0.13.11"),
    430: ("spice-of-life-carrot-edition", 7374098, "1.16.6"),
}
# Exact publisher file pages verified independently of the bulk widget lookup.
CF_FILES = {
    80: (
        "skylands-reimagined",
        9736687,
        1735016,
        "SkyLands-Reimagined-NeoForge-1.21.1-v0.9.5.1.jar",
        "release",
    ),
    110: ("thaumaturge", 9452543, 1628024, "thaumaturge-1.21.1-NeoForge-1.1.0.jar", "release"),
    149: ("delightful-creators-forge", 9316181, 1275340, "delightfulcreators-1.2.3.jar", "release"),
    450: ("vein-mining", 5579900, 431611, "veinmining-neoforge-5.0.0-beta.2+1.21.jar", "beta"),
    492: (
        "create-oxidation",
        9682933,
        1810413,
        "createoxidized-neoforge-1.21.1-1.0.0.jar",
        "release",
    ),
}
NOTICES = {
    80: ("MIT", "https://github.com/MacatMovie/SkyLands-Reimagined"),
    149: (
        "CF license notice to verify; Modrinth project declares CC0-1.0",
        "https://github.com/Flomik10002/DelightfulCreatorsFabric",
    ),
    193: ("LGPL-3.0 (source notice)", "https://github.com/LeoBeliik/ExtremeSoundMuffler"),
    269: ("LGPL-3.0 (source notice)", "https://github.com/MrCrayfish/Configured"),
    329: ("LGPL-2.1 (source notice)", "https://github.com/MrCrayfish/Framework"),
    430: ("LGPL-2.1 (source notice)", "https://github.com/Cazsius/Spice-of-Life-Carrot-Edition"),
}
NO_PIN = {
    213: ("s4WQHerM", "Publisher lists 3 files, all Fabric, none for 1.21.1"),
    236: ("axiom", "Publisher lists 24 files for 1.21.1, all Fabric"),
    303: ("effective", "Publisher lists 9 files for 1.21.1, all Fabric or Quilt"),
    473: ("the-first-city", "Only published file is Fabric 1.19.3"),
}
TOPICS = set(range(204, 211))
DUPLICATES = {362: 212, 449: 166}
# Downloaded publisher artifacts whose catalog entries do not supply a SHA-512.
CF_ARTIFACT_SHA512 = {
    108: "6c808a6834cc38931145d20f9c2bfd9c8fb083a477e1b126e1e7052185f100c8deac6cc9a76bf11a1ed5967a32dc02eabe57ff0eb5aa69b50f29635fd612621b",
}
# SHA-512 from each locally inspected JAR must match its publisher artifact in the queue.
INSPECTED_SHA512 = {
    4: "d1f68fde1f8d1045dd7fd791a983b9bfd92aae9a7b427c2dcd55c31fbf75e33199c9be96f021d4ed97142c4e42672707572fad4ec8920624eca25d45b80411c0",
    48: "149484359f8fef802cb9e7796167d1e0e8a328cbed1d66f0fe3b5fedae420f2dbbbe0430675d192bd23adf2fbc613be5a590e1d2c6c223589403d63e32fe5524",
    69: "efbf2f4c6ea67be0a8f7ad14783df96b2f96726ab164cb1f42f836b0f0b5469ae6f263c755b70cdbe6344f0dd1709d89ef14e16377622dd671e9b2e69eb6f9c7",
    74: "17efa11a99eceb1ea7676c565820c703d140ddec09f1850b7791ae0d2762825d9942e6ca20e2e1e7cadf87bf3a9a77762660e4f866a291b9523ddb1af6a8b1e2",
    84: "635fbdba8eba8527a0de944d77a9f0c10eca47135ecbca4070e7cae9609e41e61723ed2c70108b71be45021cbdc78c1bb746420e37e268100342995d42dd978d",
    96: "7603a057a8188c31fe0a87a65b1b2f6f7ca84d667658adbac86221441e1331bf7f2356964ef710a6094f185da23ead7d318d889a18da6e336c599f48c12466c8",
    100: "74dc3c2704ec59944430fc8f9d24779a6ec4ce98e2048e7d3926e10f3c3afadc2d401771078064e0673693ce6113af1d9be6bb2a2252ff46cc4f6017d64a53bf",
    131: "59dab4ba91ff9dae67c5094a8e5c3769756b7a396e670041985f6ecfb6f529fc31b4585979295167dcc5784a8121e7d1e31f867c6bd18d3fbe084b6f9aa85a4b",
    133: "3bd53097482e614dc4e5e635778af25020fa27c1c453d4928d1d8baa6767c93cb300810a5ac0c49af86813749a180e3f092ab2e65b07e7741c2b12aaebd47006",
    135: "bfd009d48bef914c200b37395773372cec9bd2686eb8c726d2071d9799a13382f0c588c06caadfd5fce165eb9c34ddc38c91c890463e2dd9ae42b40b82feeeda",
    143: "9b2aa5fcf70afd97e2473bb3cd230119d95aeb4f7e7318cb44fd8959add97d0f22cbe660c6d43c9bdb25825b68f9a7a2c11e9c24d55a706bded72bc011ede270",
    252: "5d5dc55eacea558aa99eb24b3ee7c553271cd58fd70145247570664182cc03dfcf6828b1dab91708e4d77facfadf870b705d8d16d4c384e598d4b98655d29ad9",
    254: "69310fffb1d60f27c75ece2bf2f6feb06f9b364cd772917544fad06cacf24b195f838c6fc3807ca8d5ae84675fb08db59179ced4d18de71b9b7d8ddabe4b0fe7",
    372: "559e21f3d00d7a1c8a1505fb7716149d54c0ade9e4009778ea42752b89e3482e443f81541d09801c6f89bdf0858f8c3f220be87b7b9cba8eb0ca0c5e6d2c202a",
    431: "ba616f7195649b796cfbfe5f2e276110e5c21cc6de36298daed2a07585804874b0707c87cc7e3598eb38ccb94e1f92495ba92ba49035ac682d67290c0b482745",
    539: "98f9d99ec23c8ad7814a7bbf23984d371159ea26775e0cdc335d17f1822385776ac249aa9a1bed6d78b504c4918d775deecf41215b461ea7029d95e926593043",
    620: "981f21dc574e123085dc6bfbed3a0050899789cf113b9acc1160a3fd1ea24fdc35db3e1f77af2ba1925548be0d7afbd858c0b1b7e6d9e0fba21fbf8b78fdd825",
}
# Only these exact primary archives passed the frozen-pair gameplay checks.
# See receipts.md for the scenario, dependencies, and limits.
RUNTIME_PASS_SHA512 = {
    20: "e6b9850bdda20f447b32030f378e46a2dcb04fa708fa1960b376c63a85e32a5cb9663838af6fcb3eed991792e00f5cc148b51d7c9d19e547c580ba704c9e77bd",
    24: "2f252c0a22e613aff2246cb01f67c25927099afcdc721183540cba6eab75afc3cf8b601ab9c95991df85b28188aef41c33219a3a9cdc284c39381483659a899d",
    37: "b1ef38a5e9492f7b9295d8d2c4535e74e058d6c4b96fbfc8a5d8f37039f39a220e5ec162754b90ec8f2245a82c6b3ec726e6e706e0f11149ffd620ba69861f98",
    48: INSPECTED_SHA512[48],
    65: "1077eae5f13c8eb10fd5fb8aa933ea012724627087ce11727794a912b7e95d1a17eba974f46f9479ef57644d1082c0ff330a665645465338664ee0eeb2414e77",
    67: "05daa85e4bac2bf402a5d9a9210ee4375703690a0d40a7db71a7b1fc307430700b2ae3777aa9bb76c01bd5ab24883f32a007c6455b4aac80a80dcf75fcf3f562",
    69: INSPECTED_SHA512[69],
    73: "2cdaa2bf00bb8ce157aecd6d2be9d33b3e178333c09fae9ce0eeb628898726fdfeb70b1903ce242f2da2238f4e6488c1acfaaa72ccbf47c716354777f3c6a242",
    74: INSPECTED_SHA512[74],
    76: "ee11cfd6f3616effd4dc2ec5c5cb3532e4f5155eb0684c07976ca11bfc673e7844b3834360d389db74e225cff4934f5ab0bb550f09adcfb39726e98ce889689c",
    78: "c9862f34cac34c09109dec8257056f88228d0d751cf1c4f57627eff4cecfecae4c6685f8a06786b7a17f6ed21164a285b4b7242fd68dba0e22d2ad53d35eed78",
    79: "244f77d7bfee7ff8751a38b66fc4d741e064f230ab8ed25ca3c2f8a6f4b9c4140f72fef6d363f97ef33de5a5d1859c8f9de58529f236b781960b33c7919f68a8",
    86: "7bb37126abffd0c3f7291d4b292a67ef38517df2a766a94070e2f568696b4a4227650d44f2d1adc295c0f89e4c81644a1d06bd1f1583b2ca642a2009f34eda5f",
    90: "f1b7db6dc9a602d6bdcc2480e85238d92e99bb220181fa009a0c1eba009069f819563b04b8ff3346678a3933a4b2f820a8688301beb89bebc22b8c7a8e75c81c",
    92: "140e4ac40a4411fce82111ad51c98443764a8ded2f14a8857b3f9e5a733a5b6afebb39983def0b87f72bf5f6bf7c835eed7542d31e68c59d39fc654efab3e7e2",
    96: INSPECTED_SHA512[96],
    108: CF_ARTIFACT_SHA512[108],
    120: "c536662f9d47ad57a37419165ded14835b23ad6c3e82a920298ecd7ee074244b0b6062ef9cc7ea4501ddd35919a840faccd7fc64e43eb8df31e12076681c3c0d",
    125: "d888553c8a254c3654f8da2ae2cae0bb642594546c71988739c93bf6b18668145e0ce5b1c20ae0544b9b6019f17e4da944bd5bc17e4c6b73e7f1374cfa2c9db9",
    131: INSPECTED_SHA512[131],
    133: INSPECTED_SHA512[133],
    135: INSPECTED_SHA512[135],
    146: "18fc9c70d2958ad6a0e7106ca2a5659d664fe9d5001a02afbd0c7d6980749764fcd90203abb2b9c6d7b1c8e564e421be04dfca1aeb25974371d7deeabf4b96a3",
    151: "b7ef4ffc87b15dfa344373378a433f80f11eb66491b448e2b7d7e5c070a5d6ccaf3f8bc330f272b5ab1491d727e7c1e427e82d6d074157a074e0fa38b181d672",
    165: "77596fa36ed03564bdd290871d4987f8e7b24a626de99b1e23536a00e6400d0c6d4a6c528462338c88554817e7963308b0be97d1a2d55c9c138083a54ca2f36c",
    254: INSPECTED_SHA512[254],
    260: "2db769dd723f243a21e1881e7c9f825e9c193da6f2bed454b70cb6fa9e51c57f63fdcf017c0657bbd26f7bba30815413e27c74d3c7be0783390a96ee9baa4bf7",
    372: INSPECTED_SHA512[372],
    514: "796fa11d0f481b0af9adea76ea2c494086d63adca4650571f94e610ead1af3ba5d88db1d7a177266588fd0647a34d607bf45a75ebbb9639e8d6888035723934d",
}
RUNTIME_RECEIPT_DEPENDENCIES = {
    65: {
        "file": "deployer-1.1.0.jar",
        "pin": "Ft787w8j",
        "hash": {
            "sha512": "79de95ca85ccb17f622c9caff7a2dfded5dfb1845953010e0e9db662a9cf99545d9ba0aeb67a16ee21454525fdeb5eed88d683bc4271d3b2324870299ef4fd39"
        },
    },
    78: {
        "file": "linearbearingsfix-1.0.3.jar",
        "pin": "MQ6XuOMQ",
        "hash": {
            "sha512": "a468de73f1cd009cd7ad522e7c998d68ad2cdb397359e42e9872a172a1dbcbd0117c712d6ed7ed6fc94b6a9f5788e5cb9234b553f0f018269855844e1c2b00e9"
        },
    },
    151: {
        "file": "struts-1.3.1.jar",
        "pin": "BOTN7zzN",
        "hash": {
            "sha512": "f7c9c3b66c926c163a8c747d3b50c45589f1796711bc9de0e3bb3f024cb18a552e9b7df6e667b813d12aba50377a39a1cd80a493925f164deb89c8a9dc709f49"
        },
    },
    165: [
        {
            "file": "supermartijn642configlib-1.1.8-neoforge-mc1.21.jar",
            "pin": "qKL9jM75",
            "hash": {
                "sha512": "768d8ca178c5e653986f5131b7aeb7fa57ce7d32c16ed399ced01b273565a2b640130c55c7092747efeff40dbb0348876b18b415f59b0d16dd2c7f32f1798ce2"
            },
        },
        {
            "file": "supermartijn642corelib-1.1.26b-neoforge-mc1.21.jar",
            "pin": "Bmsxj5pY",
            "hash": {
                "sha512": "58b1e2becece6a41e49b62312a452bb4b8669ba802f0036c5f724ca75a17fd511a75646bf300fc787095402a30755cbd97f4d7d29e2265bc28420a88cfc65cc4"
            },
        },
    ],
    372: {
        "file": "almanac-neoforge-1.21.1-1.26.11.1.jar",
        "pin": "hvOxynOa",
        "hash": {
            "sha512": "f7928461882dfa3ebc1d75021b44d75fd9327e2bbc92863a9638907c0d58acdab2413cd6246a31f2e590dfb8731e5f5b326f5083983d01b894c4df439d27141c"
        },
    },
}
NOTES = {
    4: "Tier B: exact SSRD JAR: ServerLevelMixin.ssd$forceTickContraptionChunks and ChunkMapMixin.ssd$forceTrackContraptionChunks allocate ChunkPos and traverse Sable sublevels/plots on misses. Paired Spark/JFR with moving ships and multiple tracking players; record weak-client frame times.",
    19: "Trial stable 1.2.0; publisher marks alpha 1.2.1 BROKEN. [Issue #13](https://github.com/the-can-of-soup/soup_modrinth_issues/issues/13) was reported on Forge 1.20.1, not this control.",
    20: "Server-only: one full Copycat body went from mass 1.0 (paired control) to 0.01 before and after restart. Three unknown selectors, including a fence typo, did not apply; other shapes and ship balance unverified.",
    24: "Dual half-layer collisions differed by layer count, an empty half let the stand reach the floor, and two assembled blocks weighed 0.5 before and after restart. Manual placement, other shapes, fox behavior and performance untested.",
    37: "With Cyber Goggles’ automatic wearing check disabled only in the scratch client, the stressometer awarded after Curios head-slot equip, not before, and a fresh gauge awarded after restart. The vanilla helmet slot stayed empty. Manual equip, remote typewriter and performance untested.",
    48: "At tick 20 a horizontal sail fell 0.322 blocks farther and descended 0.184 blocks/s faster than the paired frozen control, before and after restart. Not a general flight improvement. Tier B: the lift-provider overwrite adds speed-squared soft-cap calculations per provider in the physics loop; profile matched sail counts.",
    65: "With exact Deployer 1.1.0 (Ft787w8j), a placed Altitude Gauge fed 202.50 to a fresh sign through a Create Display Link before and after restart. Ship movement, other modes and update latency untested.",
    67: "The command-spawned balloon on a stone pad rendered and retained the same Sable UUID, template metadata and mass of 19.25 after restart. An unsupported balloon lost height and blocks before rejoin; the flyover toggle reset on restart. Natural encounters, cause of the damage and performance remain unverified.",
    69: "A powered crafter produced the standard Sticky Tire. Command-loaded Offroad mounts retained the crafted stacks after restart; destroying saved and fresh mounts each dropped one, and the display wheel rendered. Manual mounting, other sizes, wall and ceiling grip untested. Tier B: StickyPhysics.applyStickyForces allocates Vector3d and StickyContext on the physics step; pair Spark/JFR at matched wheel/body counts.",
    73: "Powered vanilla crafters made compact mounts, a lateral mount and tiny tires. Only the lateral mount drove a perpendicular shaft at -16 RPM, including a fresh shaft after restart. Driving, drops, schematics and performance untested. Exact JAR declares All Rights Reserved; Modrinth lists MIT.",
    74: "Hopper-fed lava bucket, empty bucket remainder, redstone gating and exact reserve persistence/resume passed. Hand extraction and ship lift untested. Tier B: createburnerfuel$consumeFuel calls setChanged on each burning tick; compare matched powered burner counts with Spark/JFR.",
    76: "Sticky Copycat plus stone assembled at mass 3.0 before and after restart. Disassembly, crafting and friction unverified. JAR declares All Rights Reserved; publisher project lists GPL-3.0-or-later.",
    78: "With exact Linear Bearings Fix 1.0.3 (MQ6XuOMQ), the dedicated patch applied at both boots. A vanilla crafter made the converter; 16 RPM produced lamp power 2 and the saved setup responded again to motor removal and replacement. Sliding bearings, ship motion and performance untested. Both JARs declare All Rights Reserved; catalogs list Apache-2.0.",
    79: "Server-only: one basic hangar generated naturally on the frozen seed with Tectonic and Sparse Structures. The same saved jigsaw piece, four live block markers and client render passed after dedicated restart. Other templates, seeds, loot, generation cost and existing-world migration untested. JAR license unspecified; Modrinth lists All Rights Reserved.",
    80: "Fresh disposable world only; author intentionally raises Overworld height to Y=527 and warns against removal. Check Sparse Structures/Tectonic, safe base sites and flight routes.",
    84: "With Cable Facades 2.1.4 (XWCAtdzJ), nested Veil and existing TMRV, one trial showed a magenta Cover on stone after assembly and rejoin. Harness input and an incorrect mass expectation prevented a counted run. See receipts. JAR is MIT; catalog says All Rights Reserved. Open grid/rotation issues unverified.",
    86: "Powered vanilla crafters produced a normal Offroad tire and then a red tire from ingredients. Red tire and placed red levitite persisted after restart; other sizes/colors, wheel physics and levitite hardness unverified.",
    92: "A powered vanilla crafter made three angled sails from three Create white sails; the placed sail assembled in Sable at effective mass 0.25, retained the body and output after restart, and crafted fresh. The candidate repeats selector keys in its physics JSON, so its intended 0.125 rule does not select angled_sail. Other recipes, windmill lift/flight and performance untested.",
    96: "Opposed same-world kinetic connectors drove a separate shaft at 16 RPM after redstone pairing and after dedicated restart. Ship-to-dock transfer and fluids untested. Tier B: DockingConnectorCore.searchForPairs can allocate a Vector3d and call MagnetMap.findNearby during block ticks; compare matched extended connector counts and partner densities with Spark/JFR.",
    100: "Tier B: CameraPhysicsTargetSampler.sampleBlock allocates several Vector3d on misses, not on cached samples. Pair Spark/JFR with fixed camera count and static versus moving targets to distinguish cache effects.",
    108: "Both powered-crafter recipes made two glass envelopes, and conversion worked in both directions. Both placed blocks, saved output and live Aeronautics envelope/airtight tags survived restart; both models rendered. Installed on both scratch sides despite the catalog Server label. Balloon sealing, flight, manual placement, doors and performance untested.",
    115: "Exact author tag; required LazyCat and Thaumaturge to resolve before launch.",
    120: "A powered vanilla crafter made a gold coin stack; destroying one-, three- and eight-layer blocks dropped 4, 12 and 32 coins before and after restart. White placard recipe fails parsing on this exact pin despite an upstream source fix. Manual placement, other decorations and performance untested. JAR declares All Rights Reserved; Modrinth lists MIT.",
    125: "Both stationary millstone variants ground cobblestone at 64 RPM, retained gravel across dedicated restart and processed a fresh input after rejoin. Moving assemblies, other variants and performance untested.",
    131: "Hopper-fed stationary forges produced three steel ingots before restart and one bronze ingot from saved inputs afterward; unfueled progress stayed zero. Client reports missing forge crackle. Tier B: ForgeBlockEntity.tick marks dirty while cooking; compare matched fueled and idle forge counts with Spark/JFR.",
    133: "Tier B: ItemVaultBlockEntityMixin.createVibrantVaults$updateComparators scans height × width² and allocates BlockPos offsets before neighbor updates; compare equal-capacity vaults under repeated inventory changes in Spark/JFR. [Upstream #20](https://github.com/ZLT9/create-vibrant-vaults/issues/20) has a reporter crash (Create 6.0.10, NeoForge 21.1.231), not checked with player placement on 21.1.266. Both orange containers passed command placement, block-entity checks and reload.",
    135: "Feral Flare Lantern generated tracked invisible lights and cleared all checked positions on removal before and after restart. Tier B: its tick checks one tracked light per tick and generates candidates periodically; removal visits all tracked lights. Profile generation and bulk removal separately. Spawn suppression untested.",
    143: "Tier B: TweakedLinkedControllerClientHandler.renderOverlay allocates an ArrayList in its active draw path. Pair client JFR frame-time/allocation captures at matched input cadence; check packet rate separately rather than inferring unthrottled sync.",
    149: "Historical pin was Create: Food, not this project; start with publisher stable file and compare fluid recipes against Create: Food and Farmer’s Delight.",
    146: "A trial datapack slicer recipe cut kelp into dried kelp in a Create basin at -32 RPM, damaging the iron knife; the output and damage persisted across restart and a second cut succeeded. The converted Farmer's Delight cabbage recipe was not verified: a matching fixture recipe won the basin lookup. Belt/depot paths, mixing/filling recipes and performance untested.",
    151: "With exact Strut Your Stuff 1.3.1, powered crafters produced eight brass beams and six brass beam struts. The encased shaft drove an output at −16 RPM before and after restart, including a replacement shaft. Walk-on collision, schematics, moving assemblies and performance untested.",
    153: "Historical combined overlay hit `cfa$acceptSturdyGirder` redirect injection failure; not isolated. Reproduce on frozen control with only required dependencies; inspect girder-track interaction.",
    154: "Historical pin was Fantasizing Again, not this project. Published 0.2.5 is the only target-loader file; test cargo handling and track recipes.",
    165: "With exact Config Lib 1.1.8 and Core Lib 1.1.26b, a vanilla hopper fed plain and renamed cobblestone through the same item-ID allowlist while iron stayed in the hopper. Recovery kept renamed and plain stacks distinct across dedicated restart and accepted a fresh batch. Manual recovery, other can types and performance untested.",
    168: "Publisher labels the previously selected 1.0 artifact alpha. Do not replace the frozen selection with the older stable file without a behavior diff.",
    171: "Keep previously selected 1.1.3; publisher 1.1.4 belongs in a post-freeze update trial.",
    179: "Alternative TMRV pin only: remove the Updated fork in this isolated world; retain EMI and never run both TMRV variants. Compare recipe/plugin coverage.",
    198: "Preserve EMI/TMRV in the control. Test item grouping or recipe coverage in a separate overlay with no duplicate viewer UI; verify actual REMI mod ID before staging.",
    212: "Dependency-only probe, not a viewer replacement. Use real JEI only if exact mods.toml requires it on that side and the TMRV stub cannot satisfy it; no second client viewer UI.",
    220: "Intake identity ambiguous. Trial named candidate Alex’s Mobs Continued Delight with its own required dependencies; do not silently equate it to Alex’s Caves Delight.",
    242: "Trial explicitly named unofficial NeoForge continuation BetterEnd: New Dawn, not original BetterEnd. Fresh world; compare terrain, structures and access routes.",
    244: "Trial explicitly named unofficial NeoForge continuation BetterNether: New Dawn, not YUNG or original BetterNether. Fresh world; check ore/tier placement and Nether flight routes.",
    252: "Tier B: MobMixin.serverAiStep replaces AI for affected mobs and calls NearbyMobTracker.tick and BoidsSimulation.apply per mob. Compare matched affected populations over increasing shoal density in Spark/JFR; verify unaffected mobs separately.",
    254: "Thornshell Crab retaliation, loot-table output and dedicated reload passed with frozen GeckoLib 4.9.4 and no added JEI. Other assets produced load errors. Tier B: ThornshellCrabEntity.baseTick calls refreshDimensions and allocates a scoreboard helper via the tick procedure. Compare JFR allocations and Spark MSPT at matched mob counts; natural spawns and breeding unverified.",
    260: "Removed frozen Chunksmith 4.9.0 on both scratch sides; 9/9 remote Overworld chunks saved at minecraft:full before player visit and remained full after dedicated reload. Throughput, remote terrain rendering and pause/resume unverified; row 514 is a separate border variant. No canonical change.",
    269: "Exact MrCrayfish project; prior rejection used an unrelated Fabric artifact. Check config screens with existing keybinds.",
    270: "Trial with the selected Connector and exact required libraries only; check actual bridge behavior rather than adding unrelated Fabric mods.",
    296: "Old rejection describes a different mod (Duplicationless). Check fresh structures against Sparse Structures and Tectonic, and first-visit loot gates.",
    329: "Exact MrCrayfish project, not purely-framework. Publisher lists no stable target-loader file; trial beta with its actual dependent mod.",
    372: "Server-only with exact Almanac hvOxynOa and bundled Dungeon Config. Unlike the paired control, unnamed zombies dropped one picked-up sword each on despawn, including gear picked up before restart. Named keeper retained gear. Tier B: MobMixin.letmedespawn$beforeDespawn checks trial spawners and persistence enablers. Compare Spark/JFR at matched entity and spawner counts; spawner behavior untested.",
    373: "Trial named unofficial LightSpeedRe pin; original identity unconfirmed. Keep the previously selected version in freeze. Client side per publisher.",
    420: "Exact Connector beta; no stable target file. Test one declared bridge feature against control, retain native NeoForge pins.",
    430: "Publisher confirms 1.16.6 targets 1.21.1; misleading newer file name targets 26.3. Verify first-food and cumulative reward ceilings; configure if warranted.",
    431: "Tier B: ChunkStepMixin.streamsreflowing$deferUntilStreamRegionsReady can replace the worldgen step result with a stream-region future. Paired fresh-world exploration/pregen with fixed seed, radius and Tectonic/Sparse Structures; inspect stall tails and repeat after warmup.",
    435: "No matching standalone reference in the frozen control lock. Inspect jar-in-jar dependencies to avoid adding it twice; trial with a real consumer.",
    491: "Resource pack, not a mod JAR; pair optionally with Traveler’s Titles and check rendered title. Release redistribution is not cleared.",
    514: "With exact Chunky 1.4.23 and no Chunksmith on either scratch side, a loaded square border redirected a non-op teleport and periodically wrapped a stationary out-of-bounds player across X after bypass ended. Both paths passed after dedicated reload; ordinary crossing, cold destinations and visualization unverified.",
    539: "Tier B: SublevelMapRenderer.render allocates draw lists and walks getAllSubLevels with the map open. Pair client JFR frame-time/allocation captures at fixed zoom and body counts. Check disconnect reset separately; no leak demonstrated.",
    620: "Tier B: SoundEngineMixin.soundculling$updateActiveLoops snapshots active loops with Set.toArray before walking channels in the active unpaused path. Pair weak-client JFR with matched loop sources and audio settings, measuring allocations and frame times.",
}


def cf_id(url):
    if match := re.search(r"forgecdn\.net/files/(\d+)/(\d+)/", url):
        return int(match[1] + match[2].zfill(3))
    if match := re.search(r"/(?:files|download)/(\d+)(?:$|/)", url):
        return int(match[1])


def render(cache):
    def read(path):
        return json.loads(path.read_text())

    versions = read(cache / "modrinth-versions.json")
    projects = read(cache / "modrinth-projects.json")
    cf = read(cache / "curseforge-projects.json")
    with (RESEARCH / "candidate-reconsideration-ledger-2026-11-22.csv").open(newline="") as stream:
        old = list(csv.DictReader(stream))
    for entry in read(Path(__file__).with_name("additional-modrinth-pins.json")):
        version, project = entry["version"], entry["project"]
        versions[version["id"]] = version
        projects[project["id"]] = project
        row = dict.fromkeys(old[0], "")
        row.update(
            row=str(entry["row"]),
            candidate=entry["name"],
            file_url=next(f["url"] for f in version["files"] if f["primary"]),
        )
        old.append(row)
    canonical = {
        ident: p["files"][0]
        for p in read(CONTROL / "pakku-lock.json")["projects"]
        for ident in p["id"].values()
    }
    exports = {
        x["hashes"]["sha512"]: x for x in read(CONTROL / "export-pins.json")["external_refs"]
    }
    seen, decisions, overlays = {}, {}, {}
    for r in old:
        n = int(r["row"])
        note = NOTES.get(n, "")
        version, filename = r["version"], r["file_name"]
        sha, sha_algorithm = r["sha512"], "sha512"
        source, notice = r["source_url"], r["license"] or "notice not located"
        tracker, url, download = r["issues_url"], r["file_url"], r["file_url"]
        match = MR.search(url or r["version_url"])
        mr_pin = MR_PINS.get(n) or (match[1] if match else None)
        project_id, pin_id, dependencies, side = "", "", [], r["side"]
        channel = ""
        if mr_pin:
            v = versions[mr_pin]
            assert "1.21.1" in v["game_versions"] and "neoforge" in v["loaders"], (n, v["id"])
            p = projects[v["project_id"]]
            artifact = next((f for f in v["files"] if f["url"] == download), None) or next(
                f for f in v["files"] if f["primary"]
            )
            if n not in MR_PINS and sha:
                assert sha == artifact["hashes"]["sha512"], (n, v["id"])
            version, pin_id, channel = v["version_number"], v["id"], v["version_type"]
            project_id, side = p["id"], f"{p['client_side']}/{p['server_side']}"
            filename, download, sha = (
                artifact["filename"],
                artifact["url"],
                artifact["hashes"]["sha512"],
            )
            url = f"https://modrinth.com/mod/{p['slug']}/version/{pin_id}"
            source, tracker = p["source_url"] or source, p["issues_url"] or tracker
            notice = p["license"]["id"] or notice
            if p["license"]["url"]:
                notice = f"[{notice}]({p['license']['url']})"
            dependencies = v["dependencies"]
        elif file_id := CF_PINS.get(n, ("", cf_id(url)))[1]:
            p = cf.get(str(n), {})
            f = next((f for f in p.get("files", []) if f["id"] == file_id), {})
            if n in CF_FILES:
                slug, local_id, pid, filename, channel = CF_FILES[n]
                assert file_id == local_id
                url = f"{CF}{slug}/files/{file_id}"
                project_id = str(pid)
            else:
                assert f and (n == 491 or {"NeoForge", "1.21.1"} <= set(f["versions"])), (
                    n,
                    file_id,
                )
                url, project_id, filename, channel = f["url"], str(p["id"]), f["name"], f["type"]
                client, server = "Client" in f["versions"], "Server" in f["versions"]
                if client or server:
                    side = f"{'optional' if client else 'unsupported'}/{'optional' if server else 'unsupported'}"
            if n in CF_PINS:
                version = CF_PINS[n][2]
            pin_id = f"CF {file_id}"
            if n in CF_ARTIFACT_SHA512:
                assert not sha or sha == CF_ARTIFACT_SHA512[n], (n, sha)
                sha = CF_ARTIFACT_SHA512[n]
            lead, suffix = divmod(file_id, 1000)
            download = f"https://edge.forgecdn.net/files/{lead}/{suffix}/{quote(filename)}"
            if n in NOTICES:
                notice, source = NOTICES[n]
            if not source or n in (269, 329):
                source = url.rsplit("/files/", 1)[0] if not source else source
            if n in (269, 329):
                tracker = source + "/issues"
        elif n == 115:
            pin_id = "v1.2.2-NeoForge-1.21.1"
            source = "https://github.com/Black-Moss/Thaumaturge-Additions"
            sha_algorithm, sha = (
                "sha256",
                "36e212324b0a70a3a617a9698110730f7ebddd025f466ae698cf530339e2cd93",
            )
            url = source + "/releases/tag/" + pin_id
        if n in INSPECTED_SHA512:
            assert not sha or sha == INSPECTED_SHA512[n], (n, sha)
            sha = INSPECTED_SHA512[n]
        tier = "B" if n in INSPECTED_SHA512 else "—"
        if n in TOPICS:
            disposition, gate, note = (
                "TOPIC",
                "not a mod candidate",
                "Discovery topic, not an artifact or a rejected mod.",
            )
        elif n in NO_PIN:
            slug, finding = NO_PIN[n]
            disposition, gate, note = (
                "REJECT",
                "pin fails",
                f"[Official catalog](https://api.modrinth.com/v2/project/{slug}/version): {finding}.",
            )
        elif n == 466:
            disposition, gate, note = (
                "UNRESOLVED",
                "identity/pin unknown",
                "Intake only says `data`; no attributable exact project. Not rejected. Data Anchor is not evidenced as the intended mod.",
            )
        elif n == 491:
            disposition, gate = "ADD ASSET", "resource pack; loader n/a"
        elif n in (185, 199) or project_id in canonical or sha in exports:
            disposition, gate = "BASELINE", "already installed; no lock change"
            control = canonical.get(project_id) or (
                canonical["HVnmMxH1"] if n == 185 else canonical["sG4TqDb8"] if n == 199 else None
            )
            if control:
                version, pin_id, url = control["file_name"], control["id"], control["url"]
            if n == 185:
                notice = "Publisher shader license; preserve bundled notices"
                note = "Complementary Reimagined remains installed and off by default."
            elif n == 199:
                notice = "See installed EMI Ores publisher/JAR notices"
                note = "EMI Ores already supplies the requested ore data."
            else:
                note = note or "Exact canonical project ID or export SHA-512 match."
        elif n in DUPLICATES or (project_id and project_id in seen):
            prior = DUPLICATES[n] if n in DUPLICATES else seen[project_id]
            disposition, gate, note = (
                "DUPLICATE",
                f"see row {prior}",
                "Same project or candidate identity; no second installation or version update.",
            )
        elif n in (260, 514):
            disposition, gate = "HOLD", "keep Chunksmith"
            reason = (
                "Alternate pregenerator; out of scope while Chunksmith is retained."
                if n == 260
                else "Pinned NeoForge manifest mandates mod ID `chunky` >=1.4.10 on both sides. "
                "Chunksmith is not a substitute for that dependency."
            )
            note = reason + " Historical replacement-only [receipt](candidate-trials/receipts.md)."
        else:
            assert pin_id and url.startswith("https://"), (n, url)
            disposition, gate = "ADD", "pin pass; behavior open"
            tier = "B" if tier == "B" else "U"
            note = (
                note
                or "No demonstrated hard-gate failure. Local runtime, first-acquisition and hot-path applicability pending."
            )
            if project_id:
                seen[project_id] = n
            variant = {
                179: "tmrv-alternative",
                198: "viewer-integration",
                212: "dependency-only",
                260: "chunky-replacement",
                514: "chunky-border",
            }.get(n, "additive")
            runtime = "pending"
            # The border receipt applies only to the tested Chunky dependency (row 260).
            dependency_matches = (
                n != 514
                or overlays.get(260, {}).get("hash", {}).get("sha512") == RUNTIME_PASS_SHA512[260]
            )
            if sha and RUNTIME_PASS_SHA512.get(n) == sha and dependency_matches:
                runtime = "verified-isolated-0.1.2"
                note = "Frozen [0.1.2 receipt](candidate-trials/receipts.md). " + note
            overlays[n] = dict(
                row=n,
                name=r["candidate"],
                project_id=project_id or None,
                pin=pin_id,
                version=version,
                channel=channel or None,
                file=filename,
                publisher_pin=url,
                artifact_url=download,
                source=source or url,
                issue_tracker=tracker or None,
                notice=notice,
                reported_side=side,
                hash={sha_algorithm: sha} if sha else {},
                variant=variant,
                publisher_dependencies=dependencies,
                historical_dependencies=r["dependencies_resolved"]
                if n not in MR_PINS and n not in (149, 193, 269, 329, 430)
                else None,
                performance=tier,
                static_review_sha512=INSPECTED_SHA512.get(n),
                runtime=runtime,
            )
            receipt_deps = RUNTIME_RECEIPT_DEPENDENCIES.get(n)
            if receipt_deps and runtime == "verified-isolated-0.1.2":
                key = (
                    "runtime_dependencies"
                    if isinstance(receipt_deps, list)
                    else "runtime_dependency"
                )
                overlays[n][key] = receipt_deps
        decisions[n] = (
            r["candidate"],
            disposition,
            f"[{pin_id}]({url}) {version}" if pin_id and url else "—",
            notice + (f"; [source]({source})" if source else ""),
            gate,
            tier,
            note,
        )
    return decisions, overlays


def refresh_intake(root):
    """Publish current audit/readiness separately from historical decisions and scoring."""
    markdown = RESEARCH / "candidate-decisions.md"
    ledger = RESEARCH / "candidate-reconsideration-ledger-2026-11-22.csv"
    repo = RESEARCH.parent
    subprocess.run(["./.auto/measure.sh", "--audit-index"], cwd=repo, check=True)
    index = {entry["row"]: entry["directory"] for entry in json.loads(
        (root / "verified-index.json").read_text())["entries"]}
    history = [entry for line in (repo / ".auto/log.jsonl").read_text().splitlines()
               if (entry := json.loads(line)).get("asi", {}).get("mode") == "isolated-intake"]
    attempts = Counter(entry["asi"]["row"] for entry in history)
    failed = Counter(entry["asi"]["row"] for entry in history
                     if entry["status"] in {"crash", "checks_failed"})
    with ledger.open(newline="") as stream:
        reader = csv.DictReader(stream)
        old = {int(entry["row"]): entry for entry in reader}
        fields = list(reader.fieldnames or ())
    queue = {spec["row"]: spec for line in Path(__file__).with_name("queue.jsonl").read_text().splitlines()
             if (spec := json.loads(line))}
    headings = ("intake_disposition", "trial_state", "exact_intake_pin", "intake_perf_tier",
                "intake_next_action", "current_receipt", "native_attempts", "native_failures")
    source = subprocess.check_output(["git", "show", "c8e452b^:research/candidates.csv"],
                                     cwd=repo, text=True).splitlines()
    original = [row["candidate"] for row in csv.DictReader(source)]
    assert len(original) == 646 and all(old[n]["candidate"] == name for n, name in enumerate(original, 1))
    lines, dispositions, readiness = [], Counter(), Counter()
    for line in markdown.read_text().splitlines():
        if not re.match(r"^\| \d+ \|", line):
            lines.append(line)
            continue
        raw, name, disposition, pin, notice, gate, tier, *notes = re.split(r"(?<!\\) \| ", line[2:-2])
        evidence = notes[-1]
        row = int(raw)
        disposition = {"BASELINE": "INHERITED", "TOPIC": "ADD", "ADD ASSET": "ADD",
                       "REJECT": "HOLD", "UNRESOLVED": "ADD"}.get(disposition, disposition)
        if row in {260, 514}:
            disposition = "OUT_OF_SCOPE"
        spec = queue.get(row, {})
        state, action = "—", gate
        if disposition == "ADD":
            if row in index:
                state, action = "trial passed", "Current isolated receipt; broader compatibility and performance unproven."
            elif failed[row]:
                state, action = "trial failed", "Inspect retained failure evidence, patch if warranted, and rerun."
            elif row in TOPICS or row == 466:
                state, action = "needs pin research", "Identify a specific project, then verify the exact pin."
            elif row == 491:
                state, action = "needs probe", "Verify exact resource-pack bytes and a rendered title; no mod-JAR credit."
            elif spec.get("runtime") == "verified-isolated-0.1.2":
                state, action = "ready", "Rerun the exact-pin probe through native experiment; historical receipt is not current."
            elif not spec.get("hash"):
                state, action = "needs pin research", "Verify the exact NeoForge 1.21.1 artifact and hash."
            else:
                state, action = "needs probe", "Resolve transitive pins/sides; stage a meaningful in-world probe."
            if tier == "B":
                action += " Run the paired workload noted in the evidence."
        suffix = f" `{index[row]}`." if row in index else ""
        lines.append("| " + " | ".join((raw, name, disposition, pin, notice, gate, tier,
                       f"{state}. {action}{suffix}", evidence)) + " |")
        if row in old:
            old[row].update(zip(headings, (disposition, state, pin, tier, action, index.get(row, ""),
                                           attempts[row], failed[row]), strict=True))
        if row <= 646:
            dispositions[disposition] += 1
            if disposition == "ADD":
                readiness[state] += 1
    assert sum(dispositions.values()) == 646 and dispositions["OUT_OF_SCOPE"] == 2
    assert set(index) <= set(queue)
    extras = len(TOPICS) + 1  # Discovery prompts and row 491 are not distinct mod candidates.
    distinct = dispositions["ADD"] - extras
    rate = distinct / (distinct + dispositions["HOLD"])
    audit = "**Audit (646 original rows; 644 in scope):** " + ", ".join(
        f"{key} {dispositions[key]}" for key in ("ADD", "HOLD", "DUPLICATE", "INHERITED", "REJECTED",
                                                 "OUT_OF_SCOPE"))
    kept = (f"**Keep rate (distinct net-new mod candidates):** {distinct}/{distinct + dispositions['HOLD']} "
            f"({rate:.1%}); includes pending ADD, excludes seven discovery prompts and one resource pack. "
            "The unresolved named row is included provisionally. Not a trial pass rate.")
    states = "**Original ADD readiness:** " + ", ".join(f"{key}: {readiness[key]}" for key in sorted(readiness)) + "."
    current = (f"**Current 0.1.2 isolated index:** {len(index)} validated additions across {len(history)} native attempts "
               f"({sum(failed.values())} failures; {sum(entry.get('timing', {}).get('runSeconds', 0) for entry in history) / 60:.1f} min machine time). "
               "See [current intake receipts](candidate-trials/receipts.md#current-intake-index).")
    for i, line in enumerate(lines):
        if line.startswith("**Audit"):
            lines[i] = audit
        elif line.startswith(("**Kept:", "**Keep rate")):
            lines[i] = kept
        elif line.startswith("**Original ADD readiness:"):
            lines[i] = states
        elif line.startswith("**Current 0.1.2 isolated index:"):
            lines[i] = current
        elif line.startswith("| Row |"):
            lines[i] = "| Row | Candidate | Decision | Exact pin | Notice / source | Gate | Perf | State / next action | Historical / pin evidence |"
            lines[i+1] = "| " + " | ".join(["---"] * 9) + " |"
    if not any(line.startswith("**Current 0.1.2 isolated index:") for line in lines):
        i = next(i for i, line in enumerate(lines) if line.startswith("**Frozen 0.1.2:"))
        lines[i:i] = [states, "", current, ""]
    markdown.write_text("\n".join(lines) + "\n")
    with ledger.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, [*fields, *(field for field in headings if field not in fields)],
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(old.values())
    receipts = Path(__file__).with_name("receipts.md")
    title = "\n## Current intake index\n"
    historical, _, tail = receipts.read_text().partition(title)
    _, boundary, checkpoints = tail.partition("\n## Current checkpoint evidence\n")
    rows = ["", current.split(" See [", 1)[0], "",
            "| Row | Pin | Native attempts | Current receipt under `run/candidate-intake/` |",
            "| --- | --- | --- | --- |"]
    for row, directory in sorted(index.items()):
        pin = json.loads((root / directory / "pin.json").read_text())["pin"]
        rows.append(f"| {row} | `{pin}` | {attempts[row]} | `{directory}` |")
    receipts.write_text(historical.rstrip() + "\n" + title + "\n".join(rows) + "\n" + boundary + checkpoints)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--refresh-intake":
        refresh_intake(Path(sys.argv[2]))
        return
    decisions, overlays = render(Path(sys.argv[1]))
    counts = Counter(d[1] for d in decisions.values())
    mod_count = len(decisions) - counts["TOPIC"] - counts["ADD ASSET"]
    keep = counts["ADD"] + counts["BASELINE"] + counts["DUPLICATE"]
    passed = sum(x["runtime"] == "verified-isolated-0.1.2" for x in overlays.values())
    headings = (
        "Row",
        "Candidate",
        "Decision",
        "Exact pin",
        "Notice / source",
        "Gate",
        "Perf",
        "Evidence / next check",
    )
    lines = [
        "# Candidate decisions",
        "",
        "**ADD means an isolated trial, not adoption or a verified gameplay result.** The shipped Pakku lock and export pins were not changed.",
        "",
        f"**Audit:** {counts['ADD']} new mod trials, {counts['BASELINE']} already in the control, {counts['DUPLICATE']} duplicate rows, {counts['HOLD']} policy holds, {counts['REJECT']} pin failures, {counts['UNRESOLVED']} unresolved identity, {counts['ADD ASSET']} optional asset and {counts['TOPIC']} discovery topics; {len(decisions)} rows total.",
        f"**Kept:** {keep}/{mod_count} mod intake rows ({keep / mod_count:.1%}); {counts['ADD']}/{mod_count} queue new mod trials ({counts['ADD'] / mod_count:.1%}). Duplicates and installed content do not count as net adds.",
        "",
        "Pins are the selected artifact, not a silent upgrade. Hosted file IDs are exact publisher pins; source is linked separately when published. Check the exact archive hash and embedded notices before staging. Published notices are not release permission.",
        "",
        "**Evidence:** B = exact-archive static finding, unmeasured; U = no exact hot-path verdict yet, including unreviewed candidates; — = no new performance decision. The [trial queue](candidate-trials/queue.jsonl) records the inspected archive hashes. No Tier A performance exclusions.",
        "",
        f"**Frozen 0.1.2:** {passed} isolated runtime passes in the [trial receipts](candidate-trials/receipts.md). Historical checks do not count.",
        "",
        "See the [overlay queue and protocol](candidate-trials/README.md), [historical intake evidence](candidate-reconsideration-ledger-2026-11-22.csv) and [historical in-game receipts](candidate-ingame-trials-20261123.md).",
        "",
        "| " + " | ".join(headings) + " |",
        "| " + " | ".join(["---"] * len(headings)) + " |",
    ]
    lines.extend(
        "| " + " | ".join(str(x).replace("|", r"\|").replace("\n", " ") for x in (n, *d)) + " |"
        for n, d in decisions.items()
    )
    (RESEARCH / "candidate-decisions.md").write_text("\n".join(lines) + "\n")
    output = RESEARCH / "candidate-trials/queue.jsonl"
    output.write_text(
        "".join(
            json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n"
            for x in overlays.values()
        )
    )
    print(dict(counts))


if __name__ == "__main__":
    main()
