# Client smoke fixes — configs + Backported Spellbooks — 2026-12-16

Status: private candidate inputs updated, fenced, built, and fresh-dedicated-boot
verified. Workstation client smoke retest requested for the exact new client archive;
results not yet reported. No publication approval; distribution gate remains blocked.

## What changed

### 1. Backported Spellbooks 0.1.2 removed

The 13:06 workstation smoke log (`mineaeronatics-train-smoke`) showed five EMI
repair-recipe failures with the same cause:

```text
java.lang.NoClassDefFoundError: com/blackgear/vanillabackport/common/registries/ModItems
  at backportedspellbooks@0.1.0/...ModExtendedWeaponTiers.java:22
  at ...ModExtendedArmorMaterials.java:32
  at ...emi...VanillaPlugin.addRepair(...)
```

Installed `VanillaBackport-neoforge-1.21.1-1.2.2.jar` moved the class to
`com/blackgear/vanillabackport/common/registries/items/ModItems.class`.
`backportedspellbooks-0.1.2.jar` (CurseForge project 1543731, file 8158731) was
checked against the CurseForge files API: 0.1.2 (2026-05-28) is still the newest
file. No retained JAR declares a dependency on `backportedspellbooks` (scanned
all 600+ server JARs' `mods.toml` metadata; 0 hits).

- Removed the external pin `mods/backportedspellbooks-0.1.2.jar` from
  `pakku/full-source/export-pins.json`.
- Added the removal to `research/candidate-trials/build_mod_registry.py` and
  regenerated `research/mod-registry.csv` / `research/pack-mods.csv`
  (pack 651 = lock + external refs + embedded; 651 expected rows).
- Pair check confirms the JAR is absent from both MRPACKs and `server.zip`.

### 2. Generated configs canonicalized; YAMO structure scan disabled

The client smoke showed FML rewriting seven configs on the workstation instance
(quark, mineaero_core, create_connected, thaumaturge, electroenergetics,
aeronautics, create_fantasizing). Replaced tracked overrides with the exact
canonical files emitted by the pinned JARs during the fresh server boot
(`/var/opencode-tmp/macos-optional-20261216/server3-run/config`), preserving all
configured values; old custom balance provenance comments were dropped because
FML treats them as obsolete file format. Added the two previously-unshipped
generated files:

- `overrides/config/quark-common.toml` (canonical).
- `overrides/config/yammo-common.toml` with `lazyDFU = true`,
  `autoStructureUpgrade = false`, `asyncStructureUpgrade = false`,
  `displayStructureUpgradeMessage = true`, `fixMemoryIssues = true`,
  `removeFunctionDatapacks = []`. The `autoStructureUpgrade = false` gate stops
  YAMO's synchronous "15,305 structures" join scan that coincided with the
  42.3s/40.0s server tick stalls in the smoke run. With async=false and lazy
  auto-scan off, the auto structure-scan path is skipped (verified in the pinned
  1.0.6 JAR: `StructureTemplateCache` defers upgrade to the
  `autoStructureUpgrade`/`asyncStructureUpgrade` gates; `runScanSync` requires
  `!asyncStructureUpgrade` but is reached only from a started scan).

Updated `pakku/full-source/overrides.sha256` and synced the private mirror
`/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/`. Canonical values
were otherwise unchanged (diff only comments/existing generated keys).

### 3. Issues resolved by earlier removals / left as known noise

- ExMI Rechiseled plugin failure `NoClassDefFoundError:
  com/supermartijn642/rechiseled/chiseling/ChiselingRecipes` was an old ExMI
  integration compiled against a different Rechiseled package. Rechiseled,
  Rechiseled: Create, Handcrafted, Create: Food, Extra Delight were already
  removed by the perf-cut snapshot; ExMI skips the integration when Rechiseled
  is absent. Confirmed absent from the new pair.
- Expected/non-fatal noise not changed: C2ME `Static binding violation ...
  getBuryContribution` visibility warning; LMFT "some tags are a bit cooked"
  (16 missing IDs across mod tags); Epic Fight offline web-server
  `ConnectException`; Tectonic `fabric:overlays` unknown `tectonic:config`
  condition; `MC3-Zouzs-Edition-1.0.zip` missing `pack.mcmeta`.
- Cosmonautics/Sable first-join world-border prompt is a client chat prompt, not
  config (no server-side world-size config); answer [Yes] in singleplayer or
  `/worldborder set 40000`. No pack change.

## Candidate artifacts (2026-12-16, log-fixes2)

Built with `tools/build-pakku.sh` from `/var/opencode-tmp/diorama-20261215/private`
with Pakku 1.5.0 JAR; artifacts outside Git under
`/var/opencode-tmp/log-fixes2-20261216/`.

- Client MRPACK: 48,465,147 bytes (647 index files, 647 jars; 651 entries incl.
  non-mod index files), SHA-256
  `5f948aea07eea45fc8e18f467875ece721e2ca022203f262d3c20e7f4b3ad78a`.
- Server MRPACK: SHA-256
  `380ab2450ea221c8f5e35f4ebebfc8a7d39a47151826336771b9bb923147de8c`
  (599 jars).
- Server ZIP: 1,737,017,716 bytes, SHA-256
  `decaf24f7fa5bd33e7f3d4b921f2c9e159e5968cd2ae3b1a209ecb0bc03ff762`
  (603 server mods, 1012 entries).
- Pair check (`pair-check.receipt`): removed Backported Spellbooks + six perf-cut
  mods + seven train-consolidation mods absent; Tailcraft, Loconautics, Train
  Parts 0.7.0, Steam 'n' Rails, Blocks & Bogies, Train Lights, Rail Grinding
  present; all 8 config overrides inside both MRPACKs byte-match tracked
  `overrides/`.
- Receipts: `build.receipt`, `server-zip.receipt`, `pair-check.receipt`,
  `fence.receipt`, `fresh-boot.receipt`.

## Verification

### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid;
  CSV schemas valid (5 files).
- `/var/opencode-tmp/venv/bin/python tools/check.py --self-test && ... --check`:
  Ruff, export pins/checksums, Pakku metadata, CSV schemas, 69 unit tests passed.

### Dedicated server, fresh world

- Receipt/log/state: `fresh-boot.receipt`, `timeline.txt`, `server.out`,
  `state.txt`, `exit`.
- Launch 2026-12-16T22:00:28Z (log clock 14:00:28), gate MemAvailable
  12,086,908 kB (~11.53 GiB); `Done (76.665s)` at 14:05:06 (22:05:07Z);
  Tailcraft ready at 14:05:16 (22:05:16Z), creating
  `config/tailcraft.json` (enabled true, 154-char address) and
  `config/tailcraft/server.key` (421 B, mode 600); save/stop exit 0 at 14:05:24
  (22:05:24Z). Runtime state: Java RSS 10,129,096 kB; Tailcraft helper RSS 26,964 kB;
  TCP+UDP 25565 listening.
- No YAMO structure-scan/upgrade activity in `server.out`; no scanned jar from the
  removed list. All 8 modified config files in `server-run/config/` are
  byte-identical to tracked `overrides/config/` after boot.
- The fresh boot still logs expected `is not correct. Correcting` for the two
  partial `defaultconfigs/` files (`create-server.toml`,
  `create_submarine-server.toml`, NeoForge merges the partial defaults) and for
  three generated-first-boot configs not tracked in overrides
  (`netherexp-common.toml`, `ntgl-server.toml`,
  `create_enchantment_industry-server.toml`); none are tracked override
  rewrites.
- Existing unrelated error noise matches earlier boots (`MixinHelper` field
  introspection, `RuntimeDistCleaner` client-class probes, KubeJS/item parse
  warnings); no watchdog/OOM and no Tailcraft failure. Test copy used
  `online-mode=false` and `white-list=false`; server ZIP defaults remain
  `online-mode=true`, `white-list=true`.

### Dedicated server, restart (also serving LAN join test)

- Receipt/log/state: `restart-boot.receipt`, `timeline-restart.txt`,
  `server-restart.out`, `restart-state.txt`.
- Launch 2026-12-16T22:07:29Z (log clock 14:07:29), gate MemAvailable
  12,479,216 kB; `Done (35.052s)` at 14:10:51 (22:10:51Z); Tailcraft ready at
  14:11:05 (22:11:05Z); server left running for the workstation LAN join test.
  Runtime state: Java RSS 10,124,276 kB; helper RSS 26,912 kB; TCP+UDP 25565
  listening. Tailcraft key hash stable (`7543f601...`), address prefix stable.
  No YAMO structure scan; no removed jar scanned.

### Workstation client smoke retest

- New client archive served at `http://192.168.0.71:8765/client.mrpack`; sent to
  the workstation agent with checklist: fresh instance, menu time, new
  singleplayer world, YAMO scan/tick-stall absence, EMI reload/plugin and repair
  recipes, Cosmonautics prompt, expected harmless noise, screenshots/logs.
- Result: pending.

## Known limits

- Client side of this exact pair remains unverified until the workstation smoke
  report lands; earlier smoke findings are from the pre-fix train-consolidation
  client.
- Other client log follow-ups in `research/client-log-followups-2026-12-16.md`
  (Chunksmith/StreamsReflowing worldgen warnings, EMI initial reload slowness,
  AllTheLeaks 90% heap warning, Diorama tile bake timings) were not changed by
  this pass.
- Private candidate only; distribution gate remains blocked.
