"""Validate tracked research CSV schemas before a build or a test run.

Every row must have the header's field count (an unquoted comma in a
free-text field shifts the columns), no blank rows, and -- for files whose
first column is ``row`` -- ids contiguous from 1 (a dropped block of rows is
an error, not a silent renumbering).
"""
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def csv_errors(text, name='<csv>'):
    rows = list(csv.reader(io.StringIO(text, newline='')))
    if not rows:
        return [f'{name}: empty file']
    errors = []
    width = len(rows[0])
    for lineno, row in enumerate(rows, start=1):
        if len(row) != width:
            errors.append(f'{name}:{lineno}: {len(row)} fields, expected {width}')
        if not any(field.strip() for field in row):
            errors.append(f'{name}:{lineno}: blank row')
    if rows[0] and rows[0][0] == 'row':
        ids = []
        for lineno, row in enumerate(rows[1:], start=2):
            try:
                ids.append(int(row[0]))
            except (IndexError, ValueError):
                errors.append(f'{name}:{lineno}: non-integer row id {row[:1]!r}')
        if ids != list(range(1, len(ids) + 1)):
            errors.append(f'{name}: row ids are not contiguous 1..{len(ids)}')
    return errors


def main(argv=()):
    paths = [Path(arg) for arg in argv] or sorted((ROOT / 'research').glob('*.csv'))
    errors = []
    for path in paths:
        try:
            label = str(path.relative_to(ROOT))
        except ValueError:
            label = str(path)
        try:
            text = path.read_text(encoding='utf-8')
        except OSError as exc:
            errors.append(f'{label}: unreadable ({exc})')
            continue
        errors += csv_errors(text, label)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f'{len(errors)} CSV schema error(s)', file=sys.stderr)
        return 1
    print(f'CSV schemas valid ({len(paths)} files)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
