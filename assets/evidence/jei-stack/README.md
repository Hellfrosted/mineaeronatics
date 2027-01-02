# JEI recipe-viewer stack evaluation (JEI + add-ons + JEIOptimizer)

Date: 2027-01-02. Pack base: `main` at `563a350e` (589 client / 542 server refs,
EMI 1.1.24 + TMRV 0.9.4 + EMI add-ons + REMI, Aether chain removed).

Status: candidate build + singleplayer A/B/B/A + dedicated-server boot + JEI config-lever
A/B + Garnished plugin audit + multiplayer headless client join verification complete.
Multiplayer result is a **blocker**: JEI loads but the client is kicked `Timed out` during
JEI's synchronous startup (see Multiplayer section).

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
  16 passed, 0 failed; `luajit tools/packtools.lua validate-pack`: export pins and override
  checksums valid (re-run after this evidence update; no pack manifest/override changes).
- Pair export via `tools/build-pakku.sh` (Pakku 1.5.0): client 585 files / server 537 files
  (from 589 / 542).

## Multiplayer (dedicated server on own port 25601)

Dedicated server built from the candidate `server.mrpack` (537 files + 4 embedded overrides,
NeoForge 21.1.269, Java 21, own dedicated-server dir, port 25601, online-mode=false,
prebuilt w90 world restored fresh, view 6 / simulation 4, `max-tick-time=-1`), headless Xvfb
client launched with `--quickPlayMultiplayer 127.0.0.1:25601`.

### Dedicated-server result (BMP10, quiet host)

- **Server boots cleanly with the JEI stack**: `Done (100.15s)` (BMP10; BMP9 102.5s,
  BMP7 104.8s, BMP3 104.0s). JEI 19.76.1.484, MezzConfig 0.7.6, JERS 1.0.3, JER 1.6.0.66,
  JEP 4.0.5, as_jei_fix 1.0.3, sophisticated_jei_index 1.2.5,
  crafting-station-jei-edition-updated 2.2.1, create-aeronautics-covers 1.0.1 and Garnished
  2.1.9.2 all load on the dedicated server; `Easy Mob Farm` reports
  `Just Enough Items mod with id 'jei' loaded: true`. **No JEI/JEIOptimizer/JEED/JERS
  server-side error or classloading failure** (JEIOptimizer and JEED are client-only and
  correctly absent from the server manifest). Only pre-existing warnings: Mods Optimizer
  `Found no valid modId` for `highlight-neoforge-1.21-3.0.0.jar` and
  `createlightworks-neoforge-1.21.1-1.3.1.jar`, a mixin warning for
  `com.refinedmods.refinedstorage.integration.jei.IngredientTracker`, and the usual
  pre-existing attachment/loot-table warnings.
- **Clean stop**: `stop` sent on stdin; server logged `Stopping server` / `Saving worlds` /
  `ThreadedAnvilChunkStorage ... All chunks are saved` (23 clean-stop lines) and exited
  `rc=0` (BMP10 and BMP9). Port 25601 closed after stop.

### Multiplayer client join: JEI loads but is kicked `Timed out` during startup (blocker)

Harness-only adjustments needed to get the headless MP client as far as login on this
23 GiB host (all scratch client/server-local, **not** pack changes): reduced initial heaps
(client `-Xms3G -Xmx6G`, server `-Xms2G -Xmx4G`; 8 GB Xms + AlwaysPreTouch thrashed swap),
scratch `client/options.txt` `menuBackgroundBlurriness:0` + `renderDistance:8` +
`maxFps:120` (software-GL blur on ConnectScreen stalls frames), and
`server.properties white-list=false` (the restored w90 server.properties had
`white-list=true`, which rejected `PackTest` with `You are not white-listed on this server!`
in BMP7). PacketFixer `timeout=600` was tried in BMP10 (default 120); it did not prevent the
kick, so PacketFixer's keepalive mixin is not effective on this NeoForge build.

Measured MP runs (all on the candidate JEI client, same server.mrpack):

| Run | Result |
|---|---|
| BMP4/BMP5/BMP6 | Client stalled in resource reload/atlas + ConnectScreen under host swap thrash (load 30-70); no connection attempt. Same stall hit the EMI+TMRV arm on this host. |
| BMP7 | Client reached `Connecting to 127.0.0.1, 25601` at 10:11:38; server rejected `PackTest`: `You are not white-listed on this server!` (white-list=true). |
| BMP8 | Client connected 10:34:27, entered configuration, then `Client disconnected with reason: Timed out` after 5 min (host memory pressure; 8 GB client + 5 GB server). |
| BMP9 | Client joined (`PackTest joined the game` 11:02:19), JEI loaded in multiplayer (`ElementSearch built — 33348 infos × 7 prefixes in 15039 ms`; `Starting JEI took 1.211 minutes`), but server logged `PackTest lost connection: Timed out` at 11:03:02 — 43 s after join and 34 s into JEI's synchronous startup. Client logged `Stopping JEI` at 11:03:49. |
| BMP10 | Client joined at 273.7 s (`PackTest joined the game` 11:31:56), JEI loaded (`ElementSearch built — 33348 infos × 7 prefixes in 14555 ms`; `Starting JEI took 1.337 minutes`), but server logged `PackTest lost connection: Timed out` at 11:32:34 — 38 s after join while JEI was still starting on the render thread. Client logged `Stopping JEI` at 11:33:29. Client measured post-kick: histogram 3.764 GiB (82,304,021 inst), post-hist heap 3926 MiB, RSS 10.49 GB, HWM 11.32 GB — **not** a settled in-game value (world unloaded + JEI stopped before measurement). |

**Cause / impact**: JEI 19.76.1.484 starts synchronously on the client render thread on
`RecipesUpdatedEvent`; on this 38k-recipe pack that takes 55-80 s (`Starting JEI took
1.211-1.337 min` in MP; 55.1-76.0 s in SP). Vanilla `ServerCommonPacketListenerImpl`
keepalive disconnects a client that cannot answer within ~15 s (observed kick 38-43 s after
join, during JEI startup). The client therefore cannot stay connected long enough for JEI to
finish and enter the world; no in-game multiplayer recipe/plugin sync, search, bookmark or
crafting smoke could be completed (the KubeJS JEI probe never ran: JEI runtime became
available only as the client was being disconnected). The same KubeJS probe passed all
checks in singleplayer (E1/R1b/D1 above: 193 recipe types/categories, 23,694 crafting
recipes, 32,400 item stacks, search, bookmark, crafting layout/catalysts, recipe-transfer
listeners). Server-side JEI is clean and stops cleanly, so the blocker is the client's
blocking startup vs server keepalive, not a server classloading error.

Cross-check: the main/EMI+TMRV stack on the same host (EMI reload runs on a background
`ReloadWorker`) completed a dedicated-server MP join in the other agent's optMP run
(`PackTest joined the game` 11:20:57 and stayed connected), so this is a JEI-candidate
multiplayer blocker rather than a host/network failure.

**Multiplayer verdict**: JEI candidate **fails multiplayer join** on this pack as configured
(client kicked `Timed out` during synchronous JEI startup). Fixing it would require a
non-blocking/async JEI startup or a server keepalive extension (not available in the
candidate; PacketFixer timeout did not take effect). Do not ship this JEI stack for
multiplayer without that fix.

## JEI config tuning levers (defaults from generated `config/jei/client/default/jei-client.ini`)

### Measured A/B/C: `[search] tooltipSearchMode` (ENABLED default vs REQUIRE_PREFIX vs DISABLED)

Same headless w90 singleplayer harness, JEI candidate client, 8 GB Aikar G1 + 4M, settled
200 s after join. Clean arms have no smoke probe; smoke arms ran the KubeJS JEI probe (its
one-shot lookups allocate ~20-35 MiB of ItemStacks/maps, so only clean arms are used for
memory comparisons).

| Arm | `tooltipSearchMode` | Probe | Joined s | Viewer ready s (JEI startup) | `ElementSearch built` | Histogram live | Post-hist heap | RSS |
|---|---|---|---:|---:|---:|---:|---:|---:|
| B2 | ENABLED (default) | clean | 421.2 | 500.0 (+78.8 s, 1.267 min) | 15,914 ms | 4.357 GiB | 4746 MiB | 14.61 GB |
| R1 | REQUIRE_PREFIX | clean | 380.5 | 457.8 (+77.3 s, 1.170 min) | 12,924 ms | 4.363 GiB | 4746 MiB | 15.17 GB |
| D1c | DISABLED | clean | 381.4 | 442.8 (+61.4 s, 55.13 s) | 761 ms | 4.330 GiB | 4673 MiB | 14.96 GB |
| E1 | ENABLED (default) | smoke | 375.5 | 453.9 (+78.4 s, 1.232 min) | 13,920 ms | 4.374 GiB* | 4762 MiB* | 15.14 GB |
| R1b | REQUIRE_PREFIX | smoke | 385.3 | 457.2 (+71.9 s, 1.167 min) | 13,565 ms | 4.391 GiB* | 4758 MiB* | 15.08 GB |
| D1 | DISABLED | smoke | 375.3 | 442.1 (+66.8 s, 59.74 s) | 677 ms | 4.373 GiB* | 4712 MiB* | 15.01 GB |

\* Probe arm: histogram includes the probe's transient allocations; compare clean arms only.
`mezz.jei` histogram total is unchanged across all arms (26.8 MiB; 1,232,577-1,232,822
instances); Lucene storage objects are tiny (693-1,064 instances) and `[B` bytes are within
+1.8 MiB (no measurable index-memory reduction).

Search/recipe smoke (KubeJS `ClientEvents.tick` probe calling the JEI 19.76 API; same client
pack, 193 recipe types / 193 categories / 32,400 item stacks / 38,588 client recipes):

| Smoke query | ENABLED (E1) | REQUIRE_PREFIX (R1b) | DISABLED (D1) |
|---|---:|---:|---:|
| `when in main hand` (unprefixed tooltip text) | 423 | 0 | 0 |
| `$when` (tooltip prefix) | 3,098 | 3,098 | 0 |
| `diamond` (name) | 145 | 140 | 140 |
| `@create` (mod-name prefix) | 7,981 | 7,981 | 7,981 |
| `#c:ingots` (tag prefix) | 0 | 0 | 0 |
| empty filter (all visible) | 31,971 | 31,971 | 31,971 |
| bookmark add/contains/remove | pass | pass | pass |
| crafting layout / catalysts / transfer listeners | present / 8 / 1 | present / 8 / 1 | present / 8 / 1 |

- **`REQUIRE_PREFIX` is not a lever: it has the same build cost and memory as `ENABLED` but
  reduces coverage.** JEI 19.76.1.484 `ElementSearch.createSearchable` only skips building a
  prefix storage when mode is `DISABLED`; `REQUIRE_PREFIX` still builds the full `$` tooltip
  index (R1/R1b `ElementSearch` 12.9-13.6 s, histogram 4.363 GiB vs 4.357 GiB, `mezz.jei`
  identical), but `CombinedSearchables` only includes `ENABLED` searchables, so unprefixed
  tooltip-text search stops working (`when in main hand`: 423 -> 0) while `$when` still works.
  Strictly worse than `ENABLED`; do not ship.
- **`DISABLED` skips the tooltip index build** (the dominant single-threaded `$` prefix):
  `ElementSearch` 15.9 s -> 0.68-0.76 s, JEI startup 1.267 min -> 55.1 s (viewer ready
  ~15-17 s earlier), clean histogram -27.7 MiB (-0.64%), post-hist heap -73 MiB (4746 -> 4673
  MiB); RSS is within software-GL noise (14.96 vs 14.61 GB). It removes tooltip search
  completely (`$when` 3,098 -> 0 and unprefixed tooltip text 423 -> 0); names, mod-prefix,
  recipes, bookmarks and crafting are unchanged. **Not shipped**: ~15 s startup and <1% heap
  do not justify losing tooltip search; document as an opt-in low-memory lever only.
- **JEIOptimizer interaction**: with `DISABLED`, JEIOptimizer's parallel prefix build finishes
  the remaining 6 prefixes in 0.68-0.76 s, confirming that ~14-16 s of the default
  `ElementSearch` time is the single-threaded `$` tooltip prefix generation (which
  JEIOptimizer intentionally keeps on the calling thread). At default `ENABLED` it still adds
  no measurable win (see verdict below).
- Other defaults: `modNameSearchMode = REQUIRE_PREFIX`, `tagSearchMode = REQUIRE_PREFIX`,
  `colorSearchMode/resourceLocationSearchMode/creativeTabSearchMode = DISABLED`,
  `searchAdvancedTooltips = false`, `searchModIds = true`, `searchModAliases = true`,
  `searchShortModNames = false`, `searchIngredientAliases = true`,
  `searchCompletionEnabled = false`.
- `config/jeioptimizer-client.toml`: `filter.mode = PARALLEL_FULL` (default),
  `worker_count = 0` (auto = cores-2, 8 workers observed on this 10-core host),
  `plugins.parallel_phases = []` (recommended off; author saw theurgy/ars_nouveau/
  compactmachines plugin crashes), `recipes.skip_generated_enchantment_recipes = false`,
  `recipes.skip_generated_repair_recipes = false` (keep off: removing entries is recipe loss),
  `recipes.skip_redundant_menu_updates = true` (transparent; default).
- MezzConfig `mezz_config/client/default/settings.ini` has `fileWatcher.enabled = true`
  (default; config hot-reload watcher, negligible).

## Garnished `garnished:jei_plugin` duplicate recipe-type UID audit

Exact log (JEI candidate, every singleplayer/multiplayer arm; caught by JEI's `PluginCaller`):

```
[me.je.li.lo.PluginCaller/]: Caught an error from mod plugin:
  class net.dakotapride.garnished.registry.JEI.GarnishedJEI garnished:jei_plugin
java.lang.IllegalArgumentException: Tried to register a recipe type
  "RecipeType[uid=garnished:freezing, recipeClass=class net.minecraft.world.item.crafting.RecipeHolder]"
  but there is already one registered with the same UID:
  RecipeType[uid=garnished:freezing, recipeClass=class net.minecraft.world.item.crafting.RecipeHolder]
  at mezz.jei.library.load.registration.RecipeCategoryRegistration.addRecipeCategories(RecipeCategoryRegistration.java:38)
  at net.dakotapride.garnished.registry.JEI.GarnishedJEI.registerCategories(GarnishedJEI.java:159)
```

Cause (decompiled `garnished-2.1.9.2+1.21.1-neoforged.jar`, CFR):

- `GarnishedJEI.loadCategories(IRecipeCategoryRegistration)` builds the 17 fan categories
  (`garnished:freezing` + 16 `<colour>_dye_blowing`) and calls
  `registration.addRecipeCategories(localCategories...)` itself (line 131), then copies them
  into `this.categories`.
- `GarnishedJEI.registerCategories(...)` then calls `this.loadCategories(registration)` **and
  calls `registration.addRecipeCategories(this.categories...)` a second time** (line 159).
  JEI 19.76.1.484 `RecipeCategoryRegistration.addRecipeCategories` rejects the first
  duplicate UID (`garnished:freezing`), so the second call throws. The first batch was already
  added and JEI's `PluginCaller` catches per-plugin exceptions without rollback.
- The bug is in Garnished, not JEI: decompiling the 1.21.1 NeoForge releases `2.1.8`,
  `2.1.9`, `2.1.9.1` and `2.1.9.2` (latest Modrinth release, `EKUHxs6i`, 2026-07-28) shows
  the same double `addRecipeCategories` call in all four. There is no newer 1.21.1 NeoForge
  build to update to, and neither JEI nor Garnished exposes a config/plugin toggle to skip the
  second call; a code patch to Garnished would be a modified rehost (out of scope for this
  unmodified platform-reference candidate).
- Same failure in the main/EMI+TMRV arm (A2): TMRV's `RecipeManager.addRecipeCategories`
  (`RecipeManager.java:668` -> `Category.setPlugin`, line 1198) throws
  `IllegalStateException` from the same second call, logged as
  `[toomanyrecipeviewers/]: [garnished:jei_plugin] registerCategories threw exception after 83ms`,
  and TMRV still logs `[garnished:jei_plugin] Loaded in 316ms`. It is therefore pre-existing
  in `main`, not a JEI-candidate regression.

Impact (measured with the KubeJS JEI API probe, E1/R1b/D1):

- 17 Garnished JEI categories **are registered** (`categories count=193 garnished=17`,
  `garnished:freezing` + all 16 dye-blowing UIDs present) and their catalysts are registered
  (`garnishedFreezingCatalysts catalysts=1`; `recipe-category-sort-order.ini` lists
  `garnished:freezing`). `Registering recipes: garnished:jei_plugin` runs without error.
- However, **Garnished fan recipes are absent from JEI**: `createRecipeLookup` returns
  `jeiRecipes=0` for `garnished:freezing` and `garnished:red_dye_blowing` while the vanilla
  client `RecipeManager` holds `35` and `42` recipes respectively (`create:crushing` control
  returns 386, so the lookup API works). JEI hides categories with no visible recipes, so
  players effectively lose the Garnished freezing/dye-blowing recipe pages; the rest of the
  pack (crafting 23,694, smelting 484, 193 recipe types) is unaffected. The error line is
  benign noise in the log, but the missing Garnished pages are a real coverage gap in the JEI
  candidate; the main/EMI+TMRV arm logs the same double-registration failure from the same
  plugin (TMRV throws `IllegalStateException` in `Category.setPlugin`), so the bug is
  pre-existing rather than JEI-candidate-specific (recipe presence in the TMRV arm was not
  re-measured in this run).
- No safe config/version fix is available in this pack; documented as a known Garnished
  upstream bug (`GarnishedJEI.registerCategories`/`loadCategories` double registration,
  present 2.1.8-2.1.9.2).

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
  thread; live-heap counts are identical to bare JEI (no caching). The config-lever A/B
  confirms this: with `tooltipSearchMode = DISABLED` the remaining 6 prefixes build in
  0.68-0.76 s, while default `ENABLED` takes 12.9-15.9 s because of the `$` tooltip prefix.
  It is safe and small, but adds no measurable memory or join-time win on this pack as
  configured. Include only as a harmless join-time experiment; do not claim a benefit. ARR:
  referenced unmodified from Modrinth CDN, not rehosted/mirrored.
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
and the `garnished:jei_plugin` duplicate-UID error (a Garnished 2.1.8-2.1.9.2 plugin bug,
present in the main/EMI+TMRV arm too) leaves its 17 JEI categories/catalysts registered but
its Garnished fan recipes absent from JEI (see the Garnished audit below). JEIOptimizer does
not add a measurable win on this pack, and the measured `tooltipSearchMode` levers are not
shipped (`REQUIRE_PREFIX` is same-cost/less-coverage; `DISABLED` trades tooltip search for
~15 s startup and <1% heap). **Multiplayer blocker**: on a dedicated server the client
joins and JEI loads, but JEI's 55-80 s synchronous render-thread startup exceeds the server
keepalive window and the client is kicked `Timed out` 38-43 s after join (BMP9/BMP10), so
multiplayer gameplay/recipe sync cannot complete; EMI+TMRV reloads off-thread and stayed
connected on the same host. Recommendation: **do not take the JEI candidate as-is** — keep
EMI+TMRV (feature parity and multiplayer work); only reconsider JEI if a non-blocking/async
startup (or server keepalive fix) lands and the ~1.5% singleplayer live-heap/startup gain is
still judged worth the lost EMI integrations.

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
`emi-options` C arm); the viewer-ready timestamp is recorded separately. Config-lever arms
patch the generated `config/jei/client/default/jei-client.ini` before launch
(`tooltipSearchMode = REQUIRE_PREFIX|DISABLED`); smoke arms load a harness-only KubeJS client
script (`client_scripts/jei_smoke.js`, not shipped) that runs once after JEI runtime + player
are ready and logs `[JEI-SMOKE]` API checks (ingredients, recipe types/categories, crafting/
smelting/mod recipe lookups, server sync, filter searches, bookmark add/remove, crafting
layout/catalysts, recipe-transfer listeners).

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

### Config-lever results (clean memory arms; see config section for probe arms)

| Arm | `tooltipSearchMode` | Joined s | Viewer ready s | JEI startup | `ElementSearch` | Histogram live | Post-hist heap |
|---|---|---:|---:|---:|---:|---:|---:|
| B2 | ENABLED (default) | 421.2 | 500.0 (+78.8 s) | 1.267 min | 15,914 ms | 4.357 GiB | 4746 MiB |
| R1 | REQUIRE_PREFIX | 380.5 | 457.8 (+77.3 s) | 1.170 min | 12,924 ms | 4.363 GiB | 4746 MiB |
| D1c | DISABLED | 381.4 | 442.8 (+61.4 s) | 55.13 s | 761 ms | 4.330 GiB | 4673 MiB |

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
- JEI plugin errors/warnings in the candidate: `garnished:jei_plugin` throws a duplicate
  recipe-type UID error during `Registering categories` (see Garnished audit below); loconautics
  mixes target missing old JEI classes (`RecipeTransferButton`, `IngredientGrid` warnings only);
  Mods Optimizer reports `Found no valid modId` for `highlight-neoforge-1.21-3.0.0.jar` and
  `createlightworks-neoforge-1.21.1-1.3.1.jar` (same in both arms).
