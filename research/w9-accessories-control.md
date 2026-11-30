# W9 Accessories renderer A/B — 2026-11-17

Two isolated clients had identical 112-JAR inputs except for the added [Tailcraft build](w9-tailcraft-port.md). Both crashed before menu in Aether 1.5.10 (`K5X5qMwG`)'s nested Accessories beta48. `EntityRenderersMixin` threw `InvalidInjectionException`: `accessories$attemptToSaveRoot1` could not find `lambda$createEntityRenderers$26`. The nested JAR SHA-256 was `a66d62a241c53478a1dfc68381f8476cfb8a6107c2c190b7710f0cdadd839405`. A/B crash hashes and logs are recorded in this file's Git history and `run/w9-accessories-control/`.

Standalone beta49 (`JrcLx7sg`) and beta54 (`dy9BbDEy`) both add the renderer aliases `lambda$createEntityRenderers$2` and `lambda$createPlayerRenderers$3` missing in beta48's [matching source](https://github.com/wisp-forest/accessories/tree/97d63df25da3220de52769fdab4f819bcc20cddd). NeoForge selected standalone over nested beta48. No exact upstream renderer issue matched. [Accessories #387](https://github.com/wisp-forest/accessories/issues/387) is a separate beta53 common-side FabricLoader call; maintainer confirmation, changelog and bytecode establish that beta54 removed it.

- **Beta49 + Tailcraft:** title screen, fresh world, integrated LAN host start and clean shutdown passed; no second client joined.
- **Beta54 without Tailcraft:** 113 JARs, title screen at 45.776s in llvmpipe, existing world loaded with 6,081 recipes and `PackTest joined the game`; exit clean. `run/acc54-client/` and `run/acc54-world.log`. Standalone JAR SHA-256 `cbecac21acbaf323349afa263b22cda67c3e836f928f6cf3f951ba460c196d15`.

Historical beta54 Packwiz exports (client 114 refs, server 92, 28 overrides each) under `run/acc54-packbuild/`: client SHA-256 `95777687952e304e9672e7cbf878dee2e4b5da42bd193e142637ac7f22450f03`, server `6dbf8519f9940d1fbf46ecdfa05f4d02be143e2f60e6f3d9edaf7071b999c8b1`. Clears that startup failure only, not authenticated play, load or Tailcraft inclusion.
