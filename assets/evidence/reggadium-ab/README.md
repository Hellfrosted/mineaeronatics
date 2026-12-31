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
