---
type: architecture
title: Pack source and archive assembly
description: How Pakku pins and checked private overrides become client and server archives, with Packwiz retained for rollback.
tags: [pakku, packaging, reproducibility]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-19T23:11:18.439Z
sources:
  - id: openwiki-source-b06c1dff488d05f7af3e51a2
    resource: repo://docs/building.md
  - id: openwiki-source-f093f74ee7ccb9f8db013f15
    resource: repo://pack/mods/alternate-current.pw.toml
  - id: openwiki-source-8e25ef68c42cf080f591c60a
    resource: repo://tests/test_build_pack.py
  - id: openwiki-source-7073d5d45a16413f5ed01ba2
    resource: repo://tools/build-pack.py
generated: { by: "pi", at: "2026-11-19T23:11:18.439Z" }
---

## Active Pakku build

The reviewed Pakku project declares sides in `pakku.json`, resolved files in `pakku-lock.json`, and exception pins in `export-pins.json`. The builder checks the Pakku JAR and stages the checked private override files outside the checkout. It projects the native Modrinth export to separate deterministic client and server MRPACKs. The projection adds exact reviewed external references, rejects destination collisions, and accepts only the reviewed embedded JAR hashes. The runnable ZIP is built from the projected server MRPACK, never from native ServerPack output.

## Packwiz rollback snapshot

`pack/pack.toml` pins the game and loader and hashes `pack/index.toml`. The index in turn hashes each input, including the `.pw.toml` files that identify artifacts, declare their sides and pin their SHA-512. A pin change therefore requires an index refresh before building. `tools/build-pack.py` verifies the chain against a snapshot; it runs Packwiz in a temporary copy, not against the checked-out `pack/`.

### How the legacy builder assembles each side

- Shared indexed files, license notices and validated partial `defaultconfigs/*-server.toml` files go into both archives. `side-overrides/<side>/` is a separate input and lands at game-relative paths only in the matching archive.
- Packwiz exports standard references. The builder checks exported URLs and SHA-512 against source metadata, requires sizes and SHA-1 fields, and rejects missing or unexpected entries. It handles the exact TMRV Updated and Generator Accelerator 2 publisher pins separately, verifying the downloaded bytes and emitting references, not bundling those JARs.
- Arbitrary JAR overrides are rejected. The reviewed, metadata-patched Alternate Current is a separate embedded-artifact path: an exact pin must match its hash, side and destination; local bytes must match the pinned size and SHA-512. The builder places those bytes in both archives' overrides rather than creating a download reference. Do not assume a launcher that reads raw Packwiz metadata implements this builder-specific path.
- The final pass includes metadata marked for the requested side or `both`. Case-insensitive duplicate reference basenames and override/reference collisions fail instead of silently installing two copies. ZIP entry order and metadata are fixed for identical inputs and resolved artifact metadata; each archive replaces its target individually, not as part of a two-file transaction.

The [build guide](../../docs/building.md) has invocation and tool-pin instructions. For the actual install targets see [installation paths](../operations/install-paths.md); for local fixture coverage and what it does not prove, see [validation](../testing/validation.md).
