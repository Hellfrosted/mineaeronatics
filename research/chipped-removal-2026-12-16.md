# Chipped purge, Athena removal, and EveryCompat Rechiseled blacklist — 2026-12-16

Status: Chipped and its Chipped-only library Athena are removed from pack inputs; EveryCompat is configured to skip Rechiseled modules. Fresh export, server ZIP, dependency scan, and dedicated boot verified on Debian. Client join/playtest not run.

## What changed

- Removed **Chipped 4.0.2** (`chipped-neoforge-1.21.1-4.0.2.jar`, Modrinth project `BAscRYKm`, version `eqVowbGc`, side BOTH) and **Athena 4.0.6** (`athena-neoforge-1.21.1-4.0.6.jar`, Modrinth project `b1ZV3DIJ`, version `dJgL278E`, side BOTH, MIT) from `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, and `research/pack-mods.csv`; both are marked removed in `research/mod-registry.csv`.
- Dependency check found no retained mod requiring Chipped or Athena. Athena is Chipped's connected-textures library and was removed as Chipped-only; Resourceful Lib and other shared libraries remain for their other dependents.
- Added tracked `overrides/config/everycomp-hazardous.toml` (mirrored to the private `.pakku/overrides/config/everycomp-hazardous.toml`, checksum updated in `pakku/full-source/overrides.sha256`, SHA-256 `be1788a88766237b2dd56cb7534877a3ef0132d90ca42346be53f56d3f86dbc7`). It sets EveryCompat's module blacklist to `["rechiseled"]`; EveryCompat filters modules by the target mod id (`chipped` and `rechiseled`). With Chipped purged from the pack, only Rechiseled needs the blacklist entry.
- Updated `research/candidate-trials/build_mod_registry.py` and regenerated the tracked mod lists; no hand-written CSV edits.

## Verification

- Canonical Pakku pair export succeeded from the private witness inputs; `tools/build-server-zip.py` produced a 614-mod server ZIP (1019 entries, 1793.3 MB). Neither the pair nor the ZIP contains Chipped or Athena paths.
- Fresh extraction of the server ZIP, EULA accepted, Java 21, runtime flock held, fresh world: `Done (85.176s)`, world chunks saved, clean stop, exit 0 (~341 s total). The shipped server config has `blacklist = ["rechiseled"]`.
- EveryCompat module registration log lists Another Furniture, Bountiful Fares, Create, Create: Storage, Dawn Of Time, Farmer's Delight, Friends&Foes, Functional Storage, Handcrafted, Macaw's Bridges/Fences/Roofs/Windows, Quark, Storage Delight, Storage Drawers, and VanillaBackport — no Chipped or Rechiseled modules. `athena` is absent from the log; the only `chipped` string matches are the local scratch directory path `/var/opencode-tmp/chipped-removal-20261216/`.
- Full fence (`tools/check.py --self-test` + `tools/check.py`) run after edits; result in the fence receipt below.
- Not run: client rendered join/gameplay, performance measurement after removal, existing-world migration for removed Chipped blocks/items, publication gates.

## Receipts

### Receipt - Chipped/Athena pair export and server ZIP build

- Exit: 0

Commands:

```sh
bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/chipped-removal-20261216/pair
python3 tools/build-server-zip.py --source /var/opencode-tmp/chipped-removal-20261216/pair/server.mrpack --output /var/opencode-tmp/chipped-removal-20261216/server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java
```

Key output:

```text
server.zip: 614 server mods, 1019 entries, 1793.3 MB
```

### Receipt - Chipped/Athena removal dedicated boot and artifact verification

- Exit: 0

Commands (abbreviated; full log in local `/var/opencode-tmp/chipped-removal-20261216/receipts.md`):

```sh
sha256sum /var/opencode-tmp/chipped-removal-20261216/pair/client.mrpack /var/opencode-tmp/chipped-removal-20261216/pair/server.mrpack /var/opencode-tmp/chipped-removal-20261216/server.zip
```

Output:

```text
4e0cc3c6bdf381d449a750d17a09f55d639b4f044f5baeba729c18a94ea8e493  /var/opencode-tmp/chipped-removal-20261216/pair/client.mrpack
9df02e228d93b94e29f23e7457aa845ca7cfa1181582186ea5eae5bddbf48f2d  /var/opencode-tmp/chipped-removal-20261216/pair/server.mrpack
b69550473c2c3cc6fe3f03917bab32a05a14f56050ceeaf858b7b65556dd2ed3  /var/opencode-tmp/chipped-removal-20261216/server.zip
server-run mods: no chipped/athena jars
[02:15:29] [Server thread/INFO] [minecraft/DedicatedServer]: Done (85.176s)! For help, type "help"
exit=0
server_zip_entries 1019 chipped_or_athena []
client.mrpack files 655 chipped_or_athena []
server.mrpack files 610 chipped_or_athena []
```

EveryCompat modules logged during that boot:

```text
Another Furniture @ everycomp
Bountiful Fares @ everycomp
Create @ everycomp
Create: Storage @ fxntstorage
Dawn Of Time @ everycomp
Farmer's Delight @ everycomp
Friends&Foes @ everycomp
Functional Storage @ everycomp
Handcrafted @ everycomp
Macaw's Bridges @ everycomp
Macaw's Fences and Walls @ everycomp
Macaw's Roofs @ everycomp
Macaw's Windows @ everycomp
Quark @ everycomp
Storage Delight @ everycomp
Storage Drawers @ everycomp
VanillaBackport @ everycomp
```

### Receipt - fence after Chipped/Athena edits

- Exit: 0

Command:

```sh
PATH=/var/opencode-tmp/venv/bin:$PATH python3 tools/check.py --self-test && PATH=/var/opencode-tmp/venv/bin:$PATH python3 tools/check.py
```

Output:

```text
SELF-TEST passed: failing check refused (exit 7), later checks skipped
== ruff ==
All checks passed!
== export pins and checksums ==
export pins and override checksums valid
== csv schemas ==
CSV schemas valid (5 files)
== pakku metadata ==
== unit tests ==
[stderr]
........................................................
----------------------------------------------------------------------
Ran 56 tests in 0.520s

OK
```
