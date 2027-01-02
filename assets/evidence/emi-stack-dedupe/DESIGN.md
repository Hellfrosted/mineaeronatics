# EMI stack retention: invariants and safe optimization design

Scope: `dev.emi.emi` 1.1.24+1.21.1+neoforge (EMI + TMRV + EMI add-ons/REMI remain the pack
stack). Client-side only; the dedicated server must never load EMI stack classes or client
mixins.

## 1. Invariants

### 1.1 `EmiStack` / `ItemEmiStack` / `FluidEmiStack` shape and identity

- `EmiStack` (abstract) holds mutable state: `amount` (long), `chance` (float), `remainder`
  (`EmiStack`, default `EmiStack.EMPTY`), `comparison` (`Comparison`, default
  `Comparison.DEFAULT_COMPARISON`). `ItemEmiStack` adds final `item` and final
  `componentChanges` (`DataComponentPatch`) plus mutable `unbatchable` (render hint).
  `FluidEmiStack` adds final `fluid` and final `componentChanges`.
- Equality: `EmiStack.equals` -> `isEqual` compares `getKey()` and `Comparison` predicates.
  With `Comparison.DEFAULT_COMPARISON` (predicate always true, hash 0) equality is by
  `getKey()` (Item/Fluid) only; `EmiComparisonDefaults` can override per key (mods may set
  `compareComponents`/strict). `hashCode()` is `getKey().hashCode()`.
- Index/map strategies: `EmiStackList.ComparisonHashStrategy` hashes key + comparison hash;
  `EmiStackList.StrictHashStrategy` hashes key + `componentChanges` and compares
  `compareStrict()`. Any shared stack must therefore keep identical `key`, components,
  amount/chance/remainder/comparison semantics for every holder.
- `copy()` contract: callers assume a fresh, independently mutable stack (`ItemEmiStack.copy`
  copies item/components/amount/chance/remainder/comparison; `FluidEmiStack.copy` likewise).
  `EmiStack.EMPTY` is a singleton: `setRemainder` throws, `setAmount`/`setChance` are no-ops,
  `copy()` returns itself.
- `EmiIngredient` implementations (`TagEmiIngredient`, `ListEmiIngredient`) are mutable
  wrappers too (`amount`, `chance`; `ListEmiIngredient` caches a flattened `fullList`;
  `TagEmiIngredient.stacks` is a private mutable `List<EmiStack>`). Ingredient objects must
  never be shared between recipes; only the stack instances/lists they expose may be shared.

### 1.2 Mutability call sites (the dangerous set)

`EmiStack` mutation is in-place and many callers ignore the returned `this`:

- `EmiShapedRecipe.setRemainders` (also called from `EmiShapelessRecipe`, `VanillaPlugin`):
  iterates `ingredient.getEmiStacks()` and calls `stack.setRemainder(...)` on each member.
- `EmiCookingRecipe` constructor: wet-sponge input stack `setRemainder(WATER)`.
- `EmiFuelRecipe` constructor: lava-bucket first input stack `setRemainder(BUCKET)`.
- `EmiWorldInteractionRecipe` constructor and bountifulfares `EmiFermentationRecipe`
  constructor: for catalysts, every stack without remainder gets `setRemainder(copy(self))`.
- `VanillaPlugin`: `damagedTool` sets remainder on every stack of a tool tag;
  `soulSoil`/`blueIce`/`concreteWater` set self-remainder on `EmiStack.of(...)` locals;
  flower/banner/water-bottle chains use the return value.
- `EmiHidden.load`/`setVisibility`: copies an ingredient then calls `es.comparison(strict)` on
  its member stacks.
- `EmiPlayerInventory.addStack`: `EmiStack.of(is).comparison(none)` then merges with
  `a.setAmount(...)` on map keys.
- Serializers: `EmiStackSerializer.deserialize`, `JemiStackSerializer.deserialize`,
  `TMRVStackSerializer.deserialize` call `setChance`/`setRemainder`/`setAmount` on the result
  of their `create(...)`/`getEMIStack(...)` factory and ignore the return value.
- `EmiBannerDuplicateRecipe.getPattern`: `emiStack.setRemainder(...)` on a freshly created
  stack (ignored return).
- Add-ons: `emi_ores` (`GeodeGenEmiRecipe`, `OreGenEmiRecipe`), FarmersDelight `EMIPlugin`,
  ElysiumAPI `ElysiumEmiBrewingRecipe`, BrewinAndChewin `KegEmiRecipeHandler`,
  bountifulfares `EmiCeramicMassDyeingRecipe`, emi_create_schematics `ClipboardScreenUtils`,
  REMI `GroupedEmiStack`/`EmiGroupStack`, TMRV `ItemEmiStackMixin`/`FluidEmiStackMixin`
  (`copy().setAmount(1)`), sophisticated* `EmiSubtypeInterpreter` (comparison factory).
  Most use the return value of the mutator (safe with copy-returning frozen stacks); the
  ignored-return sites are the ones that must be patched or avoided.
- Read-only / copy-before-mutate callers (safe): `EmiSearch` aliases (`copy()`), `EmiFavorites`
  (`copy()`), `BoM`/`MaterialNode`/`TreeCost` (`copy()`), `EmiRecipeFiller` (ItemStack copies),
  `EmiStackList.bake` (`copy()`), `EmiRecipeSorter`, `EmiStackProviders`,
  `StackBatcher.setUnbatchable` (monotonic render hint).

### 1.3 Recipe baking and ownership

- `EmiReloadManager.ReloadWorker` runs on a dedicated async thread. Order: plugins register
  (TMRV/Jemi/REMI/EMI add-ons), `EmiHidden.reload`, `EmiTags.reload`, `EmiStackList.reload`,
  `EmiStackList.bake`, late recipes, `EmiRecipes.bake` (creates Manager + async Worker),
  `EmiPersistentData.load`, `EmiSearch.bake`, then status=2. The Worker re-bakes a sorted
  Manager (`doSort=true`) and publishes it to volatile `EmiRecipes.manager`.
- `EmiRecipes.Manager` indexes `byInput`/`byOutput` with `i.copy()` keys under
  `ComparisonHashStrategy`, and `byWorkstation` by workstation stacks. Recipe ingredients and
  outputs are read repeatedly by invalidators, Manager, search, recipe tree, and screen
  rendering.
- Some recipe classes materialize stacks lazily per call: `EmiAnvilEnchantRecipe.getInputs/
  getOutputs` allocate new `EmiStack.of(tool)`/enchanted book per call; `TMRVRecipe` drops its
  `inputs`/`outputs` at `recipesBaked()` and rebuilds into a `SoftReference<ExtractedEMIRecipeData>`
  when Manager/browser calls `getInputs()/getOutputs()` again.
- Shared caches must be populated/cleared on the reload thread (or use concurrent maps) and
  never leak stacks from a previous reload generation into a new one. Old managers/recipes may
  stay reachable from open screens/history until GC; canonical stacks must therefore be
  effectively immutable after publication.

### 1.4 Client-only classloading and fail-open

- `mineaero_core.mixins.json` stays common (`StructurePlacementMixin`, `C2meGenDumperMixin`,
  `NtglConfigUtilsMixin`). All EMI mixins live in `mineaero_core.client.mixins.json` under
  `"client"`, with a mixin config plugin that disables them when EMI is absent or the
  kill-switch (`-Dmineaero.emi.dedupe=false`) is set. Common code must not reference
  `dev.emi.*` types; client entry points are guarded by `FMLEnvironment.dist == Dist.CLIENT`
  and mod-loaded checks.
- Runtime kill-switch: `emi_stack_dedupe_enabled` (plus `emi_stack_dedupe_log_metrics`) in
  `config/mineaero_core-common.toml` (default true) plus system property
  `-Dmineaero.emi.dedupe=false` for emergency testing. Mixins are `required=false`,
  `defaultRequire=0`, guarded by `io.mineaero.core.mixin.EmiMixinPlugin` (resource-based presence check, never
  `Class.forName`; common package, loaded on both sides, loads no EMI classes), and hooks fail-open so a failure logs a warning and leaves stock EMI
  behavior intact.
- Dedicated server: client mixin config is not applied; no `io.mineaero.core.mixin.client.*`
  or `io.mineaero.core.emi.*` classes load and no `dev.emi.emi.api.stack.*`/`EmiRecipes`/
  `EmiTags`/`EmiStackList` classes load; only the common `EmiMixinPlugin` resource check and
  EMI's own common platform/config/command classes load. Verified in the dedicated-server
  histogram/log (README Multiplayer).

## 2. Safe opportunities

1. **Canonical immutable `ItemEmiStack`/`FluidEmiStack` instances.** Intercept EMI's stack
   creation (`EmiStack.of` factories / `ItemEmiStack`/`FluidEmiStack` construction points)
   and return one shared instance per strict key `(item|fluid, componentChanges, amount)` with
   default chance=1/remainder=EMPTY/comparison=DEFAULT. Canonical instances are marked frozen;
   mutators on a frozen instance return a fresh mutable copy (`copy()`-equivalent with the
   mutation applied). This preserves chained call sites (`EmiStack.of(x).setChance(p)`), while
   `copy()` always returns a fresh mutable stack. Ignored-return mutation sites listed in 1.2
   are patched to detach/copy-on-write before mutating (or avoided).
2. **Cache `EmiTags.getValues(EmiTagKey)`.** Return one immutable list per tag key (cleared on
   `EmiTags.reload`), so all `TagEmiIngredient`s for a tag share member stacks. Copy-on-write
   detaches `TagEmiIngredient.stacks` (replacing its private list with per-instance copies)
   before any remainder/comparison mutation on member stacks.
3. **Dedupe recipe index keys.** `EmiRecipes.Manager` `byInput`/`byOutput`/`byWorkstation` keys
   are never mutated after insertion; canonical stacks replace `i.copy()` keys. (Measured
   separately; small compared to recipe ingredient stacks.)
4. **Lazy recipe-stack materialization.** `TMRVRecipe` rebuilds and soft-caches
   `ExtractedEMIRecipeData` during Manager bake; canonicalization shrinks each retained stack
   to shared instances. If census shows the soft cache itself is a material retained list pool,
   release it at the end of bake (rebuilt on demand) behind the same config toggle.
5. **`EmiAnvilEnchantRecipe` and similar per-call materializers.** Canonicalization removes
   the retained key cost; per-recipe caching of generated inputs/outputs is possible but
   transient allocation is not retention.

## 3. Explicitly unsafe sharing cases (must not share blindly)

- Sharing any stack that is later mutated in place by the call sites in 1.2: remainder
  pollution changes recipe filler/catalyst semantics and tooltip icons across unrelated
  recipes; `comparison` pollution changes equality/search/index behavior; `amount` pollution
  changes recipe quantities.
- Interning `EmiStack.of(ItemLike/ItemStack)` globally without patching ignored-return
  mutation sites (`VanillaPlugin` locals/tool tags, `EmiPlayerInventory`, `EmiHidden`,
  serializers, `EmiFuelRecipe`, bountifulfares/EMI world-interaction catalysts, banner
  pattern, add-on `EmiStack.of(...).setChance` chains that are safe only if the mutator returns
  a copy). The frozen + copy-returning mutator design covers return-value callers; every
  ignored-return site must be handled explicitly.
- Sharing ingredient wrappers (`TagEmiIngredient`, `ListEmiIngredient`) or `EmiFavorite`s:
  their `amount`/`chance`/`recipe` state is mutable and identity is used by EMI (`ObjectArraySet`
  seen checks, `EmiFavorite.strictEquals`, recipe context).
- Sharing across reload generations or across threads without publication/clear: EMI reload is
  async and old stacks can survive in screens/favorites; caches are cleared at reload start and
  canonical stacks are frozen.
- Sharing `remainder`-bearing stacks (catalyst self-remainders, container remainders) with
  plain stacks of the same item/components/amount: remainder is part of the cache key
  (canonical form only has `EMPTY`).
- Dedicated server: any reference to `dev.emi.*` from common code/mixin configs.

## 3.1 Baseline census (pre-optimization, prebuilt w90 world, Java 21, 8 GB Aikar G1 + 4M)

- `ItemEmiStack` in `jcmd GC.class_histogram`: **2,648,926 instances / 127,148,448 B
  (121.3 MiB)**; histogram total 91,501,239 inst / 4.422 GiB; post-GC heap 4870 MiB;
  RSS 14,866,380 kB; EMI reload 163,063 ms; 218,738 recipes baked.
- `ItemEmiStack` allocations during one reload: **10,959,420** (sampled callers 1/1024:
  `EmiRecipes$Manager` index-key `copy()` ~4M, TMRV `IngredientManager.getEMIStack` ~2M,
  `EmiRegistryAdapter.of` ~2M, `EmiTags.getIngredient` `copy()` ~110k, remainder small).
- Reachable unique `ItemEmiStack` identities (excluding recipes scan): union 424,159;
  TMRV soft-cached rebuilt recipe data 287,290 across 49,001/49,226 non-null soft refs;
  recipe index keys 102,164; index 33,666; search 33,666; TMRV ingredient manager 34,705.
  Strict `(item, components, amount)` groups: 104,860, with 86,667 multi-member groups
  (319,299 excess duplicates) even before recipe stacks are included.

## 3.2 Implemented mixin set (client-only, `mineaero_core.client.mixins.json`)

- `EmiStackFactoryMixin`: redirects `NEW ItemEmiStack`/`NEW FluidEmiStack` in `EmiStack.of`
  to `EmiCanonicalStacks.createItem/createFluid` (cache hits allocate nothing) and
  canonicalizes factory returns.
- `EmiStackMixin` + `EmiStackAccessorMixin`: frozen flag; `setAmount`/`setChance`/
  `setRemainder`/`comparison` on frozen stacks return fresh mutable copies; remainder args are
  copied when frozen. `unbatchable` stays a monotonic shared render hint.
- `EmiTagsMixin` + `EmiTags` caches: per-key `getValues`/`getRawValues` immutable lists
  (cleared at `EmiTags.reload`); single-stack `getIngredient` results canonicalized.
- `EmiIngredientMixin`: single-stack `EmiIngredient.of(List, amount)` canonicalized.
- `EmiStackListMixin` + `EmiReloadManagerClearMixin`: clear canonical/tag caches at reload
  start and `EmiReloadManager.clear`.
- `EmiRecipesManagerMixin`: `byInput`/`byOutput` index keys use `canonicalOrCopy` instead of
  `copy()` (default stacks share; custom chance/remainder/comparison/non-item stacks still
  copy).
- Copy-on-write detaches: `EmiShapedRecipeMixin` (rewritten remainder assignment),
  `EmiShapelessRecipeMixin` + `VanillaPluginMixin` (mutable ingredient lists),
  `EmiCookingRecipeMixin`, `EmiFuelRecipeMixin`, `EmiWorldInteractionRecipeMixin`,
  `EmiFermentationRecipeMixin` + `EmiCeramicMassDyeingRecipeMixin` (bountifulfares, optional),
  `VanillaPluginMixin.damagedTool`, `EmiHiddenMixin`, `EmiPlayerInventoryMixin` +
  `EmiPlayerInventoryAccessorMixin`, `ItemEmiStackSerializerMixin` +
  `FluidEmiStackSerializerMixin` + `JemiStackSerializerMixin` + `TMRVStackSerializerMixin`,
  `EmiBannerDuplicateRecipeMixin`.
- Diagnostics: `ItemEmiStackCtorMixin` + `EmiAllocCounters` (allocation census),
  `EmiSmokeTest` (recipe index/search/favorites/handlers smoke), `EmiDedupeMetrics`
  (`[EMI-DEDUPE]` hit/miss line at reload end), `EmiStackCensus` (`[EMI-CENSUS]`).

## 4. Measurement plan

- Baseline vs optimized singleplayer A/B/B/A on the prebuilt w90 world (Java 21, 8 GB Aikar
  G1 + `-XX:G1HeapRegionSize=4M`, Xvfb software GL), fresh world copy per arm, same options:
  `jcmd GC.class_histogram` ItemEmiStack count/bytes + total live, post-GC heap, RSS, EMI
  reload time, baked recipe count, search/crafting/favorites smoke, no crash.
- Multiplayer: local dedicated server on a non-25565 port from the candidate server build,
  headless client quickPlayMultiplayer, verify recipe viewer loads, recipes/sync/search/
  crafting, histogram, no server-side client class/mixin errors, clean `stop`.
- Evidence: `assets/evidence/emi-stack-dedupe/README.md` (numbers, method, caveats).
