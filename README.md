<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Mineaeronatics is a Minecraft 1.21.1 / NeoForge modpack built around Create, Create: Aeronautics
and an exploration and logistics layer (about 600 mods). Build airships, factories and supply
routes, then explore a world shaped by modded terrain and structures.

Mineaeronatics is a pre-release playtest preview. It is not published on CurseForge or Modrinth
yet, and pre-releases change between builds. Back up worlds you care about and expect mod and
config changes.

## Requirements

* **Minecraft 1.21.1 with NeoForge.** The release MRPACKs pin the exact NeoForge version in
  `dependencies`. The current release targets NeoForge 21.1.269.
* **Java 21 or Java 25.** Both are supported for client and dedicated server. SwiftBoot's
  bytecode-verification skip and metaspace tuning rely on Java 21 HotSpot internals; on Java 25
  those two accelerations are skipped and the rest of SwiftBoot works normally.
* **Client memory: 16 GB heap on a machine with at least 24 GB RAM.** Set `-Xms16G -Xmx16G` in
  the instance's JVM arguments. The validated 16 GB ZGC configuration is version-specific:
  * **Java 25:** `-Xms16G -Xmx16G -XX:+UseZGC -XX:+UseCompactObjectHeaders -XX:+AlwaysPreTouch -XX:+UseStringDeduplication`
  * **Java 21:** `-Xms16G -Xmx16G -XX:+UseZGC -XX:+ZGenerational -XX:+AlwaysPreTouch -XX:+UseStringDeduplication`

  Add `-XX:-UseBASE64Intrinsics` as well (next bullet). JVM arguments must be on one line per
  option in the launcher's JVM arguments field; the two lines above are shown separately for
  readability. On Java 25, ZGC is generational-only (do not add `-XX:+ZGenerational`; it is
  ignored with a warning) and `-XX:+UseCompactObjectHeaders` (JEP 519) shrinks object headers
  and lowers live heap use; it is not available on Java 21. On Java 21, ZGC is
  non-generational unless `-XX:+ZGenerational` is set (JEP 439). 14 GB stalls during EMI/TMRV
  recipe reload, and 8 GB is not viable for normal play. `-XX:+UseZGC` disables compressed oops
  and `-XX:+AlwaysPreTouch` touches the whole heap at launch, so the game process needs roughly
  18–20 GB of free RAM; do not try a 16 GB heap on a 16 GB total machine. If you prefer Java's
  default G1 collector, keep `-Xms16G -Xmx16G` without the ZGC flags (G1 keeps compressed oops
  and uses less physical memory, but its pauses are longer and that combination has not been
  validated for this pack); on Java 25 you can add `-XX:+UseCompactObjectHeaders` to G1 too.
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
  the overworld noise settings. No Lithosphere or other third-party terrain-noise data is copied
  into the pack.
* **Fresh Animations resource packs are optional and off by default.** The client pack installs
  Fresh Animations 1.11.3, Fresh Animations: Extensions 1.10.3 and Fresh Animations: Player
  Extension 1.1 as unmodified Modrinth references under `resourcepacks/`, with EMF 3.3.17 and
  ETF 7.2.11 included to run them. `options.txt` does not enable them; enable them in the
  in-game Resource Packs screen if wanted. Terms and credits are in
  [licenses/CREDITS-AND-TERMS.md](licenses/CREDITS-AND-TERMS.md).

## Playtest with the GitHub pre-release

The [latest pre-release](https://github.com/Hellfrosted/mineaeronatics/releases) ships
`mineaeronatics-<version>-client.mrpack`, `mineaeronatics-<version>-server.mrpack` and
`SHA256SUMS`.

1. Download all three, then verify them from the folder that contains the downloads:

   ```sh
   sha256sum -c SHA256SUMS
   ```

2. **Client:** import `mineaeronatics-<version>-client.mrpack` into a fresh instance in Prism
   Launcher (Add Instance → Import) or Modrinth App, set the instance to 16 GB heap, add the
   Java 25 or Java 21 ZGC argument line from the requirements above plus `-XX:-UseBASE64Intrinsics`
   to its JVM arguments before first launch, and verify `UseBASE64Intrinsics = false` and the
   ZGC/compact-header flags as above.
3. **Server:** server admins follow [SERVER-INSTALL.md](SERVER-INSTALL.md). It uses the official
   NeoForge installer and the release `mineaeronatics-<version>-server.mrpack` (saved as
   `server.mrpack`) as a hash-checked reference list, plus the pack's `overrides/`. No bundled
   server archive or ZIP is published.
4. **Report issues** at [GitHub Issues](https://github.com/Hellfrosted/mineaeronatics/issues) with
   the pre-release tag, `logs/latest.log` (and `crash-reports/` if present), and what you did.

## Repository and checks

Pack source and build inputs: `pakku/full-source/` (manifest, lock, export pins, override
checksums). Tracked configuration references: `overrides/`, `defaultconfigs/`,
`side-overrides/`, `modrinth-overrides/`. Bundled or patched mods and their sources:
`overrides/mods/`, `vendor/`, `mineaero-core/`. Licenses and notices: `licenses/`.

Checks need LuaJIT 2.1+ (with `libz.so.1` and `libcrypto` available for LuaJIT FFI) and
standard `find`, `realpath`, `curl` and `sha256sum` utilities:

```sh
luajit tools/packtools.lua validate-pack
luajit tools/packtools.lua check --self-test
luajit tools/packtools.lua check
```

* `tools/packtools.lua` is the consolidated LuaJIT tool (shared helpers live in `tools/packlib.lua`): `validate-pack` validates the tracked
  export pins and override checksums; `audit-pakku` reports drift from the pinned lock and
  external-pin policy (`--inventory` lists all pins offline); `build-server-zip` builds a bootable
  dedicated-server ZIP from a `server.mrpack` for local boot tests only (never a release asset);
  `perf-gate` extracts report-only performance receipts (boot timings, SwiftBoot patch warnings,
  mixin failures and log hygiene counters) from captured client/server logs; `stage-public-inputs`
  and `project-exports` stage and project the Pakku pair; `magiclib-repack` and
  `magiclib-source-bundle` reproduce the MagicLib repack and corresponding-source archive; and
  `check` runs the Lua syntax checks, pack validations and the Lua unit tests.
* `tools/build-pakku.sh` builds the `client.mrpack`/`server.mrpack` pair through `tools/packtools.lua`.

**Build the pack from a clean clone:** see [BUILDING.md](BUILDING.md). Stage the reviewed inputs
from tracked files (`luajit tools/packtools.lua stage-public-inputs NEW_WITNESS`), then run
`bash tools/build-pakku.sh NEW_WITNESS /path/to/pakku-1.5.0.jar NEW_OUTPUT`. Only the official
Pakku 1.5.0 JAR (SHA-256
`4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201`) has to be downloaded
separately; no private staging directory is needed.

## License and credits

Pack source and configuration are licensed under [LGPL-3.0-or-later](LICENSE). Third-party mods
and copied or adapted data retain their own licenses and terms. Credits are in
[licenses/CREDITS-AND-TERMS.md](licenses/CREDITS-AND-TERMS.md), per-file provenance and notices in
[licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md), and license texts in `licenses/`.
