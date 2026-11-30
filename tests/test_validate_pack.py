"""Tests for early validation of the tracked pack inputs."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_pack', ROOT / 'tools/validate-pack.py')
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load validate-pack module')
pack = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pack)


class ValidatePackTest(unittest.TestCase):

    def fixture(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        source = Path(temp.name)
        for name in ('export-pins.json', 'overrides.sha256'):
            (source / name).write_bytes((pack.SOURCE / name).read_bytes())
        return source

    def test_reviewed_inputs_are_valid(self):
        self.assertEqual(pack.validate(), [])

    def test_rejects_bad_external_pin_side(self):
        source = self.fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        policy['external_refs'][0]['side'] = 'INVALID'
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = pack.validate(source)
        self.assertTrue(any('bad side' in error for error in errors), errors)

    def test_rejects_missing_defaultconfig_checksum(self):
        source = self.fixture()
        lines = (source / 'overrides.sha256').read_text().splitlines()
        kept = [line for line in lines if 'defaultconfigs/create-server.toml' not in line]
        (source / 'overrides.sha256').write_text('\n'.join(kept) + '\n')
        errors = pack.validate(source)
        self.assertTrue(any('create-server.toml' in error for error in errors), errors)

    def test_rejects_defaultconfig_in_client_only_scope(self):
        source = self.fixture()
        checksum = source / 'overrides.sha256'
        checksum.write_text(checksum.read_text().replace(
            '.pakku/overrides/defaultconfigs/', '.pakku/client-overrides/defaultconfigs/'))
        self.assertTrue(any('shared defaultconfig missing' in e for e in pack.validate(source)))

    def test_detects_defaultconfig_content_drift(self):
        source = self.fixture()
        default = source / 'create-server.toml'
        default.write_text('# not the reviewed input\n')
        self.assertIn('tracked defaultconfig differs from reviewed hash: create-server.toml',
                      pack.validate(source, defaults_dir=source))

    def test_rejects_malformed_external_pin_without_raising(self):
        source = self.fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        pin = policy['external_refs'][0]
        pin.update(path='mods/../unsafe.jar', downloads=pin['downloads'] * 2,
                   fileSize=True, hashes={'sha1': None, 'sha512': 123})
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = pack.validate(source)
        for field in ('external pin path', 'downloads', 'fileSize', 'sha1', 'sha512'):
            with self.subTest(field=field):
                self.assertTrue(any(field in error for error in errors), errors)


if __name__ == '__main__':
    unittest.main()
