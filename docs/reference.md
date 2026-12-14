# Reference

One entry per public tool in `tools/`. Trial apparatus is listed at the end, without entries.

<a id="build-pakku.sh"></a>
## `build-pakku.sh`

```sh
bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT
```

Builds the canonical private MRPACK pair into a new directory. Refuses an existing output, verifies the Pakku JAR checksum, and runs [`validate-pack.py`](#validate-pack.py) first. Learn: [Pakku pipeline](learn.md#pakku-pipeline), [Private snapshot](learn.md#private-snapshot).

<a id="build-server-zip.py"></a>
## `build-server-zip.py`

```sh
python3 tools/build-server-zip.py --source server.mrpack --output server.zip [--java JAVA21]
```

Builds a bootable dedicated-server ZIP from the projected server MRPACK: NeoForge installed in place, client-side mods filtered out, configs and side overrides applied, start script included. The ZIP holds resolved mods, so it is a distribution artifact under the [distribution gate](learn.md#distribution-gate). It starts nothing and does not accept the EULA. Learn: [Pakku pipeline](learn.md#pakku-pipeline).

<a id="check.py"></a>
## `check.py`

```sh
python3 tools/check.py [--self-test]
```

The verification fence: Ruff, export pins and checksums, Pakku metadata, and unit tests — the same command locally and in CI, stopping at the first failure. `--self-test` proves a failing check is refused. Learn: [Verification and evidence](learn.md#verification-and-evidence).

<a id="audit-pakku.py"></a>
## `audit-pakku.py`

```sh
python3 tools/audit-pakku.py [--source SOURCE] [--inventory]
```

Reports read-only drift from the reviewed Pakku lock and external-pin policy, without changing pins. `--inventory` lists all pins offline. Learn: [Private snapshot](learn.md#private-snapshot).

<a id="validate-pack.py"></a>
## `validate-pack.py`

```sh
python3 tools/validate-pack.py
```

Validates tracked export pins and override checksums before a build or a test run. No arguments. Learn: [Sides and overrides](learn.md#sides-and-overrides). The internal `validate-csvs.py` applies the same before-build refusal to tracked research CSVs: header field counts, no blank rows, contiguous `row` ids.

<a id="receipt.py"></a>
## `receipt.py`

```sh
python3 tools/receipt.py --label LABEL [--out FILE] -- COMMAND...
```

Turns a command into a receipt: command, exit code, output, versions, hashes and environment, for a dated research record. Learn: [Verification and evidence](learn.md#verification-and-evidence).

<a id="compare-pack-archives.py"></a>
## `compare-pack-archives.py`

```sh
python3 tools/compare-pack-archives.py REFERENCE_DIR CANDIDATE_DIR [--reference-path PATH]
```

Read-only semantic comparison of client/server MRPACK archive pairs. `--reference-path` limits the reference side; candidate extras still fail. Learn: [Verification and evidence](learn.md#verification-and-evidence), [Private snapshot](learn.md#private-snapshot).

## Not public surface

`audit-versions.py` is a shared library with no CLI. `compat-generate.py` is trial apparatus for dated research records, not a supported entry point. (The one-off trial tools `install-tmrv-local.py`, `make-tmrv-test-mrpack.py` and `stage-geology-recipe-trial.py` were deleted in the 2026-12-13 ponytail-audit cleanup, PR #3.) The Pakku manifest and lock are build inputs, not exports — see [Pakku pipeline](learn.md#pakku-pipeline). Coverage is enforced by `tests/test_docs.py`: every file in `tools/` is either an entry above or named here.
