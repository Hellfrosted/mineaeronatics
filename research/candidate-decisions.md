# Candidate decisions — canonical entry point

The [candidate reconsideration ledger](candidate-reconsideration-ledger-2026-11-22.csv) is the **single authoritative record** for all 647 candidate dispositions. If any other document disagrees with it, the ledger wins. Active pack pins live in the [Pakku manifest and lock](w10-pakku-slice/full-source/) and the [pack catalog](../docs/pack-catalog-and-work-orders.md); a disposition is never itself a pin.

| Disposition | Rows | Meaning |
| --- | ---: | --- |
| ADD | 88 | Stage the exact artifact in a separate overlay and run its gates. Not baseline adoption. |
| TRIAL | 384 | Retain the distinct candidate for a later isolated test. |
| CONSOLIDATE | 149 | Existing pin, duplicate, library or overlapping stack; no net new capability. |
| HOLD | 6 | Missing identity or an unresolved blocker. |
| REJECT | 20 | Incompatible, Fabric-only, or out of scope. |

## Canonical data

- [candidate-reconsideration-ledger-2026-11-22.csv](candidate-reconsideration-ledger-2026-11-22.csv) — authoritative dispositions, exact artifacts, hashes, license, side, dependencies, overlap, unmet gates and distribution status for every row.
- [candidates.csv](candidates.csv) — original intake requests, links, constraints and first-pass review notes (646 rows).
- [pastebin-kp0rVbiX.txt](pastebin-kp0rVbiX.txt) — original external capture, byte-preserved.

## Reading order for reasoning and evidence

1. [Candidate reconsideration](candidate-reconsideration-2026-11-22.md) — owner-directed changes, ranked shortlist, staged overlay proposal and gates.
2. [HOLD resolution](hold-resolution-2026-11-23.md) — exact artifacts, binary sources and remaining gates for former HOLD rows.
3. [Candidate trial receipts](candidate-trial-receipts-2026-11-22.md) — runtime evidence only; never changes a disposition.
4. [Candidate discovery](candidate-discovery-2026-11-22.md) — provenance of newly discovered candidates; historical snapshot, not updated by later decisions.

## Retired audit layers

The earlier machine-readable audit generations and their derived reports were superseded by the 647-row ledger and were removed from the working tree. They remain recoverable from Git history for traceability:

`candidate-audit-ledger-2026-11-16.csv`, `candidate-audit-ledger-2026-11-22.csv`, `candidate-audits.md`, `candidate-inventory-sweep-2026-11-16.md/.csv`, `w11-adoption-screen.csv`, `w11-candidate-shard-1.md/.csv`, `expansion-batch-100.md`, `expansion-batch-2026-11-16.md`, `modrinth-fallback-audits.md`.

Preserved because they carry non-duplicated reasoning or evidence: [W11 consolidation review](w11-consolidation-review.md), [mainstream alternatives](w11-mainstream-alternatives.md), [YUNG investigation](yung.md), [candidate promotion audit](candidate-promotion-audit.md), [latest version audit](latest-version-audit.md) and the topic investigations indexed in [research/README.md](README.md).

Historical reports may still mention retired filenames. Use the authoritative ledger for current status and check artifact hashes before treating any older result as applicable.
