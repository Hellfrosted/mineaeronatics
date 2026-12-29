<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Mineaeronatics is a Minecraft 1.21.1 / NeoForge modpack built around Create, Create: Aeronautics
and an exploration and logistics layer (roughly 580 mods). Build airships, factories and supply
routes, then explore a world shaped by modded terrain and structures.

**Pre-release / playtest status.** This repository and its GitHub pre-release builds are a
playtest preview. Mineaeronatics is not published on CurseForge or Modrinth yet, and pre-releases
change between builds — back up worlds you care about and expect mod/config changes.

## Requirements

* **Minecraft 1.21.1 with NeoForge.** The release `client.mrpack` and `server.mrpack` pin the
  exact NeoForge version in `dependencies`.
* **Java 21 or Java 25.** Both are supported for client and dedicated server.
* **Client heap: 16 GB.** Set `-Xms16G -Xmx16G` in the instance's JVM arguments; 14 GB stalls
  during EMI/TMRV recipe reload.
* **CVE-2026-114938 mitigation:** add `-XX:-UseBASE64Intrinsics` to the client instance's JVM
  arguments before the first launch (Java 21 and Java 25 OpenJDK HotSpot), or use a vendor-fixed
  Java build. Verify it took effect and check again after any Java upgrade:

  ```sh
  <java> -XX:-UseBASE64Intrinsics -XX:+PrintFlagsFinal -version | grep UseBASE64Intrinsics
  ```

  The output must contain `UseBASE64Intrinsics = false`. Keeping the flag on a vendor-fixed build
  is harmless. The server setting is covered in [SERVER-INSTALL.md](SERVER-INSTALL.md).
* **Shaders are optional and off by default** (no `shaderPack` selected). Complementary
  Reimagined r5.10.1 (Complementary Development / EminGT) is referenced unmodified through
  Modrinth's existing system only, under the
  [Complementary License Agreement 1.8](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt);
  the pack author acknowledges responsibility for problems, and the pack does not upload or
  rehost the shader ZIP.
* **World generation:** [Blooming Biosphere](https://modrinth.com/datapack/blooming-biosphere)
  1.1.6 (CC-BY-NC-SA-4.0, by limesplatus) ships unmodified as an OpenLoader datapack and shapes
  the overworld noise settings; no Lithosphere or other third-party terrain-noise data is copied
  into the pack.

## Playtest with the GitHub pre-release

1. Download `client.mrpack`, `server.mrpack` and `SHA256SUMS` from the
   [latest pre-release](https://github.com/Hellfrosted/mineaeronatics/releases), then verify the
   downloads from the folder that contains them:

   ```sh
   sha256sum -c SHA256SUMS
   ```

2. **Client:** import `client.mrpack` into a fresh instance in Prism Launcher (Add Instance →
   Import) or Modrinth App, set the instance to 16 GB heap, add `-XX:-UseBASE64Intrinsics` to its
   JVM arguments before first launch, and verify `UseBASE64Intrinsics = false` as above.
3. **Server:** server admins follow [SERVER-INSTALL.md](SERVER-INSTALL.md) — official NeoForge
   installer, the release `server.mrpack` as a hash-checked reference list, and the pack's
   `overrides/`. No bundled server archive or ZIP is published.
4. **Report issues** at [GitHub Issues](https://github.com/Hellfrosted/mineaeronatics/issues) with
   the pre-release tag, `logs/latest.log` (and `crash-reports/` if present), and what you did.
   Playtest feedback is the point of this pre-release.

## Repository and checks

Pack source and build inputs: `pakku/full-source/` (manifest, lock, export pins, override
checksums) · tracked configuration references: `overrides/`, `defaultconfigs/`, `side-overrides/`,
`modrinth-overrides/` · bundled or patched mods and their sources: `overrides/mods/`, `vendor/`,
`mineaero-core/` · licenses and notices: `licenses/`.

Checks (Python 3.11+, Ruff 0.17.5 installed for the interpreter):

```sh
python3 tools/validate-pack.py
python3 tools/check.py --self-test
python3 tools/check.py
```

`tools/validate-pack.py` validates the tracked export pins and override checksums,
`tools/audit-pakku.py` reports drift from the pinned lock and external-pin policy
(`--inventory` lists all pins offline; `tools/audit-versions.py` is its version-selection
library), and `tools/check.py` runs Ruff, both validations and the unit tests.
`tools/build-server-zip.py` builds a bootable dedicated-server ZIP from a `server.mrpack` for
local boot tests only (never a release asset), and `tools/build-pakku.sh` builds the
`client.mrpack`/`server.mrpack` pair.

**Build the pack from a clean clone:** [BUILDING.md](BUILDING.md) — stage the reviewed inputs
from tracked files (`python3 pakku/stage-public-inputs.py NEW_WITNESS`), then run
`bash tools/build-pakku.sh NEW_WITNESS /path/to/pakku-1.5.0.jar NEW_OUTPUT`. Only the official
Pakku 1.5.0 JAR
(SHA-256 `4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201`) must be downloaded
separately; no private staging directory is needed.

## License and credits

Pack source and configuration are licensed under [LGPL-3.0-or-later](LICENSE). Third-party mods
and copied or adapted data retain their own licenses and terms: credits are in
[licenses/CREDITS-AND-TERMS.md](licenses/CREDITS-AND-TERMS.md), per-file provenance and notices in
[licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md), and license texts in `licenses/`.
