# First offline client join — 2026-11-16

Agent loopback, Java 21, NeoForge 21.1.266, 27 server references, fresh world. The [previously installed client](client-mrpack-check.md) also used hash-verified OpenLoader/Prickle, an offline profile and Xvfb/llvmpipe (~1–4 fps, not a hardware benchmark).

Terrain and HUD rendered; operator commands placed `joc:black_balloon` and held `joc:logic_core`. Giving a seeker unlocked `joc:root`. [Assets in world](evidence/client-joc-balloon-and-core.png) · [HUD](evidence/client-multiplayer-ingame.png). TMRV reported EMI already owned `joc:balloon_blowing`; eight Connected catalyst models lacked textures. Iris initialized and Flywheel compiled 77 shader sources; shaders were off.

First session disconnected during the five-minute autosave at `Saving sub-levels ...`; port closed, server process stayed alive and needed SIGKILL. Server log was overwritten. Two later six/seven-minute sessions did not reproduce it, one spanning two autosaves. No stability clearance, real flight, hardware GPU, authenticated multiplayer or load proof.
