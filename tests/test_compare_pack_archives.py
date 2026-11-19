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

    def make_pair(self, folder, *, changed=False):
        for side in ('client', 'server'):
            payload = b'client-override' if side == 'client' else b'server-override'
            if changed and side == 'client':
                payload = b'changed-client-override'
            refs = []
            if side == 'client':
                refs = [
                    {'path': 'mods/shared.jar', 'hashes': {'sha512': 'a' * 128}, 'fileSize': 10,
                     'downloads': ['https://example.test/shared.jar'],
                     'env': {'client': 'required', 'server': 'unsupported'}},
                    {'path': 'mods/client.jar', 'hashes': {'sha512': 'b' * 128}, 'fileSize': 20,
                     'downloads': ['https://example.test/client.jar'],
                     'env': {'client': 'required', 'server': 'unsupported'}},
                    {'path': 'mods/toomanyrecipeviewers.jar', 'hashes': {'sha512': 'e' * 128}, 'fileSize': 40,
                     'downloads': ['https://example.test/tmrv.jar'],
                     'env': {'client': 'required', 'server': 'unsupported'}},
                    {'path': 'mods/generatoraccelerator2.jar', 'hashes': {'sha512': 'f' * 128}, 'fileSize': 50,
                     'downloads': ['https://example.test/ga2.jar'],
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
                    {'path': 'mods/generatoraccelerator2.jar', 'hashes': {'sha512': 'f' * 128}, 'fileSize': 50,
                     'downloads': ['https://example.test/ga2.jar'],
                     'env': {'client': 'unsupported', 'server': 'required'}},
                ]
            if changed and side == 'server':
                refs[0]['hashes']['sha512'] = 'd' * 128
            index = {'formatVersion': 1, 'game': 'minecraft', 'dependencies': {'minecraft': '1.21.1', 'neoforge': '21.1.266'}, 'files': refs}
            with zipfile.ZipFile(folder / f'{side}.mrpack', 'w') as archive:
                archive.writestr('modrinth.index.json', json.dumps(index))
                archive.writestr('overrides/config/shared.toml', b'shared')
                archive.writestr('overrides/config/side.toml', payload)
                if side == 'client':
                    archive.writestr('overrides/mods/alternate_current-patched.jar', b'alternate-current')

    def test_identical_archives_match_refs_sides_hashes_and_overrides(self):
        self.make_pair(self.reference)
        self.make_pair(self.candidate)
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

    def test_frozen_w5_archives_compare_equal_to_themselves(self):
        frozen = Path('/home/debian/.t3/projects/mineaeronatics/run/w5-20261117/build')
        if not (frozen / 'client.mrpack').is_file():
            self.skipTest('frozen W5 archives are unavailable')
        self.assertEqual([], COMPARATOR.compare(frozen, frozen))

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


if __name__ == '__main__':
    unittest.main()
