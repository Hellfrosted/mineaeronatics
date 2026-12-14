# Research and test evidence

Dated evidence applies only to the inputs and conditions it names. Historical Packwiz commands describe retired builds; use the [build guide](../docs/building.md) now. Paths under `run/` or `runs/` refer to local evidence, not files in a clone. Concepts live in [Learn](../docs/learn.md); this index is evidence only.

- **Archives:** [Build receipts](../docs/release-snapshot.md) and [server-baseline evidence](../server-baseline/evidence/).
- **Gameplay:** [Current priorities](../docs/pack-catalog-and-work-orders.md), [Geology history](w3-geology-pin-history.md), [feature probes](w3-current-feature-probes.md) and [playtest acceptance](current-pack-verification-20261124.md#human-playtest-acceptance).
- **Performance and transport:** [Fixed-region benchmark](w2-performance-benchmark-20261117.md), [throughput follow-up](w2-throughput-followup-20261117.md), [GA2](generator-accelerator-2.md), [Tailcraft](w9-tailcraft-port.md) and [W9 closeout](w9-current-voice-gate-20261119.md).
- **Power:** [Power generation balance framework](power-generation.md) and [power-generation.csv](power-generation.csv) (every shaft/FE method with setup tiers, footprints, input/cost scores, and unlock era), [tech progression ordering audit](tech-progression-audit.md) (when each tier unlocks vs its intended era).
- **Flight physics:** [Aeronautics/Sable thrust, push, and lever configs](aeronautics-physics.csv) (knob inventory with formulas and per-SU/top-speed metrics).
- **Candidates:** [Decisions and source ledger](candidate-decisions.md). Canonical mod lists: [mod registry](mod-registry.csv) (every evaluated mod, grouped by function with add-ons under their main mod, `in_pack` mark) and [pack mods](pack-mods.csv) (current pack only) — regenerate with `python3 candidate-trials/build_mod_registry.py`.
- **Distribution:** [Release gate and rights evidence](../docs/distribution-release-gate.md).
- **Layout (2026-12-14 consolidation):** the Pakku build pipeline moved from `research/w10-pakku-slice/` to top-level [`pakku/`](../pakku/full-source/pakku.json); zero-reference Nov-2026 receipts and the superseded reconsideration cluster were deleted (recoverable from git history).
