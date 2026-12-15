# Structure/worldgen density audit (2026-12-14)

Phase 1 (no boot — coordinator JVM-slot rules respected; no heavy JVM run).
State: branch `docs/structure-density-audit`, no shipped configs changed.
Phase 2 recommendation is at the end; **nothing in §Phase 2 is implemented** —
it waits for coordinator/user approval per the brief.

## Headline correction to the brief

The distance-gradient mod **was built** (commit `606e3dd`, 2026-12-07:
`mineaero-core/`, `StructurePlacementMixin` + `DistanceGradient` +
`MineaeroConfig`) and verified near-origin on the frozen pack
(16 → 7 starts at defaults, terrain untouched — `mineaero-core/README.md`).
It was **never shipped**: no jar in `pakku/full-source/pakku-lock.json`,
`export-pins.json`, or `overrides.sha256`, and no jar/config in the
`client-test-029` / `server-test-030` instances used below. README status,
verbatim paraphrase: scaffold v0.1.0, pending far-field (5k/15k+)
measurement, per-mod underground classification, pack config tuning, and
pin wiring. So the remaining work is wiring + tuning + measurement, not
writing the mod.

Second correction: Repurposed Structures / Dungeons and Taverns /
When Dungeons Arise are **not** the main overworld drivers at their shipped
datapack spacings (see nominal table). The Dec 6 audit already hinted this
(1–7 measured starts each in world C); the datapack numbers confirm it.

## Method and sources

- Lock inventory: `pakku/full-source/pakku-lock.json` — 613 projects.
- Jar scan: every `data/*/worldgen/structure_set/*.json` in the 678 jars of
  `/var/opencode-tmp/client-test-029/mods` (the brief's `run/gm/...` and
  `server-test-027` paths do not exist on this box; `server-test-030` +
  `client-test-029` are the newest generated instances and were used).
- Nominal candidates per Dec 6 sample area (48×48 = 2,304 chunks):
  `2304 / spacing² × frequency` (frequency < 1 only). This is the exact
  pre-biome candidate rate for `random_spread`-family placements
  (one candidate per spacing cell, then frequency reduction), **before**
  biome filtering. `concentric_rings` sets (4) are excluded from sums —
  their count is per-world, not per-sample.
- Biome adjustment: each structure's `biomes` tag was resolved (in-jar,
  recursive) to a literal biome count. 291 mod-defined biomes exist across
  jars (+~65 vanilla). A uniform-area estimate
  (`nominal × tag_size/356`) is reported only as a lower bound — it fails
  because dominant Tectonic biomes (plains/forest/…) carry most structures
  and are not 1/356 of the world.
- Density-control mechanisms were verified from bytecode (`javap`) for
  SparseStructures and the custom placement classes, not assumed.
- Dec 6 anchors: `research/candidate-trials/worldgen-audit-2026-12-06.md`
  (frozen 16 / verified-B 47 / big-C 64 starts in the same area, same seed).
  The brief's `overlap-decor-2026-12-06.md` does not exist in the repo
  (only `overlap_audit.py` survives); nothing depended on it.

## Inventory: who adds structure sets

**62 jars carry datapack structure sets — 352 sets total** — in the current
client instance (678 jars scanned). Placement types:

| Placement type | Sets | Notes |
|---|---:|---|
| `minecraft:random_spread` | 246 | vanilla type |
| `repurposed_structures:advanced_random_spread` | 37 | spacing=1 + `frequency` 0.0008–0.006 |
| `skylands:density_spread` | 31 | SkyLands dimension only; own fields, not quantified below |
| `integrated_api:advanced_random_spread` | 12 | IDA / Integrated Vendors API |
| `cataclysm:cataclysm_random_spread` | 9 | boss structures, spacing 100–400 class |
| `ancient_remnants:configurable_random_spread` | 6 | exp unresolved (no numeric spacing/frequency in JSON) |
| `yungsapi:enhanced_random_spread` | 2 | |
| `minecraft:concentric_rings` | 4 | stronghold-class; excluded from per-sample sums |
| YUNG bespoke (desert/jungle/stronghold), Supplementaries exclusion | 4 | |

Name-based lock hits (58 projects matching structure/dungeon/village/YUNG/
town keywords in `pakku-lock.json`) roughly track the jar scan, but the jar
scan is authoritative: several lock projects add structures in code or via
features rather than datapack sets (e.g. SGI shapes structures, adds no
sets; Structurify/Tectonic add none), and several set-carrying jars have
unremarkable names (Astral Sorcery, Graveyard, Born in Chaos).

### Nominal overworld candidates per 48×48 (pre-biome, frequency-corrected)

Overworld = excludes SkyLands/Aether/Nether/End-only namespaces and RS
`_nether`/`_end` sets. Full 62-jar table is in the appendix.

| Jar | Sets | Nominal OW | Median biome-tag size |
|---|---:|---:|---:|
| alexscaves-2.0.10 | 14 | 1,292.9 | 6 (cave biomes — see caveat) |
| graveyard-NEOFORGE-4.0.1 | 18 | 116.2 | 1 |
| Terralith 2.6.2 | 7 | 59.9 | 3 |
| dungeons-and-taverns 4.4.4 | 34 | 47.5 | 17 |
| AstralSorcery | 6 | 38.6 | unresolved |
| YungsBetterDungeons | 5 | 35.3 | 17 |
| create_ltab | 19 | 33.6 | 1 |
| FarmersStructures | 20 | 26.4 | 3 |
| mowziesmobs | 4 | 21.3 | unresolved |
| idas (Integrated Dungeons & Structures) | 8 | 20.4 | 41 |
| repurposed_structures 7.5.22 | 37 (17.2 OW) | 17.2 | 10 |
| create_aeronautics_Structures | 3 | 16.8 | 3 |
| loconautics | 1 | 16.0 | 1 |
| betterarcheology | 3 | 15.2 | 6 |
| friendsandfoes | 4 | 13.3 | 27 |
| NotEnoughTrials | 3 | 13.1 | unresolved |
| Galosphere | 2 | 12.5 | 15 |
| born_in_chaos | 31 | 11.8 | 1 |
| thaumaturge | 2 | 11.5 | 12 |
| Structory 26.2 | 5 | 11.2 | 6 |
| L_Ender's Cataclysm | 11 | 10.8 | 1 |
| …35 further jars | … | 0.3–10.2 each | |

Totals: **1,954.5 nominal OW candidates per 48×48** (all dimensions 4,294
counted; SkyLands' 31 `density_spread` sets unquantified). Excluding
Alex's Caves: **661.6**.

**Alex's Caves caveat (important):** its 14 sets have spacings 2–21
(`ocean_trench` spacing 2 → nominal 576; `dino_bowl`/`forlorn_canyon`
spacing 4 → 144 each; `underground_cabin` spacing 10 → 23.0). Nominal is
an upper bound only: candidates pass only inside matching cave-biome
districts (mean separation 2,000 blocks per
`alexscaves-general.toml`), so in any 768-block sample at most ~1 district
biome is present and most sets are filtered to zero. Dec 6 calibration:
`underground_cabin` measured 22 (B) / 19 (C) vs nominal 23.0 — pass ≈ 1
for that set, ≈ 0 for its siblings in that sample. Alex's Caves is still
the single largest *variance* contributor and the only mod whose sets can
each individually exceed the whole frozen-16 budget.

### Multiplicative stacking

No major mod overrides `data/minecraft/worldgen/structure*` sets (Dec 6
finding, re-confirmed: only 4 `minecraft:`-namespace sets exist in mod
jars, none replacing villages/mineshafts/etc.). Every mod adds **parallel
sets with independent salts/spacings**, so candidate rates **sum** — in the
overworld that is the ~25 jars above all competing in the same dimension
and overlapping biome tags (plains/forest/desert tags recur across
Graveyard, Farmers Structures, Born in Chaos, create_ltab, D&T…).
Dimension-restricted stacks are separate and smaller per dimension:
SkyLands (38 sets, own dimension), Aether+Deep Aether (4), BetterNether +
Jaden's (14, nether), Nullscape + RS-end sets + D&T end_castle (end).

### Comparison vs Dec 6 measured

| | Frozen A | Verified B | Big C | Current pack (static est.) |
|---|---:|---:|---:|---|
| Measured starts /48×48 | 16 | 47 | 64 | not booted (Phase 1) |
| Distinct structures | 8 | 11 | 25 | — |

Dec 6 measured anchors vs today's nominal: Alex's Caves cabin 19–22
(nominal 23.0), YUNG's Better Dungeons 7 total (nominal 35.3 across 5 sets),
Spelunkery `cinnabar_wire` 6 (its one datapack set nominal 4.0 — close;
the Dec 6 name may be the structure inside that set). Implied biome pass
rate ex-Alex's Caves ≈ 15–25% of nominal (C-stack nominal ex-Alex ≈
150–200 → ~45 measured ex-Alex). Applying that rate to today's ex-Alex
nominal 661.6 gives **≈100–165 starts per 48×48 near origin** at shipped
configs — i.e. the current pack is very likely *worse* than Dec 6's C=64,
driven by mods that weren't in C (Graveyard, Terralith structures,
Astral Sorcery, create_ltab, Born in Chaos, IDA). This is an estimate with
a wide band, not a measurement; Phase 2 must boot-measure it in a
coordinator slot before final tuning numbers are chosen.

## Density controls that already exist

1. **SparseStructures (shipped)** — `overrides/config/sparsestructures.json5`,
   `spreadFactor: 1.25`, `idBasedSalt: true`, no custom factors.
   Mod default is **2.0**; the pack ships *denser than the mod's own
   default* (spacing-sets at 1.25 vs 2.0 = 2.56× the candidates).
   Mechanism verified in bytecode: at datapack load it rewrites placement
   JSON generically — `spacing`/`separation` scaled, `frequency` divided —
   for **every** structure set except `minecraft:concentric_rings`.
   That covers vanilla, RS advanced, IDA, Cataclysm, YUNG enhanced and
   (field-name permitting) SkyLands sets alike. It is the one shipped
   lever that reaches the whole stack. `customSpreadFactors` (per-set,
   0 = disable) is unused.
2. **mineaero-core gradient (built, not shipped)** — defaults:
   `enabled=true`, `surface_floor=0.25`, ramp 1,000→15,000 blocks from
   origin (smoothstep), `global_density_scale=1.0`,
   `underground_multiplier=0.7` for only 3 vanilla sets
   (`minecraft:mineshafts`, `ancient_cities`, `trial_chambers`).
   Deterministic roll per (world seed, set id, chunk). Coverage verified
   in bytecode: the mixin hooks the concrete template method
   `StructurePlacement.isStructureChunk`; RS `AdvancedRandomSpread`,
   Cataclysm, YUNG `EnhancedRandomSpread` and SkyLands `IslandDensitySpread`
   all route through it (override-and-call-super, or inherit). Known
   shortcut (documented in code): a placement shared by two sets keeps the
   first set id found. Concentric-rings sets are thinned per ring chunk;
   `/locate` can then point at a gated-out ring position (cosmetic edge,
   same class as SparseStructures' `FixLocateDistance` concern).
   **No unit tests exist** for `DistanceGradient` — add one when building.
3. **Per-mod generated configs (not shipped, unverified lever)** —
   CristelLib writes `config/cristellib/<mod>/structure_placement_config.json5`
   mirroring datapack spacing/separation/salt for ~30 mods (incl.
   Alex's Caves, Graveyard, D&T, Structory, Spelunkery); a
   `vanilla_structures/placement_structure_config.json5` does the same for
   vanilla sets. Whether edits persist/are read after generation is
   unverified — CristelLib titles them "Automatically generated".
   YUNG's per-mod `.toml`s contain no spacing keys (checked). RS ships no
   spacing config (loot only). SGI (`structure_generation_improver.json`)
   shapes terrain around structures; no density control. Structurify config
   is empty and not shipped. `structures-common.toml` is a joke config
   (magicNumber=42), no density.
4. **Alex's Caves** — `alexscaves-general.toml`: cave-biome mean separation
   2,000 blocks, spacing-randomness 0.45. No per-set spacing config; the
   spacings live in its datapack sets (→ SparseStructures custom factors
   or CristelLib config are the levers).

## Phase 2 — ranked smallest effective fix (NOT implemented)

Target used for sizing: back to ≤16–24 starts per 48×48 near origin
(frozen level), without making far-field rare structures unfindable.

### 1. (Recommended) Ship mineaero-core + restore SparseStructures to its default, then measure once and tune

- Ship the already-built gradient mod (pin wiring below) with a shipped
  config: defaults as-is except expand `underground_structure_sets` to the
  dense underground sets (all 14 `alexscaves:*` sets, `terralith:underground`,
  `terralith:underground_dungeon`, `bettermineshafts:mineshafts`,
  `repurposed_structures:mineshafts_overworld`, `spelunkery:*` set).
- Raise shipped `spreadFactor` 1.25 → 2.0 (the mod's own default):
  spacing-set density ×0.39 vs today, frequency-set density ×0.625.
- Combined near-origin thinning vs today ≈ ×0.39 × floor(0.25) ≈ ×0.10 for
  spacing sets → estimated ~100–165 → ~15–30 per 48×48. Far-field
  (≥15k blocks) thinning is ×0.39 (no gradient) — rare boss sets
  (spacing 100–400) stay findable, unlike a uniform ×8–10 cut.
- Then **one boot measurement** (coordinator slot): starts per 48×48 at
  origin ring and at a ≥15k ring, same seed/analyser as Dec 6
  (`research/candidate-trials/wg_analyze.py`). Tune only
  `global_density_scale` / `surface_floor` / `spreadFactor` from that
  measurement — single-variable, no blind constants.
- Why not gradient alone: at defaults it only tapers ≤15k; far-field
  density stays at today's stacked level (loot/lag problem persists
  everywhere else). Why not Sparse alone: see "config-only" below.

### 2. Alex's Caves per-set SparseStructures factors (add if measurement confirms)

`customSpreadFactors` in the already-shipped SparseStructures config —
no new files: e.g. `alexscaves:ocean_trench` ×8 (≈ spacing 16 effective),
`dino_bowl`/`forlorn_canyon` ×4, `abyssal_ruins` ×4,
`acid_pit`/`cake_cave`/`ferrocave` ×3, or 0 (disable) for any set the user
doesn't want. Numbers to be set from the Phase-2 boot measurement, not now.

### 3. Config-only, no mod shipping (fallback if the user rejects a new jar)

SparseStructures `spreadFactor` 1.25 → 2.5–3.0 plus the §2 per-set factors
for Alex's Caves. This *can* reach the numeric target for all datapack
sets (mechanism verified, §Density controls 1), but: (a) no distance
taper — spawn-area progression skipping is only fixed by making the whole
world sparse, pushing spacing-100+ boss structures to effective
250–1,000+ spacing; (b) SkyLands `density_spread` field names unverified
against the generic rewriter; (c) any future code-registered set bypasses
it silently. Acceptable fallback, strictly worse than §1.

### 4. Per-mod CristelLib / vanilla_structures configs — not recommended

~30 generated files, unverified whether edits are honoured, and still no
distance taper. Only useful as a surgical lever if §1+§2 leave one mod
dominating the measurement.

### 5. Mod subset removal (Dec 6 recommendation 1) — user decision, biggest lever

Removing/duplicating sets (e.g. one of RS/D&T/WDA as main dungeon set)
reduces nominal ex-Alex by at most ~90/662 — it does **not** fix the
problem by itself now that Graveyard/Terralith/Astral/create_ltab are in.
Not required if §1 measures on target.

### Pin-wiring spec for §1 (the only "build" work; no new code)

Inputs: all datapack structure sets present at runtime. Gradient:
smoothstep acceptance `floor@c≤1000 → 1@c≥15000`, × `global_density_scale`
everywhere, × `underground_multiplier` for listed sets; deterministic
SplitMix64 roll (seed, setId, chunkX/Z) — as implemented in
`DistanceGradient.java`. Config surface: `config/mineaero_core-common.toml`
(`enabled`, `surface_floor`, `ramp_start_blocks`, `ramp_end_blocks`,
`global_density_scale`, `underground_multiplier`,
`underground_structure_sets`) — as implemented in `MineaeroConfig.java`.

Steps, following the Alternate Current pattern exactly:
1. Build jar in a coordinator JVM slot (Gradle is `-Xmx2G` in
   `mineaero-core/gradle.properties` = heavy JVM by coordinator rules;
   CI already compiles it via `.github/workflows/validate.yml`).
   Add a unit test for `DistanceGradient.acceptance/roll` first.
2. Vendor the jar: `vendor/mineaero-core/mineaero_core-0.1.0.jar`
   (cf. `vendor/alternate-current/…jar`, tracked).
3. `pakku/full-source/export-pins.json`: add embedded pin
   `"mods/mineaero_core-0.1.0.jar": "<sha512>"` (embedded pins are
   SHA-512 per `tools/validate-pack.py`; `overrides.sha256` stays SHA-256).
4. `pakku/full-source/overrides.sha256`: add
   `<sha256>  .pakku/overrides/mods/mineaero_core-0.1.0.jar` and mirror the
   jar privately under `.pakku/overrides/mods/` (verified by
   `pakku/stage-private-inputs.sh`).
5. Ship `overrides/config/mineaero_core-common.toml` (+ its
   `overrides.sha256` line, pattern cf. chunksmith in `b187d12`) and bump
   `overrides/config/sparsestructures.json5` `spreadFactor` 1.25 → 2.0
   (+ regenerated sha line). Fence: `python3 tools/check.py` (note: ruff is
   absent on this box — CI installs `ruff==0.17.5`; all other fence
   components pass locally today: validate-pack, CSVs, pakku inventory,
   56 unit tests).
6. Boot-measure (slot-gated), tune §Phase 2.1 constants, re-ship.

## Decisions needed from coordinator/user

1. Approve §1 (pin + build slot + shipped config) vs §3 (config-only)?
2. Target: frozen-16 level, or a slightly richer 24?
3. Alex's Caves: keep all 14 sets tuned (§2), or disable the
   spacing ≤6 sets outright?
4. Slot for the Gradle build and the two boot measurements (origin +
   ≥15k far-field ring)?

## Phase 2 measurement (2026-12-15, sessions 031)

Shipped config as measured: SparseStructures `spreadFactor 2.0` +
mineaero-core defaults (`surface_floor 0.25`, ramp 1000→15000,
`global_density_scale 1.0`, `underground_multiplier 0.7`, expanded
underground list). Method: dedicated server (disposable copy
`server-density-031`, seed 20261124 = Dec 6 seed), forceloaded
48×48-chunk areas at origin and at ~15,000 blocks (chunk x 937–984),
RCON-driven, chunk starts counted from saved region files with
`analyze_density.py` (same NBT `structures.starts` definition as
`wg_analyze.py`). Server boot smoke: mod loads, `Done` ~91 s.

| Area | Chunks | Start chunks | Distinct | Scaled to 2304 |
|---|---:|---:|---:|---:|
| Origin (≤~540 blocks from 0,0) | 2,304 | **8** | 8 | 8 |
| Far ring (~15,000 blocks) | 1,884 of 2,304 | 29 | 28 | **≈35** |
| Dec 6 frozen / B / C (for scale) | ~2,304 | 16 / 47 / 64 | 8 / 11 / 25 | — |

- **Target ≤24 near origin: PASS with 3× margin (8).** Origin starts:
  1 each of graveyard small_mountain_grave, notenoughtrials
  trial_safehouse, alexscaves underground_cabin, mowziesmobs
  wrought_chamber, minecraft ancient_city, terralith
  underground/mining_outpost, astralsorcery dig_site, nova_structures
  wild_ruin.
- **Far/origin ratio ≈4.4×** (35.5 scaled vs 8) matches the gradient
  design (acceptance 0.25 near origin → 1.0 at 15k). Far density
  (≈35) sits below Dec 6 B/C (47/64) thanks to SparseStructures 2.0;
  the gradient extends that thinning near spawn instead of flattening
  the whole world. If a future decision wants far ≤24 as well, the
  knob is `global_density_scale ≈0.65` in the shipped config — not
  applied (target was near-origin; defaults stand as measured).
  Conversely `surface_floor 0.5` would put origin ≈16 (frozen level)
  if 8 feels too empty in playtest — also not applied.
- **Alex's Caves verdict: NO per-set factors, NO disables.**
  Across 4,188 measured chunks the densest Alex set is
  `underground_cabin` with 3 starts total (1 origin + 2 far); the
  spacing ≤6 sets (ocean_trench, dino_bowl, acid_pit, …) produced
  **zero** starts (0 of 4188 chunks) — cave-biome district filtering,
  same pattern as Dec 6. Far-ring max for any single structure is
  astralsorcery focal_point (3); nothing dominates. Caveat: one
  seed/one area pair — other cave districts could activate the dense
  sets elsewhere; if playtest reports an Alex's Caves dump, the
  §Phase 2.2 per-set factors remain the lever.
- **Generation-stall finding (separate bug, flag for follow-up):**
  far tiles at chunk columns x 953–968 and 969–984, z −24…−9
  reproducibly stall the main thread during generation (RCON/spark
  starved >10 min per attempt; at Xmx6G the stall ends in
  `OutOfMemoryError` in C2ME/worker threads, at Xmx7G in a hung
  server). A Dec 6-era watchdog crash dump shows the server thread in
  synchronous chunk loads during mass generation. With the shipped
  `max-tick-time=180000` a player generating such an area could trip
  the watchdog and crash the server. Not isolated to a mod here;
  needs a single-chunk repro with spark profiling. The far estimate
  above excludes those two tiles (512 chunks) and scales the rest.

Measurement path was failure-prone and is worth recording: piped
stdin is ignored by the server console (RCON required, and the
template's empty `rcon.password=` silently disables it); vanilla
caps `forceload add` at 256 chunks/command (tile 3×3); mass
forceloads trip the watchdog (measurement copy used
`max-tick-time=-1`, disposable copy only) and OOM generation workers
at Xmx6G. All measurement-server tweaks were in the disposable copy;
shipped configs are untouched by them.

## Addendum: sessions 4–7 and cut-losses acceptance (2026-12-15)

Coordinator reaped the session-7 shell/JVM to free the lock (verified
2026-12-15 02:21 −08:00: no density031 shells or JVMs of mine remain;
only the coordinator's `multi031-restart` java runs). World/artifacts
preserved on disk. Per user decision (cut losses, no more boots):

- **Accepted origin figure: 8 starts / 48×48** (2,304 chunks,
  complete) — under the 24-target. Alex's Caves origin verdict stands
  (cabin 1 of 8, no dominance).
- **Accepted far figure: ~19 / 2304 scaled from tiles 1–3 partial**
  (864 chunks, 7 starts → 7 × 2304/864 ≈ 18.7) — under 24-target.
- **Discrepancy on record:** session 7 (Xmx7G) subsequently completed
  tiles 4–7 before the cut-losses reap, bringing the saved far data
  to 1,884 chunks / 29 start chunks / 28 distinct (≈35 scaled to
  2304, max single structure astralsorcery focal_point = 3, Alex's
  Caves cabin = 2, all other Alex sets = 0). The fuller saved data
  therefore scales higher than the tiles 1–3 partial the user
  accepted. Both numbers are preserved above/in the world files;
  integration can adjudicate. Neither changes the origin verdict.

Session history (all in disposable copy `server-density-031`):

- **Session 4:** RCON socket timeout (120 s) during far generation
  burst — commands queue on the saturated main thread. Reaped.
- **Session 5:** staggered one-tile-at-a-time delivery works:
  tiles 1–3 generated+saved (864 chunks, 7 starts). Tile 4
  (chunks x 953–968, z −24…−9) reproducibly hangs: RCON/spark
  starved >10 min (two attempts, 600 s client deadline each).
- **Session 6:** first new tile times out; log shows
  `java.lang.OutOfMemoryError` in `c2me-worker-*`/`Worker-Main-*`
  threads at Xmx6G — **heap exhaustion during generation bursts is
  the root cause class** behind the timeouts/stalls (GC death spiral
  → worker OOM), not a single-tile deadlock. Shell then SIGTERM'd.
- **Session 7:** Xmx7G (disposable copy only): tiles 4–7 complete
  (→1,884 chunks / 29 starts); both remaining z = −384-row tiles
  (x 953–968 and 969–984, z −24…−9) hang again; session shell
  received SIGTERM during the retry (cause not determined — no OOM
  lines in that attempt's log; coordinator reaped per cut-losses).

Findings carried forward:

- **Tile stall + prod watchdog relevance:** chunk columns
  x 953–984, z −24…−9 stall generation main-thread-wide every
  attempt (crash dump: server thread in synchronous chunk loads;
  spark "Timed out waiting for world statistics" each minute). The
  shipped template's `max-tick-time=180000` would convert such a
  stall into a watchdog server crash if a player generates a
  similar area. Root cause unisolated (candidates: SGI shaping,
  C2ME sync loads, structure/feature sync `getChunk` calls);
  needs a single-chunk repro with spark profiling. Separate bug,
  not a density-config issue.
- **C2ME-worker OOM at 6G:** mass-generation bursts OOM generation
  workers at the pack's Xmx6G server setting; Xmx7G got further but
  still stalled on the z-row tiles. Relevant to the pack's heap
  floor discussions independently of structures.
- **RCON lessons:** piped stdin is ignored by the dedicated-server
  console (use RCON); the template's empty `rcon.password=` silently
  disables the RCON listener (force-set a password in measurement
  copies); vanilla caps `forceload add` at 256 chunks (tile 3×3);
  RCON socket timeouts must exceed main-thread saturation windows
  (120 s socket / 600 s deadline used; stagger tiles with
  save-all between).

No further boots for this item. Shipped state stands as in
`dcc1459` + the Phase 2 section above; integration is the
coordinator's.

## Appendix: all jars carrying structure sets (client-test-029)

Nominal OW = pre-biome candidates per 48×48 at datapack values, before
SparseStructures (shipped 1.25 would divide spacing-sets by 1.56).
`—` = other-dimension only or unquantified placement fields.

| Jar | Sets | Nominal OW |
|---|---:|---:|
| alexscaves-2.0.10.jar | 14 | 1,292.9 |
| graveyard-NEOFORGE-4.0.1+mc1.21.1.jar | 18 | 116.2 |
| Terralith_1.21.1_v2.6.2_Neoforge.jar | 7 | 59.9 |
| dungeons-and-taverns-v4.4.4.jar | 34 | 47.5 |
| AstralSorcery-2.0.3.59.jar | 6 | 38.6 |
| YungsBetterDungeons-1.21.1-NeoForge-5.1.4.jar | 5 | 35.3 |
| create_ltab-4.1.1.jar | 19 | 33.6 |
| FarmersStructures-1.0.6-1.21.1_neoforge.jar | 20 | 26.4 |
| mowziesmobs-1.21.1-1.8.2.jar | 4 | 21.3 |
| idas-1.14.0+1.21.1-neoforge.jar | 8 | 20.4 |
| repurposed_structures-7.5.22+1.21.1-neoforge.jar | 37 | 17.2 |
| create_aeronautics_Structures-1.0.0-neoforge-1.21.1.jar | 3 | 16.8 |
| loconautics-0.1.4BETA.jar | 1 | 16.0 |
| betterarcheology-neoforge-1.21.1-1.3.9.jar | 3 | 15.2 |
| friendsandfoes-neoforge-5.0.7+mc1.21.1.jar | 4 | 13.3 |
| NotEnoughTrials-1.21-v7.1-Neoforge.jar | 3 | 13.1 |
| Galosphere-1.21.1-1.5.5-NeoForge.jar | 2 | 12.5 |
| born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar | 31 | 11.8 |
| thaumaturge-1.21.1-NeoForge-1.1.0.jar | 2 | 11.5 |
| Structory_26.2_v1.3.7.jar | 5 | 11.2 |
| L_Ender's Cataclysm 1.21.1-3.33.jar | 11 | 10.8 |
| extradelight-2.7.2.jar | 1 | 10.2 |
| supplementaries-1.21.1-4.1.6-neoforge.jar | 2 | 8.8 |
| taxtg-2.0.1-neoforge-1.21.1.jar | 5 | 8.5 |
| YungsBetterMineshafts-1.21.1-NeoForge-5.1.1.jar | 1 | 6.9 |
| aeronautics_military_structures-0.0.1.jar | 1 | 5.8 |
| beekeeperhut-neoforge-3.0.5+mc1.21.1.jar | 1 | 5.2 |
| IDA_v2.1.3-1.21.1.jar | 2 | 4.0 |
| YungsBetterJungleTemples-1.21.1-NeoForge-3.1.2.jar | 1 | 4.0 |
| YungsBetterWitchHuts-1.21.1-NeoForge-4.1.1.jar | 2 | 4.0 |
| spelunkery-1.21.1-0.4.5-neoforge.jar | 1 | 4.0 |
| villagesandpillages-neoforge-2.0.0+mc1.21.1.jar | 1 | 4.0 |
| Ribbits-1.21.1-NeoForge-4.1.6.jar | 1 | 3.7 |
| BOMD-NeoForge-1.21-1.3.3.jar | 4 | 3.6 |
| integrated_villages-1.4.0+1.21.1-neoforge.jar | 2 | 3.6 |
| Apotheosis-1.21.1-8.9.0.jar | 1 | 3.4 |
| t_and_t-fabric-neoforge-1.13.11.jar | 3 | 3.3 |
| YungsBetterDesertTemples-1.21.1-NeoForge-4.1.5.jar | 1 | 2.6 |
| aeronauticsdiscovery-2.4.0.jar | 1 | 2.2 |
| aerowarptics-1.3.0.jar | 1 | 2.2 |
| takesapillage-neoforge-1.0.13+mc1.21.1.jar | 1 | 2.2 |
| tombstone-neoforge-1.21.1-9.5.6.jar | 1 | 2.2 |
| DungeonsArise-1.21.1-2.1.68-release.jar | 2 | 2.1 |
| ars_nouveau-1.21.1-5.14.0.jar | 1 | 1.8 |
| planetary_expansion-1.0.5.1.jar | 1 | 1.8 |
| VanillaBackport-neoforge-1.21.1-1.2.2.jar | 1 | 1.7 |
| irons_spellbooks-1.21.1-3.16.4.jar | 3 | 1.2 |
| tidal-towns-2.0.jar | 1 | 1.0 |
| YungsBetterOceanMonuments-1.21.1-NeoForge-4.1.2.jar | 1 | 0.9 |
| ISS_v1.2.0-1.21.1.jar | 1 | 0.7 |
| DungeonsAriseSevenSeas-1.21.x-1.0.4-neoforge.jar | 1 | 0.5 |
| structures-1.4.jar | 1 | 0.4 |
| YungsBetterStrongholds-1.21.1-NeoForge-5.1.3.jar | 1 | 0.3 |
| integrated_stronghold-1.2.0+1.21.1-neoforge.jar | 1 | 0.3 |
| ancient_remnants-1.5.2+1.21.1-neoforge.jar | 6 | — (configurable field) |
| BetterNether-21.0.34.jar | 10 | — (nether) |
| Jadens-Nether-Expansion-2.4.1.jar | 4 | — (nether) |
| Nullscape_1.21.x_v1.2.14.jar | 3 | — (end) |
| SkyLands-Reimagined-NeoForge-1.21.1-v0.9.5.1.jar | 38 | — (own dimension) |
| aether-1.21.1-1.5.10-neoforge.jar | 3 | — (aether) |
| deep_aether-1.21.1-1.1.5.1.jar | 1 | — (aether) |

Plus vanilla `minecraft:` sets (villages, mineshafts freq 0.004–0.01,
stronghold rings, …) — frozen-16 baseline already includes these; not
double-counted above.
