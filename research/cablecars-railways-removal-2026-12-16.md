# Create Cablecars + Railways Untold removal — 2026-12-16

Status: removed from pack inputs; candidate pair rebuilt on top of the seven-mod addition commit `841f690`; fresh dedicated boot, restart persistence, and a workstation client join were tested. **The client join session ended in a server watchdog crash (`HostileSkies` Lookout sub-level + Sable entity collision), so gameplay verification is not clean** — details below. No publication approval; distribution gate remains blocked.

## What changed

- Removed **Railways Untold 1.2.2** (`railwaysuntold-1.21.1-neoforge-1.2.2.jar`, Modrinth `R7r9n6Wu`, version `guWxFvi4`, side BOTH, sha512 `36f7f2f6…e308`, sha1 `a6ca8ffa…07a48`, 1,725,755 bytes) from `pakku/full-source/pakku.json` and `pakku/full-source/pakku-lock.json`.
- Removed **Create Cablecars 1.1.2** (`cablecars-1.1.2.jar`, CurseForge project `1691619`, CF file `9849211`, side BOTH, sha512 `3b910053…93f8`, sha1 `ccc90e05…0a7`, 2,120,554 bytes) from `pakku/full-source/export-pins.json` external refs.
- Removed the tracked and private `overrides/config/cablecars-server.toml` and its `.pakku/overrides/config/cablecars-server.toml` mirror line from `pakku/full-source/overrides.sha256`.
- Updated `research/mod-registry.csv` rows to removed and dropped both rows from `research/pack-mods.csv` (CSV written through Python's CSV writer).
- Kept Create Steam 'n' Rails (`railways-0.3.0-beta.2+neoforge-mc1.21.1.jar`), which is a separate mod. No retained JAR in the server set declares a dependency on either removed mod (checked all `mods.toml`/`neoforge.mods.toml` and lock dependency lists). This also removes `create_railways_navigator` (already removed earlier) and `railways`-adjacent references remain only for Steam 'n' Rails.
- Preserved the seven additions from commit `841f690` (Exposure: Polaroid 1.1.6, Scholar 1.2.11, Horseman 1.5.15, Chalk 2.0.6, Chalk: Chars 1.0.1, Sooty Chimneys 1.3.5, Thief 1.2.7).

## Candidate artifacts (2026-12-16)

Built with `tools/build-pakku.sh` from `/var/opencode-tmp/diorama-20261215/private` using the pinned Pakku 1.5.0 JAR; local artifacts are under `/var/opencode-tmp/cable-rail-removal-20261216/` (outside Git).

- Client MRPACK: 48,468,005 bytes, SHA-256 `46b6582d30edc139ba3938e5967192746d84545c1f0e38a8036e6a53e5cb944c`, 658 mod files.
- Server MRPACK: 48,445,296 bytes, SHA-256 `6664208d38d83cd606776982d482af12f314c57e716ddc37b03622d45aed5ac1`, 612 mod files.
- Server ZIP: 1,790,850,337 bytes, SHA-256 `7d2eb7cf2d3473d407e6140139ac9b168cdd19474e89cbe3df1027af2ecd1770`.
- Pair inspection (`pair-check.receipt`): `cablecars` and `railwaysuntold` absent from both `modrinth.index.json` and override entries; Cablecars config absent; Steam 'n' Rails `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar` present; all seven additions present on both sides.

## Verification

### Dedicated server, fresh world (boot 1)

- Full receipt/log: `/var/opencode-tmp/cable-rail-removal-20261216/timeline.txt`, `server.out` (copied to `boot1-crash.out`), `crash1.txt`.
- Launch gate `MemAvailable` 12,657,360 kB. `Done (81.855s)` at 12:42:55Z; Tailcraft ready at 12:43:05Z; TCP+UDP 25565/24454 listening; helper RSS ~27 MB. Host had ~3.6 GB available while Java RSS reached ~10.6 GB (inside the 11 GiB gate only at launch).
- Server loaded the expected mod set (658 client JARs; Cablecars and Railways Untold absent; Steam 'n' Rails and all seven additions present). No Tailcraft or removal-related boot exceptions.
- `online-mode=false` was used only on the isolated local test copy; production default remains `online-mode=true` in the server ZIP. The test server temporarily had whitelist enabled; the Windows client's offline UUID (`90519b34-…`) did not match the whitelist entry (`ffd60dc0-…`), so the test operator disabled `white-list` for this isolated test (`05:25:13Z`). This is not a pack change.
- **First registered join succeeded**: client connected over LAN `192.168.0.71:25565` at 05:26:14Z; Login Protection validated after 5 s; Sable `UDP authentication complete` for `/192.168.0.209` at 05:26:28Z; Chunksmith hello arrived with no LOD renderer; SSRD requested 128 chunks; no missing-mod/Sable-UDP failures.
- One server tick stall at initial join: `Can't keep up! Running 51034ms or 1020 ticks behind` at 05:27:21Z (during initial chunk generation/login).
- **Live session later ended in a server crash**: server tick stopped ~05:33:15Z; Watchdog reported `A single server tick took 180.00 seconds` and `ServerHangWatchdog detected that a single server tick took 180000000.00 seconds` at 05:36:15Z; process exited 05:36:30Z (not a clean stop). Crash report: `/var/opencode-tmp/cable-rail-removal-20261216/server-run/crash-reports/crash-2026-12-16_05.36.17-server.txt` (copied to `crash1.txt`). Server thread stack: `ServerLevel.tick → ItemEntity.tick → Entity.move → Sable redirect collideRedirect → SubLevelEntityCollision.collide → LocoNautics skipCutBlocks → LevelAccelerator.getBlockState → LevelChunkSection.getBlockState → PalettedContainer.get` (RUNNABLE). Crash snapshot shows a HostileSkies raid sub-level `Lookout` (uuid `a1735f7e-f5ed-4b16-89df-81bbd928f9b0`, center `-66.69,117.91,-338.16`, `bodyValid=true`, added at tick 54001); HostileSkies spawned the Lookout raid at 05:30:02Z. This points to a Sable/LocoNautics/HostileSkies entity-collision stall rather than the removed mods, but was not isolated further; no fix was attempted.
- Workstation client side (separate agent): menu reached in 765.841 s, 778 mods footer, no Cablecars popup and no FTB/WorldWeaver screens; mod list matched; first join loaded terrain; after respawn at `39.34, 69.88, -360.50` (river biome) F3 showed 31 fps at 99% heap (`14228/14336 MB`, +309 MB/s allocation), no client crash/OOM. Client timed out (`Client disconnected with reason: Timed out`) at 05:35:15Z because the server was already stalled, and got `Connection refused` when it later tried to rejoin the dead server. Second-load (quit-to-title/rejoin) and single-player tests were not completed.

### Dedicated server, restart (boot 2)

- Receipt/log: `/var/opencode-tmp/cable-rail-removal-20261216/timeline-restart.txt`, `server-restart.out`, `server-restart.exit`.
- Gate `MemAvailable` 14,230,156 kB. `Done (40.458s)` at 13:46:04Z; Tailcraft ready at 13:46:13Z; clean stop exit 0 at 13:46:22Z; HostileSkies `Saved 0 raid(s)`; no watchdog/crash. Restart persisted world, configs, and Tailcraft helper address/key setup; confirms the crash was tied to the live Lookout/entity collision, not a boot-time failure.

### Fence

- `python3 tools/validate-pack.py`: export pins and override checksums valid.
- Fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py --self-test && ... tools/check.py`): passed before the final record edit; rerun after this edit.

## Known limits / follow-ups

- Client join was verified once; second-load/rejoin and single-player were skipped and the session crashed on the server watchdog. Do not call the pair gameplay-clean.
- The crash is likely an existing Sable + LocoNautics + HostileSkies interaction exposed by a hostile airship spawn; isolate/reproduce separately before relying on long survival sessions. EMI also logged `ClassNotFoundException: com.blackgear.vanillabackport.common.registries.ModItems` while registering repair recipes on the client (non-fatal; unrelated to the removed mods, worth a separate check).
- Distribution gate remains blocked; these are private candidate inputs only.
