# Research reference data

Current reference data for pack work. Dated investigation records, receipts and change history
live in Git history and the
[open work issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order).

| Data | Use |
|---|---|
| [power-balance.md](power-balance.md) · [power-generation.csv](power-generation.csv) | power balance framework and scoring; every kinetic/FE generation method with setup tiers, footprints, input/cost scores and unlock era |
| [aeronautics-physics.csv](aeronautics-physics.csv) | Aeronautics/Sable thrust, push and lever config knobs with formulas and per-SU/top-speed metrics |
| [mod-registry.csv](mod-registry.csv) · [pack-mods.csv](pack-mods.csv) | every evaluated or shipped mod grouped by function; current pack mods only |
| [platform-links.csv](platform-links.csv) | every in-pack reference with its Modrinth and CurseForge listing (id, URL) and whether it is dual-listed; used to plan channel coverage |
| [candidates.csv](candidates.csv) · [candidate-trials/queue.jsonl](candidate-trials/queue.jsonl) | candidate intake review ledger; pinned candidate trial queue used by the `.auto` harness |
| [distribution.md](distribution.md) | distribution gate status, platform rules and open rights questions |

Paths under `run/` or `runs/` in issues or Git history are local to the agent machine, not part of a clone.
