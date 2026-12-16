# Redundant performance mods + APT feature cleanup — 2026-12-16

Status: pack inputs, registry, and APT config overrides updated; combined final pair/ZIP built and verified by fresh and restart dedicated boots on 2026-12-16. Client join and GUI gameplay remain untested.

## Approved changes

User approved the recommendations after reviewing overlap evidence:

- **Removed Graphene 2.1.1** (`!!!Graphene-2.1.1-1.21-1.21.1-NeoForge.jar`, Modrinth `rmZ2S4Yi` / `tJWeR9F1`, BOTH). Its particle, entity, and item optimizations overlapped the kept particle stack and pack performance mods; its author directs optimization users to OptiTritium. Kept **AsyncParticles 21.1.4.14**, which adds particle culling with Create/Sable/Polytone/Photon/EpicFight compatibility and had no conflict with the pack.
- **Removed Particle Core 0.3.3** (`particle_core-0.3.3+1.21+neoforge.jar`, Modrinth `RSeLon5O` / `2QF4NhZD`, BOTH). Kept AsyncParticles as the particle optimizer. Particle Core's configuration was mostly defaults and its useful type-specific reductions were unused.
- **Removed No See, No Tick 2.0.0** (`noseenotick-2.0.0.jar`, Modrinth `G3Ib70DM` / `jfiXrYaK`, BOTH). ServerCore already owns activation range; No See, No Tick is an older (Aug 2024) overlapping mob-freeze tweak that only activates with at least two nearby players.
- **Fixed stale Better Block Entities rows** in the mod lists. BBE 1.3.4 was already removed from the pack in commit `4e10f46` in favor of OBE 1.2.16; only stale CSV rows remained. OBE covers the vanilla BE set broadly, and both hook the same renderer/BE dispatcher paths, so keeping both would add double work with no marginal gain.
- **Disabled four remaining Adaptive Performance Tweaks automatic performance features**: `items`, `spawn`, `experience_orbs`, and `gamerules`. Their configs from the pinned APT 12.10.0 (`enabled=false`) replace the defaults; `sim_distance` and `view_distance` were already disabled. This removes the ServerCore feature overlaps logged at startup and the automatic high-load gamerule changes the pack does not want. Kept `arrows` and the protective features.

## Files changed

- `pakku/full-source/pakku.json` — removed project entries `graphene`, `particle-core`, `no-see-no-tick`.
- `pakku/full-source/pakku-lock.json` — removed the three lock projects; dropped the stale `RSeLon5O` entry from Fzzy Config's lock `required_dependencies` metadata (no retained JAR declares a Particle Core dependency; Particle Core depends on Fzzy Config, not the reverse).
- `research/candidate-trials/build_mod_registry.py` — added the four removed jars to `REMOVED` so registry regeneration keeps them marked removed.
- `research/mod-registry.csv` — regenerated; the four entries are `in_pack=no`, `status=removed`.
- `research/pack-mods.csv` — regenerated; all four removed entries are absent; pack rows match 588 lock projects + external/embedded expected count (657).
- `overrides/config/adaptive_performance_tweaks/{items,spawn,experience_orbs,gamerules}.cfg` — tracked APT configs with `enabled=false`.
- `/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/adaptive_performance_tweaks/` — private mirror for the same four files.
- `pakku/full-source/overrides.sha256` — four matching checksum lines added.

No tracked config, defaultconfig, or override referenced Graphene, Particle Core, No See No Tick, or Better Block Entities. No retained server JAR declared a dependency on any removed modid. Mod list regeneration/validation and override staging were run on the shared tree; the Coordinator thread will rebuild the combined pair/server ZIP and run the combined fresh boot to confirm removal + APT behavior together.

## Verification

### Receipt - Redundancy removal and APT config verification

- Exit: 0

Command:

```sh
bash -c 'python3 /var/opencode-tmp/redundancy-20261216/verify.py && python3 tools/validate-pack.py && /var/opencode-tmp/ruffenv/bin/python tools/check.py --self-test && /var/opencode-tmp/ruffenv/bin/python tools/check.py'
```

Output:

```text
manifest projects 588 removed present []
lock projects 588 removed present []
stale Particle Core dependency refs []
pack-mods rows for removed []
registry removed rows [('graphene', 'no', 'removed', 'user directive 2026-12-16: remove Graphene (redundant particle/entity optimizations)'), ('no-see-no-tick', 'no', 'removed', 'user directive 2026-12-16: remove No See, No Tick (ServerCore covers activation range)'), ('particle core', 'no', 'removed', 'user directive 2026-12-16: remove Particle Core (keep AsyncParticles)'), ('bbe', 'no', 'removed', 'user directive 2026-12-16: remove Better Block Entities (keep OBE)')]
APT configs tracked+private mirrored with enabled=false: 4
overrides.sha256 has all 4 new APT config entries
removed jars in baseline scan [('!!!Graphene-2.1.1-1.21-1.21.1-NeoForge.jar', ['graphene']), ('noseenotick-2.0.0.jar', ['noseenotick']), ('particle_core-0.3.3+1.21+neoforge.jar', ['particle_core'])]
retained jars declaring dependency on removed modids []
export pins and override checksums valid
SELF-TEST passed: failing check refused (exit 7), later checks skipped
== ruff ==
All checks passed!
== export pins and checksums ==
export pins and override checksums valid
== csv schemas ==
CSV schemas valid (5 files)
== pakku metadata ==
== unit tests ==
........................................................
----------------------------------------------------------------------
Ran 56 tests in 0.746s

OK
```

`bash pakku/stage-private-inputs.sh /var/opencode-tmp/diorama-20261215/private <tmp>/source` also completed successfully and staged all six APT config files (`sim_distance`, `view_distance`, plus the four new ones).

## Combined final build and dedicated verification (Coordinator, 2026-12-16)

The shared tree combined this cleanup with the Chipped/Athena removal, VMP/Sable VMP/Create Railways Navigator removal, Tailcraft 0.1.0, the EveryCompat Rechiseled blacklist, and the Aeronautical Explorations client-side external pin fix. `tools/build-pakku.sh` now runs Pakku's Modrinth export with `--no-server`: the native serverpack download is unused (the runnable server ZIP is built from the projected `server.mrpack`), and the manifest has 0 `SERVER` projects, so the exported native index still contained all 588 lock files in the tested build.

- **Pair:** `/var/opencode-tmp/final-removal-20261216/pair/` — `client.mrpack` 48,466,823 bytes, SHA-256 `daabb9eb8502b8a9cd2074bac900b94d6e220b708161080abd48f7b5ba2ccd84` (653 files); `server.mrpack` 48,444,114 bytes, SHA-256 `ab738098fefab0d274401230d58accb483c22b3077e0120ca0ac88bc47b87fdd` (607 files). Both contain embedded `tailcraft-0.1.0-neoforge.1.21.1.jar`, `mineaero_core-0.1.0.jar`, `alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar`, and `MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar`; all 6 APT configs ship with `enabled=false`; `aeronautical_explorations` is present on client and server; removed mods/pins are absent (the retained `railways-0.3.0-beta.2` jar is Create Steam 'n' Rails, not Create Railways Navigator).
- **Server ZIP:** `/var/opencode-tmp/final-removal-20261216/server.zip` 1.7 GB, SHA-256 `9583611ad4ac51fb788f59d1ed199c0831cb3e9b80df5d95191aefbf269f22cb`; fresh unzip to `server-run`, `online-mode=false` set only in that local test copy (not a shipped config).
- **Boot 1 (fresh world):** launch 2026-12-16T03:29:26Z, `Done (68.622s)` at 03:33:44Z, `Tailcraft is ready` at 03:33:53Z, clean `save-all flush` + `stop`, exit 0 at 03:34:05Z. Tailcraft created `config/tailcraft.json` (enabled=true, address) and 421-byte `config/tailcraft/server.key` (mode 600); helper RSS ~27 MB; sockets TCP 25565/25566 and UDP 25565/24454 listening; Java RSS ~10.0 GB while running; `Changing watch distance` lines: 0; EveryCompat Chipped/Rechiseled module mentions: 0; no removed-mod dependency errors. The pre-existing TryItOut 0.3.0-beta SableCompat `ClientLevel` classload exception in `tickChildren` remains unrelated.
- **Boot 2 (restart):** launch 2026-12-16T03:34:38Z, `Done (41.061s)` at 03:38:38Z, Tailcraft ready 03:38:47Z; address and key SHA-256 unchanged (`addr_stable=YES key_stable=YES`); helper restarted, clean stop exit 0 at 03:40:38Z. Again 0 `Changing watch distance` lines and APT logged no items/spawn overlap or gamerule-change messages.
- **Client status:** not verified on final combined pair. A preliminary workstation menu smoke test on the earlier `client-with-aero.mrpack` reached the main menu cleanly with no FTB/WorldWeaver prompt and Tailcraft/Aeronautical Explorations present, but took ~27m47s under severe host paging (12 GB heap was unsafe with user apps open; 14 GB also unsafe on that 31.9 GB workstation), reached the Create New World screen after a 4.7-minute datapack load, and did not create a world before GUI automation was stopped at the user's request. No final client import, server join, Sable UDP authentication, or F3/gameplay test was performed.

### Receipt - Combined removal final pair and server ZIP build

- Exit: 0 (canonical `bash tools/build-pakku.sh ...` and `python3 tools/build-server-zip.py ...`; outputs retained under `/var/opencode-tmp/final-removal-20261216/`, local artifacts not committed).

### Receipt - combined removal boot1

- Exit: 0

Command:

```sh
bash /var/opencode-tmp/final-removal-20261216/boot1.sh
```

Output:

```text
gate avail_kb=14638044
SERVER_EXIT=0 TC_READY=1
[03:34:03] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (mars): All chunks are saved
```

### Receipt - combined removal restart boot2

- Exit: 0

Command:

```sh
bash /var/opencode-tmp/final-removal-20261216/boot2.sh
```

Output:

```text
gate avail_kb=14557864
SERVER2_EXIT=0 TC_READY=1
persist addr_stable=YES key_stable=YES tc_ready=1
[03:40:36] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (mars): All chunks are saved
```
