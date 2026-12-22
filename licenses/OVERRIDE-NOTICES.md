# Notices for copied overrides and embedded artifacts

Provenance evidence for private-development material in this repository, not a general license
grant, legal determination or release clearance; the [distribution gate](../research/distribution.md)
stays blocked. License texts are in this directory; per-file paths and SHA-256 digests for tracked
overrides and configs are in [pakku/full-source/overrides.sha256](../pakku/full-source/overrides.sha256).
Required credits and the draft listing credit/terms block are in
[CREDITS-AND-TERMS.md](CREDITS-AND-TERMS.md); the AGPL and LGPL corresponding-source offers are in
[Create-Connected-SOURCE-OFFER.md](Create-Connected-SOURCE-OFFER.md) and
[MagicLib-CORRESPONDING-SOURCE.md](MagicLib-CORRESPONDING-SOURCE.md). Agent-machine snapshot
receipts and staging paths cited in older history are not part of a clone.

## Embedded JARs

- **Alternate Current** — `mods/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar` (patched
  SHA-256 `dce99f55b2bba74bd4a5dca33943ce0a8f4361818ba35498f8df24f9f8be06b4`; full upstream origin,
  hashes and MIT notice in [vendor/alternate-current/README.md](../vendor/alternate-current/README.md)
  and [Alternate-Current-MIT.txt](Alternate-Current-MIT.txt)). Private patch changes only the
  `META-INF/neoforge.mods.toml` Minecraft dependency upper bound from `[1.21,1.21.1)` to
  `[1.21,1.21.2)`; classes, mixins, resources and other metadata are byte-identical. The JAR has
  no license-named entry; the MIT notice is packaged alongside it in `mineaeronatics-licenses/` in
  both MRPACKs and the private server ZIP. Patch/distribution review remains under the gate.
- **mineaero-core** — `mods/mineaero_core-0.1.3.jar` (SHA-256
  `224f70be09c8923ddfa4699dbcf70e81b9d7aed52f60758a33fc2afccec14281`, SHA-512
  `cdcb1e3f386e85d91785f3c140adc695abb11eb30f11e05106953334735ba921b256a1788aacc717fa1a7cc2203c4ca704e2aec693127ee71c43bb666a7378be`;
  behavior and pin in [mineaero-core/README.md](../mineaero-core/README.md)). Local source build of
  the repository's `mineaero-core/` module (NeoForge 21.1.266, Java 21, version 0.1.3); module
  metadata declares LGPL-3.0-or-later, matching the root LICENSE per the owner's 2026-12-18 W-74
  decision, and the JAR has no separate license-named entry. It gates structure starts by distance
  from origin, suppresses C2ME debug DFC dumps while keeping compilation active, caches NTGL 3.2.0
  datapack listings per resource reload, and sets `spark.useOsTmpDir=true` during construction
  (spark 1.10.124 reads only the system property). The JAR has no license-named entry; the LGPLv3
  text (`LGPL-3.0.txt`) is packaged alongside it in `mineaeronatics-licenses/` in both MRPACKs and
  the private server ZIP, and the corresponding source is the repository's `mineaero-core/`
  module. Distribution rights and notices for the selected channel remain under review.
- **Tailcraft** — `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` (SHA-256
  `a31f399f136c56ae4512e17983b8dedea5db829829a63f782ce52e46d2ff6f4c`, SHA-512
  `c6bbd8cced42d335244e2237fab81bbc3fad0d3fabbc3f0b97df52472fc28205afe22537745686eea82427a2d36b247b67df4436934e3ef55f101502a45e9e28`).
  Private source build of [Hellfrosted/tailcraft](https://github.com/Hellfrosted/tailcraft) at
  commit `be680945b9a825c5acdefc5869bfa8228302623a` (a NeoForge port of
  [RefinedChicken/tailcraft](https://github.com/RefinedChicken/tailcraft) at
  `31328bf18bc54f8b42b27efbeb6e23624eea9c80`) containing the UDP-capable helper for Sable traffic.
  Metadata declares BSD-3-Clause; the text is [Tailcraft-BSD-3-Clause.txt](Tailcraft-BSD-3-Clause.txt),
  and the JAR embeds `META-INF/LICENSE-tailcraft.txt` and `META-INF/TAILCRAFT-NOTICES.txt` with
  bundled Go helper notices (the mod metadata `authors` omits Josiah Raymond, whose copyright line
  is retained in the embedded LICENSE). The license text is also packaged in
  `mineaeronatics-licenses/`; destination-channel rights remain under the gate.
- **MagicLib** — `mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` (1,730,664 bytes; SHA-256
  `c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002`, SHA-512
  `a6fba0e6e71984e7a405155c9dcd5581b66af7c7e82590f3dfa26ecdccddb05f54d665a1184f2b65c3528dda1e89e3fb1395c09f9dc78e882c22004a091e841f`).
  Local metadata-only repack from [Hendrix-Shen/MagicLib](https://github.com/Hendrix-Shen/MagicLib)
  tag `0.8-patch.17` / commit `e3415015670294479745f7ae9cc319ba4ddefe2a`, not the publisher
  Modrinth file [`t8Km6ejk`](https://modrinth.com/mod/magiclib/version/t8Km6ejk) (1,752,639 bytes;
  SHA-512 `ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3`).
  It removes three `malilib-extra` entries (`magiclib-malilib-extra.mixins.json`,
  `top/hendrixshen/magiclib/entrypoint/malilib/`, `MagicLibNeoForge.class`) because that mixin
  targets a method removed in frozen-pack MaLiLib, updates `META-INF/MANIFEST.MF`, `META-INF/mods.toml`
  and `META-INF/neoforge.mods.toml` (template placeholders expanded; submod/dependency/mixin entry
  removed), and leaves the other 1,291 common entries byte-identical. Metadata declares `LGPL-3`
  (Modrinth labels `LGPL-3.0-only`); embedded `LICENSE` and `LICENSE_MixinExtras` are preserved as
  [MagicLib-LGPL-3.0.txt](MagicLib-LGPL-3.0.txt) and [MixinExtras-MIT.txt](MixinExtras-MIT.txt).
  Per the owner's 2026-12-21 W-74 decision the embedded-JAR route is approved with a tracked
  repack recipe and corresponding-source bundle route:
  [vendor/magiclib/](../vendor/magiclib/README.md) holds `repack.py` (reproduces this exact JAR
  byte-for-byte from the pinned publisher file, verifying its SHA-512 and output hashes), the
  three tracked `metadata/META-INF/` files, and `build_source_bundle.py`. The corresponding source
  is the upstream source at commit `e3415015670294479745f7ae9cc319ba4ddefe2a` (immutable archive
  SHA-256 `4405ab75645e0713c32372ed8a0524c74e97725aac3b50772a097475d817b5c9`) plus the local
  modification files; [MagicLib-CORRESPONDING-SOURCE.md](MagicLib-CORRESPONDING-SOURCE.md) ships
  with the pack and carries the written offer, and both license texts are packaged in
  `mineaeronatics-licenses/`. Unmodified upstream source and the reproducible bundle script keep
  the LGPL corresponding-source obligation concrete; the distribution gate stays blocked until a
  snapshot is approved.

## Copied or adapted data and generated configuration

- **Create: Connected AGPL-3.0 material** (`config/create_connected-common.toml` and 16 loot
  tables under `overrides/config/openloader/packs/minea-connected/`) — owner decision 2026-12-21:
  accept AGPL-3.0 scope, keep the material and ship the required license, modification notice and
  corresponding-source offer. Pinned Create: Connected 1.3.4 `create_connected-1.3.4-mc1.21.1.jar`
  (Modrinth `Vg5TIO6d` version `nu0SRAzo`, SHA-256
  `3b270005503a0bad5912d20e58414e1e627cc394bb0bf34f9dd07c4bc2116ffe`, SHA-512
  `05dd0871ae5813b4cc395be5a667e93ffd85e50a86543744331257dd65ea9ba3b801486c557d1687bf114fe446e5265ab10fce606c499f25b313d8af561641f4`);
  metadata and [versioned source](https://github.com/hlysine/create_connected/blob/741c951e7207db902ea18c83af9aa75870a2d833/gradle.properties)
  label GNU Affero General Public License v3.0 while Modrinth reports AGPL-3.0-or-later; the
  [tagged license](https://github.com/hlysine/create_connected/blob/741c951e7207db902ea18c83af9aa75870a2d833/LICENSE)
  is preserved as [Create-Connected-AGPL-3.0.txt](Create-Connected-AGPL-3.0.txt) and packaged in
  `mineaeronatics-licenses/`. The config override was originally the generated default with
  comments from `CCommon$Comments.class`; it is now reduced to the 13 local non-default feature
  switches only (12 `[features]` booleans and `[feature_categories] copycats`, all `false`;
  no upstream comments remain). The 16 loot tables each come from the matching upstream generated
  resource at the source tag with only a top-level `neoforge:conditions` `neoforge:item_exists`
  gate added; all other JSON values match the JAR, and local `pack.mcmeta` is authored here. The
  modification notice, exact local diffs and written corresponding-source offer ship as
  [Create-Connected-SOURCE-OFFER.md](Create-Connected-SOURCE-OFFER.md). Do not label this material
  solely as this project's LGPL work; remaining snapshot/channel approvals stay under the gate.
- **Sparse Structures config** (`sparsestructures.json5`) — comments from
  `sparse-structures-default-config.json5` inside the pinned Sparse Structures 3.0 binary, whose
  `LICENSE_SparseStructures` says MIT (© 2023 Maxence), reproduced as
  [SparseStructures-MIT.txt](SparseStructures-MIT.txt). The local config removes the mansion
  example entry (numerically a no-op because its factor equals the default spreadFactor 2.0); no
  other value differs from the pinned template. Upstream's [v3.0 tag default file](https://github.com/MaxenceDC/sparsestructures/blob/6cc5bf634f9571bf8f6934e3e3f4c57ca6d51989/common/src/main/resources/sparse-structures-default-config.json5)
  matches the packaged template but targets 1.21.5, not the pinned 1.21.1 JAR. Its
  [root license](https://github.com/MaxenceDC/sparsestructures/blob/6cc5bf634f9571bf8f6934e3e3f4c57ca6d51989/LICENSE)
  is CC0 1.0, unlike the binary and Modrinth MIT label; the JAR also labels itself MIT in NeoForge
  metadata. The JAR and 1.21.5 tag templates share SHA-256
  `75a830a8a005a44bbc21b51066d54558f6dd1fa61960e9fedd173ade24913725`; the older
  [1.21](https://github.com/MaxenceDC/sparsestructures/tree/1.21) and
  [unpublished 1.21.1](https://github.com/MaxenceDC/sparsestructures/tree/unpublished_1.21.1)
  branch templates hash to `79b44bbbb8a87609d870ae2274d0d78d41e50e5922e32f644b6517d7053f7f8a`.
  Those branch heads preserve the MIT notice but are not established as the 2025 JAR source;
  preserve both pieces of evidence and treat the exact template grant as unresolved.
- **ServerCore configuration** (`servercore/`) — comments also found in the pinned ServerCore
  1.5.19 binary, which labels itself MIT; the upstream
  [MIT notice](https://github.com/Wesley1808/ServerCore/blob/5ffab9c18b5da9992a732db67dd362259e5acf91/licenses/MIT.md)
  is preserved as [ServerCore-MIT.txt](ServerCore-MIT.txt). The exact binary-to-source mapping and
  applicable grant remain under review; including the notice does not clear distribution.
- **Recipe-fixes pack** (`overrides/openloader/minea-recipe-fixes/`, 353 files; 104 `pack.mcmeta`
  filter entries) — copied/adapted mod data (recipes, advancements, tags, Curios slots/tags, loot
  tables), including W-52 Bountiful Fares/IDA/advancement fixes, W-53 merged `create:wrench_pickup`
  tag (938 values, 15 contributors, `replace: true`; the 7 `ca_ship_front_decorations:*` entries are
  stored as optional `{"id": ..., "required": false}` objects so the tag loads cleanly when that
  split mod is absent, while the full pack still resolves every entry), W-55 Create: Engineering Curios fixes, W-75
  stray mod-data fixes, CBC Going Ballistic mapping corrections below, the 8 Dawn of Time templates and 111 Spelunkery copies below. W-76 removal
  filters hide the IDAS Ars Nouveau `archmages_tower` spawner and Ars-dependent loot tables plus
  Beyond Dimensions' `ars_source_pathway` loot table now that Ars Nouveau is removed. Source
  namespaces and their declared JAR licenses as recorded at snapshot: `nomadictents` (GNU GPL v3),
  `create` ("Read attached LICENSE.md"), `delightfulcreators` (All Rights Reserved), `create_connected`
  (AGPL-3.0, above), `garnished` (MIT), `aether_ores` (Not specified), `create_compressed` (ARR),
  `create_continuum` (Not specified), `idas` (ARR), `netherexp` (CC BY-NC-ND 4.0), `cbc_at` (ARR), `cbc_going_ballistic` (ARR),
  `minecraft` (vanilla/other), `create_creative_assembly` (ARR), `createengenieering` (MIT),
  `dragonsteel` (ARR), `dungeons_arise` (ARR), `ambush` (Ambush License),
  `aerocables`/`aerocompact`/`bigtires`/`createtreadmill` (MIT), `bountifulfares` (ARR, modified),
  `cmpackagecouriers` (Lambda License), `createdeco` (ARR), `curios` (LGPL-3.0-or-later),
  `dungeonsdelight` (AZURUNE License), `integrated_api` (ARR), `justenoughbreeding` (MIT),
  `moretraffic` (LGPL-2.1), `rocketnautics` (GPL v3), plus the separately detailed `dawnoftimebuilder`
  and `spelunkery` namespaces. These copied or modified files are not cleared by the source mod's
  platform listing; restrictive, unspecified and custom terms need exact permission/source review.
  Attribution and notice files added 2026-12-21 (W-74 cleanup): `Garnished-MIT.txt` (© 2025
  DakotaPride), `CreateTreadmill-MIT.txt` (© 2025 gly091020), `AeroCables-MIT.txt` (© 2026
  tom5454), `BigTires-MIT.txt` (© 2026 Ughdhdh), `JustEnoughBreeding-MIT.txt` (© 2026 Christofmeg),
  `CreateEngineering-MIT.txt` (AGenius; MIT label only, no published license file),
  `AeroCompact-MIT.txt` (Brizz.inc / _L12; MIT label only, no published license file),
  `AeroAdditions-MIT.txt` (SnackPirate; MIT label only, no project license file),
  `LGPL-2.1.txt` (MoreTraffic; author Tomi65107; JAR/repository LGPL-2.1 vs Modrinth GPL-2.0-only
  label recorded), `Curios-LICENSE.txt` (Copyright (C) 2018-2024 C4, LGPL-3.0-or-later),
  `NomadicTents-NOTICE.txt` (Copyright (C) 2025 Skyler James, GPL-3.0-or-later, authors skyjay1,
  Chanicle, KiriCattus), `Create-LICENSE.md` (code MIT, assets All Rights Reserved; Copyright The
  Create Team / The Creators of Create), `CC-BY-NC-SA-4.0.txt`, `CC-BY-NC-ND-4.0.txt`
  (Jaden's Nether Expansion; authors ThatJadenXgamer/ThatMaidenJaden and credited contributors),
  `CC-BY-NC-SA-3.0.txt` (Quark credit), `CC-BY-4.0.txt` + `Theurgy-MIT.txt` (Copyright 2022
  klikli-dev), and `SoundOfSteam-LICENSE.txt` (see below). Spelunkery is attributed to its authors
  Ordana, Keybounce and eldabys under [LGPL-3.0.txt](LGPL-3.0.txt); Create: Cosmonautics
  (`rocketnautics` GPL-3.0-or-later, authors webyep-art and M_W_K) and MoreTraffic attribution and
  source links sit beside the GPL/LGPL texts. Restrictive/unspecified copied namespaces remain
  private-only until permissions/terms are settled.
- **Spelunkery 0.4.5 override-source copies** — 111 files under
  `overrides/openloader/minea-recipe-fixes/data/spelunkery/overrides/`: byte-identical copies of
  matching data resources inside pinned `spelunkery-1.21.1-0.4.5-neoforge.jar` (Modrinth
  `A9ac6DN7`, SHA-512 `fa5c0d8a537bb5c44e49a789f0106ae5c4929aeda08b94066568248d239fb4f5d594457d04073ea3c7a60b0562db008d548ca40518dc233415826009ab6f45bb`),
  at the `spelunkery:overrides/*` paths its `ModLootOverrides` provider expects. They cover 43
  loot tables, 42 Create recipes and 26 worldgen feature overrides, using the JAR's current
  `recipe/`/`loot_table/` data so the provider emits the target namespaces/paths (including Create
  `recipe/` singular); no JSON content was edited. JAR metadata declares `LGPLv3`; Modrinth labels
  `LGPL-3.0-only`; upstream
  [LICENSE at 3e7ad9f](https://github.com/Silversmith-Mods/Spelunkery/blob/3e7ad9f9bfd1da58161ac4ae81b99336f936f427/LICENSE)
  is GNU LGPL v3, preserved as [LGPL-3.0.txt](LGPL-3.0.txt). Works around open upstream
  [issue #419](https://github.com/Silversmith-Mods/Spelunkery/issues/419) and Create
  recipe-compatibility [issue #423](https://github.com/Silversmith-Mods/Spelunkery/issues/423);
  private inclusion only, with reuse/distribution terms and notices to review before release.
- **Dawn of Time 1.6.8 recipe templates** — 8 files under
  `overrides/openloader/minea-recipe-fixes/data/dawnoftimebuilder/recipe/`: locally authored
  `oak_planks_plate`, `oak_planks_edge`, `oak_pergola`, `oak_lattice`, `oak_beam`, `oak_wall`,
  `oak_support_beam` and `oak_support_slab` shaped-crafting templates adapted from the pinned
  Dawn of Time 1.6.8 JAR's `waxed_oak_*` shapes with vanilla oak ingredients (`minecraft:oak_planks`,
  `minecraft:oak_slab`, `minecraft:stripped_oak_log`). Every Compat reads these
  `dawnoftimebuilder:recipe/oak_*.json` templates to generate recipe-swapped recipes for wood
  variants; resolves the missing-template errors tracked in
  [EveryCompat issue #1288](https://github.com/MehVahdJukaar/WoodGood/issues/1288) (a collaborator
  recommends a datapack recipe for `oak_beam`). Pinned JAR metadata declares MIT; upstream
  [LICENSE.md at 9ce5ac0](https://github.com/Dawn-of-Time-Project/dawnoftime/blob/9ce5ac0920cf9b4eac7d7e683171c9e621f007a1/LICENSE.md)
  states MIT (© 2023 Pierre C), preserved as [Dawn-of-Time-MIT.txt](Dawn-of-Time-MIT.txt).
  Locally authored recipe data for private development; review before release.
- **IDAS 1.14.0 optional-compat overrides** — 6 files under
  `overrides/openloader/minea-recipe-fixes/data/idas/`, copied from pinned
  `idas-1.14.0+1.21.1-neoforge.jar` (JAR metadata All Rights Reserved; Modrinth `Z8OZShAU`
  labels `LicenseRef-All-Rights-Reserved`). Five chest loot tables retain all original entries
  with a new top-level `neoforge:conditions` entry gating on `neoforge:mod_loaded` `iceandfire`;
  `integrated_structure_spawners/dread_citadel.json` is replaced with `{"mobs": []}`. These
  modified copies require permission or another reviewed arrangement before publication; revisit
  the spawner replacement if Ice and Fire is added.
- **Geology fixes** (`overrides/openloader/minea-geology-fixes/`, 26 files) — 24 unchanged Create
  recipe JSON files under `data/create/recipe/` from Create 6.0.10 (Modrinth `UjX6dr61`) carry the
  MIT notice in embedded `CREATE-RECIPE-NOTICE.txt` (SHA-256 `ee4602d6…`);
  `data/create_geology/recipe/mixing/svack_ingot_alloying.json` is a locally modified copy
  correcting the result id from `create_geology:OFFsvackingot` to `create_geology:svackingot`, from
  a source JAR whose metadata says `Not specified` (exact grant unresolved); `pack.mcmeta` is local.
- **Sable fixes** (`overrides/openloader/minea-sable-fixes/`, 2 files) —
  `data/sable/tags/block/bouncy.json` adapts Sable 2.0.6's tag slightly (adds optional entries),
  plus local `pack.mcmeta`. Sable 2.0.6 by RyanHCode (credits Ocelot, Eriksonn, Cyvack, Bee, Kyan,
  Cake, Rhyguy1) declares PolyForm Shield License 1.0.0, preserved as
  [Sable-PolyForm-Shield-1.0.0.txt](Sable-PolyForm-Shield-1.0.0.txt); distribution and change
  terms remain to be reviewed for the selected channel. The generated `sable-common.toml` and
  `sable-server.toml` overrides were default-only and are now empty (no copied PolyForm config
  text).
- **Tag fixes** (`overrides/openloader/minea-tag-fixes/`, 20 files, W-90) — local tag fixes adapted
  from pinned mod JARs to remove invalid or typo'd tag references:
  `create_geology-6.0.2-neoforge-1.21.1.jar` (Modrinth `fEowlQGd`, SHA-512
  `daed3c9215bbaee9b44db4c23b9edc689cc96232eb7bab003a47c0d4ac1f761406f68f1d131eed2da1283c7d59eae9b97b2b500b8adc77d0e59fbd90615c030c`;
  metadata `Not specified`) — eight item/block tags with typo or stale ids (`metamorphic_rocks`,
  `alloy_temphighener`, `nitrogengases`, `building_blocks`, `iron_host`, `c:genericstone`,
  `c:building_blocks`, `minecraft:genericstoneitem`); nitrogen gas ids are re-declared in a new
  `create_geology:tags/fluid/nitrogengases.json` fluid tag because no nitrogen gas bucket items
  are registered, leaving the item tag empty.
  `valiant-0.0.1.jar` (Modrinth `KLiRy3iX`, SHA-512
  `50064377080bcce88cfa6f412837a18e475bbaf5a86843e01d3ef18fdc50430e3800cafb2787ec4aba0ec09bdb34acafa6d5c587bcb13078d22438b2e234fc57`;
  metadata ARR) — `minecraft:undead` full merged values replacing stale `valiant:spectralzombie`
  with registered `valiant:arcanezombie`, capturing the 83-entry union of vanilla plus 12 pinned
  mod tag files (Galosphere 1.5.5, Jaden's Nether Expansion 2.4.1, L_Ender's Cataclysm 3.33,
  Quark 4.1-490, SkyLands Reimagined 0.9.6.1, Born in Chaos 1.7.6, Easy NPC 7.22.2, The Graveyard
  4.0.1, Iron's Spells 'n Spellbooks 3.16.4, Dungeons Delight 1.5.2, Thaumaturge 1.1.1, Tombstone
  9.5.6) with `replace: true` and a path filter blocking lower-pack contributions; the 6
  `thaumaturge:*` entries are stored as optional (`"required": false`) objects so the tag loads
  cleanly when Thaumaturge is split out of the Modrinth-target pack (full pack resolves them).
  `aero_additions-1.2.8.jar` (Modrinth `BIUbXz9g`, SHA-512
  `07b6ec26de94216afdc9e0ab3bebeea3eba28b8b8c30892ccda8d23314941c0302794bfdf6a795c1a94754f91050760a7d0ab6c7c0558217326204fa21ef074a`;
  metadata MIT) — adds `aero_additions:summoned_breeze` to vanilla `minecraft:deflects_projectiles`
  and replaces the mis-nested `data/minecraft/tags/damage_type/entity_type/deflects_projectiles.json`
  with an empty tag. `idas-1.14.0+1.21.1-neoforge.jar` (Modrinth `AIc4TkZo`, SHA-512
  `140b1050b08938a2edf6fdd47d592b457cd9acce26ee2b2f69ee84bfb316caeab696f85c504e414f5187d42bed6e506e9e9253dc27c17df052c4e6730163def6`;
  metadata ARR) — four `idas:has_structure/*` BYG/BoP biome tags rewritten with `required: false`
  optional entries plus three locally authored alias tags (`bygredwood_biomes`, `bygmahogany_biomes`,
  `bopmahogany_biomes`) matching ids referenced by `lumber_camp_*` structures. `pack.mcmeta` is
  local. Path filters block future lower-pack contributions to these tag paths (notably
  `minecraft:undead`, `c:building_blocks`, `c:genericstone`, `minecraft:genericstoneitem` and the
  `idas` biome tags); revisit captured values whenever mods are added or updated. Modified copies
  for private development only; restrictive/unspecified source terms need review before publication.
- **Sound of Steam texture alias** (`overrides/config/openloader/packs/sound-of-steam-texture-alias/`,
  2 files) — `haunted_whistle_particle.png` (SHA-256
  `43c4e66d7f79c8541ab570385cdcbc459ef4d2422fb61a1009a342917c12850a`) is byte-identical to
  `assets/pipeorgans/textures/block/particle/haunted_whistle_particle.png` in pinned Create: Sound
  of Steam (`pipeorgans-0.9.2.2+1.21.1.jar`, authors FinchyMcFinch and Deanosaur75; metadata says
  MIT but the JAR has no license-named file). The upstream repository `CSOS-Team/SoundOfSteam`
  `LICENSE.txt` (preserved as [SoundOfSteam-LICENSE.txt](SoundOfSteam-LICENSE.txt)) splits the
  project: code is MIT © The Sound of Steam Development Team, while `src/main/resources/assets/`
  and `src/generated/resources/assets/` are All Rights Reserved. The copied particle texture is
  an assets-directory file, so it is not covered by the MIT code grant and remains private-only
  pending permission or removal (P0-9); `pack.mcmeta` is local.
- **AlmostUnified config** (`overrides/config/almostunified/unification/materials.json`) —
  generated-default AlmostUnified 1.21.1-1.4.2 (`almostunified-neoforge-1.21.1-1.4.2.jar`,
  Modrinth version `e8iYxxI3`) unification schema with `ignored_recipe_ids` populated with 16
  Arcon recipe paths to work around AlmostUnified 1.4.2 rewriting Arcon's custom `arcon:material`
  ingredient (`item` key removed) on unified inputs; every other key matches the generated default.
  JAR metadata declares All Rights Reserved; local configuration values only, no upstream comments
  or code copied.
- **KubeJS web server config** (`overrides/kubejs/config/web_server.json`) — local JSON using the
  KubeJS `WebServerProperties` schema (`enabled`, `port`, `public_address`, `auth`) from pinned
  `kubejs-neoforge-2101.7.2-build.381.jar` (metadata GNU LGPLv3; text [LGPL-3.0.txt](LGPL-3.0.txt)),
  with `enabled` set to `false` to disable KubeJS's local editor HTTP server. `auth` is deliberately
  pinned to an empty string: pinned `WebServerProperties.load()` generates a fresh random token
  and rewrites this file whenever `auth` is absent, while the empty token is inert and fail-closed
  under `enabled=false`; if the editor server is ever enabled, replace `auth` with a chosen token.
  No upstream comments or code copied; generated-default schema keys only.
- **Cosmonautics client config** (`side-overrides/client/config/rocketnautics-client.toml`) —
  generated-default client config from pinned `cosmonautics-26.12.310.jar` (`RocketConfig$Client`
  schema) with `hasShownWorldBorderWarning = true` so the one-time first-join world-border warning
  prompt is suppressed; all other values unchanged. Metadata declares GNU GPL v3 and the JAR embeds
  `META-INF/LICENSE.txt` and `META-INF/NOTICE.txt`; private-development copy, rights review W-74.
- **Epic Fight client config** (`side-overrides/client/config/epicfight-client.toml`) —
  generated-default 95-line client config for pinned `epic-fight-21.17.3.1-mc1.21.1-neoforge.jar`
  (`ClientConfig` schema), with `[ingame] enable_cosmetics = false` to skip the offline
  `https://epic-fight.com` cosmetics request. Metadata declares Code GPL-3.0, Assets All Rights
  Reserved; copied schema/defaults for private development, reuse/distribution obligations W-74.
- **Generated configuration and defaults** — 36 files under `overrides/config/` (20 top-level plus
  `adaptive_performance_tweaks/` 6, `sable_beyond/` 5, `servercore/` 2, `almostunified/` 1,
  `chunksmith/` 1, `spark/` 1) contain values and/or comments from pinned mod binaries; special
  cases Create: Connected, Sparse Structures and ServerCore are above. W-74 generated-config
  minimisation (2026-12-21, owner-approved) checked every affected file against a fresh
  pinned-mod generated default and kept each non-default value identical while stripping copied
  comments/defaults: `aeronautics_military_structures-common.toml` now only
  `isAssembled = false` (ARR; was generated default with one changed value);
  `createnuclear-server.toml` now only `[rods]` `uranium_rod_lifetime_ticks = 5000`,
  `graphite_rod_lifetime_ticks = 5000` and `"Thorium rod lifetime (in ticks)" = 5000` (ARR);
  `thaumaturge-common.toml` now only `[world]` `energizedNodeVisPerPoint = 7.5` (ARR);
  `create_connected-common.toml` now only its 13 `false` feature switches (AGPL, above);
  `defaultconfigs/create-server.toml` now only `[kinetics.contraptions] maxBlocksMoved = 1024`
  (Create; mod default 2048) and `defaultconfigs/create_submarine-server.toml` now only
  `[hullStrength] shapeMaxBlocks = 40000` (Create Deep Seas ARR; mod default 200000).
  `sablefloaters-common.toml` (ARR), `sable-common.toml` and `sable-server.toml` (PolyForm
  Shield) and `quark-common.toml` (Quark CC-BY-NC-SA-3.0) matched their pinned generated defaults
  byte-for-byte, so minimization reduced them to empty override files: no non-default values and
  no copied comments remain, and the mods regenerate their full defaults at runtime. The other
  generated configs (`adaptive_performance_tweaks/`, `sable_beyond/`, `servercore/`,
  `almostunified/`, `chunksmith/`, `spark/`, `mixinhelper.json`, `modernfix-mixins.properties`,
  `aeronautics-server.toml`, `simulated-server.toml`, `create_fantasizing-server.toml`,
  `createpropellers-server.toml`, `electroenergetics-server.toml`, `offroad-server.toml`,
  `doespotatotick-common.toml`, `yammo-common.toml`, `mineaero_core-common.toml`) retain their
  generated schema/values; their MIT/LGPL/GPL/Quark/Create notices and attributions are in
  [CREDITS-AND-TERMS.md](CREDITS-AND-TERMS.md) and the corresponding license files. The W-92
  `mods_optimizer/mods-database-override.json` is now a tracked local override
  (`overrides/config/mods_optimizer/mods-database-override.json`; locally authored JSON with 12
  BOTH-side mod ids, no upstream text) so tracked and private inputs match.
  `side-overrides/client/options.txt`, `config/immediatelyfast.json`, `config/epicfight-client.toml`
  and `config/rocketnautics-client.toml` are client-side references not in the server ZIP. Confirm
  any remaining comment/schema copying obligations before distribution.

## Datapacks

- **Blooming Biosphere 1.1.6** (W-86) —
  `overrides/config/openloader/packs/blooming-biosphere/` (405 files) is the unmodified extraction
  of [Blooming Biosphere](https://modrinth.com/datapack/blooming-biosphere) version `7foC4pVm`
  (`blooming-biospshere-v1.1.6.zip`, 369,908 bytes, SHA-512
  `4d02228954e286b3b15524002cd2c0b21e4f71653eb1c75ae95834ee6663b0ab2d63e2454bdae616d1594f2be87a948c6b043e1c3e66798b3ad700e4a85d794f`)
  by limesplatus, licensed
  [CC-BY-NC-SA-4.0](https://modrinth.com/datapack/blooming-biosphere). Attribution: Blooming
  Biosphere 1.1.6 by limesplatus. Non-commercial use only; share-alike applies to adaptations and
  the datapack is not redistributed as an original work; license text
  [CC-BY-NC-SA-4.0.txt](CC-BY-NC-SA-4.0.txt) is packaged in `mineaeronatics-licenses/`. Files are
  preserved byte-identically (Git normalizes JSON line endings;
  [validate-pack.py](../AGENTS.md#validate-pack.py) accepts LF/CRLF normalization). The local
  `zz-blooming-biosphere-lithosphere-compat` merge pack (locally authored `pack.mcmeta` plus a
  merged `data/minecraft/worldgen/noise_settings/overworld.json` that substituted Lithosphere
  1.9 ARR `noise`/`noise_router`/`spawn_target` values into BB's file) was **removed on
  2026-12-21** per the owner W-74 decision; no copied Lithosphere data ships and its two
  `overrides.sha256` entries and private files were dropped. It was not redesigned: removing the
  merge means Blooming Biosphere's unmodified overworld noise settings apply without the
  Lithosphere merge, so Lithosphere's terrain noise/spawn target no longer affects the overworld
  while Lithosphere 1.9 remains an unmodified platform reference (its All-Rights-Reserved JAR is
  not rehosted). Boot/worldgen verification is recorded in the W-74 receipt; terrain gameplay
  outcomes remain a playtest item.

## Post-2026-12-18 overrides

- **W-92 Aeronautics Military Structures config** —
  `overrides/config/aeronautics_military_structures-common.toml` was the generated default config
  of pinned `aeronautics_military_structures-0.0.1.jar` (Modrinth `Mkrg6jtp` version `yXcBHFW9`,
  release 0.0.6, 112,974 bytes, SHA-512
  `54e60ed09ad89f55e260c12efe32099cbc8f38bcdd3c536de51b9cec250524f62fef22057d9760cb868693bd56bafebb76d0dd9e837549fb66327bb7ddf49ae3`;
  metadata All Rights Reserved; Modrinth `LicenseRef-All-Rights-Reserved`) with only
  `isAssembled` changed from default `true` to `false`. The mod's `StructureAssembler` otherwise
  converts the `wasteland_spawn:plane_northern_lights` structure and scattered modded worldgen
  ores into Sable sub-levels that stall Sable 2.0.6 Rapier physics on a fresh world (issue #40,
  W-92). W-74 cleanup minimized the file to the single local line `isAssembled = false`; copied
  comments and other default keys were removed. Private development inclusion; distribution
  rights and notices remain under the blocked gate.
- **W-95 DoesPotatoTick config** — `overrides/config/doespotatotick-common.toml` is the generated
  default config of pinned `doespotatotick-1.21.1-5.6.4.jar` (CurseForge project 825355, file
  8405504, 46,635 bytes, SHA-512
  `ca7c65dbba945e9aae8d8e4f3a0abdf234fb87a6bd77ff059c04ded84558eba82291493f3e5fab0f15ca19bd7ffb82e1c2e826f2d80cd0dffbfa1b5237361136`;
  metadata MIT, no license-named file) with only `ItemEntitiesAlwaysTick` changed from default
  `false` to `true`, under
  `[DoesPotatoTickConfig."Entity Ticking Settings"."Always Tick Settings".Entities."Fast Ignore"]`.
  The generated default was byte-identical across two independent first-boot configs (2026-12-16
  test server and local MMT instance; SHA-256
  `84e06f1d7ba7a78938cb564f89aa40f67a601c98f2188b552369d3a8a33cb072`). DoesPotatoTick 5.6.4 cancels
  `EntityTickEvent.Pre` for entities outside an active-chunk box computed only on player
  login/dimension change and never refreshed; item entities caught in a hungry-node pull
  (Thaumaturge `NodeHunger.drag`) therefore never tick, age, despawn or swallow while the node
  block entity keeps adding velocity, producing the giant-Motion items behind the 2026-12-16 Sable
  stall (issue #50, W-95). `ItemEntitiesAlwaysTick = true` restores vanilla item ticking/despawn;
  all other keys, comments and defaults come from the pinned binary; local value only. Private
  development inclusion; rights and notices remain under the blocked gate.
- **W-97 Tombstone village tag** —
  `overrides/config/openloader/packs/minea-tombstone-fixes/data/tombstone/tags/worldgen/structure/vanilla_village.json`
  replaces the `tombstone:vanilla_village` tag shipped in pinned
  `tombstone-neoforge-1.21.1-9.5.6.jar` (Modrinth `YT5K34AB`, version `e68NhQJm`, 2,520,705 bytes,
  SHA-512
  `c987d0321bf9c38107c33882c23761963c2a76bd6b24baf24b83ae846efd56d8f29ecb9bec8a80092f1624910ed10d2b7e3d07cf2dde3984524fb65d894a539c`;
  metadata All Rights Reserved), whose shipped values are the five vanilla village structures
  (`minecraft:village_desert`, `village_plains`, `village_savanna`, `village_snowy`,
  `village_taiga`), with nested tag `#minecraft:village`. `#minecraft:village` is populated by
  pinned `integrated_villages-1.4.0+1.21.1-neoforge.jar` (Modrinth `o1qh5qIF`, version `1UONxxCq`,
  4,882,325 bytes, SHA-512
  `f58e5b86b12503b29aa24e2b75ba24fa00343ecbba116b9e2b19137b16d44969f9602c8ae97c3dc728c1b3fbd612f2db35d127fed7bd462f0c422385ca2fa50a`)
  with the pack's integrated village structures, which replace vanilla villages because Integrated
  Villages sets `Disable Vanilla Villages = true` in its generated config. Tombstone 9.5.6
  `ItemSearchable.inventoryTick` runs `WorldHelper.findNearestStructure` synchronously on the
  server thread for the Villager Gift (`tombstone:villager_gift`) and Seeker Rod
  (`tombstone:seeker_rod`); searching the disabled vanilla structures never succeeds and stalls
  the tick past the watchdog (issue #53, W-97). Only the tag reference is overridden; no upstream
  code or text is bundled. Private development inclusion; rights and notices remain under the
  blocked gate.

- **W-89 TMRV / EXMI recipe-viewer workarounds** —
  `overrides/config/exmi/enable_config.json` is a minimal local EXMI switch using the pinned Extra
  Mod Integrations 1.0.3 `ExMIEnableConfig` schema (`enabledIntegrations` map, path
  `exmi/enable_config.json` under the game config directory; `ExMIEnableConfig.checkIntegration` in
  the JAR's embedded `extra-mod-integrations-core-neoforge-1.0.3+1.21.1.jar`, Modrinth `bpRHnWUb`
  version `bxgGyUjY`, 316,330 bytes, SHA-512
  `9267359eefc56bdb1eca2992cba12363f54f974f27ca2031ecb0677ba4c3bcd1d563db94dd569bbdf085a8b890cd7aa681ae6f485859051565b6a2cf50adc4c8`;
  metadata MIT). It sets `enabledIntegrations.farmersdelight = false`, the supported
  per-integration switch documented in
  [Kneelawk/extra-mod-integrations#71](https://github.com/Kneelawk/extra-mod-integrations/issues/71),
  because Farmer's Delight 1.3.4 now ships its own native EMI plugin and EXMI's embedded
  `extra-mod-integrations-farmers-delight` plugin registers the same
  `farmersdelight:cooking`/`cutting`/`decomposition` categories (duplicate EMI categories and
  recipes; issue #21). No upstream text is copied; local configuration value only. Known trade-off:
  the 13 `jei.farmersdelight.info.*` info pages contributed by that EXMI integration are dropped.
  `overrides/config/tmrv_plugins.json5` is the generated default plugin config of pinned
  TooManyRecipeViewers 0.9.4 (`toomanyrecipeviewers-0.9.4-mc.21.1.jar`, CurseForge file 9600357,
  1,843,232 bytes, SHA-512
  `09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`;
  metadata OSL-3.0; path `config/tmrv_plugins.json5` from
  `TooManyRecipeViewersMod.PLUGIN_CONFIG_FILE`) with one added `pluginPhaseOverrides` entry:
  `"thaumaturge:jei_plugin": {"onRuntimeAvailable": "SKIP"}`. Keys, values and layout were produced
  by the pinned JAR's own `TMRVPluginConfig.write` (`Zson`) serializer and re-read by its parser; the
  serializer's `//` comment lines are omitted so the file is also valid plain JSON, and only the
  listed override differs from the generated default. It silences the Thaumaturge 1.1.0
  `ThaumaturgeJEIPlugin.onRuntimeAvailable` -> `AspectJeiSync` mixin `IllegalClassLoadError`
  (issue #21). Known trade-off: `AspectJeiSync.onRuntimeAvailable` no longer runs at runtime, so
  aspect-composition knowledge gating and stack page refresh are skipped. Private development
  inclusion; distribution rights and notices remain under the blocked gate. The Modrinth-target
  projection ships a channel variant (`modrinth-overrides/config/tmrv_plugins.json5`) with an empty
  `pluginPhaseOverrides` object (generated-default layout) because Thaumaturge is split out there;
  the full pack keeps the override above.

## W-75 CBC Going Ballistic and GeckoLib animation overrides (2026-12-20)

- **CBC Going Ballistic 0.3.4 data corrections (3 files under
  `overrides/openloader/minea-recipe-fixes/data/cbc_going_ballistic/cbc_going_ballistic/`):** modified copies of
  `item_projectiles/createbigcannons.json` (1,164 bytes, SHA-256
  `177266fa8fb3f1c17c2ab668594c7185ba78308bf23c05f93a7292198cff4dc5`), `item_projectiles/cbc_at.json` (3,018 bytes,
  SHA-256 `dfb6100b832a41c2b922ef451ba4884ec24e84509cb7db2c959f33a64b0a8f48`) and
  `propellant_items/createbigcannons.json` (1,418 bytes, SHA-256
  `7a541dd841ae618609219cd96de95eef59a2a42e01eeddd6af2415486769fbee`) from pinned `cbc_going_ballistic-0.3.4.jar`
  (Modrinth project `xxaCKdq3`, version `2UBNqCiE`, 215,248 bytes, SHA-256
  `a1021fea8e742b073d96489c4db62de9a98e5fc0f6c0889a01b4cdb3b66ce1d9`, SHA-512
  `80db56797aa55c5e3b05859eaad3b6a38f72b51ac9860b45b589fed70e81b51b2d7fc051932d1a0d51773cf05ebcac668b973ee296017bbcdd2ba0a44c23827b`;
  JAR metadata license `All Rights Reserved`; no license file). Changes relative to the JAR (all other values
  match): the two `createbigcannons:autocannon_cartridge{...}` selector keys in `item_projectiles/createbigcannons.json`
  and the same two keys in `propellant_items/createbigcannons.json` regain the missing `}` before `]` so Going
  Ballistic's `ItemStackSelector`/`TagParser` accepts them (previously 4 parse ERROR lines per reload);
  `createbigcannons:grapeshot` becomes the registered `createbigcannons:bag_of_grapeshot` item id; and the four
  `cbc_at:autocannon_cartridge{...}` keys become `createbigcannons:autocannon_cartridge{...}` because CBC Advanced
  Technology 0.1.4c registers no `cbc_at:autocannon_cartridge` (only `cbc_at:heavy_autocannon_cartridge` and the
  round items). `pack.mcmeta` adds two filter entries (102 → 104) blocking the absent optional `cbc_enhanced_shells`
  `item_projectiles` (89 mappings) and `propellant_items` (5 entries) files; remove the filters and revisit mappings
  if `cbc_enhanced_shells` is added. Modified data copies for private development only; no upstream code bundled;
  rights and notices remain under W-74 and the blocked distribution gate.
- **GeckoLib animation resource pack (`overrides/config/openloader/packs/minea-geckolib-animation-fixes/`, 8 files):**
  `pack.mcmeta` (local, pack_format 34, SHA-256
  `ad5c03baba4af82901ad6fe3e22186ed14226c1d44d717b4a7533c705b7edbf3`) plus seven modified client animation JSON
  files that replace invalid values rejected by GeckoLib 4.9.6 at resource reload (8 `Unable to parse animation`
  errors in the 2026-12-20 client log). All other bytes match the pinned source JARs:
  - Born in Chaos 1.7.6 (`born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, Modrinth project `1kcHy4de`, version
    `ttcWWp3r`, 11,842,184 bytes, SHA-256
    `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, SHA-512
    `69310fffb1d60f27c75ece2bf2f6feb06f9b364cd772917544fad06cacf24b195f838c6fc3807ca8d5ae84675fb08db59179ced4d18de71b9b7d8ddabe4b0fe7`;
    JAR metadata `All Rights Reserved`; no license file):
    `assets/born_in_chaos_v1/animations/{babyskeleton,babyskeletondeamon,boneimp,scarletpersecutor}.animation.json`
    replace the invalid string vector value `"-"` with `0` in the named keyframes (`idle` tail rotation in the first
    three; `attack` right/left arm rotation in `scarletpersecutor`). SHA-256: babyskeleton/boneimp
    `fc358af3b94e8f4e9a5c7960fdf526a305b1d505e32f54e53cb87574046e58ee`, babyskeletondeamon
    `a65f074ed17eb55838657cb1f3b65a1a81746435ff662699f100c939ae4bdbda`, scarletpersecutor
    `b1dc3ff160e82244886e8fbf8d7fb3f7e25f18b9e23b48e466dae576cea84bcd`. Private-only until permission; modified
    ARR asset copy.
  - Mowzie's Mobs 1.8.2 (`mowziesmobs-1.21.1-1.8.2.jar`, Modrinth project `BFbX9xcm`, version `xgAXTl17`,
    36,042,925 bytes, SHA-256 `b8e7e39fb6430326de7fbb193db56588ee8bd04d0054527924fe588f37131e4f`, SHA-512
    `ab10d2f759df613d5094bac26c5a8bbe144786699018f7e4ae027fc4a86632aa7f96206f2c8be9970338eadef42539614a19b41d0d70b6216c3ed1c4c4421f0a`;
    JAR metadata `custom`/`LicenseRef-Mowzies-Mobs-License`; no license file):
    `assets/mowziesmobs/animations/elokosa.animation.json` (1,305,350 bytes, SHA-256
    `ef9cfcd6f5c414f227ee45868a183b4aaba8334e2cced655496bcb5c2fb30854`) replaces the three `NaN` tokens in the
    `attack_single` tuft rotation expressions with `0`; `assets/mowziesmobs/animations/umvuthi.animation.json`
    (183,336 bytes, SHA-256 `dd065a60e9934eac4991eb352937298feea4a161508ec694a8b7c95ca8eb234d`) replaces the four `NaN`
    tokens in the `supernova` ring rotation expressions with `0`. Private-only until permission; modified
    custom-licensed asset copy.
  - Theurgy 1.80.1 (`theurgy-1.21.1-neoforge-1.80.1.jar`, Modrinth project `uOVMgoil`, version `mb96yKO6`,
    5,326,179 bytes, SHA-256 `961f7d8ff01c53f8e5d5df3d2c63c694030ac0d73b81b08fef1d7ac8e4e65863`, SHA-512
    `b0cfcc1cc563864c024ad5b407e239975cfae92214ce9932fe3768d4c39b7ac11688e7d6ac49ce996410b0df744ea8b65ffe83b35360699524ff7d420a3aa995`;
    JAR metadata `MIT AND CC-BY-4.0`, credits link `https://github.com/klikli-dev/theurgy#licensing`):
    `assets/theurgy/animations/calcination_oven.animation.json` (16,372 bytes, SHA-256
    `636af3db31675351082eaa521b3e8bf0d62e56d39cd75fbbc59ad963a3501bd7`) replaces the 12
    `["easeInOutQuint", "easeInOutQuint", "easeInOutQuint"]` position/rotation vectors in
    `animation.calcination_oven.start` and `animation.calcination_oven.stop` with `[0, 0, 0]`, leaving the valid
    `easing` fields and all other animations unchanged. Preserve attribution/license terms for this MIT/CC-BY-4.0
    asset before distribution.
  Private development inclusion; distribution rights, notices and changed-asset review remain under W-74 and the
  blocked distribution gate.

## External download pins: Modrinth-first host replacements (2026-12-21)

Modrinth `.mrpack` upload validation only allows `cdn.modrinth.com`, `github.com`,
`raw.githubusercontent.com` and `gitlab.com` download hosts (3xx redirects are followed;
URIs must not contain unencoded spaces or other illegal RFC 3986 characters). The eight
external pins below were moved from `edge.forgecdn.net` to an official allowed-host copy
of the **same bytes**: `path`, `side`, `fileSize`, SHA-1 and SHA-512 in
[pakku/full-source/export-pins.json](../pakku/full-source/export-pins.json) are unchanged.
Each replacement URL was downloaded and hash-verified; GitHub release asset URLs
302-redirect to GitHub's release-asset CDN (observed `release-assets.githubusercontent.com`)
and the three MrCrayfish release assets carry a `-signed` filename while the mrpack
destination `path` keeps its prior filename.

- `mods/KineticGrip-1.21.1-1.0.5.jar` — 249,838 bytes, SHA-512 `2a7b40f9…2ea5d8bd6f`;
  official Modrinth file (project `6u6JD0DQ`, version `8cMJMOuM`, version 1.0.5):
  `https://cdn.modrinth.com/data/6u6JD0DQ/versions/8cMJMOuM/KineticGrip-1.21.1-1.0.5.jar`
  (was `https://edge.forgecdn.net/files/8265/245/KineticGrip-1.21.1-1.0.5.jar`).
- `mods/ballastmod-0.1.1.jar` — 30,381 bytes, SHA-512 `9b1aede6…3bf18acb`; official
  Modrinth file (project `5ypXYrfG`, version `XzlV3NlT`, version 0.1.1):
  `https://cdn.modrinth.com/data/5ypXYrfG/versions/XzlV3NlT/ballastmod-0.1.1.jar`
  (was `https://edge.forgecdn.net/files/8870/309/ballastmod-0.1.1.jar`).
- `mods/ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar` — 223,299 bytes, SHA-512
  `3f88a8f1…887407cd`; official Modrinth file (project `5IIKsxiL`, version `KM1ZKFXI`,
  version 4.07-1.21.1):
  `https://cdn.modrinth.com/data/5IIKsxiL/versions/KM1ZKFXI/ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar`
  (was `https://edge.forgecdn.net/files/10188/149/ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar`).
- `mods/createoxidized-neoforge-1.21.1-1.0.0.jar` — 819,014 bytes, SHA-512
  `d3f01a3b…51d8ddc3`; official Modrinth file (project `UPyGFGkG`, version `DwIGzdFq`,
  version 1.0.0):
  `https://cdn.modrinth.com/data/UPyGFGkG/versions/DwIGzdFq/createoxidized-neoforge-1.21.1-1.0.0.jar`
  (was `https://edge.forgecdn.net/files/9682/933/createoxidized-neoforge-1.21.1-1.0.0.jar`).
- `mods/configured-neoforge-1.21.1-2.6.3.jar` — 428,793 bytes, SHA-512
  `1e5037fc…8dea203`; official MrCrayfish/Configured GitHub release asset (tag
  `v1.21.1-2.6.3`, asset `configured-neoforge-1.21.1-2.6.3-signed.jar`):
  `https://github.com/MrCrayfish/Configured/releases/download/v1.21.1-2.6.3/configured-neoforge-1.21.1-2.6.3-signed.jar`
  (was `https://edge.forgecdn.net/files/7276/577/configured-neoforge-1.21.1-2.6.3.jar`).
- `mods/framework-neoforge-1.21.1-0.13.11.jar` — 387,334 bytes, SHA-512
  `bcc662c5…9f27551`; official MrCrayfish/Framework GitHub release asset (tag
  `v1.21.1-0.13.11`, asset `framework-neoforge-1.21.1-0.13.11-signed.jar`):
  `https://github.com/MrCrayfish/Framework/releases/download/v1.21.1-0.13.11/framework-neoforge-1.21.1-0.13.11-signed.jar`
  (was `https://edge.forgecdn.net/files/7530/361/framework-neoforge-1.21.1-0.13.11.jar`).
- `mods/cosmeticarmorreworked-1.21.1-v1-neoforge.jar` — 92,722 bytes, SHA-512
  `0bfae464…8e9a4b8b318`; official zlainsama/CosmeticArmorReworked GitHub release asset
  (tag `1.21.1-v1-neoforge`):
  `https://github.com/zlainsama/CosmeticArmorReworked/releases/download/1.21.1-v1-neoforge/cosmeticarmorreworked-1.21.1-v1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/5610/814/cosmeticarmorreworked-1.21.1-v1-neoforge.jar`).
- `mods/goblintraders-neoforge-1.21.1-1.11.2.jar` — 462,245 bytes, SHA-512
  `020a4c81…5ac27d83`; official MrCrayfish/GoblinTraders GitHub release asset (tag
  `v1.21.1-1.11.2`, asset `goblintraders-neoforge-1.21.1-1.11.2-signed.jar`):
  `https://github.com/MrCrayfish/GoblinTraders/releases/download/v1.21.1-1.11.2/goblintraders-neoforge-1.21.1-1.11.2-signed.jar`
  (was `https://edge.forgecdn.net/files/6427/515/goblintraders-neoforge-1.21.1-1.11.2.jar`).

Remaining `edge.forgecdn.net` external pins after this commit: see the 2026-12-21 follow-up
section below (28 permitted-licence pins moved to the owner-authorized public mirror release,
two official GitHub release pins accepted, TMRV 0.9.4 moved to its mirror; 16
All-Rights-Reserved/restricted/unknown-terms pins stay unchanged on `edge.forgecdn.net` and are
in the 21-pin `modrinth_split` list together with 5 dependent add-ons, see the 2026-12-22
split-closure section below).

## External download pins: TMRV 0.9.4 allowed-host mirror (2026-12-21, #23)

Owner decision 2026-12-21 authorized a public GitHub mirror release of the unmodified
TooManyRecipeViewers Updated 0.9.4 JAR. Published at
`https://github.com/Hellfrosted/tmrv-0.9.4-mirror/releases/tag/tmrv-0.9.4` (repo
`Hellfrosted/tmrv-0.9.4-mirror`, PUBLIC), tag `tmrv-0.9.4`. The pin in
[pakku/full-source/export-pins.json](../pakku/full-source/export-pins.json) now uses
`https://github.com/Hellfrosted/tmrv-0.9.4-mirror/releases/download/tmrv-0.9.4/toomanyrecipeviewers-0.9.4-mc.21.1.jar`;
`path`, `side`, `fileSize` (1,843,232), SHA-1 `b0f5b0a8defeb63528f048c9071d1e8e628acdc0` and
SHA-512 `09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`
are unchanged; the public URL was downloaded without credentials and hash-verified (SHA-256
`3f21c92821e80c4a27ede1d33dba8d655b240cf7d981448a7c2d8173b61f2e02`, byte-identical to CurseForge
file 9600357 and the maintainer Forgejo `release/0.9.4` asset).

Release assets and OSL-3.0 notice/source compliance (also copied into the repo `main` branch):
unmodified JAR; `toomanyrecipeviewers-0.9.4+mc.21.1-sources.tar.gz` (`git archive` of tag
`release/0.9.4` = commit `9b5610c960d47fb465cc26c158553e1c99da8821`, SHA-256
`20958bb085083a5e61d56589fd47c6569ba90a1a1a601fc3663d72c255b2df03`); `TMRV-0.9.4-OSL-3.0-NOTICE.md`
(written source offer + component notices: JEI 19.70.0.469 MIT, EMI 1.1.24+1.21.1 MIT, LibNolij
0.6.0-dev.2 OSL-3.0, ZSON 0.6.0-dev.4 OSL-3.0, MezzConfig 0.5.12 MIT); `LICENSE-TMRV-OSL-3.0.txt`;
`SHA256SUMS`; `SHA512SUMS`; `RELEASE-BODY.md` (repo README). The fork is not made or endorsed by
the original authors and this mirror is not affiliated with either. Registry rows
(`research/mod-registry.csv`, `research/pack-mods.csv`) now record `source=github`, `project_id=''`,
`version_pin='GH tmrv-0.9.4'`. Asset hashes: NOTICE SHA-256
`599aac2e5c6e546df9cd3fe1c84554ef5538c409b137d259b969ad4121e6a5f7`; OSL-3.0 text SHA-256
`be4741d827008446e5e8bf9ee42f9e57b57245b6aed260fbdaf00ffebe958fb7`; source archive SHA-512
`6111eaf5403332f62cf9fce6660bb099bf85d56abbc97bb0263f47a4c9d3facda454c916306c75343687596cdef220ec36bbd7cdd6a9dba617a44afab37611db`.

## External download pins: permitted-licence CurseForge mirror (2026-12-21, #25)

Owner decision 2026-12-21: mirror the permissive-licence CurseForge CDN pins to a public
allowed-host mirror with exact bytes and notice/source compliance; split All-Rights-Reserved or
unknown-terms pins out of the Modrinth-target pack (no publisher contact). Published release:
`https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/tag/pins-2026-12-21` (repo
`Hellfrosted/mineaeronatics-pin-mirror`, PUBLIC), with `README.md`, `NOTICES.md`,
`SOURCE-OFFER.md`, `SHA256SUMS`, `SHA512SUMS`, the standard licence texts and every embedded
licence/notice file listed below. Each mirrored URL was downloaded without credentials and
verified for size, SHA-1, SHA-512 and SHA-256 against the prior CurseForge pin; no byte was
changed and `path`, `side`, `fileSize`, SHA-1 and SHA-512 in `export-pins.json` are identical to
the CurseForge pin. All 28 registry rows now record `source=github`, `project_id=''`,
`version_pin='GH mirror pins-2026-12-21'`.


- `mods/absolute_kinematics-1.0.1.jar` — 255,396 bytes, SHA-512 `ff89f5e8…0394c168b195`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/absolute_kinematics-1.0.1.jar`
  (was `https://edge.forgecdn.net/files/8511/680/absolute_kinematics-1.0.1.jar`); source/upstream https://github.com/RCXcrafter/Absolute-Kinematics.
- `mods/aerowarptics-1.4.0.jar` — 3,941,786 bytes, SHA-512 `cb21c517…f599bd99db3d`; licence **CC-BY-NC-SA-4.0**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/aerowarptics-1.4.0.jar`
  (was `https://edge.forgecdn.net/files/9953/657/aerowarptics-1.4.0.jar`); source/upstream https://github.com/ICEconchy/Aerowarptics.
- `mods/alltheleaks-1.1.16-1.21.1-neoforge.jar` — 573,753 bytes, SHA-512 `75e89a56…5b39b086faa9`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/alltheleaks-1.1.16-1.21.1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/9498/307/alltheleaks-1.1.16-1.21.1-neoforge.jar`); source/upstream https://github.com/pietro-lopes/AllTheLeaks; MixinSquared 0.3.3 (`META-INF/jarjar/mixinsquared-neoforge-0.3.3.jar`) — MIT, Copyright (c) 2023-present Bawnorton and 2022-present LlamaLad7..
- `mods/boids-1.21.1-NeoForge-2.0.1.jar` — 72,170 bytes, SHA-512 `33f9a103…a16b01dc667d`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/boids-1.21.1-NeoForge-2.0.1.jar`
  (was `https://edge.forgecdn.net/files/10419/380/boids-1.21.1-NeoForge-2.0.1.jar`); upstream https://www.curseforge.com/projects/10419380.
- `mods/cgs-aeronautics-compat-1.1.0.jar` — 57,555 bytes, SHA-512 `665579da…3b14be3580dc`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/cgs-aeronautics-compat-1.1.0.jar`
  (was `https://edge.forgecdn.net/files/9410/969/cgs-aeronautics-compat-1.1.0.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/create-gunsmithing-aeronautics-combat; Sable Companion Common 1.21.1-1.6.0 (`META-INF/jarjar/sable-companion-common-1.21.1-1.6.0.jar`) — MIT, Copyright (c) 2026 RyanHCode..
- `mods/cosmonautics-asteroid-config-1.2.1.jar` — 37,402 bytes, SHA-512 `99750e24…890cd16db926`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/cosmonautics-asteroid-config-1.2.1.jar`
  (was `https://edge.forgecdn.net/files/10248/556/cosmonautics-asteroid-config-1.2.1.jar`); upstream https://www.curseforge.com/projects/10248556.
- `mods/create-easy-schematics-1.0.0.jar` — 616,533 bytes, SHA-512 `a0b00ff4…81b7395d5c0f`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/create-easy-schematics-1.0.0.jar`
  (was `https://edge.forgecdn.net/files/10139/823/create-easy-schematics-1.0.0.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/create-easy-schematics; Apache Commons Imaging 1.0.0-alpha5/3.12.0 imageio modules (unmodified nested JARs `META-INF/jarjar/common-image-3.12.0.jar`, `common-io`, `common-lang`, `imageio-core`, `imageio-metadata`, `imageio-webp`) — Apache-2.0..
- `mods/create-odometer-neoforge-1.21.1-1.2.0.jar` — 121,952 bytes, SHA-512 `5df36464…b04a9220f863`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/create-odometer-neoforge-1.21.1-1.2.0.jar`
  (was `https://edge.forgecdn.net/files/9140/856/create-odometer-neoforge-1.21.1-1.2.0.jar`); source/upstream https://github.com/diggydwarff/create-odometer.
- `mods/create_more_envelopes-10.0.0-neoforge-1.21.1.jar` — 172,851 bytes, SHA-512 `6c808a68…635fd612621b`; licence **MIT License**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/create_more_envelopes-10.0.0-neoforge-1.21.1.jar`
  (was `https://edge.forgecdn.net/files/9208/985/create_more_envelopes-10.0.0-neoforge-1.21.1.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-more-envelopes.
- `mods/Create_Step_Up-1.21.1-0.3.4.jar` — 1,756,393 bytes, SHA-512 `d1c5eb5c…8e7cedd2e832`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/Create_Step_Up-1.21.1-0.3.4.jar`
  (was `https://edge.forgecdn.net/files/10115/132/Create_Step_Up-1.21.1-0.3.4.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/create-step-up; embedded licence file attached as `Create_Step_Up-1.21.1-0.3.4-LICENSE.txt`.
- `mods/createlightworks-neoforge-1.21.1-1.3.0.jar` — 777,290 bytes, SHA-512 `471f59ef…c8dbf1055916`; licence **PolyForm-Shield-1.0.0 (+ Required Notice; additional permission 1 allows unmodified distribution in modpacks)**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/createlightworks-neoforge-1.21.1-1.3.0.jar`
  (was `https://edge.forgecdn.net/files/10255/271/createlightworks-neoforge-1.21.1-1.3.0.jar`); source/upstream https://github.com/Goldsk1n/CreateLightworks; embedded licence file attached as `createlightworks-neoforge-1.21.1-1.3.0-LICENSE_lightworks.txt`; Sable Companion Common 1.21.1-1.4.2 (`META-INF/jarjar/sable-companion-common-1.21.1-1.4.2.jar`) — Sable PolyForm Shield 1.0.0 (Copyright RyanHCode; see Sable-PolyForm-Shield-1.0.0.txt)..
- `mods/createpropellers-0.4.0.jar` — 620,382 bytes, SHA-512 `c4960c51…426430408a8c`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/createpropellers-0.4.0.jar`
  (was `https://edge.forgecdn.net/files/9312/964/createpropellers-0.4.0.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/create-propeller.
- `mods/Delightful-Backport-1.0-1.21.1-neoforge.jar` — 28,449 bytes, SHA-512 `6b172a56…46278d8ebfbc`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/Delightful-Backport-1.0-1.21.1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/8392/795/Delightful-Backport-1.0-1.21.1-neoforge.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/vanillabackport-x-farmers-delight-compat.
- `mods/doespotatotick-1.21.1-5.6.4.jar` — 46,635 bytes, SHA-512 `ca7c65db…1b5237361136`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/doespotatotick-1.21.1-5.6.4.jar`
  (was `https://edge.forgecdn.net/files/8405/504/doespotatotick-1.21.1-5.6.4.jar`); source/upstream https://github.com/MCTeamPotato/DoesPotatoTick.
- `mods/duplicationless-1.21.1-1.2.1.jar` — 230,919 bytes, SHA-512 `573d84a6…cd5e1caded8a`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/duplicationless-1.21.1-1.2.1.jar`
  (was `https://edge.forgecdn.net/files/8646/414/duplicationless-1.21.1-1.2.1.jar`); source/upstream https://github.com/MCTeamPotato/Duplicationless.
- `mods/expandability-12.0.0.jar` — 44,765 bytes, SHA-512 `f6a13c85…56a7ee1a806b`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/expandability-12.0.0.jar`
  (was `https://edge.forgecdn.net/files/5428/824/expandability-12.0.0.jar`); source/upstream https://github.com/florensie/ExpandAbility.
- `mods/kubejstweaks-1.0.7.jar` — 421,343 bytes, SHA-512 `731b649d…8948de9964a8`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/kubejstweaks-1.0.7.jar`
  (was `https://edge.forgecdn.net/files/9360/127/kubejstweaks-1.0.7.jar`); source/upstream https://github.com/pietro-lopes/KubeJSTweaks; MixinSquared 0.3.3 (`META-INF/jarjar/mixinsquared-neoforge-0.3.3.jar`) — MIT, Copyright (c) 2023-present Bawnorton and 2022-present LlamaLad7..
- `mods/maps3d_1.2.5-1.21.1-neoforge.jar` — 198,869 bytes, SHA-512 `e962ad24…658054de96ac`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/maps3d_1.2.5-1.21.1-neoforge.jar`
  (was `https://edge.forgecdn.net/files/10086/89/maps3d_1.2.5-1.21.1-neoforge.jar`); upstream https://www.curseforge.com/projects/1008689; embedded licence file attached as `maps3d_1.2.5-1.21.1-neoforge-LICENSE_3d-maps.txt`.
- `mods/MecanumWheels-1.21.1-1.0.2.jar` — 3,191,896 bytes, SHA-512 `9231c973…198f8e494e20`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/MecanumWheels-1.21.1-1.0.2.jar`
  (was `https://edge.forgecdn.net/files/9373/137/MecanumWheels-1.21.1-1.0.2.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/aeronautics-mecanumwheels.
- `mods/nomadictents-21.1.0.jar` — 702,008 bytes, SHA-512 `a1d48bb3…9e8e25491f47`; licence **GPL-3.0-or-later**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/nomadictents-21.1.0.jar`
  (was `https://edge.forgecdn.net/files/7401/669/nomadictents-21.1.0.jar`); source/upstream https://github.com/skyjay1/Nomadic-Tents; Infiniverse 1.21-2.0.1.0 (`META-INF/jarjar/infiniverse-1.21-2.0.1.0.jar`) — MIT License..
- `mods/observerlib-1.10.3.jar` — 114,651 bytes, SHA-512 `64c4f94f…f5c52dafcd34`; licence **LGPL-3.0**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/observerlib-1.10.3.jar`
  (was `https://edge.forgecdn.net/files/8726/128/observerlib-1.10.3.jar`); source/upstream https://github.com/HellFirePvP/ObserverLib.
- `mods/overloadedarmorbar-neoforge-1.21-2.jar` — 22,307 bytes, SHA-512 `c68b66a2…81d75e0a8f57`; licence **CC0-1.0**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/overloadedarmorbar-neoforge-1.21-2.jar`
  (was `https://edge.forgecdn.net/files/5537/850/overloadedarmorbar-neoforge-1.21-2.jar`); source/upstream https://github.com/Tfarcenim/OverloadedArmorBar; embedded licence file attached as `overloadedarmorbar-neoforge-1.21-2-LICENSE_OverloadedArmorBar.txt`.
- `mods/ruminate-0.7.1.jar` — 138,355 bytes, SHA-512 `d656b959…61559b496943`; licence **GPL-3.0-only**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/ruminate-0.7.1.jar`
  (was `https://edge.forgecdn.net/files/10248/201/ruminate-0.7.1.jar`); source/upstream https://github.com/multyfora/ruminate-1.21.1; embedded licence file attached as `ruminate-0.7.1-LICENSE.txt`.
- `mods/shtreimel-neoforge-1.21.1-0.7.0.jar` — 494,360 bytes, SHA-512 `8707a536…81d1567eb71d`; licence **MIT**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/shtreimel-neoforge-1.21.1-0.7.0.jar`
  (was `https://edge.forgecdn.net/files/9350/960/shtreimel-neoforge-1.21.1-0.7.0.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/shtreimel-sable-server-utility.
- `mods/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.1.jar` — 25,872,399 bytes, SHA-512 `fb241753…6899bf1dc72f`; licence **MIT License**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.1.jar`
  (was `https://edge.forgecdn.net/files/10218/974/SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.1.jar`); source/upstream https://github.com/MacatMovie/SkyLands-Reimagined.
- `mods/solcarrot-1.21.1-1.16.6.jar` — 105,355 bytes, SHA-512 `41a98cbc…62f41f7289b3`; licence **LGPL-2.1**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/solcarrot-1.21.1-1.16.6.jar`
  (was `https://edge.forgecdn.net/files/7374/98/solcarrot-1.21.1-1.16.6.jar`); source/upstream https://github.com/Cazsius/Spice-of-Life-Carrot-Edition.
- `mods/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar` — 527,044 bytes, SHA-512 `da21cc4f…0fbfacbd62d9`; licence **Apache-2.0**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar`
  (was `https://edge.forgecdn.net/files/10342/544/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar`); upstream https://www.curseforge.com/minecraft/mc-mods/thaumaturge-optimization; embedded licence file attached as `ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1-LICENSE.txt`.
- `mods/yammo-1.0.6.jar` — 44,539 bytes, SHA-512 `91ecb8f7…37f81918f0b3`; licence **LGPL-3.0**; mirrored at
  `https://github.com/Hellfrosted/mineaeronatics-pin-mirror/releases/download/pins-2026-12-21/yammo-1.0.6.jar`
  (was `https://edge.forgecdn.net/files/7372/662/yammo-1.0.6.jar`); source/upstream https://github.com/Judiraal/yamo.

Nested third-party components inside these unmodified JARs and their notices: MixinSquared 0.3.3
(MIT; AllTheLeaks, KubeJS Tweaks); Sable Companion Common 1.21.1-1.6.0 (MIT; Create: Gunsmithing
Aeronautics Combat) and 1.21.1-1.4.2 (Sable PolyForm Shield 1.0.0; Create: Lightworks, Required
Notice `Copyright (c) 2026 GoldskinMC`); Infiniverse 1.21-2.0.1.0 (MIT; Nomadic Tents); Apache
Commons Imaging 3.12.0 modules (Apache-2.0; Create: Easy Schematics). Copyleft written source
offers (Nomadic Tents GPL-3.0-or-later, Ruminate GPL-3.0-only, Spice of Life LGPL-2.1, ObserverLib
LGPL-3.0, YAMO LGPL-3.0) are recorded per item in the release `SOURCE-OFFER.md` and point at the
public upstream repositories. Create: Lightworks 1.3.0 is PolyForm Shield 1.0.0 with the upstream
Required Notice and Additional Permission 1 (unmodified distribution inside public/private
modpacks and on servers); it is mirrored unchanged with the notice and full licence text.
AeroWarptics 1.4.0 is CC-BY-NC-SA-4.0 (attribution, non-commercial, share-alike on adaptations).

### Official GitHub release pins accepted (2026-12-21)

- `mods/reggadium-neoforge-1.21.1-1.3-beta.jar` (Reggadium, CLIENT, LGPL-3.0): moved from
  `https://edge.forgecdn.net/files/9401/116/reggadium-neoforge-1.21.1-1.3-beta.jar` to the
  official GitHub release `https://github.com/Reggarfgod/Reggadium/releases/download/v1.3-beta/reggadium-neoforge-1.21.1-1.3-beta.jar`
  (tag `v1.3-beta`). New exact bytes: 1,221,330 bytes (was 1,221,335), SHA-1
  `6b23acdce499f7a10a268d318bd137350158f9c1`, SHA-512
  `edb427bc05aefb84d27918cb350c27b26b6eb4a05158d51b93fcc9c54e3adacedf5b25c8b759b78ad2a23445edd14ce7b7bdc7b051cd6a02801ce8129d1ecf51`,
  SHA-256 `20488844c2c97eb48c5c8fa02dcef66095c145f48428583b6816d49716feecf7`; the 5-byte
  difference from CurseForge 9401116 is LF vs CRLF in `reggadium.neoforge.mixins.json` (same
  version 1.3-beta). Registry rows: `source=github`, `project_id=''`, `version_pin='GH v1.3-beta'`.
- `mods/planetary_expansion-1.0.5.jar` (Cosmonautics: Planetary Expansion, BOTH, GPL-3.0-or-later):
  renamed from `mods/planetary_expansion-1.0.5.2.jar` and moved from `https://edge.forgecdn.net/files/10320/650/planetary_expansion-1.0.5.2.jar`
  to the official GitHub release `https://github.com/Antme08s/planetary_expansion/releases/download/v1.0.5/planetary_expansion-1.0.5.jar`
  (tag `v1.0.5`, older than the CF beta 1.0.5.2), accepted by the owner with re-test. New exact
  bytes: 7,260,994 bytes (was 7,270,210), SHA-1 `1b644bed087677b97758e9c2e63327f0b2f7b213`,
  SHA-512 `dc01c2b5e0702ca2b27b0cf707899730fc12bc3a63da51f112ace8862b3b3e0608de1131f580f090105dffb8c8dbeadb9200fe89d7440aef8c44efd661729630`,
  SHA-256 `ca8edf2f7677405cd279f8a072d38931a9d8699b167f85464a86076f557a0df2`. Registry rows:
  `source=github`, `project_id=''`, `version_pin='GH v1.0.5'`.

## Modrinth-channel split-closure overrides (2026-12-22, #25 owner decision)

- **Channel-only override mechanism:** `pakku/full-source/export-pins.json` adds
  `modrinth_overrides` (game-relative paths whose tracked content lives in
  `modrinth-overrides/`, mirrored privately at `.pakku/modrinth-overrides/` and checksummed in
  `overrides.sha256`) and `modrinth_override_removals` (base override paths omitted from the
  projected pair). `pakku/project-exports.py --modrinth-target` overlays the tracked files and
  applies the removals to both projected MRPACKs only; the default full pair keeps every shared
  override and the full mod set, so its content/behaviour is unchanged.
- **Projected-only OpenLoader pack** (`modrinth-overrides/config/openloader/packs/minea-modrinth-fixes/`,
  5 files): `pack.mcmeta` (local, 48, 4 loot-table path filters) plus modified copies of 4
  `data/minecraft/loot_table/chests/trial_chambers/` tables from pinned
  `NotEnoughTrials-1.21-v7.1-Neoforge.jar` (Modrinth project `1W5PhsYU`, version `SNODe0Gr`,
  11,005,100 bytes, SHA-512
  `b631c35c035f41a397dac67f0a1446965f69608280c976a2e2638f4acf9edd6612d6ed1f56b9827f1964ace6dcdae3c7bf2227b675127c5db4fe44beed5284fb`;
  mods.toml `All Rights Reserved`). The copies drop only references to 4 provider loot tables
  supplied by the omitted split `VanillaBackportXNET` (`minecraft:providers/resin_clump` from
  `special.json`/`special_vertical.json` — those dead pools are removed — and
  `minecraft:providers/copper_axe`/`copper_pickaxe` from inline tables in `supplies.json` and
  `minecraft:providers/razor_tip` from `vault/ominous/special_book.json`) so the projected pack
  adds no unknown-loot-table validation warnings; every remaining table content matches the pinned
  mod source. Modified ARR copies for private development only; restrictive terms need review
  before publication.
- **Projected TMRV config variant** (`modrinth-overrides/config/tmrv_plugins.json5`) — generated
  default layout with empty `pluginPhaseOverrides` (no `thaumaturge:jei_plugin` override) as
  recorded in the W-89 section above.
- **Projected removal** (`modrinth_override_removals: ["config/thaumaturge-common.toml"]`) — the
  non-default `energizedNodeVisPerPoint = 7.5` config (mod default 6.0) stays in the full pack,
  where Thaumaturge is loaded; it is omitted only from the projected pair, where the mod is split
  out.

### Split-out list in `export-pins.json` `modrinth_split` (21 pins, owner decision 2026-12-22)

The first 16 pins below declare All-Rights-Reserved, custom-restricted, unknown terms, or a licence
whose source obligation cannot be met; they are **not** mirrored and stay on `edge.forgecdn.net`
unchanged. The owner-approved 2026-12-22 split closure adds the 5 kept add-ons that declare hard
required dependencies on split mods (`astralsorcery` or `thaumaturge`), preserving the minimal
transitive loadability closure: 4 are GitHub-pinned and 1 is in the allowed-host pin mirror (not
CF-only). All 21 are omitted only from the `--modrinth-target` projection; the full private pack
keeps every pin unchanged. Mechanism and verification are recorded in
[research/distribution.md](../research/distribution.md) and issue #25. No publisher was contacted.

- `mods/AstralSorcery-2.0.3.59.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/AstralSorceryKJS-2101.1.1-NeoForge.jar` — GPL-3.0-only (KubeJS Astral Sorcery add-on, GitHub NadienDevMC release `v2101.1.1-build.10`); split because it hard-requires `astralsorcery`.
- `mods/as_jei_fix-neoforge-1.21.1-1.0.3.jar` — MIT (Astral Sorcery JEI Fix, GitHub hydrogenfluoride233 release `v1.0.3`); split because it hard-requires `astralsorcery`.
- `mods/CA_Ship_Front_Decorations_1.21.1(v.1.2).jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/Cca-2.3.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/FarmersStructures-1.0.6-1.21.1_neoforge.jar` — All Rights Reserved (mods.toml `license="All Right Reserved"`).
- `mods/VanillaBackportXNET-1.21-v2.0.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/aeronautical_explorations-1.0.3-neoforge-1.21.1.jar` — Not specified / unknown terms (mods.toml `license="Not specified"` (MCreator)).
- `mods/casters_gauntlet-1.21.1-1.3.0.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/cbcaeronauticsmissiles-0.2.1.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/createsky-0.1.2.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/sta-0.7.1.jar` — Custom split license: code GPL-3.0, assets All Rights Reserved (embedded LICENSE splits code GPL-3.0 from ARR assets; binary redistribution of ARR assets not permitted).
- `mods/thaumaturge-1.21.1-NeoForge-1.1.1.jar` — Custom ARR (prohibits publishing/distributing builds) (embedded LICENSE: "All rights reserved"; summary forbids distributing builds).
- `mods/ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar` — Apache-2.0 (allowed-host pin mirror `pins-2026-12-21`); split because it hard-requires `thaumaturge`.
- `mods/thaumaturgeadditions-1.2.5-NeoForge-1.21.1.jar` — LGPL-3.0 (Thaumaturge Additions, GitHub Black-Moss release `v1.2.5-NeoForge-1.21.1`); split because it hard-requires `thaumaturge`.
- `mods/thaumaturgetweaks-2.2.0-NeoForge-1.21.1.jar` — LGPL-3.0 (Thaumaturge Tweaks, GitHub Black-Moss release `v2.2.0-NeoForge-1.21.1`); split because it hard-requires `thaumaturge`.
- `mods/thaumaturge_tinkerer-1.21.1-0.5.jar` — All Rights Reserved + CC-BY-NC-3.0 legacy portions (mods.toml LGPL label mismatch) (mods.toml says LGPL v3 but embedded META-INF/LICENSE says All Rights Reserved + CC-BY-NC 3.0).
- `mods/thaumic_aeronautics-1.21.1-1.1.0.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/thaumicbases-3.6.023.5-1.21.1.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).
- `mods/tryitout-neoforge-0.3.0-beta.jar` — MPL-2.0 but no available corresponding source (source obligation not satisfiable) (mods.toml license MPL-2.0; issueTrackerURL github.com/Horizzon9/tryitout returns 404; no public source repo found).
- `mods/visual_keybinder-1.21.1-0.1.13-neoforge.jar` — All Rights Reserved (mods.toml `license="All Rights Reserved"`).

## Runnable server ZIP bundled-JAR inventory (2026-12-21 refreshed, #25 inventory)

The refreshed W-74 inventory (per-JAR evidence in `/var/opencode-tmp/issue25-w74/jar_inventory.tsv`
and `inventory_summary.txt`, baseline HEAD `0a4af8c` / W-97 tree `352690a`) supersedes the earlier
2026-12-18 counts (598 server JARs, 254 nested entries, 71 undocumented nested entries, 432
tracked overrides). A runnable `server.zip` bundles **580 JARs** = 576 pinned external
downloads (516 `cdn.modrinth.com`, 52 `edge.forgecdn.net`, 8 `github.com`) + 4 embedded override
JARs (Alternate Current, mineaero-core 0.1.3, MagicLib, Tailcraft). JAR metadata inspection found
370 standard-label, 151 All-Rights-Reserved, 32 other restrictive/custom and 25 CC-family JARs;
2 lack metadata (`kotlinforforge-5.13.0-all.jar`, `mezz_config-1.21.1-neoforge-0.7.5-standalone.jar`);
404 have no license/notice-named file and 119 distinct raw license labels occur. 102 outer JARs
embed **243 nested JAR entries**, of which **66** contain neither mod metadata nor a license/notice
file (e.g. Kotlin libs, tabtps Adventure/Configurate, YACL imageio/gson/jankson, owo-lib, c2me
asyncutil/exp4j/jctools, cobalt/jzlib, snakeyaml); `libraries/` adds 102 NeoForge/Minecraft
classpath entries (94 JARs, 5 txt mappings/args, 2 cache markers, 1 zip) that are not individually
reviewed. Tracked data at the refreshed baseline was 626 client MRPACK references (562 pinned
projects = 558 MOD + 3 resource packs + 1 shader, plus 64 external pins), 863 tracked override
files at `0a4af8c` (876 at `f2d6d17`; now 875 after removing the two-file Lithosphere merge pack
and tracking `mods_optimizer/mods-database-override.json`), 4 client-only overrides, 2
defaultconfigs and 12 license/notice files before this cleanup (33 tracked files in `licenses/`
after: see `licenses/`). **W-74 cleanup reconciliation:** the stale removed-mod
`GLA-LICENSE.txt` and `Slipstream-MIT.txt` files were dropped from the private
`mineaeronatics-licenses/` input and `overrides.sha256` (they were already removed from tracked
`licenses/`); the private untracked `config/mods_optimizer/mods-database-override.json` is now a
tracked override with matching hash. This inventory is evidence for review, not permission to
redistribute any given JAR; exact rights for every bundled JAR, copied override and nested library
remain under the release gate, and owner policy keeps the server ZIP private-only pending the
separate W-74 feasibility draft.
