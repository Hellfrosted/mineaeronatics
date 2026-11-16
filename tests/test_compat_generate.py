"""Tests use synthetic mod data; no third-party resources are embedded."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('compat_generate', ROOT / 'tools/compat-generate.py')
compat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compat)


class CompatTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        ore = self.root / 'ore.jar'
        connected = self.root / 'connected.jar'
        with zipfile.ZipFile(ore, 'w') as z:
            for name in compat.ORE_NAMES:
                z.writestr(f'{compat.ORE_PREFIX}{name}_ore.json', json.dumps({
                    'type': 'create:crushing', 'ingredients': [{'item': f'test:{name}'}],
                    'processingTime': 350, 'results': [{'item': 'test:out', 'chance': 0.5, 'count': 2}]}))
        with zipfile.ZipFile(connected, 'w') as z:
            for n in range(16):
                # Use alphabetic suffixes, matching real table names.
                basename = f'dye_depot_{chr(97+n)}_fan_dyeing_catalyst'
                z.writestr(f'{compat.LOOT_PREFIX}{basename}.json', json.dumps({
                    'type': 'minecraft:block', 'pools': [{'entries': [{'type': 'minecraft:item', 'name': f'create_connected:{basename}'}]}]}))
        fake = {key: (path.name, hashlib.sha512(path.read_bytes()).hexdigest()) for key, path in [('ores', ore), ('connected', connected)]}
        self.patcher = patch.object(compat, 'SOURCES', fake)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def test_preserves_values_and_deterministic(self):
        first, second = self.root / 'first.zip', self.root / 'second.zip'
        self.assertEqual(compat.generate(self.root, first), 24)
        compat.generate(self.root, second)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with zipfile.ZipFile(first) as z:
            recipe = json.loads(z.read(f'{compat.ORE_PREFIX}iron_ore.json'))
            self.assertEqual(recipe['ingredients'], [{'item': 'test:iron'}])
            self.assertEqual(recipe['results'], [{'id': 'test:out', 'chance': 0.5, 'count': 2}])
            self.assertEqual(recipe['processing_time'], 350)
            loot = json.loads(z.read(f'{compat.LOOT_PREFIX}dye_depot_a_fan_dyeing_catalyst.json'))
            self.assertEqual(loot['neoforge:conditions'][0]['item'], 'create_connected:dye_depot_a_fan_dyeing_catalyst')

    def test_bad_hash_and_existing_output_are_rejected(self):
        out = self.root / 'out.zip'
        out.write_text('keep')
        with self.assertRaises(FileExistsError):
            compat.generate(self.root, out)
        self.assertEqual(out.read_text(), 'keep')
        (self.root / 'ore.jar').write_bytes(b'bad')
        with self.assertRaisesRegex(ValueError, 'unexpected jar hash'):
            compat.generate(self.root, self.root / 'new.zip')
        self.assertFalse((self.root / 'new.zip').exists())

    def test_rejects_unexpected_input(self):
        with self.assertRaises(ValueError):
            compat.transform_recipe(json.dumps({'type': 'create:crushing', 'processingTime': 1, 'results': [{'id': 'test:out'}]}))
        with self.assertRaises(ValueError):
            compat.transform_loot('anything.json', json.dumps({'type': 'minecraft:block', 'pools': []}))


if __name__ == '__main__':
    unittest.main()
