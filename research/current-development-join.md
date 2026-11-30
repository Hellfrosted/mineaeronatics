# Development snapshot — localhost join (2026-11-17)

On 2026-11-17, a Minecraft 1.21.1 / NeoForge 21.1.266 client joined an isolated dedicated server on the agent machine. The server used a fresh world, listened on `127.0.0.1:25582`, and used an offline test profile. The client reused the validated Accessories beta54 installation's launcher libraries and copied settings. No existing save was carried into the client copy.

- Pack manifest SHA-256: `b015cd9cc196f174a5c5a46010c1ee5af6dcf47b4571ad6d4d002593e2b7701f`.
- Pack index SHA-256: `cd6bc5291e333a1cb6780740326993ad68d0db28b60cbfb1f1df5b9901c065b6`.
- Compared all 113 client and 92 server mod JARs against the pinned download digests and verified exact per-side filenames. The local hash inventory is `run/current-join-check/input-hashes.txt`.
- Copied snapshot configs and both server defaults. The server generated `maxBlocksMoved = 1024` and `shapeMaxBlocks = 40000`. The enabled datapack list included the OpenLoader `minea-connected` pack.
- The server reached `Done (12.759s)`. At 14:37:16 local time it logged `PackTest joined the game`. The server's `list` command confirmed the player online, and the client initialized its world map. `save-all flush` and `stop` saved all dimensions and disconnected the client.

The client and server logs are retained under `run/current-join-check/`. This was a development installation using existing loader libraries and verified mod files. The check covers startup, the localhost login path, world entry, and saving. Fresh archive installation, online authentication, Tailcraft transport, gameplay, and sustained multiplayer load remain separate checks.
