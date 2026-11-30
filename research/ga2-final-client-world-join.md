# GA2 merged snapshot — offline rendered join (2026-11-17)

Revision `063ea60`, Minecraft 1.21.1 / NeoForge 21.1.266 / Java 21. These are test hashes, not a release lock.

| Archive | SHA-256 | Index |
| --- | --- | --- |
| Client MRPACK | `f88cd9ddecd19371373b174f722af7e60f49a57a07a7b0286eedba51585b42eb` | 137 files, 136 mod refs |
| Server MRPACK | `927950a6f266ffda83e3a7e732b0d068253812d0e18f513b0c408a50541913ab` | 107 mod refs |

`mc/` installer logged `Modrinth lookup failed, packstate.json records no ids: http status 404`, installed no dependencies and left one JAR. Instead reused only the installed loader/runtime/assets/libraries, matched 134 local JARs and downloaded AsyncParticles 21.1.4.13 and Flerovium 1.2.0 from their pinned URLs. All 136 matched archive SHA-1 before overlaying config, defaults and notices.

Loopback dedicated `Done (5.421s)`; `PackTest joined the game`, Sable UDP authenticated and Artifacts/Barrel Roll exchanged config. Xvfb with Mesa llvmpipe rendered terrain, HUD and minimap. Normal disconnect and server stop. Local evidence: `run/guide-full-client/final-world-joined.png`, `run/guide-full-client/final-client/logs/latest.log`, `run/guide-full-server-join.log`.

AeroBlender's [double-slash update URL](https://github.com/RazorDevs/AeroBlender//raw/1.21.1-1.0/update.json) returned 404 HTML and NeoForge's version checker logged `Expected BEGIN_OBJECT but was STRING at line 9 column 1 path $`. [Upstream context](w2-throughput-followup-20261117.md). Citadel won the BadOptimizations sky-angle redirect; visuals untested. Optional missing mixin targets, unavailable OpenAL and profile-key 401 did not prevent joining.

No signed-in account, hardware GPU, shaders, flight, terrain equivalence or load test.
