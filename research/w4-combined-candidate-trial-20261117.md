# W4 combined candidate trial — 2026-11-17

## Scope and exact inputs

Tested the working tree based on commit `6e9d8caffa7962c50fa4f174af320a43a9c0765b` (`perf: apply MC-Optimization-Guide 1.21.1 recommendations`), with four candidate pins and two small local fixes added. This was a GA2-free snapshot. Main later advanced through separate optimization work; these results apply only to the inputs hashed in `run/w4-current-combined/evidence/input-hashes.json`.

- Client archive SHA-256: `c0e5320ad7adbb14ee291cc2c47856dee1ce4bf6006c2c75e0179d5d531e7c4f`
- Dedicated-server archive SHA-256: `b3921127c33bc833f63792a2a789b93fa8a078fdea247c94e30cb5c9b03ec0ba`
- NeoForge `21.1.266`; Temurin `21.0.13+9`; `-XX:-UseBASE64Intrinsics`, per the existing agent-machine runtime policy.
- All archive references and embedded overrides were installed into new side directories. Every installed reference was checked against its SHA-512 when supplied and SHA-1/byte length otherwise. CurseForge murmur2 fingerprints are not interpreted as cryptographic digests. The resulting per-file hashes are in `installed-files-sha256.json`.
- The first post-run re-verification found only configuration rewriting: ImmediatelyFast and ModernFix reserialized their shipped configuration without changing key/value settings (whitespace-only diffs inspected). Hash checking was recorded, then the runtime-mutated copies were restored to archive bytes. Mod JAR downloads were unchanged. Any future non-whitespace config drift must be audited rather than treated as equivalent to a new install.

## Promotion set

| Candidate | Pin | Trial outcome |
| --- | --- | --- |
| Create: Copycats+ | `3.0.11+mc.1.21.1-neoforge`, Modrinth `zLlVJXf0` | Registered on both sides; combined startup passed. The Sable catwalk selector repair did not log the previous unknown-block error. |
| Create: Sound of Steam | `0.9.2.1+1.21.1`, Modrinth `mv1qcsse` | Registered on both sides; combined startup passed. No missing `haunted_whistle` particle texture line appeared. |
| Another Furniture | `4.0.3`, Modrinth `cugGiMKt` | Registered on both sides; combined startup passed. |
| Create Train Lights | `1.2.0`, Modrinth `nZ2FO2DF` | Registered on both sides; combined startup passed. |

The two fixes are shipped as Open Loader content, not modified Modrinth JARs:

- `config/openloader/packs/sound-of-steam-texture-alias` supplies the exact isolated-trial `haunted_whistle_particle.png` resource.
- `config/openloader/packs/minea-connected/data/copycats/physics_block_properties/copycat_catwalk.json` selects `copycats:copycat_board` with `sable:mass` and `sable:volume` both `0.25`. Because catwalk and board share a backing block, these values also apply to the existing board definition. This does not prove correct catwalk physics.

## Results

- Dedicated server: `Done (12.326s)! For help, type "help"` and clean `stop`, exit `0`. Console: `run/w4-current-combined/evidence/server-console.log`.
- Client: full startup in `45.553s`, resource reload completed, then deliberately terminated. Null OpenAL audio was used under Xvfb. Logs: `run/w4-current-combined/client/logs/latest.log` and `run/w4-current-combined/evidence/client-console.log`.
- All four candidate JARs are named in the final client/server logs.
- No `Unknown block: copycats:copycat_catwalk` or missing haunted-whistle texture warning appeared in the final successful server/client logs.
- Earlier static gate: all `68` local unit tests passed and `tools/check-pack.py` accepted the manifest before the four-candidate archive build.

The runner encountered setup mistakes before the successful run and preserved console evidence only for the last run. These included an incorrect symlink root, an empty server installation caused by `minecraft-launcher-lib` filtering server references as client references, and a missing NeoForge `unix_args.txt`. The final runner retains all archive entries, retries downloads, verifies artifact hashes, and the final install receipts identify the exact archives. NeoForge server arguments were installed into the fresh server via its official `21.1.266` installer; common client libraries were reused from an existing locally installed runtime. The installer/setup errors are not evidence of mod failures.

## Unresolved issues and limits

- AllTheLeaks `1.1.16+1.21.1-neoforge` logs `Failed to instantiate constructor` caused by `RuntimeException: VarHandler is null` while patching Citadel `CitadelServerData.dataMap` at `IssueManager.java:118`. The same error existed in the standalone optimization worker's passing server log. This only means the Citadel leak fix was not applied; startup succeeded, but affected leak-fix function and longevity remain untested. Exact-error/Citadel searches of the [AllTheLeaks issue tracker](https://github.com/pietro-lopes/AllTheLeaks/issues), including the feature-list discussion, found no matching disposition. It is not classified as maintainer-confirmed harmless.
- Authenticated joins, multiplayer load, redstone/contraption or train-light behavior, furniture placement, pipe-organ audio, schematic behavior, and Copycats+/Sable in-world physics remain untested.
- Older Sound of Steam Schematicannon/Tracker Bar reports are not resolved by this startup result.
- Maintainer-confirmed Tectonic `fabric:overlays`/`tectonic:config` parse diagnostics remain informational under the pinned overlay workaround. Distinct errors and unsupported world behavior were not classified wholesale as harmless.
- Rights and public distribution remain a separate release review under the private-development priority. Adding original Modrinth downloads is not approval to redistribute modified JARs.

Consequently the four candidates are pinned for private playtesting, not claimed gameplay-complete or release-ready. Later GA2/optimizer/VMP/Alternate Current edits are not covered by this receipt.

## Local client-to-server follow-up

On the agent machine, the same client and server archives listed above were used for a single offline-profile join over loopback into a fresh disposable world. NeoForge 21.1.266 reached `Done (13.533s)`. The server logged `PackTest joined the game`, listed the player before and after `save-all flush`, then saved all dimensions and shut down cleanly. See the [join receipt](../run/w4-current-combined/evidence/join-results.json) and [server console](../run/w4-current-combined/evidence/join-server-console.log).

The initial Quick Play attempt stalled at a NeoForge loader warning screen. The client staging directory had an extra symlink in `mods/` to the NeoForge client runtime JAR, which is absent from the client archive. The retry bypassed the sandbox's loopback socket restriction and proceeded through the loader warning manually, after which Quick Play connected. The [warning screenshot](../run/w4-current-combined/evidence/join-screen.png) records the staging symptom. The retry used an isolated client option to skip the multiplayer warning and did not modify either archive.
