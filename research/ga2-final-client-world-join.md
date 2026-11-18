# Final GA2 client: live multiplayer world join

This is an agent-machine runtime verification record, not a release approval. It closes the client/world gap left by the earlier archive checks, which reached only the first-run screen or the main menu (see [client archive check](client-mrpack-check.md)). On 2026-11-17 the final merged pack booted a graphical client, connected to the matching dedicated server, and rendered a live multiplayer world.

## Exact tested snapshot

| Input | Value |
| --- | --- |
| Source revision | `063ea60` (GA2 merge; includes `6d233a3` optimization subset and `2c07c8c` combined-trial record) |
| `client.mrpack` SHA-256 | `f88cd9ddecd19371373b174f722af7e60f49a57a07a7b0286eedba51585b42eb` |
| `server.mrpack` SHA-256 | `927950a6f266ffda83e3a7e732b0d068253812d0e18f513b0c408a50541913ab` |
| Client index | 137 files, 136 mod references |
| Server index | 107 files, all mod references |
| Loader | Minecraft 1.21.1, NeoForge 21.1.266, Java 21 |
| Client archive builder | Pinned Packwiz revision per [building guide](../docs/building.md) |

These hashes identify the tested snapshot, not a release lock.

## Assembly and method

The plain `mc/` mrpack install was unusable: it logged `Modrinth lookup failed, packstate.json records no ids: http status 404`, downloaded zero dependencies, ran `--install-server`, and left one mod JAR. Direct CDN download works, so the client was assembled hash-faithfully instead:

1. Parse `client.mrpack`'s `modrinth.index.json` and match every one of the 136 mod references by declared SHA-1 against local JARs across prior build directories. 134 matched. The two absent locally (`AsyncParticles-21.1.4.13+1.21.1.jar`, `flerovium-neoforge-1.21.1-1.2.0-all.jar`) were downloaded from their pinned Modrinth CDN URLs; both SHA-1 values matched the index exactly.
2. Use an already-installed NeoForge 21.1.266 instance only for `versions/`, `assets/`, `runtime/` and `libraries/`, then replace its mods with the 136 hash-verified JARs and overlay the final `config/`, `defaultconfigs/` and license overrides.
3. Start the matching final dedicated server (the installed 107-mod instance) with `online-mode=false` so the placeholder, unauthenticated test identity could join. It reached `Done (5.421s)`.
4. Launch the client with `minecraft-launcher-lib`'s `get_minecraft_command`, Java 21 with `-XX:-UseBASE64Intrinsics` per the Java 21 guidance, Xvfb `:119`, Mesa llvmpipe, and `--quickPlayMultiplayer 127.0.0.1:25565`. A completed `options.txt` bypassed the first-run accessibility screen.

## Result

The server logged `PackTest joined the game` at `(-8.5, 74.0, 2.5)`, completed Sable UDP authentication, and exchanged config with Artifacts and Do a Barrel Roll. The client rendered the live world: HUD, hotbar, health/XP, crosshair, minimap and terrain, at coordinates `-9, 74, 2`, using `llvmpipe (LLVM 19.1.7)`. It remained in-world and stable during the observation window with no fatal crash, OOM or renderer failure. Client and server were then stopped; the server logged a normal player disconnect and shut down.

Evidence (agent-machine local files, not committed): `run/guide-full-client/final-world-joined.png` (in-world screenshot), `run/guide-full-client/final-client/logs/latest.log`, `run/guide-full-server-join.log`.

## Nonfatal warnings observed

- **AeroBlender version check:** `JsonSyntaxException: Expected BEGIN_OBJECT but was STRING at line 9 column 1 path $`. The pinned update URL `https://github.com/RazorDevs/AeroBlender//raw/1.21.1-1.0/update.json` (note `//raw`) was fetched directly on 2026-11-17 and returned HTTP 404 with an HTML body. NeoForge's version checker then tried to parse that page as JSON. This is an upstream AeroBlender update-metadata defect, informational only; it affects no gameplay and no pack file. No upstream issue was located in this check; the 404 itself is confirmed behavior.
- **Mixin `ClassNotFoundException` warnings:** optional compatibility mixins targeting absent mods (Citadel vs OctoLib/Perception, BetterGrassify vs Sodium GUI, TMRV vs JEI/Mekanism, and others). Nonfatal by Mixin design.
- **`@Redirect` conflict:** `badoptimizations` sky-angle redirect skipped in favor of `citadel`'s higher-priority redirect. Both remained loaded; visual behavior was not compared.
- **`SoundSystem` / OpenAL device failure:** no audio device under Xvfb. Expected in headless testing.
- **Profile key pair `401` and "Chat messages can't be verified" banner:** expected for a placeholder identity on an offline-mode server.

## Limits

Software rendering only; no real GPU, signed-in account, shader pack, flight, human playtest, route automation, terrain equivalence check, or 10–15-player performance measurement. The offline-mode server and placeholder identity do not exercise authentication or signed chat. Reaching and rendering a world does not measure the performance claims of the optimization mods.
