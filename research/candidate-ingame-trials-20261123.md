# Candidate in-game trials — 2026-11-23

Of 88 [ADD rows](candidate-reconsideration-ledger-2026-11-22.csv), 65 had an exact downloadable JAR with SHA-512 verified or captured; 23 still need artifact capture. One candidate per copy of `run/rebuild-singleplayer-sides-20261123/server.zip` and a W10-derived client. The 147/113 client/server JARs later matched the pack projections by hash, not necessarily config. The older `run/current-verified-server` run lacked pins such as Copycats and was discarded.

| Gate | Evidence |
| --- | --- |
| Dedicated loopback | 40 reached `Done`, saved and exited 0. 12 did not reach `Done` (11 still exited 0); 13 were classified client-only. Passing runs echoed but rejected `forge tps`; no TPS measurements. Use numeric `spark tps` output. |
| Client under Xvfb | 41/62 announced attempts persisted startup records, none proved a join. Row 4 screenshot showed a GA2/C2ME warning, not a verified dismissal; the click helper leaked X11 connections and hit `Maximum number of clients reached`. This is a harness failure, not 41 incompatibilities. |

Dedicated non-boots: rows 4, 52, 100, 138, 166, 245, 252, 372, 404, 408, 416, 637. Row 4 later booted in alternate join-server staging. Check sides and dependencies before drawing candidate-specific conclusions. For another batch, prove the control and world rendering on a fresh X server first.

No manifest or disposition changed. Startup is not [behavior acceptance](candidate-reconsideration-2026-11-22.md#staged-implementation-proposal). Evidence: `runs/candidate-trials-20261123/` (per-row JSON in `results/` and `results-client/`, logs and screenshots).
