# Pack integration — Tailcraft, Manned Cannons, Photon hold (2026-12-15/16)

Status: integrated pair built and dedicated-boot verified; server launch profile captured and analyzed. Client join/gameplay untested.
No publication approval; distribution gate remains blocked. Local artifacts are
under `/var/opencode-tmp/`, outside Git.

## Decisions and inputs

- **Photon Editor held at 2.1.4** on the user's instruction while AeroIE's Photon
  dependency excludes 2.2.x. Verified in `pakku/full-source/pakku-lock.json`:
  Photon Editor `gzevkJbM` is pinned to `photon-neoforge-1.21.1-2.1.4.jar`
  (version `BfedmtpL`, sha512 `05a65123…3498a7`), and AeroIE `5A304hpb` is
  `AeroIE-1.1.0.jar` (`peQmIZcG`). No pack change; no 2.2.x pin exists.
- **Create: Manned Cannons stays at 0.1.5; 2.0.1 retry reproduced the known
  failure.** 2.0.1 (Modrinth `6271Jjkt`, sha512 `d48b94f4…bbc`) failed
  dedicated-server startup: NeoForge enforced its optional dependency range —
  `Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and
  below 0.33 / Currently, openpartiesandclaims is 0.34.1` — so the server never
  reached Done. This matches the hold already recorded in commit `7632255`
  (`- Held Manned Cannons 2.0.1: openpartiesandclaims optional range <0.33 vs
  installed 0.34.1`). Modrinth shows 2.0.1 is still the latest Manned Cannons
  release (5 versions total); OPAC 0.32.7 exists only as an older NeoForge
  1.21.1 build, and scanning all 619 server-mod JARs found no other mod needing
  >0.32.7/0.33 (only `aeroclaims` optional `[0,)`). Downgrading the pack's
  claims mod for an optional addon is rejected; the lock was restored to 0.1.5
  (`gJpN7C6L`, `manned_cannons-0.1.5.jar`, sha512
  `ee6e229f0c5d7fadb4b98929edabd5c35bc0b057dbae6c234024b76970d3f6b74ae1c11d846fa97fda848f85907cb209803b5cc5f4008a38728c513f928bfe7d`,
  required `B3pb093D`, `9sJ2Gcnx`, `GWp4jCJj`, 104,198 bytes), restoring HEAD's
  lock exactly, and the registry CSVs were regenerated. Boot verification of
  the rolled-back build is below.
- **Tailcraft integrated** on user approval after reviewing the isolated test
  record (`research/tailcraft-test-2026-12-15.md`). Embedded JAR on both sides:
  `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` from private source build
  `/home/debian/.t3/projects/tailcraft` at HEAD
  `c00a0c7354ba0f444f3b4a73eb6d45381babfb52` (upstream RefinedChicken/tailcraft
  `31328bf18bc54f8b42b27efbeb6e23624eea9c80`); sha256
  `c6695c70817eea09f21e7c8667e03d3c31e19b445d6d92c70ce91adc7eb8c466`, sha512
  `89cb86ee8d8958af1be407449f27cc1e93a088c39eef4b1b5fe076c47b5c185866800fafde0ccfc00a5b4fabaaae5f33ce940fcd50a0f5d740b0f841f6fa64b5`,
  45,860,786 bytes. BSD-3-Clause; JAR embeds `META-INF/LICENSE-tailcraft.txt`
  and `META-INF/TAILCRAFT-NOTICES.txt`. Added `licenses/Tailcraft-BSD-3-Clause.txt`
  (sha256 `733b3ccf…c0da`), notice entry in `licenses/OVERRIDE-NOTICES.md`
  (tracked and private), `export-pins.json` embedded sha512, `overrides.sha256`
  line, private mirror JAR/license, and registry rows in both CSVs. Server
  auto-creates `config/tailcraft.json` (enabled true) and
  `config/tailcraft/server.key` on first boot; no per-server address/key is
  committed. Known limitation from the isolated test: helper tunnels TCP only,
  so Sable's separate UDP authentication cannot traverse a Tailcraft address.
  Client GUI join and live lower-permission denial remain untested; isolated
  single-player/LAN sharing, TCP tunnel ping, restart stability and UDP gap are
  recorded in the test record.
- User also requested the queued server boot profile; results are below. No
  shipped config was changed for profiling (test copy only).

## Builds and hashes

Built from the private witness `/var/opencode-tmp/diorama-20261215/private` with
`run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar` (rolled-back pair at
`/var/opencode-tmp/integration-retry-20261215/`); an earlier 2.0.1 pair built in
`/var/opencode-tmp/integration-20261215/` failed startup as above and is not a
candidate. Both MRPACK profiles contain `manned_cannons-0.1.5.jar`, the embedded
Tailcraft JAR and Tailcraft license.

- `client.mrpack` — 660 files, 48,463,019 bytes, sha256
  `32c201e9453aa4d397619a3b9dab6fe3a8cf34c4e18a4da8e3205d633b1bd9a8`
- `server.mrpack` — 615 mod files, 48,440,772 bytes, sha256
  `ce7ee3f4c5634b91cccf6093d9f96857163066bf86fbc418483e917fc1ff2e07`
- `server.zip` — 619 server mods, 1,023 entries, 1,813,542,316 bytes, sha256
  `37b65edecf1cdc4f35215bf857836f5d0b6934bd60865f23aeac97d6a6caaebb`

Registry CSVs regenerated (785 registry rows, 667 pack rows); `tools/check.py`
self-test and full fence passed.

### Receipts

### Receipt - Manned Cannons 2.0.1 boot failure

- Exit: 0

Command:

```sh
bash -c 'grep -nE '"'"'Failed to start|Mod manned_cannons only supports|Currently, openpartiesandclaims'"'"' /var/opencode-tmp/integration-20261215/server.out'
```

Output:

```text
2316:[00:07:51] [main/FATAL] [ne.ne.fm.ModLoader/CORE]: Error during pre-loading phase: Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
2317:Currently, openpartiesandclaims is 0.34.1
2335:	Failure message: Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
2336:		Currently, openpartiesandclaims is 0.34.1
2394:[00:07:51] [main/ERROR] [minecraft/Main]: Failed to start the minecraft server
2396:	- Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
2397:	  Currently, openpartiesandclaims is 0.34.1
```


### Receipt - integrated pair build after Manned Cannons rollback (Tailcraft + Manned 0.1.5)

- Exit: 0

Command:

```sh
bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/integration-retry-20261215/pair
```

Output:

```text
/home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar: OK
export pins and override checksums valid
.pakku/client-overrides/config/immediatelyfast.json: OK
.pakku/client-overrides/config/moreculling.toml: OK
.pakku/client-overrides/options.txt: OK
.pakku/overrides/config/chunksmith/config.json: OK
.pakku/overrides/config/create_connected-common.toml: OK
.pakku/overrides/config/modernfix-mixins.properties: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_amber_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_aqua_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_beige_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_coral_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_forest_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_ginger_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_indigo_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_maroon_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_mint_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_navy_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_olive_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_rose_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_slate_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_tan_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_teal_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_verdant_fan_dyeing_catalyst.json: OK
.pakku/overrides/config/openloader/packs/minea-connected/pack.mcmeta: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/ambush/loot_table/chests/illager_cannon_loot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/bedouin_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/black_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/black_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/blank_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/blue_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/blue_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/brown_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/brown_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/channel_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/creeper_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/cyan_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/cyan_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/diamond_crossbeams.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/diamond_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/dreamcatcher_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/eagle_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_bedouin_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_indlu_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_shamiyana_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_tepee_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/giant_yurt_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/golden_crossbeams.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/golden_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/golem_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/gray_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/gray_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/green_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/green_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/hope_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/indlu_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/iron_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_bedouin_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_indlu_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_shamiyana_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_tepee_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/large_yurt_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_blue_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_blue_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_gray_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/light_gray_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/lime_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/lime_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/magenta_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/magenta_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/magic_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/medium_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_bedouin_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_indlu_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_shamiyana_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_tepee_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer3.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer4.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/mega_yurt_layer5.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/obsidian_crossbeams.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/obsidian_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/orange_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/orange_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/pink_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/pink_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/purple_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/purple_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/radial_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/rain_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/red_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/red_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/rigid_dirt.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/shamiyana_section2.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_bedouin_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_indlu_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_shamiyana_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_tepee_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/small_yurt_layer1.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/space_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/stone_tent_shovel.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/sun_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/triforce_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/wedge_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/white_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/yellow_shamiyana.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/yellow_shamiyana_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/yurt_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/nomadictents/advancement/recipes/zigzag_tepee_wall.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/rocketnautics/recipe/splashing/crushed_raw_titanium.json: OK
.pakku/overrides/config/openloader/packs/sound-of-steam-texture-alias/haunted_whistle_particle.png: OK
.pakku/overrides/config/openloader/packs/sound-of-steam-texture-alias/pack.mcmeta: OK
.pakku/overrides/config/servercore/config.yml: OK
.pakku/overrides/config/servercore/optimizations.yml: OK
.pakku/overrides/config/spark/config.json: OK
.pakku/overrides/config/sparsestructures.json5: OK
.pakku/overrides/config/tectonic.json: OK
.pakku/overrides/defaultconfigs/create-server.toml: OK
.pakku/overrides/defaultconfigs/create_submarine-server.toml: OK
.pakku/overrides/mineaeronatics-licenses/Create-Connected-AGPL-3.0.txt: OK
.pakku/overrides/mineaeronatics-licenses/GPL-3.0.txt: OK
.pakku/overrides/mineaeronatics-licenses/LGPL-3.0.txt: OK
.pakku/overrides/mineaeronatics-licenses/OVERRIDE-NOTICES.md: OK
.pakku/overrides/mineaeronatics-licenses/ServerCore-MIT.txt: OK
.pakku/overrides/mineaeronatics-licenses/SparseStructures-MIT.txt: OK
.pakku/overrides/mineaeronatics-licenses/Tailcraft-BSD-3-Clause.txt: OK
.pakku/overrides/mods/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar: OK
.pakku/overrides/mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar: OK
.pakku/overrides/config/mods_optimizer/mods-database-override.json: OK
.pakku/overrides/config/create_fantasizing-server.toml: OK
.pakku/overrides/config/createnuclear-server.toml: OK
.pakku/overrides/config/electroenergetics-server.toml: OK
.pakku/overrides/config/thaumaturge-common.toml: OK
.pakku/overrides/config/sable-common.toml: OK
.pakku/overrides/config/sable-server.toml: OK
.pakku/overrides/config/simulated-server.toml: OK
.pakku/overrides/config/adaptive_performance_tweaks/sim_distance.cfg: OK
.pakku/overrides/config/adaptive_performance_tweaks/view_distance.cfg: OK
.pakku/overrides/config/aeronautics-server.toml: OK
.pakku/overrides/config/createpropellers-server.toml: OK
.pakku/overrides/config/offroad-server.toml: OK
.pakku/overrides/config/sablefloaters-common.toml: OK
.pakku/overrides/config/cablecars-server.toml: OK
.pakku/overrides/config/sable_beyond/common.json: OK
.pakku/overrides/config/sable_beyond/dynamic-mass.json: OK
.pakku/overrides/config/sable_beyond/entity-mass.json: OK
.pakku/overrides/config/sable_beyond/neoforge-compatibility.json: OK
.pakku/overrides/config/sable_beyond/other.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aerocables/recipe/ae_cable.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aerocompact/recipe/small_airplane_engine.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_coal_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_copper_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_diamond_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_emerald_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_gold_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_iron_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_lapis_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/aether_ores/recipe/crushing/holystone_redstone_ore.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/bigtires/recipe/motorcycle_wheel_mount.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/cutting/rocket_pod_breech_cast_mould.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/cutting/rocket_pod_rail_cast_mould.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/cutting/twin_autocannon_barrel_cast_mould.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cbc_at/recipe/munition/rocket/rocket_fuzing.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/cmpackagecouriers/recipe/deploying/jar_plane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/mixing/dough_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/sandpaper_polishing/polished_rose_quartz_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_copper_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_gold_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_iron_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/crushed_raw_zinc_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/galosphere/crushed_raw_silver_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_compressed/recipe/splashing/wheat_flour_pile.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_creative_assembly/recipe/creative_thruster.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/create_creative_assembly/recipe/creative_vector_thruster.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/createdeco/recipe/placard.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/createfood/recipe/brewinandchewin/fermenting/vinegar_from_fermenting.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/createtreadmill/recipe/maid_motor.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/cherry_cream_soda.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/escargot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/passion_aloe_nectar.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/pickerelweed_juice.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/pike_with_beetroot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/abnormals_delight/cooking/slabdish.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/autumnity/cooking/foul_soup.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/culturaldelights/cooking/eggplant_parmesan_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/culturaldelights/cooking/poached_eggplants.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/drinks/liveroot_beer.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/drinks/trollber_chutney.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/meals/aurora_ice_cream.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/dungeonsdelight/integration/twilightforest/cooking/misc/meef_wellington.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/farmersdelight/corn_chowder.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/farmersdelight/melon_lime_glazed_chicken.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/neapolitan/cooking/adzuki_curry.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/delightfulcreators/recipe/cooking_fallback/neapolitan/cooking/adzuki_stew.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/dragonsteel/recipe/star_alloy_block.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/dragonsteel/recipe/star_alloy_block_to_ingot.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/dungeonsdelight/recipe/integration/aether/smoker/ae_cooked_marbled_meat_from_smoking.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/framed_glass.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/framed_glass_pane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/glass_shard.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/shingles.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/blue/stool.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/framed_glass.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/framed_glass_pane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/glass_shard.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/shingles.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/magenta/stool.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/corundum.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/corundum_cluster.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/corundum_pane.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/crystal_lamp.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/garnished/recipe/dye_blowing/quark/purple/waxed_corundum.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/justenoughbreeding/recipe/transformation/netherexp/false_carcass.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/minecraft/recipe/dough.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/moretraffic/recipe/light.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/cooking/iron_nugget_from_iron_scrap.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/cooking/iron_nugget_from_iron_scrap_blasting.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/igneous_reeds_orange_dye.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/stonecutting/from_pale_soul_slate/indented.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/data/netherexp/recipe/warphopper_fur_paper.json: OK
.pakku/overrides/config/openloader/packs/minea-recipe-fixes/pack.mcmeta: OK
.pakku/overrides/config/mixinhelper.json: OK
.pakku/overrides/config/mineaero_core-common.toml: OK
.pakku/overrides/mods/mineaero_core-0.1.0.jar: OK
.pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar: OK

❯❯❯ [modrinth profile] exported to './build/modrinth/W10 full candidate-0.1.0.mrpack' (45.4 MB) in 2s
❯❯❯ [serverpack profile] exported to './build/serverpack/W10 full candidate-0.1.0.zip' (1.2 GB) in 2m 10s
[stderr]
WARNING: A restricted method in java.lang.System has been called
WARNING: java.lang.System::load has been called by com.sun.jna.Native in an unnamed module (file:/home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar)
WARNING: Use --enable-native-access=ALL-UNNAMED to avoid a warning for callers in this module
WARNING: Restricted methods will be blocked in a future release unless native access is enabled
```


### Receipt - integrated server zip after Manned Cannons rollback

- Exit: 0

Command:

```sh
python3 tools/build-server-zip.py --source /var/opencode-tmp/integration-retry-20261215/pair/server.mrpack --output /var/opencode-tmp/integration-retry-20261215/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java
```

Output:

```text
/var/opencode-tmp/integration-retry-20261215/server.zip: 619 server mods, 1023 entries, 1813.5 MB
```


## Dedicated boot and launch profile results

- Fresh extracted `server.zip` under `/var/opencode-tmp/integration-retry-20261215/server-run2` booted on Java 21 with `-Xmx8G` under the runtime flock: reached `Done` (57.939s), created `config/tailcraft.json` and `config/tailcraft/server.key`, started the helper, and stopped cleanly (exit 0).
- Spark launch profiler captured with ModernFix launch profiling enabled in the test copy only (not shipped): `/var/opencode-tmp/integration-retry-20261215/server-run2/spark-modernfix/profile-launch-2026-12-16_00.38.37.sparkprofile`.
- Profile analysis: the largest single mod-associated costs in the fresh-world boot were C2ME/DFC worldgen (`ImprovedNoise.noise` 53.6s + noise mixins 10.1s), Geology/Tectonic terrain sampling (~21s), Mixin class transformation (~45s), Sable block-state property loading (~9s), and resource-path regex/validation (~50s sampled, including RandomOptimization's resource-index scan). Full boot time is dominated by shared classloading/data reload work rather than one mod.
- Runtime profiles from the earlier pre-APT build showed VMP entity tracking, C2ME chunk-system wait, Sable physics, Better Caves worldgen, Railways Untold, and Chunksmith LOD as the largest mod-associated costs during saturated player-present ticks; APT view-distance flapping was disabled in `1208ad6`.
- Not run: client join/gameplay after Tailcraft integration; full end-to-end Tailcraft client tests; publication gates.


## Workstation single-player smoke (2026-12-16, preliminary client only)

After the main menu (27m47s under workstation paging at 12 GB heap; not representative), the user clicked Create New World and the world reached gameplay on the preliminary `client-with-aero.mrpack` (48,532,047 bytes; predates the final redundancy cleanup and is not the final `client.mrpack`):

- `saves/New World/` created (3 MB); Sable physics pipelines started for all dimensions; player `Crunchmybeloved` joined at `(138.5, 78.0, -87.5)`.
- ModernFix: "Time from main menu to in-game was 317.042 seconds" and "Total time to load game and open world was 1978.52 seconds" (includes ~4.7 min Create World screen datapack load).
- No crash report, no OOM, no disconnect at last read (03:49:11Z). Non-fatal: one 42.5 s first-tick/modernfix watchdog warning around EMI recipe plugin reload, Simple Voice Chat reconnects, EMI `ModItems` ClassNotFoundException during repair-recipe registration, Tectonic fabric overlays metadata, Paxi duplicate-pack, LMFT broken tags, Epic Fight webserver ConnectException, missing Ars Nouveau `doc_data.json`.
- Memory: ~3.06 GB available and ~49.9 GB committed of 31.9 GB physical RAM on the workstation; 14 GB heap not safe with user apps open.
- Untested: F3 readout, server join, Sable UDP authentication, final client `.mrpack` import/playtest. No GUI automation was used during this world test; Prism and Minecraft were left running on the user's desktop.

### Follow-up: world first tick stalled (preliminary client)

At 03:58–04:03Z the same preliminary single-player world stalled on its first integrated-server tick (ModernFix watchdog: 708 s growing to 939 s by 04:02:32; "Back to Game" appeared to do nothing). Thread dump: `StreamsReflowing` waiting on structure planning near `(-22, 2658)`; Server thread in `Railways Untold VillageLayoutPredictor.computeLayout` → structure template read → `brewinandchewin` `BnCDataFixer.updateWithFixers`. EMI reload finished after 808 s; player connected, no crash report, log 7.85 MB. This preliminary client predates the final redundancy cleanup, so final-pack reproduction/retest is pending.

### Follow-up: re-entry heap exhaustion (preliminary client)

After quitting to the menu (04:03:59–04:04:16) and re-entering (~04:14:10), the preliminary client spent 04:15:30–04:16:56 creating Sable physics pipelines, joined 04:18:07, and ModernFix reported 340 s menu→in-game / 2001.5 s total. `jcmd` showed ZGC heap 12288M/12288M used; Metaspace 1.08 GB; AllTheLeaks at 04:20:58 warned 90% memory with IntegratedServer, LocalPlayer, ServerPlayer, 23 ServerLevels, LevelChunk retained. Watchdog 40 s tick (04:20:16); "Can't keep up! Running 201941ms or 4038 ticks behind" (04:22:42); server thread in Cable Cars `GondolaConstraintManager.schedule/restoreGondolas`. No crash report; workstation had 3.17 GB RAM free / 52.3 GB commit. Full second-load behavior on final pack remains untested.
