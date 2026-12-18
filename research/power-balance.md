# Power balance and progression (consolidated 2026-12-15)

Consolidated dated evidence; each section preserves its original source path and heading anchors. Applies only to the inputs and conditions named in that section.


<!-- consolidated from research/power-generation.md -->

<a id="power-generation-balance-framework"></a>
## Power generation balance framework

[data: power-generation.csv](power-generation.csv) — every shaft-power (kinetic/SU)
and Forge Energy method shipped in 0.1.0, with minimal/typical/maximum setups,
footprints, and two 0–100 scores so methods can be compared and tuned by config.

<a id="reading-the-csv"></a>
### Reading the CSV

- **SU capacity is RPM-invariant.** A kinetic source rated 1,024 SU delivers 1,024 SU
  at 64, 128, or 256 RPM (gearing trades speed for torque; total power is conserved).
  `power_64/128/256rpm` therefore repeat the capacity for kinetic rows, and only vary
  where the source itself is RPM-bound (e.g. AeroEngine turboshaft 16→256 RPM).
  Fixed-output sources (Creative Motor, AeroEngine gas turbine) ignore the axis.
- **FE rows** are FE/t at the stated setup. Converters (alternators/generators/motors)
  carry a `conversion_ratio`: the sustained exchange rate between shaft SU and FE/t
  (e.g. STA Generator 0.125 FE/t per SU load from bytecode; Electro Energetics
  alternator 1 SU/W ÷ 34 W per FE/t ≈ 0.029 FE/t per SU, capped at 100 kW).
- **Footprint** counts blocks the typical setup occupies including its boiler/tank/
  fuel infrastructure, estimated from build recipes. `power_per_footprint_typical`
  is typical power ÷ footprint in the row's own unit — compare within a type only.
- Values marked *estimate/under construction* in `notes` are formula-derived from
  config defaults or bytecode constants, pending in-game metering (goggles/`/luck`
  readouts). They are starting points for balancing, not measurements.

<a id="input-score-0100-harder-higher"></a>
### Input score (0–100, harder = higher)

How expensive the *ongoing input* is to obtain and sustain, per unit energy:

| Band | Meaning | Examples |
|---|---|---|
| 0–10 | Free/infinite, passive | water/wind flow, creative sources (100) |
| 10–25 | Trivial renewable, no labor | coal/charcoal from trees, player cranked intermittently |
| 25–40 | Renewable with processing or attention | blaze cakes, refined diesel, mo upkeep |
| 40–55 | Mined finite or mid-tier processing | uranium veins, kerosene refining chain |
| 55–75 | Rare/biome/structure-gated or hazardous | energized vis nodes, reactor coolant logistics |
| 75–100 | One-time capture, boss-tier, or creative-only | warden-captured sculk engine, Yin Yang |

Adjustments: +10 if a player must actively drive it (crank/treadmill), −10 if fully
passive/automated once built. Fuel *consumption rate* is in `fuel`/`notes`; score the
supply chain, not the burn rate (burn rate is a config knob).

<a id="setup-cost-score-0100"></a>
### Setup cost score (0–100)

One-time build cost of the *typical* setup, anchored on material tiers:
wood/stone/simple iron ≈ 0–10 · iron machinery ≈ 10–25 · brass/gold/redstone ≈ 20–40 ·
diamond/netherite/endgame ≈ 45–70 · nether-star/unique quest items ≈ 75–100.
Capped at 100. Minimal/maximum setup materials are in the setup description columns.

<a id="upgrades-and-tiers-worth-special-attention"></a>
### Upgrades and tiers worth special attention

- **Create Engines turbochargers**: exhaust-driven boost (up to ~0.3 bar single, more
  stacked/twin), variable-geometry vanes (low-rev spool vs top-end flow), anti-lag
  (burns exhaust fuel off-throttle), intercoolers, wastegate limits on the value
  panel. Boost converts directly to fuel metering demand — the main balance knob is
  `fuelConsumption` + boost limits, not raw torque. Wear/failure is a real upkeep cost.
- **Steam boiler levels**: boiler level = min(size, heat, water) 0–9; each level needs
  4 blocks/level of tank beyond the first and active heating. Blaze cakes superheat to
  reach level 9 without oversizing. DnD boiler blocks, Burner Fuel reserve, and the
  Create Engines Reboiler are *multipliers on this ladder*, not separate generators —
  balance them via boiler heat/water config, not engine count.
- **AeroEngine gearboxes**: gas turbine is constant-64 RPM; its gearbox returns a
  capacity *coefficient* lerped 128→1,024 by redstone, which Create multiplies by
  RPM — actual 8,192→65,536 SU. Turboshaft's coefficient is a constant 512 across
  its 16–256 RPM range — actual 8,192→131,072 SU. Module count scales thrust, not
  SU (one combustor binds one gearbox). Throttle curves are the knob.
- **Portable Engine (Simulated)**: config capacity 64 is likewise a per-RPM
  coefficient; generated speed is 32 RPM (64 superheated on blaze cake), so one
  engine delivers 2,048 SU (4,096 superheated) — not 64.
- **Fantasizing engines** (8,192 SU free-input, Yin Yang 32,768) dwarf every survival
  source per footprint — either they have hidden inputs (verify in-game) or
  `create_fantasizing-server.toml [engines] *_stress_provide` is the first knob to turn.
- **Nuclear (Create Nuclear / STA / Geology reactor)**: output scales with reactor
  size and rod layout (proximity bonuses/penalties, coolant), rod lifetime is short
  (3 min uranium sets) — input score is dominated by rod replacement logistics and
  radiation handling, both config-tunable (`[rods]`, `[ReactorHeat]`).

<a id="tech-progression-ordering-2026-12-13"></a>
### Tech progression ordering (2026-12-13)

The CSV's `unlock_era` column places each method in an era band derived
from `setup_cost_score` (early ≤25 · mid 26–44 · late 45–70 · endgame
71–99, plus `creative`/`none`). [Tech progression audit](power-balance.md)
judges *when* methods unlock against settled anchors (balloon early,
powered flight materials-gated, nuclear at large steam, cheapest steel
wins) and flags cross-era inversions. Ordering proposals obey the same
±50%/knob cap as balance sweeps.

<a id="config-audit-2026-12-13"></a>
### Config audit (2026-12-13)

Performance/server mods checked against upstream guidance; shipped configs live in
`overrides/config/` (tracked reference) mirrored into the private Pakku inputs:

- **ServerCore**: upstream `OPTIMIZED.md` preset applied (both files; happy-ghast
  breeding block dropped — 1.21.6 feature, absent in 1.21.1). Dynamic settings will
  override `server.properties` distances within their min/max bands.
- **ModernFix**: already pack-tuned (`dynamic_resources`, `faster_item_rendering`,
  `ingredient_item_deduplication` on per MC-Optimization-Guide). No change.
- **GeneratorAccelerator2**: already CPU-first (`takeOver=false`, GPU off) per pack
  catalog intent. No change.
- **Lithium / C2ME / FerriteCore / Spark**: upstream defaults are the recommendations;
  no shipped overrides. C2ME enhanced autosave default kept.
- **Chunksmith**: LOD store auto-enabled on dedicated (intended: clients download it).
- **FastAsyncBackups / FastAsyncWorldSave**: no config files generated; FAB per
  [Learn](../AGENTS.md#worlds-and-rollback) does not schedule backups and exposes
  commands to non-ops — restrict permissions in any public deployment, or rely on
  off-instance backups as documented.
- **AutoModpack is not in the pack** (intake row 1 trial-failed; not promoted).
  If added later, start from its hosted-pack defaults (modpack-host on server,
  client syncs; see the trial config in the retired intake harness).

2026-12-18 correction (config audit follow-up): this dated snapshot is superseded for three items — spark now ships `overrides/config/spark/config.json` (`backgroundProfiler=false`, `backgroundProfilerEngine=java`, `disableResponseBroadcast=true`; `useOsTmpDir` removed from config; the JVM system property `spark.useOsTmpDir=true` is set by the server `user_jvm_args.txt` and by `mineaero-core` 0.1.3 during mod construction on client and server); ModernFix has only `mixin.perf.dynamic_resources=true` and `mixin.perf.faster_item_rendering=true` overrides (the `ingredient_item_deduplication` line was removed in `1b28abc`); Chunksmith throttle values and `dispatchMaxConcurrent=200` are pinned 5.1.1 defaults with only `worldEnterPregen=false` and `lodEnabled=false` changed. See [config audit follow-up fixes](archive/dec-2026-audits.md#config-audit-fixes-2026-12-18).

Power-method config knobs are listed per row in the CSV (`config_knob`); no gameplay
power values were retuned by this audit — proposals belong in playtest, using the
scores above to compare before/after.


<!-- consolidated from research/tech-progression-audit.md -->

<a id="tech-progression-ordering-audit-2026-12-13"></a>
## Tech progression ordering audit — 2026-12-13

When each power tier unlocks, measured against the era it is supposed to
unlock in. Companion to the [power framework](power-balance.md) /
[power-generation.csv](power-generation.csv) (which scores *how strong* a
setup is per effort); this audit scores *when* it arrives. Balance workflow bands stay within-type; ordering
is cross-type and cross-mod, so it lives here.

<a id="settled-design-grilled-2026-12-13"></a>
### Settled design (grilled 2026-12-13)

- **Spine:** parallel branches, soft era bands, per-player pacing. No hard
  recipe locks between branches in this pass.
- **Flight:** basic balloon early (first session); powered flight gated on
  **materials**. Balloon-vs-exploration tradeoff accepted, note-only.
- **Nuclear:** mid-game alternative power path, anchored at **large steam**;
  timing gated by **processing cost**, not spawn rarity. All three reactor
  mods (Create Nuclear, STA, Geology turbine) stay parallel. Scaling
  uncapped. Rod lifetime → middle ground via config proposal.
- **Geology/TFMG:** optional-but-attractive branch. Some exclusive materials
  allowed under a *soft* guardrail (cross-branch dependencies flagged, OK
  when era-appropriate). Attractiveness also via power numbers.
- **Steel:** unified to one steel; **cheapest chain by material/setup cost
  wins** — unification must never make steel harder than today's cheapest.
- **Method:** eras reuse the CSV setup-cost bands. Flag = cross-era
  inversion/skip only; within-era variance tolerated. Scope = power
  methods + steel + flight entry. Geology judged on intended recipes; the
  stock uppercase-recipe defect is a probe item, not designed around.
- **Deliverable:** this audit + `unlock_era` column + config proposals
  within the ±50%/knob/sweep cap. No recipe/worldgen gates, no configs
  applied in this pass.

<a id="era-mapping"></a>
### Era mapping

From the setup-cost anchors in [Power generation balance framework](#power-generation-balance-framework):

| Era | setup_cost_score | Anchor materials |
|---|---|---|
| `early` | ≤ 25 | wood/stone/simple iron, iron machinery |
| `mid` | 26–44 | brass/gold/redstone machinery |
| `late` | 45–70 | diamond/netherite/endgame |
| `endgame` | 71–99 | nether-star/unique quest items |
| `creative` | — | creative-only reference rows (never retuned) |
| `none` | — | placeholder rows (power 0) |

`unlock_era` in the CSV is the era band of the row's **typical** setup
score — deterministic and reproducible across sweeps. Cheapest-*entry*
(minimal setup) gaps are flagged below where they cross an era; measuring
them properly needs the JAR probe (see Probes).

Current placement: early 9 · mid 7 · late 14 · endgame 2 · creative 2 ·
none 1.

<a id="findings"></a>
### Findings

<a id="in-era-no-flag"></a>
#### In-era (no flag)

- **Early mechanical cluster** (hand/crank wheels, water wheels, windmill,
  treadmill, Portable Engine): all `early`, consistent with first-session
  play. The Simulated Portable Engine at `early` matches early balloon-era
  ship power.
- **Locomotive** (`mid`, 35) sits inside the steam progression it extends.
- **Combustion engines** (`late`, 50) and **TFMG Large Engine** (`late`,
  55): late by materials, as intended for the optional industrial branch.
- **Steam ladder itself** spans `early` entry (passive L0) to `late`
  typical (L4+/L9): an intended internal ladder (boiler level = time +
  materials), not an inversion. The nuclear anchor below is read on the
  typical basis, matching the column semantics.

<a id="flags"></a>
#### Flags

| # | Method | Finding | Basis |
|---|---|---|---|
| F1 | Reactor + Turbines (STA) | Typical setup scores 80 = `endgame`, one era above the large-steam (`late`) anchor. Create Nuclear (70) and Geology turbine (65) sit `late`, in-era. | CSV typical scores. **Downgraded by probe:** entry materials cost `late` for all three — see Probe results. |
| F2 | All three reactors | Cheapest *entry* (smallest reactor materials + rod fabrication chain) is unmeasured — CSV minimal powers are estimates pending metering, and no minimal-setup cost score exists. The processing-cost gate (settled design) cannot be verified until entry is costed. STA has no config knob for rates (hardcoded per CSV), so its processing cost is whatever the default chain is. | Probe P2/P3 |
| F3 | Steel (all chains) | **Blocker for the flight era.** Powered flight is materials-gated, but no steel chain is costed in-repo: TFMG, Geology (svack alloying), STA (`steel_ingot`), and Alloyed (fueled stationary forge produced steel in its trial) all imply steel routes. Cheapest-by-material-cost cannot be named yet. | **Resolved by probe** — canonical = Alloyed heated mixing, `early` band. See Probe results. |
| F4 | Compact Hydraulic / Wind Engine (Fantasizing) | `late` (45) with free input (10) and minimal = typical = 1 block: entry *is* the typical setup, so the late score rests entirely on unverified block materials. If the block is honestly mid-tier materials, this is a cross-era skip (4,096 SU free-input beside mid steam). Sweep #1 already halved output; ordering needs the recipe, not another nerf. | **Closed by probe:** conduit/heavy-core access + sequenced assembly justify `late`. See Probe results. |
| F5 | Sculk Engine | `late` (70) by setup score, but entry requires capturing/using a warden frame — access-gated, not materials-gated. Likely `endgame` in practice. | CSV notes; verify at probe |
| F6 | Vis Generator, Enigmatic Engine | `late` by score, but progression depth (Thaumaturge node infrastructure) and fuel/output (Enigmatic: TBD) are unverified. Era placement provisional. | CSV pending-metering notes |

<a id="flight-eras-from-engine-rows"></a>
#### Flight eras (from engine rows)

Basic balloons have no CSV row — `early` by the settled decision, not by
score. Powered flight spans the adjacent bands its engines score:
Turboshaft `mid` (40), Gas Turbine `late` (45). Under the materials gate,
the powered-flight era is provisionally **`late`**, pending F3: if
cheapest steel measures `mid`, the gate era drops with it and the audit
reopens that line. The mid/late span itself is within era-band tolerance.

<a id="nuclear-entries-from-reactor-rows"></a>
#### Nuclear entries (from reactor rows)

Anchor = large steam, `late` typical. Create Nuclear and Geology turbine
typical setups sit in-era; STA flags F1 on typicals. Entry-basis verdict
waits on F2. Scaling above the anchor is **not** flagged (uncapped by
decision); only entry timing is audited.

<a id="config-proposals-proposal-only-50-cap-inherited"></a>
### Config proposals (proposal-only, ±50% cap inherited)

| # | Knob | Proposal | Notes |
|---|---|---|---|
| P-core | `createnuclear-server.toml [rods]` lifetimes (3,600 ticks) | → 5,400 ticks (+50%, cap edge) | The settled rod-lifetime middle ground. +50% is the strongest step the cap allows; anything longer is a beyond-cap decision. |
| P-cond | Geology reactor rod lifetime | Mirror +50% **iff** a lifetime knob exists in `create_geology` config | Knob existence unverified (CSV: "create_geology config (reactor)"). Verify at probe; if hardcoded, beyond-cap. |
| — | STA reactor/rod rates | No proposal | No knob found (hardcoded, per CSV). Beyond-cap/no-knob. |
| — | Uranium processing cost | No proposal | STA config exposes radiation/worldgen only. Changing processing cost needs a datapack gate — deferred to a later decision round per scope. |

No other knob changes are proposed by this pass: power magnitudes remain
the balance workflow's turf ([balance-runs](power-balance.md) sweep #1
already applied for Fantasizing/ Electro Energetics/ Vis).

<a id="probes-fact-finding-the-audit-could-not-do-from-the-repo"></a>
### Probes (fact-finding the audit could not do from the repo)

Private JARs are not in this clone; each probe names the exact pin.

- **P1 — Steel chains (F3).** Extract steel-ingot recipe JSONs from pinned
  JARs: TFMG CE `o8aSx7yp`, Geology `fEowlQGd`, STA (CF 10244063), Alloyed
  `VtGEohEU`. Resolve tags to cheapest member; cost machinery + materials
  against the era anchors (material/setup cost only — no wall-clock, no
  prospecting). Output: canonical chain = cheapest, its era, and
  conversion recipes needed for unification (datapack — later round).
- **P2 — Reactor minimal entries (F1/F2).** Smallest-reactor recipe trees
  for Create Nuclear `uTHdAs6t`, STA, Geology (reactor + turbine): block
  materials and rod fabrication steps, costed on the same anchors.
  Compare entry era vs large-steam entry (active L1 + 1 large engine).
- **P3 — Uranium rod fabrication.** Enrichment/rod recipe steps and any
  config knobs for lifetime/rate in the three reactor mods; confirm
  P-cond and the STA no-knob finding.
- **P4 — Fantasizing block recipes (F4).** Crafting cost of the hydraulic
  and wind engine blocks; if < `late` materials, F4 becomes a confirmed
  skip for the next balance sweep.
- **P5 — Sculk/Vis/Enigmatic entry (F5/F6).** Warden-frame acquisition,
  node-infrastructure depth, Enigmatic fuel/output — in-game, per the
  framework's existing pending-metering list.

<a id="probe-results-2026-12-13-jar-static"></a>
### Probe results (2026-12-13, JAR-static)

Recipes extracted from the pinned JARs in the promote-473 run
(TFMG 1.3.3a, Geology 6.0.2, STA 0.7.0, Alloyed 3.0.12, Create Nuclear
2.0.2, Fantasizing 1.2.1-hotfix, Create 6.0.10). Result-based sweep over
all recipe JSONs; disabled (`neoforge:false`) stubs excluded.

**F3 resolved — canonical steel.** Entry recipes:

| Chain | Recipe | Machinery |
|---|---|---|
| Alloyed | heated mixing: 3× iron ingot + coal/charcoal → `alloyed:steel_ingot` | basin + lit blaze burner |
| STA | superheated mixing: iron tag + coal tag → `sta:steel_ingot` | basin + superheated burner (blaze-cake fuel) |
| Geology | filling: iron ingot in 250 mB lava → `unprocessedsteel`; deploying + reductant → `steelingot` | fluid handling + deployer |
| TFMG | industrial blasting: crushed raw iron/raw iron/dust + flux → molten steel; casting → `tfmg:steel_ingot` | industrial blast furnace multiblock |

Basin (andesite alloy) and blaze burner (iron plate + netherrack) are
iron-tier, so the canonical chain — **Alloyed heated mixing** — is the
cheapest by material/setup cost and lands in the `early` band
(borderline `mid` on the netherrack ingredient). Steel stops being the
binding constraint on the powered-flight era; engine-block recipes
(AeroEngine, in the bundled Aeronautics JAR) are the next probe if the
flight era needs tightening. Unification is tag-ready: Create Nuclear
casing/core and STA turbines already consume `c:ingots/steel` /
`c:plates/steel`, so the later datapack round needs conversions, not
recipe rewrites.

**F4 closed — no skip.** Hydraulic engine: sequenced assembly (32 loops)
on `sturdy_conduit` (conduit + obsidian plate) + prismarine fan blades.
Wind engine: sequenced assembly on `sturdy_heavy_core` (heavy core +
obsidian plate) + wool + wind charges. Conduit/heavy-core access plus
precision automation honestly justify `late`; the free-input anomaly is
inside the balance workflow's existing band handling, not ordering.

**F5 confirmed.** Sculk engine frame: mechanical crafting with sculk
catalyst + recovery compass (echo shards) + sculk shrieker. Entry is
deep-dark access-gated; effective era `endgame` despite the `late` score.
Column stays score-derived; treat F5 as the known exception.

**F1 downgraded; F2 mostly resolved.** Entry materials: Geology reactor
casing is stripped log/wood + zirconium ingot (cheapest casing; zirconium
access is the gate); STA entry is zirconium heat pipes/control rods +
steel-plate turbines via mechanical crafting; Create Nuclear casing is
brass casing + steel tag, core is uranium bucket + precision mechanisms +
steel. All three entries cost as `late` machinery/materials — in-era
against the large-steam anchor on an entry basis. F1 survives only as a
typicals artifact (STA typical 80). One open sub-item: Create Nuclear's
`reactor_controller` recipe consumes netherite + nether star; whether
the smallest blueprint reactor requires a controller is not decidable
from the recipe graph (assembly requirement lives in code/blueprints) —
in-game blueprint check still needed. Rod chains: Create Nuclear
yellowcake → enriched (custom machine) → mechanical-crafting rods; STA
oxide powder → pressing → pellet → `sta:enrichment_shaped` fuel rod
(zirconium); Geology five-stage canister/fluid chain (deepest).
Processing machinery exists in all three, so the processing-cost gate is
real but, for STA, untunable (hardcoded rates, no knob).

**P-cond resolved negative-ish.** No `create_geology` server config was
found in any searched run config directory (promote-473 client/server/
srtg), and the Create Nuclear knob is confirmed in generated config:
`createnuclear-server.toml [rods] uranium_rod_lifetime_ticks = 3600`
(graphite/thorium twins alongside). P-core stands exactly as proposed;
the Geology mirror has no verified knob to turn.

**Residual probes:** Create Nuclear controller requirement (in-game),
AeroEngine engine-block recipes (bundled JAR), Vis/Enigmatic in-game
depth and fuel (P5 remainder: only Sculk resolved statically).

<a id="non-goals-of-this-pass"></a>
### Non-goals of this pass

No configs applied, no recipe/worldgen gates (datapack round is separate),
no mod removals, loot/storage progression audit out of scope. Findings
F1–F6 are flags for probes and future sweeps, not retunes.


<!-- consolidated from research/balance-runs.md -->

<a id="balance-sweep-runs"></a>
## Balance sweep runs

Append-only log per the balance tuning loop in `AGENTS.md`.

<a id="sweep-1-2026-12-13-proposal-stage-awaiting-approval"></a>
### Sweep #1 — 2026-12-13 (proposal stage, awaiting approval)

Trigger: user request in thread. Scope: full framework (35 rows).
Medians: kinetic 96.4 SU/score (band 24.1–481.9), FE 54.1 (band 13.5–270.7).
Scoring population excludes converters, modifiers, propulsion, placeholders,
and creative-tier reference rows.

Out-of-band findings and proposals (awaiting whole-diff approval):

| Method | Score (×median) | Proposal | Knob |
|---|---|---|---|
| Compact Hydraulic Engine | 819 (8.5×) | stress_provide 8192 → 4096 (−50%) | create_fantasizing-server.toml [engines] |
| Compact Wind Engine | 819 (8.5×) | stress_provide 8192 → 4096 (−50%) | create_fantasizing-server.toml [engines] |
| Alternator (Electro Energetics) | 12.1 (0.22×) | wattFeTConversionRate 34 → 25 (+36% FE) | electroenergetics-server.toml |
| Vis Generator | 11.4 (0.21×) | energizedNodeVisPerPoint 6.0 → 7.5 (+25%) | thaumaturge-common.toml |

No-knob breaches (hardcoded capacities, no config to turn): Steam Engine small
9.7× / large 17× (endgame king by design), Hand Crank 0.11×, Crank Wheel 0.21×,
Gas Turbine 0.24×, Turboshaft 0.06×, Treadmill 0.01× (meme tier; knob exists but
+50% still leaves it far out). No proposals for these this sweep.
In-band watch: STA Reactor+Turbines at 4.93× (just inside the 5× edge).

Status: **applied 2026-12-13** (whole-diff approval). Shipped as tracked overrides +
private inputs (sha256 refreshed), pair/ZIP rebuilt, fresh boot `Done (103.947s)`
saved/clean stop; runtime configs show the new values live. CSV updated: Fantasizing
hydraulic/wind 8192→4096 (max 16384), Electro alternator typical 482→655 FE/t
(cap 2941→4000), Vis typical 400→500 FE/t. Steam/Turboshaft/Treadmill breaches
remain (no knob / meme tier) by design this sweep.

<a id="ordering-run-1-2026-12-1314-p-core-rod-lifetime"></a>
### Ordering run #1 — 2026-12-13/14 (P-core rod lifetime)

Trigger: tech-progression ordering audit ([tech progression ordering audit](#tech-progression-ordering-audit-2026-12-13))
settled rod lifetime as a "middle ground" via config proposal.

Change: `createnuclear-server.toml [rods]` uranium/graphite/thorium rod
lifetimes 3600 → 5000 ticks (+39%). The mod's config range caps lifetimes
at 5000, so the ±50% policy edge (5400) is unreachable; 5000 is the
maximum legal step. No CSV row values change (power estimates are
unchanged by lifetime), so `power-generation.csv` is untouched.

Boot evidence (dedicated, fresh world, Xmx6G):
- Attempt 1 (2026-12-13 22:20): SIGKILLed by memory pressure from an
  unlocked neighbor JVM (server-test-018, 10.4G) — not clean evidence.
- Attempt 2 (23:17): stalled at "Preparing spawn area: 63%" for 40 min
  at Xmx6G alone under the lock; timeout-killed. Diagnosed as a
  half-generated test world from the died attempts, not a config verdict.
- Attempt 3 (00:11, world moved aside as `world-stalled-backup`):
  **passed** — `Done (124.569s)`, saved, clean stop (exit 0).

Status: **applied 2026-12-14**. Server-only config (Create Nuclear server
config); no client mixin/config touched.

<a id="sweep-2-2026-12-13-grilled-q1q11-whole-diff-approved"></a>
### Sweep #2 — 2026-12-13 (grilled Q1–Q11, whole-diff approved)

Trigger: balancing pass on decisions flagged from Sweep #1 (steam 17× no-knob,
Fantasizing sculk/yin-yang untouched, dynamic-mass flight-feel, water-wheel vs fans).
Medians (cleaned + frozen this sweep): kinetic **93.70** (Yin Yang excluded as
creative-tier pending verification; band 23.4–468.5), FE **72.73** (converters
excluded by type; band 18.2–363.6). The `unlock_era` ordering column (sibling
tech-progression audit) now exists alongside these scores.

Framework amendments: second-axis flag (typical SU/block >10× type median or
typical >32,768 SU → named disposition required, not auto-nerf); median row judged
vs pre-cut median; Steam Engines = endgame-anchor exemption (generation code-fixed
per boiler level), rescore 35→45 / 40→55 deferred until metering proves a
generation knob. Flags this sweep: Yin Yang (footprint) + Steam Large (absolute)
only — sculk (7.6×/blk) does not flag; its halving rests on consistency (below).

| Method | Change | Justification |
|---|---|---|
| Sculk Engine | stress_provide 8192 → 4096 (−50%) | hydraulic/wind precedent; was the median row (96.38), post-cut 48.19 = 0.50× pre-cut median; hidden-input metering pending |
| Yin Yang Engine | stress_provide 32768 → 16384 (−50%) | explicit owner ask retunes a creative-tier-pending row (grilled Q3); excluded from median henceforth |
| Water wheel (Sable Beyond) | realistic_thrust_mode false → true | **probe-gated, not yet applied**: formula verified in pinned v0.5.0 (both modes share \|RPM\|×thrust_per_rpm budget; normal mode applies full magnitude, centroid-vectored — a free thruster; realistic applies per-blade tangential, net ≤ normal). Apply after workstation submersion probe; fallback realistic + thrust_per_rpm 1.0 pre-approved if net <25% |
| Fans / dynamic-mass | unchanged | fans ×0.2 utility push (props primary); dynamic-mass stays ON, flight A/B vs pre-registered thresholds (full-tank climb ≥70%, accel ≥60% of empty) — bucket-mass ladder 1.0→0.5→0.25 pre-approved on fail |

Status: **applied 2026-12-13** (whole-diff approval). Shipped as tracked override +
private Pakku input (sha256 refreshed), pair/ZIP rebuilt; extracted-ZIP runtime
config carries sculk 4096 / yin_yang 16384. **Boot-verify BLOCKED on this machine:**
three fresh-boot attempts (2026-12-13 17:53, 18:19, 18:24) froze deterministically
at MythicUpgrades registration with no Done and no crash report (box contention:
concurrent 8 GiB JVM boots from sibling threads on 19 GiB). Diff is two numeric
TOML values inside the generated config's valid range; main thread owes a clean
boot Done + clean stop before release. Open probes (workstation, tracked): steam
generation-knob + large-steam metering, Fantasizing hidden inputs, dynamic-mass
flight A/B, realistic-mode submersion probe.

<a id="ca-driven-mini-sweep-2026-12-14-grilled-p1p4-r2-whole-diff-approved"></a>
### CA-driven mini-sweep — 2026-12-14 (grilled P1–P4 + R2, whole-diff approved)

Trigger: Complexity Analyzer extraction runs (analysis/complexity-analyzer/:
READY reached @ maxThreads=2 warm-cache — 30,459 items / 54,668 recipes / 0 base
resources — then heap OOM at Xmx6G in finalization; geoscan watchdog-died at
start; exports never completed). Proposals derived from CA cache bins + a
51,711-file jar recipe census (primary artifacts), grilled via question tool.

| # | Proposal | Disposition |
|---|---|---|
| P1 | Rocketnautics splashing crushed titanium: 5% netherite-scrap side-result → **1%** | **Applied**: override in `overrides/openloader/minea-recipe-fixes/data/rocketnautics/recipe/splashing/crushed_raw_titanium.json` (chance only; 9 nuggets unchanged) |
| P2 | CA vs ATL permanent pack fate | **Keep ATL only**; CA stays test-instance-only (evidence: 5 watchdog/OOM deaths, exports never completed) |
| P3 | Source audit (audit-first, no gating yet) | Delivered: `analysis/complexity-analyzer/README.md` — 954 gated-but-sourced candidates, top-50 ranked with evidence; gating decisions deferred to a later grill round |
| P4 | Heap floor guardrail | **Codified**: Xmx ≥ 8G for analysis-class workloads in the balance tuning loop guardrails (now consolidated in `AGENTS.md`) |

Boot evidence (P1 proof, ATL set + override, shipped Xmx8G from server-027.zip,
heavy-JVM lock held, MemAvailable ≥ 11 GiB gate): lock acquired 14:13:28 after
queueing behind config-audit boot; datapack `minea-recipe-fixes` found/loading
14:16:01; instance override parses chance=0.01; **Done + alive 14:19:18, save-all
+ stop rc=0**; zero rocketnautics recipe errors (14 pre-existing parse-error
lines from create_continuum/brewinandchewin baseline recipes, unchanged by P1).
Full record: `analysis/complexity-analyzer/proof-p1-results.json` + SUMMARY.md
addendum. Upstream details pack drafted at
`analysis/complexity-analyzer/README.md` (user files upstream).

Status: **applied 2026-12-14** on branch `chore/complexity-analyzer-analysis`
(push only, no PR/merge per standing instruction). No CSV rows affected (no
power-knob changes). Open: P3 gating round; CA main@4/client steps not run
(post-READY-death chain rule).

<a id="tweaks-round-2026-12-14-grilled-t1t6-r2-whole-diff-approved"></a>
### Tweaks round — 2026-12-14 (grilled T1–T6 + R2, whole-diff approved)

Trigger: deep-analysis candidates (analysis/complexity-analyzer/deep-analysis.md).
Decisions: T1 inks leave alone (essence-gated, fluid-metered; drops are boss-tier
parallels); T2 nitropowder-only removal; T3 blank-rune loot leave alone; T4 all
top-10 TFMG machines added (override of generator-only recommendation); T5 CA
artifact note; T6 whole-branch PR + coordinator notification.

| # | Change | Evidence |
|---|---|---|
| T2 | Remove `createbigcannons:nitropowder` entry from ambush `illager_cannon_loot` (datapack override; big_cartridge kept) | Override parses, nitropowder absent, cartridge present; proof boot below |
| T4 | 9 new `processor` rows in `power-generation.csv` (top-10 own-cost TFMG machines minus existing Large Engine), config-derived notes, excluded from medians by type | tfmg-common/server config values; own-costs from deep lane 2 |
| T5 | §7 percent-semantics discrepancy appended to `analysis/complexity-analyzer/README.md` | wraithing_flesh CA 1266.6% vs analytic 0.1075 |

Boot evidence (T2 proof, ATL set + override, shipped Xmx8G, lock held):
attempt 1 SIGKILLed by host OOM at 11 GiB available during modloading
(unrelated to override; preserved as proof-t2 attempt-1 records in /var).
Retry at ≥12 GiB gate **passed**: lock 16:20:19, datapack
`minea-recipe-fixes` loading 16:22:54, **Done (43.067s) 16:26:07 + save +
clean stop rc=0**, zero illager_cannon_loot errors, total parse-error lines
14 (identical to P1 baseline — pre-existing create_continuum/pizza noise).
Record: `analysis/complexity-analyzer/proof-t2-results.json`.

Status: **applied 2026-12-14** on `chore/complexity-analyzer-analysis`;
whole-branch PR opened for coordinator cherry-pick/merge of valuable parts.


<!-- added 2026-12-18: W-46 static probe pass -->
<a id="w46-static-probe-pass-2026-12-18"></a>
### Static probe pass (W-46, 2026-12-18)

Status: owner-approved static fact-finding from pinned JARs completed; no
knobs or configs changed. In-game/workstation probes remain open and blocked on
the workstation boundary (W-03/W-07). Receipt: `/var/opencode-tmp/receipt-w46.md`.

- **AeroEngine material gate (AeroEngine 1.3.0 JAR):** `aviation_alloy_ingot`
  is superheated mixing (`iron_ingot` + `netherite_powder`); `netherite_powder`
  is crushing `netherite_ingot`; pressing makes `aviation_alloy_sheet`, cutting
  gives `aviation_blade` (75% chance). `engine_casing` uses 4 alloy ingots;
  `engine_gearbox` uses 6 alloy sheets + `simulated:analog_transmission` +
  observer + shaft; `engine_combustor` requires a `turbine_component`
  (8 aviation blades + cogwheel), blaze burner, tinted glass and redstone links;
  `gas_turbine_gearbox`/`turboshaft_gearbox` each add 4 turbine components
  (turboshaft also 2 large cogwheels). Fuel `aviation_kerosene` is mixing
  `blaze_cake` + 2 coal/charcoal + 500 mB water -> 500 mB. The engine chain is
  netherite/blaze-cake gated (`late` materials), reinforcing the provisional
  `late` powered-flight era; no earlier flight skip found.
- **Create Nuclear controller and entry (2.0.2 JAR):** every T1 5×5 multiblock
  pattern contains `OA*AO`; `CNMultiblock` bytecode maps `*` (char 42) to
  `REACTOR_CONTROLLER`, and `ReactorPattern.scanControllerCandidates` searches
  for a `ReactorControllerBlockEntity`. Therefore even the smallest T1 reactor
  requires a controller (resolves the F2 residual statically). Controller
  recipe is 5×5 mechanical crafting: 16 reactor casings + 4 netherite ingots +
  1 nether star + content observer + 2 electron tubes + item vault; core uses
  16 casings + 4 precision mechanisms + 4 steel + uranium bucket; uranium rod
  is 5 `enriched_yellowcake`. Entry materials are `late`/endgame-tier
  (netherite/star), consistent with the earlier probe result. Config confirms
  all three rod lifetimes at 5000 ticks (legal range max 5000).
- **Create Geology rod-lifetime knob (P-cond, 6.0.2 JAR):** no non-`META-INF`
  TOML/config file exists; `GeologyConfig` only holds structure dimensions; no
  class references `ModConfigSpec`; the only `lifetime` strings are in client
  particle classes. Confirms P-cond is negative — rod lifetime is hardcoded/no
  config knob, so the proposed +50% mirror is unavailable (beyond-cap/no-knob).
- **Vis Generator / Enigmatic Engine (F6):** Thaumaturge 1.1.1
  `vis_generator` is an arcane-workbench recipe (25 vis) using `vis_resonator`,
  brass nuggets, piston, redstone and planks; its research entry descends from
  `thaumaturge:redstone_relay` and requires basics + artifice theory, a scanned
  potentia aspect, and redstone-block/piston obtain items. `BlockEntityVisGenerator`
  constants are `CAPACITY=1000`, `MAX_PUSH=20`, `VIS_PER_CHARGE=1.0`,
  `ENERGY_PER_VIS=1000`: drains 1 vis to 1000 FE and pushes at most 20 FE/t;
  `energizedNodeVisPerPoint=7.5` does not raise the 20 FE/t cap. Enigmatic
  Engine belongs to Alex's Caves, which is absent from the current lock (and
  had no energy capability in the prior audit), so it is not a pack power
  source. F6 is resolved with no pack change.
- **Current sweep config spot-check:** Create Nuclear rod lifetimes 5000;
  Fantasizing hydraulic/wind/sculk 4096, yin-yang 16384; Electro-Energetics
  `wattFeTConversionRate` 25.0; Thaumaturge `energizedNodeVisPerPoint` 7.5 —
  matching the applied sweeps/this probe.
- **Remaining probes (workstation/in-game only):** goggles/command metering of
  steam engine large, locomotive, combustion engines, alternator, nuclear
  reactors/turbines (Create Nuclear, STA, Geology), TFMG large engine, treadmill
  maid factor, sculk/yin-yang hidden inputs; dynamic-mass flight A/B; Sable
  Beyond water-wheel realistic submersion; Fantasizing hidden-input check.
  These remain open under W-46/W-03/W-07 and were not faked locally.
