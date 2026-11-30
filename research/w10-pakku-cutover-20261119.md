# W10 Pakku cutover — 2026-11-19–20

Historical cutover: local `1cc59e5` and private `2b113ecfc712909ae5b4f376cc897615b0e6be49`. [Current build](../docs/building.md)

| Archive | Pakku SHA-256 |
| --- | --- |
| Client MRPACK | `05e97233172288b888dd90d476c641d8755d1002ce207ccaa988f5efbb02cb0d` |
| Server MRPACK | `379b0549c912690fd047c88fddcc0af6994ddb2b5fd411f5f59489261b685fe7` |
| Runnable server ZIP | `2e783e2f53ccd97657c90c3575b8c4c5d3447fc30560545794e9d78894e9bd1d` |

- Two builds matched frozen references across all manifest entries/overrides; projected server ZIP matched byte-for-byte without native ServerPack. Pakku 1.5.0, Python 3.13.5, Java 25.0.5.1 for Pakku and 21.0.13.1 for the ZIP.
- Exact client joined the fresh loopback server, rendered terrain/HUD and stayed listed at 94 s. Server saved all dimensions and exited 0. Reproduced 43 Geology recipe parse errors across 17 Geology/TFMG IDs; no progression or capacity proof.
- Owner-approved fresh Prism 11.1.1 install used five-minute signed private GET (unsigned 403). Cached archive hash and all 178 installed files (139 refs, 39 overrides) matched. Profile/bucket removed and processes stopped. No update or save-preserving rollback run; W5 unchanged.
- Local `36dc5863e5c328678cd26b3adae277a1d6f6e4b2` reproduced all three hashes. Hosted CI passed at [cutover](https://github.com/Hellfrosted/mineaeronatics/actions/runs/44634683198) and [then-private main](https://github.com/Hellfrosted/mineaeronatics/actions/runs/44664142499) (`94f7acbe74c2581a739ce91076485dcff0982522`), with Ruff, inventory and 84 then-current tests. November 20 reconciliation found no build-input or tool diff among these revisions and `fabdb63`; no new runtime or delivery check.

Local receipts: `run/w10-migration.B7Sy5V/{parity.log,runtime/,prism-local/,active-main.tq3lUt/verification.log}` and `run/followup-20261120.zxcUz3/reconcile.log`.
