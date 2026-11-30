---
type: guide
title: Mineaeronatics quickstart
description: Find the pack sources, verification fence and private playtest instructions.
tags: [quickstart, minecraft, pakku]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-30T20:22:58.215Z
sources:
  - id: openwiki-source-7f1128611d8d832ea8e26c38
    resource: repo://.github/workflows/validate.yml
  - id: openwiki-source-b06c1dff488d05f7af3e51a2
    resource: repo://docs/building.md
  - id: openwiki-source-f349c89559c4cd2925a6a0e8
    resource: repo://research/w10-pakku-slice/full-source/pakku-lock.json
  - id: openwiki-source-66c6b4ed1002f7045a480f19
    resource: repo://tools/check.py
generated: { by: "pi", at: "2026-11-30T20:22:58.215Z" }
---

The [Pakku lock](../research/w10-pakku-slice/full-source/pakku-lock.json) targets Minecraft 1.21.1 and NeoForge 21.1.266.

- [Build and install](../docs/building.md): private override inputs, projected MRPACKs, and the ZIP built from the server MRPACK.
- [Contribute](../CONTRIBUTING.md): CI and local checks use `tools/check.py`; CI also runs its failure self-test.
- [Playtest priorities](../docs/pack-catalog-and-work-orders.md) · [Dated evidence](../research/README.md) · [Tailcraft port](../ports/tailcraft/README.md)
