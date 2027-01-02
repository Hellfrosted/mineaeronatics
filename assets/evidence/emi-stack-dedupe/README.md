# EMI stack dedupe / lazy tag-list cache — singleplayer and multiplayer evidence

Pack base: current main (Aether chain removed; EMI 1.1.24+1.21.1+neoforge + TMRV 0.9.4 +
EMI add-ons/REMI kept as the viewer stack). Change: `mineaero_core` 0.1.5 client-only mixins
(design and invariants in [DESIGN.md](DESIGN.md)).

## What changed

- `EmiStack.of` (`ItemStack`/`ItemLike`/`Fluid` factories) now returns frozen canonical
  `ItemEmiStack`/`FluidEmiStack` instances keyed by `(item|fluid, componentChanges, amount)`
  when chance=1, remainder empty and comparison is `DEFAULT_COMPARISON`. `NEW` instructions in
  the factories are redirected to the cache so cache hits do not allocate.
- Frozen stacks return fresh mutable copies from `setAmount`/`setChance`/`setRemainder`/
  `comparison`; `EmiRecipes.Manager` index keys use canonical stacks instead of `i.copy()`.
- `EmiTags.getValues`/`getRawValues` cache one immutable stack list per tag key per reload.
- Copy-on-write detach patches preserve in-place mutation semantics for recipe remainders,
  catalysts, fuel/cooking inputs, hidden stacks, player inventory, serializers and the
  bountifulfares/emi_ores/FarmersDelight/REMI/TMRV integrations (see DESIGN.md §1.2).
- Kill-switch: `emi_stack_dedupe_enabled` (default true) in `config/mineaero_core-common.toml`
  or `-Dmineaero.emi.dedupe=false`; metrics line `[EMI-DEDUPE]`; mixins fail-open
  (`required=false`, `defaultRequire=0`, resource-checked `EmiMixinPlugin`).
- Client-only mixin config `mineaero_core.client.mixins.json`; common mixin config unchanged.
  Dedicated server never applies the client mixins and loads no `dev.emi.emi` stack classes.

## Method

- Singleplayer: headless Xvfb software-GL client, prebuilt w90 world restored fresh per arm,
  Java 21, 8 GB Aikar G1 + `-XX:G1HeapRegionSize=4M`, same options/EMI config/seed data.
  Measurements after `Reloaded EMI in` + 20 s settle: `jcmd GC.class_histogram`, `GC.heap_info`,
  `/proc/<pid>/status` RSS/HWM, GC log, EMI reload time, baked recipe count, `[EMI-DEDUPE]`
  counters and `[EMI-SMOKE]` checks (recipe index input/output lookups, search structures,
  favorites/history deserialization, recipe-filler handlers, frozen-stack sample).
- Multiplayer: local dedicated server (own port 25599, Java 21, 5 GB G1, view-distance 4,
  simulation-distance 4) built from the candidate server mod set (548 server-side mods, EMI
  1.1.24/TMRV 0.9.4/REMI + add-ons included) + headless Xvfb software-GL client (6 GB G1)
  `--quickPlayMultiplayer`, fresh w90 world; client smoke/histogram and server
  histogram/log checks; server stopped with `stop` (clean exit rc=0).

## Results (singleplayer A/B/B/A)

| Arm | ItemEmiStack inst | ItemEmiStack bytes (MiB) | Histogram total | Post-GC heap (MiB) | RSS (kB) | EMI reload (ms) | Baked recipes |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1 baseline (stock 0.1.4, run base2) | 2,648,926 | 127,148,448 (121.3) | 4.422 GiB | 4870 | 14,866,380 | 163,063 | 218,738 |
| B2 baseline (stock 0.1.4, run baseC) | 2,648,984 | 127,151,232 (121.3) | 4.455 GiB | 5056 | 12,501,480 | 117,850 | 218,755 |
| A1 optimized 0.1.5 (run opt2) | 164,064 | 7,875,072 (7.5) | 4.314 GiB | 4693 | 15,191,204 | 151,005 | 218,742 |
| A2 optimized 0.1.5 (run opt3) | 164,182 | 7,880,736 (7.5) | 4.306 GiB | 4735 | 15,484,464 | 160,144 | 218,742 |
| K1 kill-switch off (`emi_stack_dedupe_enabled=false`, 0.1.5 jar) | 2,649,052 | 127,154,496 (121.3) | 4.426 GiB | 4800 | 15,467,936 | 163,410 | 218,741 |

**Summary (mean of A1/A2 vs mean of B1/B2):** `ItemEmiStack` 164,123 inst / 7.5 MiB vs
2,648,955 inst / 121.3 MiB -> **-2,484,832 instances, -113.8 MiB (-93.8%)**; histogram total
4.310 GiB vs 4.439 GiB -> **-131.6 MiB (-2.9%)**; post-GC heap 4714 MiB vs 4963 MiB (-249 MiB,
includes GC/run noise); RSS 15.34 GB vs 13.68 GB (software-GL/run noise, not a saving claim).
EMI reload 155.6 s vs 140.5 s (baseline spread 117.9-163.1 s; no reload-time claim; allocation
churn fell 10.96M -> 0.32M ItemEmiStack/reload, -97.1%).

Other class deltas (A1 opt2 vs B1 base2): `FluidEmiStack` 27,198 -> 4,243 inst
(1.0 -> 0.2 MiB); `ItemEmiStack` allocations during reload 10,959,420 -> 319,966 (-97.1%);
canonical cache hits 4,331,303 / created 138,749; tag values cache hits 56,614 / misses 5,036,
tag raw hits 44 / misses 400, detaches 2,751; tag member stack references collapse to 8,586
unique identities (27,798/28,544 tag ingredient lists share cached stacks). `[EMI-SMOKE]`
PASS: recipes=217,467, byOutput(planks)=11, byInput(planks)=802, index=34,773, frozen index
34,079, baked search 34,675, recipe-filler handlers 28, favorites=4, lookup history=2,
frozen sample recipe stacks 93,174/103,547, empty inputs/outputs 0; no EMI plugin/crafting/
self-mutation exceptions and no mineaero mixin failures. Baked recipe count matches the
baseline run-to-run range (218,742 vs 218,738/218,755).

## Multiplayer

Final 0.1.5 jar (`57bb9867...`), local dedicated server + headless client, one arm (`optMP`):

| Metric | Value |
|---|---:|
| server boot / client joined / client reloaded | 195.2 s / 281.1 s / 423.9 s |
| client EMI reload / baked recipes | 137,366 ms / 218,649 |
| client post-GC heap | 4,078 MiB |
| client histogram total | 80,929,102 inst / 4,139,979,424 B = 3.856 GiB |
| client RSS | 11,563,444 kB |
| client `ItemEmiStack` | 162,631 inst / 7,806,288 B = 7.4 MiB |
| client `TagEmiIngredient` / `ListEmiIngredient` | 36,811 (1.4 MiB) / 12,578 (0.4 MiB) |
| server histogram total | 50,932,848 inst / 2,591,423,080 B = 2.414 GiB |
| server `dev.emi` classes loaded | 26 (all EMI common platform/config/command/plugin) |

Client smoke: `[EMI-SMOKE] result=PASS recipes=217,374 byOutput(planks)=10 byInput(planks)=802
index=34,731 filtered=34,702 frozenIndex=34,037 bakedSearch=34,632 handlers=28 favorites=4
lookupHistory=2 planksFrozen=true sampleRecipeStacks=103,547 frozenSampleStacks=93,172
sampleEmptyIn=0 sampleEmptyOut=0`; `[EMI-DEDUPE] canonical: hits=4,320,096 created=138,561 |
tagValues: hits=56,561 misses=5,019 | tagRaw: hits=44 misses=400 | detaches=2,751`.

Dedicated-server class check (server histogram): zero `dev.emi.emi.api.stack.*`
(`ItemEmiStack`/`FluidEmiStack`/`TagEmiIngredient`/`ListEmiIngredient`), zero `EmiRecipes`/
`EmiTags`/`EmiStackList`, zero `io.mineaero.core.mixin.client.*` and zero
`io.mineaero.core.emi.*` classes. The 26 `dev.emi` classes are EMI's own common
platform/config/command/mixin-plugin classes (`SidebarType`, `EmiMixinPlugin`, `EmiNeoForge`,
`EmiPacketHandler`, `EmiCommands` + lambdas), because the pack ships EMI as side BOTH; the
only mineaero mixin-infrastructure class on the server is the common-package
`io.mineaero.core.mixin.EmiMixinPlugin` (resource-presence check only, loads no EMI classes).
Server and client logs have 0 mineaero/mixin error lines; server stop returned rc=0.

## Caveats

- Software-GL Xvfb timing and RSS are noisy across runs; live histogram bytes, instance counts
  and allocation counters are the primary signals. GC pause/evacuation counts are not directly
  comparable to a GPU client.
- Canonicalization changes object identity, not `EmiStack` equality/hashCode semantics; recipe
  completeness/search/favorites/crafting-handler smoke checks are included, but a full manual
  GUI crafting session was not driven headlessly.
- `unbatchable` remains a monotonic render hint and may be set on a shared canonical stack
  (conservative: disables batching for that stack everywhere, no correctness effect).
- Kill-switch arm K1 (same 0.1.5 jar, `emi_stack_dedupe_enabled=false`) restores stock
  behavior: `ItemEmiStack` 2,649,052 / 121.3 MiB, 11,094,953 allocations, smoke PASS with
  `frozenIndex=0`, `planksFrozen=false`, `frozenSampleStacks=0`, no `[EMI-DEDUPE]` line
  (metrics disabled with the feature).
- TMRV `TMRVRecipe` soft-cached rebuilt recipe data (49k recipes) still retains lists of
  canonical stacks (67,843 unique identities); its retention is reduced by canonical sharing
  but the soft cache itself was left intact (rebuilds on demand).
