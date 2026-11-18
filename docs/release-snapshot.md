# Archive verification records

This page indexes evidence for specific historical builds; it does not designate a release. The live manifest may differ from every snapshot below. Use the [build guide](building.md) for a new verification run and the [distribution gate](distribution-release-gate.md) before publication.

## Latest recorded private playtest validation

The [W5 receipt](../research/w5-playtest-validation-20261118.md) covers commit `7aae49fd05027bf0ca2abc5966994e93d9fd3ece`, Minecraft 1.21.1, and NeoForge 21.1.266.

| Artifact | SHA-256 | Contents |
| --- | --- | --- |
| `client.mrpack` | `c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba` | 138 references, 39 overrides |
| `server.mrpack` | `4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf` | 108 references, 37 overrides |
| `server.zip` | `d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557` | 253 entries, 109 mod JARs |

Both mrpacks rebuilt byte-identically. Archive hashes, content checks, 72 passing unit tests, clean client install, dedicated-server boot, and localhost world evidence are recorded in the receipt. It does not establish repeat-install behavior, representative performance, terrain equivalence, gameplay balance, authenticated or separate-host joins, or multiplayer load. Later manifest changes need fresh validation.

## Earlier expanded server test

The [2026-11-17 report](../research/current-expanded-server-test.md) records a fresh install and dedicated-server boot for its exact snapshot, including the tested server archive hash. It does not cover later client pins or establish gameplay, terrain, or capacity.

## Historical 0.1.0 frozen archive

This earlier snapshot is retained as a comparison point, not as evidence for the live manifest:

- Minecraft 1.21.1 / NeoForge 21.1.266; 33 mod references and one optional shader reference.
- `pack.toml` SHA-256: `e5e945b7d53fc108a3a24dc6a55cf5da18440c53ec32bde6d578de2f7de25c97`; `index.toml` SHA-256: `2a964a3a5b74a924c9eaf69aef96617df74736f355ccba27636dab2aa6be6595`.
- `client.mrpack` SHA-256: `a8b2a287bc21944d3f4e871bc9dba2ad1e83e770d91720b82f3e42bf68d6269d`; `server.mrpack` SHA-256: `6c87aee24756b1f093ef2fb587341a62b6d357d1b250961d469c3bfdc3e57844`.
- The frozen archive passed a dedicated-server fresh-world boot and clean stop; a headless client joined and placed selected Joy of Creation and Automated Logistics content. The operator also reported a human playtest of that snapshot.

The current manifest has changed since then. Historical manifests and other test scopes are retained in `research/` and `server-baseline/evidence/`; each receipt applies only to the artifacts it identifies.
