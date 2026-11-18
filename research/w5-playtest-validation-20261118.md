# W5 private playtest archive validation

Agent-machine evidence for pack snapshot `7aae49fd05027bf0ca2abc5966994e93d9fd3ece` (Minecraft 1.21.1, NeoForge 21.1.266). Packwiz Linux binary SHA-256 `468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3`; Java 21.0.13. Full local receipt: `run/w5-20261117/REPORT.md`.

| Artifact | SHA-256 | Verified contents |
| --- | --- | --- |
| `client.mrpack` | `c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba` | 138 references, 39 overrides |
| `server.mrpack` | `4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf` | 108 references, 37 overrides |
| `server.zip` | `d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557` | 253 entries, 109 mod JARs, no EULA acceptance file |

The coordinator rebuilt both `.mrpack` files independently with `tools/build-pack.py` and the same Packwiz digest; both matched byte-for-byte (`run/coordinator-20261118/rebuild.log`). The server ZIP extract matched all archived entries; this is not an independent ZIP rebuild. W5 verified all referenced file sizes and SHA-1/SHA-512 hashes and compared override bytes to source. Pack validation passed (172 files), as did 72 unit tests.

A fresh client installed through minecraft-launcher-lib 8.0 after the `mrpack-install` trial stalled. The extracted dedicated server reached `Done (3.242s)!`. A same-snapshot localhost run produced in-world client screenshots. A later retry reverified offline localhost login and config handshake but did not capture a rendered spawn. Runtime logs, install scripts, hashes and images are retained under `run/w5-20261117/`; the worker shut down the runtime before handing it to W9.

This is not evidence of repeat-install idempotency, representative performance, terrain equivalence, gameplay or balance, authenticated joins, separate-host networking, or multiplayer load. It applies only to this snapshot and must be refreshed if candidate trials change the pack.
