# SEAM perf-server — evidence notes (read-only, HEAD 3fac329, baseline 2026-12-18)

Scope: the 13 tracked files listed in `/tmp/config-audit/scope-files.txt` for this seam.
No tracked file was edited; no JVM/Minecraft launch was performed. All findings below are static
verification against the **pinned** JARs plus existing boot artefacts.

## 0. Pinned-JAR identity (sha512 verified against `pakku/full-source/pakku-lock.json`)

```sh
cd /home/debian/.t3/projects/mineaeronatics
sha512sum run/candidate-intake/artifacts/adaptive_performance_tweaks-neoforge-1.21.1-12.10.0.jar \
  run/candidate-intake/artifacts/mixinhelper-1.1.2.jar run/candidate-intake/artifacts/yammo-1.0.6.jar
sha512sum /home/debian/.mmt/packs/modrinth-files/394ceee6751bb4139972337828d6b2fb61272a85/modernfix-neoforge-5.28.0+mc1.21.1.jar \
  /home/debian/.mmt/packs/modrinth-files/9430cc2ab64ff89d698be593769fb9f9ee4efae6/spark-1.10.124-neoforge.jar \
  /home/debian/.mmt/packs/modrinth-files/62ce692654e09271b5c55cbb3a1ef7606d067132/servercore-neoforge-1.5.19+1.21.1.jar \
  /home/debian/.mmt/packs/modrinth-files/f1b5757f6cb9af775fa51c94971f5a473fd25fd6/chunksmith-5.1.1+1.21.1-neoforge.jar
```

| mod | pinned file | lock file id | sha512 (prefix) | in `run/candidate-intake/artifacts/`? |
| --- | --- | --- | --- | --- |
| adaptive_performance_tweaks | `adaptive_performance_tweaks-neoforge-1.21.1-12.10.0.jar` | `j305BcJG` | `4af03da8…` | yes |
| mixinhelper | `mixinhelper-1.1.2.jar` | `UfiezbIj` | `6f36ac77…` | yes |
| yammo | `yammo-1.0.6.jar` | external pin CF 7372662 (`export-pins.json:724`) | `91ecb8f7…` | yes |
| chunksmith | `chunksmith-5.1.1+1.21.1-neoforge.jar` | `QFdbcwkz` | `c0ace0df…` | no — used `.mmt` cache copy, same sha512 |
| modernfix | `modernfix-neoforge-5.28.0+mc1.21.1.jar` | `Jv6KwKsr` | `360e6f10…` | no — `.mmt` cache copy, same sha512 |
| servercore | `servercore-neoforge-1.5.19+1.21.1.jar` | `6N9hXiRa` | `55b97df4…` | no — `.mmt` cache copy, same sha512 |
| spark | `spark-1.10.124-neoforge.jar` | `v5qtqRQi` | `f86ce34f…` | no — `.mmt` cache copy, same sha512 |

All 13 tracked files match their `pakku/full-source/overrides.sha256` lines at HEAD:
`grep -E "adaptive_performance_tweaks|chunksmith/config.json|spark/config.json|servercore/|modernfix-mixins.properties|mixinhelper.json|yammo-common.toml" pakku/full-source/overrides.sha256` → `OK` for 13/13.

Side evidence: all 13 files are present under `overrides/config/...` in
`/var/opencode-tmp/wo5-20261218/pair/client.mrpack` (and server.mrpack) — `overrides/` entries
go to both sides (`pakku/project-exports.py:113-131`). So `side = both` for every row.

---

## 1. Adaptive Performance Tweaks 12.10.0 (6 files) — **only `enabled=false` is tuned**

Jar extraction at `/tmp/aptj`. Per-feature config classes register keys with
`parseConfigValue(props, "key", <static field default>)`; defaults are in each class' `static {}`.

```sh
cd /tmp && rm -rf aptj && mkdir aptj && cd aptj
unzip -q /home/debian/.t3/projects/mineaeronatics/run/candidate-intake/artifacts/adaptive_performance_tweaks-neoforge-1.21.1-12.10.0.jar
javap -p -c de/markusbordihn/adaptiveperformancetweaks/feature/distance/ViewDistanceConfig.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/feature/distance/SimulationDistanceConfig.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/feature/items/ExperienceOrbsConfig.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/feature/items/ItemsConfig.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/feature/gamerules/GameRulesConfig.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/feature/spawn/SpawnConfig.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/core/feature/FeatureToggle.class | sed -n '/static {}/,$p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/core/config/Config.class | sed -n '/parseOptimizationLevel/,/^$/p'
javap -p -c de/markusbordihn/adaptiveperformancetweaks/core/feature/FeatureState.class | sed -n '/parse(java.lang.String)/,/^$/p'
```

Results:

* Feature state defaults (`FeatureToggle.<clinit>`): CORE=ENABLED; GAMERULES, ITEMS,
  EXPERIENCE_ORBS, ARROWS, PLAYER_* , SPAWN, ADAPTIVE_VIEW_DISTANCE,
  ADAPTIVE_SIMULATION_DISTANCE = **AUTO**; AI_THROTTLING, CHUNK_GEN_THROTTLE,
  CLIENT_AFK_OPTIMIZATION, MONITORING = DISABLED.
  `FeatureState.parse("false")` → DISABLED; `"auto"` (or unknown) → AUTO.
  `CoreConfig.applyFeatureState` → `ModConflictDetector.resolveFeatureDecision(toggle, state)`, so
  AUTO is the mod's runtime auto/conflict decision; `enabled=false` forces DISABLED.
* `Config.parseOptimizationLevel`: when the key is absent, is empty, or equalsIgnoreCase("auto") it
  **sets the property to the literal `auto`** and returns the per-feature default. Therefore
  `minOptimizationLoadLevel=auto` in all six shipped files is **mod-generated and semantically the
  default** (VIEW_DISTANCE→MEDIUM, SIM_DISTANCE→VERY_LOW, ITEMS/ORBS/SPAWN→NORMAL, GAMERULES→VERY_LOW).
  Not a pack tweak; not counted in `tweaks`.
* Programmatic key/value comparison (script in this session): for each of the 6 files the key set
  equals the jar's `parse*` key literals (7/21/10/25/32/24 keys) and every value except `enabled`
  equals the jar's static default. `itemsDenyList` = the same 9-item set as `ItemsConfig.<clinit>`
  (order only differs); `specialSpawnBonusTypes` = the same 5-entry set; `specialSpawnBonusMaxLoadLevel=medium`
  = `ServerLoadLevel.MEDIUM`.
* Header provenance: each shipped file's leading `#` block equals the class' `CONFIG_FILE_HEADER`
  string byte-for-byte (6/6 equal after stripping the leading space of the first jar line) — the
  files are the mod's generated output, and the `#Tue Dec 15 …` / `#Wed Dec 16 …` timestamp line is
  `java.util.Properties.store` output.
* Independent default evidence: `/var/opencode-tmp/server-test-030/config/adaptive_performance_tweaks/*.cfg`
  and `client-test-029` copies were generated on 2026-12-14 16:27/12:37, **before** the pack staged
  any APT override (overrides added 2026-12-15 `1208ad6` and 2026-12-16 `6b149e7`). They contain
  `enabled=auto` and are otherwise identical to the shipped files (`diff -u` = timestamp + enabled
  line only, 49/49 lines for sim_distance etc.).

Why (documented):

* `view_distance.cfg`, `sim_distance.cfg` — `research/archive/snapshots-2026-12.md#apt-adaptive-distance-configs-2026-12-15`
  (plus A/B data in `research/archive/dec-2026-audits.md#server-only-view-distance-flapping-apt-vs-ssrd-2026-12-15`:
  watch-distance changes post-Done 200 → 2 with only `adaptive_view_distance` off; APT also logged a
  simulation-distance conflict with ServerCore, which already owns dynamic VIEW_DISTANCE /
  SIMULATION_DISTANCE). Commit `1208ad6`.
* `items.cfg`, `spawn.cfg`, `experience_orbs.cfg`, `gamerules.cfg` —
  `research/archive/snapshots-2026-12.md#redundant-performance-mods-apt-feature-cleanup-2026-12-16`
  (user-approved: removes ServerCore feature overlaps logged at startup and the automatic high-load
  gamerule changes the pack does not want; arrows + protective features kept). Commit `6b149e7`;
  `CHANGELOG.md:337-340`.

---

## 2. Chunksmith 5.1.1 — `worldEnterPregen=false`, `lodEnabled=false`

```sh
cd /tmp && rm -rf csj && mkdir csj && cd csj
unzip -q /home/debian/.mmt/packs/modrinth-files/f1b5757f6cb9af775fa51c94971f5a473fd25fd6/chunksmith-5.1.1+1.21.1-neoforge.jar
javap -p -c 'com/kishku7/chunksmith/platform/impl/GsonConfig$ConfigModel.class'   # defaults in the private ctor
javap -p -c com/kishku7/chunksmith/platform/impl/GsonConfig.class                 # dispatchMaxConcurrentDefault() = max(8,200) = 200
```

* 40 data fields in `ConfigModel` + nullable `tasks` (Gson without serializeNulls → omitted); the
  shipped file has exactly those 40 keys, none unknown, none missing.
* Defaults (ctor) vs pack: everything equal except
  `worldEnterPregen` (default `true`, `iconst_1`) → `false` and `lodEnabled` (default `"auto"`) → `"false"`.
  `dispatchMaxConcurrent` default = `max(8,200)` = 200 unless `-Dchunksmith.maxWorkingCount` is set;
  pack value 200 = default.
* `lodEnabled` is a `LodMode` string; pack value `"false"` is what the 2026-12-18 boot logged
  (`Chunksmith: LOD generation off (lodEnabled=false set explicitly in the config)`).

Why (documented):

* `worldEnterPregen=false` — commit `b187d12` message ("Grill round 1-2 decisions: ship full
  generated chunksmith config with worldEnterPregen=false"); W-20.
* `lodEnabled=false` — `research/archive/snapshots-2026-12.md#chunksmith-lod-disabled-2026-12-18`,
  `docs/work-order.md` W-61, commit `8151c51`: no renderer in the pack consumes CSLOD, `auto`
  enables the store on dedicated servers and `lodFromExploredChunks=true` extracts LODs on
  explored-chunk save/unload (~half pregen throughput upstream).

---

## 3. spark 1.10.124 — 3 real overrides + 1 dead key (`useOsTmpDir`)

```sh
cd /tmp && rm -rf spj && mkdir spj && cd spj
unzip -q /home/debian/.mmt/packs/modrinth-files/9430cc2ab64ff89d698be593769fb9f9ee4efae6/spark-1.10.124-neoforge.jar
javap -p -c me/lucko/spark/common/sampler/BackgroundSamplerManager.class | grep -E "backgroundProfiler"
javap -p -c me/lucko/spark/common/SparkPlatform.class | grep -n -B3 -A6 disableResponseBroadcast
javap -p -c me/lucko/spark/common/util/TemporaryFiles.class | sed -n '1,40p'
grep -rl "useOsTmpDir" .        # only TemporaryFiles.class
grep -rl "setProperty" .        # no matches
```

* `backgroundProfiler` — read with `Configuration.getBoolean("backgroundProfiler", true)` → default
  **true** (upstream docs: "The default value is true"). Pack `false` → disabled (change).
* `backgroundProfilerEngine` — read with `getString("backgroundProfilerEngine", "async")` → default
  **"async"**. Pack `"java"` → changed.
* `disableResponseBroadcast` — `SparkPlatform` `getBoolean("disableResponseBroadcast", false)` →
  default **false**. Pack `true` → changed.
* `useOsTmpDir` — `TemporaryFiles.<init>` uses
  `System.getProperty("spark.useOsTmpDir", "false")`; **no class reads `useOsTmpDir` from
  config.json**, the jar has no `System.setProperty`, and the pack sets no `-Dspark.useOsTmpDir`
  (`grep -rn "Dspark" defaultconfigs overrides side-overrides tools/build-server-zip.py` → none).
  Upstream docs https://spark.lucko.me/docs/Configuration do show a `"useOsTmpDir": true`
  config-file example, which is why the confirmed spec included it. In the pinned 1.10.124 jar the
  line is a **no-op** (row `change_type=no-op`, `verification=jar-verified`).
* `_header` equals the default header string set in `FileConfiguration.load`.
* Generated-default evidence: `/var/opencode-tmp/server-test-030/config/spark/config.json`
  (2026-12-14, before the pack's spark config landed on 2026-12-15) is
  `{"_header": "...", "backgroundProfiler": true}` — proving default true and that spark only
  writes the keys it cares about.

Why (documented): `research/distribution.md#diagnostics-spark-profiling` (line 243, "side-chat
grilling concluded 2026-12-15 (user-confirmed spec)"), commits `c18be07` (java engine: this VM has
no perf counters, `perf_event_open ENOENT`, async engine captured zero samples) and `ecbf6be`
(background off, java engine, quiet, OS temp). `research/archive/audits-2026-12.md:2343-2345`.

**Actionable gap**: if the OS temp dir is actually wanted, add `-Dspark.useOsTmpDir=true` wherever
the JVM args are built (server ZIP start script / client instance) — outside this seam's file scope.
`research/power-balance.md#config-audit-2026-12-13` still claims spark has "no shipped overrides"
(dated record, now stale).

---

## 4. ServerCore 1.5.19 — OPTIMIZED.md preset copy, no dead keys

Defaults live in dazzling-conf annotations on the config data interfaces; extracted with
`javap -v -p` (constant pool + RuntimeVisibleAnnotations per method):

```sh
cd /tmp && rm -rf scj && mkdir scj && cd scj
unzip -q /home/debian/.mmt/packs/modrinth-files/62ce692654e09271b5c55cbb3a1ef7606d067132/servercore-neoforge-1.5.19+1.21.1.jar
for f in $(find me/wesley1808/servercore/common/config -name "*.class" | grep -v serialization | grep -v impl); do javap -v -p "$f"; done
javap -p -c me/wesley1808/servercore/common/config/data/activation_range/ActivationRangeConfig.class | sed -n '/defaultActivationTypes/,/^  public static/p'
javap -p -c me/wesley1808/servercore/common/dynamic/DynamicSetting.class
javap -p -c me/wesley1808/servercore/mixin/features/dynamic/MobCategoryMixin.class
```

Upstream preset (exact version tag):

```sh
curl -sSL -o /tmp/OPT-1.21.1.md https://raw.githubusercontent.com/Wesley1808/ServerCore/6363219446c9/docs/config/OPTIMIZED.md
# 6363219 = "1.5.19, change cobblemon artifact repository" on branch ver/1.21.1 (2026-06-24)
python3 - <<'EOF'  # extract the two yml fenced blocks
import re; txt=open('/tmp/OPT-1.21.1.md').read(); b=re.findall(r'```yml\n(.*?)```',txt,re.S)
open('/tmp/opt-optimizations.yml','w').write(b[0]); open('/tmp/opt-config.yml','w').write(b[1])
EOF
diff -u /tmp/opt-optimizations.yml overrides/config/servercore/optimizations.yml
diff -u /tmp/opt-config.yml overrides/config/servercore/config.yml
```

Diff results (pack vs upstream 1.21.1 preset):

* `optimizations.yml`: identical except removal of `# Note: This setting is incompatible with Moonrise.`
  (Moonrise not in pack; `18ddc68`).
* `config.yml`: only the added pack header (lines 3-8), two extra blank lines, the comment-only
  removal of `flying_monster` from the `typeof` class list, and `skip-non-immune: false` where the
  preset says `true`. Pack header's "happy-ghasts breeding cap dropped" matches upstream **main**
  (newer MC, line 144 there); the 1.21.1 branch preset never had it.
* `flying_monster`: the pinned 1.5.19 jar DOES register `FLYING_MONSTER` in `EntityTypeTests`
  (`strings me/wesley1808/servercore/common/activation_range/EntityTypeTests.class`), so the dropped
  word is cosmetic comment drift only.

Jar defaults vs shipped (leaves counted with a YAML walker; 178 leaf values, 60 distinct paths):

| key | jar default | pack | source (javap) |
| --- | --- | --- | --- |
| features.prevent-moving-into-unloaded-chunks | false | true | `FeatureConfig.preventMovingIntoUnloadedChunks` |
| features.autosave-interval-seconds | 300 | 600 | `FeatureConfig.autosaveIntervalSeconds` |
| features.xp-merge-fraction | 40 | 8 | `FeatureConfig.xpMergeFraction` |
| features.xp-merge-radius | 0.5 | 3.0 | `FeatureConfig.xpMergeRadius` |
| features.item-merge-radius | 0.5 | 2.0 | `FeatureConfig.itemMergeRadius` |
| features.lobotomize-villagers.enabled | false | true | `FeatureConfig.lobotomizeVillagers` |
| dynamic.enabled | false | true | `DynamicConfig.enabled` |
| breeding-cap.enabled | false | true | `BreedingCapConfig.enabled` |
| breeding-cap.villagers.limit | 32 | 24 | `BreedingCap.limit` |
| mob-spawning.{zombie-reinforcements,nether-portal-randomticks,monster-spawners,infested}.enforce-mobcap | false | true | `EnforcedMobcap.enforcesMobcap` |
| activation-range.enabled | false | true | `ActivationRangeConfig.enabled` |
| activation-range.use-vertical-range | false | true | `ActivationRangeConfig.useVerticalRange` |
| activation-range.custom-activation-types[1] (water).activation-range | 16 | 24 | `ActivationRangeConfig.defaultActivationTypes` (CustomActivationTypeImpl("water", WATER_ANIMAL, 16, 20, 60, false, false)) |
| activation-range.skip-non-immune | false | false | `ActivationRangeConfig.skipNonImmune` (no-op; preset says true) |

Equal to defaults (not rows): `dynamic.target-mspt` 35; `dynamic.default-values` {MOBCAP_PERCENTAGE 100,
CHUNK_TICK_DISTANCE 10} (= `DynamicConfig.defaultDynamicValues` over `DynamicSetting.getDefaultValue`
for MOBCAP_PERCENTAGE=100 / CHUNK_TICK_DISTANCE=10, constructor arg 5 of `DynamicSetting.<init>`);
all 7 `dynamic-settings` rows (= `DynamicConfig.defaultSettings`: CHUNK_TICK_DISTANCE 10/6/1/15,
MOBCAP_PERCENTAGE 100/50/10/15, SIMULATION_DISTANCE 10/6/1/15, CHUNK_TICK_DISTANCE 6/2/1/15,
MOBCAP_PERCENTAGE 50/30/10/15, SIMULATION_DISTANCE 6/2/1/15, VIEW_DISTANCE 10/5/1/150);
`mob-spawning.categories` 7 rows (= `MobSpawnConfig.defaultCategories` over `MobCategory.values()`
minus MISC with `IMobCategory.getOriginalCapacity` = vanilla 70/10/15/5/5/5/20, spawn-interval
`isPersistent ? 400 : 1`, despawn distance vanilla 128/128/128/128/128/128/64); `additional-capacity` 32;
`commands.*` (status/mobcaps true; colors dark_aqua/green/aqua = `CommandConfig.default*Color`);
`activation-range.excluded-entity-types` {HOPPER_MINECART, WARDEN, GHAST}; the 9
`defaultActivationTypes` (only water differs); `default-activation-type` 16/20/-1/false/false.

Dead-key re-verification at HEAD (2026-12-14 fix still holds):

```sh
cd /tmp/scj
for k in prevent-enderpearl-chunkloading chunk-tick-distance-affects-random-ticks happy-ghasts skip-non-immune; do
  printf "%-42s %s\n" "$k" "$(grep -rl -- "$k" me/wesley1808 | head -1)"; done
```

→ only `skip-non-immune` exists in the jar; both removed upstream-only keys and `happy-ghasts` are
absent. A key-set check of the shipped YAML against all 63 `ConfKey` literals (plus nested
multi-field keys) found no unknown pack keys.

Why (documented): `overrides/config/servercore/config.yml:3-8` header, commit `aacef75` message
("replace shipped (near-default) config with upstream OPTIMIZED.md preset for both files ... all
five optimizations on, dynamic settings enabled, breeding caps, mob-spawning categories with enforced
caps, activation-range on"), `research/power-balance.md#config-audit-2026-12-13`, and the 2026-12-14
audit table (`research/archive/audits-2026-12.md:229`).

---

## 5. ModernFix 5.28.0 — 2 real overrides; stale comment header

```sh
cd /tmp && rm -rf mfj && mkdir mfj && cd mfj
unzip -q /home/debian/.mmt/packs/modrinth-files/394ceee6751bb4139972337828d6b2fb61272a85/modernfix-neoforge-5.28.0+mc1.21.1.jar
javap -p -c org/embeddedt/modernfix/core/config/ModernFixEarlyConfig.class   # DefaultSettingMapBuilder defaults
javap -p -c org/embeddedt/modernfix/core/config/ModernFixEarlyConfig.class | grep -n "#   mixin.perf.dynamic_resources"   # default header sample
```

* Defaults are also stated in the file's own generated header: line 74
  `#  mixin.perf.dynamic_resources=false # (default)`, line 80
  `#  mixin.perf.faster_item_rendering=false # (default)`. `javap` confirms both default `false` in
  5.28.0. Both override keys exist as mixin packages (`modernfix-modernfix.mixins.json`).
* Header drift: shipped comment list = 88 options; pinned 5.28.0 generates 93. The 5 missing ones:
  `mixin.perf.climate_column_cache`, `mixin.perf.flat_climate_search` (GA, default true),
  `mixin.perf.faster_biome_lookups`, `mixin.perf.architectury_event_dispatch`,
  `mixin.perf.background_system_info` (the last three carry `@RequiresFeatureLevel(BETA)` in their
  `package-info.class`). ModernFix 5.27.27 (`run/mod-upgrade-followup.lDr2lj/held-fresh-staff-aim/client/mods/modernfix-neoforge-5.27.27+mc1.21.1.jar`)
  has 158 mixin entries and none of those 5 → the shipped header predates 5.28.0. Cosmetic only; a
  fresh boot regenerates the header and adds 5 `# (overridden for mod compat)` markers
  (chunk_deadlock, paper_chunk_patches, cache_strongholds, faster_ingredients, release_protochunks)
  which are mod-internal (`/var/opencode-tmp/server-test-030/config/modernfix-mixins.properties`,
  same diff on the client instance copy).
* History: `b293e3f` imported the file with 3 override lines; `1b28abc` deleted the no-op
  `mixin.perf.ingredient_item_deduplication=true` (default true) leaving 2 lines (110, 111).

Why (documented): `research/archive/dec-2026-audits.md:740-743` (`dynamic_resources` deliberate),
`:1891-1894` (`faster_item_rendering` is GUI visual-only and needs visual smoke),
`research/archive/dec-2026-audits.md#owner-decisions-2026-12-18` + `docs/work-order.md` W-69
(keep, verify in next client smoke, disable if items look flat/invisible),
`research/power-balance.md#config-audit-2026-12-13` (MC-Optimization-Guide list).

---

## 6. Mixin Helper 1.1.2 — 1 blacklist entry

```sh
cd /tmp && rm -rf mhj && mkdir mhj && cd mhj && unzip -q /home/debian/.t3/projects/mineaeronatics/run/candidate-intake/artifacts/mixinhelper-1.1.2.jar
javap -p -c net/tysontheember/mixinhelper/MixinHelperConfig.class
javap -p -c 'net/tysontheember/mixinhelper/MixinHelperConfig$BlacklistConfig.class'
cd /tmp && rm -rf ymj && mkdir ymj && cd ymj && unzip -q /home/debian/.t3/projects/mineaeronatics/run/candidate-intake/artifacts/yammo-1.0.6.jar
find . -name "DataFixersMixin.class"
```

* `MixinHelperConfig.<init>`: `enabled=true`; `BlacklistConfig` lists all empty. `load()` parses via
  `Gson.fromJson` so omitted sections (warning, priorities, methodRemovals, audit, debug, guardrails)
  fall back to constructor defaults — the shipped 2-key JSON is a partial override, not stale.
* The entry `com.judiraal.yammo.mixin.minecraft.DataFixersMixin` exists in pinned
  `yammo-1.0.6.jar` (`com/judiraal/yammo/mixin/minecraft/DataFixersMixin.class`).

Why (documented, single source): commit `18ddc68` message — "config blacklists YAMO's
DataFixersMixin for the yamo#1 lazy-DFU/ClientTickEvent.Pre config conflict (verified applied in the
boot log)". No other repo doc records it (searched `docs/`, `research/`, `CHANGELOG.md`,
`licenses/` for `DataFixersMixin` / `yamo#1`: no hits).

---

## 7. YAMO 1.0.6 — 1 change (`autoStructureUpgrade=false`)

```sh
cd /tmp/ymj && javap -p -c com/judiraal/yammo/YammoConfig.class
javap -p -c com/judiraal/yammo/Yammo.class        # ModConfig.Type.COMMON → yammo-common.toml
```

Defaults from `YammoConfig.<init>` (`ModConfigSpec.Builder.define(name, default)`):

| key | default | pack |
| --- | --- | --- |
| lazyDFU | true | true |
| autoStructureUpgrade | **true** | **false** |
| asyncStructureUpgrade | false | false |
| displayStructureUpgradeMessage | true | true |
| fixMemoryIssues | true | true |
| removeFunctionDatapacks | [] | [] |

The 2026-12-14 boot-generated `server-test-030` and `client-test-029` copies (before the pack shipped
this file on 2026-12-16) both show `autoStructureUpgrade = true` and are otherwise identical to the
shipped file — independent confirmation of the default. Note this contradicts the task hint that
yammo-common.toml is "likely 0 tuned": it has exactly 1 tuned value.

Why (documented): `research/archive/snapshots-2026-12.md#client-smoke-fixes-configs-backported-spellbooks-2026-12-16`
(lines 1085-1094: gate stops the synchronous "15,305 structures" join scan; jar analysis in
`StructureTemplateCache`), `research/archive/dec-2026-audits.md:1416-1421` and `:1988`, commit
`8652924` message ("ship quark/yammo configs with YAMO auto structure scan disabled").

---

## Open questions / follow-ups (not changed here)

1. **spark `useOsTmpDir` is dead as a config key** in pinned 1.10.124. Decide whether to add
   `-Dspark.useOsTmpDir=true` to JVM args (server start script + client instance args) or drop the
   line from `spark/config.json`.
2. **ModernFix header drift**: consider letting a fresh boot regenerate
   `overrides/config/modernfix-mixins.properties` (would add the 5 missing 5.28.0 option comments
   and the 5 mod-compat markers) so config editors see the current option list. No functional effect.
3. **ServerCore `skip-non-immune=false`** keeps the jar default rather than the upstream preset's
   `true`; the reason recorded in `1b28abc` is "add boot-generated skip-non-immune=false" (schema
   completeness), not a performance decision. If the pack wants the preset's extra 1/4 tick skip it
   is a one-line choice; currently no recorded rationale beyond matching the boot default.
4. **APT feature set**: only the 6 files above are shipped; `core.cfg`, `arrows.cfg`, `player_*`,
   `ai_throttle.cfg`, `chunk_gen_throttle.cfg`, `monitoring.cfg` remain at jar defaults (AI throttle,
   chunk-gen throttle, monitoring and client AFK default DISABLED; arrows/protective AUTO). That was
   the stated 2026-12-16 scope ("Kept arrows and the protective features") — no action proposed.
5. **Doc drift** to fix in a later docs pass (not this read-only seam):
   `research/power-balance.md#config-audit-2026-12-13` (spark "no shipped overrides"; ModernFix
   `ingredient_item_deduplication`), and `docs/work-order.md` W-20's title ("Chunksmith tuned
   throttle values" — body and config show 5.1.1 defaults).
6. **Verification limits**: no player-present / TPS / memory measurement for any of these knobs in
   this audit. ServerCore dynamic settings will override `server.properties` distances inside their
   min/max bands; not exercised here.
