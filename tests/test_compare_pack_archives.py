import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / 'tools' / 'compare-pack-archives.py'
SPEC = importlib.util.spec_from_file_location('compare_pack_archives', MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f'cannot load comparator module: {MODULE_PATH}')
COMPARATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COMPARATOR)


class ArchiveComparatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.reference, self.candidate = self.root / 'ref', self.root / 'candidate'
        self.reference.mkdir()
        self.candidate.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def make_pair(self, folder, *, changed=False, compression=zipfile.ZIP_STORED):
        for side in ('client', 'server'):
            payload = b'client-override' if side == 'client' else b'server-override'
            if changed and side == 'client':
                payload = b'changed-client-override'
            if side == 'client':
                refs = [
                    {'path': 'mods/shared.jar', 'hashes': {'sha512': 'a' * 128}, 'fileSize': 10,
                     'downloads': ['https://example.test/shared.jar'],
                     'env': {'client': 'required', 'server': 'unsupported'}},
                    {'path': 'mods/client.jar', 'hashes': {'sha512': 'b' * 128}, 'fileSize': 20,
                     'downloads': ['https://example.test/client.jar'],
                     'env': {'client': 'required', 'server': 'unsupported'}},
                ]
            else:
                refs = [
                    {'path': 'mods/shared.jar', 'hashes': {'sha512': 'a' * 128}, 'fileSize': 10,
                     'downloads': ['https://example.test/shared.jar'],
                     'env': {'client': 'unsupported', 'server': 'required'}},
                    {'path': 'mods/server.jar', 'hashes': {'sha512': 'c' * 128}, 'fileSize': 30,
                     'downloads': ['https://example.test/server.jar'],
                     'env': {'client': 'unsupported', 'server': 'required'}},
                ]
            if changed and side == 'server':
                refs[0]['hashes']['sha512'] = 'd' * 128
            index = {'formatVersion': 1, 'game': 'minecraft', 'dependencies': {'minecraft': '1.21.1', 'neoforge': '21.1.266'}, 'files': refs}
            with zipfile.ZipFile(folder / f'{side}.mrpack', 'w', compression=compression) as archive:
                archive.writestr('modrinth.index.json', json.dumps(index))
                archive.writestr('overrides/config/shared.toml', b'shared')
                archive.writestr('overrides/config/side.toml', payload)

    def test_equivalent_archives_match_regardless_of_compression(self):
        self.make_pair(self.reference)
        self.make_pair(self.candidate, compression=zipfile.ZIP_DEFLATED)
        self.assertEqual([], COMPARATOR.compare(self.reference, self.candidate))

    def test_reports_ref_hash_and_side_override_byte_differences(self):
        self.make_pair(self.reference)
        self.make_pair(self.candidate, changed=True)
        differences = COMPARATOR.compare(self.reference, self.candidate)
        self.assertTrue(any('server ref sha512 mods/shared.jar' in item for item in differences))
        self.assertTrue(any('client override SHA-512 config/side.toml' in item for item in differences))

    def test_selected_paths_filter_reference_only(self):
        self.make_pair(self.reference)
        self.make_pair(self.candidate)
        differences = COMPARATOR.compare(self.reference, self.candidate, ['mods/shared.jar'])
        self.assertIn('client ref EXTRA mods/client.jar', differences)
        self.assertIn('server ref EXTRA mods/server.jar', differences)
        self.assertNotIn('client ref EXTRA mods/shared.jar', differences)
        self.assertFalse(any('MISSING' in item for item in differences))
        # Overrides are not path-filtered: identical archives must pass clean.
        self.assertFalse(any('override EXTRA' in item for item in differences))

    def test_duplicate_case_insensitive_reference_path_is_rejected(self):
        self.make_pair(self.reference)
        archive_path = self.reference / 'client.mrpack'
        with zipfile.ZipFile(archive_path) as archive:
            entries = {name: archive.read(name) for name in archive.namelist()}
        index = json.loads(entries['modrinth.index.json'])
        index['files'].append(dict(index['files'][0], path='MODS/SHARED.JAR'))
        entries['modrinth.index.json'] = json.dumps(index).encode()
        with zipfile.ZipFile(archive_path, 'w') as archive:
            for name, payload in entries.items():
                archive.writestr(name, payload)
        with self.assertRaisesRegex(ValueError, 'duplicate reference path'):
            COMPARATOR.load_archive(archive_path)

    def test_rejects_unexpected_archive_member(self):
        self.make_pair(self.reference)
        archive_path = self.reference / 'client.mrpack'
        with zipfile.ZipFile(archive_path, 'a') as archive:
            archive.writestr('stray.txt', b'extra')
        with self.assertRaisesRegex(ValueError, 'unexpected archive entry'):
            COMPARATOR.load_archive(archive_path)

    def test_rejects_malformed_index_with_value_error(self):
        self.make_pair(self.reference)
        archive_path = self.reference / 'client.mrpack'
        with zipfile.ZipFile(archive_path) as archive:
            entries = {name: archive.read(name) for name in archive.namelist()}
        for index in ([], {'files': 'not-a-list'}, {'files': [{}]},
                      {'files': [{'path': 'x', 'hashes': []}]}):
            with self.subTest(index=index):
                entries['modrinth.index.json'] = json.dumps(index).encode()
                with zipfile.ZipFile(archive_path, 'w') as archive:
                    for name, payload in entries.items():
                        archive.writestr(name, payload)
                with self.assertRaises(ValueError):
                    COMPARATOR.load_archive(archive_path)


if __name__ == '__main__':
    unittest.main()
