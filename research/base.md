# Hammer baseline and pack constraints

Research snapshot: 2026-11-16. This records candidate compatibility, not a completed pack or a successful playtest.

## Exact baseline

The requested [Hammer 1.20.1+1.21.1.neoforge release](https://modrinth.com/modpack/hammer/version/1.20.1%2B1.21.1.neoforge) is **pack version 1.20.1**, not Minecraft 1.20.1. Its [published mrpack manifest](https://cdn.modrinth.com/data/GQlpR4Kw/versions/Vo41kGpI/Hammer-1.20.1%2B1.21.1.neoforge.mrpack) specifies Minecraft **1.21.1** and NeoForge **21.1.244**. Modrinth labels this release client-only. It includes 23 files, some marked server-compatible, but it is not a ready dedicated-server distribution. The pack needs a separately resolved server file set.

The actual manifest already includes C2ME 0.4.0-alpha.0.116, ServerCore 1.5.19, ImmediatelyFast 1.6.11, Sodium 0.8.12, FerriteCore 7.0.3, Lithium 0.15.4 and ModernFix 5.27.20. These are baseline candidates, not a second set to add; verify with the final mod set, including world generation and multiplayer. Hammer's release notes explicitly warn of possible Sodium 0.8.12 incompatibilities. C2ME and ScalableLux are alpha versions in this particular manifest; benchmark and stability testing is required before treating either as a safe server default. Manifest SHA-1: `457b3b12e26f6301b439f444edfa797f017334ae`.

## Aeronautics compatibility anchor

The [Aeronautics project](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics) identifies Simulated, Aeronautics and Offroad as its three bundled sections; installing separate copies duplicates that functionality. The same page explicitly lists known visual issues with Iris shaders, so user-optional shader support must be tested with moving vehicles and not promised merely because Iris loads.

The [1.3.2 bundled Aeronautics jar](https://cdn.modrinth.com/data/oWaK0Q19/versions/44pLdPGg/create-aeronautics-bundled-1.21.1-1.3.2.jar), inspected including its nested Simulated jar's `META-INF/neoforge.mods.toml`, requires Minecraft 1.21.1, NeoForge >=21.1.228, Create >=6.0.10 and Sable >=2.0.0 and <3.0.0. Hammer's NeoForge 21.1.244 satisfies that declared lower bound. The latest compatible candidates reported by Modrinth's version API at time of research were [Aeronautics 1.3.2](https://modrinth.com/mod/create-aeronautics/version/44pLdPGg), [Create 6.0.10](https://modrinth.com/mod/create/version/UjX6dr61) and [Sable 2.0.6](https://modrinth.com/mod/sable/version/fg9dTRz9). They satisfy the declared ranges, but are not a tested set and their compatibility with every addon remains unverified.

## User-supplied list and distribution

The [pastebin](https://pastebin.com/raw/kp0rVbiX) contains 257 lines of proposed mods, including repeat Citadel and explicit JEI, as well as Sophisticated Backpacks, Gnetum, and multiple overlapping performance and worldgen candidates. Treat it as an intake list, not an install manifest: the user's later explicit instruction is EMI with no JEI, and their later preference disfavors backpacks. Individual Minecraft/loader versions, side, dependencies, progression and overlap need review. Hammer's own notes exclude Gnetum due to HUD bugs and mod compatibility concerns.

[AutoModpack](https://modrinth.com/mod/automodpack) synchronizes clients using server-generated metadata and needs installation on both sides; it may fetch files from Modrinth or CurseForge and falls back to the server. Its author warns against indiscriminate redistribution, and warns players to trust the server because it may deliver executable mod files. Verify each project's distribution permission and define client-only mods/configs deliberately; do not assume an AutoModpack setup authorizes republishing every jar.

## Local testing environment

At inspection this repository had no pack manifest, server runtime or game instance. Linux host has Java 21 installed at `/usr/lib/jvm/java-21-openjdk-amd64/bin/java`, though default `java` is 25; use Java 21 explicitly when testing Minecraft 1.21.1. The provided `C:\\Users\\nguco\\AppData\\Roaming\\PrismLauncher\\instances\\Hammer\\minecraft` path is on the named Windows desktop, not present as a local mount; deployment requires a reachable linked environment and must preserve the user's existing instance. Server boot, world generation, client rendering, meaningful 10–15 player load testing and laptop FPS have not been performed.
