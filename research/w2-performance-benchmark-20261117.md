# W2 performance benchmark — 2026-11-17

## Result

The strict A/B set completed on the agent machine with three fresh-world runs per treatment. The input trees are byte-identical except for the pinned C2ME JAR. All six servers reached `Done` and stopped cleanly. Raw logs, local Spark profiles, per-run metadata, saved worlds, input hashes, and executable comparison scripts are retained under [`run/w2-benchmark`](../run/w2-benchmark/).

**The fixed-window runs 09–14 alone did not establish world-generation throughput or a basis to change pack inclusion.** Post-generation TPS was 20 in both treatments and CPU use was similar. The fixed-window workload measured post-load ticks, not chunk-generation completion rate. Its 1-minute tick p95 was 3.5 ms versus 4.0 ms without it, a small difference that does not establish a meaningful server-capacity benefit. Median startup was slower with C2ME (12.638 s vs 11.465 s). A later direct completion workload and a command-driven Create contraption ticking probe are documented in the [W2 throughput follow-up](w2-throughput-followup-20261117.md); the synthetic throughput result is not a pack inclusion decision. This is not a pack-wide performance or compatibility approval.

## Exact inputs and machine

The authoritative strict inputs are [`strict-inputs/with-c2me`](../run/w2-benchmark/strict-inputs/with-c2me) and [`strict-inputs/without-c2me`](../run/w2-benchmark/strict-inputs/without-c2me), with the pre-run full-file SHA-256 list in [`strict-inputs/SHA256SUMS.txt`](../run/w2-benchmark/strict-inputs/SHA256SUMS.txt). A/B contain 366 and 365 files. A tree comparison found exactly one differing path: `mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar` (SHA-256 `a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd`). The C2ME config file is byte-identical and retained in both trees, inert in the control. Pre-run input verification passed for all 731 entries.

The suite uses Minecraft 1.21.1, NeoForge 21.1.266, C2ME 0.4.0-alpha.0.124, Spark 1.10.124, and the full server-side JAR set from the current experimental pack. Tectonic is 3.0.28. The Tectonic config hash is `a7443647c138621222c10d43ffd8a75a9415da63cdea40a4f020592acaa8409f`; its configured `elevation_boost=0.05` and `vertical_scale=1.125` were identical in all runs. All six saved `WorldGenSettings` have seed `2026111702` and hash `eca0d88cc6bc72de209fe4f992f7331a75b7940a87d2e1a047ddd11f0e5bf6cf`.

Machine/runtime details are in [`strict-inputs/benchmark-environment.txt`](../run/w2-benchmark/strict-inputs/benchmark-environment.txt): OpenJDK 21.0.13+9, 12th Gen Intel Core i9-12900HK, 10 CPUs exposed by a KVM VM, 23.47 GiB RAM, Debian 13, Linux 6.12.117. The identical JVM flags were `-Xms4G -Xmx6G -XX:+UseG1GC -XX:+ParallelRefProcEnabled`. EULA acceptance is present in the isolated input trees. The workstation was not used.

The corrected formal runs use independent physical copies (the run script uses `shutil.copy2`; a run copy and source input have link count 1). They set `TMPDIR` to a per-run directory under `run/w2-benchmark/tmp`. At initial inspection the project filesystem had 704 GiB available; `/tmp` was a constrained tmpfs and was not selected as the benchmark TMPDIR.

## Workload and evidence

The executable workload is [`run-workload.py`](../run/w2-benchmark/run-workload.py). Each repetition launches a fresh dedicated server and world, waits for `Done`, starts a 120-second local Spark profile, then issues `/forceload add -120 -120 120 120`. The command adds 256 chunk tickets covering chunk coordinates `[-8,-8]` through `[7,7]`. After 120 seconds the driver requests `spark tps`, sends `stop`, and preserves the profile and server logs. The fixed order was A/B/B/A/B/A (A = C2ME present; B = absent). No other Minecraft process ran during the formal runs.

All runs saved 1,764 overworld chunk records, including startup spawn generation, and Chunksmith produced its LOD store. The 1,764 count is saved records, not a claim that exactly those chunks came from the 256 added tickets. The measured one-minute TPS was 20 for every run. The measured tick durations below are min/median/95th percentile/max from Spark after the load window. Process CPU is Spark's one-minute process usage.

| Run | C2ME | Startup `Done` | TPS (1 min) | Tick duration (1 min, ms) | Process CPU (1 min) |
| --- | --- | ---: | ---: | --- | ---: |
| 09 | on | 14.579 s | 20.0 | 1.6 / 2.6 / 3.5 / 5.8 | 1% |
| 10 | off | 10.898 s | 20.0 | 1.8 / 2.9 / 4.0 / 16.9 | 1% |
| 11 | off | 11.465 s | 20.0 | 1.7 / 2.8 / 4.0 / 5.8 | 1% |
| 12 | on | 12.638 s | 20.0 | 1.7 / 2.6 / 3.5 / 10.4 | 1% |
| 13 | off | 15.031 s | 20.0 | 2.0 / 2.9 / 4.0 / 8.5 | 1% |
| 14 | on | 12.421 s | 20.0 | 1.6 / 2.6 / 3.5 / 5.3 | 1% |

Medians: startup 12.638 s with C2ME and 11.465 s without; tick median/p95 2.6/3.5 ms with C2ME and 2.9/4.0 ms without. The spread and workload limits do not support a capacity or throughput claim. Exact values, timestamps, profile paths and profile hashes are in [`strict-run-summary.csv`](../run/w2-benchmark/results/strict-run-summary.csv). Raw Spark files are saved in each run's `config/spark/*.sparkprofile`; raw logs and profile/world-data hashes are in [`strict-results-sha256.txt`](../run/w2-benchmark/results/strict-results-sha256.txt). The verification output and hashes for the exact driver/comparison scripts and input manifest are in [`strict-input-hash-verification.txt`](../run/w2-benchmark/results/strict-input-hash-verification.txt) and [`strict-tool-and-input-hashes.txt`](../run/w2-benchmark/results/strict-tool-and-input-hashes.txt).

Context7 resolved Spark documentation as `/lucko/spark` and was used for the current sampler and TPS command syntax. Spark's documented `--timeout` and `--save-to-file` options match the local profiles. The profiles were saved locally and not uploaded.

## Terrain check and its limit

Terrain was checked separately from log classification with [`compare-terrain.py`](../run/w2-benchmark/compare-terrain.py) and [`compare-blockstates.py`](../run/w2-benchmark/compare-blockstates.py). All compared worlds had the same seed, identical `WorldGenSettings`, identical Tectonic config, identical chunk coordinates, and matching chunk generation status. Biome section payloads matched. However, same-seed saved block-state output was not deterministic across repetitions:

- C2ME on run 09 vs off run 10: 550 of 1,764 chunk terrain payloads differed; 4,365 block-state section containers differed; palette-normalized comparison found 369,881 differing block positions; 196 chunks had differing heightmap arrays.
- C2ME off repeat run 10 vs run 11: 498 chunk payloads differed; 2,908 block-state section containers and 239,762 normalized block positions differed; 131 chunks had differing heightmap arrays.
- C2ME on repeat run 12 vs run 14: 563 chunk payloads differed; 4,463 block-state section containers and 373,610 normalized block positions differed; 198 chunks had differing heightmap arrays.

The same-treatment variance prevents attributing these differences to C2ME. The cause is unresolved. The custom Tectonic settings therefore have not passed a terrain-equivalence or visual terrain check; no relationship between the overlay warning and these block differences is claimed. The machine results do not establish terrain parity.

## Warning and upstream disposition

- **Tectonic `Unknown resource condition key: tectonic:config`:** the local error text matches [Tectonic issue #377](https://github.com/Apollounknowndev/tectonic/issues/377). The maintainer calls that matching overlay parse warning harmless. That report used Tectonic 3.0.2, Fabric and Minecraft 1.21.6; this pack pins 3.0.28 on NeoForge 1.21.1, so the local version is not identical. The message is informational per the maintainer disposition; the separate terrain result above remains open.
- **C2ME `uncapvd` dedicated-server messages:** the pinned parent JAR contains `c2me-neoforge-client-uncapvd...0.4.0-alpha.0.124.jar`; its own `META-INF/neoforge.mods.toml` has `clientSideOnly=true` and dependencies restricted to `CLIENT` (nested JAR SHA-256 `bae2e5845c9641243f85054569efe5c86bb67eb20cc09a095f19dacbe657842e`). The local server logs missing client mixin targets and an invalid-dist client class attempt. Exact log searches in the official [C2ME NeoForge issue tracker](https://github.com/RelativityMC/C2ME-neoforge/issues) did not find a matching maintainer disposition for this pinned version. Each C2ME run reaches `Done`; that is startup evidence only. The warnings are not called harmless, and client behavior remains untested here.
- **C2ME `getBuryContribution` static-binding warning:** pinned JAR startup logs that the mixin visibility is upgraded. Exact-text issue searches found no matching maintainer discussion in the C2ME issue tracker. It is a local warning with successful startup, not a functional verification.
- **ModernFix/Lithium conflicts:** local logs show Lithium skipping ModernFix's `getTemperature` and `removeIf` overwrites. [Lithium issue #698](https://github.com/CaffeineMC/lithium/issues/698) contains the same `removeIf` warning; the maintainer says a warning-only/no-crash case can be ignored, and the issue was closed as will-not-fix. That report used Lithium 0.15.1 and ModernFix 5.25.1; local pins are 0.15.4 and 5.27.27. It is adjacent, not exact-version confirmation. `getTemperature` is a separate warning without that issue's disposition. All strict runs start; no behavior test was made for either overwrite.
- **Spark Java-agent warning:** Spark's [Java 21 warning documentation](https://spark.lucko.me/docs/misc/Java-agent-warning) says the dynamic-agent warning is expected and Spark falls back if instrumentation is unavailable. Profiles were saved, so it did not prevent this measurement.
- **Spark `health show`:** the driver attempted this once per run; pinned Spark rejected the subcommand (`Expected flag at position 0 but got 'show'`). It is an invalid command invocation, not a game failure. `spark tps` and the timed profiler succeeded. No health-report field is claimed.
- Mod version-check HTTP timeouts appeared in server logs while external update endpoints were unavailable. They did not prevent readiness; they are not used as benchmark measurements.

Spark command references were obtained through Context7 (`/lucko/spark`) and the official [command module documentation](https://github.com/lucko/spark/blob/master/_autodocs/api-reference/08-command-modules.md).

## Limitations and retained exploratory runs

This was a headless dedicated-server fixed-window chunk-load test. It did not measure time-to-completion throughput. The later follow-up demonstrates command-driven Create contraption ticking with Create's bundled structures, while noting that no Create A/B performance comparison was made. Aeronautics vehicle, Automated Logistics route, and joined-player chunk-loading performance were not tested. No multiplayer capacity, performance under 10–15 players, terrain visual review, or client/GPU result is claimed.

Runs 01–08 are retained for audit but excluded from the recommendation. The first six exploratory runs used hardlinks and server-written metadata changed source inputs; one later analysis may have overlapped an exploratory profile. Runs 07–08 were independent copies but followed those exploratory mutations. The formal runs 09–14 use the restored, physically isolated snapshots and are the sole basis for the result above.

The initial W3 probe was observed in `run/w3-current-server-probe` (PIDs 982632 and 985222); formal work began only after it stopped. No benchmark process ran on the user's workstation. No commit was made by this benchmark work.
