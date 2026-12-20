# Changelog

- **Private snapshot (2026-12-20, W-91 Iris stack restore and Create: Nowheel):** restored the pre-W-84 shader stack from lock/manifest: Iris 1.8.14-beta.1 (CLIENT), Colorwheel 1.3.3 (CLIENT), Complementary Reimagined r5.10.1 (CLIENT reference-only external download, shader off by default), Euphoria Patcher 1.11.7-r5.10.1 (CLIENT), Enhanced Celestials 2: Shader Support 2.0.0.4 (BOTH) and Iris Bonk 0.1.5 (CLIENT), replacing removed Luxium and satisfying pack Sodium 0.8.15. Added Create: Nowheel 2.1.1+1.21.1neoforge (Modrinth `c47YxuuI`/`3NKOvEei`, MIT, CLIENT, 86,568 bytes, SHA-512 `87e71aa5…`; requires Create `[6.0.10,)`, EntityCulling `[1.11.2,)`, NeoForge `[21.1.219,)`), a Flywheel + EntityCulling visibility-culling optimization with optional Colorwheel 1.3+ support. Lock/manifest projects 555 → 562; registry CSVs 800/631. Rebuilt pair/ZIP: client MRPACK 626 files (40,953,948 bytes, SHA-256 `2027cedd…`), server MRPACK 576 files (40,925,451 bytes, SHA-256 `cea5d7ed…`), server ZIP 1,543 entries/580 mods (1,593,157,279 bytes, SHA-256 `db742a93…`). Fresh `Done (144.017s)` / restart `Done (78.957s)` clean boots with clean saves and exit 0; local client reached the title screen with Nowheel (`Nowheel loaded`, Sable compat, EntityCulling whitelist override) and Colorwheel (`Is OIT supported: true`) initialized and no mod-load error. Shader-on rendering, FPS and workstation play remain W-03/W-07. [Receipt](research/archive/dec-2026-audits.md#w91-iris-restore-and-nowheel-2026-12-20)

- **Private snapshot (2026-12-20, W-87/W-88 client packaging fixes):** corrected the More Mouse Tweaks lock URL from percent-encoded `%2B` to literal `+` so Pakku exports `%2B` instead of `%252B` (Prism import had a 404 request) and added [`audit-pakku.py`](tools/audit-pakku.py) URL validation plus a regression test. Removed the Luxium 2.8.6-pre-alpha external pin because its exact Sodium `[0.8.13+mc1.21.1]` requirement conflicts with pack Sodium 0.8.15 (required by Reeses Sodium Options 2.2.9, CreateBetterFps 1.1.6, Flerovium 1.2.1 and Sable); no shader mod is currently shipped pending an owner choice. Rebuilt pair: client.mrpack 40,950,736 bytes SHA-256 `c52bd21e…`; server.mrpack and server.zip are byte-identical to W-86. Registry CSVs 798/624. Fresh Windows workstation client smoke on the fixed client MRPACK joined the LAN server, stayed 6 min 03.97 s, and exited cleanly with no crash/OOM/disconnect; F3 86 fps and Sable UDP authentication confirmed; W-07/W-09/W-69/W-70/W-71/W-72/W-82 closed. [Receipt](research/archive/dec-2026-audits.md#w88-client-smoke-2026-12-20)

- **Private snapshot (2026-12-20, W-86 Blooming Biosphere datapack):** swapped Terralith 2.6.2, Geophilic 3.7 and Terraphilic for Blooming Biosphere 1.1.6's 1.21.1 datapack (`7foC4pVm`, CC-BY-NC-SA-4.0) loaded through OpenLoader as an unmodified global pack (405 files under `overrides/config/openloader/packs/blooming-biosphere/`), keeping Lithosphere 1.9, Tree Giant and Geophilic Backport. Added local `zz-blooming-biosphere-lithosphere-compat` pack: BB's `noise_settings/overworld.json` with Lithosphere `noise`/`noise_router`/`spawn_target` merged in, so Lithosphere terrain wins the file collision while keeping BB biomes, dimension layout, features and surface rules. Lock projects 558 → 555; registry CSVs 798/625. Rebuilt pair/ZIP: client MRPACK 620 mod files (40,951,210 bytes), server MRPACK 575 mod files (40,924,960 bytes), server ZIP 579 mods/1,543 entries (1,593,039,750 bytes, SHA-256 `d6778469…`). Fresh `Done (161.139s)` / restart `Done (98.315s)` clean boots; both OpenLoader packs auto-loaded, 25 DFC compiles each, no new errors. Worldgen gameplay and client remain W-07. [Receipt](research/archive/dec-2026-audits.md#w86-blooming-biosphere-2026-12-20)

- **Private snapshot (2026-12-20, W-85 removals):** removed Project: Vibrant Journeys 1.21.1-7.0.9, AmbientSounds 6.4.0 and Sound Physics Remastered 1.5.5 per owner directive; lock projects 561 → 558, registry CSVs 797/627. Modrinth check: Blooming Biosphere still has no 1.21.1 NeoForge build (NeoForge files start at 1.21.5; 1.21.1 is Fabric/Forge 1.1.6 plus datapack `7foC4pVm`). Rebuilt pair/ZIP: client MRPACK 623 files (38,769,081 bytes), server MRPACK 578 files (38,742,831 bytes), server ZIP 582 mods/1,139 entries (1,595,079,888 bytes, SHA-256 `2b0acadf…`). Fresh `Done (295.751s)` / restart `Done (247.091s)` clean boots. [Receipt](research/archive/dec-2026-audits.md#w85-removals-2026-12-20)

- **Private snapshot (2026-12-19, W-84 terrain, biome-blend and graphics swaps):** Tectonic 3.0.28 replaced by Lithosphere 1.9 (`U5WCfdKO`, lock SERVER / manifest BOTH, requires pack Lithostitched 1.8.1; `config/tectonic.json` override removed); Better Biome Reblend 1.5.2 replaced by the newer Better Biome Blend 1.21.1-1.4.1-neoforge (`qmc1SklW`, client-only); Iris 1.8.14 + Complementary Reimagined r5.10.1 removed together with Iris Bonk, Euphoria Patcher, Enhanced Celestials 2: Shader Support and Colorwheel, and Luxium: Let there be light 2.8.6-pre-alpha added as a client-only CurseForge external pin (`9978520`, project `1463807`, 9,074,701 bytes, SHA-512 `b1f70d4a…`; requires Sodium, incompatible with Iris; license permits unmodified modpack inclusion with Vinlanx credit). Lock projects 567 → 561, external refs 64 → 65; registry CSVs 797/630. Rebuilt pair/ZIP: client MRPACK 626 files (38,770,476 bytes), server MRPACK 581 files (38,744,226 bytes), server ZIP 585 mods/1,142 entries (1,681,284,837 bytes, SHA-256 `2ce9b6d6…`). Fresh `Done (279.306s)` / restart `Done (239.711s)` clean boots, 25 DFC compiles each. Luxium rendering and terrain gameplay remain W-07. [Receipt](research/archive/dec-2026-audits.md#w84-swaps-2026-12-19)

- **Private snapshot (2026-12-18, W-83 Create: Lightworks add):** Added Create: Lightworks 1.3.0 (`createlightworks-neoforge-1.21.1-1.3.0.jar`, CurseForge file `10255271`, project `1785136`, 777,290 bytes, SHA-512 `471f59ef…`, PolyForm Shield 1.0.0 with explicit modpack/server permission) as a **BOTH-side external pin** (external refs 63 → 64; lock projects unchanged at 567): searchlights, floodlights, pan-tilt heads, rotating beacons, warning/tail/brake/edge/head lights, focusing lens, flashlight/headlamps and a beam sensor that keep working on Create contraptions, trains and Sable/Aeronautics vehicles; optional compat hooks for Sable, Curios, Create: Radars, EntityCulling, Copycats+ and LambDynamicLights/Sodium Dynamic Lights (neither installed). Requires Create `[6.0.0,6.1.0)` (pack 6.0.10) and NeoForge `[21.1.125,)` (pack 21.1.266). Registry CSVs updated (796 registry / 635 pack rows). Rebuilt pair/ZIP: client MRPACK 631 files, server MRPACK 583 files, server ZIP 587 mods/1,145 entries (SHA-256 `0aa3e9bc…`). Fresh `Done (61.101s)` / restart `Done (30.494s)` clean boots, 0 Lightworks errors, 25 DFC compiles each; `config/lightworks-server.toml` generated with defaults. Client rendering, shader and in-flight lighting behavior remain W-07. [Receipt](research/archive/dec-2026-audits.md#createlightworks-add-2026-12-18)

- **Private snapshot (2026-12-18, W-81 Arcon beta + AlmostUnified recipe ignores):** re-enabled Create: Armored Constructs 1.05-prerelease-2.19 beta after adding `overrides/config/almostunified/unification/materials.json` (`ignored_recipe_ids` for the 16 `arcon:material` recipes that AlmostUnified 1.4.2 broke by deleting the required `item` key); Manned Cannons 2.0.1 retry reproduced the pre-load `openpartiesandclaims` `<0.33` vs 0.34.1 range failure, kept at 0.1.5. Registry CSVs updated (794/633 rows). Rebuilt pair/ZIP: client 38,776,284 bytes, server 38,749,150 bytes, server.zip 1,680,178,001 bytes (586 mods/1,144 entries; SHA-256 `f4e7a5ab…fda2d9`). Fresh `Done (49.028s)` / restart `Done (29.595s)` clean boots, 0 arcon/recipe errors. [Receipt](research/archive/dec-2026-audits.md#w81-arcon-au-2026-12-18)

- **Private snapshot (2026-12-18, W-80 config audit follow-up fixes):** restored Thaumaturge `taintedLandsStartingFlux` 1.0 → 0.35 (pinned 1.1.1 default); Create: Connected `empty_fan_catalyst`/`redstone_link_wildcard`/`six_way_gearbox` remain disabled (`false`, owner direction; the initial audit-fix restoration to `true` was reversed); removed spark's inert `useOsTmpDir` JSON key and moved the switch to the JVM system property `spark.useOsTmpDir=true`: `-Dspark.useOsTmpDir=true` in server `user_jvm_args.txt` plus `mineaero-core` 0.1.3 setting it at mod construction for client+server JVMs (a KubeJS startup-script attempt was rejected by its class filter); refreshed ModernFix's stale 5.27.27 header to the 5.28.0 generated file; removed the all-default `everycomp-hazardous.toml` override; recorded owner confirmations to keep `side-overrides/client/options.txt` `guiScale:3` and ModernFix `faster_item_rendering=true`; documented retained Quark double-door, Tectonic terrain-boost and KubeJS empty-auth dispositions; corrected Create: Connected 1.3.4 / Sparse Structures / Tectonic / KubeJS notices and stale power-balance/W-20/distribution counts. Pair/ZIP rebuilt (client.mrpack 38,776,364 bytes, server.mrpack 38,749,230 bytes, server.zip 1,680,178,081 bytes, 586 mods/1,144 entries; SHA-256 `9e00548e…`). Fresh `Done (87.031s)` / restart `Done (29.667s)` dedicated boots: saved, clean stop, exit 0; packaged configs and mineaero-core 0.1.3 JAR byte-match post-boot files. [Receipt](research/archive/dec-2026-audits.md#config-audit-fixes-2026-12-18)

- **Private snapshot (2026-12-18, W-79 batch mod updates):** Updated 34 pins
  requested from the 2026-12-18 update table: 31 Modrinth release/beta pins
  (including Just Enough Resources 1.6.0.57 → 1.6.0.66 alpha, Jade 15.11.0
  beta, LittleTiles pre247 beta, MezzConfig 0.7.5 beta, Autochef's Delight
  2.1.1 beta, Sophisticated JEI Index 1.2.5 beta, Create Train Parts 0.7.1,
  Create AMBUSH 1.1.10-hotfix, Foundation 1.1.1, Supplementaries 4.1.7,
  Sophisticated Core/Storage and others), plus Boids 2.0.1 (CF), Planetary
  Expansion 1.0.5.2 (CF beta) and Create Engines v2.9.2 (GitHub). Held Create:
  Manned Cannons at 0.1.5 (W-43 known boot failure) and rolled back Create:
  Armored Constructs 1.05-prerelease-2.19 after 32 arcon recipe-parse error
  lines (16 unique recipes). Regenerated registry CSVs (794 registry / 633
  pack rows). Rebuilt pair/ZIP: client MRPACK 629 files, server MRPACK 582
  files, server ZIP 586 mods/1,144 entries (SHA-256 `51c50dd6…f58add`). Fresh
  `Done (61.455s)` / restart `Done (31.944s)` clean boots, Tailcraft ready,
  0 recipe/loot/dependency errors, 25 DFC compiles each.
  [Receipt](research/archive/dec-2026-audits.md#batch-mod-updates-2026-12-18)

- **Private snapshot (2026-12-18, W-74 embedded-rights notice correction):**
  Corrected the MagicLib provenance notice to record that the embedded
  1,730,664-byte JAR (`c5412ed7…`) is a local metadata-only repack from
  Hendrix-Shen/MagicLib `0.8-patch.17` (`e3415015…`), not the publisher
  Modrinth `t8Km6ejk` file (1,752,639 bytes, SHA-512 `ef38b9a6…`), with the
  exact three-entry `malilib-extra` removal; refreshed the current embedded-JAR
  table in `research/distribution.md`. Synced `OVERRIDE-NOTICES.md` (SHA-256
  `1c2ec489…`, 25,356 bytes), private witness and `overrides.sha256`. Rebuilt
  pair/ZIP: client 38,775,896 bytes, server 38,748,764 bytes, server.zip
  1,673,326,533 bytes (586 mods, 1,144 entries); fresh `Done (65.900s)` /
  restart `Done (26.715s)` clean boots. No other rights items cleared;
  distribution gate remains blocked. [Receipt](research/archive/dec-2026-audits.md#w74-embedded-rights-audit-2026-12-18)

- **Private snapshot (2026-12-18, W-76 ledger/lock reconciliation):**
  Removed the four HOLD/rejected mods `ars-nouveau` 5.14.0, `forbidden-arcanus`
  2.6.1, `ender-storage` 2.13.0.191 and `storagedrawers` 13.11.4 from the Pakku
  manifest/lock (571 → 566 projects), plus Ender Storage's exclusive dependency
  `codechicken-lib`; cleaned stale `valhelsia-core` lock metadata while keeping
  its accepted row 448. Updated registry CSVs (pack rows 638 → 633; removed
  73 → 78) and added 7 filter entries (95 → 102) to `minea-recipe-fixes/pack.mcmeta`
  hiding Ars-dependent IDAS archmages-tower loot/spawner data and Beyond
  Dimensions' `ars_source_pathway` loot table to eliminate new boot parse
  errors, syncing checksums and `OVERRIDE-NOTICES.md` (SHA-256 `39012f1a…`).
  Rebuilt pair/ZIP: client MRPACK 38,775,229 bytes / 629 files, server MRPACK
  38,748,097 bytes / 582 files, server ZIP 1,673,325,866 bytes / 586 mods
  (1,144 entries). Fresh `Done (50.422s)` / restart `Done (26.792s)` clean
  boots with 0 target/loot/Integrated API/mandatory dependency errors and
  25 DFC compiles each. [Receipt](research/archive/dec-2026-audits.md#w76-ledger-lock-reconciliation-2026-12-18)

- **Repo tooling (2026-12-18):** Removed the GitHub Actions validation workflow
  (`.github/workflows/validate.yml`); the local verification fence remains the
  single gate and is unchanged.

- **Private snapshot (2026-12-18, W-74 mineaero-core license metadata):**
  Changed `mineaero-core` `META-INF/neoforge.mods.toml` from `MIT` to
  `LGPL-3.0-or-later` to match the repository root README/LICENSE (only that
  metadata entry changed in the rebuilt JAR: 12,918 bytes, SHA-256
  `1fce1835…`, SHA-512 `88f0d6ff…`). Updated the vendor/private-witness JAR,
  embedded export pin, `overrides.sha256` and `OVERRIDE-NOTICES.md` (SHA-256
  `751983f0…`), and `mineaero-core/README.md` pin/license notes. Rebuilt
  pair/ZIP: client MRPACK 38,776,369 bytes, server MRPACK 38,749,237 bytes,
  server ZIP 1,699,626,229 bytes (591 mods, 1,149 entries). Fresh
  `Done (48.572s)` / restart `Done (27.784s)` clean boots; extracted core JAR
  reports `license = "LGPL-3.0-or-later"`, Tailcraft ready, 0 dependency/data
  errors, 25 DFC compiles each, no `cache/c2me-dfc`. Distribution gate stays
  blocked for other W-74 rights items. [Receipt](research/archive/dec-2026-audits.md#w74-mineaero-core-license-2026-12-18)

- **Private snapshot (2026-12-18, W-47 Tailcraft UDP embedding):** Rebuilt
  Tailcraft 0.1.0 from `be680945b9a825c5acdefc5869bfa8228302623a` with the
  UDP-capable helper for Sable traffic (host UDP forwarding, join loopback
  TCP+UDP on one port, datagram fragmentation/reassembly). Updated the embedded
  JAR pin/checksum (`a31f399f…`, 35,753,193 bytes), private witness and
  `OVERRIDE-NOTICES.md`. Rebuilt pair/ZIP: client MRPACK 38,776,363 bytes,
  server MRPACK 38,749,231 bytes, server ZIP 1,699,626,223 bytes (591 mods,
  1,149 entries). Fresh `Done (56.711s)` / restart `Done (28.712s)` clean
  boots with Tailcraft ready and the new helper extracted (SHA-256
  `645f1b8766f54fbc…`); helper-level TCP+UDP e2e passed on the extracted
  helper; regression metrics unchanged. Live Sable UDP activation remains
  W-42/W-07 client work. [Receipt](research/archive/dec-2026-audits.md#w47-tailcraft-pack-embed-2026-12-18)

- **Private snapshot (2026-12-18, W-33 LDLib2 closure removal):** Removed
  LDLib2 2.2.51 (`ldlib`), Photon Editor 2.1.4, Sable Photomancy 1.0.1,
  Synaxis 1.6.3, and AeroIE 1.1.0 (which hard-requires Photon) from the Pakku
  manifest/lock (576 → 571 projects) and cleaned stale lock
  `required_dependencies` references to removed IDs on KubeJS/Create Big
  Cannons. Updated registry CSVs (pack rows 643 → 638; removed rows 68 → 73)
  and the private Mods Optimizer override (dropped dead `photon` entry;
  `overrides.sha256` updated). Rebuilt pair/ZIP: client MRPACK 634 files,
  server MRPACK 587 files, server ZIP 591 mods (1,149 entries). Fresh
  `Done (41.885s)` / restart `Done (26.951s)` clean boots with 0 removed-mod
  log mentions, 0 mandatory dependency errors, 0 Every Compat/Spelunkery/loot/
  Continuum errors, 25 DFC compiles each, no `cache/c2me-dfc`; client
  smoke/ModernFix warning check remains W-07/workstation.
  [Receipt](research/archive/dec-2026-audits.md#w33-ldlib2-removal-2026-12-18)

- **Private snapshot (2026-12-18, W-78 Create: Smart Bounds client add):** Added
  Create: Smart Bounds 1.1.0 (`smart_bounds-1.1.0.jar`, Modrinth project
  `kSok4DxT`, version `7hxjQATG`, 132,904 bytes, SHA-512 `1376bb34…`, MIT) as a
  **CLIENT-only** lock project alongside Create: Better FPS; requires NeoForge
  21.1.265+ and Create 6.0.10+ (pack: NeoForge 21.1.266 / Create 6.0.10). Lock
  projects 575 → 576; registry CSVs 794 / 643 rows. Rebuilt final pair/ZIP from
  HEAD `5c96b91` + this change: client MRPACK 639 files includes Smart Bounds
  and Reggadium; server MRPACK/ZIP byte-identical to the W-72/W-77 snapshot
  (596 server mods, no Smart Bounds). Fresh `Done (60.667s)` / restart `Done
  (31.237s)` clean boots; client render-bounds behavior remains W-07 client
  smoke. [Receipt](research/archive/dec-2026-audits.md#smart-bounds-client-add-2026-12-18)

- **Private snapshot (2026-12-18, W-77 Reggadium client trial):** Added
  Reggadium 1.3-beta (`reggadium-neoforge-1.21.1-1.3-beta.jar`, CurseForge
  file 9401116, SHA-512 `745cf3fc…`, LGPL-3.0) as a CLIENT-only external pin
  alongside Sodium (it is an add-on with Sodium/Embeddium settings integration,
  not a Sodium swap); staged exact publisher bytes in `run/candidate-intake/artifacts/`
  and updated registry CSVs (793 registry / 642 pack rows). Rebuilt pair/ZIP:
  client MRPACK 638 files includes the Reggadium reference; server MRPACK/ZIP
  are byte-identical to the W-72 snapshot (596 server mods, no Reggadium).
  Fresh `Done (46.760s)` / restart `Done (32.318s)` clean boots, 0 Every
  Compat/Spelunkery/loot/Continuum errors; client smoke/co-existence checks
  remain W-07. [Receipt](research/archive/dec-2026-audits.md#reggadium-client-add-2026-12-18)

- **Private snapshot (2026-12-18, W-72 Cosmonautics prompt suppression):**
  Added `side-overrides/client/config/rocketnautics-client.toml` from the pinned
  Cosmonautics 26.12.310 generated client config with only
  `hasShownWorldBorderWarning = true` to suppress the first-join world-border
  prompt; synced private mirror/`overrides.sha256` (458 entries) and updated
  `licenses/OVERRIDE-NOTICES.md` (24,449 bytes; 4 client-side refs). Rebuilt
  pair/ZIP; fresh `Done (47.227s)` / restart `Done (30.660s)` clean boots, 0
  Every Compat/Spelunkery/loot errors, 25 DFC compiles each, no
  `cache/c2me-dfc`; client prompt-absence smoke pending.
  [Receipt](research/archive/dec-2026-audits.md#cosmonautics-border-prompt-2026-12-18)

- **Private snapshot (2026-12-18, W-71 Epic Fight client config):** Added
  `side-overrides/client/config/epicfight-client.toml` from the pinned Epic
  Fight 21.17.3.1 generated client config with only
  `[ingame] enable_cosmetics = false`; synced private mirror/`overrides.sha256`
  (457 entries) and updated `licenses/OVERRIDE-NOTICES.md` (23,914 bytes; 3
  client-side refs). Rebuilt pair/ZIP; fresh `Done (44.564s)` / restart `Done
  (31.153s)` clean boots, no client request observable server-side, 0 Every
  Compat/Spelunkery/loot errors, 25 DFC compiles each, no `cache/c2me-dfc`;
  client smoke verification pending. [Receipt](research/archive/dec-2026-audits.md#epic-fight-client-config-2026-12-18)

- **Private snapshot (2026-12-18, W-69 KubeJS web server override):** Added
  `kubejs/config/web_server.json` with `enabled: false` to shared overrides,
  synced private mirror/`overrides.sha256` (456 entries) and updated
  `licenses/OVERRIDE-NOTICES.md` (433 tracked overrides). Rebuilt pair/ZIP;
  fresh `Done (47.807s)` / restart `Done (32.767s)` clean boots preserve the
  disabled config, 0 local-web-server lines, 0 Every Compat/Spelunkery/loot/
  Continuum errors, 25 DFC compiles each, no `cache/c2me-dfc`. Client-side
  web-server verification remains in the next client smoke.
  [Receipt](research/archive/dec-2026-audits.md#kubejs-web-server-override-2026-12-18)

- **Private snapshot (2026-12-18, owner-approved removals):** Removed Create:
  Pantographs & Wires, Fast Async Backups (WorldBackup 3.0.0), and client-only
  GLA/Slipstream from the Pakku manifest/lock (579 → 575 projects), updated
  registry CSVs (pack rows 645 → 641) and removed entries (64 → 68), and rebuilt
  pair/ZIP (596 server mods). Fresh `Done (53.734s)` / restart `Done (30.962s)`
  clean boots with no target JAR/log references; Every Compat/Spelunkery/loot/
  Continuum errors 0, 25 DFC compiles each, no `cache/c2me-dfc`.
  [Receipt](research/archive/dec-2026-audits.md#w76-owner-removals-2026-12-18)

- **Private snapshot (2026-12-18, W-75 Dawn of Time recipe templates):** Added
  8 locally authored `dawnoftimebuilder:recipe/oak_*` shaped recipe templates
  (`planks_plate`, `planks_edge`, `pergola`, `lattice`, `beam`, `wall`,
  `support_beam`, `support_slab`) so Every Compat can generate recipe-swapped
  wood variants; added Dawn of Time MIT license text/notice. Rebuilt pair/ZIP;
  fresh `Done (51.432s)` / restart `Done (30.747s)` clean boots with Every
  Compat recipe-template errors 8 → 0 and no dynamic-resource failure summary,
  Spelunkery/loot/Continuum errors 0, 25 DFC compiles each, no
  `cache/c2me-dfc`. Remaining GeckoLib/CBC Going Ballistic/Railways items stay
  open upstream/advisory in W-75.
  [Receipt](research/archive/dec-2026-audits.md#w75-dawn-of-time-recipes-2026-12-18)

- **Private snapshot (2026-12-18, W-75 Spelunkery override restoration):**
  Restored 111 missing Spelunkery 0.4.5 `spelunkery:overrides/*` source files
  (43 loot, 42 Create recipe, 26 worldgen; copied byte-identical from the
  pinned JAR) into `minea-recipe-fixes`; updated the copied-override notice to
  LGPLv3 provenance. Rebuilt pair/ZIP; fresh `Done (73.753s)` / restart `Done
  (30.967s)` clean boots with Spelunkery warnings/failures 111 → 0, loot
  errors 0, Continuum recipe errors 0, 25 DFC compiles each, no
  `cache/c2me-dfc`. Remaining Every Compat/GeckoLib/CBC Going Ballistic/
  Railways items stay open upstream/advisory in W-75.
  [Receipt](research/archive/dec-2026-audits.md#w75-spelunkery-overrides-2026-12-18)

- **Private snapshot (2026-12-18, W-75 stray mod-data fixes):** Filtered four
  stray broken loot tables (`arcon`, `beyonddimensions`, `create_continuum`
  and a corrected `createtreadmill` replacement) and repaired two malformed
  Create: Continuum recipe JSONs; rebuilt pair/ZIP; fresh `Done (71.051s)` and
  restart `Done (31.816s)` clean boots with loot errors 8 → 0 and Continuum
  recipe errors 8 → 0, 25 DFC compiles each, no `cache/c2me-dfc`. Remaining
  Every Compat/Spelunkery/GeckoLib/CBC Going Ballistic/Railways items stay
  open upstream/advisory in W-75.
  [Receipt](research/archive/dec-2026-audits.md#w75-stray-mod-data-fixes-2026-12-18)

- **Private snapshot (2026-12-18, W-56 optional loot filter):** Added two
  exact OpenLoader filters for 256 Design n' Decor Dye-Depot-colored loot
  tables and 267 Railways optional-mod track tables; rebuilt pair/ZIP; fresh
  `Done (47.749s)` and restart `Done (31.772s)` clean boots with `dndecor` /
  `railways` loot errors 512/534 → 0 (total loot errors 1054 → 8), 25 DFC
  compiles each, no `cache/c2me-dfc`. Remaining W-56 notes split to W-75.
  [Receipt](research/archive/dec-2026-audits.md#optional-loot-overrides-w56-2026-12-18)

- **Private snapshot (2026-12-18, W-39/W-40 provenance notices):** Updated
  `licenses/OVERRIDE-NOTICES.md` and added preserved texts for Alternate
  Current (MIT), MagicLib (LGPL-3 + MixinExtras MIT), Sable (PolyForm Shield),
  GLA (ARR), Slipstream (MIT placeholder) and LGPL-3.0; inventoried 310
  copied overrides and all 598 server-ZIP mod JARs (+254 nested JAR entries)
  with exact hashes. Rebuilt pair/ZIP; fresh `Done (52.264s)` and restart
  `Done (31.765s)` clean boots, 25 DFC compiles each, no `cache/c2me-dfc`.
  Rights decisions remain W-74; distribution gate blocked.
  [Receipt](research/distribution.md#current-snapshot-provenance-inventory-2026-12-18)

- **Private snapshot (2026-12-18, W-54 IDAS optional-compat gating):** Gated
  IDAS 1.14.0's five Ice-and-Fire chest loot tables behind
  `neoforge:mod_loaded iceandfire` and replaced the all-Ice-and-Fire
  `dread_citadel` spawner list with an empty list via `minea-recipe-fixes`;
  rebuilt pair/ZIP; fresh `Done (58.636s)` and restart `Done (31.606s)` clean
  boots with 0 Ice-and-Fire loot/spawner parse errors, 25 DFC compiles each,
  no `cache/c2me-dfc`. [Receipt](research/archive/snapshots-2026-12.md#idas-ice-and-fire-gating-2026-12-18)

- **Private snapshot (2026-12-18, W-16 NTGL listing cache):** Added
  `NtglConfigUtilsMixin` + `ListingCache` to `mineaero-core` 0.1.2 so NTGL
  3.2.0 lists `cc/equipment`/`cc/chassis` JSON once per reload instead of once
  per registered item/entity type (upstream issue #22). Controlled fresh/
  restart A/B cut launch-to-Done from 251→164 s and 201→153 s (initial
  datapack loads ~77→28 s); rebuilt pair/ZIP; final snapshot fresh
  `Done (55.617s)` (176 s launch-to-Done) and restart `Done (32.505s)`
  (153 s), 25 DFC compiles each, no `cache/c2me-dfc`, clean stops.
  [Receipt](research/archive/snapshots-2026-12.md#ntgl-listing-cache-w16-2026-12-18)

- **Private snapshot (2026-12-18, combined verification):** Rebuilt the pair/ZIP
  from merged HEAD with C2ME DFC dump suppression (mineaero-core 0.1.1),
  `create:wrench_pickup` replacement tag, Create: Engineering Curios fixes,
  Chunksmith LOD disabled and data-pack fixes. Fresh `Done (56.091s)` and restart
  `Done (31.533s)` clean boots; 25 DFC compiles each, no `cache/c2me-dfc`, zero
  targeted tag/Curios/recipe/advancement errors, 27 Curio slots.
  [Receipt](research/archive/snapshots-2026-12.md#combined-snapshot-verification-2026-12-18)

- **Private snapshot (2026-12-18, C2ME DFC debug dumps suppressed):** Added
  `C2meGenDumperMixin` to `mineaero-core` 0.1.1 to skip C2ME's unconditional
  DFC `.class`/`.gv` debug dumps while keeping compilation active; rebuilt
  pair/ZIP; fresh `Done (51.266s)` and restart `Done (31.923s)` clean boots with
  25 DFC compiles each and no `cache/c2me-dfc` directory. [Receipt](research/archive/snapshots-2026-12.md#c2me-dfc-dump-suppression-2026-12-18)

- **Private snapshot (2026-12-18, W-53 `create:wrench_pickup` tag fix):**
  Filtered all mod `create:wrench_pickup` block-tag resources in the
  `minea-recipe-fixes` OpenLoader pack and shipped a merged 938-value replacement
  (`replace: true`, 15 contributors minus
  `create_delete_and_repeat:copper_coghweel`). Fresh `Done (55.424s)` and
  restart `Done (35.706s)` dedicated boots at Java 21 both logged 0
  wrench_pickup/copper_coghweel missing-ref or KubeJS errors and exited 0.
  [Receipt](research/archive/snapshots-2026-12.md#wrench-pickup-tag-fix-2026-12-18)

- **Private snapshot (2026-12-18, Create: Engineering Curios fixes):** Fixed
  Create: Engineering 1.0.0's empty `clipboardslot.json` (0-byte; parse and
  unregistered-slot errors) with a Curios 9.6.1-valid slot override, and fixed
  the `suit.json` tag item namespace typo
  (`createengineering:` → `createengenieering:engenieerssuit`), adding the
  canonical `data/curios/tags/item/suit.json` path Curios actually loads.
  Fresh dedicated boot `Done (48.741s)` and restart `Done (39.545s)` at Java 21
  logged 27 Curios slots, zero `clipboardslot` errors, and matched both
  `#curios:suit` and the registered suit item via runtime probe; both stopped
  cleanly with exit 0. [Receipt](research/archive/snapshots-2026-12.md#create-engineering-curios-fixes-2026-12-18)

- **Private snapshot (2026-12-18, Chunksmith LOD disabled):** Set tracked
  `chunksmith/config.json` `lodEnabled` from `auto` to `false` to stop the
  unused dedicated-server LOD store/extraction (source review W-61). Fresh
  `Done (105.069s)` and restart `Done (38.706s)` dedicated boots both logged LOD
  disabled and exited cleanly. [Receipt](research/archive/snapshots-2026-12.md#chunksmith-lod-disabled-2026-12-18)

- **Private snapshot (2026-12-17, data-pack fixes + removals verified):** Fixed
  Bountiful Fares 3.1.2's stale `rice_from_rice_panicle_milling` recipe schema,
  lowercased 14 IDA map-trade icons, and fixed invalid advancement parents
  (dungeons-and-taverns, Dungeons Arise, Nether Expansion) via the existing
  `minea-recipe-fixes` OpenLoader pack. Also includes the startup hot-path removals:
  client-only MoreCulling 1.0.11, PuzzlesLib QoL trio Easy Anvils/Easy Magic/Visual
  Workbench (PuzzlesLib kept for four other dependents), and CarryOnAeroCompat 1.1.1
  (dead mixin target in Carry On 2.2.6.13). Registry regenerated. Fresh dedicated boot
  `Done (72.076s)` and restart `Done (33.153s)` at Java 21, clean stop; fixed log
  errors dropped to 0. Client reload/gameplay untested.
  [Verification](research/archive/snapshots-2026-12.md#data-pack-fixes-and-current-head-verification-2026-12-17)
  · [Startup review](research/archive/dec-2026-audits.md#boot-time-investigation-startup-profile-decode-and-levers-2026-12-16-17)
  · [MMT checks](research/archive/dec-2026-audits.md#mmt-pack-check-on-current-pack-2026-12-16-debian-only)

- **Private snapshot (2026-12-16, Sable data fix):** Fixed `sablephysicscompat`
  1.3.0's malformed Sable datapack entries via a filtered OpenLoader pack (hide
  the JSON-array `physics_block_properties/float.json` and unreadable
  `sable:bouncy` tag; ship the merged `sable:bouncy` tag with Sable's own
  `minecraft:slime_block` plus 7 compat entries). Fresh and restart dedicated
  boots at `-Xmx8G` and `-Xmx6G` all reached Done, logged zero Sable
  physics/bouncy errors, saved, and stopped cleanly via the new FIFO stdin
  runner; startup still ~200 s wall. Client 8 GB SP retest deferred.
  [Receipt](research/archive/snapshots-2026-12.md#sable-data-fix-fifo-console-runner-and-log-noise-dispositions-2026-12-16)

- **Private snapshot (2026-12-16, Diorama removal):** Removed Diorama 0.14.0
  (`diorama-map`) after the client A/B removed its recurring GPU-bake freezes (29 ->
  6 "Can't keep up", baseline stalls gone); the 14 GB no-Diorama run still showed
  one 102s EMI/TMRV/heap-pressure stall. Fresh dedicated boot `Done (64.456s)` with
  exit 0; restart `Done (34.053s)`, Tailcraft ready/key stable, TCP+UDP 25565
  healthy. **Verified working configuration: Diorama removed + 16 GB client heap.**
  16 GB workstation run and >6 min LAN join from 192.168.0.209 were stable after
  EMI reload (heap 62-64%; no 102s stall; seven 2.2-3.6s load stalls; startup 8m31
  + ~2m EMI reload). Sable UDP auth passed; F3 FPS blocked by workstation UAC;
  voice UDP 24454/Sable physics-properties and RightClickHarvest timeout are
  nonfatal follow-ups. [Receipt](research/archive/snapshots-2026-12.md#client-smoke-fixes-configs-backported-spellbooks-2026-12-16)

- **Private snapshot (2026-12-16, client smoke fixes):** Removed Backported Spellbooks
  0.1.2 (calls the old VanillaBackport `ModItems` class moved in 1.2.2; no newer addon
  file) and canonicalized eight config overrides (added `quark-common.toml` and
  `yammo-common.toml` with `autoStructureUpgrade = false` to stop YAMO's join structure
  scan). Fresh dedicated boot reached `Done (76.665s)`, Tailcraft ready, saved, and
  exited cleanly with no YAMO scan; client smoke retest pending. [Receipt](research/archive/snapshots-2026-12.md#client-smoke-fixes-configs-backported-spellbooks-2026-12-16)

- **Private snapshot (2026-12-16, optional macOS client mods):** Added GLA 1.2.0 and
  Slipstream 0.2.0 as client-only pins for macOS players (Apple Silicon; GLA requires
  macOS 15.4+). Both are inert on Windows/Linux: GLA exits when `os.name` is not Mac
  or arch is not aarch64, and Slipstream's presentation path returns to vanilla GLFW
  off-macOS. Dedicated-server candidate has neither jar. [Receipt](research/archive/snapshots-2026-12.md#optional-macos-client-mods-2026-12-16-user-request)

- **Private snapshot (2026-12-16, client-heap perf cuts):** Removed Rechiseled 1.3.0,
  Rechiseled: Create 1.1.1, Handcrafted 4.0.3, Create: Food 3.2.0, and ExtraDelight
  2.7.2 per user directive toward a <=8 GB client heap (kept Display Delight;
  Chipped/Athena were already removed). Cleaned the Create: Food recipe fix/filter and
  EveryCompat's Rechiseled blacklist. Zero retained dependents; fresh (`Done 79.217s`)
  and restart (`Done 37.706s`) dedicated boots reached Done, Tailcraft ready, saved, and
  exited cleanly with TCP+UDP 25565 healthy and stable Tailcraft key. Client 8 GB join
  remains untested. [Receipt](research/archive/snapshots-2026-12.md#client-heap-perf-cuts-rechiseled-handcrafted-create-food-extradelight-2026-12-16)

- **Private snapshot (2026-12-16, train consolidation):** Updated Create Train Parts
  0.6.1 -> 0.7.0 and removed seven overlapping/dependency-heavy train addons
  (Threaded Trains, Track API, Immersive Signals, Modern Train Parts, Train Utilities,
  Dual Gauge Track, Parallel Tracks) per user directive. No retained dependents; fresh
  and restart dedicated boots reached Done, Tailcraft ready, saved, and exited cleanly
  with zero removed-mod references. Client smoke test pending. [Receipt](research/archive/snapshots-2026-12.md#train-consolidation-2026-12-16)

Versions follow the [Pakku manifest](pakku/full-source/pakku.json). [Archive receipts](docs/release-snapshot.md)

- **Private snapshot (2026-12-16, Cablecars + Railways Untold removal):** Removed
  Create Cablecars 1.1.2 and Railways Untold 1.2.2 per user directive (Cablecars
  purged; Railways Untold removed until out of beta and open source). Also removed
  the Cablecars server config and external pin; no retained dependents found.
  Built on top of the seven-mod addition snapshot; fresh and restart dedicated boots
  passed with client join over LAN, but the live session hit a server watchdog crash
  in Sable/LocoNautics/HostileSkies entity collision (gameplay not clean). [Receipt](research/archive/snapshots-2026-12.md#create-cablecars-railways-untold-removal-2026-12-16)

- **Private snapshot (2026-12-16, mod additions):** Added Exposure: Polaroid 1.1.6, Scholar 1.2.11, Horseman 1.5.15, Chalk 2.0.6, Chalk: Chars 1.0.1, Sooty Chimneys 1.3.5, and Thief 1.2.7 (Modrinth, both sides). Excluded Exposure Catalog and Monobank per user request; Envelope remains deferred. Fresh dedicated boot reached `Done`, saved, and exited cleanly; client join/GUI untested. [Receipt](research/archive/snapshots-2026-12.md#mod-additions-2026-12-16-user-request)

- **Private snapshot (2026-12-16, combined removal candidate):** Final combined pair
  removes Very Many Players, Sable VMP Compatibility, Create Railways Navigator, Chipped,
  Athena, Graphene, Particle Core, and No See, No Tick; keeps AsyncParticles/OBE; disables
  Adaptive Performance Tweaks' remaining automatic features; fixes Aeronautical Explorations
  into the client export; and integrates Tailcraft 0.1.0 (TCP-only helper caveat). Fresh and
  restart dedicated boots reached `Done`, Tailcraft ready, saved, and exited cleanly with
  zero view-distance flapping. Client join/GUI untested. [Receipt](research/archive/snapshots-2026-12.md#redundant-performance-mods-apt-feature-cleanup-2026-12-16)

- **Private snapshot (2026-12-16, redundant performance cleanup):** Removed Graphene,
  Particle Core, and No See, No Tick (user request; kept AsyncParticles and OBE), cleaned
  the stale Better Block Entities list rows, and disabled Adaptive Performance Tweaks'
  automatic items, spawn, experience-orbs, and gamerule features so ServerCore remains
  the single dynamic owner. Dependency scan found no retained dependents; intended for
  the combined pair build and boot verification. [Receipt](research/archive/snapshots-2026-12.md#redundant-performance-mods-apt-feature-cleanup-2026-12-16)

- **Private snapshot (2026-12-16, Chipped purge + EveryCompat blacklist):** Removed
  Chipped 4.0.2 and its Chipped-only library Athena 4.0.6 (user request). Added
  EveryCompat's module blacklist for Rechiseled (Chipped is removed from the pack). No
  retained mod requires Chipped or Athena. Fresh dedicated server boot verified clean and
  EveryCompat logged no Chipped/Rechiseled modules. [Receipt](research/archive/snapshots-2026-12.md#chipped-purge-athena-removal-and-everycompat-rechiseled-blacklist-2026-12-16)

- **Private snapshot (2026-12-16, VMP/Railways removal):** Removed Very Many Players
  (NeoForge), Sable VMP Compatibility, and Create Railways Navigator (user request).
  Dependency scan over the remaining server JARs found no retained dependents.
  [Receipt](research/archive/snapshots-2026-12.md#vmp-sable-vmp-compatibility-create-railways-navigator-removal-2026-12-16)

- **Private snapshot (2026-12-15, Tailcraft integration + holds):** Integrated Tailcraft
  0.1.0 from the pinned source build (client/server; config auto-creates per server).
  Known limit: the helper forwards TCP only, so Sable's UDP authentication does not work
  through the Tailcraft address. Manned Cannons 2.0.1 failed boot and was rolled back to
  0.1.5; Photon Editor held at 2.1.4. Server launch profile collected and analyzed.
  [Receipt](research/archive/snapshots-2026-12.md#pack-integration-tailcraft-manned-cannons-photon-hold-2026-12-1516)

- **Private snapshot (2026-12-15, APT distance fix):** Disabled Adaptive Performance Tweaks' dynamic view and simulation distance features; ServerCore remains the single dynamic owner. Server-only boot showed view-distance flapping eliminated (200 → 2 post-Done changes) and the simulation-distance overlap warning gone. Fresh dedicated server boot verified clean. [Receipt](research/archive/snapshots-2026-12.md#apt-adaptive-distance-configs-2026-12-15)

- **Private snapshot (2026-12-15, map cleanup):** Removed Map Atlases 1.21-7.0.1 (user request).
  Its only hard dependency, Moonlight Lib, is retained because eight other mods require it; no
  other library was exclusive to Map Atlases. Fresh dedicated server boot verified clean after
  removal. [Receipt](research/archive/snapshots-2026-12.md#map-atlases-removal-2026-12-15)

- **Private snapshot (2026-12-15):** Replaced the Xaero map stack (Xaero's Minimap,
  Xaero's World Map, Create - Xaero's map, Xaero Train Map) with Diorama 0.14.0 on both
  sides (MIT). 3D Maps remains. Fresh and restarted dedicated server boots
  reached `Done`, saved, and stopped cleanly; client join, gameplay, frame pacing, and
  publication gates remain untested. [Receipt](research/archive/snapshots-2026-12.md#diorama-map-replacement-2026-12-15)

- **0.1.5 (private, 2026-12-13):** Removed Create Aeronautics Lift Patch and every mod whose
  sole purpose is adding Copycats blocks or patching them: Copycats+, Simulated Copycats,
  Copyfoxies, Weightworks, Copycats+ Additions. Forced collateral (hard Copycats
  dependencies): Create: Modular Propellers (aeromodular) and Create MoreFix (hard mixin
  reference). Also removed the minea-connected copycat physics datapack selector.
  Dedicated boot verified clean. Also removed flw-vanillin (its nested Flywheel 1.0.4
  raced Create's 1.0.6 in jarjar resolution and broke simulated/sable on the client) and
  added Create: Easy Schematics 1.0.0 as a client-only pin, and Easy Mob Farm 11.2.0,
  Glow Sticks 7.5.1, Wicked Hands 1.0.0 (+ Easy NPC Core 7.22.2, Easy Model Entities 2.6.0),
  and Create: Engine Engineer 2.9.0 (GitHub). Added the client-only Fresh Animations
  stack: Fresh Animations 1.11.2, All Extensions 1.10.2, and Player Extension 1.1
  resource packs on Entity Model Features 3.3.16 + Entity Texture Features 7.2.9
  (enable all three in-game, Extensions/Player above base), plus TryItOut 0.2.1-beta
  (both sides) and the preserved side-chat pins First-person Model 2.8.0 and
  Bathymetry 1.0.5 (client-only). Also removed LocalizedWeather (user request,
  2026-12-13; Create: Sky stays for world generation).
  [Receipt](research/promotions.md#015-copycat-and-lift-patch-removal)

- **0.1.4 (private, 2026-12-13):** Promoted the 473-row candidate intake index into the
  Pakku source: 424 additional Modrinth pins (600 total), 74 external pins (CurseForge,
  GitHub, FTB maven; 79 total), and the ShipRegistry shim + repacked MagicLib as embedded
  JARs, plus 19 user-requested direct adds. TMRV now ships server-side too, so its `jei`
  provider resolves for rows 363/364/617/665. Combined-set exclusions (boot-tested):
  row 642 (Refined Storage pin conflict), PonderJS + Delivery Required (Flywheel jarjar
  resolution), vbextras, Lightspeed, and others — see the receipt. Dedicated boot,
  restart, and SRTG preset world verified; combined client join not yet verified.
  [Receipt](research/promotions.md#trial-promotion-2026-12-13-014)

- **0.1.3 (private, 2026-12-04):** Promoted the 0.1.2 trial winners and their exact
  dependencies into the Pakku source: 26 candidates plus six dependency pins, and the
  CurseForge More Envelopes pin. Kept Chunksmith, so Chunky and ChunkyBorder stay out.
  [Receipt](research/promotions.md#trial-promotion-2026-12-04)

- **0.1.2 (private, 2026-11-25):** Eight mod updates. Held Sodium 0.8.13 and Flerovium 1.2.0 together after the newer pair failed with Sable's bundled Veil. [Receipt](research/promotions.md#private-pack-upgrade-to-012-2026-11-25)
- **0.1.1 (private, 2026-11-24):** Updated 20 mods and Complementary Reimagined r5.10. Held Sodium after a beta crash. [Receipt](research/promotions.md#private-pack-mod-upgrade-2026-11-24)
- **November 2026 development:** [Pakku replaced Packwiz](pakku/w10-pakku-cutover-20261119.md), with a runnable ZIP built from the server MRPACK. Server-environment mods needed in single-player now ship on both sides. Added [Geology/TFMG and recipe fixes](research/archive/nov-2026-receipts.md#w3-geology-and-tfmg-pin-history), [partial server defaults](defaultconfigs/README.md), and [four W4 trial pins](research/archive/nov-2026-receipts.md#w4-four-candidate-trial-2026-11-17). [Pre-upgrade verification](research/archive/nov-2026-receipts.md)
- **0.1.0 (2026-11-16):** First playable frozen archive: Create/Aeronautics, Aether, EMI, terrain mods, and optional shaders. The frozen artifact and later experimental pins are distinct. [Frozen archive evidence](docs/release-snapshot.md#first-frozen-010)
