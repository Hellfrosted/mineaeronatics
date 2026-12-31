# Building Mineaeronatics from a clean clone

This guide builds the client/server MRPACK pair from the tracked files in this repository. It
needs no private staging directory: every reviewed override, license notice and embedded JAR is
tracked here and verified against
[`pakku/full-source/overrides.sha256`](pakku/full-source/overrides.sha256).

To install a release or run a dedicated server, use
[SERVER-INSTALL.md](SERVER-INSTALL.md).

## Requirements

- **Java 21 or Java 25** to run Pakku (`java -version`). Pakku 1.5.0 is tested with Java 25;
  the pack itself supports both Java 21 and Java 25.
- **LuaJIT 2.1+** with `libz.so.1` and `libcrypto` available for LuaJIT FFI, plus standard
  `find`, `realpath`, `curl` and `sha256sum` utilities.
- **Pakku 1.5.0** JAR. It is not committed here; download the official release asset and verify
  its SHA-256:

  ```sh
  curl -fL -o pakku-1.5.0.jar \
    https://github.com/juraj-hrivnak/Pakku/releases/download/v1.5.0/pakku.jar
  echo '4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201  pakku-1.5.0.jar' \
    | sha256sum --check --strict -
  ```

  `tools/build-pakku.sh` checks this SHA-256 and refuses any other JAR before running it. The
  pair build reads its pinned URLs and hashes from `pakku/full-source/pakku-lock.json`; it does
  not download the mods.

## Build the pair

Run from the repository root. Both output paths must be new directories.

```sh
luajit tools/packtools.lua validate-pack
luajit tools/packtools.lua stage-public-inputs /tmp/mineaeronatics-witness
bash tools/build-pakku.sh \
  /tmp/mineaeronatics-witness /path/to/pakku-1.5.0.jar /tmp/mineaeronatics-pair
```

The result is two archives:

- `/tmp/mineaeronatics-pair/client.mrpack` — full client pack
- `/tmp/mineaeronatics-pair/server.mrpack` — full dedicated server reference pack (use this with
  [SERVER-INSTALL.md](SERVER-INSTALL.md); the release does not ship a bundled `server.zip`)

Release builds publish these as `mineaeronatics-<version>-client.mrpack` and
`mineaeronatics-<version>-server.mrpack` with `SHA256SUMS`.

`tools/build-pakku.sh` re-runs `luajit tools/packtools.lua validate-pack`, stages the reviewed
inputs from the witness through `pakku/stage-private-inputs.sh`, runs
`java -jar PAKKU_JAR export --no-server` in a scratch directory, and projects the native export
with `luajit tools/packtools.lua project-exports`. It never writes into the repository and cleans
its scratch directory on exit.

### What `stage-public-inputs` does

`tools/build-pakku.sh` expects a witness directory containing the reviewed `.pakku/...` inputs.
`luajit tools/packtools.lua stage-public-inputs` creates that witness from tracked files only:

- It maps every one of the 626 entries in `overrides.sha256` to its tracked source and errors if
  any entry has no source or any tracked override is missing from the checksum list.
- It verifies every SHA-256 digest before writing. Where Git stores a text override as LF but
  the reviewed digest is the CRLF form, it writes the reviewed CRLF bytes, so the staged witness
  is byte-identical to the reviewed inputs.
- It places the four embedded override JARs from `vendor/` and the license mirror files from
  `licenses/`.

Tracked source mapping:

| Witness path | Tracked source |
|---|---|
| `.pakku/overrides/...` | `overrides/...` (OpenLoader packs under `overrides/openloader/minea-*-fixes/` map to `.pakku/overrides/config/openloader/packs/minea-*-fixes/`) |
| `.pakku/client-overrides/...` | `side-overrides/client/...` |
| `.pakku/server-overrides/...` | `side-overrides/server/...` |
| `.pakku/overrides/defaultconfigs/...` | `defaultconfigs/...` |
| `.pakku/modrinth-overrides/...` | `modrinth-overrides/...` |
| `.pakku/overrides/mineaeronatics-licenses/...` | `licenses/...` |
| `.pakku/overrides/mods/*.jar` | `vendor/alternate-current/`, `vendor/mineaero-core/`, `vendor/magiclib/`, `vendor/tailcraft/` |

Embedded JAR provenance and notices live next to the JARs:
[`vendor/alternate-current/README.md`](vendor/alternate-current/README.md),
[`mineaero-core/README.md`](mineaero-core/README.md),
[`vendor/magiclib/README.md`](vendor/magiclib/README.md) (with the reproducible repack recipe
and corresponding-source offer in
[`licenses/MagicLib-CORRESPONDING-SOURCE.md`](licenses/MagicLib-CORRESPONDING-SOURCE.md)), and
[`vendor/tailcraft/README.md`](vendor/tailcraft/README.md). Pack notices and credits are in
[`licenses/OVERRIDE-NOTICES.md`](licenses/OVERRIDE-NOTICES.md) and
[`licenses/CREDITS-AND-TERMS.md`](licenses/CREDITS-AND-TERMS.md).

`pakku.json`, `pakku-lock.json` and `export-pins.json` come from `pakku/full-source/` and are
copied into the build scratch directory by `pakku/stage-private-inputs.sh`.

### Reproducibility

`luajit tools/packtools.lua project-exports` writes both MRPACKs deterministically (sorted entries, fixed ZIP
metadata) from the pinned inputs. With the same tracked files and the same Pakku 1.5.0 JAR, the
build produces byte-identical `client.mrpack` and `server.mrpack`:

```sh
sha256sum /tmp/mineaeronatics-pair/client.mrpack /tmp/mineaeronatics-pair/server.mrpack
```

Release builds record these hashes in `SHA256SUMS` next to the assets.

## Modrinth-channel projection (optional)

Add `--modrinth-target` to build the projected pair instead of the full pair:

```sh
bash tools/build-pakku.sh \
  /tmp/mineaeronatics-witness /path/to/pakku-1.5.0.jar /tmp/mineaeronatics-pair-modrinth \
  --modrinth-target
```

This omits the `modrinth_split` external pins listed in
`pakku/full-source/export-pins.json`, overlays `modrinth-overrides/`, and removes the
`modrinth_override_removals` base files (`config/thaumaturge-common.toml`) from that projected
pair only.

## Runnable server ZIP (boot tests only, not a release asset)

[`tools/packtools.lua`](tools/packtools.lua) builds a bootable dedicated-server ZIP from the
projected `server.mrpack` for local boot tests:

```sh
luajit tools/packtools.lua build-server-zip \
  --source /tmp/mineaeronatics-pair/server.mrpack \
  --output /tmp/mineaeronatics-server.zip \
  --java /path/to/java21/bin/java
```

It installs NeoForge with the official installer. It is not a publication artifact; releases
ship the server MRPACK plus [SERVER-INSTALL.md](SERVER-INSTALL.md). It starts nothing and
accepts no EULA.

## Checks and troubleshooting

- `luajit tools/packtools.lua check` runs the repository fence (Lua syntax checks, export pins
  and override checksums, pakku metadata inventory, Lua unit tests).
- `luajit tools/packtools.lua perf-gate --client-log CLIENT_LOG --server-log SERVER_LOG --output
  receipt.json` extracts a report-only performance receipt from captured logs (server `Done`
  and ModernFix timings, client ModernFix `Game took`, SwiftBoot `Skipped a patch of` /
  `Could not patch` warnings, mixin failures and log hygiene counters). It never starts a JVM.
  Pass `--fail-on-issues` or `--max-server-done-seconds` / `--max-client-game-seconds` only
  when a release owner sets an explicit gate.
- `stage-public-inputs: no tracked source for overrides.sha256 entries: ...` means a reviewed
  input was added or renamed without its tracked source (for embedded JARs, a file under
  `vendor/*/<jar name>`).
- `stage-public-inputs: tracked file ... does not match reviewed checksum` means a tracked
  override drifted from `pakku/full-source/overrides.sha256`. Update both together as reviewed
  inputs; never edit generated archives.
- `Output already exists: ...` — `build-pakku.sh` and the staging script only write into new
  paths; choose a fresh output path.
- `pakku.jar: FAILED` — the JAR is not the pinned Pakku 1.5.0 release asset (SHA-256
  `4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201`).

## License

Pack source and configuration are [LGPL-3.0-or-later](LICENSE). Third-party mods, copied data,
embedded JARs and license texts retain their own terms; see `licenses/` and the notices linked
above.
