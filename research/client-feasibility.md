# Local client feasibility check

**Update:** A later agent-machine startup diagnostic did reach the client menu using an unauthenticated placeholder identity. See [the client archive check](client-mrpack-check.md) for the exact snapshot and limitations. The earlier statements below describe the initial check, not the latest state.

Snapshot: 2026-11-16. A client was **not launched**. This is environment diagnostics, not client validation.

- At inspection, this machine had no `minecraft-launcher`, `prismlauncher`, or `flatpak` executable and no `~/.minecraft` or standard PrismLauncher data directory. This does not search other users' data or machine credentials.
- Minecraft's official [account requirements](https://help.minecraft.net/hc/en-us/articles/19615552270221-Accounts-Required-to-Play-Minecraft) say Java Edition on Linux requires a Microsoft account. No authorized local launcher session was available to this investigation. Installing launcher binaries by itself would not supply game entitlement or a signed-in session. We did not borrow workstation credentials, impersonate an account, generate a fake session, or bypass login.
- Java 21 and Xvfb are installed. Starting `xvfb-run -a -s '-screen 0 1280x720x24 +extension GLX'` succeeded. An isolated GLX context reported `Mesa`, `llvmpipe (LLVM 19.1.7, 256 bits)`, OpenGL `4.5 (Compatibility Profile) Mesa 25.0.7-2+deb13u1`. This establishes a software-rendered GLX context only; it does not establish that GLFW/Minecraft, Sodium, Iris, the client mod set, rendering or the game will work, nor does it measure laptop/GPU performance.
- At this check `pack/pack.toml` identified Minecraft 1.21.1 and NeoForge 21.1.266; pack files were under active development, so the check is not a certification of their contents.

To run a legitimate client smoke test, an authorized Minecraft-owning account must sign in to a launcher on a suitable test machine. The launcher must preserve its own credentials; do not capture account tokens or transfer the user's workstation credentials into CI. Then materialize the exact manifest in a disposable instance, capture client logs after login, join the test server, and test rendering, shaders, flight and disconnect/reconnect. A no-account dedicated-server test remains independently possible and does not substitute for this client check.

## Current manifest static check

On the resumed agent-machine pass, all 31 current client-side mod JARs were downloaded into a disposable local directory and checked against the manifest's SHA-512 values. Inspection of top-level `META-INF/neoforge.mods.toml` found no duplicate declared mod IDs among the inspected JARs. Kotlin for Forge's all-in-one JAR did not expose that metadata file at the top level and needs separate loader-aware inspection; nested JAR resolution and mixin compatibility were not checked by this scan. This is not a client launch, rendering test, or proof that the installed dependency graph is complete. The shader archive has a separate checksum validation from the pack verifier.

The later diagnostic's artifact comparison covered the then-current set before OpenLoader and Prickle were staged. A subsequent [multiplayer smoke test](multiplayer-smoke.md) launched a client that included both loader JARs and joined the dedicated server, so they have now been present in a client run; hash-verified installation against a frozen archive still rests on the archive checks above.
