import hashlib
import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('make_tmrv_test_mrpack', ROOT / 'tools/make-tmrv-test-mrpack.py')
if spec is None or spec.loader is None:
    raise ImportError('cannot load make-tmrv-test-mrpack module')
transformer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transformer)


class TmrvTestArchiveTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)
        self.source = self.directory / 'input.mrpack'
        self.output = self.directory / 'local-test.mrpack'
        old_reference = {
            'path': transformer.OLD_PATH,
            'hashes': {'sha512': transformer.OLD_SHA512},
            'downloads': [transformer.OLD_URL],
            'env': {'client': 'required', 'server': 'unsupported'},
        }
        manifest = {
            'formatVersion': 1,
            'game': 'minecraft',
            'dependencies': {'minecraft': '1.21.1', 'neoforge': '21.1.266'},
            'versionId': 'test-snapshot',
            'summary': 'test',
            'files': [old_reference],
        }
        with zipfile.ZipFile(self.source, 'w') as archive:
            archive.writestr('modrinth.index.json', json.dumps(manifest).encode())
            archive.writestr('overrides/config/example.txt', b'fixture override')
        self.source_hash = hashlib.sha256(self.source.read_bytes()).hexdigest()

    def transform(self):
        with patch.object(transformer, 'INPUT_SHA256', self.source_hash):
            return transformer.transform(self.source, self.output)

    def test_replaces_pinned_reference_and_preserves_overrides(self):
        self.transform()
        with zipfile.ZipFile(self.output) as archive:
            manifest = json.loads(archive.read('modrinth.index.json'))
            self.assertEqual(archive.read('overrides/config/example.txt'), b'fixture override')
            self.assertEqual(manifest['files'], [{
                'path': transformer.NEW_PATH,
                'hashes': {'sha1': transformer.NEW_SHA1, 'sha512': transformer.NEW_SHA512},
                'env': {'client': 'required', 'server': 'unsupported'},
                'downloads': [transformer.NEW_URL],
                'fileSize': transformer.NEW_SIZE,
            }])
            self.assertNotEqual(manifest['versionId'], 'test-snapshot')
            self.assertIn('not for Modrinth upload', manifest['summary'])
            self.assertFalse(any(name.lower().endswith('.jar') for name in archive.namelist()))
            # Fixed stamps keep the returned digest reproducible; a clock-derived stamp
            # would change the digest between runs without changing the archive's content.
            self.assertEqual({info.date_time for info in archive.infolist()}, {(1980, 1, 1, 0, 0, 0)})

    def test_returns_the_written_archive_digest(self):
        self.assertEqual(self.transform(), hashlib.sha256(self.output.read_bytes()).hexdigest())

    def test_refuses_to_overwrite_an_existing_archive(self):
        self.transform()
        original = self.output.read_bytes()
        with self.assertRaises(FileExistsError):
            self.transform()
        self.assertEqual(self.output.read_bytes(), original)

    def test_rejects_unpinned_input(self):
        with (
            patch.object(transformer, 'INPUT_SHA256', '0' * 64),
            self.assertRaisesRegex(ValueError, 'pinned, reviewed client snapshot'),
        ):
            transformer.transform(self.source, self.output)
        self.assertFalse(self.output.exists())


if __name__ == '__main__':
    unittest.main()
