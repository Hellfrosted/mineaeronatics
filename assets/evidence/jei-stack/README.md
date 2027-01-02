# JEI recipe-viewer stack evaluation (JEI + add-ons + JEIOptimizer)

Date: 2027-01-02. Pack base: `main` at `563a350e` (589 client / 542 server refs,
EMI 1.1.24 + TMRV 0.9.4 + EMI add-ons + REMI, Aether chain removed).

Status: candidate build + singleplayer A/B/B/A + dedicated-server boot evidence complete;
multiplayer headless client join was blocked by host contention (see Multiplayer section).

## Scope

Evaluate whether a JEI-based recipe-viewer stack (JEI 19.76.1.484, JEI add-ons that replace
EMI-only coverage, and JEI optimization mods/config) is genuinely better than the current
EMI 1.1.24 + TMRV 0.9.4 stack in singleplayer and multiplayer. Candidate changes are confined
to the viewer stack; EMI/`mineaero-core` are not modified.

## Audit: current viewer stack (main)

- EMI 1.1.24+1.21.1 (`emi`, CLIENT) plus add-ons `emi-create-schematics` 1.1.1,
  `emi-ores` 1.3, `emi-recipe-sharing` 1.0.4, `emiffect` 2.1.6, `reliable-emi` (REMI) 4.10.0,
  and `extra-mod-integrations` 1.0.3 (hard-requires EMI).
- TMRV 0.9.4 (`toomanyrecipeviewers-0.9.4-mc.21.1.jar`, external allowed-host pin, OSL-3.0)
  bridges JEI API to EMI and supplies the `jei` mod id to JEI-dependent mods already in the
  pack: `as_jei_fix`, `sophisticated_jei_index`, `just-enough-professions-jep`,
  `just-enough-resources-jer`, `crafting-station-jei-edition-updated`,
  `create-aeronautics-covers`.
- `mezzconfig` 0.7.6 is already pinned (TMRV/JEI dependency).

## Audit: JEI and add-on candidates (1.21.1 NeoForge)

| Mod | Version | License | Side | Role / verdict |
|---|---|---|---|---|
| JEI | 19.76.1.484 (release, 2026-11-29, Modrinth `u6dRKJwZ` `Eynzc0hl`, 7,104,181 B, SHA-1 `fddcd847…`) | MIT | client optional / server optional (mods.toml BOTH, `displayTest=IGNORE_SERVER_VERSION`) | Latest 1.21.1 NeoForge release; requires MezzConfig `[0.6.10,1.0.0)` (0.7.6 satisfies) and NeoForge `[21.1.238,)` (pack 21.1.269). **Include.** |
| MezzConfig | 0.7.6 (Modrinth `7tEfOcA7` `SRjy4ICI`) | MIT | BOTH | Already in pack; required by JEI. Keep. |
| Just Enough Recipe Sharing (JERS) | 1.21.1-1.0.3 (Modrinth `NBckKpmw` `92TSq8fW`, 69,246 B) | MIT | client+server required; requires JEI `[19.27.0.336,)` | Replaces `emi-recipe-sharing`. **Include.** |
| Just Enough Effect Descriptions (JEED) | 1.21-2.3.6 (Modrinth `EO27GKs1` `v3C29Jz9`, 166,848 B) | Modrinth label ARR; mods.toml `GLP3`; embedded LICENSE `code: GLP3, Assets: ARR` | client required / server unsupported | Replaces `emiffect` (its description source). Unmodified Modrinth platform reference, not rehosted. **Include.** |
| JEIOptimizer | 1.2.3-19.76 (Modrinth `GRvMb5oF` `EaulIFkA` 26,844 B; CurseForge file 10038535, same 26,844 B) | ARR (Modrinth + mods.toml; GitHub source repo has no license file) | client required / server unsupported | Unmodified Modrinth platform reference, not rehosted. **Include**; see analysis below. |
| JEI / REI / EMI WorldGen | 1.4.5+neoforge-1.21.1 (Modrinth `YYrsrQ6q`) | GPL-3.0-only | client required / server optional | Not needed: `jeresources` 1.6.0.66 (already in pack, JEI-dependent) already provides world-gen/ore information; adding a second ore-gen page is redundant. |
| JEI Trim Hider | 1.1.0 | ARR | client | Rejected: ARR; hides decorative trim recipes (changes coverage, not a parity replacement). |
| Distraction Free Recipes | 2.0.0 | custom Tonis-MMC | client | Rejected: UI auto-hide preference, not a memory/perf win or parity feature. |
| JEI Enhancements / JEI Crafting Tree / Create JEI Compat | 1.1.0 / 1.0.0 / 1.0.3 | LGPL-3.0+ / MIT / MIT | client | Optional UX extras, not EMI-coverage replacements; kept out to keep the stack minimal. |

No JEI equivalent was found for `emi-create-schematics` (adds Create clipboard schematic items
to EMI favourites); this is a documented coverage loss.

## Audit: JEIOptimizer 1.2.3-19.76

- Availability: Modrinth project `GRvMb5oF` version `EaulIFkA` (2026-12-04, 26,844 B) and
  CurseForge project 1570444 file 10038535 (2026-12-04, 26,844 B); the 1.21.1 NeoForge file is
  the same build on both platforms. Modrinth page notes future updates move to CurseForge.
- Source/trust: public source at `github.com/bigenergy/JEIOptimizer` (no license file → ARR);
  jar is 26 classes, mixin-only, no networking, no file/cache IO, no async recipe reload.
- Dependencies: NeoForge `[21,)`, Minecraft `[1.21.1,1.22)`, JEI `[19.76.0,)` client side.
- What it actually does (verified from source and `javap` against JEI 19.76.1.484):
  - `ElementSearchMixin` (default `filter.mode = PARALLEL_FULL`): redirects the
    `rebuildSearchIndex` calls in `ElementSearch.<init>` and rebuilds each prefix storage
    (`@`, `#`, `$`, ...) across a ForkJoinPool with the caller's context classloader; the
    tooltip prefix `$` stays on the calling thread; results are inserted in the parser's own
    order and `updateCombinedSearchables()` runs afterwards. Search behaviour is preserved.
  - `AnvilHelperMixin`, `ItemCombinerMenuMixin`, `GrindstoneMenuMixin`, `GrindstoneResultMixin`
    with `MenuUpdateGuard` (default `recipes.skip_redundant_menu_updates = true`): suppress
    redundant per-slot recipe recalculation while JEI drives its hidden anvil/grindstone menu
    and recalculate once after both slots are set; guarded to JEI's own menu instance only.
  - `PluginCallerMixin` + `RecipeManagerInternalMixin`: optional parallel plugin phases
    (`plugins.parallel_phases`, default empty/disabled; author warns plugin code is not
    thread-safe and saw theurgy/ars_nouveau/compactmachines crash). Kept disabled.
  - `AnvilRecipeMakerMixin` / `GrindstoneRecipeMakerMixin`: optional skip of generated
    enchant/repair entries (`recipes.skip_generated_enchantment_recipes=false`,
    `recipes.skip_generated_repair_recipes=false`); kept off (no recipe loss).
  - `plugins.parallel_creative_tabs` is a no-op on this JEI version (config comment).
- All mixin targets exist in JEI 19.76.1.484 (`ElementSearch.<init>` invokes
  `rebuildSearchIndex` at offset 150; `PluginCaller.callOnPlugins`, `RecipeManagerInternal.addRecipes`,
  `AnvilHelper.setAnvilMenu`, `AnvilRecipeMaker.getBookEnchantmentRecipes/getRepairRecipes`,
  `GrindstoneRecipeMaker.getDisenchantRecipes/getRepairRecipes`,
  `RecipeHelper.getGrindstoneResult` all present). Mixin config `defaultRequire=1` applies to the
  `ElementSearchMixin` redirect/inject; other injections use `require=0`.
- Dedicated server: mod is client-only (Modrinth server unsupported; mods.toml JEI dep side
  CLIENT; mixins client-only apart from two vanilla `slotsChanged` injects guarded by a null
  guard). Excluded from the server manifest by Pakku.

## Candidate changes

- Remove `emi`, `emi-create-schematics`, `emi-ores`, `emi-recipe-sharing`, `emiffect`,
  `extra-mod-integrations`, `reliable-emi`; remove TMRV external pin and the TMRV/EXMI config
  overrides (`overrides/config/exmi/enable_config.json`, `overrides/config/tmrv_plugins.json5`,
  `modrinth-overrides/config/tmrv_plugins.json5`).
- Add `jei` (BOTH), `just-enough-recipe-sharing` (BOTH),
  `just-enough-effect-descriptions-jeed` (CLIENT), `jeioptimizer` (CLIENT).
- Keep JEI-dependent add-ons (`as_jei_fix`, `sophisticated_jei_index`,
  `just-enough-professions-jep`, `just-enough-resources-jer`,
  `crafting-station-jei-edition-updated`, `create-aeronautics-covers`) and `mezzconfig`.
- Update `overrides/config/mods_optimizer/mods-database-override.json` (drop removed mods,
  keep `jei` BOTH-side) and `pakku/full-source/overrides.sha256`.
- Credits/notices updated in `licenses/CREDITS-AND-TERMS.md` and
  `licenses/OVERRIDE-NOTICES.md`.

## Build verification

- `luajit tools/packtools.lua check --self-test && luajit tools/packtools.lua check`:
  pending final evidence.
- Pair export via `tools/build-pakku.sh` (Pakku 1.5.0): client 585 files / server 537 files
  (from 589 / 542).

## Multiplayer (dedicated server on own port 25601)

Dedicated server built from the candidate `server.mrpack` (537 files + 4 embedded overrides,
NeoForge 21.1.269, Java 21, `-Xms6G -Xmx6G`, own dedicated-server dir,
port 25601, online-mode=false, prebuilt w90 world restored fresh, view 6 / simulation 4,
`max-tick-time=-1` after an earlier watchdog crash under host load). Server logs:
the local jei-stack logs (`BMP2-server.log`, `BMP3-server.log`).

- **Server boots cleanly with the JEI stack**: `Done (104.0s)` (BMP3, low host load) and
  `Done (202.3s)` / `Done (187.5s)` (BMP/BMP2, host load average 30-75). JEI 19.76.1.484,
  MezzConfig 0.7.6, JERS 1.0.3, JER 1.6.0.66, JEP 4.0.5, as_jei_fix 1.0.3,
  sophisticated_jei_index 1.2.5, crafting-station-jei-edition-updated 2.2.1 and
  create-aeronautics-covers 1.0.1 all load on the dedicated server; `Easy Mob Farm` reports
  `Just Enough Items mod with id 'jei' loaded: true`. No JEI/JEIOptimizer/JEED/JERS
  server-side error or classpath failure; JEIOptimizer and JEED are client-only and correctly
  absent from the server manifest. Only pre-existing warnings: Mods Optimizer `Found no valid
  modId` for `highlight-neoforge-1.21-3.0.0.jar` and
  `createlightworks-neoforge-1.21.1-1.3.1.jar` (same in both arms) and a mixin warning for
  `com.refinedmods.refinedstorage.integration.jei.IngredientTracker` (Refined Storage optional
  JEI integration; benign).
- **Headless quickPlayMultiplayer client join was not completed in this run window**: the
  host was running other agents' heavy JVMs (load average 30-75, 8-12 GB JVMs, 4.6 GB swap
  used). In BMP the client took 17.5 min to reach `ConnectScreen` and the server (5 GB heap,
  watchdog on) had already crashed at 02:04:06; in BMP2 the 3 GB server OOM'd at 02:24:45
  while the client was still loading resources; in BMP3 (6 GB server, watchdog off) the server
  booted in 104 s and stayed up with no crash, but the client was still in resource reload
  when the 24 min command timeout killed the run. No JEI-related client or server error was
  logged in any arm; the connection failures were `Connection refused` after server
  OOM/watchdog exit or timeout kills, not JEI failures. Multiplayer client join + in-game JEI
  recipe sync remains to be verified on a quiet host.

## JEI config tuning levers (defaults from generated `config/jei/client/default/jei-client.ini`)

- `[search] tooltipSearchMode = ENABLED` (default): JEI builds tooltip search strings for all
  33,350 ingredients at filter build; this is the dominant single-threaded prefix (`$`) and
  the main reason `ElementSearch` takes ~14-16 s. Setting it to `REQUIRE_PREFIX` (search
  tooltips with `$`) or `DISABLED` should cut filter build time and index memory; not shipped
  here because it was not measured before the run window closed (candidate lever, low risk).
- `modNameSearchMode = REQUIRE_PREFIX`, `tagSearchMode = REQUIRE_PREFIX`,
  `colorSearchMode/resourceLocationSearchMode/creativeTabSearchMode = DISABLED`,
  `searchAdvancedTooltips = false`, `searchModIds = true`, `searchModAliases = true`,
  `searchShortModNames = false`, `searchIngredientAliases = true`,
  `searchCompletionEnabled = false` — further index levers if search coverage can be reduced.
- `config/jeioptimizer-client.toml`: `filter.mode = PARALLEL_FULL` (default),
  `worker_count = 0` (auto = cores-2, 8 workers observed on this 10-core host),
  `plugins.parallel_phases = []` (recommended off; author saw theurgy/ars_nouveau/
  compactmachines plugin crashes), `recipes.skip_generated_enchantment_recipes = false`,
  `recipes.skip_generated_repair_recipes = false` (keep off: removing entries is recipe loss),
  `recipes.skip_redundant_menu_updates = true` (transparent; default).
- MezzConfig `mezz_config/client/default/settings.ini` has `fileWatcher.enabled = true`
  (default; config hot-reload watcher, negligible).

## JEIOptimizer and similar optimization mods — verdicts

- **JEIOptimizer 1.2.3-19.76 (Modrinth `GRvMb5oF` `EaulIFkA` / CurseForge 1570444 file
  10038535, 26,844 B, ARR)**: verified available for 1.21.1 NeoForge, source-inspected
  (`github.com/bigenergy/JEIOptimizer`, 26 classes, mixin-only, no IO/network/cache, no recipe
  loss at defaults), all mixin targets present in JEI 19.76.1.484, dedicated-server safe
  (client-only). It boots, loads and runs in the candidate (`[JEIOptimizer] Started
  ForkJoinPool with 8 workers`; `ElementSearch built — 33350 infos × 7 prefixes in
  13940-15914 ms`). **Measured benefit: none that we could confirm** — the sequential bare-JEI
  arm C took 14.46 s for the whole `Registering Runtime: jei:neoforge_gui` phase vs 14.98 s
  (B1) / 17.12 s (B2) with JEIOptimizer, because the `$` tooltip prefix stays on the calling
  thread; live-heap counts are identical to bare JEI (no caching). It is safe and small, but
  adds no measurable memory or join-time win on this pack as configured. Include only as a
  harmless join-time experiment; do not claim a benefit. ARR: referenced unmodified from
  Modrinth CDN, not rehosted/mirrored.
- **JEI Trim Hider 1.1.0 (Modrinth `mgJmej0q`, ARR)**: rejected — ARR; hides decorative trim
  recipes (coverage reduction, not a parity replacement).
- **Distraction Free Recipes 2.0.0 (`LicenseRef-Tonis-MMC-License`)**: rejected — UI auto-hide
  preference, no memory/join win, changes UX.
- **JEI / REI / EMI WorldGen 1.4.5 (GPL-3.0-only)**: rejected as redundant — `jeresources`
  1.6.0.66 already ships in the pack and covers world-gen/ore/mob/dungeon information.
- **JEI Enhancements 1.1.0, JEI Crafting Tree 1.0.0, Create JEI Compat 1.0.3,
  JEI Integration Reborn 1.0.2, JEI Bookmark Sync 1.0.0, Just Enough Serverless Recipes
  1.2.1**: optional UX/network extras, not viewer-coverage or optimization replacements;
  kept out to keep the stack minimal.

## Recommendation

The JEI stack is **bootable and marginally competitive**: ~65 MiB (1.5%) lower live histogram
and post-hist heap than the EMI+TMRV stack in singleplayer (4.357 vs 4.420 GiB; 4746 vs
4802 MiB), ~40-70 s earlier viewer readiness (JEI 1.267 min vs EMI reload 142.7-147.7 s after
join), and a clean dedicated-server boot. It is **not a decisive memory win** (bare JEI saves
~0.12 GiB; the JEI add-ons consume ~63 MiB of that) and it costs EMI-only coverage:
`emi-create-schematics` (Create clipboard schematic -> EMI favourites; no JEI equivalent found),
Extra Mod Integrations recipe categories, REMI stack grouping/creative-tab/tag-page features,
and the `garnished:jei_plugin` duplicate-UID error drops Garnished JEI categories/recipes.
JEIOptimizer does not add a measurable win on this pack. Recommendation: keep EMI+TMRV if
feature parity is the priority; take this JEI candidate only if the ~1.5% live-heap and
startup-time gains outweigh the lost integrations, and verify the multiplayer client join on a
quiet host before release.

## Benchmark method

Local headless Xvfb quickPlay harness (own client dir the local jei-stack client dir,
own dedicated-server dir, own port 25601; never touches the AMP server or LAN hosts), Java 21,
8 GB Aikar G1 + `-XX:G1HeapRegionSize=4M`, software GL, prebuilt w90 world restored fresh per
arm, client mods synced exactly from the built `client.mrpack` (585+4 embedded for main,
581+4 for JEI), tracked overrides extracted from each mrpack, viewer configs/caches cleaned
before every arm. Each arm is wrapped in `python3 /tmp/heavy-jvm.py --lock-file
run/candidate-intake/.runtime.lock -- ...` (shared
runtime lock + 11 GiB gate). Measurements: `jcmd GC.class_histogram` total live bytes/instances,
`GC.heap_info` after the histogram, process RSS/HWM, GC log, and JEI/EMI log timings.
Singleplayer arms settle 200 s after join before measuring (same point as the earlier
`emi-options` C arm); the viewer-ready timestamp is recorded separately.

## Singleplayer results (A/B/B/A)

| Arm | Pack | Mods (client) | Joined s | Viewer ready s | Histogram live | Post-hist heap | RSS | ItemEmiStack / ItemStack | PatchedDataComponentMap | BlockState |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | main (EMI + TMRV + add-ons + REMI) | 585+4 | 373.7 | 519.9 (EMI reload 142.7 s) | 4.429 GiB | 4959 MiB | 14.77 GB | 118.8 / 109.1 MiB | 50.6 MiB | 413.3 MiB |
| B1 | JEI candidate (settled only 20 s after viewer ready) | 581+4 | 381.2 | 464.8 (JEI 1.305 min) | 5.454 GiB* | 6339 MiB* | 14.83 GB | 0 / 132.8 MiB | 61.3 MiB | 413.3 MiB |
| B2 | JEI candidate (settled 200 s after join) | 581+4 | 421.2 | 500.0 (JEI 1.267 min) | 4.357 GiB | 4746 MiB | 14.61 GB | 0 / 132.8 MiB | 61.3 MiB | 413.3 MiB |
| A2 | main (settled 200 s after join) | 585+4 | 393.3 | 541.0 (EMI reload 147.7 s) | 4.420 GiB | 4802 MiB | 14.53 GB | 118.8 / 109.1 MiB | 50.6 MiB | 413.3 MiB |
| C (prior audit) | JEI 19.76.1.484 bare (no JEI add-ons) | 578 | 375.8 | 575.8 (JEI 1.168 min) | 4.294 GiB | 4620 MiB | 15.21 GB | 0 / 132.2 MiB | 61.0 MiB | 413.3 MiB |

\* B1 is not a valid settled comparison: it was measured 20 s after JEI finished starting
(~103 s after join) while the client was still processing join packets and ModernFix's dynamic
model bakery held a transient model-bake working set (BakedQuad 251.9 vs 91.7 MiB,
ModelResourceLocation 107.0 vs 17.6 MiB, extra `[I`/`[B`/`Object[]` arrays). The B1-B2
difference (1.10 GiB) is entirely that transient join-time state; JEI/optimizer class counts
are identical between B1 and B2 (NormalizedTypedItemStack 404,645, MatchBuckets 305,322,
ListElementInfo 33,351).

### Singleplayer findings

- **JEI candidate saves ~65 MiB live histogram vs EMI+TMRV** (B2 4.357 vs A2 4.420 GiB;
  A1 4.429 GiB; 0.063-0.072 GiB, ~1.5%). Post-hist heap 4746 vs 4802 MiB (-56 MiB).
  RSS is within software-GL noise (14.61 vs 14.53 GB).
- **Viewer ready is ~40-70 s earlier with JEI** (JEI 1.267 min startup vs EMI reload
  142.7-147.7 s after join).
- **JEI itself is memory-neutral vs no viewer** (prior audit C 4.294 vs D 4.292 GiB);
  the JEI add-ons + optimizer in this candidate add only ~63 MiB over bare JEI
  (B2 4.357 vs C 4.294 GiB), and JEI object counts stay small: NormalizedTypedItemStack
  9.3 MiB, MatchBuckets 7.0 MiB, NormalizedTypedItem 3.8 MiB, RecipeIngredientSupplier$FocusLink$Slot
  2.1 MiB, ListElementInfo/ListElement ~2.4 MiB, AnvilRecipe 0.8 MiB (mezz.jei total ~26.8 MiB).
- **JEIOptimizer's parallel ElementSearch did not shorten the filter build measurably**:
  B2 logged `ElementSearch built — 33350 infos × 7 prefixes in 15914 ms (mode=PARALLEL_FULL)`
  inside `Registering Runtime: jei:neoforge_gui 17.12 s`; B1 13.94 s inside 14.98 s. The prior
  bare-JEI C arm (vanilla sequential ElementSearch, no optimizer) took 14.46 s for the whole
  `Registering Runtime: jei:neoforge_gui` phase. The dominant prefix is the tooltip prefix `$`
  (JEI default `tooltipSearchMode = ENABLED`), which JEIOptimizer deliberately keeps on the
  calling thread (it fires `ItemTooltipEvent`), so the parallel prefixes do not move the wall
  time on this pack. JEIOptimizer adds no live-heap saving either (no caching; mixin-only).
- JEI plugin errors/warnings in the candidate: `garnished:jei_plugin` throws
  `IllegalArgumentException: Tried to register a recipe type "RecipeType[uid=garnished:freezing...]"
  but there is already one registered with the same UID` during `Registering categories`
  (caught by JEI; Garnished JEI categories/recipes from that plugin are missing); loconautics
  mixes target missing old JEI classes (`RecipeTransferButton`, `IngredientGrid` warnings only);
  Mods Optimizer reports `Found no valid modId` for `highlight-neoforge-1.21-3.0.0.jar` and
  `createlightworks-neoforge-1.21.1-1.3.1.jar` (same in both arms).
