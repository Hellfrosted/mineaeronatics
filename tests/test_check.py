"""Tests for the fence: a green run means nothing unless a defect is refused."""
import importlib.util
import io
import sys
import tempfile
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

    def test_all_passing_checks_run(self):
        checks = tuple(
            (name, (sys.executable, '-c', f'from pathlib import Path; Path({name!r}).touch()'))
            for name in ('first', 'second')
        )
        with tempfile.TemporaryDirectory() as cwd, redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(check.run(checks, root=Path(cwd)), 0)
            self.assertEqual({path.name for path in Path(cwd).iterdir()}, {'first', 'second'})

    def test_self_test_proves_failing_check_is_refused(self):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(check.self_test(), 0)
        self.assertIn('SELF-TEST passed', out.getvalue())


if __name__ == '__main__':
    unittest.main()
