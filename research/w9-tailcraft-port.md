# W9 Tailcraft port evidence

The mod now lives in [Tailcraft for NeoForge](https://github.com/Hellfrosted/tailcraft), with its own downloads, CI, and [source provenance](https://github.com/Hellfrosted/tailcraft/blob/main/UPSTREAM.md). The NeoForge port targets Minecraft 1.21.1 / NeoForge 21.1.266, using the installed NeoForm `20240808.144430` client signatures for resolver and LAN hooks.

## Isolated port tests

Go helper tests, six native platform builds, packaged checksum checks and 13 Java tests passed (Go 1.27.4, Temurin 21.0.13+9, Gradle 9.2.1). The built `tailcraft-0.1.0-neoforge.1.21.1.jar` SHA-256 was `f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2`. Native hashes and mapping inspection are in this file's Git history; logs are under `run/w9-tailcraft/`.

The dedicated helper became ready, preserved its address across restart and changed it on confirmed regeneration; the new address joined. Multiplayer list ping, join, disconnect/rejoin and ordinary direct localhost join passed with an offline development profile. Integrated LAN hosting started only when enabled and the helper exited on world close. No online-authentication, whitelist or direct-vs-DERP proof.

The full-pack pre-menu crash reproduced without Tailcraft: see the [Accessories control](archive/nov-2026-receipts.md#w9-accessories-renderer-ab-2026-11-17). With standalone beta49 and Tailcraft, the full client generated a world and started LAN hosting; no second full-pack client joined that LAN world.

<a id="full-pack-localhost"></a>

## Full-pack localhost smoke — 2026-11-17

`run/w9-fullpack-join/`: 113 client and 92 server JARs matched historical Packwiz pins, then the exact Tailcraft JAR above was added to each. Pack/index SHA-256s: `b015cd9cc196f174a5c5a46010c1ee5af6dcf47b4571ad6d4d002593e2b7701f` / `cd6bc5291e333a1cb6780740326993ad68d0db28b60cbfb1f1df5b9901c065b6`.

Fresh dedicated server loaded 6,080 recipes; list ping and offline join passed. Roughly four minutes later an invalid WireGuard response preceded player timeout, then the watchdog stopped the server (reported 64,873,864-second tick; Accessories beta54 `AccessoriesCapabilityImpl.isEntitySlotsValid` / `getHolder` in an entity tick). Causality and sustained or repeat join remain unresolved. Nearby reports [Sable #1288](https://github.com/ryanhcode/sable/issues/1288), [#1603](https://github.com/ryanhcode/sable/issues/1603) and [Accessories #410](https://github.com/wisp-forest/accessories/issues/410) differ in setup, trigger or stack; none clears this failure. No pack adoption, remote/authenticated acceptance, gameplay or load proof.
