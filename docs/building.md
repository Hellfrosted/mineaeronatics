# Build and verify private playtest artifacts

Pakku is the authoritative builder. [`pakku.json` and `pakku-lock.json`](../research/w10-pakku-slice/full-source/) hold the project list, exact pins and sides; `export-pins.json` records reviewed exceptions. Build and test on the agent machine. This is a private development path; publication requires a separate [release review](distribution-release-gate.md).

## Build both sides

Use the verified toolchain: Python 3.13.5, OpenJDK 25.0.5.1 on `PATH` for Pakku, and OpenJDK 21.0.13.1 for the runnable server ZIP. Download the [official Pakku 1.5.0 release JAR](https://github.com/juraj-hrivnak/Pakku/releases/tag/v1.5.0); the builder checks its SHA-256 before running it. The private override root is a read-only directory outside the checkout containing the `.pakku/` paths listed in `overrides.sha256`. Keep the patched Alternate Current JAR and any other private inputs out of Git and CI artifacts. The builder also stages the tracked `overrides/openloader/minea-geology-fixes/` datapack on both sides.

```sh
bash tools/build-pakku.sh /path/to/private-overrides /path/to/pakku.jar /path/to/new/pair
python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack \
  --output /path/to/new/server.zip --java /path/to/java21/bin/java
```

The Pakku builder writes `client.mrpack` and `server.mrpack` to a new directory. It projects sides, applies reviewed exact publisher pins, and verifies embedded JAR hashes. The runnable ZIP is built **only** from the projected server MRPACK; native Pakku ServerPack output is discarded. The runnable ZIP includes NeoForge and start scripts but does not accept the Minecraft EULA.

## Validate and audit

```sh
python3 tools/audit-pakku.py --inventory  # offline validation of project membership and sides, plus pin inventory
python3 tools/audit-pakku.py              # report compatible Modrinth drift without changing pins
python3 -m unittest discover -s tests -v
```

GitHub-hosted validation runs the offline metadata and test checks without private inputs.

## Install a private snapshot

Import the verified `client.mrpack` into a fresh Prism instance using **Add Instance → Import**. For authorized private object storage, use a scoped, expiring download URL; verify the expected SHA-256 before trusting the pack. Prism may warn about the three pinned publisher references outside its default trust policy and the embedded patched Alternate Current. Do not dismiss the warning for an unverified archive. Prism in-place updates and save-preserving rollback remain unverified.

Extract the dedicated-server ZIP into a fresh directory, independently review the EULA, and use the included start script. For `server.mrpack` alone, use a server-capable installer that verifies file hashes and supports the pinned NeoForge version. Record the input ref, toolchain and archive digests; verify clean installation, startup, and an in-world join separately from gameplay, saves and load tests.

### Java 21 security

Use a Java 21 build whose vendor confirms a fix for CVE-2026-114938 (Java4Shell). Until then, use `-XX:-UseBASE64Intrinsics` in the client JVM arguments and existing HotSpot servers’ `user_jvm_args.txt`. The runnable ZIP includes the flag. Restart after changing the runtime or arguments and verify `UseBASE64Intrinsics = false` with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version`. See the [advisory](https://calif.io/java4shell/#recommendations).

Previously delivered snapshots are unchanged by a new build.
