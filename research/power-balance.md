# Power balance framework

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
- **Nuclear (Create Nuclear / STA / Geology reactor)**: raw reactor/turbine blocks
  output kinetic stress, not FE — Create Nuclear `reactor_output` shaft (speed =
  heat/32 split over outputs, 64,000 capacity coefficient × RPM), Create Geology
  Steam Turbine (96 RPM × 1,041.67 SU/block coefficient = 100,000 SU per block),
  and STA turbines (SU at RPM); FE requires a downstream converter (e.g. STA
  Generator at 0.125 FE/t per SU load). Output scales with reactor size and rod
  layout (proximity bonuses/penalties, coolant). Create Nuclear rod lifetimes are
  config-tunable (`[rods]`, 5,000 ticks = 4m10s per set; `[ReactorHeat]`); Geology
  has no config file or lifetime knob. Input score is dominated by rod replacement
  logistics and radiation handling.

### Unlock era bands

The CSV's `unlock_era` column places each method in an era band derived from
`setup_cost_score` (early ≤25 · mid 26–44 · late 45–70 · endgame 71–99, plus
`creative`/`none`). Ordering work judges when methods unlock against settled anchors
(balloon early, powered flight materials-gated, nuclear at large steam, cheapest steel
wins) and flags cross-era inversions; ordering proposals obey the same ±50% per knob cap
as balance sweeps.

Sweep records and per-knob history live in Git history and the tracking issues; this file
describes the framework and current CSV scoring only.
