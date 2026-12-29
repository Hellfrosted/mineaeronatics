"""Validate tracked research CSV schemas before a build or a test run.

Every row must have the header's field count (an unquoted comma in a
free-text field shifts the columns), no blank rows, and -- for files whose
first column is ``row`` -- ids contiguous from 1 (a dropped block of rows is
an error, not a silent renumbering).  Tracked research CSVs also have pinned
headers so an ad-hoc second writer cannot add or drop whole columns without
updating this schema.
"""

import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCHEMAS = {
    "research/aeronautics-physics.csv": (
        "section",
        "system",
        "knob",
        "current_value",
        "upstream_default",
        "formula_or_role",
        "metrics",
        "action_taken",
    ),
    "research/candidates.csv": (
        "candidate",
        "source",
        "url",
        "user_constraint",
        "metadata",
        "version",
        "version_url",
        "release_date",
        "review",
    ),
    "research/mod-registry.csv": (
        "category",
        "parent_mod",
        "name",
        "slug",
        "project_id",
        "source",
        "version_pin",
        "side",
        "in_pack",
        "status",
        "detail",
    ),
    "research/pack-mods.csv": (
        "category",
        "parent_mod",
        "name",
        "slug",
        "project_id",
        "source",
        "version_pin",
        "side",
        "in_pack",
        "status",
        "detail",
    ),
    "research/platform-links.csv": (
        "row",
        "name",
        "pack_source",
        "pack_ref",
        "modrinth_id",
        "modrinth_url",
        "curseforge_id",
        "curseforge_url",
        "listing",
        "evidence",
    ),
    "research/power-generation.csv": (
        "method",
        "mod",
        "type",
        "output_unit",
        "conversion_ratio",
        "power_64rpm",
        "power_128rpm",
        "power_256rpm",
        "fixed_output",
        "minimal_setup",
        "minimal_power",
        "typical_setup",
        "typical_power",
        "max_setup",
        "max_power",
        "footprint_typical_blocks",
        "power_per_footprint_typical",
        "input_score",
        "setup_cost_score",
        "unlock_era",
        "upgrades",
        "fuel",
        "config_knob",
        "notes",
    ),
}


def csv_errors(text, name="<csv>", schema=None):
    rows = list(csv.reader(io.StringIO(text, newline="")))
    if not rows:
        return [f"{name}: empty file"]
    errors = []
    if schema is not None:
        actual = tuple(rows[0])
        expected = tuple(schema)
        if actual != expected:
            extra = [col for col in actual if col not in expected]
            missing = [col for col in expected if col not in actual]
            parts = []
            if extra:
                parts.append(f"unexpected columns {extra}")
            if missing:
                parts.append(f"missing columns {missing}")
            if not parts:
                parts.append("column order differs")
            errors.append(f"{name}:1: header does not match schema ({'; '.join(parts)})")
    width = len(rows[0])
    for lineno, row in enumerate(rows, start=1):
        if len(row) != width:
            errors.append(f"{name}:{lineno}: {len(row)} fields, expected {width}")
        if not any(field.strip() for field in row):
            errors.append(f"{name}:{lineno}: blank row")
    if rows[0] and rows[0][0] == "row":
        ids = []
        for lineno, row in enumerate(rows[1:], start=2):
            try:
                ids.append(int(row[0]))
            except (IndexError, ValueError):
                errors.append(f"{name}:{lineno}: non-integer row id {row[:1]!r}")
        if ids != list(range(1, len(ids) + 1)):
            errors.append(f"{name}: row ids are not contiguous 1..{len(ids)}")
    return errors


def main(argv=()):
    paths = [Path(arg) for arg in argv] or sorted((ROOT / "research").glob("*.csv"))
    errors = []
    for path in paths:
        try:
            label = str(path.relative_to(ROOT))
        except ValueError:
            label = str(path)
        schema = SCHEMAS.get(label)
        if label.startswith("research/") and schema is None:
            errors.append(f"{label}: no pinned schema in tools/validate-csvs.py")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"{label}: unreadable ({exc})")
            continue
        errors += csv_errors(text, label, schema)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"{len(errors)} CSV schema error(s)", file=sys.stderr)
        return 1
    print(f"CSV schemas valid ({len(paths)} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
