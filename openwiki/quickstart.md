---
type: guide
title: Mineaeronatics quickstart
description: Find the pack sources, verification fence and private playtest instructions.
tags: [quickstart, minecraft, pakku]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-15T23:44:48.320Z
sources:
  - id: openwiki-source-7f1128611d8d832ea8e26c38
    resource: repo://.github/workflows/validate.yml
  - id: openwiki-source-8037e2358a2c4f9b2c722a11
    resource: repo://AGENTS.md
  - id: openwiki-source-d03b51d5297bc60a1ca3e855
    resource: repo://docs/release-snapshot.md
  - id: openwiki-source-087eba00552dd18eea07c030
    resource: repo://pakku/full-source/pakku-lock.json
  - id: openwiki-source-f855f18bb4a22aa6d6aca039
    resource: repo://research/README.md
generated: { by: "pi", at: "2026-12-15T23:44:48.320Z" }
---

The [Pakku lock](../pakku/full-source/pakku-lock.json) targets Minecraft 1.21.1 and NeoForge 21.1.266.

<!-- openwiki: broken internal link [../AGENTS.md#build-and-install-a-private-snapshot] heading anchor "build-and-install-a-private-snapshot" does not exist in "../AGENTS.md". Fix the href or restore the target, then delete this comment. -->
- [Build and install a private snapshot](../AGENTS.md#build-and-install-a-private-snapshot): private `overrides/` references, projected MRPACKs, and the server ZIP built from the server MRPACK.
<!-- openwiki: broken internal link [../AGENTS.md#contributing] heading anchor "contributing" does not exist in "../AGENTS.md". Fix the href or restore the target, then delete this comment. -->
- [Contribute and run checks](../AGENTS.md#contributing): from the repo root, run `python3 tools/check.py --self-test` then `python3 tools/check.py`; CI runs the same fence in [validate.yml](../.github/workflows/validate.yml).
<!-- openwiki: broken internal link [../AGENTS.md#pack-catalog-and-work-orders] heading anchor "pack-catalog-and-work-orders" does not exist in "../AGENTS.md". Fix the href or restore the target, then delete this comment. -->
- [Playtest priorities and known issues](../AGENTS.md#pack-catalog-and-work-orders) · [Research and evidence index](../research/README.md) · [Private archive receipts](../docs/release-snapshot.md)
<!-- openwiki: broken internal link [../research/archive/nov-2026-receipts.md#w9-tailcraft-port-evidence] file "../research/archive/nov-2026-receipts.md" does not exist. Fix the href or restore the target, then delete this comment. -->
- [Tailcraft for NeoForge](https://github.com/Hellfrosted/tailcraft) is maintained separately. The [Tailcraft port trial](../research/archive/nov-2026-receipts.md#w9-tailcraft-port-evidence) records the pack-side tests.
