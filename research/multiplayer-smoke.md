# Multiplayer client smoke test

Snapshot 2026-11-16 06:30–07:15 PST, agent machine only. This is the first time a real Minecraft client joined this pack's dedicated server. It is a smoke test, not a playthrough.

## Setup

- Server: copy of the validated dedicated-server install (`mrpack-install` output) with the current 27 mod references, including Joy of Creation, Aether, Iron's Spells, OpenLoader and Prickle. Fresh world, `online-mode=false`, loopback port 25577, Java 21.
- Client: copy of the installed `neoforge-21.1.266` instance used by [the client archive check](client-mrpack-check.md), plus the two staged loader JARs (SHA-512 matched the pinned Modrinth versions). Unauthenticated placeholder identity `PackTest`, Xvfb 1280x720, Mesa llvmpipe.
- Join via `--quickPlayMultiplayer 127.0.0.1:25577`.

## Results

- The client reached the world and stayed connected through two 5-minute autosaves, about 7 minutes of session time, at ~1–4 fps under software rendering.
- Terrain, HUD, hearts, hunger and hotbar rendered normally. No missing-texture or missing-model warnings were logged for `joc:`; Joy of Creation's EMI and JEI plugins loaded, and TMRV reported one duplicate recipe category (`joc:balloon_blowing`) that EMI already owned.
- With temporary op, `/give` and `/setblock` worked: a `joc:black_balloon` block was placed and rendered with its texture, and `joc:logic_core` rendered as a held item. See [screenshot](evidence/client-joc-balloon-and-core.png) and [another in-world view](evidence/client-multiplayer-ingame.png). Client log: [session log](evidence/client-multiplayer-session.log).
- Iris created an overworld pipeline; Flywheel compiled 77 shader sources. Shaders were not enabled and no shader-rendered frame was captured.
- The client logged 8 `Missing textures in model create_connected:fan_*_catalyst` warnings. These match the 16 known Create: Connected Dye Depot loot-table errors: the pack does not include Dye Depot and Create: Connected has no config toggle for that integration.

## Unreproduced incident

In the first session the server stopped accepting connections and stopped logging at the 5-minute autosave (`Saving sub-levels ...`). The client was dropped with the generic reason `Disconnected`, a rejoin was refused, and the server process stayed alive at ~17% CPU with the port closed; later `SIGTERM` did not stop it and it required `SIGKILL`. The server-side log for that run was overwritten during follow-up tests, so only client timestamps remain. Two later runs (6 and 7 minutes, one with the client connected through two autosaves) did not reproduce it. Treat this as an open stability question for the dedicated server — repeat timed sessions with logging preserved before claiming server stability.

## Still untested

Player advancement progression, actual flight and ship behaviour, spell use on a moving ship, shader rendering, real GPU performance, 10–15 player load, and anything requiring a signed-in account. Those remain for the final human playtest.
