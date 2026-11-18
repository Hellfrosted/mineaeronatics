---
type: integration
title: Tailcraft networking port
description: How the NeoForge mod manages a native helper for dedicated hosting, LAN sharing, and client connections.
tags: [tailcraft, multiplayer, neoforge]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-18T04:14:43.171Z
sources:
  - id: openwiki-source-055cc08a8182deaca36e3bdf
    resource: repo://ports/tailcraft/helper/cmd/tailcraft-helper/main.go
  - id: openwiki-source-acf76b645ccadb335919e347
    resource: repo://ports/tailcraft/helper/internal/identity/identity_test.go
  - id: openwiki-source-4d9b78568342d836dec61baa
    resource: repo://ports/tailcraft/mod/src/main/java/io/github/refinedchicken/tailcraft/client/ClientTunnels.java
  - id: openwiki-source-2787fdd06f41e6bd6bb55ac3
    resource: repo://ports/tailcraft/mod/src/main/java/io/github/refinedchicken/tailcraft/client/LanHost.java
  - id: openwiki-source-162a443b357715277bf3cbe1
    resource: repo://ports/tailcraft/mod/src/main/java/io/github/refinedchicken/tailcraft/server/ServerHost.java
  - id: openwiki-source-a5b74d2c7dbff0aa4b41722a
    resource: repo://ports/tailcraft/README.md
generated: { by: "pi", at: "2026-11-18T04:14:43.171Z" }
---

Tailcraft is maintained under `ports/tailcraft/`. The Java mod integrates with Minecraft's lifecycle and address handling; a platform-specific Go child process owns the tunnel and reports readiness or failure as JSON events. The bundled helper is extracted and checked before use. This is an additional connection path, not a replacement for Minecraft authentication or the normal server port.

| Path | Lifecycle |
| --- | --- |
| Dedicated server | The mod starts a host helper targeting the local Minecraft listener. A private identity file and pinned relay region preserve the advertised address across restarts. Failure triggers bounded retry backoff without stopping Minecraft. |
| Open to LAN | Opting in starts an ephemeral host helper for the integrated server. Its identity is not reused, and stopping the LAN session stops the helper. |
| Client join or ping | Resolving a Tailcraft address starts or reuses a helper whose loopback listener Minecraft connects to. Idle tunnels are cleaned up; the active connection is not treated as idle. |

Keep the dedicated server identity file private and out of logs, docs and indexes. An advertised address is a way to reach the server, not a substitute for online-mode and whitelist controls. The server sees tunneled traffic as loopback, so IP bans cannot distinguish tunneled players.

Go tests cover identity persistence and ephemeral identities. Java tests cover address, platform and helper-event parsing; these are distinct from an end-to-end relay and multiplayer test. See the [Tailcraft build and operator guide](../../ports/tailcraft/README.md) and [pack validation boundaries](../testing/validation.md).
