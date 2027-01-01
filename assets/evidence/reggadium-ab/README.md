# Reggadium present vs absent — stable-world client A/B

Measured on a pre-built Create rig world (restored fresh before each arm), matched online account,
Java 21.0.13.1, 16 GB heap, `-XX:+UseZGC -XX:+AlwaysPreTouch -XX:+UseStringDeduplication -XX:-UseBASE64Intrinsics`,
1920x1080, shaders off, identical options/JVM args; only `reggadium-neoforge-1.21.1-1.3-beta.jar` differed.
Both arms joined, settled (no "Waiting for chunk"/`Can't keep up` during the 60 s measurement window), and exited rc=0.

| Metric (F3, 3 captures over 60 s) | Present | Absent | Delta |
|---|---|---|---|
| FPS captures | 84 / 83 / 84 | 74 / 72 / 67 | +12.7 avg (+17.8%) |
| p50 | 110 / 112 / 109 | 96 / 89 / 91 | +19.9% |
| p98 | ~36 | ~36 | unchanged |
| p99.5 | ~31 | ~31 | unchanged |

60 s JFR each: ExecutionSample 4229 vs 4506 (~6% fewer with Reggadium), Reggadium frames in 59
samples vs 0; Render-thread user CPU 6.81% vs 6.84%; ZGC pauses 0.177 ms vs 0.175 ms total;
allocation samples 17,318 vs 17,221. No errors/warnings; 723 mods present vs 722 absent.

Caveats: one sequential window per arm (present then absent; absent had warm caches), GPU%
telemetry asymmetry unexplained, minor client chunk/render differences; repeat A/B/B/A if the
decision is high-stakes. Net: present wins on average/median FPS, neutral on 1% lows -> keep/restore
the Reggadium external pin. Sanitized F3 screenshots, summary and JFR text are kept in the benchmark archive.


## Counterbalanced A/B/B/A repeat (2026-12-31/2026-01-01)

Same pre-built world/coords/JVM/options; order **A1 present → B1 absent → B2 absent → A2 present**; 3 F3 captures + 60 s JFR per arm; both arms settled and exited rc=0.

| Arm | FPS mean | p50 mean | p98 mean | p99.5 mean |
|---|---:|---:|---:|---:|
| A1 present | 81.33 | 108.3 | — | — |
| B1 absent | 74.67 | 92.3 | — | — |
| B2 absent | 73.00 | 86.7 | — | — |
| A2 present | 71.00 | 94.7 | — | — |
| **Present mean (A1,A2)** | **76.17** | **101.50** | **36.33** | **32.33** |
| **Absent mean (B1,B2)** | **73.83** | **88.33** | **34.33** | **27.00** |

- **Average FPS: NOT confirmed** (+3.2%, +2.33 FPS); position means fall monotonically A1 81.33 → B1 74.67 → B2 73.00 → A2 71.00, so the earlier +17.8% was an order/warm-up artifact. Pairwise: +8.9%, +11.4%, −4.9%, −2.7%.
- **Median FPS (p50): confirmed in direction, smaller** (+14.9%, +13.17); all four pairwise comparisons positive (+17.0%, +21.5%, +8.5%, +12.7%); order drift ≤7.7%.
- **1% lows:** p98 +5.8%; p99.5 +19.8% driven by absent-arm outliers (ranges overlap) — treat as mildly positive/neutral.
- **JFR:** ExecutionSamples 4290.5 vs 4592.5 (−6.6%); render-thread user CPU 6.64% vs 6.93%; server 3.12% vs 3.19%; GC sub-ms; Reggadium frames in 25 (A1) / 31 (A2) stacks vs 0 in both B arms.
- **Allocation rate:** 440.8 vs 543.3 MB/s (−18.9%, lower with Reggadium in all four pairwise comparisons).
- GPU% telemetry remained asymmetric (59.75 vs 35.0) and is unexplained; chunks W 961,716 (A) vs 961,705/961,693 (B); rendered entities 0 (A) vs 3 (B).

**Conclusion:** keep Reggadium present. The claim to use is consistent ~+15% **median** FPS and ~−19% allocation rate with no errors, mildly better/neutral frame-time tail; do **not** claim +17.8% average FPS (order/warm-up artifact).