# Notes — the user's world (loop-me)

Raw, canonicalizing over time. Terms here are the shared vocabulary for workflow specs
in [workflows/](workflows/).

## People and channels

- **User** — pack owner. Delegates in this T3 thread and via a **side-chat thread**
  (`e0598e32-…`) that edits `run/gm/2026-12-13-promote-473/promote.py` directly
  (DIRECT_ADDS / EXCLUDED_FILES blocks) and sends queued instructions. Side-chat edits
  must be preserved verbatim on the next regen; never overwrite them.
- **Agent** (this machine) — does pin verification, regen, rebuild, boot tests,
  commits, and pushes to `main` directly. Merges PRs when they exist.
- **User's workstation** — final human playtesting only (AGENTS.md workstation
  boundary). Never test there; agent machine is for all iteration.

## The pack pipeline (as run 2026-12-13)

1. **Request** arrives as a thread message or side-chat delegation (event trigger).
2. **Pin**: exact publisher file (Modrinth version id / CF file id / GitHub release),
   sha512+size verified against publisher metadata, JAR staged in
   `run/candidate-intake/artifacts/`.
3. **Regen**: `promote.py` (in the gm workspace) injects DIRECT_ADDS / applies
   EXCLUDED_FILES, writes Pakku lock/manifest/export-pins; lock URLs stored decoded.
4. **Rebuild**: `tools/build-pakku.sh` (Java 25 Pakku 1.5.0) → pair; if its fetcher is
   throttled, manual flow (stage inputs → `pakku export` → `project-exports.py`).
   Then `tools/build-server-zip.py` (Java 21) → server ZIP.
5. **Boot**: dedicated server from the ZIP (`boot_test.py`): fresh Done + save + clean
   stop; restart boot for persistence; SRTG preset boot when worldgen changes.
6. **Client**: construction-to-reload only — full client join is RAM-bound on the
   agent machine (19 GiB) and deferred to the user's workstation.
7. **Commit** to `main`, push, report a tight brief. Fence: `tools/check.py`
   (ruff 0.17.5, export pins, Pakku inventory, unit tests incl. docs fence).
8. Private build inputs live outside git (`canonical-0.1.2/private/.pakku/…`),
   checksummed by `pakku/full-source/overrides.sha256`;
   tracked `overrides/` mirrors them. Keep both in sync.

## Canonical vocabulary

- **pin** — exact publisher file (version id / CF file id / release asset), hash-checked.
- **regen** — re-running `promote.py` from the committed HEAD source set.
- **boot test** — dedicated Done + save + clean stop (exit 0). Boot ≠ gameplay proof.
- **brief** — decision-ready summary at the end: what changed, verification result,
  links. Never raw logs.
- **frozen pair** — 0.1.2 client/server archives every trial was measured against.
- **side chat** — the delegation thread that queues follow-up work behind the main loop.

## Standing decisions (2026-12-13)

- Workflow specs live at repo root: `workflows/*.md` + this `NOTES.md`.
- First spec: **balance tuning loop** (`workflows/balance-tuning.md`), grilled to
  ready 2026-12-13: event trigger, full-framework sweep, formula-estimate evidence,
  ±50%/knob/sweep cap, band 0.25×–5× type median of `typical_power/input_score`,
  bisect-on-boot-failure, whole-diff approval at the final brief.
- Intake loop trigger: event (user request). Checkpoint: final brief only
  (push right — no mid-run questions). Spec it next when needed.
- Analysis-class workloads require Xmx ≥ 8G — never 6G (CA finalization OOMed at 6G,
  2026-12-14; see Guardrails in `workflows/balance-tuning.md`).
