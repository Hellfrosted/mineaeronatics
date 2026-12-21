# Power balance framework

[data: power-generation.csv](power-generation.csv) — every kinetic (SU) and FE generation method
shipped in 0.1.0, plus unscored converter/modifier/propulsion/processor reference rows, with
minimal/typical/maximum setups, footprints, two 0–100 scores and unlock era.

## Reading the CSV

- **Kinetic SU capacity is RPM-invariant.** A source rated 1,024 SU delivers 1,024 SU at 64,
  128 or 256 RPM (gearing trades speed for torque). `power_64/128/256rpm` therefore repeat the
  capacity for kinetic rows and vary only where the source itself is RPM-bound (e.g. AeroEngine
  turboshaft 16→256 RPM). Fixed-output sources (Creative Motor, AeroEngine gas turbine) ignore
  the axis.
- **FE rows** are FE/t at the stated setup. Converters carry a `conversion_ratio`: the sustained
  shaft-SU-to-FE/t rate (e.g. STA Generator 0.125 FE/t per SU load from bytecode; Electro
  Energetics alternator 1 SU/W ÷ 25 W per FE/t, capped at 100 kW).
- **Footprint** counts blocks the typical setup occupies including boiler/tank/fuel
  infrastructure. `power_per_footprint_typical` is typical power ÷ footprint in the row's unit —
  compare within a type only.
- Values marked *estimate/under construction* in `notes` are formula-derived from config defaults
  or bytecode constants, pending in-game metering (goggles/`/luck`). They are starting points,
  not measurements.

### Input score (0–100, harder = higher)

How expensive the *ongoing input* is to obtain and sustain, per unit energy:

| Band | Meaning | Examples |
|---|---|---|
| 0–10 | Free/infinite, passive | water/wind flow |
| 10–25 | Trivial renewable, no labor | coal/charcoal from trees, intermittent player crank |
| 25–40 | Renewable with processing or attention | blaze cakes, refined diesel, mob upkeep |
| 40–55 | Mined finite or mid-tier processing | uranium veins, kerosene refining chain |
| 55–75 | Rare/biome/structure-gated or hazardous | energized vis nodes, reactor coolant logistics |
| 75–100 | One-time capture, boss-tier or creative-only | warden-captured sculk engine, Yin Yang, creative sources (100) |

Adjustments: +10 if a player must actively drive it (crank/treadmill), −10 if fully
passive/automated once built. Fuel consumption rate is in `fuel`/`notes`; score the supply chain,
not the burn rate (burn rate is a config knob).

### Setup cost score (0–100)

One-time build cost of the *typical* setup, anchored on material tiers: wood/stone/simple iron
≈ 0–10 · iron machinery ≈ 10–25 · brass/gold/redstone ≈ 20–40 · diamond/netherite/endgame ≈ 45–70
· nether-star/unique quest items ≈ 75–100, capped at 100. Minimal/maximum setup materials are in
the setup columns.

### Upgrades and tiers worth special attention

- **Create Engines turbochargers:** exhaust-driven boost (up to ~0.3 bar single, more stacked/twin),
  variable-geometry vanes, anti-lag, intercoolers and wastegate limits. Boost converts directly to
  fuel-metering demand: the main knob is `fuelConsumption` + boost limits, not raw torque; wear is
  a real upkeep cost.
- **Steam boiler levels:** boiler level = min(size, heat, water) 0–9; each level needs 4 blocks of
  tank per level beyond the first and active heating. Blaze cakes superheat to level 9 without
  oversizing. DnD boiler blocks, Burner Fuel reserve and the Create Engines Reboiler multiply this
  ladder, not separate generators — balance via boiler heat/water config, not engine count.
- **AeroEngine gearboxes:** gas turbine is constant-64 RPM; its gearbox returns a capacity
  *coefficient* lerped 128→1,024 by redstone, which Create multiplies by RPM → 8,192→65,536 SU.
  Turboshaft's coefficient is constant 512 across 16–256 RPM → 8,192→131,072 SU. Module count
  scales thrust, not SU (one combustor binds one gearbox); throttle curves are the knob.
- **Portable Engine (Simulated):** config capacity 64 is a per-RPM coefficient; generated speed
  is 32 RPM (64 superheated on blaze cake), so one engine delivers 2,048 SU (4,096 superheated).
  The CSV's typical setup is 4–8 engines (16,384 SU).
- **Fantasizing engines:** config values after earlier sweeps (4,096 SU each; Yin Yang 16,384)
  dwarf survival sources per footprint. Verify hidden inputs in-game or turn
  `create_fantasizing-server.toml [engines] *_stress_provide` first.
- **Nuclear (Create Nuclear / STA / Geology reactor):** reactor/turbine blocks output kinetic
  stress, not FE — Create Nuclear `reactor_output` shaft (speed = heat/32 split over outputs,
  64,000 capacity coefficient × RPM), Create Geology Steam Turbine (96 RPM × 1,041.67 SU/block
  coefficient = 100,000 SU per block), and STA turbines (SU at RPM); FE needs a downstream
  converter (e.g. STA Generator at 0.125 FE/t per SU load). Output scales with reactor size and
  rod layout (proximity bonuses/penalties, coolant). Create Nuclear rod lifetimes are
  config-tunable (`[rods]`, 5,000 ticks = 4m10s per set; `[ReactorHeat]`); Geology has no config
  file or lifetime knob. Input score is dominated by rod replacement logistics and radiation
  handling.

### Unlock era bands

`unlock_era` is derived from `setup_cost_score` (early ≤25 · mid 26–44 · late 45–70 · endgame
71–99, plus `creative`/`none`; processor rows carry `late (estimate)`). Ordering work judges when
methods unlock against settled anchors (balloon early, powered flight materials-gated, nuclear at
large steam, cheapest steel wins) and flags cross-era inversions; ordering proposals obey the same
±50% per-knob cap as balance sweeps.

## Balance tuning loop

* **Trigger:** user request only. Every run sweeps the full framework ([power-generation.csv](power-generation.csv)); formula estimates from config/CSV suffice except unknown formulas needing in-game metering.
* **Scoring:** `score = typical_power / input_score` (input_score minimum 1), scored separately per type (kinetic SU rows, FE rows). Exclude converters (priced via source rows), modifiers, propulsion, placeholders, processors and creative-tier reference rows from medians/targeting; judge the median row against the pre-cut median.
* **Band:** in-band when score is within **[0.25x, 5x] of its type median**; out-of-band gets a knob proposal toward the nearer band edge, preserving method identity, capped at **±50% per knob per sweep**. Second axis: flag for explicit disposition (exempt/cap/rescore/verify-first, recorded in this file before knobs move) if typical SU/block exceeds 10x the type median or typical absolute power exceeds 32,768 SU; a flag is not an auto-nerf.
* **Checkpoint:** one final brief only—knob diff table (`config_knob`, old → new), expected power deltas and per-change justification; whole-diff approval, no mid-run questions.
* **Apply/verify/record:** edit tracked override + private input + sha256; rebuild pair/ZIP; dedicated boot (Done + save + clean stop); client construction check when client mixins/configs are touched. On boot failure, bisect the diff automatically, apply the passing half and re-brief the failing remainder. Update CSV values/notes, record the sweep in the tracking issue (this file only for durable framework changes), commit and push, final brief. One sweep = one commit (bisect remainder as a follow-up commit).
* **Guardrails:** creative-tier reference sources are never retuned without explicit user ask; Steam Engines are endgame-anchor exempt (code-fixed per boiler level, out of band by design; rescore on in-game metering proof of a knob); no method is removed by a balance run; every applied change boots clean before commit.

Sweep records and per-knob history live in Git history and the tracking issues; this file
describes the framework and current CSV scoring only.
