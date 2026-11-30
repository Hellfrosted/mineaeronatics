# Client preflight — 2026-11-16

No signed-in launcher session was available. [Account required for authenticated play](https://help.minecraft.net/hc/en-us/articles/19615552270221-Accounts-Required-to-Play-Minecraft); never transfer workstation credentials. Java 21 and Xvfb/GLX worked with Mesa llvmpipe (LLVM 19.1.7, OpenGL 4.5). No Minecraft launch in this check.

All 31 then-pinned client JARs passed SHA-512. No duplicate IDs in inspected top-level `neoforge.mods.toml`; Kotlin for Forge's all-in-one JAR had no such top-level file. No nested dependency or mixin validation.

Later evidence: [archive install and menu](client-mrpack-check.md) · [offline client join with OpenLoader and Prickle](multiplayer-smoke.md).
