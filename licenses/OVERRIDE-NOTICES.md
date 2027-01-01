# Notices for copied overrides and embedded artifacts

Provenance record for the copied, adapted and generated third-party material shipped in this
repository and its pre-release release assets. It is not a license grant or legal determination.

On 2026-12-29 the owner confirmed permission to publish the tracked copied and adapted
third-party data recorded here as-is in the public repository and its pre-release release
assets. That permission applies to every copied or adapted item below unless an item states
another date.

License texts are in this directory. Per-file paths and SHA-256 digests for tracked overrides
and configs are in [pakku/full-source/overrides.sha256](../pakku/full-source/overrides.sha256).
Required credits and the listing credit/terms block are in
[CREDITS-AND-TERMS.md](CREDITS-AND-TERMS.md); the LGPL corresponding-source offer is in
[MagicLib-CORRESPONDING-SOURCE.md](MagicLib-CORRESPONDING-SOURCE.md). Local build receipts and
staging paths from older history are not part of this repository.

## Embedded JARs

- **Alternate Current** — `mods/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar` (patched
  SHA-256 `dce99f55b2bba74bd4a5dca33943ce0a8f4361818ba35498f8df24f9f8be06b4`). Upstream origin,
  hashes and MIT notice: [vendor/alternate-current/README.md](../vendor/alternate-current/README.md)
  and [Alternate-Current-MIT.txt](Alternate-Current-MIT.txt). The patch changes only the
  `META-INF/neoforge.mods.toml` Minecraft dependency upper bound from `[1.21,1.21.1)` to
  `[1.21,1.21.2)`; classes, mixins, resources and other metadata are byte-identical. The JAR has
  no license-named entry; the MIT notice is packaged alongside it in `mineaeronatics-licenses/`
  in both MRPACKs.
- **mineaero-core** — `mods/mineaero_core-0.1.4.jar` (SHA-256
  `8236983c06d69a2f193cecc95a5ceceadbc530d6cbec05281b9c4857a31fad7e`, SHA-512
  `8579c17b90f64666abfd39ecc1a3d9813a205d1fd11190ee9a19f02d56d88489e2ea62c56df90115abf2fe05693b55bd9d556a10e250a5ea2d5438a3f2be1185`;
  behavior and pin in [mineaero-core/README.md](../mineaero-core/README.md)). Local source build
  of the repository's `mineaero-core/` module (NeoForge 21.1.266, Java 21, version 0.1.4).
  Module metadata declares LGPL-3.0-or-later, matching the root LICENSE per the owner's
  2026-12-18 decision, and the JAR has no separate license-named entry. It gates structure
  starts by distance from origin, suppresses C2ME debug DFC dumps while keeping compilation
  active, caches NTGL 3.2.0 datapack listings per resource reload, and sets
  `spark.useOsTmpDir=true` during construction (spark 1.10.124 reads only the system property),
  and clears stale static server/world references and ServerLevel-keyed maps on server stop
  (aeroclaims, Open Parties and Claims, Neruina, aeronauticsdiscovery, Cosmonautics,
  Thaumaturge Optimization, chunksmith, Exposure, Easy Mob Farm, Simple Voice Chat,
  Forgified Fabric API, Reggadium, StreamsReflowing; fail-soft reflection, no-op when a target
  class or field is absent). A
  client-only companion clears heap-proven ClientLevel/LocalPlayer static caches on logout/client
  unload (Dist.CLIENT only).
  The LGPLv3 text (`LGPL-3.0.txt`) is packaged alongside it in `mineaeronatics-licenses/` in both
  MRPACKs, and the corresponding source is the repository's `mineaero-core/` module.
- **Tailcraft** — `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` (SHA-256
  `a31f399f136c56ae4512e17983b8dedea5db829829a63f782ce52e46d2ff6f4c`, SHA-512
  `c6bbd8cced42d335244e2237fab81bbc3fad0d3fabbc3f0b97df52472fc28205afe22537745686eea82427a2d36b247b67df4436934e3ef55f101502a45e9e28`).
  Local source build of [Hellfrosted/tailcraft](https://github.com/Hellfrosted/tailcraft) at
  commit `be680945b9a825c5acdefc5869bfa8228302623a` (a NeoForge port of
  [RefinedChicken/tailcraft](https://github.com/RefinedChicken/tailcraft) at
  `31328bf18bc54f8b42b27efbeb6e23624eea9c80`) containing the UDP-capable helper for Sable
  traffic. The prebuilt JAR is tracked at `vendor/tailcraft/tailcraft-0.1.0-neoforge.1.21.1.jar`
  with provenance and hashes in [vendor/tailcraft/README.md](../vendor/tailcraft/README.md).
  Metadata declares BSD-3-Clause; the text is
  [Tailcraft-BSD-3-Clause.txt](Tailcraft-BSD-3-Clause.txt), and the JAR embeds
  `META-INF/LICENSE-tailcraft.txt` and `META-INF/TAILCRAFT-NOTICES.txt` with bundled Go helper
  notices (the mod metadata `authors` omits Josiah Raymond, whose copyright line is retained in
  the embedded LICENSE). The license text is also packaged in `mineaeronatics-licenses/`.
- **MagicLib** — `mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` (1,730,664 bytes; SHA-256
  `c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002`, SHA-512
  `a6fba0e6e71984e7a405155c9dcd5581b66af7c7e82590f3dfa26ecdccddb05f54d665a1184f2b65c3528dda1e89e3fb1395c09f9dc78e882c22004a091e841f`).
  Local metadata-only repack from [Hendrix-Shen/MagicLib](https://github.com/Hendrix-Shen/MagicLib)
  tag `0.8-patch.17` / commit `e3415015670294479745f7ae9cc319ba4ddefe2a`, not the publisher
  Modrinth file [`t8Km6ejk`](https://modrinth.com/mod/magiclib/version/t8Km6ejk) (1,752,639
  bytes; SHA-512
  `ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3`).
  It removes three `malilib-extra` entries (`magiclib-malilib-extra.mixins.json`,
  `top/hendrixshen/magiclib/entrypoint/malilib/`, `MagicLibNeoForge.class`) because that mixin
  targets a method removed in frozen-pack MaLiLib, updates `META-INF/MANIFEST.MF`,
  `META-INF/mods.toml` and `META-INF/neoforge.mods.toml` (template placeholders expanded;
  submod/dependency/mixin entry removed), and leaves the other 1,291 common entries
  byte-identical. Metadata declares `LGPL-3` (Modrinth labels `LGPL-3.0-only`); embedded
  `LICENSE` and `LICENSE_MixinExtras` are preserved as
  [MagicLib-LGPL-3.0.txt](MagicLib-LGPL-3.0.txt) and [MixinExtras-MIT.txt](MixinExtras-MIT.txt).
  Per the owner's 2026-12-21 decision the embedded-JAR route is approved with a tracked repack
  recipe and corresponding-source bundle route: [vendor/magiclib/](../vendor/magiclib/README.md)
  holds `../tools/packtools.lua` and `../tools/packlib.lua` (reproduce this exact JAR byte-for-byte from the pinned publisher file,
  verifying its SHA-512 and output hashes), the three tracked `metadata/META-INF/` files, and
  `magiclib-source-bundle` subcommand. The repacked JAR is also tracked at
  `vendor/magiclib/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` for clean-clone builds. The
  corresponding source is the upstream source at commit
  `e3415015670294479745f7ae9cc319ba4ddefe2a` (immutable archive SHA-256
  `4405ab75645e0713c32372ed8a0524c74e97725aac3b50772a097475d817b5c9`) plus the local
  modification files; [MagicLib-CORRESPONDING-SOURCE.md](MagicLib-CORRESPONDING-SOURCE.md) ships
  with the pack and carries the written offer, and both license texts are packaged in
  `mineaeronatics-licenses/`. The unmodified upstream source and the reproducible bundle script
  keep the LGPL corresponding-source obligation concrete; the written offer and both license
  texts ship with the pre-release.

## Copied or adapted data and generated configuration

- **Create: Connected AGPL-3.0 config override** (`config/create_connected-common.toml`) —
  owner decision 2026-12-21: accept AGPL-3.0 scope and ship the required license. Pinned Create:
  Connected 1.3.4 `create_connected-1.3.4-mc1.21.1.jar` (Modrinth `Vg5TIO6d` version `nu0SRAzo`
  per its CDN URL, SHA-256 `3b270005503a0bad5912d20e58414e1e627cc394bb0bf34f9dd07c4bc2116ffe`,
  SHA-512
  `05dd0871ae5813b4cc395be5a667e93ffd85e50a86543744331257dd65ea9ba3b801486c557d1687bf114fe446e5265ab10fce606c499f25b313d8af561641f4`);
  metadata and [versioned source](https://github.com/hlysine/create_connected/blob/741c951e7207db902ea18c83af9aa75870a2d833/gradle.properties)
  label GNU Affero General Public License v3.0 while Modrinth reports AGPL-3.0-or-later; the
  [tagged license](https://github.com/hlysine/create_connected/blob/741c951e7207db902ea18c83af9aa75870a2d833/LICENSE)
  is preserved as [Create-Connected-AGPL-3.0.txt](Create-Connected-AGPL-3.0.txt) and packaged in
  `mineaeronatics-licenses/`. The config override was originally the generated default with
  comments from `CCommon$Comments.class`; it is now reduced to the 13 local non-default feature
  switches only (12 `[features]` booleans and `[feature_categories] copycats`, all `false`; no
  upstream comments remain). Owner decision 2026-12-28 added Dye Depot 2.1.3 and deleted the
  former 16 conditional `dye_depot_*_fan_dyeing_catalyst` loot-table copies
  (`overrides/config/openloader/packs/minea-connected/`) and their
  `Create-Connected-SOURCE-OFFER.md`: pinned Create: Connected registers those catalyst blocks
  and loot tables normally when Dye Depot is installed. Only the local boolean config values
  remain; no upstream code or copied data ships in this override.
- **ServerCore configuration** (`servercore/`) — comments also found in the pinned ServerCore
  1.5.19 binary, which labels itself MIT; the upstream
  [MIT notice](https://github.com/Wesley1808/ServerCore/blob/5ffab9c18b5da9992a732db67dd362259e5acf91/licenses/MIT.md)
  is preserved as [ServerCore-MIT.txt](ServerCore-MIT.txt), packaged alongside the config in
  `mineaeronatics-licenses/`.
- **SSRD configuration** (`config/ssrd-common.toml`) — locally authored three-key override for
  Separate Sable Render Distance 2.1.3 by Ranold (Modrinth `fJ183v3D`, version `tcD1DJlf`,
  `SSRD-2.1.3-1.21.1.jar`; `META-INF/neoforge.mods.toml` declares `All Rights Reserved`; kept
  as an unmodified reference, not rehosted). The file sets only `physicsRenderDistance = 12`,
  `minPhysicsRenderDistance = 4` and `maxPhysicsRenderDistance = 32` (pinned mod defaults are
  128, 16 and 4096). No upstream comments or copied text remain; the config spec fills all
  other defaults at runtime. The values bound the Sable sub-level render, tracking and
  block-entity ranges to the default 12-chunk view distance instead of 128 chunks / 2048
  blocks.
- **Recipe-fixes pack** (`overrides/openloader/minea-recipe-fixes/`, 102 files; 82 `pack.mcmeta`
  filter entries) — copied/adapted mod data (recipes, advancements, tags, Curios slots/tags,
  loot tables), including Bountiful Fares/IDA/advancement fixes, Create: Engineering Curios
  fixes, stray mod-data fixes, CBC Going Ballistic mapping corrections below, the 8 Dawn of Time
  templates below and four IDAS optional-compat data fixes. The merged `create:wrench_pickup`
  tag override moved to the KubeJS tag delta below on 2026-12-28; the `createdeco` placard
  recipe copy was deleted on 2026-12-29 after the pack moved to NeoForge 21.1.269 and Create Deco
  2.2.0 (which contains the fix); the Nomadic Tents (137 advancement files) and Spelunkery (111
  override-source copies) namespaces were removed on 2026-12-28. Removal filters hide the IDAS
  Ars Nouveau `archmages_tower` spawner and Ars-dependent loot tables plus Beyond Dimensions'
  `ars_source_pathway` loot table now that Ars Nouveau is removed. Source namespaces and their
  declared JAR licenses as recorded at snapshot: `create` ("Read attached LICENSE.md"),
  `delightfulcreators` (All Rights Reserved), `garnished` (MIT), `aether_ores` (Not specified),
  `create_compressed` (ARR), `create_continuum` (Not specified), `idas` (ARR), `netherexp`
  (CC BY-NC-ND 4.0), `cbc_at` (ARR), `cbc_going_ballistic` (ARR), `minecraft` (vanilla/other),
  `create_creative_assembly` (ARR), `createengenieering` (MIT), `dragonsteel` (ARR),
  `dungeons_arise` (ARR), `ambush` (Ambush License), `aerocables`/`bigtires`/`createtreadmill`
  (MIT), `bountifulfares` (ARR, modified), `cmpackagecouriers` (Lambda License), `curios`
  (LGPL-3.0-or-later), `dungeonsdelight` (AZURUNE License), `integrated_api` (ARR),
  `justenoughbreeding` (MIT), `moretraffic` (LGPL-2.1), `rocketnautics` (GPL v3), plus the
  separately detailed `dawnoftimebuilder` namespace. These files come from the pinned source
  JARs. Attribution and notice files (2026-12-21): `Garnished-MIT.txt` (© 2025 DakotaPride),
  `CreateTreadmill-MIT.txt` (© 2025 gly091020), `AeroCables-MIT.txt` (© 2026 tom5454),
  `BigTires-MIT.txt` (© 2026 Ughdhdh), `JustEnoughBreeding-MIT.txt` (© 2026 Christofmeg),
  `CreateEngineering-MIT.txt` (AGenius; MIT label only, no published license file),
  `AeroAdditions-MIT.txt` (SnackPirate; MIT label only, no project license file), `LGPL-2.1.txt`
  (MoreTraffic; author Tomi65107; JAR/repository LGPL-2.1 vs Modrinth GPL-2.0-only label
  recorded), `Curios-LICENSE.txt` (Copyright (C) 2018-2024 C4, LGPL-3.0-or-later),
  `Create-LICENSE.md` (code MIT, assets All Rights Reserved; Copyright The Create Team / The
  Creators of Create), `CC-BY-NC-SA-4.0.txt`, `CC-BY-NC-ND-4.0.txt` (Jaden's Nether Expansion;
  authors ThatJadenXgamer/ThatMaidenJaden and credited contributors), `CC-BY-NC-SA-3.0.txt`
  (Quark credit), `CC-BY-4.0.txt` + `Theurgy-MIT.txt` (Copyright 2022 klikli-dev). Create:
  Cosmonautics (`rocketnautics` GPL-3.0-or-later, authors webyep-art and M_W_K) and MoreTraffic
  attribution and source links sit beside the GPL/LGPL texts. All listed copied/adapted files
  are in the public pre-release with these attribution and notice files preserved.
- **Dawn of Time 1.6.8 recipe templates** — 8 files under
  `overrides/openloader/minea-recipe-fixes/data/dawnoftimebuilder/recipe/`: locally authored
  `oak_planks_plate`, `oak_planks_edge`, `oak_pergola`, `oak_lattice`, `oak_beam`, `oak_wall`,
  `oak_support_beam` and `oak_support_slab` shaped-crafting templates adapted from the pinned
  Dawn of Time 1.6.8 JAR's `waxed_oak_*` shapes with vanilla oak ingredients
  (`minecraft:oak_planks`, `minecraft:oak_slab`, `minecraft:stripped_oak_log`). Every Compat
  reads these `dawnoftimebuilder:recipe/oak_*.json` templates to generate recipe-swapped recipes
  for wood variants; this resolves the missing-template errors tracked in
  [EveryCompat issue #1288](https://github.com/MehVahdJukaar/WoodGood/issues/1288) (a
  collaborator recommends a datapack recipe for `oak_beam`). Pinned JAR metadata declares MIT;
  upstream
  [LICENSE.md at 9ce5ac0](https://github.com/Dawn-of-Time-Project/dawnoftime/blob/9ce5ac0920cf9b4eac7d7e683171c9e621f007a1/LICENSE.md)
  states MIT (© 2023 Pierre C), preserved as [Dawn-of-Time-MIT.txt](Dawn-of-Time-MIT.txt).
  Locally authored recipe data adapted from the pinned Dawn of Time JAR.
- **IDAS 1.14.0 optional-compat overrides** — 6 files under
  `overrides/openloader/minea-recipe-fixes/data/idas/`, copied from pinned
  `idas-1.14.0+1.21.1-neoforge.jar` (JAR metadata All Rights Reserved; Modrinth `Z8OZShAU`
  labels `LicenseRef-All-Rights-Reserved`). Five chest loot tables retain all original entries
  with a new top-level `neoforge:conditions` entry gating on `neoforge:mod_loaded` `iceandfire`;
  `integrated_structure_spawners/dread_citadel.json` is replaced with `{"mobs": []}`. Revisit
  the spawner replacement if Ice and Fire is added.
- **Geology fixes** (`overrides/openloader/minea-geology-fixes/`, 26 files) — 23 unchanged Create
  recipe JSON files under `data/create/recipe/` from Create 6.0.10 (Modrinth `UjX6dr61`) carry
  the MIT notice in embedded `CREATE-RECIPE-NOTICE.txt` (SHA-256 `ee4602d6…`);
  `data/create_geology/recipe/mixing/svack_ingot_alloying.json` is a locally modified copy
  correcting the result id from `create_geology:OFFsvackingot` to `create_geology:svackingot`,
  from a source JAR whose metadata says `Not specified`; `pack.mcmeta` is local.
- **Sable fixes** (`overrides/openloader/minea-sable-fixes/`, 1 file) — local `pack.mcmeta` only,
  filtering `sablephysicscompat`'s malformed `physics_block_properties/float.json` (trailing comma
  before `]`). The former `data/sable/tags/block/bouncy.json` tag override moved to the KubeJS
  tag delta below on 2026-12-28. Sable 2.0.7 by RyanHCode (credits Ocelot, Eriksonn, Cyvack,
  Bee, Kyan, Cake, Rhyguy1) declares PolyForm Shield License 1.0.0, preserved as
  [Sable-PolyForm-Shield-1.0.0.txt](Sable-PolyForm-Shield-1.0.0.txt). `sable-common.toml` is
  empty (default-only; no copied PolyForm config text). `sable-server.toml` is a two-key local
  override (`sub_level_substeps_per_tick = 1`, `sub_level_storage_pruning = true`; no copied
  upstream comments) set from the 2027-01-01 stable-world server A/B: halving physics substeps
  cut `Rapier3D#step` ~23-30%, `ServerSubLevelContainer#tick` ~17-24%, and 196-pig tick med/p95
  from 9.8/13.3 to 8.4/11.6 ms; idle median unchanged; accuracy tradeoff (Sable default is 2).
  `sub_level_storage_pruning = true` is enabled per owner decision 2027-01-01 after a
  counterbalanced F→T→T→F server test: pruning deleted 4 empty `.slvlr` files (16 KiB) at
  flush/stop with no tick/GC/IO difference; kept on for storage hygiene (prune only runs at
  flush/stop; 128-entry cache eviction not exercised by the 4-file rig).
- **KubeJS tag deltas** (`overrides/kubejs/server_scripts/mineaeronatics_tags.js`) — locally
  authored `ServerEvents.tags` add/remove script replacing `minea-tag-fixes`, the Tombstone tag
  pack, the Sable tag override and the `create:wrench_pickup` JSON override on 2026-12-28. The
  deltas reference only mod ids and tag ids (no upstream files or text copied):
  - `create_geology` 6.1.0 (`Not specified`): drop stale/typo ids from item/block/fluid tags
    (`titaniumongot` → `titaniumingot`, `heavymineralsdust` → `heavymineraldust`,
    `minecraft:schist` → `create_geology:schist`, remove unregistered `darkgneiss`,
    `deepgranite`, `deeplimestone`, `deepsandstone` from `c:genericstone`/`genericstoneitem` and
    `deepgranite` from `iron_host`, empty the item `nitrogengases` tag and declare
    `nitrogengases` on the fluid registry).
  - `valiant` 0.0.1 (ARR): replace stale `minecraft:undead` `valiant:spectralzombie` with
    `valiant:arcanezombie`.
  - `aero_additions` 1.2.8 (MIT): add `aero_additions:summoned_breeze` to
    `minecraft:deflects_projectiles` and empty the mis-nested damage_type tag it ships at
    `damage_type/entity_type/deflects_projectiles`.
  - `idas` 1.14.0 (ARR): drop the plain BYG/Biomes O' Plenty biome entries from four
    `has_structure/*` biome tags and re-add them as registry-resolved optional entries, and
    create the three alias tags (`bygredwood_biomes`, `bygmahogany_biomes`, `bopmahogany_biomes`)
    referenced by `lumber_camp_*` structures.
  - `create_delete_and_repeat` (ARR): remove the typo `create_delete_and_repeat:copper_coghweel`
    entry from `create:wrench_pickup` (the block is `copper_cogwheel`); all other
    `create:wrench_pickup` values come from the pinned mod tags.
  - `sable` 2.0.7 (PolyForm Shield): add the seven optional block ids
    (`galosphere:stranded_membrane_block`, `the_bumblezone:royal_jelly_block`,
    `netherexp:magma_cream_block`, `ironfurnaces:million_furnace`, `alexscaves:sundrop`,
    `moresnifferflowers:corrupted_sludge`, `enderscape:drift_jelly_block`) to `sable:bouncy`
    (Sable's own tag provides `minecraft:slime_block`).
  - `tombstone` 9.5.6 (ARR): add the nested `#minecraft:village` tag to
    `tombstone:vanilla_village` (populated by pinned Integrated Villages 1.4.0).

  An upstream re-check on 2026-12-28/29 found no fixing release: `create_geology` 6.1.0 (latest)
  still ships the same tags and recipe ids; `sable` 2.0.7+mc1.21.1 still ships the unmodified
  `bouncy` tag; `valiant` 0.0.1, `aero_additions` 1.2.8, `idas` 1.14.0 and `tombstone` 9.5.6 are
  the latest 1.21.1 NeoForge releases. On 2026-12-29 the pack updated to NeoForge 21.1.269 and
  the latest compatible mod releases (Create: Geology 6.1.0 and Sable 2.0.7 included); the
  deltas were re-verified against those jars and the server tag load. KubeJS
  2101.7.2-build.381 runs these deltas on datapack reload after mod tags load.
- **Create: Sound of Steam missing particle reference (no pack workaround)** — the texture alias
  pack `sound-of-steam-texture-alias` was deleted on 2026-12-28 (owner decision): its PNG sat at
  pack root and never resolved. Pinned `pipeorgans-0.9.2.2+1.21.1.jar` (Modrinth `yGttHo06`,
  latest 1.21.1 NeoForge release) references `pipeorgans:block/haunted_whistle_particle` from
  `assets/pipeorgans/models/block/haunted_whistle/item.json` while the texture ships only at
  `assets/pipeorgans/textures/block/particle/haunted_whistle_particle.png`; no newer release was
  available on 2026-12-28. Informational upstream model-reference bug; no copied assets remain.
- **AlmostUnified config** (`overrides/config/almostunified/unification/materials.json`) —
  generated-default AlmostUnified 1.21.1-1.5.1
  (`almostunified-neoforge-1.21.1-1.5.1.jar`, Modrinth version `SVYZZ9Ia`, 297,140 bytes, SHA-512
  `0ccbc2ccea982b2f50bdd0dda33f305b5587fb881a9497e0d2707bc47684656759519ea8b50d295c8c5002efdd897a79f11b4a415700df3dc8e70c9b9d1c5a38`,
  SHA-1 `1e0f808ab82cd4242aaf77f233adb30440faf2ec`) unification schema with
  `ignored_recipe_ids` populated with 16 Arcon recipe paths to work around AlmostUnified
  rewriting Arcon's custom `arcon:material` ingredient (`item` key removed) on unified inputs
  (recorded at 1.4.2; the 1.5.1 changelog did not address it and the schema and ignored ids
  were retained and boot-verified on 2026-12-29); every other key matches the generated
  default. JAR metadata declares All Rights Reserved; local configuration values only, no
  upstream comments or code copied.
- **KubeJS web server config** (`overrides/kubejs/config/web_server.json`) — local JSON using
  the KubeJS `WebServerProperties` schema (`enabled`, `port`, `public_address`, `auth`) from
  pinned `kubejs-neoforge-2101.7.2-build.381.jar` (metadata GNU LGPLv3; text
  [LGPL-3.0.txt](LGPL-3.0.txt)), with `enabled` set to `false` to disable KubeJS's local editor
  HTTP server. `auth` is deliberately pinned to an empty string: pinned
  `WebServerProperties.load()` generates a fresh random token and rewrites this file whenever
  `auth` is absent, while the empty token is inert and fail-closed under `enabled=false`; if the
  editor server is ever enabled, replace `auth` with a chosen token. No upstream comments or
  code copied; generated-default schema keys only.
- **Cosmonautics client config**
  (`side-overrides/client/config/rocketnautics-client.toml`) — generated-default client config
  from pinned `cosmonautics-26.12.310.jar` (`RocketConfig$Client` schema) with
  `hasShownWorldBorderWarning = true` so the one-time first-join world-border warning prompt is
  suppressed; all other values unchanged. Metadata declares GNU GPL v3 and the JAR embeds
  `META-INF/LICENSE.txt` and `META-INF/NOTICE.txt`.
- **Epic Fight client config** (`side-overrides/client/config/epicfight-client.toml`) —
  generated-default 95-line client config for pinned
  `epic-fight-21.18.0-mc1.21.1-neoforge.jar` (`ClientConfig` schema), with
  `[ingame] enable_cosmetics = false` to skip the offline `https://epic-fight.com` cosmetics
  request. Metadata declares Code GPL-3.0, Assets All Rights Reserved.
- **Dye Depot 2.1.3 pin** — `dye-depot-1.21.1-neoforge-2.1.3.jar` (Modrinth project `dl88rsIq`,
  version `CLaWmYU6`, 1,624,537 bytes, SHA-1 `30ba518ebe5bc7285ad269ca24d27b3f305bc357`, SHA-512
  `94e04613e5b46fd57cc977d2ed646a834d6f69b137ab5ea6ae301c1b55956f5c430d207ba11857fae32fda09e605eec477f32ad7b86759dbd64c6080f2b25c5f`)
  by authors Yapetto, Ninni and possible_triangle. Modrinth labels the project
  `LicenseRef-All-Rights-Reserved`; `META-INF/neoforge.mods.toml` declares `CC0-1.0` while the
  embedded `LICENSE_Dye Depot` states `The ARR License (ARR) Copyright (c) 2024 Ninni`; treated as
  All Rights Reserved (unmodified Modrinth reference, not rehosted). Added 2026-12-28 to restore
  Create: Connected's dye-depot catalyst blocks/loot tables natively. Dye Depot's `DyeColor`
  enum extension makes `Create Aeronautics: Dyeable Components` 1.0.4 throw a client-side NPE
  in `DyeableComponentsClient.onInit` (its colour map covers only the 16 vanilla colours;
  [Fusion-Flux/Aeronautics-Dyeable-Components#5](https://github.com/Fusion-Flux/Aeronautics-Dyeable-Components/issues/5)
  is open and 1.0.4 is the latest 1.21.1 release), so that addon was removed on 2026-12-28
  when Dye Depot was added.
- **Dye Depot colour-variant resource pack** (`side-overrides/client/config/openloader/packs/minea-dye-depot-assets/`) —
  owner decision 2026-12-31: keep Dye Depot 2.1.3 and patch the 224 missing colour-variant block
  assets for the 16 Dye Depot colours (`maroon`, `rose`, `coral`, `indigo`, `navy`, `slate`,
  `olive`, `amber`, `beige`, `teal`, `mint`, `aqua`, `verdant`, `forest`, `ginger`, `tan`).
  Generated from the pinned reference JARs (one-off generation before the LuaJIT tooling
  migration; generated output is tracked): blockstates,
  block models and item models are copied from each mod's vanilla-colour templates with the colour
  name substituted; PNG textures are tinted from the pinned white-colour templates with the
  `DDDyes` colour values; TFMG concrete textures are copied from Dye Depot's own
  `textures/block/<colour>_concrete.png`, and Create sail canvas textures are tinted from Create's
  `canvas_white.png`. 1,009 files (2.0 MB of content): 640 JSON, 336 PNG, 33 mcmeta. No upstream
  code is bundled. Source pinned mods and asset terms: Create: TFMG Community Edition 1.3.3a
  (`tfmg-1.21.1-1.3.3a-community.jar`, assets ARR), Create: Bits 'n' Bobs 2.3.5
  (`bits_n_bobs-2.3.5.jar`, MIT), Create Deco 2.2.0 (`createdeco-2.2.0.jar`, All Rights Reserved),
  Create Deep Seas 3.4.8 / `create_high_seas` (`create_submarine-3.4.8.jar`, All Rights
  Reserved), Aeronautics: Joy of Creation 1.2.1 (`joc-1.2.1.jar`, GPL-3.0), Create 6.0.10
  (`create-1.21.1-6.0.10.jar`, assets ARR; `canvas_white.png`) and Dye Depot 2.1.3
  (`dye-depot-1.21.1-neoforge-2.1.3.jar`, ARR per embedded license; colours and concrete
  textures). Generated under the owner's 2026-12-31 decision for Dye Depot compatibility;
  upstream asset terms remain and credits are recorded in
  [CREDITS-AND-TERMS.md](CREDITS-AND-TERMS.md). Recipes, loot tables and language entries are not
  generated by this pack.
- **Generated configuration and defaults** — 35 files under `overrides/config/` (19 top-level
  plus `adaptive_performance_tweaks/` 6, `sable_beyond/` 5, `servercore/` 2, `almostunified/` 1,
  `chunksmith/` 1, `spark/` 1) contain values and/or comments from pinned mod binaries; special
  cases Create: Connected and ServerCore are above. Generated-config minimisation (2026-12-21,
  owner-approved) checked every affected file against a fresh pinned-mod generated default and
  kept each non-default value identical while stripping copied comments/defaults:
  `aeronautics_military_structures-common.toml` now only `isAssembled = false` (ARR; was
  generated default with one changed value); `createnuclear-server.toml` now only `[rods]`
  `uranium_rod_lifetime_ticks = 5000`, `graphite_rod_lifetime_ticks = 5000` and `"Thorium rod lifetime (in ticks)" = 5000` (ARR); `thaumaturge-common.toml` now only `[world]`
  `energizedNodeVisPerPoint = 7.5` (ARR); `create_connected-common.toml` now only its 13
  `false` feature switches (AGPL, above); `defaultconfigs/create-server.toml` now only
  `[kinetics.contraptions] maxBlocksMoved = 1024` (Create; mod default 2048) and
  `defaultconfigs/create_submarine-server.toml` now only `[hullStrength] shapeMaxBlocks = 40000`
  (Create Deep Seas ARR; mod default 200000). `sablefloaters-common.toml` (ARR),
  `sable-common.toml` (PolyForm Shield) and `quark-common.toml` (Quark CC-BY-NC-SA-3.0)
  matched their pinned generated defaults byte-for-byte, so minimization reduced them to empty
  override files: no non-default values and no copied comments remain, and the mods regenerate
  their full defaults at runtime. `sable-server.toml` (PolyForm Shield) now carries only the
  two locally authored keys noted above (`sub_level_substeps_per_tick = 1`,
  `sub_level_storage_pruning = true`). `structurify.json` (Structurify 2.0.43) is
  the generated default with only the two local non-default `general` keys
  `enable_global_spacing_and_separation_modifier = true` and
  `global_spacing_and_separation_modifier = 2.0` (replaces the removed Sparse Structures
  config). The other generated configs (`adaptive_performance_tweaks/`, `sable_beyond/`,
  `servercore/`, `almostunified/`, `chunksmith/`, `spark/`, `mixinhelper.json`,
  `modernfix-mixins.properties`, `aeronautics-server.toml`, `simulated-server.toml`,
  `create_fantasizing-server.toml`, `createpropellers-server.toml`,
  `electroenergetics-server.toml`, `offroad-server.toml`, `yammo-common.toml`,
  `mineaero_core-common.toml`) retain their generated schema/values; their
  MIT/LGPL/GPL/Quark/Create notices and attributions are in
  [CREDITS-AND-TERMS.md](CREDITS-AND-TERMS.md) and the corresponding license files. The
  `mods_optimizer/mods-database-override.json` is now a tracked local override
  (`overrides/config/mods_optimizer/mods-database-override.json`; locally authored JSON with 11
  BOTH-side mod ids, no upstream text) so tracked overrides and build inputs stay in sync.
  `side-overrides/client/options.txt`, `config/immediatelyfast.json`,
  `config/epicfight-client.toml` and `config/rocketnautics-client.toml` are client-side
  references and are not part of a server install. `config/immediatelyfast.json` is the
  generated default with `experimental_screen_batching` set to `false` (local perf change
  2026-12-31: stable-world A/B true vs false showed no gain from the experimental batching,
  in-world 67.0 vs 70.0 FPS / p50 81.0 vs 90.0, GUI scene 13.5 vs 14.5 HUD FPS; kept jar's
  stable optimizations enabled, disabled only the experimental batching).

## Datapacks

- **Blooming Biosphere 1.1.6** — `overrides/config/openloader/packs/blooming-biosphere/` (405
  files) is the unmodified extraction of
  [Blooming Biosphere](https://modrinth.com/datapack/blooming-biosphere) version `7foC4pVm`
  (`blooming-biospshere-v1.1.6.zip`, 369,908 bytes, SHA-512
  `4d02228954e286b3b15524002cd2c0b21e4f71653eb1c75ae95834ee6663b0ab2d63e2454bdae616d1594f2be87a948c6b043e1c3e66798b3ad700e4a85d794f`)
  by limesplatus, licensed
  [CC-BY-NC-SA-4.0](https://modrinth.com/datapack/blooming-biosphere). Attribution: Blooming
  Biosphere 1.1.6 by limesplatus. Non-commercial use only; share-alike applies to adaptations
  and the datapack is not redistributed as an original work; license text
  [CC-BY-NC-SA-4.0.txt](CC-BY-NC-SA-4.0.txt) is packaged in `mineaeronatics-licenses/`. Files
  are preserved byte-identically (Git normalizes JSON line endings;
  `luajit tools/packtools.lua validate-pack` accepts LF/CRLF normalization). The local
  `zz-blooming-biosphere-lithosphere-compat` merge pack (locally authored `pack.mcmeta` plus a
  merged `data/minecraft/worldgen/noise_settings/overworld.json` that substituted Lithosphere
  1.9 ARR `noise`/`noise_router`/`spawn_target` values into BB's file) was removed on 2026-12-21;
  no copied Lithosphere data ships and its two `overrides.sha256` entries were dropped. It was
  not redesigned: removing the merge means Blooming Biosphere's unmodified overworld noise
  settings apply without the Lithosphere merge, so Lithosphere's terrain noise/spawn target no
  longer affects the overworld while Lithosphere 1.9 remains an unmodified platform reference
  (its All-Rights-Reserved JAR is not rehosted). Boot and worldgen verification are recorded in
  Git history; terrain gameplay outcomes remain a playtest item.

## Overrides added after 2026-12-18

- **Aeronautics Military Structures config** —
  `overrides/config/aeronautics_military_structures-common.toml` was the generated default config
  of pinned `aeronautics_military_structures-0.0.1.jar` (Modrinth `Mkrg6jtp` version `yXcBHFW9`,
  release 0.0.6, 112,974 bytes, SHA-512
  `54e60ed09ad89f55e260c12efe32099cbc8f38bcdd3c536de51b9cec250524f62fef22057d9760cb868693bd56bafebb76d0dd9e837549fb66327bb7ddf49ae3`;
  metadata All Rights Reserved; Modrinth `LicenseRef-All-Rights-Reserved`) with only
  `isAssembled` changed from default `true` to `false`. The mod's `StructureAssembler` otherwise
  converts the `wasteland_spawn:plane_northern_lights` structure and scattered modded worldgen
  ores into Sable sub-levels that stall Sable 2.0.6 Rapier physics on a fresh world. The cleanup
  minimized the file to the single local line `isAssembled = false`; copied comments and other
  default keys were removed.
- **Tombstone village tag** — the `tombstone:vanilla_village` tag fix moved from the removed
  `minea-tombstone-fixes` OpenLoader pack to the KubeJS tag delta on 2026-12-28; the KubeJS delta
  adds the nested `#minecraft:village` tag to pinned Tombstone 9.5.6's tag. `#minecraft:village`
  is populated by pinned `integrated_villages-1.4.0+1.21.1-neoforge.jar` (Modrinth `o1qh5qIF`,
  version `1UONxxCq`, 4,882,325 bytes, SHA-512
  `f58e5b86b12503b29aa24e2b75ba24fa00343ecbba116b9e2b19137b16d44969f9602c8ae97c3dc728c1b3fbd612f2db35d127fed7bd462f0c422385ca2fa50a`)
  with the pack's integrated village structures, which replace vanilla villages because
  Integrated Villages sets `Disable Vanilla Villages = true` in its generated config. Tombstone
  9.5.6 `ItemSearchable.inventoryTick` runs `WorldHelper.findNearestStructure` synchronously on
  the server thread for the Villager Gift (`tombstone:villager_gift`) and Seeker Rod
  (`tombstone:seeker_rod`); searching the disabled vanilla structures never succeeds and stalls
  the tick past the watchdog. Only the tag reference is added; no upstream code or text is
  bundled. Upstream Tombstone 9.5.6 is the latest 1.21.1 NeoForge release (2026-12-28 check).

- **TMRV / EXMI recipe-viewer workarounds** — `overrides/config/exmi/enable_config.json` is a
  minimal local EXMI switch using the pinned Extra Mod Integrations 1.0.3 `ExMIEnableConfig`
  schema (`enabledIntegrations` map, path `exmi/enable_config.json` under the game config
  directory; `ExMIEnableConfig.checkIntegration` in the JAR's embedded
  `extra-mod-integrations-core-neoforge-1.0.3+1.21.1.jar`, Modrinth `bpRHnWUb` version `bxgGyUjY`,
  316,330 bytes, SHA-512
  `9267359eefc56bdb1eca2992cba12363f54f974f27ca2031ecb0677ba4c3bcd1d563db94dd569bbdf085a8b890cd7aa681ae6f485859051565b6a2cf50adc4c8`;
  metadata MIT). It sets `enabledIntegrations.farmersdelight = false`, the supported
  per-integration switch documented in
  [Kneelawk/extra-mod-integrations#71](https://github.com/Kneelawk/extra-mod-integrations/issues/71),
  because Farmer's Delight 1.3.4 now ships its own native EMI plugin and EXMI's embedded
  `extra-mod-integrations-farmers-delight` plugin registers the same
  `farmersdelight:cooking`/`cutting`/`decomposition` categories (duplicate EMI categories and
  recipes). No upstream text is copied; local configuration value only. Known trade-off: the 13
  `jei.farmersdelight.info.*` info pages contributed by that EXMI integration are dropped.
  `overrides/config/tmrv_plugins.json5` is the generated default plugin config of pinned
  TooManyRecipeViewers 0.9.4 (`toomanyrecipeviewers-0.9.4-mc.21.1.jar`, CurseForge file 9600357,
  1,843,232 bytes, SHA-512
  `09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`;
  metadata OSL-3.0; path `config/tmrv_plugins.json5` from
  `TooManyRecipeViewersMod.PLUGIN_CONFIG_FILE`) with one added `pluginPhaseOverrides` entry:
  `"thaumaturge:jei_plugin": {"onRuntimeAvailable": "SKIP"}`. Keys, values and layout were
  produced by the pinned JAR's own `TMRVPluginConfig.write` (`Zson`) serializer and re-read by
  its parser; the serializer's `//` comment lines are omitted so the file is also valid plain
  JSON, and only the listed override differs from the generated default. It silences the
  Thaumaturge 1.1.0 `ThaumaturgeJEIPlugin.onRuntimeAvailable` -> `AspectJeiSync` mixin
  `IllegalClassLoadError`. Known trade-off: `AspectJeiSync.onRuntimeAvailable` no longer runs at
  runtime, so aspect-composition knowledge gating and stack page refresh are skipped. The
  Modrinth-target projection ships a channel variant
  (`modrinth-overrides/config/tmrv_plugins.json5`) with an empty `pluginPhaseOverrides` object
  (generated-default layout) because Thaumaturge is split out there; the full pack keeps the
  override above.

## CBC Going Ballistic and GeckoLib animation overrides (2026-12-20)

- **CBC Going Ballistic 0.3.4 data corrections (3 files under
  `overrides/openloader/minea-recipe-fixes/data/cbc_going_ballistic/cbc_going_ballistic/`):**
  modified copies of `item_projectiles/createbigcannons.json` (1,164 bytes, SHA-256
  `177266fa8fb3f1c17c2ab668594c7185ba78308bf23c05f93a7292198cff4dc5`),
  `item_projectiles/cbc_at.json` (3,018 bytes, SHA-256
  `dfb6100b832a41c2b922ef451ba4884ec24e84509cb7db2c959f33a64b0a8f48`) and
  `propellant_items/createbigcannons.json` (1,418 bytes, SHA-256
  `7a541dd841ae618609219cd96de95eef59a2a42e01eeddd6af2415486769fbee`) from pinned
  `cbc_going_ballistic-0.3.4.jar` (Modrinth project `xxaCKdq3`, version `2UBNqCiE`, 215,248
  bytes, SHA-256 `a1021fea8e742b073d96489c4db62de9a98e5fc0f6c0889a01b4cdb3b66ce1d9`, SHA-512
  `80db56797aa55c5e3b05859eaad3b6a38f72b51ac9860b45b589fed70e81b51b2d7fc051932d1a0d51773cf05ebcac668b973ee296017bbcdd2ba0a44c23827b`;
  JAR metadata license `All Rights Reserved`; no license file). Changes relative to the JAR (all
  other values match): the two `createbigcannons:autocannon_cartridge{...}` selector keys in
  `item_projectiles/createbigcannons.json` and the same two keys in
  `propellant_items/createbigcannons.json` regain the missing `}` before `]` so Going Ballistic's
  `ItemStackSelector`/`TagParser` accepts them (previously 4 parse ERROR lines per reload);
  `createbigcannons:grapeshot` becomes the registered `createbigcannons:bag_of_grapeshot` item
  id; and the four `cbc_at:autocannon_cartridge{...}` keys become
  `createbigcannons:autocannon_cartridge{...}` because CBC Advanced Technology 0.1.4c registers
  no `cbc_at:autocannon_cartridge` (only `cbc_at:heavy_autocannon_cartridge` and the round
  items). `pack.mcmeta` adds two filter entries (102 → 104) blocking the absent optional
  `cbc_enhanced_shells` `item_projectiles` (89 mappings) and `propellant_items` (5 entries)
  files; remove the filters and revisit mappings if `cbc_enhanced_shells` is added. Modified
  copies of the pinned JAR files; no upstream code bundled.
- **GeckoLib animation resource pack
  (`overrides/config/openloader/packs/minea-geckolib-animation-fixes/`, 8 files):** `pack.mcmeta`
  (local, pack_format 34, SHA-256
  `ad5c03baba4af82901ad6fe3e22186ed14226c1d44d717b4a7533c705b7edbf3`) plus seven modified client
  animation JSON files that replace invalid values rejected by GeckoLib 4.9.6 at resource reload
  (8 `Unable to parse animation` errors in the 2026-12-20 client log). All other bytes match the
  pinned source JARs:
  - Born in Chaos 1.7.6 (`born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, Modrinth project `1kcHy4de`,
    version `ttcWWp3r`, 11,842,184 bytes, SHA-256
    `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, SHA-512
    `69310fffb1d60f27c75ece2bf2f6feb06f9b364cd772917544fad06cacf24b195f838c6fc3807ca8d5ae84675fb08db59179ced4d18de71b9b7d8ddabe4b0fe7`;
    JAR metadata `All Rights Reserved`; no license file):
    `assets/born_in_chaos_v1/animations/{babyskeleton,babyskeletondeamon,boneimp,scarletpersecutor}.animation.json`
    replace the invalid string vector value `"-"` with `0` in the named keyframes (`idle` tail
    rotation in the first three; `attack` right/left arm rotation in `scarletpersecutor`).
    SHA-256: babyskeleton/boneimp
    `fc358af3b94e8f4e9a5c7960fdf526a305b1d505e32f54e53cb87574046e58ee`, babyskeletondeamon
    `a65f074ed17eb55838657cb1f3b65a1a81746435ff662699f100c939ae4bdbda`, scarletpersecutor
    `b1dc3ff160e82244886e8fbf8d7fb3f7e25f18b9e23b48e466dae576cea84bcd`. Modified ARR asset
    copy.
  - Mowzie's Mobs 1.8.2 (`mowziesmobs-1.21.1-1.8.2.jar`, Modrinth project `BFbX9xcm`, version
    `xgAXTl17`, 36,042,925 bytes, SHA-256
    `b8e7e39fb6430326de7fbb193db56588ee8bd04d0054527924fe588f37131e4f`, SHA-512
    `ab10d2f759df613d5094bac26c5a8bbe144786699018f7e4ae027fc4a86632aa7f96206f2c8be9970338eadef42539614a19b41d0d70b6216c3ed1c4c4421f0a`;
    JAR metadata `custom`/`LicenseRef-Mowzies-Mobs-License`; no license file):
    `assets/mowziesmobs/animations/elokosa.animation.json` (1,305,350 bytes, SHA-256
    `ef9cfcd6f5c414f227ee45868a183b4aaba8334e2cced655496bcb5c2fb30854`) replaces the three
    `NaN` tokens in the `attack_single` tuft rotation expressions with `0`;
    `assets/mowziesmobs/animations/umvuthi.animation.json` (183,336 bytes, SHA-256
    `dd065a60e9934eac4991eb352937298feea4a161508ec694a8b7c95ca8eb234d`) replaces the four `NaN`
    tokens in the `supernova` ring rotation expressions with `0`. Modified custom-licensed asset
    copy.
  - Theurgy 1.80.1 (`theurgy-1.21.1-neoforge-1.80.1.jar`, Modrinth project `uOVMgoil`, version
    `mb96yKO6`, 5,326,179 bytes, SHA-256
    `961f7d8ff01c53f8e5d5df3d2c63c694030ac0d73b81b08fef1d7ac8e4e65863`, SHA-512
    `b0cfcc1cc563864c024ad5b407e239975cfae92214ce9932fe3768d4c39b7ac11688e7d6ac49ce996410b0df744ea8b65ffe83b35360699524ff7d420a3aa995`;
    JAR metadata `MIT AND CC-BY-4.0`, credits link
    `https://github.com/klikli-dev/theurgy#licensing`):
    `assets/theurgy/animations/calcination_oven.animation.json` (16,372 bytes, SHA-256
    `636af3db31675351082eaa521b3e8bf0d62e56d39cd75fbbc59ad963a3501bd7`) replaces the 12
    `["easeInOutQuint", "easeInOutQuint", "easeInOutQuint"]` position/rotation vectors in
    `animation.calcination_oven.start` and `animation.calcination_oven.stop` with `[0, 0, 0]`,
    leaving the valid `easing` fields and all other animations unchanged. Attribution and
    license terms for this MIT/CC-BY-4.0 asset are preserved in `licenses/` and
    CREDITS-AND-TERMS.md.

## External download pins: Modrinth-first host replacements (2026-12-21)

Modrinth `.mrpack` upload validation only allows `cdn.modrinth.com`, `github.com`,
`raw.githubusercontent.com` and `gitlab.com` download hosts (3xx redirects are followed; URIs
must not contain unencoded spaces or other illegal RFC 3986 characters). The eight external
pins below were moved from `edge.forgecdn.net` to an official allowed-host copy of the **same
bytes**: `path`, `side`, `fileSize`, SHA-1 and SHA-512 in
[pakku/full-source/export-pins.json](../pakku/full-source/export-pins.json) are unchanged. Each
replacement URL was downloaded and hash-verified; GitHub release asset URLs 302-redirect to
GitHub's release-asset CDN (observed `release-assets.githubusercontent.com`) and the three
MrCrayfish release assets carry a `-signed` filename while the mrpack destination `path` keeps
its prior filename.

- `mods/KineticGrip-1.21.1-1.0.5.jar` — 249,838 bytes, SHA-512 `2a7b40f9…2ea5d8bd6f`; official
  Modrinth file (project `6u6JD0DQ`, version `8cMJMOuM`, version 1.0.5):
  `https://cdn.modrinth.com/data/6u6JD0DQ/versions/8cMJMOuM/KineticGrip-1.21.1-1.0.5.jar` (was
  `https://edge.forgecdn.net/files/8265/245/KineticGrip-1.21.1-1.0.5.jar`).
- `mods/ballastmod-0.1.1.jar` — 30,381 bytes, SHA-512 `9b1aede6…3bf18acb`; official Modrinth
  file (project `5ypXYrfG`, version `XzlV3NlT`, version 0.1.1):
  `https://cdn.modrinth.com/data/5ypXYrfG/versions/XzlV3NlT/ballastmod-0.1.1.jar` (was
  `https://edge.forgecdn.net/files/8870/309/ballastmod-0.1.1.jar`).
- `mods/ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar` — 223,299 bytes, SHA-512
  `3f88a8f1…887407cd`; official Modrinth file (project `5IIKsxiL`, version `KM1ZKFXI`, version
  4.07-1.21.1):
  `https://cdn.modrinth.com/data/5IIKsxiL/versions/KM1ZKFXI/ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar`
  (was
  `https://edge.forgecdn.net/files/10188/149/ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar`).
- `mods/createoxidized-neoforge-1.21.1-1.0.0.jar` — 819,014 bytes, SHA-512
  `d3f01a3b…51d8ddc3`; official Modrinth file (project `UPyGFGkG`, version `DwIGzdFq`, version
  1.0.0):
  `https://cdn.modrinth.com/data/UPyGFGkG/versions/DwIGzdFq/createoxidized-neoforge-1.21.1-1.0.0.jar`
  (was `https://edge.forgecdn.net/files/9682/933/createoxidized-neoforge-1.21.1-1.0.0.jar`).
- `mods/configured-neoforge-1.21.1-2.6.3.jar` — 428,793 bytes, SHA-512 `1e5037fc…8dea203`;
  official MrCrayfish/Configured GitHub release asset (tag `v1.21.1-2.6.3`, asset
  `configured-neoforge-1.21.1-2.6.3-signed.jar`):
  `https://github.com/MrCrayfish/Configured/releases/download/v1.21.1-2.6.3/configured-neoforge-1.21.1-2.6.3-signed.jar`
  (was `https://edge.forgecdn.net/files/7276/577/configured-neoforge-1.21.1-2.6.3.jar`).
- `mods/framework-neoforge-1.21.1-0.13.20.jar` — 462,403 bytes, SHA-512
  `0ecfd93f…686e41c`; official MrCrayfish/Framework GitHub release asset (tag
  `v1.21.1-0.13.20`, asset `framework-neoforge-1.21.1-0.13.20-signed.jar`):
  `https://github.com/MrCrayfish/Framework/releases/download/v1.21.1-0.13.20/framework-neoforge-1.21.1-0.13.20-signed.jar`
  (updated from 0.13.11; the earlier pin was
  `https://edge.forgecdn.net/files/7530/361/framework-neoforge-1.21.1-0.13.11.jar`).
- `mods/cosmeticarmorreworked-1.21.1-v1-neoforge.jar` — 92,722 bytes, SHA-512
  `0bfae464…8e9a4b8b318`; official zlainsama/CosmeticArmorReworked GitHub release asset (tag
  `1.21.1-v1-neoforge`):
  `https://github.com/zlainsama/CosmeticArmorReworked/releases/download/1.21.1-v1-neoforge/cosmeticarmorreworked-1.21.1-v1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/5610/814/cosmeticarmorreworked-1.21.1-v1-neoforge.jar`).
- `mods/goblintraders-neoforge-1.21.1-1.11.2.jar` — 462,245 bytes, SHA-512
  `020a4c81…5ac27d83`; official MrCrayfish/GoblinTraders GitHub release asset (tag
  `v1.21.1-1.11.2`, asset `goblintraders-neoforge-1.21.1-1.11.2-signed.jar`):
  `https://github.com/MrCrayfish/GoblinTraders/releases/download/v1.21.1-1.11.2/goblintraders-neoforge-1.21.1-1.11.2-signed.jar`
  (was `https://edge.forgecdn.net/files/6427/515/goblintraders-neoforge-1.21.1-1.11.2.jar`).

Remaining `edge.forgecdn.net` external pins after this change: see the follow-up sections below
(28 permitted-license pins moved to the owner-authorized public mirror release, two official
GitHub release pins accepted, TMRV 0.9.4 moved to its mirror; 16
All-Rights-Reserved/restricted/unknown-terms pins stay unchanged on `edge.forgecdn.net` and are
in the 21-pin `modrinth_split` list together with 5 dependent add-ons, see the 2026-12-22
split-closure section below).

## External download pins: TMRV 0.9.4 allowed-host mirror (2026-12-21)

Owner decision 2026-12-21 authorized a public GitHub mirror release of the unmodified
TooManyRecipeViewers Updated 0.9.4 JAR. It is published at
`https://github.com/Hellfrosted/tmrv-0.9.4-mirror/releases/tag/tmrv-0.9.4` (repo
`Hellfrosted/tmrv-0.9.4-mirror`, PUBLIC), tag `tmrv-0.9.4`. The pin in
[pakku/full-source/export-pins.json](../pakku/full-source/export-pins.json) now uses
`https://github.com/Hellfrosted/tmrv-0.9.4-mirror/releases/download/tmrv-0.9.4/toomanyrecipeviewers-0.9.4-mc.21.1.jar`;
`path`, `side`, `fileSize` (1,843,232), SHA-1 `b0f5b0a8defeb63528f048c9071d1e8e628acdc0` and
SHA-512 `09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`
are unchanged. The public URL was downloaded without credentials and hash-verified (SHA-256
`3f21c92821e80c4a27ede1d33dba8d655b240cf7d981448a7c2d8173b61f2e02`, byte-identical to
CurseForge file 9600357).

Release assets and OSL-3.0 notice/source compliance (also copied into the repo `main` branch):
unmodified JAR; `toomanyrecipeviewers-0.9.4+mc.21.1-sources.tar.gz` (`git archive` of tag
`release/0.9.4` = commit `9b5610c960d47fb465cc26c158553e1c99da8821`, SHA-256
`20958bb085083a5e61d56589fd47c6569ba90a1a1a601fc3663d72c255b2df03`);
`TMRV-0.9.4-OSL-3.0-NOTICE.md` (written source offer + component notices: JEI 19.70.0.469 MIT,
EMI 1.1.24+1.21.1 MIT, LibNolij 0.6.0-dev.2 OSL-3.0, ZSON 0.6.0-dev.4 OSL-3.0, MezzConfig 0.5.12
MIT); `LICENSE-TMRV-OSL-3.0.txt`; `SHA256SUMS`; `SHA512SUMS`; `RELEASE-BODY.md` (repo README).
The fork is not made or endorsed by the original authors and this mirror is not affiliated with
either. Asset hashes: NOTICE SHA-256
`599aac2e5c6e546df9cd3fe1c84554ef5538c409b137d259b969ad4121e6a5f7`; OSL-3.0 text SHA-256
`be4741d827008446e5e8bf9ee42f9e57b57245b6aed260fbdaf00ffebe958fb7`; source archive SHA-512
`6111eaf5403332f62cf9fce6660bb099bf85d56abbc97bb0263f47a4c9d3facda454c916306c75343687596cdef220ec36bbd7cdd6a9dba617a44afab37611db`.

## External download pins: permitted-license CurseForge mirror (2026-12-21)

Owner decision 2026-12-21: mirror the permissive-license CurseForge CDN pins to a public
allowed-host mirror with exact bytes and notice/source compliance; split All-Rights-Reserved or
unknown-terms pins out of the Modrinth-target pack (no publisher contact). Published releases
(repo `Hellfrosted/mineaeronatics-pin-mirror`, PUBLIC):
`https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/tag/pins-2026-12-21` with
`README.md`, `NOTICES.md`, `SOURCE-OFFER.md`, `SHA256SUMS`, `SHA512SUMS`, the standard license
texts and every embedded license/notice file listed below, and update release
`https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/tag/pins-2026-12-30` for the
six updated pins marked `pins-2026-12-30` below (the earlier release is preserved unchanged).
Each mirrored URL was downloaded without credentials and verified for size, SHA-1, SHA-512 and
SHA-256 against the CurseForge file; no byte changed, and `path`, `side`, `fileSize`, SHA-1 and
SHA-512 in `export-pins.json` match the mirrored JAR. The pinned mirror URLs are recorded in
`pakku/full-source/export-pins.json`.

- `mods/aerowarptics-1.4.0.jar` — 3,941,786 bytes, SHA-512 `cb21c517…f599bd99db3d`; license
  CC-BY-NC-SA-4.0; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/aerowarptics-1.4.0.jar`
  (was `https://edge.forgecdn.net/files/9953/657/aerowarptics-1.4.0.jar`); source/upstream
  https://github.com/ICEconchy/Aerowarptics.
- `mods/alltheleaks-2.0.0-1.21.1-neoforge.jar` — 757,150 bytes, SHA-512 `e8c6def2…7bf4ce8ed616`; license MIT; mirrored in update release `pins-2026-12-30` at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-30/alltheleaks-2.0.0-1.21.1-neoforge.jar`
  (updated from `mods/alltheleaks-1.1.16-1.21.1-neoforge.jar`; original CurseForge file
  `https://edge.forgecdn.net/files/9498/307/alltheleaks-1.1.16-1.21.1-neoforge.jar`);
  source/upstream https://github.com/pietro-lopes/AllTheLeaks; nested HeapLeaks 1.4.1
  (`META-INF/jarjar/dev.uncandango.heapleaks.heapleaks-1.4.1.jar`, same MIT project, no
  separate license file) and MixinSquared 0.3.9
  (`META-INF/jarjar/mixinsquared-neoforge-0.3.9.jar`) — MIT, Copyright (c) 2023-present
  Bawnorton and 2022-present LlamaLad7.
- `mods/boids-1.21.1-NeoForge-2.0.1.jar` — 72,170 bytes, SHA-512 `33f9a103…a16b01dc667d`;
  license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/boids-1.21.1-NeoForge-2.0.1.jar`
  (was `https://edge.forgecdn.net/files/10419/380/boids-1.21.1-NeoForge-2.0.1.jar`);
  upstream https://www.curseforge.com/projects/10419380.
- `mods/cgs-aeronautics-compat-1.1.0.jar` — 57,555 bytes, SHA-512 `665579da…3b14be3580dc`;
  license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/cgs-aeronautics-compat-1.1.0.jar`
  (was `https://edge.forgecdn.net/files/9410/969/cgs-aeronautics-compat-1.1.0.jar`); upstream
  https://www.curseforge.com/minecraft/mc-mods/create-gunsmithing-aeronautics-combat; Sable
  Companion Common 1.21.1-1.6.0
  (`META-INF/jarjar/sable-companion-common-1.21.1-1.6.0.jar`) — MIT, Copyright (c) 2026
  RyanHCode.
- `mods/cosmonautics-asteroid-config-1.2.1.jar` — 37,402 bytes, SHA-512
  `99750e24…890cd16db926`; license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/cosmonautics-asteroid-config-1.2.1.jar`
  (was `https://edge.forgecdn.net/files/10248/556/cosmonautics-asteroid-config-1.2.1.jar`);
  upstream https://www.curseforge.com/projects/10248556.
- `mods/create-easy-schematics-1.0.0.jar` — 616,533 bytes, SHA-512 `a0b00ff4…81b7395d5c0f`;
  license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/create-easy-schematics-1.0.0.jar`
  (was `https://edge.forgecdn.net/files/10139/823/create-easy-schematics-1.0.0.jar`); upstream
  https://www.curseforge.com/minecraft/mc-mods/create-easy-schematics; Apache Commons Imaging
  1.0.0-alpha5/3.12.0 imageio modules (unmodified nested JARs
  `META-INF/jarjar/common-image-3.12.0.jar`, `common-io`, `common-lang`, `imageio-core`,
  `imageio-metadata`, `imageio-webp`) — Apache-2.0.
- `mods/create-odometer-neoforge-1.21.1-1.3.0.jar` — 156,799 bytes, SHA-512 `4aac1b97…e895e492b88f`; license MIT; mirrored in update release
  `pins-2026-12-30` at `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-30/create-odometer-neoforge-1.21.1-1.3.0.jar`
  (updated from `mods/create-odometer-neoforge-1.21.1-1.2.0.jar`; original CurseForge file
  `https://edge.forgecdn.net/files/9140/856/create-odometer-neoforge-1.21.1-1.2.0.jar`);
  source/upstream https://github.com/diggydwarff/create-odometer; embedded license file
  attached as `create-odometer-neoforge-1.21.1-1.3.0-LICENSE.txt`.
- `mods/create_more_envelopes-6.0.0-neoforge-1.21.1.jar` — 301,618 bytes, SHA-512 `379b7d12…785c38f01c1a`; license MIT License; mirrored in update release
  `pins-2026-12-30` at `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-30/create_more_envelopes-6.0.0-neoforge-1.21.1.jar`
  (updated from `mods/create_more_envelopes-10.0.0-neoforge-1.21.1.jar`; original CurseForge file
  `https://edge.forgecdn.net/files/9208/985/create_more_envelopes-10.0.0-neoforge-1.21.1.jar`);
  file name is 6.0.0 while `mods.toml` declares version 10.0.0 (the earlier file named 10.0.0
  declared 9.0.0); upstream
  https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-more-envelopes.
- `mods/Create_Step_Up-1.21.1-0.4.0.jar` — 1,966,451 bytes, SHA-512 `a5fd6ba5…850863bb24b5`; license MIT; mirrored in update release
  `pins-2026-12-30` at `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-30/Create_Step_Up-1.21.1-0.4.0.jar`
  (updated from `mods/Create_Step_Up-1.21.1-0.3.4.jar`; original CurseForge file
  `https://edge.forgecdn.net/files/10115/132/Create_Step_Up-1.21.1-0.3.4.jar`); upstream
  https://www.curseforge.com/minecraft/mc-mods/create-step-up; embedded license file attached as
  `Create_Step_Up-1.21.1-0.4.0-LICENSE.txt`.
- `mods/createlightworks-neoforge-1.21.1-1.3.1.jar` — 784,276 bytes, SHA-512 `cdeba159…0e0a0dbcbd40`; license PolyForm-Shield-1.0.0 (+ Required
  Notice; additional permission 1 allows unmodified distribution in modpacks); mirrored in
  update release `pins-2026-12-30` at `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-30/createlightworks-neoforge-1.21.1-1.3.1.jar`
  (updated from `mods/createlightworks-neoforge-1.21.1-1.3.0.jar`; original CurseForge file
  `https://edge.forgecdn.net/files/10255/271/createlightworks-neoforge-1.21.1-1.3.0.jar`);
  source/upstream https://github.com/Goldsk1n/CreateLightworks; embedded license file attached
  as `createlightworks-neoforge-1.21.1-1.3.1-LICENSE_lightworks.txt` (identical text to 1.3.0);
  Sable Companion Common 1.21.1-1.4.2
  (`META-INF/jarjar/sable-companion-common-1.21.1-1.4.2.jar`) — Sable PolyForm Shield 1.0.0
  (Copyright RyanHCode; see Sable-PolyForm-Shield-1.0.0.txt).
- `mods/createpropellers-0.4.0.jar` — 620,382 bytes, SHA-512 `c4960c51…426430408a8c`; license
  MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/createpropellers-0.4.0.jar`
  (was `https://edge.forgecdn.net/files/9312/964/createpropellers-0.4.0.jar`); upstream
  https://www.curseforge.com/minecraft/mc-mods/create-propeller.
- `mods/Delightful-Backport-1.0-1.21.1-neoforge.jar` — 28,449 bytes, SHA-512
  `6b172a56…46278d8ebfbc`; license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/Delightful-Backport-1.0-1.21.1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/8392/795/Delightful-Backport-1.0-1.21.1-neoforge.jar`);
  upstream
  https://www.curseforge.com/minecraft/mc-mods/vanillabackport-x-farmers-delight-compat.
- `mods/expandability-12.0.0.jar` — 44,765 bytes, SHA-512 `f6a13c85…56a7ee1a806b`; license MIT;
  mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/expandability-12.0.0.jar`
  (was `https://edge.forgecdn.net/files/5428/824/expandability-12.0.0.jar`); source/upstream
  https://github.com/florensie/ExpandAbility.
- `mods/kubejstweaks-1.0.7.jar` — 421,343 bytes, SHA-512 `731b649d…8948de9964a8`; license MIT;
  mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/kubejstweaks-1.0.7.jar`
  (was `https://edge.forgecdn.net/files/9360/127/kubejstweaks-1.0.7.jar`); source/upstream
  https://github.com/pietro-lopes/KubeJSTweaks; MixinSquared 0.3.3
  (`META-INF/jarjar/mixinsquared-neoforge-0.3.3.jar`) — MIT, Copyright (c) 2023-present Bawnorton
  and 2022-present LlamaLad7.
- `mods/maps3d_1.2.5-1.21.1-neoforge.jar` — 198,869 bytes, SHA-512 `e962ad24…658054de96ac`;
  license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/maps3d_1.2.5-1.21.1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/10086/89/maps3d_1.2.5-1.21.1-neoforge.jar`); upstream
  https://www.curseforge.com/projects/1008689; embedded license file attached as
  `maps3d_1.2.5-1.21.1-neoforge-LICENSE_3d-maps.txt`.
- `mods/MecanumWheels-1.21.1-1.0.2.jar` — 3,191,896 bytes, SHA-512 `9231c973…198f8e494e20`;
  license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/MecanumWheels-1.21.1-1.0.2.jar`
  (was `https://edge.forgecdn.net/files/9373/137/MecanumWheels-1.21.1-1.0.2.jar`); upstream
  https://www.curseforge.com/minecraft/mc-mods/aeronautics-mecanumwheels.
- `mods/observerlib-1.10.3.jar` — 114,651 bytes, SHA-512 `64c4f94f…f5c52dafcd34`; license
  LGPL-3.0; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/observerlib-1.10.3.jar`
  (was `https://edge.forgecdn.net/files/8726/128/observerlib-1.10.3.jar`); source/upstream
  https://github.com/HellFirePvP/ObserverLib.
- `mods/overloadedarmorbar-neoforge-1.21-2.jar` — 22,307 bytes, SHA-512
  `c68b66a2…81d75e0a8f57`; license CC0-1.0; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/overloadedarmorbar-neoforge-1.21-2.jar`
  (was `https://edge.forgecdn.net/files/5537/850/overloadedarmorbar-neoforge-1.21-2.jar`);
  source/upstream https://github.com/Tfarcenim/OverloadedArmorBar; embedded license file
  attached as `overloadedarmorbar-neoforge-1.21-2-LICENSE_OverloadedArmorBar.txt`.
- `mods/ruminate-0.7.1.jar` — 138,355 bytes, SHA-512 `d656b959…61559b496943`; license
  GPL-3.0-only; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/ruminate-0.7.1.jar`
  (was `https://edge.forgecdn.net/files/10248/201/ruminate-0.7.1.jar`); source/upstream
  https://github.com/multyfora/ruminate-1.21.1; embedded license file attached as
  `ruminate-0.7.1-LICENSE.txt`.
- `mods/shtreimel-neoforge-1.21.1-0.7.0.jar` — 494,360 bytes, SHA-512
  `8707a536…81d1567eb71d`; license MIT; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/shtreimel-neoforge-1.21.1-0.7.0.jar`
  (was `https://edge.forgecdn.net/files/9350/960/shtreimel-neoforge-1.21.1-0.7.0.jar`); upstream
  https://www.curseforge.com/minecraft/mc-mods/shtreimel-sable-server-utility.
- `mods/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.3.jar` — 25,898,602 bytes, SHA-512 `e6350e48…b09e6a078cb7`; license MIT License; mirrored in update
  release `pins-2026-12-30` at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-30/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.3.jar`
  (updated from `mods/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.1.jar`; original CurseForge file
  `https://edge.forgecdn.net/files/10218/974/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.1.jar`);
  source/upstream https://github.com/MacatMovie/SkyLands-Reimagined.
- `mods/solcarrot-1.21.1-1.16.6.jar` — 105,355 bytes, SHA-512 `41a98cbc…62f41f7289b3`;
  license LGPL-2.1; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/solcarrot-1.21.1-1.16.6.jar`
  (was `https://edge.forgecdn.net/files/7374/98/solcarrot-1.21.1-1.16.6.jar`); source/upstream
  https://github.com/Cazsius/Spice-of-Life-Carrot-Edition.
- `mods/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar` — 527,044 bytes, SHA-512
  `da21cc4f…0fbfacbd62d9`; license Apache-2.0; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar`
  (was
  `https://edge.forgecdn.net/files/10342/544/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar`);
  upstream https://www.curseforge.com/minecraft/mc-mods/thaumaturge-optimization; embedded
  license file attached as
  `ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1-LICENSE.txt`.
- `mods/yammo-1.0.6.jar` — 44,539 bytes, SHA-512 `91ecb8f7…37f81918f0b3`; license LGPL-3.0;
  mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/yammo-1.0.6.jar`
  (was `https://edge.forgecdn.net/files/7372/662/yammo-1.0.6.jar`); source/upstream
  https://github.com/Judiraal/yamo.

Nested third-party components inside these unmodified JARs and their notices: MixinSquared 0.3.3
(MIT; KubeJS Tweaks) and 0.3.9 (MIT; AllTheLeaks, Copyright (c) 2023-present Bawnorton and
2022-present LlamaLad7); HeapLeaks 1.4.1 (author's embedded helper library in AllTheLeaks, same
MIT project, no separate license file); Sable Companion Common 1.21.1-1.6.0 (MIT; Create:
Gunsmithing Aeronautics Combat) and 1.21.1-1.4.2 (Sable PolyForm Shield 1.0.0; Create: Lightworks,
Required Notice `Copyright (c) 2026 GoldskinMC`); Apache Commons Imaging 3.12.0 modules
(Apache-2.0; Create: Easy Schematics). Copyleft written source offers (Ruminate GPL-3.0-only,
Spice of Life LGPL-2.1, ObserverLib LGPL-3.0, YAMO LGPL-3.0) are recorded per item in the
`pins-2026-12-21` release `SOURCE-OFFER.md` and point at the public upstream repositories. The
`pins-2026-12-30` release contains no copyleft binaries. Create: Lightworks 1.3.1 is PolyForm
Shield 1.0.0 with the upstream Required Notice and Additional Permission 1 (unmodified
distribution inside public/private modpacks and on servers); it is mirrored unchanged with the
notice and full license text. AeroWarptics 1.4.0 is CC-BY-NC-SA-4.0 (attribution, non-commercial,
share-alike on adaptations).

### Official GitHub release pins accepted (2026-12-21)

- `mods/reggadium-neoforge-1.21.1-1.3-beta.jar` (Reggadium, CLIENT, LGPL-3.0): moved from
  `https://edge.forgecdn.net/files/9401/116/reggadium-neoforge-1.21.1-1.3-beta.jar` to the
  official GitHub release
  `https://github.com/Reggarfgod/Reggadium/releases/download/v1.3-beta/reggadium-neoforge-1.21.1-1.3-beta.jar`
  (tag `v1.3-beta`). New exact bytes: 1,221,330 bytes (was 1,221,335), SHA-1
  `6b23acdce499f7a10a268d318bd137350158f9c1`, SHA-512
  `edb427bc05aefb84d27918cb350c27b26b6eb4a05158d51b93fcc9c54e3adacedf5b25c8b759b78ad2a23445edd14ce7b7bdc7b051cd6a02801ce8129d1ecf51`,
  SHA-256 `20488844c2c97eb48c5c8fa02dcef66095c145f48428583b6816d49716feecf7`; the 5-byte
  difference from CurseForge 9401116 is LF vs CRLF in `reggadium.neoforge.mixins.json` (same
  version 1.3-beta). Pinned in `pakku/full-source/export-pins.json` with this GitHub release URL.
  Restored 2026-12-31 after stable-world client A/B (present vs absent); a counterbalanced
  A/B/B/A repeat confirmed higher median FPS (+14.9% p50, all pairwise comparisons positive) and
  ~19% lower allocation rate with Reggadium present, while average FPS was order-dominated/neutral
  (+3.2%) and 1% lows were mildly better/neutral; see `assets/evidence/reggadium-ab/README.md`.
- `mods/planetary_expansion-1.0.5.jar` (Cosmonautics: Planetary Expansion, BOTH, GPL-3.0-or-later):
  renamed from `mods/planetary_expansion-1.0.5.2.jar` and moved from
  `https://edge.forgecdn.net/files/10320/650/planetary_expansion-1.0.5.2.jar` to the official
  GitHub release
  `https://github.com/Antme08s/planetary_expansion/releases/download/v1.0.5/planetary_expansion-1.0.5.jar`
  (tag `v1.0.5`, older than the CF beta 1.0.5.2), accepted by the owner with re-test. New exact
  bytes: 7,260,994 bytes (was 7,270,210), SHA-1 `1b644bed087677b97758e9c2e63327f0b2f7b213`,
  SHA-512
  `dc01c2b5e0702ca2b27b0cf707899730fc12bc3a63da51f112ace8862b3b3e0608de1131f580f090105dffb8c8dbeadb9200fe89d7440aef8c44efd661729630`,
  SHA-256 `ca8edf2f7677405cd279f8a072d38931a9d8699b167f85464a86076f557a0df2`. Pinned in
  `pakku/full-source/export-pins.json` with this GitHub release URL.

## SwiftBoot integration (2026-12-31)

- `mods/swiftboot-0.5.40+neoforge.1.21.1.jar` — 665,576 bytes, SHA-512
  `844ec63114ffa2bfea4ad8e70f1063c47730d4e3b16f934aff60d2ea2bc485cf90d318b27eb3d57a65dd752956fb910d54a633f258035aa0fe7981301264e171`,
  SHA-1 `852d9505e21b013e91473b0d27aa607af224376a`, SHA-256
  `6f78b89bc83903c8cfac69d51b811cb379b12f503a6f92233b0ce7401743f659`; official
  Coldobird/swiftboot GitHub release asset (tag `0.5.40`, asset
  `swiftboot-0.5.40+neoforge.1.21.1.jar`):
  `https://github.com/Coldobird/swiftboot/releases/download/0.5.40/swiftboot-0.5.40%2Bneoforge.1.21.1.jar`.
  License LGPL-3.0-only; the upstream README permits modpack inclusion. Pinned unmodified as
  an external reference (not rehosted or mirrored) for both client and dedicated server
  (`export-pins.json` side BOTH); dedicated-server startup was verified with NeoForge 21.1.269
  (Java 21/25 tests in the server-boot audit).
- `overrides/config/randomoptimization-common.toml` — compatibility override derived from
  Random Optimization 1.8.0 by Colinxu (LGPL-3.0; Modrinth `random-optimization`). Sets the
  mod's own `lazy_dfu=false` option so its `ClientMainMixin` is not applied; SwiftBoot 0.5.40
  performs the DataFixers async optimization instead. Random Optimization's other features
  stay enabled. The file uses the mod config spec's five keys, comments and defaults except
  `lazy_dfu=false`.

## Modrinth-channel split-closure overrides (2026-12-22)

- **Channel-only override mechanism:** `pakku/full-source/export-pins.json` adds
  `modrinth_overrides` (game-relative paths whose tracked content lives in
  `modrinth-overrides/`, mirrored in the build inputs at `.pakku/modrinth-overrides/` and
  checksummed in `overrides.sha256`) and `modrinth_override_removals` (base override paths
  omitted from the projected pair). `luajit tools/packtools.lua project-exports --modrinth-target` overlays the
  tracked files and applies the removals to both projected MRPACKs only; the default full pair
  keeps every shared override and the full mod set, so its content/behaviour is unchanged.
- **Projected-only OpenLoader pack**
  (`modrinth-overrides/config/openloader/packs/minea-modrinth-fixes/`, 5 files): `pack.mcmeta`
  (local, 48, 4 loot-table path filters) plus modified copies of 4
  `data/minecraft/loot_table/chests/trial_chambers/` tables from pinned
  `NotEnoughTrials-1.21-v7.1-Neoforge.jar` (Modrinth project `1W5PhsYU`, version `SNODe0Gr`,
  11,005,100 bytes, SHA-512
  `b631c35c035f41a397dac67f0a1446965f69608280c976a2e2638f4acf9edd6612d6ed1f56b9827f1964ace6dcdae3c7bf2227b675127c5db4fe44beed5284fb`;
  mods.toml `All Rights Reserved`). The copies drop only references to 4 provider loot tables
  supplied by the omitted split `VanillaBackportXNET` (`minecraft:providers/resin_clump` from
  `special.json`/`special_vertical.json` — those dead pools are removed — and
  `minecraft:providers/copper_axe`/`copper_pickaxe` from inline tables in `supplies.json` and
  `minecraft:providers/razor_tip` from `vault/ominous/special_book.json`) so the projected pack
  adds no unknown-loot-table validation warnings; every remaining table content matches the
  pinned mod source. Modified ARR copies of the pinned tables.
- **Projected TMRV config variant** (`modrinth-overrides/config/tmrv_plugins.json5`) — generated
  default layout with empty `pluginPhaseOverrides` (no `thaumaturge:jei_plugin` override) as
  recorded in the TMRV / EXMI section above.
- **Projected removal** (`modrinth_override_removals: ["config/thaumaturge-common.toml"]`) — the
  non-default `energizedNodeVisPerPoint = 7.5` config (mod default 6.0) stays in the full pack,
  where Thaumaturge is loaded; it is omitted only from the projected pair, where the mod is split
  out.

### Split-out list in `export-pins.json` `modrinth_split` (21 pins)

The first 16 pins below declare All-Rights-Reserved, custom-restricted, unknown terms, or a
license whose source obligation cannot be met; they are **not** mirrored and stay on
`edge.forgecdn.net` unchanged. The owner-approved 2026-12-22 split closure adds the 5 kept
add-ons that declare hard required dependencies on split mods (`astralsorcery` or `thaumaturge`),
preserving the minimal transitive loadability closure: 4 are GitHub-pinned and 1 is in the
allowed-host pin mirror (not CF-only). All 21 are omitted only from the `--modrinth-target`
projection; the default build keeps every pin unchanged. The mechanism is defined by
`pakku/full-source/export-pins.json` `modrinth_split` and `tools/packtools.lua project-exports`; no
publisher was contacted.

- `mods/AstralSorcery-2.0.3.59.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/AstralSorceryKJS-2101.1.1-NeoForge.jar` — GPL-3.0-only (KubeJS Astral Sorcery add-on,
  GitHub NadienDevMC release `v2101.1.1-build.10`); split because it hard-requires `astralsorcery`.
- `mods/as_jei_fix-neoforge-1.21.1-1.0.3.jar` — MIT (Astral Sorcery JEI Fix, GitHub
  hydrogenfluoride233 release `v1.0.3`); split because it hard-requires `astralsorcery`.
- `mods/CA_Ship_Front_Decorations_1.21.1(v.1.2).jar` — All Rights Reserved (mods.toml
  `license="All Rights Reserved"`).
- `mods/Cca-2.3.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/FarmersStructures-1.0.6-1.21.1_neoforge.jar` — All Rights Reserved (mods.toml
  `license="All Right Reserved"`).
- `mods/VanillaBackportXNET-1.21-v2.0.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/aeronautical_explorations-1.0.3-neoforge-1.21.1.jar` — Not specified / unknown terms
  (mods.toml `license="Not specified"` (MCreator)).
- `mods/casters_gauntlet-1.21.1-1.3.0.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/cbcaeronauticsmissiles-0.2.1.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/createsky-0.1.2.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/sta-0.7.1.jar` — Custom split license: code GPL-3.0, assets All Rights Reserved (embedded
  LICENSE splits code GPL-3.0 from ARR assets; binary redistribution of ARR assets not
  permitted).
- `mods/thaumaturge-1.21.1-NeoForge-1.1.1.jar` — Custom ARR (prohibits publishing/distributing
  builds) (embedded LICENSE: "All rights reserved"; summary forbids distributing builds).
- `mods/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar` — Apache-2.0 (allowed-host pin mirror
  `pins-2026-12-21`); split because it hard-requires `thaumaturge`.
- `mods/thaumaturgeadditions-1.3.0-NeoForge-1.21.1.jar` — LGPL-3.0 (Thaumaturge Additions, GitHub
  Black-Moss release `v1.3.0-NeoForge-1.21.1`); split because it hard-requires `thaumaturge`.
- `mods/thaumaturgetweaks-2.3.0-NeoForge-1.21.1.jar` — LGPL-3.0 (Thaumaturge Tweaks, GitHub
  Black-Moss release `v2.3.0-NeoForge-1.21.1`); split because it hard-requires `thaumaturge`.
- `mods/thaumaturge_tinkerer-1.21.1-0.5.jar` — All Rights Reserved + CC-BY-NC-3.0 legacy portions
  (mods.toml LGPL label mismatch) (mods.toml says LGPL v3 but embedded META-INF/LICENSE says All
  Rights Reserved + CC-BY-NC 3.0).
- `mods/thaumic_aeronautics-1.21.1-1.1.0.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/thaumicbases-3.6.023.5-1.21.1.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/visual_keybinder-1.21.1-0.1.13-neoforge.jar` — All Rights Reserved (mods.toml
  `license="All Rights Reserved"`).


## ComputerCraft CEE Addon external pin (2026-12-31)

- `mods/computercraft_cee_addon-1.1.0c8b619a.jar` — 3,647,752 bytes, SHA-512
  `9a1a45168dd1242d0850343be2b92b9099f46fccd6225a93cc27ee63d2a1ba81c61d4bbb01af6976943c06c56b435265624412633c0799f2b65003cb44484ecf`,
  SHA-1 `b1b5c47ec89972fe5ba164b82e50e7062f13f6d3`, SHA-256
  `ed5acdc543a1e9ef1d3ad83a29c9e00cdde6d2bfcdf81ca248d2d10d3f8c6daf`; ComputerCraft CEE Addon 1.1.0 by
  newclear. Code MIT; assets All Rights Reserved, with the embedded licence explicitly
  allowing the unaltered mod JAR to be included in a modpack. Unmodified external pin
  (`side: BOTH`) hosted on the allowed-host mirror release `pins-2026-12-31`:
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-31/computercraft_cee_addon-1.1.0c8b619a.jar`.
  No upstream Modrinth/GitHub project page was found on 2026-12-31; the build was supplied
  unmodified by the pack owner. Bundled nested Sable Companion Common 1.21.1-1.6.0 is MIT
  (Copyright (c) 2026 RyanHCode). The embedded `LICENSE` and `META-INF/LICENSES/MPL-2.0.txt`
  are attached to the mirror release alongside the JAR; credits (Create Electro Energetics by
  george_vi, CC: Tweaked by dan200 and SquidDev, Create: Aeronautics, Create, CCX idea) are
  recorded in the JAR metadata and mirror NOTICES/SOURCE-OFFER.
