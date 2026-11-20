---
type: guide
title: Game configuration and datapack layers
description: Where pack-owned settings live, how they reach each install, and what to test after changing them.
tags: [configuration, datapacks, worldgen]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-19T23:11:18.439Z
sources:
  - id: openwiki-source-b06c1dff488d05f7af3e51a2
    resource: repo://docs/building.md
  - id: openwiki-source-8f9c676ab89aec34b1cddb27
    resource: repo://pack/config/generatoraccelerator2/compat.toml
  - id: openwiki-source-e39bc943ef5d2c8afcb48723
    resource: repo://pack/config/generatoraccelerator2/gpu.toml
  - id: openwiki-source-3d22c1a1cf5147b8009be4ab
    resource: repo://pack/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_amber_fan_dyeing_catalyst.json
  - id: openwiki-source-b4f70d647ee82ea2c350fb1d
    resource: repo://pack/mods/open-loader.pw.toml
generated: { by: "pi", at: "2026-11-19T23:11:18.439Z" }
---

| Change | Edit here | Verify in a clean install |
| --- | --- | --- |
| Shared mod settings, including worldgen | Private `.pakku/overrides/config/` | Check the intended entries in both archives. |
| NeoForge server-type defaults | Private `.pakku/overrides/defaultconfigs/` | Check effective values after startup. Keep only intentional keys; see the [defaults rationale](../../defaultconfigs/README.md). |
| Files that belong on only one side | Private `.pakku/client-overrides/` or `.pakku/server-overrides/` | Inspect both exports; confirm that the other side did not receive the file. |
| Pack-owned game data | Private `.pakku/overrides/config/openloader/packs/` | Check datapack load and the specific in-world behavior the data changes. |

The active builder stages listed private override bytes and verifies them against the reviewed `overrides.sha256`; the checked-in Packwiz layout is retained for rollback. See [archive assembly](pack-build.md). Do not edit an extracted archive and treat it as the source of a change.

## Create Connected loot

The current manifest pins Open Loader on both sides. The `minea-connected` datapack carries block loot tables for Create Connected catalysts. The amber table, for example, is guarded by `neoforge:item_exists`; its drop pool independently checks `minecraft:survives_explosion`. Check both the pack load and the expected drop in a disposable world after changing the data or mod pins.

## World generation

Generator Accelerator 2's checked-in compatibility config sets `takeOver = false` and `worldgenWarnings = "all"`; the GPU config disables GPU work and GPU biome generation. These settings describe the trial configuration, not its performance or terrain results. Use a disposable world and compare the same seed and generation workload when testing changes. Treat new chunk generation, joins, and sustained load as separate checks; see [validation workflows](../testing/validation.md).
