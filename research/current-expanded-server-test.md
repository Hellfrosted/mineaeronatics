# Expanded archive snapshot: agent-machine server test

This is an agent-machine runtime verification record, not a release approval. It records the corrected-path server test input: Minecraft 1.21.1 / NeoForge 21.1.266, 117 indexed mod metadata entries, 139 indexed files, and ServerCore configs under `config/servercore/`. The live manifest later changed only the client-side TMRV metadata; its server archive remains byte-identical to the tested archive, as recorded in [the TMRV archive install report](tmrv-fork-archive-install.md).

## Exact archive snapshot

| Input | SHA-256 |
| --- | --- |
| `pack/pack.toml` | `9e805f9f9bf5b427e299f55ec82ccf9a5b4f47dadb3cc9767c96975d787d2777` |
| `pack/index.toml` | `272e58d9b315361f924336dc3207cb6108f1cf1e2ee18042236a2d70572b0348` |
| `client.mrpack` (113 references; 28 overrides) | `b833884f7f9ee8faaf2878d419587afe4edb5202a4cced4bd4e5ca56622b58a7` |
| `server.mrpack` (91 references; 28 overrides) | `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8` |

Pinned Packwiz export was repeated after the ServerCore path correction. This test snapshot's client archive references original TMRV 0.9.0; the later current client archive references TMRV Updated 0.9.4 and has separate install evidence. Client recipe coverage was not tested against that archive's exact bytes. These hashes identify the server test input and a matching client export, not an immutable release lock.

## Fresh server install and boot

`mrpack-install` installed this exact server archive into a new agent-machine directory. All 91 references installed and all 28 archive overrides were extracted, including `config/servercore/config.yml` and `config/servercore/optimizations.yml`. No workstation files or launcher were accessed.

The server ran on Java 21 with NeoForge 21.1.266, loopback binding, an ephemeral game port, one player maximum, view/simulation distances 3 and a fresh disposable world. It reached `Done (11.567s)`. `datapack list enabled` listed `openloader//.../minea-connected`; all 16 Create: Connected catalyst loot-table parse errors were absent. The server received the normal `stop` command, saved the world, and exited cleanly. Full log: [current-servercore-path-boot.log](../server-baseline/evidence/current-servercore-path-boot.log), SHA-256 `1074819274128f538786d0a31ed96220cd4138e7d48373c95cb062b8dab190de`.

The log contains the Tectonic `fabric:overlays` metadata warning and two C2ME client-class errors during dedicated-server scanning. Upstream issue #377 classifies the matching Tectonic condition as harmless; it is informational, not a blocker. Terrain behavior still needs a same-seed/default comparison for `elevation_boost=0.05` and `vertical_scale=1.125`, plus config parity before world creation. The C2ME errors come from the nested client-only view-distance module and are nonfatal; C2ME's performance benefit remains unmeasured. This low-distance, one-player boot does not measure target server capacity, terrain equivalence, Dye Depot-present loot, flight or route automation.

## EMI / TMRV / no actual JEI decision

The client archive in this test snapshot contains no standalone JEI project/JAR. It contains the original TMRV 0.9.0 reference, whose synthetic JEI version is `19.27.0.343`; that version fails the declared optional lower bounds in current Polymorph (`[19.52.0.421,)`) and Sophisticated Core (`[19.32.0.359,)`). This is a historical compatibility finding; the current private-development manifest now pins TMRV Updated 0.9.4.

For the agent-machine client test only, TMRV 0.9.0 was removed from the disposable installed instance and the publisher's unmodified TMRV Updated 0.9.4 was installed with the exact hash recorded in [recipe-viewer investigation](recipe-viewer-conflict.md). Its synthetic JEI API `19.70.0.469` satisfies the inspected optional ranges; it initialized the tested EMI/Create/Aeronautics, Sophisticated, Polymorph and Iron's Spells plugins and loaded a fresh world. This does not certify every recipe. Iron's Spells' advanced Alchemist Cauldron uses a JEI recipe-manager plugin; TMRV's source iterates categories and calls `getRecipes`, while its own documentation says recipe-manager plugins are only partly supported. The current log reports zero recipes extracted from Iron's handler. Treat cauldron recipe lookup as **unavailable until a targeted in-game comparison proves otherwise**; the supported path would be an EMI-native compatibility integration or an upstream TMRV fix.

TMRV Updated 0.9.4 is CurseForge-hosted. The current private-development builder verifies the exact pinned download and references it in the client archive without bundling the JAR; Modrinth's upload validator does not accept that host. Source-to-binary correspondence, component rights, and suitability for any public distribution remain unresolved. See the [current archive install report](tmrv-fork-archive-install.md). Do not treat the private reference as publication approval. Do not install real JEI, falsify synthetic version metadata, or include both TMRV builds.

## Release status

**Not ready for a stable release-candidate freeze.** Remaining gates include a supported distribution path for compatible TMRV, an EMI-native or verified Iron's Spells cauldron recipe path, terrain/config comparison, a C2ME keep/remove decision based on measured gains, unresolved override and shader distribution review in [distribution gate](../docs/distribution-release-gate.md), multiplayer gameplay, and target 10–15-player performance. The Tectonic warning itself is informational per upstream issue #377. The archive hashes above preserve this exact experimental state for later comparison.
