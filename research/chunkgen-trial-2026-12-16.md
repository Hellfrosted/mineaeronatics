# Controlled chunk-generation trial: C2ME vs SuperChunk vs GA2 (2026-12-16)

Scope: side-chat exploratory test requested after the written comparison (`research/chunk-generation-comparison-2026-12-16.md`). Test whether replacing C2ME `0.4.0-alpha.0.124` with SuperChunk `0.7.0`, Generator Accelerator 2 `2.0.21.259`, or both actually improves boot time and fresh-world chunk generation on the current pack. Read-only against shared pack inputs; all runs were in isolated copies under `/var/opencode-tmp/chunkgen-trial-20261216/` and no pack files were changed.

## Method

- Four fresh-world dedicated servers on Java 21, NeoForge 21.1.266, same 616-mod base pack (copy from `/var/opencode-tmp/removal-20261216/server-run` used by the main-thread removal test), seed `2026121601`, level `world`, peaceful, no mob spawning, view-distance 8, simulation-distance 6, Tailcraft disabled. Only the chunk-engine mod set differed:
  - `a-c2me`: C2ME `c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar` (control; C2ME present)
  - `b-superchunk`: `superchunk-0.7.0.jar` replacing C2ME
  - `c-ga2`: `generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar` replacing C2ME (pack-era GA2 config, takeOver=false, GPU off)
  - `d-superchunk-ga2`: both replacing C2ME
- Each run: wait for `Done`, wait until console answers `/spark tps`, settle 60 s, set gamerules, send `/forceload add 2048 2048 2303 2303` (chunks 128..143, 256 chunks), measure time until server logs `Marked 256 chunks` (command blocks while the 256 chunks are generated) and until an `if loaded` probe reports `CHUNKGEN_ALL_LOADED`; sample Java RSS; stop cleanly with `/stop`.
- Host runtime gate respected (`MemAvailable >= 11 GiB`, `run/candidate-intake/.runtime.lock` held). Runs were serial in one systemd unit (`chunkgen-trial.service`).

## Results (single run per arm)

| Arm | Boot wall (s) | Done internal (s) | Send→Marked (s) | Marked→all loaded (s) | Generation total (s) | Peak RSS (MB) | Exit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| a-c2me (control) | 296.38 | 68.174 | 29.54 | 0.40 | 29.94 | 10610.8 | 0 |
| b-superchunk | 318.65 | 83.270 | 46.16 | 2.01 | 48.18 | 10453.3 | 0 |
| c-ga2 | 293.15 | 61.000 | 34.96 | 11.03 | 45.99 | 10492.5 | 0 |
| d-superchunk-ga2 | 316.03 | 79.548 | 54.00 | 2.82 | 56.82 | 10517.0 | 0 |

Relative to the C2ME control: SuperChunk generation was **1.61x slower** (+18.24 s), GA2 was **1.54x slower** (+16.05 s), and both together were **1.90x slower** (+26.88 s). Boot wall time was +7..8% for SuperChunk and both, and -1% for GA2; internal Done time was fastest for GA2 (-7.17 s) and slowest for SuperChunk (+15.10 s), but wall boot differences are within ~22 s and host-load noise. Peak RSS differed by <160 MB.

## Findings and interpretation

- **Keep the C2ME stack.** No tested replacement improved either boot or 256-chunk generation in this pack; all replacements were slower at generation, with SuperChunk slower individually and much slower combined with GA2. This contradicts the vendor/desk comparison's performance promise on the real pack.
- **GA2 was partly standing down under the pack's mod mix:** log `GA2/Compat/: takeover off -> foreign worldgen mixins kept, GA2 hooks may stand down`; 44 (GA2-only) to 76 (with SuperChunk) hook-disabled lines against Tectonic, Lithium, ModernFix, StreamsReflowing, Sable, LeavesBegone, Lootr and others. Removing C2ME did not make GA2 take over because its config has `takeOver=false` and conflicts remain.
- **SuperChunk booted and generated**, confirming it is not blocked on startup with the C2ME swap, but it logged `SuperChunk-Compat` warnings (ModernFix and Sable `ChunkMapMixin` WrapOperation; noise-fill shortcuts off due ModernFix). No Chunksmith `worldgen overreach` lines appeared in B/D (A had 3, C had 2), but that is a log-side observation, not proof of identical terrain; terrain/save parity is untested.
- **Stability/TPS:** all four reached Done, generated all 256 chunks, saved and stopped with exit 0. Pre-generation idle TPS were 20; the post-generation 1-minute average TPS dipped to 12.91 (A), 10.97 (B), 11.69 (C), 9.92 (D) as expected from the generation burst; 5-second samples recovered to ~19-20. One run cannot separate steady-state TPS differences from host noise.
- **No pack input/config change follows from this trial.** C2ME remains the recommendation; GA2 stays absent; SuperChunk is not adopted (performance plus known distribution/ScalableLux/VMP-code concerns from the comparison doc).

## What remains untested

- Repeated runs / statistical variance; this is one run per arm on a shared host.
- Client join, player-present simulation, Sable/Chunksmith/Tectonic interaction under load, terrain/save parity, multiplayer.
- SuperChunk GPU/OpenCL path, lighting/ScalableLux parity, and licensing/source-notice closure.
- Long-running generation throughput beyond a single 256-chunk burst.

## Artifacts

- Trial directory: `/var/opencode-tmp/chunkgen-trial-20261216/` (per-arm `results/<arm>/server.out`, `summary.json`, `commands.log`; `trial.py`, `trial.log`).
- Holds all four arm server logs and summary JSON. Not committed (local test artifacts).

## Receipts
### Receipt - Chunkgen trial arm results, hashes and TPS samples

- Exit: 0

Command:

```sh
python3 /var/opencode-tmp/chunkgen-trial-20261216/summarize.py
```

Output:

```text
ARM SUMMARY
a-c2me             boot_wall=296.38s done_internal=68.174s gen_send_to_marked=29.54s gen_marked_to_all= 0.40s total_gen=29.94s peak_rss=10610.8MB after_done=10275.6MB after_gen=10522.2MB exit=0 err=None
b-superchunk       boot_wall=318.65s done_internal=83.270s gen_send_to_marked=46.16s gen_marked_to_all= 2.01s total_gen=48.18s peak_rss=10453.3MB after_done= 9981.9MB after_gen=10305.7MB exit=0 err=None
c-ga2              boot_wall=293.15s done_internal=61.000s gen_send_to_marked=34.96s gen_marked_to_all=11.03s total_gen=45.99s peak_rss=10492.5MB after_done=10048.2MB after_gen=10378.3MB exit=0 err=None
d-superchunk-ga2   boot_wall=316.03s done_internal=79.548s gen_send_to_marked=54.00s gen_marked_to_all= 2.82s total_gen=56.82s peak_rss=10517.0MB after_done=10081.4MB after_gen=10405.2MB exit=0 err=None

DELTAS vs a-c2me:
b-superchunk       boot_wall +22.27s (1.08x) done_internal +15.096s gen_total +18.24s (1.61x) peak_rss_delta -157.5MB
c-ga2              boot_wall -3.23s (0.99x) done_internal -7.174s gen_total +16.05s (1.54x) peak_rss_delta -118.3MB
d-superchunk-ga2   boot_wall +19.65s (1.07x) done_internal +11.374s gen_total +26.88s (1.90x) peak_rss_delta -93.8MB

MOD JARS
a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd     3717706  c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
675d34658602226a5763c9405f27f6a66b8f3105f6cc15bd677d2005f7dbcc00     7377193  superchunk-0.7.0.jar
b007fd6bad28580b0f9958909997166abb336c995102f77ba3c416863fb1e638     4020858  generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar

SPARK TPS BLOCKS (unique timestamps in log order)
-- a-c2me (3 unique blocks) --
  02:45:56 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  02:46:56 TPS=10.38, 13.64, 17.88, 19.54, 19.84 tick=4.0/8.7/148.2/4526.0;  4.0/11.0/108.7/4526.0
  02:48:00 TPS=19.9, 19.97, 12.91, 17.99, 19.28 tick=5.6/9.0/136.5/2929.9;  4.0/9.9/155.9/29411.7
-- b-superchunk (3 unique blocks) --
  02:53:53 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  02:54:53 TPS=19.88, 19.94, 19.84, 19.97, 19.99 tick=4.1/7.2/82.1/139.3;  4.0/10.8/65.7/346.2
  02:56:14 TPS=19.22, *20.0, 10.97, 17.15, 18.95 tick=5.7/10.2/101.9/226.4;  4.0/10.0/159.1/46585.4
-- c-ga2 (3 unique blocks) --
  03:01:42 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  03:02:42 TPS=19.96, 19.98, 19.2, 19.83, 19.94 tick=4.1/8.4/127.1/177.9;  4.1/11.8/113.5/557.3
  03:04:01 TPS=20.0, *20.0, 11.69, 17.47, 19.08 tick=5.5/9.8/60.1/134.6;  3.8/10.6/175.3/35041.0
-- d-superchunk-ga2 (3 unique blocks) --
  03:09:49 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  03:10:49 TPS=9.23, 12.63, 17.57, 19.46, 19.82 tick=4.1/9.6/174.1/5158.0;  4.1/12.5/164.0/5158.0
  03:12:19 TPS=19.67, 19.83, 9.92, 16.48, 18.67 tick=4.7/8.7/136.9/413.5;  4.1/11.5/162.3/53957.9
```

### Receipt - Chunkgen trial log diagnostics (warnings/conflicts/errors)

- Exit: 0

Command:

```sh
python3 /var/opencode-tmp/chunkgen-trial-20261216/logs_summary.py
```

Output:

```text
=== a-c2me ===
lines 10300
Can't keep up: 5
worldgen overreach lines: 3
GA2 hooks disabled: 0
GA2 stand down: 0
SuperChunk compat warn: 0
C2ME disables: 3
error/exception lines: 225
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
  4x com.google.gson.JsonParseException: com.google.gson.stream.MalformedJsonException: Unterminated array at line 22 column 
=== b-superchunk ===
lines 11926
Can't keep up: 3
worldgen overreach lines: 0
GA2 hooks disabled: 0
GA2 stand down: 0
SuperChunk compat warn: 4
C2ME disables: 0
error/exception lines: 227
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
  4x com.google.gson.JsonParseException: com.google.gson.stream.MalformedJsonException: Unterminated array at line 22 column 
=== c-ga2 ===
lines 12600
Can't keep up: 4
worldgen overreach lines: 2
GA2 hooks disabled: 44
GA2 stand down: 1
SuperChunk compat warn: 0
C2ME disables: 0
error/exception lines: 236
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  13x java.lang.NullPointerException: Cannot invoke "java.util.List.size()" because "this.stats.locations" is null
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
=== d-superchunk-ga2 ===
lines 12004
Can't keep up: 4
worldgen overreach lines: 0
GA2 hooks disabled: 76
GA2 stand down: 1
SuperChunk compat warn: 4
C2ME disables: 0
error/exception lines: 223
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
  4x com.google.gson.JsonParseException: com.google.gson.stream.MalformedJsonException: Unterminated array at line 22 column 
```

### Receipt - Chunkgen trial arm mix, script hash and live mod/stand-down evidence

- Exit: 0

Command:

```sh
bash -c 'T=/var/opencode-tmp/chunkgen-trial-20261216; sha256sum $T/trial.py; for arm in a-c2me b-superchunk c-ga2 d-superchunk-ga2; do echo "-- $arm mods:"; ls $T/arms/$arm/mods | grep -iE "^(c2me-|superchunk-|generatoraccelerator2-)" || echo "  (none)"; done; echo "-- GA2 stand-down:"; grep -m2 "GA2/Compat.*stand down" $T/results/c-ga2/server.out | cut -c1-220; echo "-- SuperChunk compat:"; grep -m2 "SuperChunk-Compat" $T/results/b-superchunk/server.out | cut -c1-220; echo "-- C2ME active:"; grep -m3 "C2ME Modules Manager.*Disabling" $T/results/a-c2me/server.out | cut -c1-220'
```

Output:

```text
946d9be85736f32ac80c6c54502aaa3fcdc2b1f76ab5e068e58d01b0043b2f50  /var/opencode-tmp/chunkgen-trial-20261216/trial.py
-- a-c2me mods:
c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
-- b-superchunk mods:
superchunk-0.7.0.jar
-- c-ga2 mods:
generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar
-- d-superchunk-ga2 mods:
generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar
superchunk-0.7.0.jar
-- GA2 stand-down:
[m[33m[02:56:47.561] [main/WARN] [GA2/Compat/]: takeover off -> foreign worldgen mixins kept, GA2 hooks may stand down 
-- SuperChunk compat:
[02:49:36] [modloading-sync-worker/WARN] [SuperChunk-Compat/]: [SuperChunk] dev.ryanhcode.sable.mixin.entity.server_entities_tick.ChunkMapMixin has @WrapOperation in getPlayers in net.minecraft.server.level.ChunkMap, cod
[02:49:36] [modloading-sync-worker/WARN] [SuperChunk-Compat/]: [SuperChunk] dev.ryanhcode.sable.mixin.entity.server_entities_tick.ChunkMapMixin has @WrapOperation in getVisibleChunkIfPresent in net.minecraft.server.level
-- C2ME active:
[m[33m[02:40:59.138] [main/WARN] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin due to incompatible Java version, see debug logs for details 
[m[32m[02:40:59.138] [main/INFO] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin 
```

