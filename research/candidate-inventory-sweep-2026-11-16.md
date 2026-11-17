# Candidate inventory sweep: 2026-11-16

Every row in [`candidates.csv`](candidates.csv) was processed once and recorded in the machine-readable [sweep report](candidate-inventory-sweep-2026-11-16.csv).

## Coverage

- **492 candidate rows** checked.
- **48 Modrinth sources** responded successfully; 28 had exact version API records.
- **154 CurseForge sources** were attempted. The public pages returned anti-bot/HTTP errors from this environment, so those errors are source-access limitations, not rejection decisions.
- **290 other sources** were attempted; 126 responded successfully.
- Existing pinned versions were preserved as evidence; candidates without an exact artifact remain pending deeper artifact and runtime review.

The sweep is a coverage pass, not a compatibility verdict. In particular, a failed CurseForge request must not be interpreted as “mod unavailable.” CurseForge candidates need artifact-level review using their project/file pages or pack exports when accessible.

The per-row [audit ledger](candidate-audit-ledger-2026-11-16.csv) records all 492 candidates individually, including a functional category, evidence level, current disposition, and next action. It identifies 100 rows with detailed disposition or detailed primary-audit evidence; the remaining rows have inventory-level treatment because their exact artifact or source could not yet be reached.

The manifest has now passed the requested 100-mod threshold. Future passes should work through the remaining rows in functional batches: Create/Aeronautics addons, combat, world generation, storage, Thaumaturge, food, railways, and server utilities, with required dependencies added rather than used as exclusion criteria.
