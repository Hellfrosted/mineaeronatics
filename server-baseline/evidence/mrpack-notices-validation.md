# Notice-bearing server archive installation

On 2026-11-16, a fresh isolated install with mrpack-install v0.23.0 and Java 21 of `/tmp/minea-notice-build/server.mrpack` (SHA-256 `7b638c46b092a47e7eb5aa3a518a723ed9a04c75175def60793276fac27183ba`) completed successfully. An independent check verified all 25 mod file sizes and SHA-512 hashes and all eight override contents against the archive, including the five license and notice files. The [install log](mrpack-notices-install.log) records the run.

Compared with the earlier [boot-tested archive](mrpack-server-validation.md), every previous archive entry including its manifest was byte-identical, and the only additions were the five `mineaeronatics-licenses/` overrides. A second boot was not performed, so the earlier boot evidence applies to the unchanged game payload; it is not direct boot evidence for these added files. See that earlier report for limitations and known errors.
