"""Tests for projecting a native Pakku export into the client/server pair."""
import hashlib
import json
import runpy
import tempfile
import unittest
import zipfile
from pathlib import Path

TOOL = runpy.run_path(
    str(Path(__file__).resolve().parents[1]
        / 'pakku/project-exports.py'))
EMBEDDED = b'embedded jar bytes'


def ref(path, client, server):
    return {'path': path, 'fileSize': 1,
            'hashes': {'sha512': 'a' * 128, 'sha1': 'b' * 40},
            'downloads': [f'https://example.test/{path}'],
            'env': {'client': client, 'server': server}}


class ProjectExportsTest(unittest.TestCase):
    def make_inputs(self, root, embedded=EMBEDDED):
        source = root / 'source'
        source.mkdir()
        external = dict(ref('mods/external.jar', 'required', 'unsupported'),
                        side='CLIENT')
        (source / 'export-pins.json').write_text(json.dumps({
            'external_refs': [external],
            'embedded': {'mods/embedded.jar': hashlib.sha512(embedded).hexdigest()},
        }))
        native = root / 'native.mrpack'
        index = {'files': [
            ref('mods/both.jar', 'required', 'required'),
            ref('mods/client-only.jar', 'required', 'unsupported'),
            ref('mods/server-only.jar', 'unsupported', 'required'),
        ]}
        with zipfile.ZipFile(native, 'w') as archive:
            archive.writestr('modrinth.index.json', json.dumps(index))
            archive.writestr('overrides/config/common.toml', b'common')
            archive.writestr('client-overrides/config/client.toml', b'client')
            archive.writestr('server-overrides/config/server.toml', b'server')
            archive.writestr('overrides/mods/embedded.jar', EMBEDDED)
        return source, native

    def read_pair(self, output):
        pair = {}
        for side in ('client', 'server'):
            with zipfile.ZipFile(output / f'{side}.mrpack') as archive:
                names = archive.namelist()
                index = json.loads(archive.read('modrinth.index.json'))
                pair[side] = ({f['path'] for f in index['files']}, set(names),
                              archive.read('overrides/mods/embedded.jar'))
        return pair

    def test_splits_refs_and_overrides_by_side(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, native = self.make_inputs(root)
            output = root / 'out'
            TOOL['project'](source, native, output)
            pair = self.read_pair(output)
            self.assertEqual(pair['client'][0],
                             {'mods/both.jar', 'mods/client-only.jar',
                              'mods/external.jar'})
            self.assertEqual(pair['server'][0],
                             {'mods/both.jar', 'mods/server-only.jar'})
            self.assertIn('overrides/config/common.toml', pair['client'][1])
            self.assertIn('overrides/config/client.toml', pair['client'][1])
            self.assertNotIn('overrides/config/client.toml', pair['server'][1])
            self.assertIn('overrides/config/server.toml', pair['server'][1])
            self.assertEqual(pair['client'][2], EMBEDDED)
            self.assertEqual(pair['server'][2], EMBEDDED)

    def test_modrinth_target_omits_split_pins_but_default_keeps_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, native = self.make_inputs(root)
            policy = json.loads((source / 'export-pins.json').read_text())
            policy['modrinth_split'] = ['mods/external.jar']
            (source / 'export-pins.json').write_text(json.dumps(policy))
            full = root / 'full'
            TOOL['project'](source, native, full)
            pair = self.read_pair(full)
            self.assertIn('mods/external.jar', pair['client'][0])
            target = root / 'target'
            TOOL['project'](source, native, target, modrinth_target=True)
            pair = self.read_pair(target)
            self.assertNotIn('mods/external.jar', pair['client'][0])
            self.assertNotIn('mods/external.jar', pair['server'][0])
            self.assertIn('mods/both.jar', pair['client'][0])
            self.assertIn('mods/both.jar', pair['server'][0])

    def test_rejects_malformed_modrinth_split(self):
        bad = (
            'mods/external.jar',
            ['mods/missing.jar'],
            ['mods/external.jar', 'mods/external.jar'],
            [1],
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, native = self.make_inputs(root)
            policy = json.loads((source / 'export-pins.json').read_text())
            for index, split in enumerate(bad):
                with self.subTest(split=split):
                    policy['modrinth_split'] = split
                    (source / 'export-pins.json').write_text(json.dumps(policy))
                    with self.assertRaisesRegex(ValueError, 'modrinth_split'):
                        TOOL['project'](source, native, root / f'out-{index}', modrinth_target=True)

    def test_embedded_hash_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, native = self.make_inputs(root, embedded=b'tampered')
            with self.assertRaisesRegex(ValueError, 'embedded JAR'):
                TOOL['project'](source, native, root / 'out')

    def test_rejects_malformed_native_indices(self):
        malformed = (
            [],
            {'files': 'not-a-list'},
            {'files': [{'path': 'mods/a.jar', 'env': {'client': 'required'}}]},
            {'files': [{'env': {'client': 'required', 'server': 'required'}}]},
            {'files': [{'path': 'mods/a.jar', 'env': {'client': 'optional', 'server': 'required'}}]},
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / 'source'
            source.mkdir()
            external = dict(ref('mods/external.jar', 'required', 'unsupported'), side='CLIENT')
            (source / 'export-pins.json').write_text(json.dumps({
                'external_refs': [external],
                'embedded': {},
            }))
            native = root / 'native.mrpack'
            for index in malformed:
                with self.subTest(index=index), zipfile.ZipFile(native, 'w') as archive:
                    archive.writestr('modrinth.index.json', json.dumps(index))
                with self.assertRaisesRegex(ValueError, 'Modrinth index|native ref|native env'):
                    TOOL['project'](source, native, root / f'out-{malformed.index(index)}')


if __name__ == '__main__':
    unittest.main()
