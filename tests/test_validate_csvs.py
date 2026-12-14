"""Tests for the tracked research CSV schema fence."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_csvs', ROOT / 'tools/validate-csvs.py')
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load validate-csvs module')
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)
csv_errors = module.csv_errors

HEADER = 'candidate,source,url,user_constraint,metadata,version,version_url,release_date,review'
GOOD_ROW = 'mod-a,modrinth,https://example.com/a,,plain metadata,1.0,https://example.com/v1,2026-01-01,ok'


class CsvSchemaTests(unittest.TestCase):
    def test_valid_csv_passes(self):
        self.assertEqual(csv_errors(f'{HEADER}\n{GOOD_ROW}\n'), [])

    def test_unquoted_comma_shift_is_refused(self):
        # The 2026-11-18 W11 shard-1 mistake: free text with an unquoted comma
        # shifted every later column and silently dropped trailing rows.
        shifted = 'mod-a,modrinth,https://example.com/a,,metadata, with comma,1.0,https://example.com/v1,2026-01-01,ok'
        errors = csv_errors(f'{HEADER}\n{shifted}\n')
        self.assertTrue(any('10 fields, expected 9' in e for e in errors), errors)

    def test_dropped_row_block_is_refused(self):
        text = 'row,candidate\n1,a\n2,b\n5,e\n'
        errors = csv_errors(text)
        self.assertTrue(any('not contiguous' in e for e in errors), errors)

    def test_contiguous_row_ids_pass(self):
        self.assertEqual(csv_errors('row,candidate\n1,a\n2,b\n3,c\n'), [])

    def test_blank_row_is_refused(self):
        errors = csv_errors(f'{HEADER}\n{GOOD_ROW}\n\n')
        self.assertTrue(any('blank row' in e for e in errors), errors)

    def test_crlf_line_endings_pass(self):
        self.assertEqual(csv_errors(f'{HEADER}\r\n{GOOD_ROW}\r\n'), [])


if __name__ == '__main__':
    unittest.main()
