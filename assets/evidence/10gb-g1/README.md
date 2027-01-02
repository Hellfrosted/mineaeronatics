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


## Fresh-world 10 GB G1 test (2027-01-02, reduced pre.13 pack)

New singleplayer world (`Fresh10GB`, seed 12345, normal survival, generated from scratch), Java 21
G1 simple recipe (Prism memory boxes 10240 MB; JvmArgs `-XX:+UseG1GC -XX:+UseStringDeduplication
-XX:-UseBASE64Intrinsics`), 1920x1080, shaders off. Valid run but **marginal / automation-limited**:
the test character drowned twice after walking off the ocean spawn plateau (y=231), so active
exploring was ~5m08s across three lives rather than one uninterrupted window.

| Metric | Value |
|---|---|
| Launch→menu / click Create→joined / join→EMI | 84.9 s / 107.3 s / 61.4 s |
| Active play FPS | **68–111** (median 92); p50 118–120, p98 23–39, p99.5 15–21 |
| Chunks at end | server W 2488/750, client W 961/616; overworld 12 region files = 29.8 MiB |
| Post-GC live heap | 4.97 GiB (49.7%) @2 min; **6.07 GiB (60.7%)** @end; histogram live 4.80 GiB |
| Metaspace | ~974–979 MiB |
| F3 instantaneous Mem% | 57% → 65% → 83% → 74% → **92% 9465/10240 MB** at end (pre-GC) |
| RSS / Private / PeakWS | 13.88→13.97 GiB / **17.59→18.48 GiB** / 14.63 GiB |
| `Can't keep up` | 2.34 s post-join; **36.96 s / 739 ticks** 2 s after EMI reload (worldgen/recipe-reload catch-up); 2.58 s during forced GC histogram |
| Exit | clean WM_CLOSE rc=0 in 5.16 s; no OOM/FATAL/crash; 0 play stalls after catch-up |

Verdict: **steady-state playable** (median 92 fps, 3.9 GiB post-GC headroom, no OOM, clean exit)
but **fresh-world startup is marginal**: worldgen+EMI catch-up produced a 37 s stall and
instantaneous F3 Mem peaked at 92% before GC; private commit reached 18.48 GiB, so 24 GB+ RAM
remains the comfortable host target and 16 GB hosts are marginal. The 37 s catch-up matches the
EMI/TMRV reload-burst behavior already seen on prebuilt worlds (max ~34 s in the flags ABBA),
not a fresh-world-only leak. Drownings were automation walking into the ocean, not a pack fault.


## Fresh-world GC/JVM study (2027-01-02, reduced pre.13 pack, seed 12345)

GC logging enabled (`-Xlog:gc:file=gc.log`), creative flight exploration ~4 min, 10/8 GB G1 variants:

| Arm | Live set | RSS / Private / PeakWS | Play GC STW | Evac failures | Play stalls | Notes |
|---|---:|---|---:|---:|---|---|
| Java 21, **10 GB Aikar G1** | 5.08 GiB hist / 5.74 GiB post-GC | 14.35 / 17.33 / 14.59 GiB | **1.15%** (105 young 2.43s + remark 0.33s; max 107ms) | **1** | **1 × 2.69s** | 235 natural young pauses 9.53s total; 1 full GC only via `jcmd`/quit; EMI catch-up ~43–47s; best 10 GB GC profile |
| Java 25, 10 GB G1 + `UseCompactObjectHeaders` + StringDedup | **4.85 GiB** hist (−6.6% bytes) / 5.83 GiB post-GC | 14.98 / 18.78 / 15.00 GiB | 2.33% (129 young 4.98s + remark 0.61s; max 110ms) | **25** | 4 × 9.83s | Lower live set from compact headers, but much worse GC/evacuation and +1.45 GiB private; not a 16 GB win |
| Java 21, **8 GB Aikar G1** (8M regions) | 5.29 GiB hist / 5.51 GiB post-GC | 12.36 / 16.66 / 12.60 GiB | 2.54% (529 young 6.22s; max 96ms) | 1 (humongous) | 5 × 34.7s (max 14.9s) | Heap hit 88%/8068M; 51.9s join/EMI stall; private still 16.66 GiB |
| Java 21, **8 GB Aikar G1 + `G1HeapRegionSize=4M`** | 5.01 GiB hist / 5.14 GiB post-GC | **12.27 / 15.17 / 12.46 GiB** | 1.41% (273 young 3.45s; max 68.6ms) | 1 (humongous; heap peak 8187M) | 2 × 4.17s (max 2.15s) | Best 8 GB variant: −1.49 GiB private vs 8M, STW 2.54→1.41%, stalls 5/34.7s→2/4.17s; still 1 evac failure + 46s join/EMI non-GC stall; private 15.17 GiB leaves ~0.8 GiB on a true 16 GB host |

Findings:
- GC tuning matters: **Aikar G1 + 4M regions** is clearly the best 8 GB configuration; Java 25 compact
  headers reduce live bytes 6.6% but worsen GC/evacuation/private memory.
- The 37–52s join/EMI `Can't keep up` stalls are **not GC** (max GC pause 68–110ms); they span
  EMI/worldgen recipe-reload catch-up and need content/reload reduction (EMI 136MB / 123MB
  ItemEmiStack + 57k recipes + block/model registry), not just GC flags.
- 10 GB Aikar G1 is safest for smoothness (24 GB+ host); 8 GB Aikar+4M fits RSS 12.27 GiB /
  Private 15.17 GiB but still peaks heap 8187/8192M with 1 evac failure and 2 play stalls. To
  run well on a true 16 GB host, combine 8 GB Aikar+4M with ~0.8–1.0 GiB live-heap cuts
  (Batch 3A/3B below) so live set drops from 5.0 GiB toward ~4.0–4.2 GiB and heap never nears
  8 GB during fresh-world generation.

## Follow-up: Aether-chain removal and EMI options (2027-01-02)

The Aether chain (`aether`, `deep-aether`, `aether-basic-ores`, `aether-emissivity`,
`owo-lib`) was removed after this study, together with its copied recipe fixes and
credit/notice entries; final refs are **589 client / 542 server**. oωo-lib is no longer
needed once Aether is gone. A headless Xvfb quickPlay A/B on the same 8 GB Aikar+4M
recipe measured 4.681 GiB live histogram before removal vs 4.413 GiB after (-0.268 GiB),
and showed that removing the recipe viewer entirely saves only ~0.12 GiB while JEI swap
is memory-neutral; keep EMI+TMRV. Details: [emi-options/README.md](../emi-options/README.md).
