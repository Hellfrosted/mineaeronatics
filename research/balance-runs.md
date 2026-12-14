# Balance sweep runs

Append-only log per [workflows/balance-tuning.md](../workflows/balance-tuning.md).

## Sweep #1 — 2026-12-13 (proposal stage, awaiting approval)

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
