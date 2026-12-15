# Source audit — gated items reachable without crafting (CA bins × pack primary data)

Generated 2026-12-14 from primary artifacts only. Companion to SUMMARY.md (runs 1–4).

## Methodology and caveats

- CA non-recipe source bins (zstd-decompressed; exact printable-string ID extraction): mob_drop 508 unique ids, farming 623, universal_loot 1680; recipe_graph 13710.
- Jar recipe census (51,711 recipe files in 619 jars; result-id heuristic = upper bound, byproduct/chance results inflate counts): 25352 distinct result items.
- Sourced items (in ≥1 non-recipe bin): 2423; also craftable: 1264; with NO jar recipe: 1159 (pure drop/farm/loot/trade-sourced in CA's graph — consistent with CA READY `Base resources: 0`).
- Gated filter: tier-namespace item (astralsorcery, cosmonautics, create_geology, createbigcannons, createbigpharma, createdieselgenerators, createhuge, createmetallurgy, createmetalwork, forbidden_arcanus, irons_spellbooks, mythicupgrades, netherexp, occultism, rocketnautics, tfmg, thaumaturge, theurgy), OR cheapest crafting recipe (≤3 sampled) uses a craftable ingredient (depth ≥2), OR ≥4 ingredients. Trivial gathered items (logs, apples, dyes…) are excluded by this filter even though they appear in all bins. Gated candidates: 954.
- Ranking: tier-namespace first, then depth≥2, then more non-recipe source types, then fewer crafting ingredients. Presence-based only — bin payloads are binary-serialized; probabilities/costs were NOT parsed, so cheapness of the non-recipe path is unquantified.
- Loot evidence = first jar loot-table file containing the item as a pool `name`.

## Top 50 gated-but-sourced items

| # | Item | Non-recipe sources | Tier-ns | Depth≥2 | Jar recipes | Cheapest crafting (ingredients · type) | Loot-table evidence |
|---|---|---|---|---|---|---|---|
| 1 | `irons_spellbooks:cinder_essence` | mobdrop,loot | yes | yes | 3 | 1 · apprenticecodex:grind_runner | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/battleground/burial_loot.json |
| 2 | `irons_spellbooks:epic_ink` | mobdrop,loot | yes | yes | 9 | 1 · create:emptying | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/impaled_icebreaker/captain_quarters.json |
| 3 | `irons_spellbooks:frozen_bone` | mobdrop,loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/ice_spider_den/basement.json |
| 4 | `irons_spellbooks:rare_ink` | mobdrop,loot | yes | yes | 9 | 1 · create:emptying | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/decent_ink.json |
| 5 | `irons_spellbooks:uncommon_ink` | mobdrop,loot | yes | yes | 8 | 1 · create:emptying | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/decent_ink.json |
| 6 | `netherexp:wraithing_flesh` | mobdrop,loot | yes | yes | 1 | 2 · minecraft:crafting_shapeless | Jadens-Nether-Expansion-2.4.1.jar :: data/netherexp/loot_table/archaeology/black_ice_glaciers.json |
| 7 | `irons_spellbooks:common_ink` | mobdrop,loot | yes | yes | 9 | 3 · create:mixing | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/decent_ink.json |
| 8 | `createbigcannons:big_cartridge` | loot | yes | yes | 1 | 1 · create:sequenced_assembly | ambush-1.1.10.jar :: data/ambush/loot_table/chests/illager_cannon_loot.json |
| 9 | `createbigcannons:nitropowder` | loot | yes | yes | 1 | 1 · create:milling | ambush-1.1.10.jar :: data/ambush/loot_table/chests/illager_cannon_loot.json |
| 10 | `irons_spellbooks:arcane_ingot` | loot | yes | yes | 11 | 1 · minecraft:crafting_shapeless | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/catacombs/dead_king_vault.json |
| 11 | `irons_spellbooks:blank_rune` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/additional_ancient_city_loot.json |
| 12 | `irons_spellbooks:cast_time_ring` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/basic_curios.json |
| 13 | `irons_spellbooks:cooldown_ring` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/basic_curios.json |
| 14 | `irons_spellbooks:dragonskin` | mobdrop | yes | yes | 1 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/entities/additional_dragon_loot.json |
| 15 | `irons_spellbooks:evasion_elixir` | loot | yes | yes | 7 | 1 · create:emptying | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/random_elixir.json |
| 16 | `irons_spellbooks:evocation_rune` | mobdrop | yes | yes | 3 | 1 · apprenticecodex:grind_runner | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/entities/archevoker.json |
| 17 | `irons_spellbooks:expulsion_ring` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/trial_chambers/additional_ominous_vault_loot.json |
| 18 | `irons_spellbooks:fireward_ring` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/basic_curios.json |
| 19 | `irons_spellbooks:frostward_ring` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/mountain_tower/ice_barrel.json |
| 20 | `irons_spellbooks:hogskin` | mobdrop | yes | yes | 1 | 1 · create:haunting | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/entities/additional_hoglin_loot.json |
| 21 | `irons_spellbooks:legendary_ink` | loot | yes | yes | 9 | 1 · create:emptying | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/great_ink.json |
| 22 | `irons_spellbooks:mithril_scrap` | loot | yes | yes | 35 | 1 · apprenticecodex:grind_runner | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/citadel/citadel_vault.json |
| 23 | `irons_spellbooks:oakskin_elixir` | loot | yes | yes | 7 | 1 · create:emptying | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/random_elixir.json |
| 24 | `irons_spellbooks:ruined_book` | loot | yes | yes | 5 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/additional_ancient_city_loot.json |
| 25 | `irons_spellbooks:silver_ring` | loot | yes | yes | 2 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/magic_items/basic_curios.json |
| 26 | `irons_spellbooks:upgrade_orb` | loot | yes | yes | 7 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/trial_chambers/additional_ominous_vault_loot.json |
| 27 | `irons_spellbooks:weapon_parts` | loot | yes | yes | 6 | 1 · create:sequenced_assembly | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/trial_chambers/additional_ominous_vault_loot.json |
| 28 | `netherexp:phasmo_shard` | mobdrop | yes | yes | 2 | 1 · minecraft:crafting_shapeless | Jadens-Nether-Expansion-2.4.1.jar :: data/netherexp/loot_table/entities/ecto_slab.json |
| 29 | `thaumaturge:salis_mundus` | loot | yes | yes | 2 | 1 · thaumaturge:arcane_workbench_shaped | thaumaturge-1.21.1-NeoForge-1.1.0.jar :: data/thaumaturge/loot_table/blocks/loot_crate_common.json |
| 30 | `createbigcannons:powder_charge` | loot | yes | yes | 1 | 2 · minecraft:crafting_shapeless | ambush-1.1.10.jar :: data/ambush/loot_table/chests/illager_cannon_loot.json |
| 31 | `forbidden_arcanus:aureal_bottle` | loot | yes | yes | 1 | 2 · minecraft:crafting_shaped | forbidden_arcanus-2.6.1.jar :: data/forbidden_arcanus/loot_table/chests/additions/aureal_bottle_addition.json |
| 32 | `forbidden_arcanus:boom_arrow` | loot | yes | yes | 1 | 2 · minecraft:crafting_shaped | — |
| 33 | `irons_spellbooks:blood_vial` | loot | yes | yes | 3 | 2 · create:filling | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/catacombs/dead_king_vault.json |
| 34 | `irons_spellbooks:fire_ale` | loot | yes | yes | 1 | 2 · create:filling | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/pyromancer_tower/fire_ale_cask.json |
| 35 | `irons_spellbooks:ice_venom_vial` | loot | yes | yes | 3 | 2 · create:filling | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/ice_spider_den/basement.json |
| 36 | `irons_spellbooks:icy_fang` | mobdrop | yes | yes | 1 | 2 · create:filling | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/entities/ice_spider.json |
| 37 | `netherexp:ecto_soul_sand` | farming | yes | yes | 1 | 2 · minecraft:crafting_shaped | Jadens-Nether-Expansion-2.4.1.jar :: data/netherexp/loot_table/blocks/ecto_soul_sand.json |
| 38 | `netherexp:phasmo_arrow` | loot | yes | yes | 1 | 2 · minecraft:crafting_shaped | Jadens-Nether-Expansion-2.4.1.jar :: data/netherexp/loot_table/brazier_chest/exposed.json |
| 39 | `irons_spellbooks:arcane_essence` | mobdrop,loot | yes | no | 11 | 1 · minecraft:blasting | easy_arcane-1.0.0-neoforge-1.21.1.jar :: data/easy_arcane/loot_table/blocks/arcane_ore.json |
| 40 | `netherexp:cooked_hogham` | mobdrop,loot | yes | no | 3 | 1 · minecraft:smelting | — |
| 41 | `rocketnautics:raw_titanium` | mobdrop,loot | yes | no | 1 | 1 · minecraft:crafting_shapeless | cosmonautics-26.12.310.jar :: data/rocketnautics/loot_table/blocks/deepslate_titanium_ore.json |
| 42 | `thaumaturge:curio_knowledge` | mobdrop,loot | yes | no | 1 | 5 · thaumaturge:crucible | thaumaturge-1.21.1-NeoForge-1.1.0.jar :: data/thaumaturge/loot_table/blocks/eldritch_stone_crystal.json |
| 43 | `netherexp:black_ice` | loot | yes | no | 1 | 1 · minecraft:crafting_shaped | Jadens-Nether-Expansion-2.4.1.jar :: data/netherexp/loot_table/blocks/black_ice.json |
| 44 | `thaumaturge:amber` | loot | yes | no | 4 | 1 · minecraft:blasting | thaumaturge-1.21.1-NeoForge-1.1.0.jar :: data/thaumaturge/loot_table/blocks/deepslate_ore_amber.json |
| 45 | `thaumaturge:nugget_quicksilver` | loot | yes | no | 1 | 1 · minecraft:crafting_shapeless | thaumaturge-1.21.1-NeoForge-1.1.0.jar :: data/thaumaturge/loot_table/chests/treasure_common.json |
| 46 | `thaumaturge:quicksilver` | loot | yes | no | 10 | 1 · minecraft:crafting_shaped | thaumaturge-1.21.1-NeoForge-1.1.0.jar :: data/thaumaturge/loot_table/chests/treasure_common.json |
| 47 | `thaumaturge:ring_mundane` | loot | yes | no | 1 | 1 · minecraft:crafting_shaped | thaumaturge-1.21.1-NeoForge-1.1.0.jar :: data/thaumaturge/loot_table/chests/treasure_uncommon.json |
| 48 | `irons_spellbooks:divine_pearl` | loot | yes | no | 1 | 2 · minecraft:crafting_shapeless | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/priest_house.json |
| 49 | `irons_spellbooks:magic_cloth` | loot | yes | no | 2 | 2 · create:filling | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/catacombs/dead_king_vault.json |
| 50 | `irons_spellbooks:shriving_stone` | loot | yes | no | 1 | 2 · minecraft:crafting_shapeless | irons_spellbooks-1.21.1-3.16.4.jar :: data/irons_spellbooks/loot_table/chests/component_storage.json |

## Notes

- Candidate pool: 1264 sourced+craftable items; 954 pass the gated filter; table shows top 50.
- Spot-verified intended (not bypasses): `thaumaturge:primordial_pearl` (loot crates/urns), `cataclysm:chitin_claw` (single entity table `clawdian.json`).
- Excluded by filter on purpose: vanilla gathered basics (logs/apples/dyes/gunpowder-class) that appear in every bin.
- Gating decisions need per-item probability/cost evidence beyond string presence — treat this list as audit targets, not verdicts.
