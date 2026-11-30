# Tailcraft

Unofficial [Tailcat for Minecraft](https://github.com/tailscale/tailcat-for-minecraft) fork for NeoForge 1.21.1. It tunnels Minecraft TCP without port forwarding or a separate Tailscale installation. Install the same JAR on the host and each client. [Source provenance](UPSTREAM.md)

- **Dedicated:** Start the server and share the `tc…` address printed in its console or saved in `config/tailcraft.json`. Players paste it into the normal Multiplayer address field. Direct LAN connections still work. Set `"enabled": false` in that config to disable Tailcraft.
- **Single-player:** In **Open to LAN**, enable **Tailcraft** and publish. Copy the temporary address from chat; it expires when the world closes.
- **Access:** Treat the address as reachable by anyone who has it. Keep Minecraft authentication and an allowlist enabled. Tunnel users appear as `127.0.0.1`; ban by player, not IP. Keep `config/tailcraft/server.key` private and back it up if you need to preserve the address on migration.
- **Operator commands:** `/tailcraft address` shows it; `/tailcraft regenerate confirm` invalidates the old address. `/tc` also works. The helper retries lost connections; Minecraft keeps running.

## Build and test

From the repository root with JDK 21 (`JAVA_HOME`), `curl`, `tar` and `jq`. The native script verifies its pinned Go toolchain if downloaded; the mod verifies the embedded helper before launch.

```sh
ports/tailcraft/scripts/build-natives.sh
export PATH="$PWD/run/w9-tailcraft/toolchains/go1.27.4/bin:$PATH"
(cd ports/tailcraft/helper && CGO_ENABLED=0 GOTOOLCHAIN=local go test ./...)
ports/tailcraft/gradlew -p ports/tailcraft :mod:build
```

JARs land in `run/w9-tailcraft/gradle-build/mod/libs/`. Use `:mod:runClient` or `:mod:runServer` for isolated dev runs (review the EULA before starting the server); `TAILCRAFT_HELPER` overrides the helper only in development. [CI](../../.github/workflows/tailcraft.yml) · [Runtime evidence](../../research/w9-tailcraft-port.md)
