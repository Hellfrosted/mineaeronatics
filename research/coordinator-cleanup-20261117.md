# Scratch evidence relocation — 2026-11-17

Local agent-machine record, not a test procedure. Verified no live process references before removing the rejected Envelope scratch directory; regular files (333 MiB) verified by SHA-256 in `run/tmp-preserved-envelope-20261117`. Disposable FIFO omitted.

Moved these `/tmp` directories into `run/tmp-preserved-20261117/` after verifying regular-file SHA-256; compatibility symlinks retained:

- `minea-client-current`, `mineaeronatics-runtime-clean2`, `minea-fullserver-20261116`, `minea-fullserver-ironcompat-20261116`, `minea-joc-test`, `minea-joc-gameplay`
- `minea-compat-delivery`, `minea-compat-relocated`, `minea-mrpack-test-server`, `minea-thaum-addon-test`, `minea-thaum-coretest`, `minea-core-server-repro`, `gate-server`, `final-server`, `coord-server`
