
## Profile decode (2026-12-16, Debian only): spark-boot033.pb = Xtf7dzplar

Decoded locally with a small Java program against the pinned spark JAR's own
shaded protobuf classes (no viewer needed): 14 sample windows, 87 threads,
launch-to-load-complete 13m19s (build-033, 14336 MB).

Summed per-window CPU by thread (not wall time; blocked threads excluded
from the ranking below):
- Render thread ~449 s busy; next real workers: KubeJS ~491 s (includes
  its own work), modloading-worker pool ~289 s, modloading-sync-worker 73 s.

Render-thread self-time top offenders (ms):
| ms | frame |
| ---: | --- |
| 31,696 | `BlockStateModelLoader#lambda$predicate$12` (model load) |
| 20,008 | `org.lwjgl.system.JNI#invokePV` (GL calls) |
| 16,968 | `LithiumDoublePairList#forMergedIndexes` |
| 13,120 | `DiscreteCubeMerger#forMergedIndexes` |
| 11,556 | `VoxelShape#get` |
| 11,304 | `GL32C#glFenceSync` |
| 9,664 | `ThreadLocal$ThreadLocalMap#getEntryAfterMiss` |
| 8,656 | `Object2ObjectLinkedOpenHashMap#getAndMoveToLast` |
| 8,316 | `WindowsNativeDispatcher#CreateFile0` |
| 7,548 | `LithiumDoublePairList#getArray` |
| 7,044 | `IdenticalMerger#forMergedIndexes` |
| 5,952 | `Shapes#createIndexMerger` |

Reading: collision-shape construction (VoxelShape mergers + Lithium
pair list + Shapes#get) is the single biggest cluster on the render
thread, roughly 62 s+ summed, on top of ~32 s model loading and ~31 s
GL/fence work. modloading-sync-worker shows another ~25 s in the same
Lithium shape path.

Candidate levers for the workstation A/B window (after 05:00 Dec 17;
client A/B cannot run on Debian):
1. Lithium shape/collision mixin toggles (check `lithium.properties` keys
   for the pair-list/merger optimizations) - direct test of the top cluster.
2. Model-load reduction (BlockStateModelLoader) - overlaps with the
   earlier top-6 removal experiments.
3. Render pipeline: fewer distinct block models / BEs (OBE is now sole
   BE mesher after BBE removal).

Not yet tested: any lever applied. This is a ranked hypothesis list from
one decoded profile.

## Startup-lever attribution and verdicts (2026-12-17, Debian only)

Deeper decode of the same `spark-boot033.pb` (`Xtf7dzplar`, build-033,
14336 MB heap; predates the 2026-12-16/17 removals and STA 0.7.1 upgrade)
with a pure-Python protobuf parser (no JVM; scripts under
`/var/opencode-tmp/spark_*.py`). "Inclusive" below is summed sampled time
inside the method's subtree across all 14 windows on that thread; it is
not wall time, and the render thread was 448.9 s busy during the 13m19s
launch.

### What actually drives the shape cluster

- Render thread: `Minecraft.runTick` 426.4 s inclusive; resource-reload
  pipeline (`SimpleReloadInstance.lambda$new$3`) 363.5 s inclusive.
- **MoreCulling 1.0.11 startup culling-shape pass**: reload listener
  `Minecraft.md083e64$moreculling$lambda$moreculling$onBlockRenderManagerInitialized$1$a`
  is **190.0 s inclusive** (52% of the reload pipeline), concentrated in
  windows 9-12 (46.6 + 60.0 + 60.0 + 23.4 s).
  - Inside it: `BlockStateModelLoader` 70.0 s (essentially all of the
    70.5 s model-load total), `net.minecraft.world.phys.shapes` 41.1 s,
    `BlockStateBase.initCache` / `mfix$generateCache` 39.4 s (ModernFix
    lazy blockstate cache generation).
  - Pinned bytecode (`moreculling-neoforge-1.21.1-1.0.11.jar`):
    `Minecraft_managersMixin.moreculling$onBlockRenderManagerInitialized`
    *unconditionally* registers a reload listener calling
    `moreculling$initShapeCache()` on every `Block.BLOCK_STATE_REGISTRY`
    state; the mixin class carries no conditional-mixin restriction.
    `BlockStateBase_cullShapeMixin.moreculling$initShapeCache()` has no
    config read: for `canOcclude == false` states it calls
    `BlockRenderDispatcher.getBlockModel(state)` (forcing ModernFix
    dynamic model loads), and for occluding states it walks all six
    `getFaceOcclusionShape` directions (forcing blockstate cache gen).
    `useBlockStateCulling` (`config/moreculling.toml`, currently true)
    only gates runtime culling in `Block_drawSideMixin`, so setting it
    false would lose the runtime culling without skipping the startup
    pass. Upstream `1.21.1-multiloader` still registers the same
    unconditional listener; 1.0.11 (2026-11-01) is the latest NeoForge
    1.21.1 release on Modrinth. No other current JAR's `mods.toml`
    references `moreculling` (641-JAR scan).
  - Verdict: removing the client-only MoreCulling jar is the only way to
    eliminate this cost; it trades away MoreCulling's in-world culling
    (FPS) benefit, so it is a user/product decision and needs a
    workstation A/B.
- **SplittheAtom 0.7.0 `refreshFluidCaches` init storm**: the
  `commonSetup` DeferredWorkQueue task running on the render thread
  (`SplittheAtom$$Lambda...run` -> `SplittheAtom.lambda$commonSetup$139`
  -> `Brinelogging.refreshFluidCaches`) is 87.2 s inclusive on the render
  thread (shapes path 61.3 s) plus 26.9 s on modloading-sync-worker;
  total ~114 s busy in build-033.
  - 0.7.0 bytecode: `Brinelogging.refreshFluidCaches()` calls
    `BlockState.initCache()` on every `isLogged` state.
  - Current pinned **sta-0.7.1** bytecode replaces that call with
    `BrineFluidHolder.sta$useBrineFluid()` (only assigns the shadowed
    `fluidState` field), verified by comparing
    `/var/opencode-tmp/client-test-029/mods/sta-0.7.0.jar` with
    `mods/sta-0.7.1.jar` (pin in `export-pins.json`, row 669).
  - Verdict: already fixed in the current pack; the build-033 profile
    does not reflect STA 0.7.1. No change needed.

### Lithium shape/collision toggle lever

Pinned `lithium-neoforge-0.15.4+mc1.21.1.jar` keys live in
`assets/lithium/lithium-mixin-config-default.properties` (placeholder in
`config/lithium.properties`). Relevant keys are all default true:
`mixin.shapes`, `mixin.shapes.shape_merging`,
`mixin.shapes.specialized_shapes`, `mixin.shapes.precompute_shape_arrays`,
`mixin.shapes.optimized_matching`, `mixin.shapes.blockstate_cache`,
`mixin.shapes.lazy_shape_context`, plus `mixin.block.moving_block_shapes`.

- `shapes.shape_merging.ShapesMixin` only injects before
  `new IndirectMerger` in `Shapes.createIndexMerger(...)` and returns
  `new LithiumDoublePairList(...)`. Disabling `mixin.shapes.shape_merging`
  reverts those merges to vanilla `IndirectMerger` (not expected to be
  faster; still does the same merging), while the other hot frames
  (`DiscreteCubeMerger`, `IdenticalMerger`, `BitSetDiscreteVoxelShape.join`
  recursion) are vanilla paths unaffected by the toggle.
- The other shape keys are themselves optimizations; disabling them does
  not remove shape construction, it only removes cache/precompute speedups.
- Verdict: **no Lithium config toggle is a startup-speed lever**; do not
  disable shape mixins. The way to cut the shape work is to remove its
  callers (MoreCulling pass first) or block states.

### Model-load and render-pipeline levers

- Model loading in the profile is mostly a **downstream effect** of the
  MoreCulling pass (70.0 of 70.5 s `BlockStateModelLoader` time sits inside
  the MoreCulling listener, because ModernFix dynamic resources lazy-loads
  models and MoreCulling forces `getBlockModel` for every non-occluding
  blockstate). Removing mods would still reduce world-join/bake work, but
  at main-menu launch the MoreCulling lever captures most of this number.
- Current 641-JAR static asset scan (hash-verified audit set): 19,549
  blockstates, 94,252 models, 54,852 PNG. Top remaining by
  blockstates+models: `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar`
  (1,440 bs / 11,175 models), `trafficcraft-neoforge-1.21.1-beta-1.2.0+4.jar`
  (1,342 / 5,419), `Design-n-Decor-1.21.1-2.2b.jar` (846 / 3,123),
  `Quark-4.1-490.jar` (809 / 2,542), `create-1.21.1-6.0.10.jar` (643 /
  2,684), `garnished-2.1.9.2+1.21.1-neoforged.jar` (707 / 2,606),
  `mcw-roofs-2.3.2-mc1.21.1neoforge.jar` (605 / 2,683),
  `dawnoftimebuilder-neoforge-1.21.1-1.6.8.jar` (638 / 2,501),
  `tfmg-1.21.1-1.3.3a-community.jar` (466 / 2,307),
  `srtg-1.0.2+1.21.1-neoforge.jar` (162 / 2,453),
  `createframed-1.21.1-1.8.2.jar` (569 / 2,025),
  `mcw-mcwwindows-2.4.2-mc1.21.1neoforge.jar` (328 / 1,887),
  `supplementaries-1.21.1-4.1.6-neoforge.jar` (291 / 1,851),
  `mythicupgrades-neoforge-1.21.1-5.1.1.jar` (232 / 1,880),
  `another_furniture-neoforge-4.0.3.jar` (177 / 1,629).
  Removals are product decisions (TrafficCraft is an intentional keep;
  the previous five-mod cut already removed 39,294 models).
- Render pipeline / block entities: the launch profile shows almost no
  BE/mesher cost at main menu (`Minecraft.tick` 19.3 s,
  `Window.updateDisplay` 14.2 s, Sodium `postRender` 11.3 s, dsurround
  `timeFrame` 5.6 s); no startup lever evidenced in this profile. World
  join/meshing is not in this launch capture.
- Extra unmeasured candidate surfaced by the same profile: Worker-Main
  path validation is ~50 s+ self across workers (regex
  `Pattern$BmpCharPropertyGreedy.match` 47 s, `Pattern.lambda$union$0`
  26.9 s, `ResourceLocation.isValidPath` 19.6 s,
  `FileUtil.isValidStrictPathSegment` 15.2 s), with stems including
  `PathPackResources.handler$fnd001$randomoptimization$listResources`.
  Pinned `randomoptimization-1.8.0-all-1.21.1.jar` has ModConfig option
  `optimize_pack_lookup` (default true, `randomoptimization-common.toml`)
  gating its Path/File/SharedZip/Vanilla pack mixins (and automatically
  toggling overlapping ModernFix/Quick Pack optimizations). Whether
  `optimize_pack_lookup=false` is faster is untested; needs a workstation
  A/B before shipping.

### Workstation A/B plan (after 05:00 PST Dec 17; not run)

Client testing stays on the Windows workstation; no client launch on
Debian (and heavy JVMs need MemAvailable >= 14 GiB while the AMP server
holds ~16 GiB RSS). Keep shipped pack unchanged until a measured win.

1. Baseline: current client pair (contains STA 0.7.1 + MoreCulling 1.0.11),
   fresh instance; record wall time launch-to-title and log markers
   (Reloading ResourceManager, atlas created, Sound engine started).
   Optionally enable ModernFix `mixin.feature.spark_profile_launch=true`
   in the test copy only to re-profile this candidate.
2. Arm A (MoreCulling removal, client-only test): delete
   `mods/moreculling-neoforge-1.21.1-1.0.11.jar` from a copy of the
   instance (no pack/lock change needed to test); same launch measure;
   verify no MoreCulling in loaded-mod list; separately record in-world
   FPS change (human playtest) before deciding to ship the removal.
3. Optional arm B: `randomoptimization-common.toml` with
   `optimize_pack_lookup=false`; same launch measure (and spark profile
   if comparing Worker-Main path validation).
4. Any winning change ships separately with fence green; MoreCulling
   removal requires the user's FPS-vs-startup call.

Limits: all numbers are from build-033 (pre current removals/STA 0.7.1);
inclusive sums on one thread's sampled time are not wall time; no lever
above has been applied or A/B-tested yet.

## Mod codebase review for startup costs (2026-12-17, Debian only)

Bytecode/asset inspection of the pinned JARs in the 641-JAR hash-verified
audit set plus the build-033 profile and the 2026-12-16 partial client log
(`/var/opencode-tmp/perf-bench-20261216/baseline-client/logs/latest.log`,
646 mods, before the five-mod perf cut). No client launch was run here and
no pack/config change was applied; all client A/B remains on the Windows
workstation. Build-033 profile numbers predate current removals and
STA 0.7.1, so the mechanism evidence matters more than the exact totals.

### Keep, with no change

- **Split the Atom 0.7.1** (`sta-0.7.1.jar`) - keep. Beyond fixing
  `Brinelogging.refreshFluidCaches` (0.7.0 called `BlockState.initCache()`
  per logged state; 0.7.1 calls `sta$useBrineFluid()`), 0.7.1 also replaced
  0.7.0's CPU `NukeNoise.generate()` (parallel `worleyFbm` stream; 19.4 s
  inclusive on ForkJoinPool workers in build-033) with GPU shader layer
  generation (`NukeNoise.build`; prewarms 16 layers in
  `NukeRenderer.render`). `SplittheAtom.onModelBake` is only 0.8 s
  (wraps tank/pipe models per state). Nuclear/engineering content fits
  the pack direction.
- **Lithium 0.15.4** - keep defaults. Mixins are tick/chunk/entity/AI/shape
  optimizations; `mixin.shapes.shape_merging` only swaps
  `IndirectMerger` -> `LithiumDoublePairList`. No startup toggle to add.
- **ModernFix 5.28.0** - keep. `dynamic_resources` + lazy blockstate cache
  work are deferred by design; MoreCulling's startup pass is what forces
  those model loads/cache builds at launch. Keep `mixin.perf.dynamic_resources=true`
  in the tracked properties.
- **RandomOptimization 1.8.0** - keep defaults. Its `optimize_pack_lookup`
  builds per-pack indexes and still validates the query path with
  `FileUtil.decomposePath` (the validation cost in the profile is the
  per-`listResources` path check, not an extra scan). It cancels overlapping
  ModernFix/QuickPack/FancyMenu pack-lookup mixins when enabled. Other
  switches are gameplay/startup helpers: `lazy_dfu` skips
  `DataFixers.optimize` in client main; `structure_locate_speedup` early-
  rejects impossible structure chunks; `predictable_item_drops=true`
  removes drop-scatter randomness; `fix_boat_fall_damage=true` replaces
  vanilla boat fall handling (Boat Break Fix is not in the pack). Review
  the two gameplay toggles on preference grounds, not startup.
- **FerriteCore 7.0.3** - keep. Its blockstate/model map compaction shows
  4.0-5.8 s in the model path, but it is a major heap saver for the 8 GB
  client target.
- **VanillaBackport 1.2.2** - keep. `EmissiveModelHandler.onModelBake`
  costs 5.5 s self in build-033 (2.4 s in the Dec 16 log); it wraps
  emissive models, but the backport content is wanted.
- **KubeJS 2101.7.2-build.381** - keep. The KubeJS thread totals 490.6 s
  only because it waits on parallel children; self time is 4.4 s.
  Script/recipe content is pack-core.
- **Sodium 0.8.15** - keep. Core renderer; the declared Veil <4.5.3
  incompatibility with Sable's nested Veil 4.3.2 remains unenforced and
  already documented in the per-mod audit.
- Minor startup items not worth action now: CRN `ModExtras.init` (4.1 s
  class init in build-033, not in the current set), spell registry class
  init (~1 s each), loconautics `ColorVariantPack.listResources` 2.1 s,
  Moonlight in-memory pack listing 1.1 s. Mixin classloading/transform
  (`MixinLaunchPluginLegacy.handlesClass` 94.2 s + `processClass` 28.6 s on
  modloading-worker) is the cost of loading 641 heavily-mixined JARs.

### Decision / fix candidates (worth keeping only if cost accepted or fixed)

- **MoreCulling 1.0.11 (client-only)** - biggest startup cost (190.0 s
  inclusive render-thread listener in build-033; forces model loads and
  cache builds for every blockstate). No config can skip the pass:
  `useBlockStateCulling` only gates runtime `Block_drawSideMixin` culling
  and `initShapeCache`/its reload listener are unconditional (pinned
  bytecode and upstream `1.21.1-multiloader`). Its runtime features
  (aggressive blockstate culling on vanilla + modded blocks, leaves depth
  culling, cloud/rain/sign/painting/beacon/item-frame culling) still help
  low-end FPS, so this is a trade: remove the client-only JAR (no
  dependents) for launch speed, or keep it and accept the startup pass /
  seek a lazy-init upstream fix. Workstation A/B + user call; do not set
  `useBlockStateCulling=false` (loses runtime culling, still pays init).
- **SRTG / terraintool 1.0.2** (`srtg-1.0.2+1.21.1-neoforge.jar`) - 30.43 s
  in the Dec 16 `ModifyBakingResult` breakdown. `NeoGroundModel.wrapAll`
  iterates every block and every possible state, and per state calls
  `GroundQuads.stands`, which does
  `BuiltInRegistries.BLOCK.getKey(block).getPath()` plus a Stream over 16
  suffix strings (`_log`, `_wood`, `_planks`, `_stairs`, `_wall`, ...)
  for each state. That per-state allocation/string scan across all mods'
  blockstates is a clear code bug/optimization target (move block-id test
  outside the state loop or use an O(1) registry lookup); SRTG itself is a
  worldgen preset referenced by the preset boot test, so keep/unpin is a
  user/worldgen decision and an upstream bug report is warranted.
- **PuzzlesLib 21.1.66 + EasyAnvils / EasyMagic / VisualWorkbench** -
  QoL trio registers `ModelEvents.MODIFY_UNBAKED_MODEL` through PuzzlesLib;
  `NeoForgeClientEventInvokers.lambda$registerLoadingHandlers$11` rebuilds
  `getTopLevelModelLocations()` (all blockstate model locations +
  `MISSING_MODEL_VARIANT` + spyglass model) on every `ModifyBakingResult`
  post and invokes callbacks for every location. Under ModernFix dynamic
  baking the Dec 16 log shows four 7.2-7.8 s "Modifying unbaked models
  took" passes (~29.9 s attributed to visualworkbench); build-033 profile
  shows 58.1 s inclusive for `getTopLevelModelLocations`. PuzzlesLib is
  still required by four other QoL mods (DiagonalFences, EasyShulkerBoxes,
  FastItemFrames, LeavesBeGone). Upstream fix: cache/scope model locations
  or push targeted hooks; otherwise removing the three ModelEvents QoL
  mods is a startup win if their utility is not essential.
- **LDLib2 2.2.51** (dependents: Photon Editor 2.1.4, Sable Photomancy
  1.0.1, Synaxis 1.6.3) - keep only with its dependents. Its
  `SpriteSourceListMixin` calls `IRendererResource.onPrepareTextureAtlas`
  at atlas prep, which initializes `ResourceInstance` and calls
  `PackAssets.walkJars()` - a recursive scan of every mod file's
  `assets/<namespace>` tree collecting suffixes (logs "Listed the assets
  of ... namespaces in the mods' jars in ... ms"). Profile: 19.9 s self in
  `Resource.getResourceInstance` on Worker-ResourceReload (LDLib2 package
  21.1 s total). That editor-resource scan runs at startup even if the
  editor UI is never opened; lazy/cached initialization upstream would
  remove it. If the three dependents stay, keep; if not, LDLib2 removal is
  clean.

## Source-verified correction (2026-12-17): SRTG hot path

Checked against upstream source (github.com/sprezmods/sprezs-realistic-
terrain-generator, commit d935979 = SRTG 1.0.2), not bytecode:

- The entry point is `ModelEvent.ModifyBakingResult` →
  `blockStateModels().replaceAll(NeoGroundModel::wrap)` in
  `TerrainToolNeoForgeClient` (no `wrapAll` method exists; the earlier
  bytecode-derived name was wrong).
- Per state: `GroundQuads.kind(state)` → `stands(state)` →
  `BuiltInRegistries.BLOCK.getKey(block).getPath()` +
  `BUILT.stream().anyMatch(name::endsWith)` with 16 suffixes
  (`_log, _wood, _stem, _hyphae, _planks, _stairs, _slab, _fence,
  _fence_gate, _wall, _door, bricks, _wool, _concrete, _tiles,
  cobblestone`) - the per-state path+16-suffix cost is confirmed exactly.
- The 30.43s measurement and profile are unchanged. Filed upstream as
  sprezmods/sprezs-realistic-terrain-generator#62 with the correction
  comment.
