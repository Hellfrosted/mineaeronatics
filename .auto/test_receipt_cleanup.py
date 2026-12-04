import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from receipt_cleanup import journal_receipt, lease_fds, runtime_lane


class RuntimeLaneTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        reserve = patch("receipt_cleanup.MIN_FREE", 0)
        reserve.start()
        self.addCleanup(reserve.stop)
        self.root = Path(scratch.name) / "run/candidate-intake"
        self.receipt = self.root / "candidate-125-abcdefgh"
        (self.receipt / "server/mods").mkdir(parents=True)
        (self.receipt / "server/world").mkdir()
        (self.receipt / "server/world/level.dat").touch()
        (self.receipt / "pin.json").touch()

    def test_cleanup_after_exception_preserves_evidence(self):
        with self.assertRaisesRegex(RuntimeError, "test failure"), runtime_lane(self.root, "1"):
            journal_receipt(self.receipt)
            raise RuntimeError("test failure")
        self.assertFalse((self.receipt / "server/mods").exists())
        self.assertTrue((self.receipt / "server/world/level.dat").exists())
        self.assertTrue((self.receipt / "pin.json").exists())

    def test_active_lane_blocks_cleanup_and_same_lane(self):
        cli = str(Path(__file__).with_name("receipt_cleanup.py"))
        with runtime_lane(self.root, "1"):
            cleanup = subprocess.run(
                [sys.executable, cli, str(self.root), "--closed"], capture_output=True, check=False
            )
            self.assertIn(b"managed trial", cleanup.stderr)
            with (
                self.assertRaisesRegex(RuntimeError, "lane 1 is busy"),
                runtime_lane(self.root, "1"),
            ):
                self.fail("same lane acquired twice")
            self.assertEqual(len(lease_fds()), 2)
        self.assertTrue((self.receipt / "server/mods").exists())

    def test_inherited_lease_survives_runner_exit(self):
        cli = str(Path(__file__).with_name("receipt_cleanup.py"))
        with runtime_lane(self.root, "1"):
            child = subprocess.Popen(
                [sys.executable, "-c", "import sys; sys.stdin.buffer.read()"],
                stdin=subprocess.PIPE,
                pass_fds=lease_fds(),
            )
        try:
            cleanup = subprocess.run(
                [sys.executable, cli, str(self.root), "--closed"], capture_output=True, check=False
            )
            self.assertNotEqual(cleanup.returncode, 0)
            self.assertIn(b"managed trial", cleanup.stderr)
            self.assertTrue((self.receipt / "server/mods").exists())
        finally:
            child.communicate(timeout=5)
        with runtime_lane(self.root, "1"):
            journal_receipt(self.receipt)
        self.assertFalse((self.receipt / "server/mods").exists())

    def test_storage_budget_stops_staging_without_deleting_world(self):
        with (
            patch("receipt_cleanup.MAX_TREE", 0),
            self.assertRaisesRegex(RuntimeError, "Storage budget reached"),
            runtime_lane(self.root, "1"),
        ):
            self.fail("over-budget lane acquired")
        self.assertTrue((self.receipt / "server/world/level.dat").exists())

    def test_recover_only_owned_instance_without_following_symlinks(self):
        journal = self.root / ".lane-2.receipt"
        world = self.receipt / "server/world"
        client = self.receipt / "client"
        client.mkdir()
        (client / "assets").symlink_to(world, target_is_directory=True)
        journal.write_text(self.receipt.name + "\n")
        with runtime_lane(self.root, "2"):
            self.assertFalse((self.receipt / "server/mods").exists())
            self.assertFalse((client / "assets").is_symlink())
            self.assertTrue((world / "level.dat").is_file())
            self.assertFalse(journal.exists())


if __name__ == "__main__":
    unittest.main()
