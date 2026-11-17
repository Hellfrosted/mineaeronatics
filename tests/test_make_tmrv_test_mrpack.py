import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('make_tmrv_test_mrpack', ROOT / 'tools/make-tmrv-test-mrpack.py')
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

    def test_replaces_only_pinned_reference_and_preserves_overrides(self):
        with patch.object(transformer, 'INPUT_SHA256', self.source_hash):
            result = transformer.transform(self.source, self.output)
            with zipfile.ZipFile(self.output) as archive:
                manifest = json.loads(archive.read('modrinth.index.json'))
                self.assertEqual(archive.read('overrides/config/example.txt'), b'fixture override')
                references = manifest['files']
                self.assertEqual([entry['path'] for entry in references], [transformer.NEW_PATH])
                self.assertEqual(references[0]['downloads'], [transformer.NEW_URL])
                self.assertEqual(references[0]['hashes']['sha512'], transformer.NEW_SHA512)
                self.assertEqual(references[0]['fileSize'], transformer.NEW_SIZE)
                self.assertIn('local-tmrv094', manifest['versionId'])
                self.assertIn('not for Modrinth upload', manifest['summary'])
                self.assertFalse(any(name.lower().endswith('.jar') for name in archive.namelist()))
        self.assertEqual(result, hashlib.sha256(self.output.read_bytes()).hexdigest())
        with patch.object(transformer, 'INPUT_SHA256', self.source_hash):
            with self.assertRaises(FileExistsError):
                transformer.transform(self.source, self.output)

    def test_rejects_unpinned_input(self):
        with patch.object(transformer, 'INPUT_SHA256', '0' * 64):
            with self.assertRaisesRegex(ValueError, 'pinned, reviewed client snapshot'):
                transformer.transform(self.source, self.output)
        self.assertFalse(self.output.exists())


if __name__ == '__main__':
    unittest.main()
