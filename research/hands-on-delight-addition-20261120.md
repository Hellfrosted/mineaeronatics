# Hands-On Delight addition — 2026-11-20

Added [Hands-On Delight](https://www.curseforge.com/minecraft/mc-mods/hands-on-delight) to the authoritative Pakku manifest and lock. The requested CurseForge project (ID `1790221`, by Pocky, MIT) is also published on [Modrinth](https://modrinth.com/mod/handson-delight) as `akw8BJFr`, so it joins the lock as a native Modrinth pin rather than an `export-pins.json` external ref.

| Manifest slug | Pin | File | Side |
| --- | --- | --- | --- |
| `handson-delight` | version `VJO4zGaI`, file `u5H8cIJQ` | `handson_delight-neoforge-1.21.1-1.6.1.jar` | BOTH |
| `diegesis-api` | version `gc2Jh01U`, file `ynrU580T` | `diegesis-neoforge-1.21.1-1.0.0-beta.14.jar` | BOTH |

Diegesis is required: the [1.6.1 NeoForge changelog](https://api.modrinth.com/v2/project/akw8BJFr/version/VJO4zGaI) says "Needs Diegesis 1.0.0-beta.14", and the shipped `META-INF/neoforge.mods.toml` declares `diegesis` `[1.0.0-beta.14,)` on both sides. It was absent from the pack and is added with the same version on client and server, since its changelog notes that the pose network format changed and both sides need the same build. Farmer's Delight 1.3.4 is already pinned and satisfies `[1.3.4,)`.

## Verified

- Downloaded both exact pinned JARs from their Modrinth CDN URLs: byte size, SHA-512 and SHA-1 match the lock entries.
- `neoforge.mods.toml` in both JARs declares Minecraft `[1.21.1]` and NeoForge `[21.1.253,)`; the pack pins NeoForge 21.1.266.
- `python3 tools/audit-pakku.py --inventory` lists both pins; manifest and lock project sets and sides agree (148 pins total).
- `python3 -m unittest discover -s tests -v`: 36 tests pass.

## Not verified

No rebuilt artifact or runtime test: `tools/build-pakku.sh` needs the private override root and the verified Pakku 1.5.0 JAR, neither of which is in the checkout. Client rendering of the in-world stations, server-side cooking behaviour, multiplayer sync, and interaction with the pinned Sodium/Iris/AsyncParticles/EMI versions remain untested. This change pins metadata only; it is not a gameplay approval.
