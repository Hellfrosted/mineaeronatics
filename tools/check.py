"""The verification fence: one check definition shared by contributors, CI and tests."""
import argparse
import io
import subprocess
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# One definition, several surfaces: `python3 tools/check.py` locally, the same
# command in CI, and `run()` with injected checks in the unit tests.
CHECKS = (
    ('ruff', (sys.executable, '-m', 'ruff', 'check', 'tools', 'tests',
              'research/w10-pakku-slice', 'server-baseline/install.py')),
    ('export pins and checksums', (sys.executable, 'tools/validate-pack.py')),
    ('csv schemas', (sys.executable, 'tools/validate-csvs.py')),
    # The inventory is machine-readable evidence, not fence output.
    ('pakku metadata', (sys.executable, 'tools/audit-pakku.py', '--inventory'), True),
    ('unit tests', (sys.executable, '-m', 'unittest', 'discover', '-s', 'tests')),
)


def run(checks, root=ROOT):
    """Run checks in order; stop at the first failure and return its exit code."""
    for label, command, *rest in checks:
        quiet = bool(rest and rest[0])
        print(f'== {label} ==', flush=True)
        result = subprocess.run(
            command, cwd=root, stdout=subprocess.DEVNULL if quiet else None, check=False,
        )
        if result.returncode:
            print(f'FENCE refused: {label} exited {result.returncode}', file=sys.stderr)
            return result.returncode
    return 0


def self_test():
    """Prove the fence refuses a failing check instead of reporting a green run."""
    out, err = io.StringIO(), io.StringIO()
    injected = (
        ('deliberate failure', (sys.executable, '-c', 'raise SystemExit(7)')),
        ('must not run', (sys.executable, '-c', "from pathlib import Path; Path('ran').touch()")),
    )
    with tempfile.TemporaryDirectory() as cwd, redirect_stdout(out), redirect_stderr(err):
        code = run(injected, root=Path(cwd))
        later_check_ran = (Path(cwd) / 'ran').exists()
    refused = 'FENCE refused: deliberate failure exited 7' in err.getvalue()
    if code != 7 or not refused or later_check_ran:
        print('SELF-TEST failed: a failing check was accepted or later checks ran', file=sys.stderr)
        return 1
    print('SELF-TEST passed: failing check refused (exit 7), later checks skipped')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true', help='prove a failing check is refused')
    args = parser.parse_args()
    return self_test() if args.self_test else run(CHECKS)


if __name__ == '__main__':
    raise SystemExit(main())
