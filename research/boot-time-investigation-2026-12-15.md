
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
