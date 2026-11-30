import json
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
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('FAILED', result.stdout)
            self.assertEqual(list(root.iterdir()), [jar])

    def test_offline_inventory_uses_reviewed_lock_and_exception_policy(self):
        result = subprocess.run(
            [sys.executable, ROOT / 'tools/audit-pakku.py', '--inventory'],
            capture_output=True, text=True, check=True,
        )
        rows = json.loads(result.stdout)
        by_name = {row['name']: row for row in rows}
        self.assertTrue(by_name['create']['pinned'])
        self.assertEqual(by_name['create']['loader'], 'neoforge')
        self.assertEqual(by_name['complementary-reimagined']['loader'], 'iris')
        exceptions = [row['filename'] for row in rows if row.get('status') == 'not-modrinth']
        self.assertTrue(any('alternate_current' in path for path in exceptions))
        self.assertTrue(any('toomanyrecipeviewers' in path for path in exceptions))

    def test_offline_inventory_rejects_invalid_configured_side(self):
        source = ROOT / 'research/w10-pakku-slice/full-source'
        with tempfile.TemporaryDirectory() as temp:
            fixture = Path(temp)
            for name in ('pakku-lock.json', 'export-pins.json'):
                (fixture / name).write_bytes((source / name).read_bytes())
            manifest = json.loads((source / 'pakku.json').read_text())
            manifest['projects']['aeroengine']['side'] = 'INVALID'
            (fixture / 'pakku.json').write_text(json.dumps(manifest))
            result = subprocess.run(
                [sys.executable, ROOT / 'tools/audit-pakku.py', '--inventory', '--source', fixture],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('invalid configured sides for: aeroengine', result.stderr)
