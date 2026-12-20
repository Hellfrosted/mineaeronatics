# Research reference data

Current reference data for pack work. Dated investigation records, receipts and change
history live in Git history and the
[open work issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order).

- **Power:** [power-balance.md](power-balance.md) — power balance framework and scoring;
  [power-generation.csv](power-generation.csv) — every shaft/FE generation method with
  setup tiers, footprints, input/cost scores and unlock era.
- **Flight physics:** [aeronautics-physics.csv](aeronautics-physics.csv) — Aeronautics/Sable
  thrust, push and lever config knobs with formulas and per-SU/top-speed metrics.
- **Mods:** [mod-registry.csv](mod-registry.csv) — every evaluated or shipped mod grouped by
  function; [pack-mods.csv](pack-mods.csv) — current pack only. Regenerate with
  `python3 research/candidate-trials/build_mod_registry.py` from the repo root.
- **Candidates:** [candidate-decisions.md](candidate-decisions.md) — candidate intake ledger
  with exact pins and dispositions; [candidate-trials.md](candidate-trials.md) — intake
  protocol and limits.
- **Config audit:** [analysis/config-audit/README.md](../analysis/config-audit/README.md) —
  generated audit of every deliberate config setting.
- **Paths:** `run/` and `runs/` paths in issues or git history are local to the agent
  machine, not part of a clone.
