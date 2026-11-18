# Experimental dedicated-server baseline

This is a minimal compatibility experiment, not the full pack or a production server. It has its own pinned artifacts in [`mods.lock.json`](mods.lock.json) and installer; its success does not prove that a current full-pack archive installs or runs.

## Reproduce

Use Java 21 and network access. Install into a new empty directory:

```sh
JAVA_HOME=/path/to/java-21 python3 server-baseline/install.py /path/to/new-empty-server
```

The installer verifies pinned downloads and runs the official NeoForge installer. It does not accept Minecraft's EULA. Review and accept the EULA yourself before starting the server.

## Evidence

- [`evidence/core-boot.log`](evidence/core-boot.log): baseline fresh-world boot and clean stop.
- [`evidence/expanded-boot.log`](evidence/expanded-boot.log) and [`evidence/optimization-boot.log`](evidence/optimization-boot.log): historical mod-expansion stages; see [server and performance investigation](../research/server.md) for limitations and unresolved compatibility questions.
- [`evidence/compatibility-trial-boot.log`](evidence/compatibility-trial-boot.log): isolated datapack trial, not installed in the current pack.
- [`evidence/server-zip-boot.log`](evidence/server-zip-boot.log): bootable server ZIP and server-default verification; see the [validation report](evidence/server-zip-validation.md).
- [`evidence/w3-current-automated-logistics-probe.log`](evidence/w3-current-automated-logistics-probe.log): block registration probe, not player gameplay.

These runs used disposable worlds and mostly zero-player or localhost conditions. They do not establish multiplayer capacity, gameplay balance, terrain equivalence, or performance. For current full-pack evidence, use the [archive verification index](../docs/release-snapshot.md).
