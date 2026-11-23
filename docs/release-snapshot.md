# Archive verification records

This page indexes evidence for specific historical builds; it does not designate a release. The live manifest may differ from every snapshot below. Use the [build guide](building.md) for a new verification run and the [distribution gate](distribution-release-gate.md) before publication.

## Current source rebuild — single-player sides (2026-11-23)

Built from the current [Pakku manifest and lock](../research/w10-pakku-slice/full-source/) after configuring five server-environment projects as `BOTH` so they load on the integrated server in single-player. Build inputs (Pakku 1.5.0 JAR and all 39 private override inputs) verified against their recorded hashes. This is a **build record only**: no runtime, worldgen or multiplayer test has been run on these archives.

| Artifact | SHA-256 | Contents |
| --- | --- | --- |
| `client.mrpack` | `603b68f6a0668362ffd57347ab94825bbdb385f84da9b2b65ef445d85255fdf0` | 147 references, 65 overrides |
| `server.mrpack` | `308d2dfbb96fa5ca7be9966e58ed78a8e7f62b1d339741488ec1983c3f506f84` | 112 references, 63 overrides |
| `server.zip` | `d8b1200274b6e8f24379de07a364d5c2b146ede1d139595e9166f9b14b3d5363` | 113 mods |

Compared with the W10 cutover pair, the client adds Geophilic, C2ME, Chunksmith, Fast Async Backups and Immersive Optimization (the side change), plus the already-pending Geology 6.0.2, TFMG CE 1.3.3a, `diegesis-api` and `handson-delight` pins. Both sides gain the tracked `minea-geology-fixes` datapack staged by the current builder.

## Pakku cutover snapshot (W10)

The [cutover receipt](../research/w10-pakku-cutover-20261119.md) records exact build parity, dedicated runtime and private Prism first acquisition for that snapshot.

| Artifact | SHA-256 |
| --- | --- |
| `client.mrpack` | `05e97233172288b888dd90d476c641d8755d1002ce207ccaa988f5efbb02cb0d` |
| `server.mrpack` | `379b0549c912690fd047c88fddcc0af6994ddb2b5fd411f5f59489261b685fe7` |
| `server.zip` | `2e783e2f53ccd97657c90c3575b8c4c5d3447fc30560545794e9d78894e9bd1d` |

The client had 139 references and 39 overrides. Live Prism update and save-preserving rollback were not verified. Later pin changes mean this pair is historical.

## Historical private playtest validation (W5)

The [W5 receipt](../research/w5-playtest-validation-20261118.md) covers commit `7aae49fd05027bf0ca2abc5966994e93d9fd3ece`, Minecraft 1.21.1, and NeoForge 21.1.266.

| Artifact | SHA-256 | Contents |
| --- | --- | --- |
| `client.mrpack` | `c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba` | 138 references, 39 overrides |
| `server.mrpack` | `4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf` | 108 references, 37 overrides |
| `server.zip` | `d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557` | 253 entries, 109 mod JARs |

Both mrpacks rebuilt byte-identically. Archive hashes, content checks, 72 passing unit tests, clean client install, dedicated-server boot, and localhost world evidence are recorded in the receipt. It does not establish repeat-install behavior, representative performance, terrain equivalence, gameplay balance, authenticated or separate-host joins, or multiplayer load.

## Earlier expanded server test

The [2026-11-17 report](../research/current-expanded-server-test.md) records a fresh install and dedicated-server boot for its exact snapshot, including the tested server archive hash. It does not cover later client pins or establish gameplay, terrain, or capacity.

## Historical 0.1.0 frozen archive

This earlier snapshot is retained as a comparison point, not as evidence for the live manifest:

- Minecraft 1.21.1 / NeoForge 21.1.266; 33 mod references and one optional shader reference.
- `pack.toml` SHA-256: `e5e945b7d53fc108a3a24dc6a55cf5da18440c53ec32bde6d578de2f7de25c97`; `index.toml` SHA-256: `2a964a3a5b74a924c9eaf69aef96617df74736f355ccba27636dab2aa6be6595`.
- `client.mrpack` SHA-256: `a8b2a287bc21944d3f4e871bc9dba2ad1e83e770d91720b82f3e42bf68d6269d`; `server.mrpack` SHA-256: `6c87aee24756b1f093ef2fb587341a62b6d357d1b250961d469c3bfdc3e57844`.
- The frozen archive passed a dedicated-server fresh-world boot and clean stop; a headless client joined and placed selected Joy of Creation and Automated Logistics content. The operator also reported a human playtest of that snapshot.

Historical manifests and other test scopes are retained in `research/` and `server-baseline/evidence/`; each receipt applies only to the artifacts it identifies.
