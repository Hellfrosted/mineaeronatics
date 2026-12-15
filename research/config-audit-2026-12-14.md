# Mineaeronatics mod-config audit — 2026-12-14

Scope: every project in `pakku/full-source/pakku-lock.json`, classified from the
config files themselves. Rawest material used, in order: generated instance
configs (`/var/opencode-tmp/server-test-027/config/` + `defaultconfigs/`,
client `/home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-13-promote-473/client-test/config/`),
shipped pack config (`overrides/config/`, `defaultconfigs/`, `side-overrides/`),
then JAR registration bytecode (`javap`) where a file was missing. Reference
checklists (Charles: MC-Optimization-Guide 1.21.1 list; Wesley1808 ServerCore
`docs/config/OPTIMIZED.md`) were used only to label deliberate-vs-accidental
divergence, never as requirements. No Minecraft boot was performed.

Proof levels used below: 1=asserted, 2=pointed at the line/class,
3=walked the failure (bytecode + boot-generated files compared),
4=ran code (only reached via other people's instance boots — files they
produced are quoted as such), 5=reproduced in a running app (none claimed).

## Correction — 2026-12-14 post-audit client defaults

After this audit: the exact lock jar for Better Block Entities
(`bbe-neoforge-1.3.4+mc1.21.1.jar`) was located in
`run/candidate-intake/artifacts/`, its config registration verified by
`javap` (`config/BBEConfig.json`; `misc.shademode` IntegerOption,
`ShadeMode.map(0)=SODIUM`; `misc.update_scheduler` IntegerOption,
`UpdateSchedulerType.map(1)=SMART`), and a shipped client config created
at `side-overrides/client/config/BBEConfig.json` setting shademode=SODIUM
and update_scheduler=SMART. `better-block-entities` therefore moves from
client-only-unverified to **shipped-override** (counts amended below:
shipped-override 15→16, client-only-unverified 9→8). A shipped
`side-overrides/client/options.txt` (`guiScale:3`) was added at the same
time; it is not a mod config and does not affect mod counts. Private
Pakku staging mirror is left to the coordinator's export step.

## Resolution pass — 2026-12-14 (post-audit, static fixes applied)

Pakku staging verified (sub-agent, repo evidence): both new client files
land only in `client.mrpack` as `overrides/options.txt` and
`overrides/config/BBEConfig.json` via
`pakku/project-exports.py:57-74` (no root allowlist in the main pipeline);
the disposable `pakku/prism-payload.py:15,18-23` helper would reject a
root `options.txt` but has no non-test caller and is not the documented
install path. Overwrite-on-update semantics are **not settled by repo
evidence** (`AGENTS.md` build/install precautions: in-place Prism updates unverified;
only fresh installs exercised) — flagged for the coordinator, not assumed.
`tools/validate-pack.py` gates only sha256 syntax/prefix/duplicates for
these lines; the full build's `pakku/stage-private-inputs.sh:9-14`
verifies private staged files exist and hash-match (tracked
`side-overrides/` references are never compared by any tool — private
mirror divergence would be silent).

Statically proven fixes applied in the worktree (separate commit, below):
C1 dead ServerCore keys removed from shipped `config.yml`; C2 missing
Create Connected keys added to shipped common config; C9 redundant
ModernFix override line removed; C7 FTBChecker corrected after reviewer
bytecode check — the jar registers a Toml4j serializer, so the shipped
`ftbchecker.json` was never loaded (details in C7 Resolution); dead JSON
deleted and `ftbchecker.toml` shipped with trio true, rest false, per
user decision. `overrides.sha256` updated for all touched files;
`validate-pack.py` passes.

Residue resolved statically: GA2 `compat.toml` defaults extracted by
`javap` (`CompatConfig` static init: `takeOver` default true,
`worldgenWarnings` default `"hidden"`) — both shipped values are tuned.
WorldBackup (FastAsyncBackups) config surface is a single int
`backupLimit` (ctor default 10) in `backup/backup_config.json`, loaded
if present (`BackupConfig.load`); absent after boot because save is not
invoked at boot — default 10 applies (C8 upgraded, proof 3). ToadLib's
exact lock jar (SHA-512 verified in candidate artifacts) was initially
misread as framework-only and reclassified no-config-surface; reviewer
bytecode check (verified here) shows it ships `ToadLibConfig extends
ToadConfig` (`showCfgButton`, `tooltipLineLength`; `ToadConfig.getConfig`
resolves `FMLPaths.CONFIGDIR` + path + `.txt`) — reclassification
**withdrawn**: ToadLib stays client-only-unverified (no generated file
in the designated client instance). Counts stand at 16/2/377/208/8 = 611. GPUBooster and
Item Descriptions exact jars likewise SHA-512-verified in candidate
artifacts with config registration proven (`GBConfig extends
ToadConfig`; Kaleido `ModConfig extends ReflectiveConfig`) — both stay
client-only-unverified (no generated file in the designated client
instance) at improved proof.

Runtime items C3/C4/C5/C6/C11 were **not** booted in this pass (per
instruction). Coordinator-thread isolated-boot protocol, two boots per
arm, judging on config-rewrite diffs + log exception greps + stated
probes: C3 chunk stack — arms {C2ME+VMP}, {+GA2 chunk-loading present},
{+Chunksmith on}; observables: startup warnings, whether GA2's section
is inert under C2ME, chunk-load timing over a fixed-radius fresh-world
pregen. C4 merging — arms {ServerCore radii as shipped}, {+Lithium item
merging disabled via its mixin toggle}, {ServerCore radii 0}; observable:
item/XP stack-merge counts from a dispenser drop rig. C5 despawn — arms
{LMD spawner despawn on/off} × {Apothic delay 600/0}; observable:
spawner-mob persistence over fixed tick windows. C6 leaves — fresh
client with only shipped `moreculling.json` (no toml): does boot 1
regenerate toml with `CHECK` or `DEFAULT`, does the json survive?
C11 fantasizing — client singleplayer fresh world with shipped server
toml in `config/` vs in `defaultconfigs/`; observable: engine values
after world load on both boots.

## 0. Count discrepancy and instance/lock skew (read first)

- The brief says 612 projects at `origin/main f41c373+`. The lock file at both
  `f41c373` and worktree HEAD `d77d529` contains **611 projects** (verified by
  parsing both revisions). All 611 are classified below. The missing 612th is
  unaccounted for in the lock; the pack additionally ships 68 `external_refs`
  + 2 embedded jars listed only in `pakku/full-source/export-pins.json`
  (e.g. `ftbchecker`, `cablecars`, `thaumaturge`, `createpropellers`,
  `generatoraccelerator2`), which are **not** lock projects.
- The two designated instances lag the lock: 587 of 611 lock jars match a
  same-named jar in the instances; 24 do not (listed in §5). Three CLIENT lock
  mods have no jar in either instance at all (a fourth, `better-block-entities`,
  was located in candidate artifacts — see Correction note). Classifications that rest on an
  older jar are marked where it matters.
- Worktree HEAD (`d77d529`) adds shipped `ftbchecker.json` for an
  export-pins jar that is absent from both designated instances.

## 1. Classification of every lock project (611)

Precedence: shipped-override > shipped-defaultconfig > generated-default-only
> client-only-unverified / no-config-surface. A project is
"generated-default-only" if a config file/dir owned by it exists in the
server instance `config/`+`defaultconfigs/` or the client instance `config/`
(not shipped). Ownership was assigned per top-level entry by, in order:
manual jar-string evidence, primary `modId` from each jar's
`META-INF/neoforge.mods.toml` (exact, then `-`/`_`-normalized
prefix/exact match, longest modId wins), nested-jar modIds inside the
Create Aeronautics bundled jar (`aeronautics`, `offroad`, `simulated` →
lock project `create-aeronautics`), and hand-resolved names verified
against jar contents (e.g. `ccl.cfg`→CodeChickenLib, `xptome.toml`→`xp-tome`,
`iteminteractions-*`→`inventory-interactions`, `CSC/`→`createschematicchecker`).

| Class | Count |
|---|---:|
| shipped-override | 16 |
| shipped-defaultconfig | 2 |
| generated-default-only | 377 |
| no-config-surface | 208 |
| client-only-unverified | 8 |
| **Total** | **611** |

### 1.1 shipped-override (16)
better-block-entities, create-aeronautics, create-connected, create-electro-energetics, create-fantasizing-again, createnuclear, immediatelyfast, mixin-helper, modernfix, moreculling, sable, sable-floaters, sable_beyond, servercore, sparsestructures, tectonic

`better-block-entities`, `immediatelyfast` and `moreculling` ship via `side-overrides/client/config/`;
all others via `overrides/config/`. `create-aeronautics` owns three files via
its nested bundled mods (see §2).

### 1.2 shipped-defaultconfig (2)
create, create-deep-seas

Root `defaultconfigs/create-server.toml` (Create) and
`defaultconfigs/create_submarine-server.toml` (Create Deep Seas, modId
`create_submarine` in its multi-mod jar). Both are deliberate 1-key partial
templates — see §2.

### 1.3 generated-default-only (377)
3dskinlayers, accessories, aces-spell-utils, achievements-optimizer, adaptive-performance-tweaks, advancedperipherals, aero_cam_sync, aeroclaims, aeroengine, aeronautics-joy-of-creation, aeronautics-military-structures, aeronautics-structures, aeronautics-wind-sound, aether, aether-emissivity, ai-improvements, alexs-caves-unofficial-port, alexs-mobs-1.21.1, alexs-mobs-continued-delight, almanac, almostunified, ambush, amendments, apotheosis, apothic-spawners, appleskin, apprentices-codex, ars-nouveau, asynclogger, asyncparticles, attributefix, azimuth-api, azurelib, badoptimizations, bathymetry, bclib-neoforge, better-advancements, better-archeology, better-combat, better-modlist, better-third-person, bettergrassify, betternether-neoforge, beyond_storage_addon, beyonddimensions, biolith, bits-n-tracks-ce, blueprint, boat-item-view, bosses-of-mass-destruction-forge, bountiful, bountiful-fares, brewin-and-chewin, c2me-neoforge, cable-facades, carry-on, cc-graphics, cc-hud-glasses, cc-terminals, cc-tweaked, charm-of-undying, chat-heads, chefs-delight, chunksmith, citadel, clientsort, coasters-engineered, codechicken-lib, codxlib, colorwheel, combat-roll, comforts, cooking-for-blockheads, corail-tombstone, crafting-on-a-stick, crafting-tweaks, craftpresence, crash-assistant, crawl, create-aero-cables, create-aeronautics-automated-logistics, create-aeronautics-burner-fuel, create-aeronautics-climbable-rope, create-aeronautics-compact-controls, create-aeronautics-discovery, create-aeronautics-offroad-addon-stickywheels, create-aeronautics-throwable-rope-connector, create-aeroworks, create-alloyed, create-armored-constructs, create-assembly-animations, create-avionics, create-big-cannons, create-big-cannons-advanced-technologies, create-big-cannons-going-ballistic, create-bits-n-bobs, create-blueprinted, create-coasters-simulated, create-cosmonatics, create-design-n-decor, create-dragons-plus, create-enchantment-industry, create-fast-schematic-cannon, create-food, create-garnished, create-hostile-skies, create-immersive-signals, create-manned-cannons-an-ambush-addon, create-metalwork, create-mixed-casing, create-more-girder, create-more-package-couriers, create-offroad-narrow-roads, create-pantographs-and-wires, create-parallel-tracks, create-radars, create-rail-grinding, create-railways-navigator, create-rolling-tones, create-schematic-preview, create-sound-of-steam, create-steam-n-rails-1.21.1, create-storage-neo-forge, create-the-air-war, create-tilting-controls, create-towed, create-tweaked-controllers, create-upsizing, create-wings-plus, create-wizardry, create_oxidized, createengenieering, createschematicchecker, createtreadmill, creativecore, creeper-overhaul, cristel-lib, curios, dark-doppelganger, deep-aether, delightful-creators, deployer, display-delight, do-a-barrel-roll, dragonlib, dungeons_delight, durability-tooltip, dynamic-village, dynamicsurroundingsfabric, easy-anvils, easy-magic, easy-mob-farm, easy-npc-core, elemental-wizards-rpg, elysium-api, emi, emi-ores, emi-recipe-sharing, emojiful, emotecraft, enchantment-descriptions, ender-storage, enderman-overhaul, enhanced-celestials-2-core, enhanced-celestials-2-default-lunar-events, enhanced-celestials-2-shader-support, entity-model-features, entityculling, entitytexturefeatures, epic-fight, equipment-compare, etcetera, etched, euphoria-patches, every-compat, explorers-compass, exposure, extradelight, extrastorage, farmers-delight, farmers-delight-extended, fast-paintings, fastleafdecay, fastsuite, fastworkbench, featurify, ferrite-core, field-guide, first-person-model, flerovium, flib, forbidden-arcanus, forcemaster-rpg-class, forgified-fabric-api, friends-and-foes-forge, functional-storage, fzzy-config, galosphere, gears-n-kinetics, glow-sticks, graphene, guard-villagers, handson-delight, hots-aerostuff, idas, immersive-armors, immersive-optimization, immersive-overlays, integrated-api, integrated-villages, inventory-essentials, inventory-interactions, inventory-particles, iris, irons-spells-n-spellbooks, irons-spells-n-spellbooks-restricitons, ironsable, it-takes-a-pillage-continuation, ixeris, jade, jadens-nether-expansion, jamlib, jaopca, journeymap, just-enough-resources-jer, just-hammers, just-zoom, justenoughbreeding, kleeslabs, konkrete, krypton-fnp, l_enders-cataclysm, labels, ldlib, leaves-be-gone, legendary-tooltips, lets-do-camping, lets-do-farm-charm, lets-do-foundation, lets-do-herbalbrews, libipn, lithium, lithostitched, littletiles, lmd, lmft, loconautics, lodestonelib, lootr, make_bubbles_pop, map-atlases-forge, mezzconfig, midnightlib, mmmmmmmmmmmm, modelfix, modern-train-parts, modonomicon, mods-optimizer, monolib, moonlight, more-bows-and-arrows, more-rpg-library, moretraffic, mouse-tweaks, mowzies-mobs, mythic-upgrades, natures-compass, nemos-inventory-sorting, no-see-no-tick, notenoughrecipebook, ntgl, numismatics, observable, online-emotes, open-loader, open-parties-and-claims, packet-fixer, parcool, parcoolxsable, particle-core, patchouli, paxi, pehkui, photon-editor, placebo, project-vibrant-journeys, put-a-plug-in-it, quark, railways-untold, random-optimization, reckless-trial-spawners, refined-cooking, refined-storage, reliable-emi, relics-mod, repurposed-structures-forge, resourceful-config, ribbits, rightclickharvest, rpl, runiclib, sable-schematic-tool, saturn, schematicians-goggles, simple-datapacks, simple-storage-network, simple-voice-chat, slice-and-dice, sodium, sophisticated-backpacks, sophisticated-core, sophisticated-inventory-interactions, sophisticated-jei-index, sophisticated-sorter, sophisticated-storage, sort-it-out, sound-physics-remastered, spark, spell-engine, spell-power, spells-gone-wrong, spelunkery, ssrd, stackable127, storagedrawers, streams-reflowing, structure-generation-improver-sgi-foundations, structure-layout-optimizer, structurify, supplementaries, synaxis, tabtps, terrablender, terralith, tfmg-community-edition, the-ancient-trinkets-index, the-graveyard-fabric, the-roads-more-travelled, theurgy, tips, titanium, toast-control, toms-storage, torchmaster, towns-and-towers, trafficcraft, trash-cans, trashslot, travelers-titles, vanillabackport, very-many-players-neoforge, villagerstradingplus, vista_tv, visual-workbench, vs-hose-connectors, winds-spellbooks, wizards, worldweaver-neoforge, xaeros-minimap, xaeros-world-map, xp-from-harvest, xp-tome, yacl, yungs-better-caves, yungs-better-desert-temples, yungs-better-dungeons, yungs-better-end-island, yungs-better-jungle-temples, yungs-better-mineshafts, yungs-better-nether-fortresses, yungs-better-ocean-monuments, yungs-better-strongholds, yungs-better-witch-huts, yungs-cave-biomes, yungs-menu-tweaks, zeta, zfastnoise

### 1.4 no-config-surface (208)
abnormals-delight, aeroie, aeromancy-additions, aeronautics-dyeable-components, aeronautics-preflight-checklist, aeronautics-propeller-blur, aether-basic-ores, ambient-environment, ambientsounds, amplified-nether, ancient-remnants, another-furniture, apollib, apothic-attributes, apothic-enchanting, architectury-api, armor-model-api, artifacts, asphodel-api, athena-ctm, autochefs-delight, azurelib-armor, balm, bbrb, better-stats, big-contraptions, big-tires, blocks-bogies, bookshelf-lib, borninchaos, bundle-api, caelus, carryon-aeronautics-compat, cc-tweaked-unicode-support, cerbons-api, cgs, cherished-worlds, chipped, cleancut, cloth-config, clumps, collective, complementary-reimagined, connected-glass, controlling, corgilib, crafting-station-jei-edition-updated, crate-delight, create-aeronautics-compatability, create-aeronautics-covers, create-aeronautics-encased-fluid-pipes, create-aeronautics-structures, create-aeronautics-tournament, create-aeronautics-x-curios-api-compat, create-big-pharma, create-ca, create-ccbr, create-compatible-storage, create-compressed, create-continuum-vanilla-backport-integration, create-contraption-terminals, create-copper-zinc, create-deco, create-deep-seas-lava-fix, create-delete-and-repeat, create-docking-connectors-plus, create-framed, create-geology, create-let-the-adventure-begin, create-pattern-schematics, create-threaded-trains, create-train-lights, create-train-parts, create-trainutilities, create-vibrant-vaults, create-walking-steel, create-xaeros-map, createbetterfps, data-anchor, dawn-of-time, diagonal-fences, diegesis-api, displaycase, double-doors, dragon-scale, dragonsteel-more-magic-series, dungeons-and-taverns, easy-arcane-an-irons-spells-spellbooks-addon, easy-model-entities, easy-shulker-boxes, edivadlib, elemental-metals-magical-metallurgy-series, elytra-slot, emi-create-schematics, emi-trades-reborn, emiffect, extra-mod-integrations, fa-player-extension, farmers-pizzeria, fast-item-frames, fastasyncbackups, fastfurnace, forge-config-api-port, fragmentum, fresh-animations, fresh-animations-extensions, friends-and-foes-beekeeper-hut-forge, friends-and-foes-flowery-mooblooms-forge, fusion-connected-textures, gateways-to-eternity, geckolib, geophilic, geophilic-backport, handcrafted, highlight, hybrid-api, hybrid-birds, iceberg, incubation, integrated-dungeons-arise, integrated-patches, integrated-seven-seas, integrated-stronghold, iron-ender-chests, irons-lib, irons-spellbooks-arcane-essence-blocks, irons-spells-n-spellbooks-unstable-magic, ironsable-x-winds-spellbooks, iss-food-spelling, jade-addons-forge, jinxedlib, just-enough-professions-jep, kambrik, kotlin-for-forge, kubejs, linear-bearing, linear-bearings-fix, lionfish-api, macaws-bridges, macaws-fences-and-walls, macaws-roofs, macaws-windows, mafglib, more-craftings-of-runes, more-runes-more-magic-series, mossylib, netherportalfix, nexuslib, not-enough-trials, nullscape, obe, or-lib, owo-lib, pillager-caravans, platform, playeranimator, polymorph, prickle, prism-lib, puzzles-lib, ranged-weapon-api, rechiseled, rechiseled-create, redirected, reeses-sodium-options, reliquified-artifacts, resourceful-lib, rhino, rolled-homongenous-forked, runes, sable-vmp-compatibility, sablecompat, searchables, shatterbyte-lib, simulated-gauges, snassets-library-general, sophisticated-storage-create-integration, sophisticated-storage-in-motion, stacked-blocks, storage-delight, structory, structure-pool-api, strut-your-stuff, supermartijn642s-config-lib, supermartijn642s-core-lib, tcdcommons, terraphilic, thaumon, the-magic-mirror, tidal-towns, track-api, tree-giant, txnilib, unilib, valhelsia-core, valiant-irons-spells-n-spellbooks-addon, villages-and-pillages, when-dungeons-arise, when-dungeons-arise-seven-seas, wicked-hands, wits, wunderlib-neoforge, xaero-train-map, yeetus-experimentus, yungs-api, yungs-bridges, yungs-extras, zerocore

No shipped file, no generated file in either designated instance, and (for
the jar-present majority) no `registerConfig`/`ModConfigSpec` hit and no
dedicated config class in the jar scan. Includes the 3 resource packs and
1 shader in the lock (`fresh-animations`, `fresh-animations-extensions`,
`fa-player-extension`, `complementary-reimagined`): zips in the client
instance's `resourcepacks/`/`shaderpacks/`, no mod-config surface.
Sub-note: 55 of these *do* have jar-level config registration
evidence but generated no file in the designated instances — they are
"registered-but-not-generated-here", listed in §5, and should not be read as
"this mod has no config anywhere".

### 1.5 client-only-unverified (8)
betterf3, create-cyber-goggles, emixx, gnetum, gputape, item-descriptions, resourcify, toadlib

No readable config in the designated client instance. `gputape` and
`item-descriptions`: no generated file in the designated instance (exact
jars since located in candidate artifacts, SHA-512 verified against the
lock; config registration proven by `javap`, contents unverified).
`toadlib` likewise: its exact jar registers its own config
(`ToadLibConfig`), but no generated file exists in the designated
client instance (see Resolution pass). (`better-block-entities` likewise moved out — see the
Correction note; config shipped.) `betterf3`/`emixx`/`resourcify`/`gnetum`/`create-cyber-goggles`: jar
config evidence exists (below, §5) but the named file is absent from the
client instance config dir. Per the brief, no client boot was performed to
generate them.

## 2. Shipped configs vs mod defaults (tuned / untouched / stale)

Method per file: value-level diff shipped vs server-instance and
client-instance generated files (hash-only diffs are formatting/comments);
"shipped value ≠ default" taken from, in order: the `# Default:` comments
NeoForge writes into generated TOMLs, `javap -c` on the mod's Config classes
(`define`/`defineInRange` argument order), and statements inside the shipped
files themselves. Stale-key test: shipped key leaf searched as a literal in
the pinned jar's class bytes; a miss is only claimed stale when the
boot-generated file also drops/never-confirms it (dynamic key names are
constructed at runtime — see CreatePropellers/Simulated below).

| Shipped file | Owner (lock unless noted) | Key count | Tuned vs default | Untouched / no-op | Stale or drift |
|---|---|---:|---|---|---|
| `overrides/config/aeronautics-server.toml` | `create-aeronautics` (nested `aeronautics`) | 22 | 4: `physics.woodenPropellerThrust` 0.8 (def 1.0), `woodenPropellerAirflow` 0.08 (def 0.1), `smartPropellerThrust` 1.15 (def 1.0), `smartPropellerAirflow` 0.115 (def 0.1) via Default comments | other 11 keys with Default comments equal | none; values identical in both instance boots |
| `overrides/config/offroad-server.toml` | `create-aeronautics` (nested `offroad`) | 6 | 0 of 3 commented keys | 3 equal | none |
| `overrides/config/simulated-server.toml` | `create-aeronautics` (nested `simulated`) | 58 | 0 of 33 commented keys | 33 equal | 16 `kinetics.stressValues.v2.capacity.*_portable_engine` leaves are not literals in the jar (runtime-constructed colour names) but survive boot unchanged in both instances — **not** dead (proof 3) |
| `overrides/config/create_connected-common.toml` | `create-connected` | 40 | not extracted (Catnip helper registration, no Default comments in file; javap pattern differs) | shipped values preserved on boot | **Incomplete copy**: both instance boots add `migrateCopycatsOnBlockUpdate=true` and `migrateCopycatsOnInitialize=true` (server `config/create_connected-common.toml:3,6`) that shipped lacks; `javap` on `CCommon.<init>` shows both default true — shipped omission is benign but the shipped file is behind the pinned jar (proof 3) — **resolved in Resolution pass** (line refs/values here are the pre-fix snapshot; shipped line-62 pack comment intentionally differs from generated comment, value identical) |
| `overrides/config/create_fantasizing-server.toml` | `create-fantasizing-again` | 18 | 4: all `engines.*_stress_provide` halved — hydraulic/wind/sculk 4096 (def 8192), yin_yang 16384 (def 32768) (`overrides/config/create_fantasizing-server.toml:17,23`; `javap CFAConfig` defaults 8192/32768) | 10 commented keys equal | Server instance preserves shipped values; client instance shows defaults (8192/32768) — instance skew, cause unproven (§3 C11) |
| `overrides/config/createnuclear-server.toml` | `createnuclear` | 29 | 2: `rods.uranium_rod_lifetime_ticks` 5000 (def 3600), `graphite_rod_lifetime_ticks` 5000 (def 3600) via Default comments | 17 commented keys equal | none; identical in server boot, absent on client (expected: server-side) |
| `overrides/config/electroenergetics-server.toml` | `create-electro-energetics` | 54 | 1: `wattFeTConversionRate` 25.0 (def 34.0) via Default comments | 44 commented keys equal | none |
| `overrides/config/sable-common.toml` | `sable` | 14 | 0 | all 8 commented keys equal defaults (e.g. `sub_level_tracking_range=320.0`, `sub_level_remove_max=100000.0`) — shipped file is a verbatim generated copy | none |
| `overrides/config/sable-server.toml` | `sable` | 2 | 0 | both equal defaults | none |
| `overrides/config/sablefloaters-common.toml` | `sable-floaters` | 4 | 0 | all equal defaults (`floaterForce=1.0` etc.) | none |
| `overrides/config/sable_beyond/*.json` (5 files) | `sable_beyond` | 40 total | not extracted (custom JSON loader; no spec defaults in file) | identical in both instance boots | none detected |
| `overrides/config/servercore/config.yml` + `optimizations.yml` | `servercore` | 58 + 5 | optimizations: all 5 shipped `true` — defaults not extracted from yml; config.yml values match upstream OPTIMIZED.md text | — | **2 dead keys in pinned jar 1.5.19**: `prevent-enderpearl-chunkloading` (`overrides/config/servercore/config.yml:12`) and `chunk-tick-distance-affects-random-ticks` (`:16`) have no literal (either hyphen or underscore form) in `servercore-neoforge-1.5.19+1.21.1.jar`; server boot drops both and adds `skip-non-immune` (present in jar). Client instance copy is unprocessed (identical to shipped). Header at `overrides/config/servercore/config.yml:3-4` documents the OPTIMIZED.md copy + deliberate happy-ghasts drop (proof 3, §3 C1) |
| `overrides/config/modernfix-mixins.properties` | `modernfix` | 3 overrides | 2 tuned: `mixin.perf.dynamic_resources=true` (def false, shipped file's own comment list `:74`), `mixin.perf.faster_item_rendering=true` (def false, `:80`) | 1 no-op: `mixin.perf.ingredient_item_deduplication=true` is already default true (`:84`; boot-generated server file lists it as a default and drops the redundant override line) — valid key, not stale | none dead; server boot additionally self-applies compat overrides (`chunk_deadlock=false # (overridden for mod compat)` in generated file) — mod-internal, not pack config |
| `overrides/config/mixinhelper.json` | `mixin-helper` | 2 | not extracted (`enabled=true`, blacklist = 1 ymmo mixin) | identical in server boot | none |
| `overrides/config/sparsestructures.json5` | `sparsestructures` | 3 | 1: `spreadFactor` 1.25 vs file-comment default 2 (`overrides/config/sparsestructures.json5:10` and its header comment) | `idBasedSalt=true` presumed default | none |
| `overrides/config/tectonic.json` | `tectonic` | ~45 | not extracted (custom JSONC loader) | identical in both instance boots | none detected; `minor_version: 1` present |
| `side-overrides/client/config/moreculling.json` | `moreculling` | 21 | `leavesCullingMode="CHECK"`, `itemFrameLODRange=128`, `itemFrame3FaceCullingRange=4.0` vs generated toml `DEFAULT`/16/2.0 | — | Not dead: jar `ConfigUpdater.updateConfig` (version-0 branch) sqrt-transforms 128→clamp 16 and 4.0→2.0, exactly the generated toml values (proof 3). Leaves `CHECK`→`DEFAULT` is **not** explained by that bytecode — see §3 C6 |
| `side-overrides/client/config/immediatelyfast.json` | `immediatelyfast` | 20 | `experimental_screen_batching=true` (`side-overrides/client/config/immediatelyfast.json:14`) — matches PTFE guide's suggestion; default not extracted | identical in client boot | none |
| `defaultconfigs/create-server.toml` | `create` | 1 (partial) | `kinetics.contraptions.maxBlocksMoved=1024` vs mod default 2048 stated in file comment (`defaultconfigs/create-server.toml:5`); server boot config carries 1024 | — | none; deliberate per `defaultconfigs/README.md` |
| `defaultconfigs/create_submarine-server.toml` | `create-deep-seas` | 1 (partial) | `hullStrength.shapeMaxBlocks=40000` vs mod default 200000 stated in file comment; server boot config carries 40000 | — | none; deliberate per README. Coherent with Simulated's separate 128000 physics limit (`overrides/config/simulated-server.toml:52`) |

### 2.1 Shipped configs whose owner is **not** a lock project (external_refs)

These ship in `overrides/config/` but their mods are only in
`export-pins.json` `external_refs` (68 jars), not in `pakku-lock.json`.
They are therefore outside the 611 classification, but the configs are live
in both instance boots:

| Shipped file | External jar | Tuned / stale notes |
|---|---|---|
| `overrides/config/cablecars-server.toml` (5 keys) | `cablecars-1.1.1.jar` | 0 of 3 commented keys differ from defaults; identical in both boots |
| `overrides/config/createpropellers-server.toml` (111 keys) | `createpropellers-0.4.0.jar` | 0 tuned among 79 Default-commented keys; 68 `physics.*Thrust/Airflow` leaves are runtime-constructed (not jar literals) yet survive boot unchanged — untouched generated copy, **not** stale (proof 3) |
| `overrides/config/generatoraccelerator2/gpu.toml` (2) + `compat.toml` (2) | `generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar` | Tuned: `gpu.enabled=false` and `gpu.biomes=false` — `javap GpuConfig.enabled()/biomes()` fallback defaults are `iconst_1` (true). Boot adds 5 further gpu defaults (`device=-1`, `vramShare=0.25`, `batchChunks=64`, `precision=auto`, `selfTest=true`). `compat.toml` both tuned: `takeOver=false` (def true), `worldgenWarnings="all"` (def `"hidden"`) via `javap CompatConfig` static-init defaults |
| `overrides/config/thaumaturge-common.toml` (47 keys) | `thaumaturge-1.21.1-NeoForge-1.1.0.jar` | 1 tuned: `world.energizedNodeVisPerPoint` 7.5 (def 6.0, Default comment + `javap ThaumaturgeCommonConfig`). (Also generates `thaumaturge-server.toml` unshipped.) |
| `overrides/config/ftbchecker.json` (HEAD `d77d529`) | `ftbchecker-neoforge-1.21.1-1.3.0.jar` — **absent from both designated instances** | No generated file exists to diff. `base/quests/teams=true`, all other checks false (`overrides/config/ftbchecker.json:3-8`). See §3 C7 — **superseded**: jar reads `.toml` not `.json`; shipped file replaced in Resolution pass |

### 2.2 Instance-only config files (no lock owner, not shipped)

Top-level entries in the designated instances that belong to no lock project
(legacy jars from older pack builds, loader files, or external_refs mods
assigned during analysis): server — aeroblender-common.toml, dungeonconfig, fml.toml, neoforge-common.toml, neoforge-server.toml, obscuria, rpg_series, serilum, vanilla_structures; client —
aeroblender-common.toml, better-advanced-tooltips-client.toml, chunksending.json, cumulus_menus-client.toml, cupboard.json, dungeonconfig, fml.toml, let_it_walk-client.toml, localweather.properties, neoforge-client.toml, neoforge-common.toml, obscuria, recipeessentials.json, rpg_series, serilum, shield_generators-common.toml, shipregistry-common.toml, structureessentials.json, transition.json, trender.json, vanilla_structures, xaeropatreon.txt. Notable: `ftbquests-client.snbt` / `ftblibrary-client.snbt` /
`ftbqopt.snbt` (FTB mods removed from lock for licensing; jars still in the
older instances), `shipregistry-common.toml` (shim dropped at `f41c373`),
`createdieselgenerators-server.toml` (former server-instance
`defaultconfigs/` entry; no diesel jar in either instance now),
`aeroblender-common.toml` (file present in both instances; no aeroblender
jar in either mods dir — stale file left in instance config).

## 3. Conflict / overlap / redundancy candidates (derived from config)

Each candidate states its one load-bearing fact. "Overlap proven" (level 2-3)
is kept separate from "runtime conflict proven" (none are — no boot was run
for this audit; level 5 is not claimed anywhere).

### C1. ServerCore shipped config contains 2 keys the pinned jar does not have — STALE (proof 3)
Fact: `prevent-enderpearl-chunkloading` and
`chunk-tick-distance-affects-random-ticks` are absent from jar
`servercore-neoforge-1.21.1-1.5.19` in both hyphen and underscore forms, and
the server instance boot rewrote `config/servercore/config.yml` dropping
both shipped keys and adding `skip-non-immune`.
Citations: `overrides/config/servercore/config.yml:12,16`;
`me/wesley1808/servercore/common/config/MainConfig.class` (jar scan);
both keys appear verbatim in upstream `docs/config/OPTIMIZED.md` (fetched),
while the pinned 1.21.1 build predates/skips that feature set.
Deliberate-vs-accidental: **accidental drift** — the shipped header
(`overrides/config/servercore/config.yml:3-4`) documents copying
OPTIMIZED.md, with one deliberate edit (happy-ghasts cap dropped, a
1.21.6+ feature — that divergence is deliberate and self-documented).
Effect if left: the two settings silently do nothing on the pinned jar.
**Resolution:** both keys and their comment blocks removed from shipped `config.yml` in this pass (proof 3).

### C2. Create Connected shipped common config is an older copy (missing 2 keys, proof 3)
Fact: shipped `create_connected-common.toml` (40 keys) lacks
`migrateCopycatsOnBlockUpdate` / `migrateCopycatsOnInitialize`, which both
instance boots independently add as `true`
(`/var/opencode-tmp/server-test-027/config/create_connected-common.toml:3,6`;
same in client instance). `javap` `CCommon.<init>` confirms both keys exist
in the pinned jar with default true.
Effect: none today (omission falls back to default true); flagged because
the shipped file no longer byte-represents the pinned spec.
**Resolution:** both keys added to shipped config (with generated-file comments) in this pass (proof 3).

### C3. Three chunk-system mods + GA2's self-declared dead section (overlap proof 2; runtime conflict proof 1)
Fact (one): GeneratorAccelerator2's own generated config says its
chunk-loading section is "Ignored while C2ME or Moonrise runs the chunk
system" (`client-test/config/generatoraccelerator2/chunk-loading.toml:4`),
yet it ships tuned values (`playerTicketWindow=32` vs vanilla 4 in the same
comment block).
Context (also level 2): C2ME is in the lock (`c2me.toml:106`
`maxConcurrentChunkLoads="default"`, `:227` `syncPlayerTickets="default"`),
VMP is in the lock (`vmp.properties`: async chunk login/portals toggles,
generated defaults), and Chunksmith is in the lock SERVER-side
(`chunksmith/config.json:5` `forceLoadExistingChunks=false`, `:22`
`dispatchMaxConcurrent=200`, `:29` `worldEnterPregen=true`). Four
chunk-path systems are configured simultaneously; whether they compose,
deadlock, or merely stack costs cannot be settled from config text alone —
that assertion stays at proof level 1. The GA2-vs-C2ME precedence, however,
is settled by GA2's own config comment (level 2). GA2 is an external_ref,
not a lock project.
Also relevant, deliberately partial: ServerCore shipped
`optimizations.yml:6` `reduce-sync-loads: true` (OPTIMIZED.md-aligned).

### C4. Item/XP merging implemented twice (overlap proof 2; double-merge proof 1)
Fact: ServerCore shipped `item-merge-radius: 2.0` /
`xp-merge-fraction: 8` / `xp-merge-radius: 3.0`
(`overrides/config/servercore/config.yml:23,25,27`), and the boot-generated
`mixinhelper-report.json` in the server instance lists Lithium's
`item_entity_merging.ItemEntityMixin` as applied (`:75311`) alongside
ServerCore's own `features.merging.ItemEntityMixin` (`:66325`) and
`ExperienceOrbMixin` (`:66316`). Lithium's generated
`lithium.properties` contains no overrides (defaults apply).
Whether the two merge passes compose harmlessly needs a runtime test that
was not run; config-level redundancy is established (level 2).

### C5. Despawn/mobcap layers (facts proof 2; interaction proof 1)
LetMeDespawn generated `letmedespawn/letmedespawn.json5:13,16` enables
standard + trial spawner despawn; Apothic Spawners generated
`apothic_spawners.cfg:29` keeps (default) `Entity Despawn Delay=600`;
ServerCore shipped `config.yml:134-136` `monster-spawners.enforce-mobcap:
true` with per-category despawn distances. These are three different
layers (persistence, spawner delay, mobcap/despawn-distance) with no
config text asserting a conflict — listed as an overlap watch-item only.

### C6. Client culling stack + MoreCulling migration artifact (migration proof 3; leaves divergence proof 1)
Facts: shipped `moreculling.json` (leaves `CHECK`) migrates in jar 1.0.11
via `ConfigUpdater.updateConfig` version-0 branch — its sqrt/clamp
transforms reproduce the generated `moreculling.toml` LOD values
(128→16, 4.0→2.0) exactly (proof 3). But no step in that method touches
`leavesCullingMode`, yet the generated toml reads `"DEFAULT"`
(`client-test/config/moreculling.toml:15` vs shipped `.json:16`). That one
value's mechanism is unproven (level 1). Context: `entityculling.json:24`
`tickCulling=true`, Graphene culling mixins appear in the server
`mixinhelper-report.json`, Sodium present — four culling-adjacent systems
configured on. PTFE guide recommends MoreCulling leaves = "Check
Surrounding" and flags an EntityCulling/Sodium crash edge case (guide
1.21.1 list); shipped CHECK aligns with the guide, generated DEFAULT does
not — divergence looks accidental (migration), mechanism unproven.

### C7. FTBChecker shipped checks target mods absent from the lock (proof 2)
Fact: `overrides/config/ftbchecker.json:3-5` enables `base`, `quests`,
`teams` checks; none of FTB Library/Quests/Teams appears in
`pakku-lock.json` (slug/jar search = 0 hits; they were licensing-removed,
commit `d77d529` message) and the checker jar itself is absent from both
designated instances. Whether the checker treats "check on + mod missing"
as warning, error, or silent is not determinable from config text
(intent proof 1). `backups:false` (`:8`) is consistent with
FastAsyncBackups being the pack's backup path (commit message).
**Resolution:** exact jar downloaded, SHA-512 matches export-pins.
Reviewer bytecode check (verified here): `FTBChecker.<init>` registers
`Toml4jConfigSerializer` via AutoConfig (`@Config(name="ftbchecker")`),
so the mod reads `config/ftbchecker.toml` — the shipped
`ftbchecker.json` (d77d529) was **never loaded**; `ModConfig` defaults
all eight checks true, so any install with this jar and no `.toml`
gets the missing-mods popup for every absent FTB mod. Fixed in this
pass per user decision: dead JSON deleted, `ftbchecker.toml` shipped
with trio (`base`/`quests`/`teams`) true and the rest false — the
d77d529 intent in effective form (proof 3 for the dead-JSON/popup
facts; shipped-toml efficacy proof 2 pending coordinator boot). The
popup offers per-mod downloads (`MissingModsScreen`), so trio=true is
a deliberate download offer, superseding the interim all-false JSON edit.

### C8. Backups: no duplicate world-backup system found; sole candidate's config unverifiable here (proof 2)
Fact: the only lock project with world-backup registration evidence is
`fastasyncbackups` (jar `worldbackup-3.0.0.jar`, class
`com/worldbackup/mod/BackupConfig.class`, string `backup/backup_config.json`),
but no `backup/` directory or generated config exists in the designated
server instance — its settings cannot be read or diffed (it is counted in
no-config-surface, §5). Other "backup" config hits are feature-local, not
world backups: Tombstone `backup_on_death` (grave retention), CSC
`EnableBackup` (schematic-config backup), EasyNPC `backupRetentionDays`
(NPC data retention) — each at its generated file's backup line.
Deliberate-vs-accidental: n/a — no second world-backup mod exists in the lock.
**Resolution:** surface settled statically — single int `backupLimit`,
ctor default 10, load-if-exists from `backup/backup_config.json`
(`BackupConfig` javap); absent-after-boot means save is not invoked at
boot, default applies (proof 3).

### C9. ModernFix shipped override is a no-op for one of three lines (proof 3)
Fact: `mixin.perf.ingredient_item_deduplication=true`
(`overrides/config/modernfix-mixins.properties:111`) equals the pinned
jar's default true (shipped file's own list `:84`; server-boot generated
file drops the redundant user line while still listing the option as a
default). The other two lines are real tuning and match the PTFE guide's
NeoForge ModernFix recommendation exactly (dynamic resources +
faster item rendering, `:110,112` pre-fix). Not a conflict; a redundancy in the
shipped file only.
**Resolution:** redundant override line removed from shipped
`modernfix-mixins.properties` in this pass (proof 3).

### C10. Checked and cleared (no config-level conflict)
- Create vs Simulated contraption limits: Create DC 1024
  (`defaultconfigs/create-server.toml:5`) vs Simulated 128000
  (`overrides/config/simulated-server.toml:52`) — the DC README states this
  split deliberately (proof 2). Not a conflict.
- `xaero/` config dir is shared by Xaero's Minimap + World Map in the
  client instance by design (single-owner assignment relaxed for this one
  directory; both projects credited generated-default-only, proof 2).
- No two lock projects were found registering the same generated config
  filename (single-owner assignment over ~800 server + ~830 client
  entries; only the xaero dir above is shared).

### C11. Create Fantasizing: shipped tuned values absent from client instance (proof 3 for facts, 1 for cause)
Fact: shipped halved engine values (§2) are confirmed by
`javap CFAConfig` defaults (8192/32768) and preserved in the server boot,
but the client instance generated file holds the defaults (8192/32768).
Cause (client build not applying `overrides/config/` server tomls, sync
overwrite, older jar) is unproven. Practical effect: client-side previews /
singleplayer may show untuned stress values.

## 4. Deliberate vs accidental divergence from the reference checklists

- ServerCore happy-ghasts breeding cap: **deliberate**, self-documented in
  shipped header (`config.yml:3-4`; feature is 1.21.6+, pack is 1.21.1).
- ServerCore two dead keys (C1): **accidental** (copied from upstream
  OPTIMIZED.md ahead of the pinned jar).
- ServerCore dynamic-settings: shipped file carries both tiers (7 settings,
  `overrides/config/servercore/config.yml:54-95`), matching OPTIMIZED.md —
  no divergence there.
- ModernFix three lines, ImmediatelyFast `experimental_screen_batching=true`,
  MoreCulling leaves `CHECK`: all **align** with the PTFE 1.21.1 list —
  deliberate adoptions, evidenced in shipped files.
- Guide mods absent from lock: ScalableLux (but C2ME's rewritten chunk
  system bundles scalablelux mixins — server `mixinhelper-report.json`
  `:45328`, proof 2), Nvidium, Optimized Block Entities — absence noted,
  no conflict implied. `better-block-entities` (lock) is a different
  mod, now shipped (see Correction note).
- Create/Simulated limits, GA2 `gpu.enabled/biomes=false` +
  `compat.takeOver=false` ("keep existing performance mod optimizations
  during comparison" — shipped comment): deliberate maintainer choices,
  self-documented in shipped files.

## 5. Could not verify (explicit)

Client-only-unverified detail (8): `gputape`, `item-descriptions`,
`toadlib` — no generated file in the designated client instance (exact
jars located in `run/candidate-intake/artifacts/`, SHA-512 verified;
registration proven by `javap`, contents unverified; ToadLib registers
its own `ToadLibConfig` — an initial framework-only reclassification was
withdrawn after reviewer bytecode check). `better-block-entities` removed
per the Correction note (config shipped). `betterf3` — jar strings name
`config/betterf3.json`/`config/betterf3.toml`, neither exists in the client
instance. `emixx` — jar strings name `config/emixx/config.json`, absent.
`resourcify` — jar (older 1.8.7) names `config/resourcify.json`, absent.
`gnetum` — `registerConfig` hit + `GnetumConfig.class`, no generated file.
`create-cyber-goggles` — Spec hit + `CCGConfig` classes (older jar), no
generated file.

Registered-but-not-generated (55; inside no-config-surface):
abnormals-delight, aeroie, ambientsounds, ancient-remnants, apollib, apothic-attributes, apothic-enchanting, architectury-api, armor-model-api, artifacts, asphodel-api, azurelib-armor, balm, bbrb, better-stats, cgs, cloth-config, collective, corgilib, create-ca, create-geology, create-xaeros-map, diegesis-api, double-doors, fastasyncbackups, forge-config-api-port, fragmentum, hybrid-api, hybrid-birds, iceberg, irons-lib, irons-spells-n-spellbooks-unstable-magic, kubejs, linear-bearing, mafglib, mossylib, nexuslib, obe, owo-lib, pillager-caravans, platform, playeranimator, puzzles-lib, ranged-weapon-api, rechiseled, reeses-sodium-options, shatterbyte-lib, sophisticated-storage-create-integration, sophisticated-storage-in-motion, structure-pool-api, supermartijn642s-config-lib, tcdcommons, valhelsia-core, wunderlib-neoforge, yungs-bridges.
For these, jar registration evidence exists but the designated instances
contain no readable generated file, so values are unverified — most are
library mods whose configs are created lazily or per-world.

Instance/lock jar skew (24 lock projects whose instance jar
version differs from the lock jar, or is absent):
3dskinlayers, ambientsounds, badoptimizations, better-block-entities, chat-heads, colorwheel, complementary-reimagined, controlling, create-cyber-goggles, createbetterfps, entityculling, euphoria-patches, fa-player-extension, flerovium, fresh-animations, fresh-animations-extensions, gputape, item-descriptions, ixeris, reeses-sodium-options, reliable-emi, resourcify, sodium.
Classifications for these rest on config filenames + older-jar evidence;
Create Coupled/electro/nuclear-style Catnip defaults and
GeneratorAccelerator2 `compat.toml` defaults were not extracted (helper
registration patterns differ per mod; one extraction attempt produced
flag-argument artefacts and was discarded rather than reported).
`sable_beyond/*.json`, `tectonic.json`, and ServerCore yml defaults were
not bytecode-extracted; tuned-vs-untouched for those files is stated as
not extracted above, based on shipped==generated identity only.

## Appendix A. Member lists by class

### shipped-override (16)
better-block-entities, create-aeronautics, create-connected, create-electro-energetics, create-fantasizing-again, createnuclear, immediatelyfast, mixin-helper, modernfix, moreculling, sable, sable-floaters, sable_beyond, servercore, sparsestructures, tectonic

### shipped-defaultconfig (2)
create, create-deep-seas

### generated-default-only (377)
3dskinlayers, accessories, aces-spell-utils, achievements-optimizer, adaptive-performance-tweaks, advancedperipherals, aero_cam_sync, aeroclaims, aeroengine, aeronautics-joy-of-creation, aeronautics-military-structures, aeronautics-structures, aeronautics-wind-sound, aether, aether-emissivity, ai-improvements, alexs-caves-unofficial-port, alexs-mobs-1.21.1, alexs-mobs-continued-delight, almanac, almostunified, ambush, amendments, apotheosis, apothic-spawners, appleskin, apprentices-codex, ars-nouveau, asynclogger, asyncparticles, attributefix, azimuth-api, azurelib, badoptimizations, bathymetry, bclib-neoforge, better-advancements, better-archeology, better-combat, better-modlist, better-third-person, bettergrassify, betternether-neoforge, beyond_storage_addon, beyonddimensions, biolith, bits-n-tracks-ce, blueprint, boat-item-view, bosses-of-mass-destruction-forge, bountiful, bountiful-fares, brewin-and-chewin, c2me-neoforge, cable-facades, carry-on, cc-graphics, cc-hud-glasses, cc-terminals, cc-tweaked, charm-of-undying, chat-heads, chefs-delight, chunksmith, citadel, clientsort, coasters-engineered, codechicken-lib, codxlib, colorwheel, combat-roll, comforts, cooking-for-blockheads, corail-tombstone, crafting-on-a-stick, crafting-tweaks, craftpresence, crash-assistant, crawl, create-aero-cables, create-aeronautics-automated-logistics, create-aeronautics-burner-fuel, create-aeronautics-climbable-rope, create-aeronautics-compact-controls, create-aeronautics-discovery, create-aeronautics-offroad-addon-stickywheels, create-aeronautics-throwable-rope-connector, create-aeroworks, create-alloyed, create-armored-constructs, create-assembly-animations, create-avionics, create-big-cannons, create-big-cannons-advanced-technologies, create-big-cannons-going-ballistic, create-bits-n-bobs, create-blueprinted, create-coasters-simulated, create-cosmonatics, create-design-n-decor, create-dragons-plus, create-enchantment-industry, create-fast-schematic-cannon, create-food, create-garnished, create-hostile-skies, create-immersive-signals, create-manned-cannons-an-ambush-addon, create-metalwork, create-mixed-casing, create-more-girder, create-more-package-couriers, create-offroad-narrow-roads, create-pantographs-and-wires, create-parallel-tracks, create-radars, create-rail-grinding, create-railways-navigator, create-rolling-tones, create-schematic-preview, create-sound-of-steam, create-steam-n-rails-1.21.1, create-storage-neo-forge, create-the-air-war, create-tilting-controls, create-towed, create-tweaked-controllers, create-upsizing, create-wings-plus, create-wizardry, create_oxidized, createengenieering, createschematicchecker, createtreadmill, creativecore, creeper-overhaul, cristel-lib, curios, dark-doppelganger, deep-aether, delightful-creators, deployer, display-delight, do-a-barrel-roll, dragonlib, dungeons_delight, durability-tooltip, dynamic-village, dynamicsurroundingsfabric, easy-anvils, easy-magic, easy-mob-farm, easy-npc-core, elemental-wizards-rpg, elysium-api, emi, emi-ores, emi-recipe-sharing, emojiful, emotecraft, enchantment-descriptions, ender-storage, enderman-overhaul, enhanced-celestials-2-core, enhanced-celestials-2-default-lunar-events, enhanced-celestials-2-shader-support, entity-model-features, entityculling, entitytexturefeatures, epic-fight, equipment-compare, etcetera, etched, euphoria-patches, every-compat, explorers-compass, exposure, extradelight, extrastorage, farmers-delight, farmers-delight-extended, fast-paintings, fastleafdecay, fastsuite, fastworkbench, featurify, ferrite-core, field-guide, first-person-model, flerovium, flib, forbidden-arcanus, forcemaster-rpg-class, forgified-fabric-api, friends-and-foes-forge, functional-storage, fzzy-config, galosphere, gears-n-kinetics, glow-sticks, graphene, guard-villagers, handson-delight, hots-aerostuff, idas, immersive-armors, immersive-optimization, immersive-overlays, integrated-api, integrated-villages, inventory-essentials, inventory-interactions, inventory-particles, iris, irons-spells-n-spellbooks, irons-spells-n-spellbooks-restricitons, ironsable, it-takes-a-pillage-continuation, ixeris, jade, jadens-nether-expansion, jamlib, jaopca, journeymap, just-enough-resources-jer, just-hammers, just-zoom, justenoughbreeding, kleeslabs, konkrete, krypton-fnp, l_enders-cataclysm, labels, ldlib, leaves-be-gone, legendary-tooltips, lets-do-camping, lets-do-farm-charm, lets-do-foundation, lets-do-herbalbrews, libipn, lithium, lithostitched, littletiles, lmd, lmft, loconautics, lodestonelib, lootr, make_bubbles_pop, map-atlases-forge, mezzconfig, midnightlib, mmmmmmmmmmmm, modelfix, modern-train-parts, modonomicon, mods-optimizer, monolib, moonlight, more-bows-and-arrows, more-rpg-library, moretraffic, mouse-tweaks, mowzies-mobs, mythic-upgrades, natures-compass, nemos-inventory-sorting, no-see-no-tick, notenoughrecipebook, ntgl, numismatics, observable, online-emotes, open-loader, open-parties-and-claims, packet-fixer, parcool, parcoolxsable, particle-core, patchouli, paxi, pehkui, photon-editor, placebo, project-vibrant-journeys, put-a-plug-in-it, quark, railways-untold, random-optimization, reckless-trial-spawners, refined-cooking, refined-storage, reliable-emi, relics-mod, repurposed-structures-forge, resourceful-config, ribbits, rightclickharvest, rpl, runiclib, sable-schematic-tool, saturn, schematicians-goggles, simple-datapacks, simple-storage-network, simple-voice-chat, slice-and-dice, sodium, sophisticated-backpacks, sophisticated-core, sophisticated-inventory-interactions, sophisticated-jei-index, sophisticated-sorter, sophisticated-storage, sort-it-out, sound-physics-remastered, spark, spell-engine, spell-power, spells-gone-wrong, spelunkery, ssrd, stackable127, storagedrawers, streams-reflowing, structure-generation-improver-sgi-foundations, structure-layout-optimizer, structurify, supplementaries, synaxis, tabtps, terrablender, terralith, tfmg-community-edition, the-ancient-trinkets-index, the-graveyard-fabric, the-roads-more-travelled, theurgy, tips, titanium, toast-control, toms-storage, torchmaster, towns-and-towers, trafficcraft, trash-cans, trashslot, travelers-titles, vanillabackport, very-many-players-neoforge, villagerstradingplus, vista_tv, visual-workbench, vs-hose-connectors, winds-spellbooks, wizards, worldweaver-neoforge, xaeros-minimap, xaeros-world-map, xp-from-harvest, xp-tome, yacl, yungs-better-caves, yungs-better-desert-temples, yungs-better-dungeons, yungs-better-end-island, yungs-better-jungle-temples, yungs-better-mineshafts, yungs-better-nether-fortresses, yungs-better-ocean-monuments, yungs-better-strongholds, yungs-better-witch-huts, yungs-cave-biomes, yungs-menu-tweaks, zeta, zfastnoise

### no-config-surface (208)
abnormals-delight, aeroie, aeromancy-additions, aeronautics-dyeable-components, aeronautics-preflight-checklist, aeronautics-propeller-blur, aether-basic-ores, ambient-environment, ambientsounds, amplified-nether, ancient-remnants, another-furniture, apollib, apothic-attributes, apothic-enchanting, architectury-api, armor-model-api, artifacts, asphodel-api, athena-ctm, autochefs-delight, azurelib-armor, balm, bbrb, better-stats, big-contraptions, big-tires, blocks-bogies, bookshelf-lib, borninchaos, bundle-api, caelus, carryon-aeronautics-compat, cc-tweaked-unicode-support, cerbons-api, cgs, cherished-worlds, chipped, cleancut, cloth-config, clumps, collective, complementary-reimagined, connected-glass, controlling, corgilib, crafting-station-jei-edition-updated, crate-delight, create-aeronautics-compatability, create-aeronautics-covers, create-aeronautics-encased-fluid-pipes, create-aeronautics-structures, create-aeronautics-tournament, create-aeronautics-x-curios-api-compat, create-big-pharma, create-ca, create-ccbr, create-compatible-storage, create-compressed, create-continuum-vanilla-backport-integration, create-contraption-terminals, create-copper-zinc, create-deco, create-deep-seas-lava-fix, create-delete-and-repeat, create-docking-connectors-plus, create-framed, create-geology, create-let-the-adventure-begin, create-pattern-schematics, create-threaded-trains, create-train-lights, create-train-parts, create-trainutilities, create-vibrant-vaults, create-walking-steel, create-xaeros-map, createbetterfps, data-anchor, dawn-of-time, diagonal-fences, diegesis-api, displaycase, double-doors, dragon-scale, dragonsteel-more-magic-series, dungeons-and-taverns, easy-arcane-an-irons-spells-spellbooks-addon, easy-model-entities, easy-shulker-boxes, edivadlib, elemental-metals-magical-metallurgy-series, elytra-slot, emi-create-schematics, emi-trades-reborn, emiffect, extra-mod-integrations, fa-player-extension, farmers-pizzeria, fast-item-frames, fastasyncbackups, fastfurnace, forge-config-api-port, fragmentum, fresh-animations, fresh-animations-extensions, friends-and-foes-beekeeper-hut-forge, friends-and-foes-flowery-mooblooms-forge, fusion-connected-textures, gateways-to-eternity, geckolib, geophilic, geophilic-backport, handcrafted, highlight, hybrid-api, hybrid-birds, iceberg, incubation, integrated-dungeons-arise, integrated-patches, integrated-seven-seas, integrated-stronghold, iron-ender-chests, irons-lib, irons-spellbooks-arcane-essence-blocks, irons-spells-n-spellbooks-unstable-magic, ironsable-x-winds-spellbooks, iss-food-spelling, jade-addons-forge, jinxedlib, just-enough-professions-jep, kambrik, kotlin-for-forge, kubejs, linear-bearing, linear-bearings-fix, lionfish-api, macaws-bridges, macaws-fences-and-walls, macaws-roofs, macaws-windows, mafglib, more-craftings-of-runes, more-runes-more-magic-series, mossylib, netherportalfix, nexuslib, not-enough-trials, nullscape, obe, or-lib, owo-lib, pillager-caravans, platform, playeranimator, polymorph, prickle, prism-lib, puzzles-lib, ranged-weapon-api, rechiseled, rechiseled-create, redirected, reeses-sodium-options, reliquified-artifacts, resourceful-lib, rhino, rolled-homongenous-forked, runes, sable-vmp-compatibility, sablecompat, searchables, shatterbyte-lib, simulated-gauges, snassets-library-general, sophisticated-storage-create-integration, sophisticated-storage-in-motion, stacked-blocks, storage-delight, structory, structure-pool-api, strut-your-stuff, supermartijn642s-config-lib, supermartijn642s-core-lib, tcdcommons, terraphilic, thaumon, the-magic-mirror, tidal-towns, track-api, tree-giant, txnilib, unilib, valhelsia-core, valiant-irons-spells-n-spellbooks-addon, villages-and-pillages, when-dungeons-arise, when-dungeons-arise-seven-seas, wicked-hands, wits, wunderlib-neoforge, xaero-train-map, yeetus-experimentus, yungs-api, yungs-bridges, yungs-extras, zerocore

### client-only-unverified (8)
betterf3, create-cyber-goggles, emixx, gnetum, gputape, item-descriptions, resourcify, toadlib

## Appendix B. Method notes

Jars scanned: all `*.jar` (+ `.jar.client` where present) in both instance
`mods/` dirs (789 distinct filenames). Per jar: primary modIds from
`META-INF/neoforge.mods.toml` `[[mods]]` (dependency ids excluded),
`registerConfig`/`ModConfigSpec` byte hits, config-filename strings,
config-class inventory. Config ownership then assigned as in §1. Shipped
diffs are value-level (TOML/JSON/properties/YAML flattening), not hash
equality. Nested jars inside the Create Aeronautics bundled jar were
unpacked for modIds (`aeronautics`, `offroad`, `simulated`). No Minecraft
process was started for this audit.
