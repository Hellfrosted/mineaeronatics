# Create: Connected material: AGPL-3.0 notice and corresponding-source offer

This notice accompanies the Create: Connected material copied or adapted into
Mineaeronatics (16 loot tables and one generated config). On 2026-12-21 the
pack owner accepted AGPL-3.0 scope for this material and directed that it be
kept with the required notice and corresponding-source offer.

## Work and license

- Upstream project: [Create: Connected](https://modrinth.com/mod/create-connected)
  by hlysine, Modrinth project `Vg5TIO6d`, version `nu0SRAzo` (1.3.4 for
  Minecraft 1.21.1 NeoForge).
- Pinned JAR: `create_connected-1.3.4-mc1.21.1.jar`, SHA-256
  `3b270005503a0bad5912d20e58414e1e627cc394bb0bf34f9dd07c4bc2116ffe`, SHA-512
  `05dd0871ae5813b4cc395be5a667e93ffd85e50a86543744331257dd65ea9ba3b801486c557d1687bf114fe446e5265ab10fce606c499f25b313d8af561641f4`.
- Upstream source tag: commit
  `741c951e7207db902ea18c83af9aa75870a2d833`, source tree
  <https://github.com/hlysine/create_connected/tree/741c951e7207db902ea18c83af9aa75870a2d833>
  and archive
  <https://github.com/hlysine/create_connected/archive/741c951e7207db902ea18c83af9aa75870a2d833.tar.gz>.
- License: GNU Affero General Public License v3.0; metadata declares
  `AGPL-3.0` and Modrinth labels the project `AGPL-3.0-or-later`. The tagged
  upstream license text is shipped as
  [Create-Connected-AGPL-3.0.txt](Create-Connected-AGPL-3.0.txt).

## Covered local material and modifications

Both files below are derived from the pinned 1.3.4 JAR and are modified copies
for the purposes of AGPL-3.0 section 5; the pack's own license does not replace
the AGPL terms for this material.

- **16 loot tables** under
  `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/`:
  `dye_depot_amber_fan_dyeing_catalyst.json`, `dye_depot_aqua_fan_dyeing_catalyst.json`, `dye_depot_beige_fan_dyeing_catalyst.json`, `dye_depot_coral_fan_dyeing_catalyst.json`, `dye_depot_forest_fan_dyeing_catalyst.json`, `dye_depot_ginger_fan_dyeing_catalyst.json`, `dye_depot_indigo_fan_dyeing_catalyst.json`, `dye_depot_maroon_fan_dyeing_catalyst.json`, `dye_depot_mint_fan_dyeing_catalyst.json`, `dye_depot_navy_fan_dyeing_catalyst.json`, `dye_depot_olive_fan_dyeing_catalyst.json`, `dye_depot_rose_fan_dyeing_catalyst.json`, `dye_depot_slate_fan_dyeing_catalyst.json`, `dye_depot_tan_fan_dyeing_catalyst.json`, `dye_depot_teal_fan_dyeing_catalyst.json`, `dye_depot_verdant_fan_dyeing_catalyst.json`.
  Each file comes from the matching upstream generated resource
  (`src/generated/resources/data/create_connected/loot_table/blocks/` at the
  source tag) with one change: a top-level `neoforge:conditions` entry gating
  the table on `neoforge:item_exists` for the matching
  `create_connected:dye_depot_<colour>_fan_dyeing_catalyst` item. All other
  JSON values match the JAR. The local `pack.mcmeta` is locally authored.
- **`config/create_connected-common.toml`** was originally the generated
  default config carrying comments copied from `CCommon$Comments.class`; it has
  been reduced to the local non-default feature switches only (no upstream
  comments): `features.empty_fan_catalyst`, `features.redstone_link_wildcard`,
  `features.copycat_slab`, `features.copycat_block`, `features.copycat_fence_gate`,
  `features.copycat_stairs`, `features.copycat_vertical_step`,
  `features.copycat_wall`, `features.six_way_gearbox`, `features.copycat_beam`,
  `features.copycat_board`, `features.copycat_fence` and
  `feature_categories.copycats`, all `false` instead of the generated default
  `true`.

## Corresponding source

The corresponding source for this material consists of:

1. the upstream source and generated resources at commit
   `741c951e7207db902ea18c83af9aa75870a2d833` (URLs above), and
2. the local modified files themselves, which are present in the Mineaeronatics
   repository and in the pack's `overrides/config/openloader/packs/minea-connected/`
   and `overrides/config/create_connected-common.toml` paths.

**Written offer:** the pack maintainer (Hellfrosted) will provide the complete
corresponding source for these modified files (the upstream source archive at
the commit above together with the local modified files or a patch) on request
to any recipient, for at least three years from the date this pack version is
distributed, at no more than the cost of performing the source distribution.
Requests can be made through
<https://github.com/Hellfrosted/mineaeronatics/issues>. The upstream archive
and the local files listed above are also publicly available without a request.
