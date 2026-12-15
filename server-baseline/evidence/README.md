# Server baseline evidence notes (consolidated 2026-12-15)

Consolidated dated evidence; each section preserves its original source path and heading anchors. Applies only to the inputs and conditions named in that section.


<!-- consolidated from server-baseline/evidence/mrpack-notices-validation.md -->

<a id="notice-bearing-server-archive-installation"></a>
## Notice-bearing server archive installation

On 2026-11-16, a fresh isolated install with mrpack-install v0.23.0 and Java 21 of `/tmp/minea-notice-build/server.mrpack` (SHA-256 `7b638c46b092a47e7eb5aa3a518a723ed9a04c75175def60793276fac27183ba`) completed successfully. An independent check verified all 25 mod file sizes and SHA-512 hashes and all eight override contents against the archive, including the five license and notice files. The [install log](mrpack-notices-install.log) records the run.

Compared with the earlier [boot-tested archive](README.md), every previous archive entry including its manifest was byte-identical, and the only additions were the five `mineaeronatics-licenses/` overrides. A second boot was not performed, so the earlier boot evidence applies to the unchanged game payload; it is not direct boot evidence for these added files. See that earlier report for limitations and known errors.


<!-- consolidated from server-baseline/evidence/mrpack-server-validation.md -->

<a id="dedicated-server-archive-validation"></a>
## Dedicated server archive validation

On 2026-11-16, the then-current snapshot was built and verified. The generated `server.mrpack` SHA-256 was `bb759c47b48b74064782c1cc9b95c7b990988facdd427d3b5ab6e439dd1ce670`; it contained 25 mod references and three shared config overrides. The client archive contained 32 references. The live pack may have changed since this snapshot.

Downloaded [mrpack-install v0.23.0](https://github.com/nothub/mrpack-install/releases/tag/v0.23.0), verified the Linux amd64 release archive SHA-256 against the GitHub release API (`a254184c0a9e6965dd3766caf0ea4f74c011f7ce77c04120c25623069cf72b85`), and ran it against the server archive in an empty temporary directory using Java 21. The [installation log](mrpack-server-install.log) records downloads and NeoForge 21.1.266 installation. An independent script compared all 25 installed mod sizes and SHA-512 hashes and each of the three installed overrides with the archive; all matched. This verifies this install, not future downloads or updates.

Using the earlier explicit user acceptance of the Minecraft EULA for testing documented in [the baseline](../README.md), the isolated test server bound to `127.0.0.1`, created a fresh world, reached `Done (20.246s)`, then received `stop`, saved all dimensions and exited zero; see the [boot log](mrpack-server-boot.log). It ran with view and simulation distances five and one maximum player. No client joined; gameplay, client/server synchronization, restart and performance were not tested. The 24 previously documented Create: Connected loot-table and Aether Basic Ores recipe errors appeared, along with ModernFix/Lithium overwrite warnings; success of the boot does not resolve them. The test did not include the separately retained compatibility-trial datapack.


<!-- consolidated from server-baseline/evidence/server-zip-validation.md -->

<a id="first-bootable-server-zip-2026-11-17"></a>
## First bootable server ZIP — 2026-11-17

NeoForge 21.1.266 / Java 21, fresh extraction and operator EULA acceptance. Historical [boot log](server-zip-boot.log): `Done (16.546s)`, zero clients. For current commands use the [build guide](../../AGENTS.md).

| Artifact | Contents | SHA-256 |
| --- | --- | --- |
| Server MRPACK | 92 refs, 30 overrides | `3be2d489997aa656b4e6fdeda2235e0c7c4149a9828caa4c1d30d43d3e904842` |
| Server ZIP | 92 mods, 230 entries, 477.9 MB | `0219f68298662d3367dd87375cad280cc27ef02f8fc5764fd7759af46df1cca3` |

The client pack had 114 refs and 30 overrides. The ZIP includes the installed loader/classpath; dropping `libraries/` broke the first build. This historical installer output was not byte-stable across runs.

The loader read both partial [default configs](../../defaultconfigs/README.md) and generated values 1024 (Create) and 40000 (Deep Seas). Towed stayed at the mod default of two ropes per mob. Cross-side and missing optional mixin messages matched earlier runs; see the [known issues](../../AGENTS.md#known-issues) for Tectonic. No movement, join or load test.
