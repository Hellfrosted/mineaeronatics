"""Tests for early validation of the tracked pack inputs."""
import hashlib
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

    def test_rejects_bad_external_pin_side(self):
        source = self.fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        policy['external_refs'][0]['side'] = 'INVALID'
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = pack.validate(source)
        self.assertTrue(any('bad side' in error for error in errors), errors)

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

    def test_accepts_modrinth_split_of_external_pins(self):
        source = self.fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        policy['modrinth_split'] = [policy['external_refs'][0]['path']]
        (source / 'export-pins.json').write_text(json.dumps(policy))
        self.assertEqual([], pack.validate(source))

    def test_rejects_bad_modrinth_split(self):
        source = self.fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        policy['modrinth_split'] = ['mods/not-a-pin.jar']
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = pack.validate(source)
        self.assertTrue(any('modrinth_split entry is not an external pin' in e for e in errors), errors)
        policy['modrinth_split'] = 'mods/external.jar'
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = pack.validate(source)
        self.assertTrue(any('modrinth_split must be a list' in e for e in errors), errors)

    def test_rejects_duplicate_modrinth_split(self):
        source = self.fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        path = policy['external_refs'][0]['path']
        policy['modrinth_split'] = [path, path]
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = pack.validate(source)
        self.assertTrue(any('modrinth_split has duplicate paths' in e for e in errors), errors)

    def test_requires_tracked_override_in_checksums(self):
        source = self.fixture()
        (source / 'overrides/config').mkdir(parents=True)
        (source / 'overrides/config/extra.toml').write_text('new\n')
        errors = pack.validate(source, overrides_dir=source / 'overrides',
                               side_dir=source / 'side-overrides')
        self.assertIn('tracked override missing from overrides.sha256: overrides/config/extra.toml',
                      errors)

    def test_detects_tracked_override_content_drift(self):
        source = self.fixture()
        target = source / 'overrides/config/extra.toml'
        target.parent.mkdir(parents=True)
        target.write_text('new\n')
        checksum = source / 'overrides.sha256'
        checksum.write_text(checksum.read_text()
            + f'{hashlib.sha256(b"old").hexdigest()}  .pakku/overrides/config/extra.toml\n')
        errors = pack.validate(source, overrides_dir=source / 'overrides',
                               side_dir=source / 'side-overrides')
        self.assertIn('tracked override differs from reviewed hash: overrides/config/extra.toml',
                      errors)

    def test_accepts_lf_checkout_for_crlf_reviewed_digest(self):
        source = self.fixture()
        target = source / 'overrides/config/extra.toml'
        target.parent.mkdir(parents=True)
        target.write_bytes(b'line\n')
        checksum = source / 'overrides.sha256'
        digest = hashlib.sha256(b'line\r\n').hexdigest()
        checksum.write_text(checksum.read_text()
            + f'{digest}  .pakku/overrides/config/extra.toml\n')
        errors = pack.validate(source, overrides_dir=source / 'overrides',
                               side_dir=source / 'side-overrides')
        self.assertEqual([], errors)

    def test_maps_geology_reference_to_openloader_pack_path(self):
        source = self.fixture()
        target = source / 'overrides/openloader/minea-geology-fixes/data/a.json'
        target.parent.mkdir(parents=True)
        target.write_text('{}\n')
        checksum = source / 'overrides.sha256'
        digest = hashlib.sha256(b'{}\n').hexdigest()
        checksum.write_text(checksum.read_text()
            + f'{digest}  .pakku/overrides/config/openloader/packs/minea-geology-fixes/data/a.json\n')
        errors = pack.validate(source, overrides_dir=source / 'overrides',
                               side_dir=source / 'side-overrides')
        self.assertEqual([], errors)

    def test_maps_tag_fixes_reference_to_openloader_pack_path(self):
        source = self.fixture()
        target = source / 'overrides/openloader/minea-tag-fixes/data/a.json'
        target.parent.mkdir(parents=True)
        target.write_text('{}\n')
        checksum = source / 'overrides.sha256'
        digest = hashlib.sha256(b'{}\n').hexdigest()
        checksum.write_text(checksum.read_text()
            + f'{digest}  .pakku/overrides/config/openloader/packs/minea-tag-fixes/data/a.json\n')
        errors = pack.validate(source, overrides_dir=source / 'overrides',
                               side_dir=source / 'side-overrides')
        self.assertEqual([], errors)

    def test_rejects_checksummed_defaultconfig_without_tracked_file(self):
        source = self.fixture()
        defaults = source / 'defaultconfigs'
        defaults.mkdir()
        errors = pack.validate(source, defaults_dir=defaults)
        self.assertIn('checksum defaultconfig missing tracked reference: create-server.toml',
                      errors)

    def test_rejects_missing_defaultconfigs_directory(self):
        source = self.fixture()
        errors = pack.validate(source, defaults_dir=source / 'missing-defaultconfigs')
        self.assertTrue(any('tracked defaultconfigs directory missing' in e for e in errors), errors)


    def channel_fixture(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        source = root / 'source'
        source.mkdir()
        for path in ('overrides', 'side-overrides/client', 'side-overrides/server',
                     'defaultconfigs', 'modrinth-overrides/config'):
            (root / path).mkdir(parents=True)
        policy = json.loads((pack.SOURCE / 'export-pins.json').read_text())
        policy['modrinth_overrides'] = ['config/extra.toml']
        policy['modrinth_override_removals'] = ['config/old.toml']
        (source / 'export-pins.json').write_text(json.dumps(policy))
        (root / 'modrinth-overrides/config/extra.toml').write_text('x\n')
        digest = hashlib.sha256(b'x\n').hexdigest()
        (source / 'overrides.sha256').write_text(
            f'{digest}  .pakku/modrinth-overrides/config/extra.toml\n')
        return root, source

    def validate_channel(self, root, source):
        return pack.validate(source, defaults_dir=root / 'defaultconfigs',
                             overrides_dir=root / 'overrides',
                             side_dir=root / 'side-overrides',
                             modrinth_dir=root / 'modrinth-overrides')

    def test_accepts_modrinth_channel_overrides(self):
        root, source = self.channel_fixture()
        self.assertEqual([], self.validate_channel(root, source))

    def test_rejects_missing_tracked_modrinth_override(self):
        root, source = self.channel_fixture()
        (root / 'modrinth-overrides/config/extra.toml').unlink()
        errors = self.validate_channel(root, source)
        self.assertIn(
            'modrinth_overrides entry missing tracked file: modrinth-overrides/config/extra.toml',
            errors)

    def test_rejects_untracked_modrinth_override_file(self):
        root, source = self.channel_fixture()
        (root / 'modrinth-overrides/config/stray.toml').write_text('y\n')
        errors = self.validate_channel(root, source)
        self.assertIn(
            'tracked modrinth override missing from export-pins modrinth_overrides: '
            'modrinth-overrides/config/stray.toml', errors)

    def test_requires_and_verifies_modrinth_override_checksum(self):
        root, source = self.channel_fixture()
        (root / 'modrinth-overrides/config/extra.toml').write_text('changed\n')
        errors = self.validate_channel(root, source)
        self.assertIn(
            'tracked override differs from reviewed hash: modrinth-overrides/config/extra.toml',
            errors)
        checksum = source / 'overrides.sha256'
        checksum.write_text(
            f'{hashlib.sha256(b"stale").hexdigest()}  '
            '.pakku/modrinth-overrides/config/stale.toml\n')
        errors = self.validate_channel(root, source)
        for message in (
            'tracked override missing from overrides.sha256: modrinth-overrides/config/extra.toml',
            'checksum modrinth override missing tracked reference: config/stale.toml',
        ):
            with self.subTest(message=message):
                self.assertIn(message, errors)

    def test_rejects_bad_modrinth_channel_override_lists(self):
        bad = (
            ('modrinth_overrides', 'config/extra.toml'),
            ('modrinth_overrides', ['../extra.toml']),
            ('modrinth_overrides', ['/config/extra.toml']),
            ('modrinth_overrides', ['mods/extra.jar']),
            ('modrinth_overrides', ['config/extra.toml', 'config/extra.toml']),
            ('modrinth_override_removals', ['config/old.toml', 'config/old.toml']),
            ('modrinth_override_removals', ['mods/old.jar']),
        )
        for index, (key, value) in enumerate(bad):
            with self.subTest(key=key, value=value):
                root, source = self.channel_fixture()
                policy = json.loads((source / 'export-pins.json').read_text())
                policy[key] = value
                (source / 'export-pins.json').write_text(json.dumps(policy))
                errors = self.validate_channel(root, source)
                self.assertTrue(any(key in error for error in errors), errors)

    def test_rejects_overlapping_modrinth_override_lists(self):
        root, source = self.channel_fixture()
        policy = json.loads((source / 'export-pins.json').read_text())
        policy['modrinth_override_removals'] = ['config/extra.toml']
        (source / 'export-pins.json').write_text(json.dumps(policy))
        errors = self.validate_channel(root, source)
        self.assertTrue(any('overlap' in error for error in errors), errors)


if __name__ == '__main__':
    unittest.main()
