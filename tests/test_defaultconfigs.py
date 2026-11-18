"""Tests for the pack-controlled server default layer."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_pack', ROOT / 'tools' / 'build-pack.py')
if spec is None or spec.loader is None:
    raise ImportError('cannot load build-pack module')
build_pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_pack)


class DefaultConfigsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name) / 'defaultconfigs'
        self.folder.mkdir()

    def test_missing_folder_is_empty(self):
        self.assertEqual(build_pack.read_defaultconfigs(self.folder / 'absent'), {})

    def test_partial_file_is_accepted_and_prefixed(self):
        (self.folder / 'create-server.toml').write_text('[kinetics.contraptions]\n\tmaxBlocksMoved = 1024\n')
        files = build_pack.read_defaultconfigs(self.folder)
        self.assertEqual(list(files), ['defaultconfigs/create-server.toml'])
        self.assertIn(b'maxBlocksMoved = 1024', files['defaultconfigs/create-server.toml'])

    def test_readme_is_skipped(self):
        (self.folder / 'README.md').write_text('notes\n')
        (self.folder / 'create-server.toml').write_text('[a]\nb = 1\n')
        self.assertEqual(list(build_pack.read_defaultconfigs(self.folder)),
                         ['defaultconfigs/create-server.toml'])

    def test_non_server_config_is_rejected(self):
        # Only *-server.toml is a server default; a client config here would be silently
        # misapplied on a dedicated server.
        (self.folder / 'create-client.toml').write_text('[a]\nb = 1\n')
        with self.assertRaisesRegex(ValueError, 'may only hold'):
            build_pack.read_defaultconfigs(self.folder)

    def test_invalid_toml_is_rejected(self):
        (self.folder / 'broken-server.toml').write_text('not = = valid\n')
        with self.assertRaisesRegex(ValueError, 'invalid TOML'):
            build_pack.read_defaultconfigs(self.folder)

    def test_jar_is_rejected(self):
        (self.folder / 'sneaky-server.toml.jar').write_bytes(b'x')
        with self.assertRaisesRegex(ValueError, 'jar not allowed'):
            build_pack.read_defaultconfigs(self.folder)

    def test_repository_layer_is_valid(self):
        files = build_pack.read_defaultconfigs(ROOT / 'defaultconfigs')
        self.assertTrue(files)
        for name in files:
            self.assertTrue(name.endswith('-server.toml'), name)


if __name__ == '__main__':
    unittest.main()
