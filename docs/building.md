# Build and verify private playtest artifacts

Use this page for commands. The [OpenWiki build architecture](../openwiki/architecture/pack-build.md) explains how inputs become archives; [installation paths](../openwiki/operations/install-paths.md) explains which artifact to choose. These builds are for private development. Publication requires a separate [release review](distribution-release-gate.md).

## 1. Prepare the tools and check the tree

Use Python 3.11+, Java 21, and Packwiz. To install the tested Packwiz revision, use Go 1.24+:

```sh
go install github.com/packwiz/packwiz@v0.0.0-20261014010756-170b22d78595
python3 tools/check-pack.py
python3 -m unittest discover -s tests -v
```

### Java 21 security

Use a Java 21 build whose vendor confirms a fix for CVE-2026-114938 (Java4Shell). Until then, add `-XX:-UseBASE64Intrinsics` to Minecraft's client JVM arguments and existing HotSpot dedicated servers' `user_jvm_args.txt`. The bootable server ZIP includes this flag. Restart Minecraft after changing the runtime or arguments. Verify with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version` and look for `UseBASE64Intrinsics = false`. See the [advisory](https://calif.io/java4shell/#recommendations).

<a id="packwiz-pin"></a>

### Pin Packwiz for recorded builds

For builds used as evidence, pass `--packwiz-sha256`; the builder refuses a mismatch. The revision identifies the source, not the executable bytes. The Linux amd64 binary used on 2026-11-17 had SHA-256 `468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3`. Use the recorded digest only for that binary. For another platform or build, record its actual digest and provenance.

## 2. Build the side-specific mrpacks

Set `PACKWIZ_SHA256` to the recorded digest for the binary you intend to use:

```sh
python3 tools/build-pack.py \
  --packwiz "$(go env GOPATH)/bin/packwiz" \
  --packwiz-sha256 "$PACKWIZ_SHA256" \
  --output /path/to/build-output
```

You may omit the binary digest for local iteration. The output must be outside `pack/`; the command overwrites `client.mrpack` and `server.mrpack`. Packwiz may need network access for referenced files. Special publisher pins are resolved by the builder. The source pack is not modified.

- `pack/` supplies indexed shared files. `side-overrides/` supplies side-only files; `defaultconfigs/` supplies partial server TOMLs to both archives. See the [defaults rationale](../defaultconfigs/README.md) and [loader verification](../server-baseline/evidence/server-zip-validation.md).
- TMRV Updated and Generator Accelerator 2 use exact publisher references, not bundled JARs. The reviewed metadata-patched Alternate Current is different: its hash-checked local JAR is embedded on both sides. Arbitrary JAR overrides remain prohibited. Do not assume Modrinth's upload validator or a launcher accepts the private archive's publishers or that a plain Packwiz updater can resolve the embedded pin.

## 3. Install the selected artifact

Import `client.mrpack` into a compatible launcher in a fresh instance. For `server.mrpack`, use a server-capable installer that verifies hashes and supports the pinned NeoForge version, or produce a ready-to-extract server ZIP:

```sh
python3 tools/build-server-zip.py \
  --source /path/to/build-output/server.mrpack \
  --output /path/to/build-output/server.zip \
  --java /path/to/java21
```

The ZIP includes resolved server mods, overrides, NeoForge libraries and launch scripts. It does **not** accept the EULA. Extract into a fresh directory, review the EULA independently, then use the matching start script. Installer-generated library bytes can vary; do not use equality of independently built server ZIP hashes as the sole reproducibility check. Record the mod set and override bytes as well.

### Prism updater (separate distribution path)

```sh
python3 tools/build-prism-instance.py \
  --pack-url https://example.invalid/mineaeronatics/pack.toml \
  --platform linux \
  --binary /path/to/packwiz-install_linux_x64 \
  --output /path/to/build-output/mineaeronatics-prism-linux.zip
```

Supply the matching unmodified updater for `linux`, `windows`, or `macos`, and record its release URL and SHA-256. The builder packages the supplied executable and license without downloading a replacement. Prism runs it before launch against the instance's Minecraft directory. Verify that the hosted manifest and all its pins work with the chosen updater before offering this path; it is not an mrpack install.

## W10 Pakku candidate (private gate only)

Packwiz remains authoritative until the cutover is recorded. For the isolated
candidate, use Python 3.13.5, OpenJDK 25.0.5 on `PATH` for Pakku, and OpenJDK
21.0.13 for the runnable ZIP. Use the official Pakku 1.5.0 release asset; the
builder verifies its SHA-256 before execution. The private override root contains
`.pakku/` inputs checked against the tracked manifest. Keep it read-only and
outside the checkout. Neither frozen W5 archives nor Packwiz metadata are build inputs.

```sh
bash tools/build-pakku.sh "$W10_PRIVATE_WITNESS/overrides" /path/to/pakku.jar /path/to/new/pair
python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack \
  --output /path/to/new/server.zip --java "$W10_SERVER_JAVA"
python3 tools/audit-pakku.py --inventory  # offline
python3 tools/audit-pakku.py              # Modrinth queries, no pin changes
```

The builder publishes only `client.mrpack` and `server.mrpack` in a new directory;
native exports are discarded. To test both rebuilds and full parity, use
`research/w10-pakku-slice/check-private-witness.sh WITNESS PAKKU_JAR NEW_OUTPUT SERVER_JAVA`.
The witness root also contains `frozen/{client.mrpack,server.mrpack,server.zip}`.
Run the staged dispatch only after the private runner is approved.

For an authorized clean Prism test, import the candidate `client.mrpack` into a
disposable agent-machine profile. **Do not attach the Packwiz prelaunch updater**:
it cannot apply the Pakku candidate's builder-only files. No production updater or
rollback is offered for this candidate; the offline payload rehearsal is not an
approved delivery path. See the [migration gates](../research/w10-pakku-migration.md).

## 4. Record what passed

Record the source revision and dirty-tree inputs, the builder executable digest, and both mrpack hashes. Inspect archive contents and test clean installs, client and dedicated-server startup, and a join in a disposable world. Record gameplay and load checks separately. Iterate on the agent machine; reserve the user's workstation for the final human playtest.

Use [validation workflows](../openwiki/testing/validation.md) for the distinction between offline checks, Modrinth drift reporting and runtime evidence. For previous exact results, see the [archive evidence](release-snapshot.md), [corrected-path server test](../research/current-expanded-server-test.md), [client archive install](../research/tmrv-fork-archive-install.md) and [GA2 multiplayer world-join check](../research/ga2-final-client-world-join.md). None substitutes for testing a newly built snapshot.

<a id="upstream-model"></a>

## Tooling decision

The [TerraFirmaGreg comparison](../research/terrafirmagreg-modern.md) records the upstream revision, choices and packaging failures behind this layout. Use Packwiz for pins and sides, and verify both archive contents before distribution.
