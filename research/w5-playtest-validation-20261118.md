# W5 private playtest archive validation

Agent-machine evidence for pack snapshot `7aae49fd05027bf0ca2abc5966994e93d9fd3ece` (Minecraft 1.21.1, NeoForge 21.1.266). Packwiz Linux binary SHA-256 `468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3`; Java 21.0.13. Full local receipt: `run/w5-20261117/REPORT.md`.

| Artifact | SHA-256 | Verified contents |
| --- | --- | --- |
| `client.mrpack` | `c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba` | 138 references, 39 overrides |
| `server.mrpack` | `4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf` | 108 references, 37 overrides |
| `server.zip` | `d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557` | 253 entries, 109 mod JARs, no EULA acceptance file |

The coordinator rebuilt both `.mrpack` files independently with `tools/build-pack.py` and the same Packwiz digest; both matched byte-for-byte (`run/coordinator-20261118/rebuild.log`). A separate agent-machine rebuild at `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`, with unchanged pack and override inputs, reproduced all three artifacts byte-for-byte. The independent server ZIP entry manifests agree on all 253 paths, sizes, hashes, and modes; extraction preserved `run.sh` mode `0755` and contained no EULA acceptance file. Evidence: `run/w5-zip-rebuild-20261118/{build-pack.log,server-build.log,compare.log,*-entries.tsv}`. W5 verified all referenced file sizes and SHA-1/SHA-512 hashes and compared override bytes to source. Pack validation passed (172 files), as did 72 unit tests.

A fresh client installed through minecraft-launcher-lib 8.0 after the `mrpack-install` trial stalled. The extracted dedicated server reached `Done (3.242s)!`. A same-snapshot localhost run produced in-world client screenshots. A later retry reverified offline localhost login and config handshake but did not capture a rendered spawn. Runtime logs, install scripts, hashes and images are retained under `run/w5-20261117/`; the worker shut down the runtime before handing it to W9.

The independently rebuilt ZIP also booted from a fresh extract over loopback. Its initial probe did not place a block because the target chunk was unloaded. In a repeat on that extract, `Done (3.908s)!` was followed by a force-load and a successful `setblock` of `create_aeronautics_automated_logistics:airship_station`. Console `stop` saved all dimensions and the process exited 0 (`run/w5-zip-rebuild-20261118/{boot-first.log,boot.log,runtime.log,runtime-second.log}`). This checks registration and placement, not station behavior on an airship. See the [rebuild receipt](w5-independent-server-zip-20261118.md) for commands and the unresolved AllTheLeaks shutdown warning.

This is not evidence of repeat-install idempotency, representative performance, terrain equivalence, gameplay or balance, authenticated joins, separate-host networking, or multiplayer load. It applies only to this snapshot and must be refreshed if candidate trials change the pack.

## Private handoff

Use the exact artifacts in `run/w5-20261117/build/`: import `client.mrpack` into a fresh client instance, and use `server.zip` for a fresh Java 21 dedicated-server extract (`server.mrpack` is the alternative installer input). Compare each artifact to the SHA-256 above before use. The server archive does not accept the EULA for the operator. See [build and launch instructions](../docs/building.md). `dskt-quang` was not used; launcher behavior there, gameplay and balance, authenticated joins, and multiplayer load are for the user playtest. The optional updater/Pakku migration is not part of this handoff.
