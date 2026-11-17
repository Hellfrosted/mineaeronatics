# Expansion batch: 2026-11-16

This batch promotes five practical entries from the original candidate list. The decision uses published artifacts and dependency declarations as evidence, not as an absolute compatibility veto; the pack still requires runtime testing.

| Mod | Exact artifact | Dependency handling | Decision |
| --- | --- | --- | --- |
| Comforts | [9.0.5+1.21.1](https://modrinth.com/mod/comforts/version/3kpPjcTc), NeoForge | No required dependencies in the version API | Added |
| Etched | [5.1.0](https://modrinth.com/mod/etched/version/h6eJfwiW), NeoForge | Sophisticated Core is optional only | Added |
| Numismatics | [1.1.0](https://modrinth.com/mod/numismatics/version/kVi3TESX), NeoForge | Create is required and already present | Added |
| Functional Storage | [1.21-1.5.7](https://modrinth.com/mod/functional-storage/version/FWnouoF2), NeoForge | Titanium is required; Titanium [1.21-4.0.56](https://modrinth.com/mod/titanium/version/ipoFMkfv) added | Added |

Primary artifact metadata and hashes are recorded in the corresponding `.pw.toml` files under [`pack/mods`](/home/debian/.t3/projects/mineaeronatics/pack/mods). These additions increase the experimental manifest; they are not yet runtime-approved. Functional Storage and Numismatics should receive focused storage/economy testing, while Etched should be checked for client audio/resource behavior.

## Server/performance batch

The next inventory pass added three server-side trials:

- [Chunksmith 4.9.0](https://modrinth.com/mod/chunksmith/version/Po0AayNO), for pre-generation and LOD transfer.
- [C2ME NeoForge 0.4.0-alpha.0.124](https://modrinth.com/mod/c2me-neoforge/version/VACgDPOc), an explicitly experimental chunk-performance build.
- [Fast Async Backups 1.0.0](https://modrinth.com/mod/fastasyncbackups/version/9MexhgnS), whose artifact internally identifies as `worldbackup` / “World Backup” and whose changelog specifically addresses Sable/Create Aeronautics backup compatibility.

These are deliberately trials rather than release approvals. C2ME needs dedicated-server stability testing, Chunksmith needs a pregen/LOD session, and Fast Async Backups needs an actual backup and restore test.

### Naming and overlap check

“Simple Backups” is not a second mod in this manifest. It is the Modrinth version display name for the same `fastasyncbackups` project and the same `worldbackup-3.0.0.jar` artifact. The artifact contains one `worldbackup` NeoForge mod (`WorldBackupMod`, `BackupManager`, `BackupCommand`, and `BackupConfig`) and implements `/backup`, `/backuplimit`, asynchronous copying/zipping, retry handling for locked files, and backup rotation. There is therefore no separate backup-mod overlap here; the confusing wording has been corrected to “Fast Async Backups (World Backup)”. The project API does not publish a source repository URL, so this implementation check is based on the exact distributed bytecode and `neoforge.mods.toml`.
