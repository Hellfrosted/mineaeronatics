import hashlib
import json
import runpy
import tempfile
import unittest
import zipfile
from pathlib import Path

TOOL = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "research/w10-pakku-slice/prism-payload.py")
)


class PrismPayloadTests(unittest.TestCase):
    def test_reject_bad_cache_and_preserve_existing_instance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game = root / "game"
            game.mkdir()
            (game / "save").write_bytes(b"keep")
            cache = root / "cache"
            (cache / "mods").mkdir(parents=True)
            (cache / "mods/test.jar").write_bytes(b"bad")
            archive = root / "client.mrpack"
            pin = dict(
                path="mods/test.jar",
                fileSize=3,
                hashes={"sha512": hashlib.sha512(b"jar").hexdigest()},
                env={"client": "required", "server": "unsupported"},
            )
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("modrinth.index.json", json.dumps({"files": [pin]}))
            with self.assertRaisesRegex(ValueError, "fail pin"):
                TOOL["replace"](game, archive, cache, root / "backup")
            self.assertEqual((game / "save").read_bytes(), b"keep")
            self.assertFalse((root / "backup").exists())

    def test_rollback_preserves_saves_written_after_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game, backup, displaced = (root / n for n in ("game", "backup", "displaced"))
            for folder, payload in ((game, b"new"), (backup, b"old")):
                (folder / "saves").mkdir(parents=True)
                (folder / "saves/world").write_bytes(payload)
                (folder / "version").write_bytes(payload)
            TOOL["rollback"](game, backup, displaced)
            self.assertEqual((game / "saves/world").read_bytes(), b"new")
            self.assertEqual((game / "version").read_bytes(), b"old")
            self.assertEqual((backup / "saves/world").read_bytes(), b"old")

    def test_recover_after_interruption_between_renames(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game, snapshot = root / "game", root / "snapshot"
            game.mkdir()
            (game / "marker").write_bytes(b"original")
            game.rename(snapshot)  # Simulate process interruption before stage.rename(game).
            TOOL["recover"](game, snapshot)
            self.assertEqual((game / "marker").read_bytes(), b"original")
            with self.assertRaisesRegex(ValueError, "requires absent game"):
                TOOL["recover"](game, snapshot)

    def test_reject_non_managed_paths(self):
        for path in ("saves/world/data", "mods/../options.txt", "mods\\bad.jar"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                TOOL["destination"](path)
