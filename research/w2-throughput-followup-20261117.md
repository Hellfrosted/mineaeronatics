# W2 — C2ME throughput and Create probe (2026-11-17)

The [fixed-window A/B](w2-performance-benchmark-20261117.md) measured post-load ticks. This follow-up measures a synthetic fresh region, not player exploration, a pack-wide speedup or a reason to change pins.

## Fresh-region completion

Same hashed strict inputs (731 entries verified before/after); only C2ME differs. Independent copies, seed `2026111702`, empty world each run. Forceload chunk X/Z 128–143, poll all center blocks once per second with `/execute if loaded`, time command flush to `W2_COMPLETE count=256`. Audit requires 256/256 saved `minecraft:full` chunks, sentinel, clean exit and one local Spark profile.

| Treatment | Runs and elapsed seconds | Median | Chunks/s |
| --- | --- | ---: | ---: |
| C2ME on | 33: 9.544; 36: 9.300; 37: 8.789 | 9.300 s | 27.53 |
| C2ME off | 34: 14.559; 35: 14.058; 38: 13.558 | 14.058 s | 18.21 |

About 1.51× for this workload; timing includes scheduling and up to one second of poll granularity. The primary wrapper sampled the wrong PID, invalidating all six CPU readings. Corrected ABBA runs 39–42 measured mean Java CPU 91.325 vs 102.940 s (two noisy samples per side). Same-treatment same-seed block payloads differed in 96/256 and 75/256 chunks with C2ME, 34/256 and 36/256 without it. No terrain parity or causal attribution.

## Create ticking

Create 6.0.10 bundles `create:gametest/contraptions/controls` and `…/roller_filling`; pinned NeoForge gates GameTest in production, so `/test run` and `/test runall` did not run tests. The C2ME-on probe placed the templates, powered the control via `/setblock` and read the bearing at `(20,67,20)`: `Angle: 0.0f, Running: 0b` → `Angle: -89.99999f, Running: 1b` after six seconds. That proves command-driven Create ticking. A Spark `currentJob` null NPE prevented saving the probe profile. No Create A/B or Aeronautics comparison.

AeroBlender's exact nested JAR (SHA-256 `85739c5737ae2d3a289022aaa2834c4889838a3e6c53125a5334535c12ae7588`) has a double-slash update URL returning 404 HTML. NeoForge caught the JSON parse failure in its version checker; [FML #275](https://github.com/neoforged/FancyModLoader/issues/275) was closed not planned, without an exact maintainer disposition. Separate from chunk throughput.

Local evidence under `run/w2-benchmark/`: `run-throughput-primary-v1.py` (primary), `run-throughput.py` (corrected), `audit-throughput.py`, `run-create-template-probe.py`; `throughput-results/` contains `throughput-tool-and-input-hashes.txt`, `throughput-summary.csv`, `completion-audit.json`, `same-treatment-terrain-audit.json` and the Create probe logs.
