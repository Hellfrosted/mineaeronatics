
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
