# Chunk-generation mod comparison: SuperChunk vs C2ME vs Generator Accelerator 2 (2026-12-16)

Scope: side-chat request to compare [SuperChunk](https://www.curseforge.com/minecraft/mc-mods/superchunk-extreme-chunk-generation), [C2ME](https://www.curseforge.com/minecraft/mc-mods/c2me) and [Generator Accelerator (GA2)](https://www.curseforge.com/minecraft/mc-mods/generator-accelerator), and adjust pack inputs/configs around the mods accordingly. Read-only against shared pack files while the main Coordinator thread holds uncommitted VMP/CRN/Chipped work. A later controlled fresh-world trial was completed on 2026-12-16; see [controlled chunk-generation trial](chunkgen-trial-2026-12-16.md).

## Decision summary

**Keep C2ME `0.4.0-alpha.0.124`; keep GA2 removed; do not add SuperChunk 0.7.0.** Controlled fresh-world trial (`chunkgen-trial-2026-12-16.md`): C2ME boot 296.38 s / generation 29.94 s; SuperChunk 0.7.0 318.65 s / 48.18 s (1.61x slower generation); GA2 2.0.21.259 293.15 s / 45.99 s (1.54x slower); both 316.03 s / 56.82 s (1.90x slower); all four reached `Done`, generated, saved and exited 0.

- **C2ME** is already the pack's chunk-system engine. Its generated defaults are working with the pack: the runtime log proves C2ME auto-disables `vanillaWorldGenOptimizations.useEndBiomeCache` for Biolith 3.0.14 and compiles density functions with Tectonic/Biolith; known warnings are benign/client-only. Prior controlled pack test: 256 fresh chunks in 9.30 s with C2ME vs 14.06 s without (~1.51x); post-load ticks equal, terrain payload parity not established. MIT-in-JAR / MIT-on-GitHub vs Modrinth API LGPL-3.0-only mismatch is a distribution-review item (recorded, not silently reconciled).
- **GA2** was removed by commit `135362e` (2026-12-15, user directive): external GitHub pin `2.0.21.259`, configs deleted (`overrides/config/generatoraccelerator2/` absent), C2ME unaffected; GPU features are off/not useful on target laptop; PolyForm Shield limits redistribution. It is a worldgen-stage optimizer that coexists with or stands down under C2ME (`takeOver=false`), not a chunk-engine replacement. The two stale in-pack CSV rows were cleaned by main thread on 2026-12-16 (`pack-mods.csv` row dropped; `mod-registry.csv` marked `in_pack=no,status=removed`).
- **SuperChunk 0.7.0** is a single-mod merge/fork of C2ME + ScalableLux + Lithium + NoisiumForked + VMP + OpenCL GPU kernels. It is a hard replacement, not a stackable accelerator: it refuses to start with standalone C2ME, ScalableLux, Noisium, Moonrise, BetterChunkLoading (and VMP in the tested set), bundles ScalableLux lighting without the `scalablelux` mod id (bypassing Sable's declared incompatibility; pack direction prohibits adding ScalableLux), and contains C2ME/VMP code that the pack's current compatibility/removal work is trying not to re-import. Its GPU path needs OpenCL fp64 (off by default; CPU fallback), and its chunk-saver optimization is forcibly disabled because it would drop NeoForge per-chunk mod data. The controlled fresh-world trial measured it 1.61x slower at generation than C2ME (48.18 s vs 29.94 s; also handled ModernFix/Sable compatibility warnings); adopting it would also require swapping out C2ME, revalidating Sable/Chunksmith/Tectonic/Biolith/Lithium/ModernFix, client/server join, world-save parity, and distributing LGPL source/notice obligations. It is not a drop-in change.

## Comparison

| Dimension | C2ME 0.4.0-alpha.0.124 (installed) | SuperChunk 0.7.0 (not installed) | GA2 2.0.21.259 (removed) |
| --- | --- | --- | --- |
| Role | Multithreaded chunk engine/worldgen optimizations | Forked bundle: C2ME + ScalableLux + Lithium + NoisiumForked + VMP + optional OpenCL | Worldgen-stage optimizer (DFC/aquifer/features/surface/light/storage/parallelism); no chunk-engine replacement |
| Compatibility | Works with pack's Tectonic/Biolith/StreamsReflowing; auto-disables Biolith-incompatible End cache; warns on Java 21 native math + client-only mixins on dedicated | Hard incompatibility declarations against C2ME, ScalableLux, Noisium, Moonrise, BetterChunkLoading; standalone Lithium allowed with stand-down; Sable interaction untested; bundles VMP/ScalableLux code internally | `takeOver=false` keeps foreign mixins; previously logged stand-down under C2ME; removed for low proven value/per scope |
| Evidence | Controlled fresh-world trial (2026-12-16) 29.94 s generation / 296.38 s boot; prior 9.30 vs 14.06 s fresh 256 chunks (~1.51x); matches current boot log + generated defaults | Controlled fresh-world trial 48.18 s generation / 318.65 s boot (1.61x slower than C2ME), ModernFix/Sable compat warnings; vendor CF/GitHub claims 1362 vs 600.5 separate-mods cps (author benchmark, 0.7.0 claims +10% CPU etc) | Controlled fresh-world trial 45.99 s generation / 293.15 s boot (1.54x slower than C2ME), 44-76 hooks disabled; trials and boot logs in archive; no measured pack performance win recorded; removed by user direction |
| License | JAR `MIT` + `LICENSE-MIT.txt`; GitHub API MIT; Modrinth API says LGPL-3.0-only (**discrepancy open**) | LGPL-3.0-only declared in mods.toml; no LICENSE/NOTICE found in core JAR; CF says modpack use allowed | PolyForm Shield 1.0.0; private reference, not redistributable |
| Target hardware | CPU; works on 5-year-old laptop; Java 21 | CPU or optional OpenCL fp64 GPU; GPU off by default; doesn't help non-OpenCL or weak GPUs | CPU; OpenCL/GPU off, biomes off |

## Pack adjustments

1. **C2ME: no config override change.** Keep its generated defaults (`c2me.toml` is generated, not tracked). The runtime logs confirm the pack-specific unsafe integration is automatically disabled (`useEndBiomeCache` due `biolith@3.0.14`) and DFC works with the full current worldgen mod set. Do not add ScalableLux. Keep the C2ME client-module warnings on dedicated as known informational noise; the optional `opts.natives_math` warning is expected on Java 21. Registry metadata follow-up (main thread, 2026-12-16): C2ME CSV rows keep `side=SERVER` because `pakku-lock.json` and both exported mrpack env blocks are server-only; `pakku.json` manifest says `BOTH` (manifest drift, noted). License column records Modrinth API's `LGPL-3.0-only`; `licensing_notes` now records that the deployed JAR declares MIT with `LICENSE-MIT.txt` and GitHub API reports MIT — discrepancy remains open for distribution review.
2. **GA2: stay absent.** No tracked GA2 config/override remains. Main thread will mark the two research CSV rows `in_pack=no,status=removed` in its removal commit; old archived receipts remain historical records only.
3. **SuperChunk: do not add.** If the owner later wants to trial it, it must be a fresh isolated pair with C2ME and VMP removed, ScalableLux/Sable lighting explicitly checked, LGPL notice/source mapped, and fresh-world/join/pregen measurements; it cannot ship alongside current C2ME.

## What remains untested

- Fresh-world boot/generation comparison completed in the [controlled chunk-generation trial](chunkgen-trial-2026-12-16.md) (one run per arm, 256 chunks, same seed, 616-mod removal-test server copy); still untested there: Sable interaction/multiplayer join, GPU/OpenCL off vs on for SuperChunk, terrain/save equivalence, and long-run/multiplayer TPS. The 2026-12-16 trial is with APT/config changes applied; no post-trial fresh-world benchmark of the final combined removal pair was run by this side chat.
- No SuperChunk GPU test; no client-join or world-save equivalence test.

## Receipts
### Receipt - SuperChunk 0.7.0 exact artifact identity

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar; sha512sum /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar; stat -c '"'"'%s %n'"'"' /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar'
```

Output:

```text
675d34658602226a5763c9405f27f6a66b8f3105f6cc15bd677d2005f7dbcc00  /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar
7f9e1715cf87f86c9e78a5657f62c63277cd421a24371de7319e104feb774718fd89c895e0fcf72d8f92fe2ae0cdf414a4955945e7ec743278d5cd1ead24ceb6  /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar
7377193 /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar
```

### Receipt - SuperChunk core metadata and incompatibilities

- Exit: 0

Command:

```sh
bash -c 'C=/var/opencode-tmp/superchunk-sidechat/core/META-INF/jarjar/superchunk-core.jar; unzip -p $C META-INF/neoforge.mods.toml | grep -E '"'"'^(modId|version|license|authors|issueTrackerURL)|incompatible|after:|before:|\[\[dependencies'"'"' -A2 | head -60; echo '"'"'--- license/notice files in core:'"'"'; unzip -l $C | grep -iE '"'"'license|notice'"'"' || echo NONE'
```

Output:

```text
license = "LGPL-3.0-only"
# The upstream project's public issue tracker.
issueTrackerURL = "https://github.com/TheProKnightGamer/SuperChunk/issues"

[[mods]]
modId = "superchunk"
version = "0.7.0"
displayName = "SuperChunk"
authors = "TheProKnightGamer (merge of C2ME, ScalableLux, NoisiumForked, Lithium)"
description = '''
Unified worldgen + chunk-performance super-mod. A from-source merge of:
--
[[dependencies.superchunk]]
modId = "lithium"
type = "optional"
ordering = "BEFORE"
--
[[dependencies.superchunk]]
modId = "radium"
type = "optional"
ordering = "BEFORE"
--
# "incompatible" stops mod loading with an error screen naming both mods and the reason below.
# That is the right trade here, because the alternative is not "it works a bit worse" — it is a
# confusing NPE mid-worldgen whose stack names SuperChunk classes.
--
# once it is shown to clash, or declares the bundled mods incompatible itself, instead of being
# worked around in our code.
# ---------------------------------------------------------------------------------------------
--
[[dependencies.superchunk]]
modId = "betterchunkloading"
type = "incompatible"
versionRange = "*"
reason = "betterchunkloading breaks superchunks optimized chunk loading."
ordering = "NONE"
--
[[dependencies.superchunk]]
modId = "scalablelux"
type = "incompatible"
versionRange = "*"
reason = "ScalableLux is already built into SuperChunk; remove the separate ScalableLux jar."
ordering = "NONE"
--
[[dependencies.superchunk]]
modId = "c2me"
type = "incompatible"
versionRange = "*"
reason = "C2ME is already built into SuperChunk; remove the separate C2ME jar."
ordering = "NONE"
--
[[dependencies.superchunk]]
modId = "noisium"
type = "incompatible"
versionRange = "*"
reason = "Noisium is already built into SuperChunk; remove the separate Noisium jar."
ordering = "NONE"
--
# declares "c2me" and "starlight" incompatible for that reason, and that check cannot see the copies
# in here (they load under SuperChunk's mod id). Listed on Moonrise's own declaration: both mods
--- license/notice files in core:
NONE
```

### Receipt - C2ME installed artifact identity and metadata

- Exit: 0

Command:

```sh
bash -c 'C=/var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar; sha256sum $C; sha512sum $C; stat -c '"'"'%s %n'"'"' $C; unzip -p $C META-INF/neoforge.mods.toml | grep -E '"'"'^(modId|version|license|authors|issueTrackerURL)|\[\[dependencies|modId|discouraged'"'"' | head -30; echo '"'"'--- license files:'"'"'; unzip -l $C | grep -iE '"'"'license|notice'"'"''
```

Output:

```text
a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd  /var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
ad5675893a856663659b4d73285d154615e6c1924fef0f52513e3f07895ba474e3629778087aa8ec0edcfd802c21ee773f6483397bde858ff30a2b62887b208b  /var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
3717706 /var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
license="MIT"
issueTrackerURL="https://github.com/RelativityMC/C2ME-neoforge/issues"
modId="c2me"
version="0.4.0-alpha.0.124+1.21.1"
authors="RelativityMC, ishland"
[[dependencies.c2me]]
modId = "minecraft"
versionRange = "[1.21.1,1.21.2)"
[[dependencies.c2me]]
modId = "dynview"
type = "discouraged"
[[dependencies.c2me]]
modId = "betterchunkloading"
type = "discouraged"
--- license files:
     1079  1980-01-01 00:00   LICENSE-MIT.txt
```

### Receipt - C2ME generated config worker limits and Biolith auto-compat note

- Exit: 0

Command:

```sh
bash -c 'C=/var/opencode-tmp/server-tailcraft/config/c2me.toml; test -f $C && { head -5 $C; grep -nE '"'"'globalExecutorParallelism|useDensityFunctionCompiler|useEndBiomeCache|lowMemoryMode|biolith|^version'"'"' $C | head -20; } || echo '"'"'no config file'"'"''
```

Output:

```text
version = 3
# ================================================================
# (Default: 
#    max(
#        1,
1:version = 3
53:globalExecutorParallelism = "default"
127:	useDensityFunctionCompiler = "default"
131:	# Depends on vanillaWorldGenOptimizations.useDensityFunctionCompiler
144:	# Incompatible with biolith@3.0.14 (*) (defined in c2me) 
145:	useEndBiomeCache = "default"
221:	lowMemoryMode = "default"
```

### Receipt - C2ME runtime compatibility lines in current pack server boot log

- Exit: 0

Command:

```sh
bash -c 'L=/var/opencode-tmp/removal-20261216/server.out; grep -nE '"'"'useEndBiomeCache|biolith@3.0.14|c2me.*natives_math|C2ME.*overrid|Compiling density|Compiled density|incompatible Java version'"'"' $L | head -30'
```

Output:

```text
1732:		Concurrent Chunk Management Engine (Optimizations/Natives Math) 0.4.0-alpha.0.124+1.21.1 (c2me_opts_natives_math)
2550:[m[32m[01:51:53.395] [main/INFO] [C2ME Modules Manager/]: Initializing com.ishland.c2me.opts.natives_math.mixin 
2551:[m[33m[01:51:53.395] [main/WARN] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin due to incompatible Java version, see debug logs for details 
2552:[m[32m[01:51:53.395] [main/INFO] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin 
2652:[m[32m[01:51:54.548] [main/INFO] [C2ME Config System/]: Disabling config vanillaWorldGenOptimizations.useEndBiomeCache: Incompatible with biolith@3.0.14 (*) (defined in c2me) 
```

### Receipt - GA2 removal commit and absent tracked configs

- Exit: 0

Command:

```sh
bash -c 'git show --stat --oneline 135362e | head -30; echo '"'"'--- tracked GA2 config files:'"'"'; find overrides defaultconfigs -iname '"'"'*generatoraccelerator*'"'"' -print || true; echo '"'"'--- manifest GA2 projects:'"'"'; grep -in '"'"'generatoraccelerator'"'"' pakku/full-source/pakku.json pakku/full-source/pakku-lock.json pakku/full-source/export-pins.json || echo NONE; echo '"'"'--- stale CSV rows:'"'"'; python3 - <<'"'"'PY'"'"'
import csv
for fn in ['"'"'research/pack-mods.csv'"'"','"'"'research/mod-registry.csv'"'"']:
    for r in csv.DictReader(open(fn,newline='"'"''"'"')):
        if '"'"'generatoraccelerator'"'"' in r.get('"'"'slug'"'"','"'"''"'"').lower():
            print(fn, r['"'"'slug'"'"'], r['"'"'side'"'"'], r['"'"'in_pack'"'"'], r['"'"'status'"'"'], r['"'"'detail'"'"'])
PY'
```

Output:

```text
135362e feat(pakku): remove Generator Accelerator 2 (GPU worldgen)
 overrides/config/generatoraccelerator2/compat.toml |  3 ---
 overrides/config/generatoraccelerator2/gpu.toml    |  4 ----
 pakku/full-source/export-pins.json                 | 12 ------------
 pakku/full-source/overrides.sha256                 |  2 --
 4 files changed, 21 deletions(-)
--- tracked GA2 config files:
--- manifest GA2 projects:
NONE
--- stale CSV rows:
research/mod-registry.csv generatoraccelerator2-neoforge BOTH no removed user directive 2026-12-15: removed GA2 external pin (commit 135362e); C2ME remains chunk generator
```

### Receipt - C2ME prior controlled fresh-region benchmark excerpt

- Exit: 0

Command:

```sh
bash -c 'sed -n '"'"'201,216p'"'"' research/archive/nov-2026-receipts.md'
```

Output:

```text
## W2 — C2ME throughput and Create probe (2026-11-17)

_Source: `research/w2-throughput-followup-20261117.md` (pre-consolidation path)._

The [fixed-window A/B](#w2-fixed-window-c2me-benchmark-2026-11-17) measured post-load ticks. This follow-up measures a synthetic fresh region, not player exploration, a pack-wide speedup or a reason to change pins.

## Fresh-region completion

Same hashed strict inputs (731 entries verified before/after); only C2ME differs. Independent copies, seed `2026111702`, empty world each run. Forceload chunk X/Z 128–143, poll all center blocks once per second with `/execute if loaded`, time command flush to `W2_COMPLETE count=256`. Audit requires 256/256 saved `minecraft:full` chunks, sentinel, clean exit and one local Spark profile.

| Treatment | Runs and elapsed seconds | Median | Chunks/s |
| --- | --- | ---: | ---: |
| C2ME on | 33: 9.544; 36: 9.300; 37: 8.789 | 9.300 s | 27.53 |
| C2ME off | 34: 14.559; 35: 14.058; 38: 13.558 | 14.058 s | 18.21 |

About 1.51× for this workload; timing includes scheduling and up to one second of poll granularity. The primary wrapper sampled the wrong PID, invalidating all six CPU readings. Corrected ABBA runs 39–42 measured mean Java CPU 91.325 vs 102.940 s (two noisy samples per side). Same-treatment same-seed block payloads differed in 96/256 and 75/256 chunks with C2ME, 34/256 and 36/256 without it. No terrain parity or causal attribution.
```

### Receipt - MMT source pin and jar verified for supplementary diagnostics

- Exit: 0

Command:

```sh
bash -c 'git -C /home/debian/dev/minecraft-modding-tools rev-parse HEAD; sha256sum /home/debian/dev/minecraft-modding-tools/build/distributions/mmt.jar; java -jar /home/debian/dev/minecraft-modding-tools/build/distributions/mmt.jar why /var/opencode-tmp/removal-20261216/server.out; echo why_exit=$?'
```

Output:

```text
168770352795b6fd7a08e3a4dd4f43537b5961e0
783ae2705ec544d3d1b9ccbb6cb467a454b9d9f6981ffc9590ba898195a94a35  /home/debian/dev/minecraft-modding-tools/build/distributions/mmt.jar
server.out: java.lang.NoClassDefFoundError: net/minecraft/client/ParticleStatus
  java at Native Method (java.lang.Class.getDeclaredMethods0), log line 3920
  | [01:52:12] [modloading-worker-0/WARN] [fzzy_config/]:   Critical Deserialization Error: Exception encountered while deserializing TOML
  | java.lang.NoClassDefFoundError: net/minecraft/client/ParticleStatus
  | at Native Method (java.lang.Class.getDeclaredMethods0)
  also: [01:52:19] [modloading-worker-0/INFO] [STDERR/]: [dev.latvian.mods.rhino.CachedClassInfo:getDeclaredMethods:194]: [Rhino] Failed to get declared methods for com.lowdragmc.lowdraglib2.editor.resource.IRendererResource: java.lang.RuntimeException: Attempted to load class net/minecraft/client/Minecr...
  also: [01:52:19] [modloading-worker-0/INFO] [STDERR/]: [dev.latvian.mods.rhino.CachedClassInfo:getDeclaredMethods:194]: [Rhino] Failed to get declared methods for yesman.epicfight.world.capabilities.EpicFightCapabilities: java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/L...
  also: [01:52:19] [modloading-worker-0/INFO] [STDERR/]: [dev.latvian.mods.rhino.CachedClassInfo:getDeclaredMethods:204]: [Rhino] Failed to get declared methods for yesman.epicfight.world.capabilities.EpicFightCapabilities again: java.lang.RuntimeException: Attempted to load class net/minecraft/client/pl...
why_exit=0
```

