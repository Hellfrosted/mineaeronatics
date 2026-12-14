# Workflow: balance tuning loop

Status: **ready** (grilled 2026-12-13, Rounds 1–3). An implementer agent can run a
sweep from this spec alone. First sweep runs under it immediately after this spec.

## Goal

Tune power-generation (and related gameplay) config knobs so methods stay comparable
under the framework in `research/power-generation.md` / `power-generation.csv`,
without breaking boot or surprise-removing content.

## Scoring

Per source row: `score = typical_power / input_score` (input_score from the CSV,
minimum 1). Scored separately per type — kinetic SU rows vs kinetic SU rows,
FE rows vs FE rows. Excluded from scoring and targeting:

- Converters (alternators/generators/motors): priced via their source rows.
- Modifier rows (boiler upgrades etc.), propulsion rows, placeholders (power 0).
- Creative-tier reference rows (Creative Motor, Creative Gear Motor): never retuned
  without explicit user ask, and excluded from the median.

**Band:** a source is in-band when its score is within **[0.25×, 5×] of its type's
median score** — wide by design: effort willingness varies per player, and
input_score already prices effort. Out-of-band sources get a knob proposal moving
them toward the nearer band edge (not the median), preserving method identity.

## Loop

1. **Trigger** — user drops a tuning request in thread (event). No schedule.
2. **Scope** — full power-framework sweep every run: all scored rows compared.
3. **Measure** — config-formula estimates from the CSV (`conversion_ratio`, config
   defaults, documented anchors) are sufficient evidence. In-game metering only
   required to replace a value currently flagged pending/estimate where the
   formula is unknown.
4. **Propose** — knob changes per out-of-band source, each capped at **±50% per knob
   per sweep**. No changes applied yet.
5. **Checkpoint (final brief only, whole-diff approval)** — one brief grouped by
   category: knob diff table (`config_knob`, old → new), expected power deltas,
   justification per change. User approves all or sends back. No mid-run questions.
6. **Apply + verify** — config edits (tracked override + private input + sha256),
   rebuild pair/ZIP, dedicated boot (Done + save + clean stop); client construction
   check when client mixins/configs are touched. **On boot failure: bisect the diff
   automatically** — apply the passing half, re-brief the failing remainder.
7. **Record** — update `research/power-generation.csv` values/notes, append the run
   to `research/balance-runs.md`, commit + push, final brief with boot results.

## Guardrails

- Creative-tier reference sources are never retuned without explicit user ask.
  Everything else — including Fantasizing engines — is tunable like any source.
- No method is removed by a balance run; removal is a separate user directive.
- Every applied change must boot Done + clean stop before commit.
- One sweep = one commit (plus bisect remainder as follow-up commit if needed).

## Run log

Append-only in `research/balance-runs.md`: date, trigger, median scores per type,
knobs changed, boot results, CSV deltas.
