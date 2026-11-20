# W11 candidate audit — shard 1 (rows 1–123)

Scope: every data row of `research/candidates.csv` rows 1–123 (1-based, header excluded, parsed with Python `csv`). Reconciled against `research/candidate-audit-ledger-2026-11-16.csv`, `research/candidate-audits.md`, current `pack/mods/` pins, and `docs/pack-catalog-and-work-orders.md` (W11/W4). No game launch, no manifest/pin edits, and no commit. Machine-readable dispositions are in [w11-candidate-shard-1.csv](w11-candidate-shard-1.csv).

## Coverage and method

- All 123 row numbers are present exactly once, columns contiguous, every required column non-empty (validated by re-reading the written file).
- Each row has a disposition, evidence URLs, rationale, sources checked, and reopen criteria. No silent skips.
- Sources reachable from this environment: official Modrinth project + version APIs (HTTP 200), GitHub repos/issues/releases APIs (HTTP 200), repository files. CurseForge returns HTTP 403; prior search-index snippets were not treated as exact file metadata.
- For every Modrinth-matched candidate, the version list was filtered to `game_versions` containing `1.21.1`, `loaders` containing `neoforge`, and `status=listed`; the newest listed release was used. Side declaration, dependencies (resolved to project titles), license, and source/issues URLs come from those official API records, not search snippets.

## What changed this session

1. **Repaired 3 malformed rows** (23 `create-copycats-plus-additions`, 39 `irons-spells-n-spellbooks-aeronautics`, 96 `create-docking-connectors-plus`) whose decision/rationale/sources/reopen text had been shifted across columns by an earlier unquoted write. All five fields are now correctly aligned and preserved.
2. **Closed 14 rows with exact official evidence** (76, 78, 85, 86, 96, 98, 99, 100, 102, 107, 118, 120, 121, 122). Each now records an exact 1.21.1 NeoForge version ID, side declaration, declared dependencies, license, and linked source/issue tracker where published.
3. **Made 37 CurseForge-only blockers explicit** with the checked sources and the HTTP-403 limitation, and a specific reopen condition (authenticated/manual CF file metadata or an independently matched Modrinth/GitHub release supplying artifact ID + hash, dependencies/sides, and issue disposition).
4. **Reconciled pins** for rows already shipped: `create-connected` (row 98, pinned at Xe7EqzfQ), `create-towed` (50), `create-cyber-goggles` (70), `create-aeronautics-throwable-rope-connector` (81), `create-walking-steel` (82), `alltheleaks` (11), `copycats`/Copycats+ 3.0.11 (21), `irons-spells-n-spellbooks` base (row 39).
5. **Marked direction mismatches resolved by evidence**: `synaxis` (row 100) is genuinely "Synaxis" circuit/Lua infrastructure for Sable, not the unrelated CC Synaxis Virtual Coms from an earlier search; `ambush` (row 102) is "Create Aeronautics: AMBUSH", the likely base dependency of row 101.

## Disposition summary

| Bucket | Rows |
| --- | --- |
| Pending — exact artifact already verified via Modrinth, W4/runtime/overlap gate outstanding | 42 |
| Blocked — CurseForge-only artifact metadata (specific blocker + reopen criteria recorded) | 40 |
| Pinned / added / retained in current packs | 16 |
| Hold / Defer / Reject (with evidence-based rationale) | 13 |
| W4 trial / promoted candidates | 12 |

## Upstream issue dispositions checked (official issue APIs)

- `create-connected` (pinned): #317 "Crash when assemble a sable contraption" (open), #313 incompatibility with create propulsion (open), #315 soft-compat startup warnings (open), #320/#321 open. Tracked as sable-interaction risk, not an established pack defect.
- `create-radars`: #143 "Missing model JSONs cause 100s+ startup delay" (open), #151 jammer recipe uses nonexistent tag (open), #150 crash with Sable objects (closed), #142 Cobblemon incompatibility (open, irrelevant here).
- `create-deco`: #301 "not loading with new neoforge version" (open), #299 "Error Loading Mods" (open), #297 third-party downloads in third-party launchers (open, relevant to W10).
- `going-ballistic`: #7 mass typo + tick desync (open), #2 CBC Modern Warfare compat request (open), #4 conflict with CBC (closed), #5 sable recoil (closed), #1 "guns way too OP" (closed).
- `sim-copycats`: #6 Copycats+ compat (closed), #5 Envelope Bridge bug (closed), #3 toughness/hardness messy for CBC (open), #1 weird levitation in 1.1.1 (closed).
- `climbable-ropes`: mostly closed bugs; no open blocking compatibility report.
- `CreateDeco`/`Create-Radar`/`create_connected` issue lists queried directly; absent reports are not treated as proof of safety.

## Recommended concrete W4 trials (distinct gameplay areas)

These are recommendations only; this shard does not edit the manifest or launch the game.

1. **Aeronautics Preflight Checklist** (row 118, `aeronautics-preflight-checklist` 1.0.1 / wtdlxJmx) — distinct QoL on the existing Diagram item; client-only, server-safe; requires already-pinned Create Aeronautics + Sable. Lowest-risk trial; review ARR terms in W6.
2. **Climbable Ropes for Create Aeronautics** (row 85, `create-aeronautics-climbable-ropes` 2.2.2 / 1r3CmpkA) — distinct movement on Sable ships; MIT; requires Create + Sable (EMF optional). Trial climb/detach on moving contraptions.
3. **Create: Linear Bearing** (row 78, `linear-bearing` 1.3.5 / 8SJdnoXS) — distinct mechanical part; Apache-2.0; requires Create, Sable, Create Aeronautics **plus the extra `Linear Bearings Fix` (xLxyRluH)**. Isolated overlay first, then client/server.
4. **ParCoolXSable** (row 107, `parcoolxsable` 1.2.0 / SqTuycRX) — distinct parkour on Sable hulls; LGPL-3.0-only; **blocked on a 1.21.1 NeoForge ParCool base, which is not currently pinned**. Resolve that dependency before the overlay.

Within already-covered areas, `create-copycats-plus-additions` (23), `aeronautics-simulated-copycats` (76), `create-radars` (99), `create-deco` (120), `create-railways-navigator` (122) and `create-big-cannons-going-ballistic` (121) overlap pinned content, beta/quality gates, or open upstream defects and should not consume a W4 slot before those gates clear. `synaxis` (100) is deferred as a direction mismatch; `ambush` (102) is held pending a combat/encounter scope decision.

## Limitations and remaining work

- The 40 CurseForge-only rows remain genuinely blocked: the artifact file page cannot be retrieved (HTTP 403) and no independent Modrinth/GitHub match was located. They are recorded with specific sources checked and reopen criteria, not as silent skips.
- Row 101 (`create-manned-cannons-an-ambush-addon`) and the 1.21.1 file metadata for several CF-only rows still require an authenticated/manual CurseForge check or an independent mirror match.
- No game was launched and no manifest or pin was modified, per W11 instructions. Trial recommendations are untested; runtime, multiplayer and performance behavior are W4/W5 verification gaps.
- Custom/ARR licenses on several exact artifacts (`synaxis`, `aeronautics-preflight-checklist`, `ambush`, `create-radars`) are flagged for W6, not cleared here.
