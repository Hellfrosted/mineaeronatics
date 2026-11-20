---
type: operations
title: Client and server installation paths
description: Install the projected client MRPACK with Prism or the dedicated server ZIP; distinguish those from the separate server baseline.
tags: [installation, server, prism]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-20T03:51:27.932Z
sources:
  - id: openwiki-source-b06c1dff488d05f7af3e51a2
    resource: repo://docs/building.md
  - id: openwiki-source-0d32689b82ecc12421589b72
    resource: repo://server-baseline/install.py
  - id: openwiki-source-c8d5cd8019bd6d1b25eea977
    resource: repo://tools/build-server-zip.py
generated: { by: "pi", at: "2026-11-20T03:51:27.932Z" }
---

| Target | Entry point | What it produces or installs |
| --- | --- | --- |
| Client or server MRPACK | `tools/build-pakku.sh` | Side-filtered references and overrides. Import the client in a fresh Prism instance. The server MRPACK does not include NeoForge launch libraries. |
| Bootable dedicated server ZIP | `tools/build-server-zip.py --source <server.mrpack> --output <server.zip> --java <java21>` | A staged NeoForge installation with resolved server mods, overrides, JVM arguments and launch scripts. |
| Isolated baseline | `JAVA_HOME=<jdk21> python3 server-baseline/install.py <empty-dir>` | An independently locked experimental server installation, not a test of the full current pack. |

The bootable ZIP builder checks the archive's NeoForge version, verifies the installer SHA-256, and checks referenced server downloads for size and SHA-512 before adding overrides. Extract it to a fresh location and review the EULA independently; producing the archive does not accept it. The separate baseline installer refuses nonempty destinations and verifies downloads against its own lock. Do not use baseline success as evidence that a full mrpack installs or boots.

For authorized private Pakku delivery, verify the expected client MRPACK digest and import via Prism **Add Instance → Import**. First acquisition was verified; live update and save-preserving rollback were not.

Use the [build guide](../../docs/building.md) for commands and pinned tool details, the [release gate](../../docs/distribution-release-gate.md) before distributing any artifact, and [validation](../testing/validation.md) to choose what to test next.
