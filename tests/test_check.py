"""Tests for the fence: a green run means nothing unless a defect is refused."""
import importlib.util
import io
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('check_tool', ROOT / 'tools/check.py')
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load check module')
check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check)


class FenceTest(unittest.TestCase):

    def test_stops_at_first_failure_without_running_later_checks(self):
        out, err = io.StringIO(), io.StringIO()
        checks = (
            ('ok', (sys.executable, '-c', 'pass')),
            ('bad', (sys.executable, '-c', 'raise SystemExit(7)')),
            ('unreachable', (sys.executable, '-c', 'pass')),
        )
        with redirect_stdout(out), redirect_stderr(err):
            code = check.run(checks)
        self.assertEqual(code, 7)
        self.assertIn('FENCE refused: bad exited 7', err.getvalue())
        self.assertNotIn('unreachable', out.getvalue())

    def test_every_check_passing_returns_zero(self):
        out, err = io.StringIO(), io.StringIO()
        checks = (
            ('first', (sys.executable, '-c', 'pass')),
            ('second', (sys.executable, '-c', 'pass')),
        )
        with redirect_stdout(out), redirect_stderr(err):
            code = check.run(checks)
        self.assertEqual(code, 0)
        self.assertIn('== second ==', out.getvalue())
        self.assertEqual(err.getvalue(), '')

    def test_self_test_proves_refusal(self):
        result = subprocess.run(
            [sys.executable, ROOT / 'tools/check.py', '--self-test'],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('SELF-TEST passed', result.stdout)

    def test_ci_and_contributors_call_the_same_fence(self):
        workflow = (ROOT / '.github/workflows/validate.yml').read_text()
        contributing = (ROOT / 'CONTRIBUTING.md').read_text()
        self.assertIn('python3 tools/check.py', workflow)
        self.assertIn('python3 tools/check.py', contributing)


if __name__ == '__main__':
    unittest.main()
