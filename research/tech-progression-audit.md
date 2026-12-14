# Tech progression ordering audit — 2026-12-13

When each power tier unlocks, measured against the era it is supposed to
unlock in. Companion to the [power framework](power-generation.md) /
[power-generation.csv](power-generation.csv) (which scores *how strong* a
setup is per effort); this audit scores *when* it arrives. [Balance
workflow](../workflows/balance-tuning.md) bands stay within-type; ordering
is cross-type and cross-mod, so it lives here.

## Settled design (grilled 2026-12-13)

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

## Era mapping

From the setup-cost anchors in [power-generation.md](power-generation.md):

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

## Findings

### In-era (no flag)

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

### Flags

| # | Method | Finding | Basis |
|---|---|---|---|
| F1 | Reactor + Turbines (STA) | Typical setup scores 80 = `endgame`, one era above the large-steam (`late`) anchor. Create Nuclear (70) and Geology turbine (65) sit `late`, in-era. | CSV typical scores. **Downgraded by probe:** entry materials cost `late` for all three — see Probe results. |
| F2 | All three reactors | Cheapest *entry* (smallest reactor materials + rod fabrication chain) is unmeasured — CSV minimal powers are estimates pending metering, and no minimal-setup cost score exists. The processing-cost gate (settled design) cannot be verified until entry is costed. STA has no config knob for rates (hardcoded per CSV), so its processing cost is whatever the default chain is. | Probe P2/P3 |
| F3 | Steel (all chains) | **Blocker for the flight era.** Powered flight is materials-gated, but no steel chain is costed in-repo: TFMG, Geology (svack alloying), STA (`steel_ingot`), and Alloyed (fueled stationary forge produced steel in its trial) all imply steel routes. Cheapest-by-material-cost cannot be named yet. | **Resolved by probe** — canonical = Alloyed heated mixing, `early` band. See Probe results. |
| F4 | Compact Hydraulic / Wind Engine (Fantasizing) | `late` (45) with free input (10) and minimal = typical = 1 block: entry *is* the typical setup, so the late score rests entirely on unverified block materials. If the block is honestly mid-tier materials, this is a cross-era skip (4,096 SU free-input beside mid steam). Sweep #1 already halved output; ordering needs the recipe, not another nerf. | **Closed by probe:** conduit/heavy-core access + sequenced assembly justify `late`. See Probe results. |
| F5 | Sculk Engine | `late` (70) by setup score, but entry requires capturing/using a warden frame — access-gated, not materials-gated. Likely `endgame` in practice. | CSV notes; verify at probe |
| F6 | Vis Generator, Enigmatic Engine | `late` by score, but progression depth (Thaumaturge node infrastructure) and fuel/output (Enigmatic: TBD) are unverified. Era placement provisional. | CSV pending-metering notes |

### Flight eras (from engine rows)

Basic balloons have no CSV row — `early` by the settled decision, not by
score. Powered flight spans the adjacent bands its engines score:
Turboshaft `mid` (40), Gas Turbine `late` (45). Under the materials gate,
the powered-flight era is provisionally **`late`**, pending F3: if
cheapest steel measures `mid`, the gate era drops with it and the audit
reopens that line. The mid/late span itself is within era-band tolerance.

### Nuclear entries (from reactor rows)

Anchor = large steam, `late` typical. Create Nuclear and Geology turbine
typical setups sit in-era; STA flags F1 on typicals. Entry-basis verdict
waits on F2. Scaling above the anchor is **not** flagged (uncapped by
decision); only entry timing is audited.

## Config proposals (proposal-only, ±50% cap inherited)

| # | Knob | Proposal | Notes |
|---|---|---|---|
| P-core | `createnuclear-server.toml [rods]` lifetimes (3,600 ticks) | → 5,400 ticks (+50%, cap edge) | The settled rod-lifetime middle ground. +50% is the strongest step the cap allows; anything longer is a beyond-cap decision. |
| P-cond | Geology reactor rod lifetime | Mirror +50% **iff** a lifetime knob exists in `create_geology` config | Knob existence unverified (CSV: "create_geology config (reactor)"). Verify at probe; if hardcoded, beyond-cap. |
| — | STA reactor/rod rates | No proposal | No knob found (hardcoded, per CSV). Beyond-cap/no-knob. |
| — | Uranium processing cost | No proposal | STA config exposes radiation/worldgen only. Changing processing cost needs a datapack gate — deferred to a later decision round per scope. |

No other knob changes are proposed by this pass: power magnitudes remain
the balance workflow's turf ([balance-runs](balance-runs.md) sweep #1
already applied for Fantasizing/ Electro Energetics/ Vis).

## Probes (fact-finding the audit could not do from the repo)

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

## Probe results (2026-12-13, JAR-static)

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

## Non-goals of this pass

No configs applied, no recipe/worldgen gates (datapack round is separate),
no mod removals, loot/storage progression audit out of scope. Findings
F1–F6 are flags for probes and future sweeps, not retunes.
