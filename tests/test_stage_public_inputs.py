"""Tests for reconstructing the build witness from tracked files only."""
import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    if spec is None or spec.loader is None:
        raise ImportError(f'cannot load {relative}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


stage_tool = load('stage_public_inputs', 'pakku/stage-public-inputs.py')
validate_pack = load('validate_pack', 'tools/validate-pack.py')


def digest(data):
    return hashlib.sha256(data).hexdigest()


class StagePublicInputsTest(unittest.TestCase):

    def fixture(self, files, checksums):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        for relative, data in files.items():
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        lines = ''.join(
            f'{digest(data) if not isinstance(data, str) else data}  {path}\n'
            for path, data in checksums.items()
        )
        checksum_file = root / 'pakku/full-source/overrides.sha256'
        checksum_file.parent.mkdir(parents=True, exist_ok=True)
        checksum_file.write_text(lines)
        return root

    def test_current_repository_stages_every_reviewed_input(self):
        checksums = stage_tool.parse_checksums(
            (ROOT / 'pakku/full-source/overrides.sha256').read_text())
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'witness'
            count, normalized = stage_tool.stage(ROOT, output)
            self.assertEqual(count, len(checksums))
            # A checkout may already hold CRLF on disk (normalized == 0) or LF
            # (normalized == 61); the per-file digest assertions below are what matter.
            self.assertLessEqual(normalized, 61)
            staged = sorted(
                path.relative_to(output).as_posix()
                for path in output.rglob('*') if path.is_file()
            )
            self.assertEqual(staged, sorted(checksums))
            for path, expected in checksums.items():
                self.assertEqual(digest((output / path).read_bytes()), expected, path)

    def test_restores_reviewed_crlf_bytes_from_lf_checkout(self):
        root = self.fixture(
            {'overrides/config/example.toml': b'first\nsecond\n'},
            {'.pakku/overrides/config/example.toml': digest(b'first\r\nsecond\r\n')},
        )
        output = root / 'witness'
        count, normalized = stage_tool.stage(root, output)
        self.assertEqual((count, normalized), (1, 1))
        self.assertEqual(
            (output / '.pakku/overrides/config/example.toml').read_bytes(),
            b'first\r\nsecond\r\n',
        )

    def test_maps_license_mirror_and_vendor_embedded_jar(self):
        jar = b'embedded jar bytes'
        license_text = b'MIT license text'
        root = self.fixture(
            {
                'licenses/Example-MIT.txt': license_text,
                'vendor/magiclib/example-mod-1.0.jar': jar,
            },
            {
                '.pakku/overrides/mineaeronatics-licenses/Example-MIT.txt': digest(license_text),
                '.pakku/overrides/mods/example-mod-1.0.jar': digest(jar),
            },
        )
        output = root / 'witness'
        stage_tool.stage(root, output)
        self.assertEqual(
            (output / '.pakku/overrides/mineaeronatics-licenses/Example-MIT.txt').read_bytes(),
            license_text,
        )
        self.assertEqual((output / '.pakku/overrides/mods/example-mod-1.0.jar').read_bytes(), jar)

    def test_reports_missing_tracked_source_without_creating_output(self):
        root = self.fixture(
            {},
            {'.pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar': digest(b'missing')},
        )
        output = root / 'witness'
        with self.assertRaises(ValueError) as caught:
            stage_tool.stage(root, output)
        self.assertIn('no tracked source', str(caught.exception))
        self.assertIn('tailcraft', str(caught.exception))
        self.assertFalse(output.exists())

    def test_rejects_tracked_override_missing_from_checksums(self):
        root = self.fixture(
            {'overrides/config/extra.toml': b'new\n'},
            {},
        )
        with self.assertRaisesRegex(ValueError, 'tracked override missing from overrides.sha256'):
            stage_tool.stage(root, root / 'witness')

    def test_rejects_drifted_tracked_file(self):
        root = self.fixture(
            {'overrides/config/example.toml': b'changed\n'},
            {'.pakku/overrides/config/example.toml': digest(b'reviewed\n')},
        )
        with self.assertRaisesRegex(ValueError, 'does not match reviewed checksum'):
            stage_tool.stage(root, root / 'witness')

    def test_refuses_existing_output(self):
        root = self.fixture(
            {'overrides/config/example.toml': b'same\n'},
            {'.pakku/overrides/config/example.toml': digest(b'same\n')},
        )
        output = root / 'witness'
        output.mkdir()
        with self.assertRaisesRegex(ValueError, 'output already exists'):
            stage_tool.stage(root, output)

    def test_mapping_stays_in_sync_with_validate_pack(self):
        labels = ['overrides/config/a.toml', 'overrides/openloader/minea-recipe-fixes/data/a.json',
                  'overrides/openloader/minea-geology-fixes/data/a.json',
                  'overrides/openloader/minea-sable-fixes/data/a.json',
                  'overrides/openloader/minea-tag-fixes/data/a.json',
                  'side-overrides/client/options.txt', 'side-overrides/server/server.properties',
                  'defaultconfigs/create-server.toml', 'modrinth-overrides/config/a.json5',
                  'licenses/Foo.txt']
        for label in labels:
            with self.subTest(label=label):
                if label.startswith('licenses/'):
                    continue
                self.assertEqual(
                    stage_tool.tracked_override_target(label),
                    validate_pack.tracked_override_target(label),
                )


if __name__ == '__main__':
    unittest.main()
