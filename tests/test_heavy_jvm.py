"""Tests for the shared heavy-JVM runtime gate wrapper."""

import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/heavy-jvm.py"
HIGH_KB = 16 * 1024 * 1024


def run_tool(*args):
    return subprocess.run(
        [sys.executable, str(TOOL), *args], capture_output=True, text=True, check=False
    )


def write_meminfo(path, available_kb):
    path.write_text(f"MemTotal: 32768 kB\nMemAvailable: {available_kb} kB\n", encoding="utf-8")


class HeavyJvmTest(unittest.TestCase):
    def test_refuses_low_memory_before_running_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            meminfo, marker = tmp / "meminfo", tmp / "ran"
            write_meminfo(meminfo, 1024 * 1024)
            result = run_tool(
                "--meminfo",
                str(meminfo),
                "--lock-file",
                str(tmp / "runtime.lock"),
                "--",
                sys.executable,
                "-c",
                f"from pathlib import Path; Path({str(marker)!r}).touch()",
            )
            self.assertEqual(result.returncode, 75, result.stderr)
            self.assertIn("MemAvailable", result.stderr)
            self.assertIn("11 GiB", result.stderr)
            self.assertFalse(marker.exists())

    def test_refuses_when_lock_is_held(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            meminfo, lock = tmp / "meminfo", tmp / "runtime.lock"
            holder, marker = tmp / "runtime.holder", tmp / "ran"
            write_meminfo(meminfo, HIGH_KB)
            first = subprocess.Popen(
                [
                    sys.executable,
                    str(TOOL),
                    "--meminfo",
                    str(meminfo),
                    "--lock-file",
                    str(lock),
                    "--",
                    sys.executable,
                    "-c",
                    "import time; time.sleep(1.5)",
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            try:
                deadline = time.time() + 5
                while time.time() < deadline and not holder.exists():
                    time.sleep(0.05)
                self.assertTrue(holder.exists(), "first heavy JVM did not acquire the lock")
                result = run_tool(
                    "--meminfo",
                    str(meminfo),
                    "--lock-file",
                    str(lock),
                    "--",
                    sys.executable,
                    "-c",
                    f"from pathlib import Path; Path({str(marker)!r}).touch()",
                )
                self.assertEqual(result.returncode, 75, result.stderr)
                self.assertIn("runtime lock is held", result.stderr)
                self.assertFalse(marker.exists())
            finally:
                self.assertEqual(first.wait(timeout=5), 0)
            self.assertFalse(holder.exists())

    def test_runs_command_and_releases_holder_when_gate_allows(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            meminfo, marker = tmp / "meminfo", tmp / "ran"
            lock = tmp / "runtime.lock"
            write_meminfo(meminfo, HIGH_KB)
            result = run_tool(
                "--meminfo",
                str(meminfo),
                "--lock-file",
                str(lock),
                "--",
                sys.executable,
                "-c",
                f"from pathlib import Path; Path({str(marker)!r}).touch()",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(marker.exists())
            self.assertFalse(lock.with_suffix(".holder").exists())


if __name__ == "__main__":
    unittest.main()
