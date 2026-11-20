---
type: architecture
title: Pack source and archive assembly
description: How Pakku pins and checked private overrides become client and server archives.
tags: [pakku, packaging, reproducibility]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-20T03:51:27.932Z
sources:
  - id: openwiki-source-b06c1dff488d05f7af3e51a2
    resource: repo://docs/building.md
generated: { by: "pi", at: "2026-11-20T03:51:27.932Z" }
---

The reviewed Pakku project declares sides in `pakku.json`, resolved files in `pakku-lock.json`, and exception pins in `export-pins.json`. The builder checks the Pakku JAR and the listed private override hashes before exporting in a temporary directory. It also stages the tracked Geology datapack on both sides.

The projection turns the native Modrinth export into separate client and server MRPACKs. It adds exact reviewed external references, rejects destination collisions, and accepts only reviewed embedded JAR paths and hashes. The runnable ZIP is built from the projected server MRPACK, not native ServerPack output.

See the [build guide](../../docs/building.md) for invocation and tool pins, [installation paths](../operations/install-paths.md) for launch instructions, and [validation](../testing/validation.md) for what each check proves.
