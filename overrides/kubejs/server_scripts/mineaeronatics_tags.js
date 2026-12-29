// Mineaeronatics tag deltas (KubeJS).
// Replaces the former OpenLoader tag fix packs (minea-tag-fixes,
// minea-tombstone-fixes tag, minea-sable-fixes tag override and the
// create:wrench_pickup JSON override). KubeJS resolves ids against the live
// registry, so absent-mod entries no-op like optional tag entries.

ServerEvents.tags('item', event => {
  // Create: Geology stale/typo tag ids (W-90)
  event.remove('create_geology:alloy_temphighener', 'create_geology:titaniumongot')
  event.add('create_geology:alloy_temphighener', 'create_geology:titaniumingot')

  event.remove('create_geology:building_blocks', 'create_geology:heavymineralsdust')
  event.add('create_geology:building_blocks', 'create_geology:heavymineraldust')
  event.remove('c:building_blocks', 'create_geology:heavymineralsdust')
  event.add('c:building_blocks', 'create_geology:heavymineraldust')

  event.remove(
    'c:genericstone',
    'create_geology:darkgneiss',
    'create_geology:deepgranite',
    'create_geology:deeplimestone',
    'create_geology:deepsandstone'
  )
  event.remove(
    'minecraft:genericstoneitem',
    'create_geology:darkgneiss',
    'create_geology:deepgranite',
    'create_geology:deeplimestone',
    'create_geology:deepsandstone'
  )

  event.remove('create_geology:metamorphic_rocks', 'minecraft:schist')
  event.add('create_geology:metamorphic_rocks', 'create_geology:schist')

  event.remove(
    'create_geology:nitrogengases',
    'create_geology:nitrogendioxide',
    'create_geology:nitrogenoxide'
  )
})

ServerEvents.tags('block', event => {
  event.remove('create_geology:iron_host', 'create_geology:deepgranite')

  // create_delete_and_repeat ships a typo'd wrench_pickup entry
  // (copper_coghweel; the registered block is copper_cogwheel).
  event.remove('create:wrench_pickup', 'create_delete_and_repeat:copper_coghweel')

  // Sable's own bouncy tag supplies minecraft:slime_block.
  event.add(
    'sable:bouncy',
    'galosphere:stranded_membrane_block',
    'the_bumblezone:royal_jelly_block',
    'netherexp:magma_cream_block',
    'ironfurnaces:million_furnace',
    'alexscaves:sundrop',
    'moresnifferflowers:corrupted_sludge',
    'enderscape:drift_jelly_block'
  )
})

ServerEvents.tags('fluid', event => {
  event.add(
    'create_geology:nitrogengases',
    'create_geology:nitrogendioxide',
    'create_geology:nitrogenoxide'
  )
})

ServerEvents.tags('entity_type', event => {
  // aero_additions' summoned_breeze belongs in the vanilla deflect tag;
  // the mod itself ships it under the mis-nested damage_type path below.
  event.add('minecraft:deflects_projectiles', 'aero_additions:summoned_breeze')

  // Valiant 0.0.1 ships the stale entity id spectralzombie in minecraft:undead.
  event.remove('minecraft:undead', 'valiant:spectralzombie')
  event.add('minecraft:undead', 'valiant:arcanezombie')
})

ServerEvents.tags('damage_type', event => {
  // Neutralises aero_additions' mis-nested data/minecraft/tags/damage_type/
  // entity_type/deflects_projectiles.json tag.
  event.removeAll('minecraft:entity_type/deflects_projectiles')
})

ServerEvents.tags('worldgen/biome', event => {
  // IDAS optional BYG/Biomes O' Plenty biome references: drop the stale
  // plain entries and re-add them as registry-resolved (optional) entries,
  // plus the three alias tags referenced by IDAS lumber_camp structures.
  event.remove('idas:has_structure/bopmohogany_biomes', 'biomesoplenty:rainforest')
  event.add('idas:has_structure/bopmohogany_biomes', 'biomesoplenty:rainforest')
  event.remove('idas:has_structure/bopredwood_biomes', 'biomesoplenty:redwood_forest')
  event.add('idas:has_structure/bopredwood_biomes', 'biomesoplenty:redwood_forest')
  event.remove('idas:has_structure/byg_redwood_biomes', 'byg:redwood_thicket')
  event.add('idas:has_structure/byg_redwood_biomes', 'byg:redwood_thicket')
  event.remove('idas:has_structure/bygmohogany_biomes', 'byg:tropical_rainforest')
  event.add('idas:has_structure/bygmohogany_biomes', 'byg:tropical_rainforest')

  event.add('idas:has_structure/bygredwood_biomes', 'byg:redwood_thicket')
  event.add('idas:has_structure/bygmahogany_biomes', 'byg:tropical_rainforest')
  event.add('idas:has_structure/bopmahogany_biomes', 'biomesoplenty:rainforest')
})

ServerEvents.tags('worldgen/structure', event => {
  // Tombstone's vanilla village structure tag: include the #minecraft:village
  // tag (populated by Integrated Villages).
  event.add('tombstone:vanilla_village', '#minecraft:village')
})
