# Aeronautics / Sable physics config audit (2026-12-13)

Thrust, push, and lever/control knobs across the flight stack. All values below are the
pack's shipped configs as of 0.1.5: the generated defaults, now **pinned** as tracked
overrides (`overrides/config/…`, mirrored into the private Pakku inputs with sha256 in
`overrides.sha256`) so the balance surface is explicit and upstream default drift
cannot silently change flight feel. No values were retuned by this audit — the mod
authors' ladders are the starting balance; proposals are flagged at the end.

## Thrust (propulsion)

`aeronautics-server.toml [physics]` is the base layer: `propellerBearingThrust = 0.2`
scales every propeller bearing, per-propeller `*PropellerThrust` multipliers stack on
it. Balloon/steam lift: `hotAirStrength = steamStrength = 1.5`, burner cap 500 heat,
steam-vent amount 5,000 / range 80.

`createpropellers-server.toml [physics]` is the tier ladder (thrust, airflow):

| Tier | Thrust | Airflow |
|---|---|---|
| copper | 1.25 | 0.12 |
| brass | 2.0 | 0.15 |
| industrial iron | 3.0 | 0.18 |
| netherite | 4.5 | 0.22 |
| marine / tail rotor | 1.5 | 0.10–0.12 |
| variable pitch | 2.5 | 0.16 |
| ducted fan | 2.0 | 0.20 |
| drone rotor | 0.8 | 0.10 |

Size scaling is roughly quadratic: large propellers 8.0 (5×5?) → 15.7 (7×7) → 25.9
(9×9) → 38.7 (11×11) → 54.1 (13×13); helicopter rotors follow the same curve one step
down (7.0 base, 47.3 at 13×13) with coaxial at 12.6 base. Airflow saturates at 0.25
for large sizes — thrust keeps scaling, airflow does not.

Base-game propellers (`aeronautics-server.toml`): wooden/andesite/smart all thrust
1.0 with airflow 0.1; propeller bearing thrust 0.2 / airflow 0.05. SU impacts:
propeller bearing 2, propellers 4, smart propeller 4 (from generated stress values).

Engines feeding thrust: AeroEngine gearbox tiers (gas turbine constant 64 RPM to
1,024 SU; turboshaft 16–256 RPM / 512 SU — see power-generation.csv), Simulated
portable engines (64 SU each, blaze-cake superheat doubles output), Create Engines
combustion engines (see power CSV; turbocharger boost is the thrust-relevant upgrade).

## Push power (forces on sublevels)

- **Player punch** (`sable-common.toml`): `sub_level_punch_strength_multiplier = 2.1`,
  downward ×0.175, cooldown 3 ticks. The literal push-a-ship mechanic.
- **Water wheels as boat thrust** (Sable Beyond `neoforge-compatibility.json`):
  `thrust_enabled`, `thrust_per_rpm = 2.0`, `small_wheel_factor = 0.5`,
  `realistic_thrust_mode = false`. At 256 RPM a large wheel pair pushes hard.
- **Encased fans on sublevels**: `fan_force_multiplier = 0.2` (fans mostly move
  items/air, weakly push ships).
- **Flowing fluids** (Sable Beyond `common.json`): force 1.5, lava ×0.6, cap 120 —
  river/current push on hulls.
- **Docking** (`simulated-server.toml [physics]`): redstone-magnet and docking
  connector strength 1,000 with linear accel clamp 500 / angular 50 — strong,
  stable docking; most of the feel lives in the clamps, not the strength.
- **Cannon recoil**: `recoil_magnitude = 0.2` (`aeronautics-server.toml`).
- **Floaters** (`sablefloaters-common.toml`): `floaterForce = 1.0`, max load 10.
- **Offroad borehead**: search radius 1.5, rotation divisor 4.0, stall recovery
  10 ticks — drilling push/grip balance.

## Levers and controls

- `swivel_stiffness = 1600` (`simulated-server.toml [physics]`) — swivel bearing
  rotational spring stiffness; the main "lever feel" knob for articulated ships.
- Torsion spring: impact 16 SU / capacity 8 SU (stress values) — spring levers are
  cheap to attach, stiff in effect.
- Steering wheel: 16 SU impact (control input cost, not output).
- Rope winch 4 SU, auger shaft/cog 0.5 SU (near-free transmission pieces).
- Cable cars: wheel distance 20–256, turn angle ≤60°, physical sag OFF (experimental).
- Sable assembly: maxBlocksMoved 128,000; disassembly velocity/angular tolerances
  5.0 / π/2; mid-air disassembly disallowed.
- Sable core: substeps/tick 2, tracking range 320, velocity retained on load 0.9,
  removal bounds −10,000 / +100,000, splitting on (heatmap 200 steps).

## Mass model (Sable Beyond)

- `entity-mass.json` **enabled**: living entities `min(auto_mass, 15)` (base 0.5 ×4
  volume), item entities `min(block_mass × count, 120)` — cargo/mobs have real mass
  but hard caps keep ship physics sane.
- `dynamic-mass.json` **disabled**: fluid tanks/basins/spouts do not gain mass when
  filled. Convenient, but a balance-relevant exploit (free lift for fluid cargo).
- Player mass interaction experiments off.

## Observations / proposals for the owner (not applied)

1. **Large-propeller thrust curve** (54× a copper propeller at 13×13) dwarfs every
   other thrust source; if large airships feel overpowered, the knob is per-size
   `largePropeller*Thrust` in `createpropellers-server.toml`, not the base bearing.
2. **Water-wheel boat thrust** (2.0/RPM × RPM via gearing) can exceed fan push
   (×0.2) by an order of magnitude — early boats may out-push mid-game fans.
   `thrust_per_rpm` is the knob if that feels wrong.
3. **Dynamic fluid mass off** is the biggest physics exploit on the list; enabling
   it is a behavior change worth a deliberate playtest call, not a silent default flip.
4. Everything else audited matches upstream intended ladders; pinned as-is.

Verified: pair + server ZIP rebuilt with these configs pinned and present in the
ZIP; fresh dedicated boot `Done (97.186s)`, saved, clean stop exit 0.
