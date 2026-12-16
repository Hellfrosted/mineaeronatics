"""Tests for research receipts: the exit code and output travel with the claim."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'tools/receipt.py'


class ReceiptTest(unittest.TestCase):

    def test_records_exit_code_and_output(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, '--label', 'probe', '--', sys.executable, '-c',
             'print("42")\nraise SystemExit(3)'],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 3)
        self.assertIn('### Receipt - probe', result.stdout)
        self.assertIn('- Exit: 3', result.stdout)
        self.assertIn('42', result.stdout)
        self.assertIn('- Recorded:', result.stdout)
        self.assertIn('- Python:', result.stdout)
        self.assertIn('- Git:', result.stdout)

    def test_appends_without_overwriting_existing_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            note = Path(temp) / 'note.md'
            note.write_text('# Existing notes\n\n')
            result = subprocess.run(
                [sys.executable, SCRIPT, '--label', 'boot', '--out', note, '--',
                 sys.executable, '-c', 'pass'],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')
            self.assertTrue(note.read_text().startswith('# Existing notes\n\n### Receipt - boot\n'))

    def test_preserves_command_arguments_and_markdown_output(self):
        source = 'import sys; print(sys.argv[1]); print("```"); print("err", file=sys.stderr)'
        result = subprocess.run(
            [sys.executable, SCRIPT, '--label', 'probe', '--', sys.executable, '-c', source, 'two words'],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn(" 'two words'\n````", result.stdout)
        self.assertIn('````text\ntwo words\n```\n[stderr]\nerr\n````', result.stdout)

    def test_records_missing_executable(self):
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(
                [sys.executable, SCRIPT, '--label', 'probe', '--', Path(temp) / 'missing'],
                capture_output=True, text=True, check=False,
            )
        self.assertEqual(result.returncode, 127)
        self.assertIn('- Exit: 127', result.stdout)
        self.assertIn('No such file or directory', result.stdout)

    def test_requires_a_command_after_separator(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, '--label', 'x', '--'],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 2)


if __name__ == '__main__':
    unittest.main()
