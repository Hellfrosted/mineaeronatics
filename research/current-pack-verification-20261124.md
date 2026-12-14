# Pre-upgrade 0.1.0 verification — 2026-11-24

Pakku inputs `dbb6327`, not W5. [Build commands](../docs/building.md); local witness overrides `run/w10-migration.B7Sy5V/witness/overrides`, Pakku JAR `run/tfmg-geology.b0HmgG/pakku.jar`. The guarded rebuild matched both MRPACKs and the ZIP hashes. Local logs, screenshots and drivers: `run/current-verification.aNStRR/`. Later upgrades: [0.1.1](promotions.md#private-pack-mod-upgrade-2026-11-24) and [0.1.2](promotions.md#private-pack-upgrade-to-012-2026-11-25).

| Artifact | Contents | SHA-256 |
| --- | --- | --- |
| Client MRPACK | 147 refs, 65 overrides | `603b68f6a0668362ffd57347ab94825bbdb385f84da9b2b65ef445d85255fdf0` |
| Server MRPACK | 112 refs, 63 overrides | `308d2dfbb96fa5ca7be9966e58ed78a8e7f62b1d339741488ec1983c3f506f84` |
| Server ZIP | 113 verified JARs, including embedded patch | `d8b1200274b6e8f24379de07a364d5c2b146ede1d139595e9166f9b14b3d5363` |

## Runtime and recovery

Java 21, Minecraft 1.21.1 / NeoForge 21.1.266, seed `20261124`, dedicated offline loopback TCP/UDP, 147-JAR client in Xvfb/llvmpipe. Multiplayer warning bypass was scratch-only; a duplicate `skipMultiplayerWarning` fixture entry was corrected.

- `runtime/` reached login only. `extended/in-world.png` proves rendered rejoin and Sable UDP. Save and exit 0 passed; 225 FULL chunks, six biomes and 22 distinct Geology palette IDs show presence only.
- `progression-multiplayer-complete/`: two rendered clients, distinct Sable UDP auth and four before/after screenshots. With aliases enabled, paused physics moved gold/wool body `a9de8c9a-26d2-4ec0-84da-a6aceaf06795` (mass 4.25) on command from `(3.559, 203.5, 5.5)` to `(3.5, 204.5, 8.5)`. Both views agreed; server saved and exited 0. No Copycats, human flight, seats, collisions, reconnect recovery or internet/authenticated connection tested.
- `backup-check.log`: `/backup` made two CRC-clean ZIPs; `/backuplimit 1` pruned the first. The retained 81-entry ZIP (`a629832ac5e8125a417478bdcbc610b9b9b244fb4c50a340c5cecc6b245c002f`) restored marker 73 after live value 99. `backup-body/` restored Sable `sublevels/` and occupancy data from CRC-clean ZIP `bcf8a8003c4e0daf32c350cce73ce308cd7bc3f5ee65f655232588fa9730b249`: body `1f15a06d-3b4c-4443-be77-498b3ba0e699` returned from `(3.5, 210.5, 10.5)` to `(3.5588235296308994, 203.5, 5.5)`, mass 4.25. Both recovered worlds saved and stopped. No crash, live-machine, schedule or off-instance backup test. The exact 3.0.0 JAR registers both commands without a permission predicate and has no schedule. [Operator precautions](../docs/building.md#build-and-install-a-private-snapshot)

## Recipe defect and isolated mitigation

Geology 6.0.2 (`fEowlQGd`) skips 75 uppercase paths even with zero recipe parse errors: `Invalid path in pack: create_geology:recipe/research/tier1/research_Sn.json, ignoring`. Stock rejected lowercase `create_geology:research/tier1/research_sn`, but recognized Create's `create:crushing/asurine`. No public exact-version fix was verified; 6.0.2 fixed a pickaxe tag and the project lists a private inquiry form. [Pin history and separate shipped fixes](archive/nov-2026-receipts.md#w3-geology-and-tfmg-pin-history)

```sh
python3 tools/stage-geology-recipe-trial.py EXACT_GEOLOGY_JAR SCRATCH_INSTANCE/config/openloader/packs/minea-geology-paths
```

Creates 75 collision-free lowercase aliases with unchanged JSON (31 research, 26 filling, 17 draining, one mixing); stock 7,684 → 7,759 recipes in this control. Alternatively stage under the scratch world's `datapacks/minea-geology-paths` and toggle `/datapack disable "file/minea-geology-paths"` / `/datapack enable "file/minea-geology-paths"`. Use a new player or world copy for stock; disabling the pack does not undo research. Do not include these aliases in canonical exports. Local trial ZIP matched fresh staging byte-for-byte (`fe078b31192266b244f93c7b4cefd58b0edc2d08c4989501e82dede1135c6f19`).

| Injected fixture | Stock → aliases |
| --- | --- |
| GUI research with tin ingot (`progression-multiplayer-complete/`) | `Sn: 0b` → `Sn: 1b`, saved |
| Spout with bottle + 1,000 mB carbonated water (`spout-clear-gap.log`) | No change → `create_geology:carbonatedwaterbottle`, 750 mB left |
| Ammonia canister in Item Drain (`drain-mix-retry.log`) | No change → empty canister + 250 mB `create_geology:ammonia` |
| Heated mixer: sodium sulfate + coal + calcium carbonate (`drain-mix-retry.log`) | No change → `create_geology:sodiumcarbonate` + `create_geology:calciumsulfide` |

Water bottle, water bucket and brass controls passed. Earlier spout test was invalid (basalt in gap); the repeat cleared it and saved, but exit was not captured. Drain/mixer saved and exited 0. Fixture success is not survival progression.

The original uppercase warnings and missing tags remain. `create_geology:schist` and `create_geology:titaniumingot` resolve; `minecraft:schist`, `create_geology:titaniumongot`, the missing dark gneiss/deep granite/deep limestone/deep sandstone IDs and `heavymineralsdust` do not. Two nitrogen oxide blocks exist without their corresponding bucket IDs. No exact JSON consumers of the affected `iron_host`, `nitrogengases`, `metamorphic_rocks`, `alloy_temphighener` or `genericstone`/`genericstoneitem` tags in 113 server JARs; dynamic use and `building_blocks` impact remain untested. Do not remove members or substitute deposits just to quiet logs.

## Isolated trials and diagnostics

- `copycats/`: SHA-512-verified Simulated Copycats 1.3.2 (`6zbD44Qe`) alone added to both sides. Rendered Sable UDP join, grant of three Sticky Copycats, verified placement, save and exit 0. `assembly-copycats/`: stone + Sticky Copycat fell as a mass-3.0 body; UUID `a3cf3179-b3f8-460c-8332-1eb2aed9a677` survived restart. Both JVMs exited 0; shutdown log for `pool-13-thread-1` showed `ThreadPoolExecutor.getTask()`, not attribution to Copycats. Keep out of baseline: friction, gameplay assembly/disassembly and observer sync not tested. [Earlier W4](archive/nov-2026-receipts.md#w4-simulated-copycats-132-2026-11-18)
- AllTheLeaks `alltheleaks-1.1.16-1.21.1-neoforge.jar` + Citadel `2.7.1-1.21.1`: `Failed to instantiate constructor` / `VarHandler is null`. Upstream [#81](https://github.com/pietro-lopes/AllTheLeaks/issues/81) is adjacent (Forge 1.20.1, Citadel 2.6.3, AllTheLeaks 1.1.1). Maintainer says fix was not applied; reporter closed after minimal setup did not hang. Local boot and short heap samples do not clear long-session leaks.
- Pin audit: 122 of 144 Modrinth pins current, 22 newer (including prereleases), four external/embedded. Iris filtering identified Complementary r5.10. `aeronautics-1.3.3-trial/` changed only Aeronautics 1.3.2 → [1.3.3](https://modrinth.com/mod/create-aeronautics/version/demX2roU) across both SHA-512 JAR sets. Dedicated boot, rendered UDP join, command body mass 4.25, save and exit 0; no swivel reload, rope or shader behavior tested.

## Terrain and load

[Chunksmith 4.9.0](https://github.com/Kishku7/Chunksmith/blob/v4.9.0/_codegen/cog_sources/WorldGenRegionMixin.java) redirects vanilla's `ensureCanWrite` log; vanilla still refuses out-of-region writes (Geology iron/rutile, TFMG oil). The diagnostic is not the cause; usable distribution needs testing.

Two Chunksmith-on runs and one off run, all with aliases, same seed and 63 force-loaded chunks (`[-9,3]`–`[-1,9]`); each saved 177 FULL chunks. Relative to the first on run, off vs repeat-on differed in block states 169 vs 170 of 177 (59 vs 58 of 63 targets), heightmaps 12 vs 11 and biomes zero. Target counts (on/on/off): `gneissrutileore` 700/700/698, `rutileblock` 57/57/58, `hematiteore` 1,834/1,850/2,022, `tfmg:oil_deposit` 6/6/6. On/off settled at 20 TPS after 35 s, p95 4.8 vs 4.1 ms. No causal difference or speed ranking; compare repeated resource distributions across seeds, not byte equality alone.

### Stock dedicated chunk workload

`load-current-full/` vs `load-current-prepared/`: same 113-JAR ZIP, seed, Java 21 G1 1–4 GiB, six processors, no clients. Six 8×8 bursts far from spawn, fresh vs replay of saved world in a fresh JVM. Both exited 0, saved 384 FULL target chunks in 14 biomes.

| Measure | Fresh | Prepared |
| --- | --- | --- |
| Active 10 s TPS | 11.24, 15.94, 14.93, 15.63, 16.67, 20.00 | 20 in all six |
| Longest tick by burst (s) | 7.86, 2.63, 3.45, 2.86, 2.09, 2.03 | 0.645, 0.189, 0.309, 0.167, 0.108, 0.104 |
| Settled fresh ticks | 20 TPS; p95 2.0–2.8 ms | — |

Fresh post-full-GC heap 996/992/913/954 MiB (idle/rounds 2/4/6), peak RSS 3,179 MiB, largest GC pause 0.320 s (explicit). Replay confounds generation with saved-world/cache state; do not infer mod speedup, leak clearance or host capacity. Pregenerate the starting area and measure frontier stalls separately from TPS.

In the fresh patches: 1,854 cassiterite blocks (61 chunks, two areas), 1,264 hematite (11, one), 4,622 gneiss rutile ore (87, six), 12 oil deposits (eight, two). One seed shows clustering, not deposit continuity, spawn accessibility or frequency across seeds.

## Human playtest acceptance

Use a fresh Prism instance and disposable world. Record hashes, overlay, seed, coordinates and first failure; preserve server and both client logs. Keep Copycats out of the control.

1. **Flight:** Two authenticated players, Sable UDP verified, shaders off. Build and board a small unprogrammed craft; agree on takeoff, seat swap, docking, disassembly and reconnect. Save and restart while assembled; capture both views if they disagree.
2. **Progression:** With aliases, use in-game clues to mine tin, discover Sn and finish a fluid or heated mixing route without grants. Record time to output and confusing steps. Stock is the known negative control.
3. **Target client:** Same route and settings with Complementary off/on; measure frame pacing and check controls and visibility.
4. **Target server:** 10–15 players split between explorers and builders. Record Spark TPS/MSPT and peak stalls in fresh terrain; check playability for stationary users.

Only after the control passes, try Sticky Copycats on the same craft for traction, disassembly and observer visibility.
