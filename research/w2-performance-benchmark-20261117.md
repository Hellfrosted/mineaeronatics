# W2 — Fixed-window C2ME benchmark (2026-11-17)

**No pack-inclusion decision.** Six fresh dedicated runs (09–14, A/B/B/A/B/A) reached `Done`, generated terrain, and stopped cleanly. The 120-second window measured **post-load ticks**, not generation speed. [Direct completion test](w2-throughput-followup-20261117.md)

The verified 366/365-file input trees differed only by C2ME `0.4.0-alpha.0.124` (JAR SHA-256 `a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd`). Earlier runs 01–08 are excluded: hardlinks allowed metadata changes before the source was restored. Minecraft 1.21.1, NeoForge 21.1.266, Spark 1.10.124, Java 21.0.13+9, i9-12900HK (10 vCPUs), 23.47 GiB, `-Xms4G -Xmx6G -XX:+UseG1GC -XX:+ParallelRefProcEnabled`. Seed `2026111702`; Tectonic 3.0.28, `elevation_boost=0.05`, `vertical_scale=1.125`.

After boot: local Spark profile, `/forceload add -120 -120 120 120` (256 tickets), wait 120 s, `spark tps`, stop. All saved 1,764 Overworld chunk records including spawn. C2ME on/off: 20 TPS and 1% process CPU both; median startup 12.638/11.465 s, tick median/p95 2.6/3.5 vs 2.9/4.0 ms. `spark health show` was rejected; no health-report data.

## Terrain comparison

Seed, WorldGenSettings, config, coordinates, chunk status and biome payloads matched. Same-treatment differences prevent attribution to C2ME:

| Comparison | Different chunks / 1,764 | Normalized block differences | Different heightmaps |
| --- | ---: | ---: | ---: |
| 09 on vs 10 off | 550 | 369,881 | 196 |
| 10 off vs 11 off | 498 | 239,762 | 131 |
| 12 on vs 14 on | 563 | 373,610 | 198 |

This is not a visual terrain check, vehicle/load test or laptop measurement. [Startup warning dispositions](fabric-overlay-comparison.md) · [Spark's expected Java-agent warning](https://spark.lucko.me/docs/misc/Java-agent-warning)

Local evidence under `run/w2-benchmark/`: `strict-inputs/SHA256SUMS.txt`, `strict-inputs/benchmark-environment.txt`, `run-workload.py`, `compare-{terrain,blockstates}.py`, `results/strict-run-summary.csv` and `results/strict-results-sha256.txt`.
