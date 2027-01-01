# Sable `sub_level_storage_pruning` — stable-world server F→T→T→F test

Method: pre.10 dedicated server, same stable prebuilt 22-dimension pen world restored fresh per
arm (Java 21 8G, view 12 / sim 8, no client), Sable `sub_level_substeps_per_tick=1` fixed both
arms, only `sub_level_storage_pruning` toggled. Each arm: boot, 30s idle spark profile, scripted
196 pigs + 30s loaded spark profile, then `/sable storage prune_holding_chunks` + `save-all
flush` + clean `stop` rc=0 to exercise `pruneCache()`. Order F1 → T1 → T2 → F2.

| Metric | false (F1/F2) | true (T1/T2) |
|---|---|---|
| Boot→Done s | 177.6 / 180.8 | 178.8 / 181.9 |
| Idle tick med/p95 ms | 11.7/24.1; 12.6/20.4 | 11.6/18.6; 12.6/21.4 |
| 196-pig tick med/p95 ms | 9.2/13.2; 8.9/12.0 | 9.1/13.3; 9.0/12.3 |
| Server active ms idle/pigs | 13684/6112; 15136/5312 | 12420/6460; 14656/5928 |
| `world/sublevels` after stop | 4 × 4,096 B empty `.slvlr` (16,384 B) | 0 files / 0 B |
| World dir bytes after | 9,151,058 / 9,167,410 | 9,114,143 / 9,097,775 |

Pruning triggers and deletes empty `.slvlr` region files at flush/stop when loaded in cache;
no measurable tick/GC/IO difference (16 KiB reclaimed, prune never runs on tick path). The rig had
only 4 files, so the 128-entry cache-eviction path was not exercised. Owner chose to keep pruning
enabled for storage hygiene (2027-01-01).
