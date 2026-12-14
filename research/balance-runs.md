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

## Ordering run #1 — 2026-12-13/14 (P-core rod lifetime)

Trigger: tech-progression ordering audit ([tech-progression-audit.md](tech-progression-audit.md))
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

## Sweep #2 — 2026-12-13 (grilled Q1–Q11, whole-diff approved)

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
