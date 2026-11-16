# Client archive installation and startup check

On 2026-11-16 an isolated `/tmp` test used `tools/build-pack.py` and Packwiz revision `v0.0.0-20261014010756-170b22d78595` to build a client archive. Its SHA-256 was `22999318f8a6ea3c4e157c1026bc9c7eb307394d000621f24f5e92aa2a53b67e`. It contained 32 mod references (including `joc-1.2.1.jar`) and three overrides. This identifies the tested snapshot, not necessarily the current changing pack.

`minecraft-launcher-lib` 8.0 `mrpack.install_mrpack` installed the archive into a fresh temporary directory, downloading Minecraft 1.21.1, its assets and NeoForge 21.1.266. An independent check compared the sizes, SHA-1 and SHA-512 of every installed mod to the archive, and all three overrides byte-for-byte. Installation returned successfully and identified launch version `neoforge-21.1.266`.

A local startup diagnostic with Java 21, Xvfb, Mesa llvmpipe and a placeholder, unauthenticated identity reached the initial accessibility screen and then the main menu. The menu displayed Minecraft 1.21.1, NeoForge 21.1.266 and 49 loaded mods (including nested components). The Quit Game button shut it down with exit code 0. Relevant log excerpts:

```text
INSTALL COMPLETE; launch version: neoforge-21.1.266
[Render thread/INFO] [mojang/Window]: OpenGL Renderer: llvmpipe (LLVM 19.1.7, 256 bits)
[Render thread/INFO] [mojang/Window]: OpenGL Version: 4.5 (Core Profile) Mesa 25.0.7-2+deb13u1
[modloading-worker-0/INFO] [ne.ne.ne.co.NeoForgeMod/NEOFORGE-MOD]: NeoForge mod loading, version 21.1.266, for MC 1.21.1
[Render thread/WARN] [ModernFix/]: Game took 94.617 seconds to start
[Render thread/INFO] [minecraft/Minecraft]: Stopping!
Exit code: 0
```

The fake identity produced expected authentication and Realms errors. Mesa reported GLSL 4.60 unsupported while initializing graphics; reaching the menu does not establish shader or in-world rendering works. Euphoria Patcher contacted its update service and installed patches within the temporary instance during startup, so runtime state is not fully determined by the archive alone. No user account, user workstation, world, multiplayer connection, real GPU or actual gameplay was tested. The downloaded Minecraft and third-party artifacts remain in the temporary test directory and are not included here.

## Notice-bearing archive recheck

The later client archive, SHA-256 `dc085d56655da0986087315582b1994816fa4ce0e51035e291690d8d6c258261`, was installed into another empty temporary directory using `minecraft-launcher-lib` 8.0. This recheck deliberately skipped game and loader dependency installation and did not repeat the boot. All 32 downloaded references again matched their declared sizes, SHA-1 and SHA-512, including Joy of Creation. All eight overrides matched their archive bytes: the three configurations plus the five files under `mineaeronatics-licenses/` (Create Connected AGPL-3.0, GPL-3.0, LGPL-3.0, override notices, and SparseStructures MIT). The earlier boot applies to the previous archive; this subsequent archive adds the notices.
