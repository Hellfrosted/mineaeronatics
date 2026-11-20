---
type: testing
title: Metadata checks and compatibility trials
description: What offline checks verify and how to separate drift reports and isolated trials from runtime evidence.
tags: [validation, ci, compatibility]
verified:
  - by: openwiki/0.9.0
    at: 2026-11-19T23:11:18.439Z
sources:
  - id: openwiki-source-7f1128611d8d832ea8e26c38
    resource: repo://.github/workflows/validate.yml
  - id: openwiki-source-96d555357737ca96bb003fd3
    resource: repo://tests/test_compat_generate.py
  - id: openwiki-source-7a183aab9a497f90e70e038f
    resource: repo://tools/audit-pakku.py
  - id: openwiki-source-263401591da2690bbce70806
    resource: repo://tools/audit-versions.py
  - id: openwiki-source-2a64b34e3c982513d2244664
    resource: repo://tools/compat-generate.py
  - id: openwiki-source-55c9068b3ce87fd53cebe81d
    resource: repo://tools/install-tmrv-local.py
  - id: openwiki-source-6156ffda642259194215ac07
    resource: repo://tools/make-tmrv-test-mrpack.py
generated: { by: "pi", at: "2026-11-19T23:11:18.439Z" }
---

## Offline checks

```sh
python3 tools/audit-pakku.py --inventory
python3 -m unittest discover -s tests -v
```

GitHub-hosted CI runs Ruff, offline Pakku inventory and the Python fixture suite without the private witness. Inventory checks manifest/lock membership and recognized sides; fixture coverage is not proof that the full mod set downloads or runs. Validate private overrides and artifact parity separately on the agent machine. The Packwiz index check is retained for rollback.

## Drift is not an upgrade decision

`tools/audit-pakku.py` queries Modrinth metadata for the reviewed Pakku lock without applying upgrades. Exceptions are reported separately. The legacy Packwiz audit (`tools/audit-versions.py`) shares the version selector and retains its state-file options. It prefers an exact Minecraft 1.21.1 match over its 1.21 fallback and ranks candidates by publication date, not version string. A different selected version ID is reported as drift; sources without Modrinth metadata and request errors are reported separately. No drift reported is not proof that all mods were checked. With `--state` and `--max-age`, a fresh state file can skip the network check. The audit does not edit Packwiz pins.

## Isolate the compatibility change

`tools/compat-generate.py` reads two SHA-512-pinned local JARs and creates a new datapack ZIP: it updates the Create crushing recipe schema and adds NeoForge item-existence conditions to sixteen catalyst loot tables. It rejects unexpected inputs and refuses to overwrite output. Tests exercise schema conversion, deterministic bytes and bad inputs. Separate TMRV trial tooling can rewrite a pinned client archive or install the pinned artifact into an isolated client; it is not the normal pack build.

For runtime evidence, record the exact artifact and test client startup and dedicated-server startup separately. Use a disposable world for a join and for the gameplay path touched by a change. Startup or join alone does not cover terrain generation, flight, rendering, or multiplayer load. See the [archive evidence record](../../docs/release-snapshot.md) and [installation paths](../operations/install-paths.md).
