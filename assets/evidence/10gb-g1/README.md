# 10 GB singleplayer G1 recipe, low-content trims, and flags A/B/B/A

## Low-content memory trims (PR)

Removed 9 jars: AzureLib, DarkDoppelganger, standalone Accessories, OR-Lib,
The Ancient Trinkets Index, TrafficCraft, Display Delight, SRTG (external pin) and MoreTraffic.
Final refs: **594 client / 547 server** (from 603 / 556).

Dependency fixes required for boot:
- **oωo-lib kept** (38.6 MB direct cache): Aether 1.5.10 embeds Accessories 1.1.0-beta.48
  (Jar-in-Jar), which hard-requires `owo [0.12.15.0+1.21,)`. Standalone Accessories can be
  removed because Aether supplies the `accessories` mod id; OWO cannot while Aether remains.
- **MoreTraffic removed** because it hard-requires `trafficcraft`. Its copied recipe data
  (`data/moretraffic/recipe/light.json`, pack.mcmeta overlay entry, LGPL-2.1 credit/license)
  was removed with it.
- No other mod requires the removed ids (outer + Jar-in-Jar dependency scan).

Estimated trimmed memory: ~172 MB content/model share + mod-class shallow (AzureLib 29 MB,
OWO kept, TrafficCraft 51 MB, SRTG 35 MB, Design n' Decor/others untouched). Observed on
reduced pack: post-GC live heap **5.71–5.77 GiB / 10 GiB** (vs 6.12 GiB before trims).

## 10 GB singleplayer playability (Java 21 G1, reduced pack)

Recipe: `-Xms10G -Xmx10G -XX:+UseG1GC -XX:+UseStringDeduplication -XX:-UseBASE64Intrinsics`
(Java 21.0.13.1 Temurin, 1920x1080, shaders off, matched MSA online, stable w90 world,
tp 100.5 150 93.5, 120 s play window).

| Arm (ABBA) | Menu s | click→join s | join→EMI s | FPS | p50/p98/p99.5 | F3 Mem% | Live heap post-GC | RSS/Private/PeakWS GiB | Play-window stalls |
|---|---:|---:|---:|---|---|---:|---:|---|---:|
| A1 Aikar flags | 68.3 | 194.3 | 61.8 | 88.7 | 115.7/42.7/25.0 | 74.0 | 6028 MiB (58.9%) | 14.42/17.64/14.49 | 0 |
| B1 simple G1 | 60.2 | 197.2 | 66.3 | 89.3 | 115.7/39.0/20.7 | 78.3 | 5846 MiB (57.1%) | 14.02/17.79/14.50 | 0 |
| B2 simple G1 | 60.3 | 196.1 | 64.6 | 81.7 | 110.0/34.0/21.0 | 82.3 | 5912 MiB (57.7%) | 14.53/17.81/14.59 | 0 |
| A2 Aikar flags | 59.0 | 194.4 | 63.9 | 84.7 | 116.7/36.0/19.7 | 61.7 | 5992 MiB (58.5%) | 13.84/17.62/14.43 | 0 |

A = flags.sh Aikar G1 10GB + CVE flag (`-Xms10240M -Xmx10240M --add-modules=jdk.incubator.vector
-XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 -XX:+UnlockExperimentalVMOptions
-XX:+DisableExplicitGC -XX:+AlwaysPreTouch -XX:G1HeapWastePercent=5 -XX:G1MixedGCCountTarget=4
-XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90
-XX:G1RSetUpdatingPauseTimePercent=5 -XX:SurvivorRatio=32 -XX:+PerfDisableSharedMem
-XX:MaxTenuringThreshold=1 -Dusing.aikars.flags=https://mcflags.emc.gs -Daikars.new.flags=true
-XX:G1NewSizePercent=30 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=8M
-XX:G1ReservePercent=20 -XX:-UseBASE64Intrinsics`).
B = simple G1 recipe above.

A mean vs B mean: FPS 86.7 vs 85.5 (+1.2), p50 116.2 vs 112.8, p98 39.3 vs 36.5,
p99.5 22.3 vs 20.8 (all within order drift), live heap 6010 vs 5879 MiB (+131 MiB),
startup 63.6 vs 60.3 s menu / 194.4 vs 196.6 s join / 62.8 vs 65.4 s EMI, RSS 14.13 vs 14.27,
Private 17.63 vs 17.80. No material gain from Aikar flags; server-oriented side effects:
`DisableExplicitGC` makes `jcmd GC.run` a no-op (live heap measured via `GC.class_histogram`
forced full GC), `AlwaysPreTouch` touches the full 10 GB at launch, `PerfDisableSharedMem`
disables perf counters (jcmd by pid still worked). **Document simple G1 10 GB**, not Aikar flags.
`flags.sh` output verified at https://flags.sh/ (Aikar's Flags, 10 GB <12 GB uses standard tier
with G1HeapRegionSize=8M/G1NewSizePercent=30/G1MaxNewSizePercent=40/G1ReservePercent=20).

All 4 arms exited rc=0, no OOM/FATAL/crash; all >1s stalls were join/EMI-bake/LAN-settle/forced
histogram (max 34.3 s EMI phase), **zero during play windows**. Host RAM: RSS ~14 GiB, Private
~17.8 GiB, PeakWS ~14.5 GiB → 24 GB+ comfortable, 16 GB marginal. Prism note: literal
`-Xms/-Xmx` in JvmArgs triggers a warning dialog; set Prism memory boxes to 10240 MB and put
remaining flags in JVM arguments.
