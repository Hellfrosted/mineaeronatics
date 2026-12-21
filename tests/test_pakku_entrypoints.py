import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PakkuEntrypointsTest(unittest.TestCase):
    def test_unverified_jar_leaves_no_candidate_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            jar = root / 'pakku.jar'
            jar.write_bytes(b'unverified')
            output = root / 'pair'
            result = subprocess.run(
                ['bash', ROOT / 'tools/build-pakku.sh', root, jar, output],
                capture_output=True, text=True, check=False, env={**os.environ, 'LC_ALL': 'C'},
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f'{jar}: FAILED', result.stdout)
            self.assertEqual(list(root.iterdir()), [jar])

    def test_build_pakku_rejects_unknown_mode_flag(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            jar = root / 'pakku.jar'
            jar.write_bytes(b'unverified')
            result = subprocess.run(
                ['bash', ROOT / 'tools/build-pakku.sh', root, jar, root / 'pair', '--bogus'],
                capture_output=True, text=True, check=False, env={**os.environ, 'LC_ALL': 'C'},
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('usage: build-pakku.sh', result.stderr)
            self.assertEqual(list(root.iterdir()), [jar])

    def inventory(self, side, url='https://cdn.modrinth.com/data/p/versions/v/shader.zip'):
        with tempfile.TemporaryDirectory() as temp:
            fixture = Path(temp)
            for name, data in (
                ('pakku.json', {'projects': {'example': {'side': side}}}),
                ('pakku-lock.json', {'projects': [{
                    'slug': {'modrinth': 'example'}, 'side': 'BOTH', 'type': 'SHADER',
                    'files': [{
                        'type': 'modrinth', 'file_name': 'shader.zip', 'parent_id': 'p', 'id': 'v',
                        'url': url,
                    }],
                }]}),
                ('export-pins.json', {'external_refs': [{'path': 'mods/external.jar'}], 'embedded': {}}),
            ):
                (fixture / name).write_text(json.dumps(data))
            return subprocess.run(
                [sys.executable, ROOT / 'tools/audit-pakku.py', '--inventory', '--source', fixture],
                capture_output=True, text=True, check=False,
            )

    def test_offline_inventory_lists_pins_and_external_refs(self):
        result = self.inventory('CLIENT')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertCountEqual(json.loads(result.stdout), [
            dict(filename='shader.zip', name='example', project='p', pinned='v', loader='iris'),
            dict(filename='mods/external.jar', name='mods/external.jar', status='not-modrinth'),
        ])

    def test_offline_inventory_rejects_invalid_configured_side(self):
        result = self.inventory('INVALID')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('invalid configured sides for: example', result.stderr)

    def test_offline_inventory_rejects_percent_encoded_modrinth_url(self):
        result = self.inventory(
            'BOTH', 'https://cdn.modrinth.com/data/p/versions/v/more%2B1.21.1.jar',
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('invalid percent-encoded Modrinth URL for example', result.stderr)
