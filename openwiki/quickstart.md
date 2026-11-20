---
type: guide
title: Mineaeronatics quickstart
description: Start here to change a pack pin, build an archive, test a compatibility change, or work on Tailcraft.
tags: [quickstart, minecraft, pakku]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-19T23:11:18.439Z
sources:
  - id: openwiki-source-7f1128611d8d832ea8e26c38
    resource: repo://.github/workflows/validate.yml
  - id: openwiki-source-7ca6d583daedb3611bd1d23f
    resource: repo://pack/pack.toml
generated: { by: "pi", at: "2026-11-19T23:11:18.439Z" }
---

Mineaeronatics is an experimental Create and Aeronautics pack. Pakku is the active build path. The verified cutover targets **Minecraft 1.21.1 and NeoForge 21.1.266**, matching the frozen Packwiz rollback manifest. Use a fresh instance and a disposable world when playtesting.

| I want to… | Start here |
| --- | --- |
| Change a mod pin or override | [Pack source and archive assembly](architecture/pack-build.md) explains the Pakku lock, private overrides and how side selection works. |
| Change a game setting or datapack | [Game configuration and datapack layers](architecture/game-configuration.md) maps files to their install locations and checks. |
| Build or install a test artifact | The [build runbook](../docs/building.md) has commands; [installation paths](operations/install-paths.md) explains which artifact to choose. |
| Find gameplay priorities or previous results | [Pack catalog and work orders](../docs/pack-catalog-and-work-orders.md) tracks upcoming tests; [archive evidence](../docs/release-snapshot.md) records which builds passed which checks. |
| Check a change or try a candidate | [Metadata checks and compatibility trials](testing/validation.md) separates local fixture tests from live download, startup and gameplay evidence. |
| Work on multiplayer connectivity | [Tailcraft networking port](integrations/tailcraft.md) explains which processes own hosting and joining. |

Run the offline inventory and fixture checks before building or staging a change. Hosted CI also runs Ruff:

```sh
python3 tools/audit-pakku.py --inventory
python3 -m unittest discover -s tests -v
```

Private build and playtest results do not clear the [distribution gate](../docs/distribution-release-gate.md).
