# Train consolidation — 2026-12-16

Status: private candidate inputs updated and verified with fresh and restart dedicated
server boots, plus a workstation client smoke test (title screen, creative world creation,
clean close). Gameplay/precise train-feature checks remain open. No publication approval;
distribution gate remains blocked.

## What changed

- Updated **Create Train Parts** from 0.6.1 (`hIS9Wkk7`) to **0.7.0**
  (`create_train_parts-0.7.0-1.21.1-6.0.10-281.jar`, Modrinth version `KSmAPzBl`,
  sha512 `9284b4fbd94af348e390a20cc1723b218535961980440889be91c25986048761a425038e5d6979921152c655e585f77044c9a5d58c32847c0bb2d140420e146d`,
  sha1 `369292fd77f4078ebc15c0a8f1d2e4a5eac9326b`, 1,630,977 bytes, side BOTH) in
  `pakku/full-source/pakku.json` and `pakku/full-source/pakku-lock.json`.
- Removed seven train/rail addons from `pakku/full-source/pakku.json` and
  `pakku/full-source/pakku-lock.json` (Create Dual Gauge Track also removed from the
  external refs in `pakku/full-source/export-pins.json`):
  - **Create: Threaded Trains** `createthreadedtrains-neoforge-1.21.1-1.0.0.jar`
    (Modrinth `ry1hvo4l`; thread-safety/freeze risk).
  - **Track API** `TrackAPI-1.21.1-neoforge-1.3.jar` (Modrinth `HUL3JKm5`; unused
    library).
  - **Create: Immersive Signals** `extended-signals-common-1.9.35-beta-git-70c423f-t2026-10-24T12-12-05.127942200Z-1.21.1.jar`
    (Modrinth `cxiA1g35`; no content pack installed).
  - **Modern Train Parts** `moderntrainparts-0.2.5-neoforge-mc1.21.1-cr6.0.10.jar`
    (Modrinth `l2cuppxH`; pantograph role now covered by Create Train Parts 0.7.0).
  - **Create Train Utilities (Create Train Doors)** `trainutilities-neoforge-3.1.0.jar`
    (Modrinth `MeF3ulWd`; overlapping passenger-stock addon).
  - **Create Dual Gauge Track** `create_dual_guage_track-2.0.1-neoforge-1.21.1.jar`
    (external pin; CurseForge `CF 9516609`; narrow-gauge niche, ARR notice).
  - **Create: Parallel Tracks** `create_parallel_tracks-1.0-SNAPSHOT.jar` (Modrinth
    `AKVCHOkH`; snapshot jar, provenance-thin).
- Kept **Create**, **Create: Steam 'n' Rails** `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar`,
  **Create: Loconautics** `loconautics-0.1.4BETA.jar`, **Create Train Parts 0.7.0**,
  **Create: Blocks & Bogies**, **Create: Train Lights**, and **Create: Rail Grinding**.
- Updated `research/mod-registry.csv` and `research/pack-mods.csv` through
  `research/candidate-trials/build_mod_registry.py` (also restored the existing
  Cablecars/Railways Untold removal entries into the generator so regeneration does not
  revert them; corrected a nullable slug read for the type checker).
- Scanned every JAR in the 609-JAR server set (`mods.toml`/`neoforge.mods.toml`
  dependency blocks): **zero retained dependents** on the seven removed mod ids.
  `architectury` is still required by 15 remaining mods and `dragonlib` by 2; neither is
  orphaned by this removal.

## Candidate artifacts (2026-12-16)

Built with `tools/build-pakku.sh` from `/var/opencode-tmp/diorama-20261215/private`
using the pinned Pakku 1.5.0 JAR; local artifacts are under
`/var/opencode-tmp/train-consolidation-20261216/` (outside Git).

- Client MRPACK: 48,464,699 bytes, SHA-256
  `a3d0160863da819c775efaece8fdd238efb6251643721ae1a8db39226e60b6e4`,
  647 mod files (+4 resource/shader index files; 651 index files total).
- Server MRPACK: 48,441,990 bytes, SHA-256
  `ab3be95f2ab15c89860403a1063c34ba588d1f4045d10b3f6b43309eb75d01c7`,
  605 mod files.
- Server ZIP: 1,783,359,011 bytes, SHA-256
  `d75f6ac4e9ed290d2f3f0e1a34bbcff197111cebee203326a3e2a0dd698cfc3b`
  (609 server mods after embedded overrides, 1017 entries).
- Receipts: `build.receipt`, `server-zip.receipt`, `pair-check.receipt` in the artifact
  directory. Pair inspection confirms all seven removed JARs are absent from both
  MRPACKs; Create Train Parts 0.7.0, Loconautics, Steam 'n' Rails, Blocks & Bogies,
  Train Lights, Rail Grinding, and Pantographs & Wires are present.

## Verification

### Dedicated server, fresh world (boot 1)

- Receipt/log/state: `fresh-boot.receipt`, `timeline.txt`, `server.out`,
  `boot-state.txt`, `server.exit`.
- Gate `MemAvailable` 12,400,184 kB (≈11.83 GiB) at launch 2026-12-16T19:53:49Z;
  `Done (68.937s)` at 19:58:40Z; Tailcraft ready at 19:58:51Z; clean save/stop with exit
  code 0 at 19:59:00Z.
- Runtime state at ready: Java RSS 10,257,364 kB; Tailcraft helper RSS 27,308 kB;
  TCP 25565 and UDP 25565 listening. Tailcraft created `config/tailcraft.json` and
  `config/tailcraft/server.key` (mode 600). No removed-mod references or
  removal-related boot exceptions in `server.out`.
- Test server copy used `online-mode=false` for the isolated local run; the built server
  ZIP default remains `online-mode=true`. All workshop dimensions saved; no watchdog or
  out-of-memory event.

### Dedicated server, restart (boot 2)

- Receipt/log/state: `restart-boot.receipt`, `timeline-restart.txt`,
  `server-restart.out`, `restart-state.txt`, `server-restart.exit`.
- Gate `MemAvailable` 11,832,336 kB (≈11.28 GiB) at launch 2026-12-16T20:03:57Z;
  `Done (44.897s)` at 20:08:35Z; Tailcraft ready at 20:08:45Z; clean stop exit 0 at
  20:08:55Z.
- Runtime state: Java RSS 10,098,456 kB; Tailcraft helper 27,136 kB; TCP 25565 connect OK;
  TCP+UDP 25565 listening. Tailcraft server key hash stable
  (`495c9e90c17969d14139ca50be65b1cf134ad9cd4aaae813ccc67ed3fb424a4b` before and after).
  World and Tailcraft config persisted; no removed-mod references or boot exceptions.

### Workstation client smoke test (exact client archive)

- Exact client MRPACK `a3d01608…e6b4` (SHA-256 prefix/suffix) was imported into a fresh
  Prism instance (`mineaeronatics-train-smoke`) at 14 GB heap. JVM start 12:19:57
  (Azul Zulu 21.0.13.1); title screen first visually confirmed 12:33:53 (~13m56s after
  JVM start; 771 mods in footer). Single-player Creative world created, player joined,
  first world render 12:48:11, clean window-close/save/exit 13:03:36. No crash, FATAL,
  OOM, or mixin apply failure.
- Mod presence confirmed in instance: Train Parts 0.7.0, Blocks & Bogies 1.0.8,
  Loconautics 0.1.4BETA, Rail Grinding 1.2.2, Steam 'n' Rails 0.3.0-beta.2, Train Lights
  1.2.0. Removed mods absent: Threaded Trains, Track API, Immersive Signals, Modern Train
  Parts, Train Utilities, Dual Gauge Track, Parallel Tracks. `Create Train Parts` tab
  registration is confirmed from the jar and items appeared in EMI search; a clean
  screenshot of the dedicated creative tab was not captured (open gap).
- New severe-world flags observed during the smoke: YAMO synchronous structure scan of
  15,305 structures (2% after ~6 min, projected ~4.8 h) coincided with tick stalls and
  two ~40s ModernFix server watchdog errors; EMI in-world reload took ~9m43s (search NPE
  while index unready); heap hit 90% warning at 14 GB; Cosmonautics/Sable world-size
  prompt appeared unanswered; Chunksmith/StreamsReflowing worldgen warnings. Log details
  are queued in `research/client-log-followups-2026-12-16.md`. No pack inputs changed for
  these flags.

### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid.
- Full fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python
  tools/check.py --self-test && ... tools/check.py`): run and recorded in
  `fence.receipt` after the final record/changelog edit.

## Known limits / follow-ups

- Client join / single-player gameplay for this exact pair is tracked below
  (workstation smoke test). Dedicated boots prove startup and persistence, not gameplay.
- **Create: Pantographs & Wires 1.21.1-beta-0.2.3-C6** (`pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar`,
  Modrinth `VzdCnMqW`) remains installed. It was discovered after the approved removal
  list and overlaps Create Train Parts 0.7.0's catenary/pantograph feature; it was not
  removed because it was outside the approved directive. Decide separately whether to
  remove it.
- Train Parts 0.7.0's new catenary/electrification features and the retained train mods
  have not been exercised in gameplay; only server/client load verification is done.
- Distribution gate remains blocked; these are private candidate inputs only.
