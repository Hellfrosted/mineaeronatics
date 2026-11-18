"""Tests use synthetic mod data; no third-party resources are embedded."""
import hashlib
import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('compat_generate', ROOT / 'tools/compat-generate.py')
if spec is None or spec.loader is None:
    raise ImportError('cannot load compat-generate module')
compat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compat)


def build_ore_jar(path):
    with zipfile.ZipFile(path, 'w') as z:
        for name in compat.ORE_NAMES:
            z.writestr(f'{compat.ORE_PREFIX}{name}_ore.json', json.dumps({
                'type': 'create:crushing', 'ingredients': [{'item': f'test:{name}'}],
                'processingTime': 350, 'results': [{'item': 'test:out', 'chance': 0.5, 'count': 2}]}))


def build_connected_jar(path):
    with zipfile.ZipFile(path, 'w') as z:
        for n in range(16):
            # Use alphabetic suffixes, matching real table names.
            basename = f'dye_depot_{chr(97+n)}_fan_dyeing_catalyst'
            z.writestr(f'{compat.LOOT_PREFIX}{basename}.json', json.dumps({
                'type': 'minecraft:block', 'pools': [{'entries': [{'type': 'minecraft:item', 'name': f'create_connected:{basename}'}]}]}))


class CompatTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        ore = self.root / 'ore.jar'
        connected = self.root / 'connected.jar'
        build_ore_jar(ore)
        build_connected_jar(connected)
        fake = {key: (path.name, hashlib.sha512(path.read_bytes()).hexdigest()) for key, path in [('ores', ore), ('connected', connected)]}
        self.patcher = patch.object(compat, 'SOURCES', fake)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.output = self.root / 'compat.zip'

    def test_crushing_recipe_is_ported_to_the_current_schema(self):
        self.assertEqual(compat.generate(self.root, self.output), 24)
        with zipfile.ZipFile(self.output) as z:
            recipe = json.loads(z.read(f'{compat.ORE_PREFIX}iron_ore.json'))
            loot = json.loads(z.read(f'{compat.LOOT_PREFIX}dye_depot_a_fan_dyeing_catalyst.json'))
        self.assertEqual(recipe['ingredients'], [{'item': 'test:iron'}])
        self.assertEqual(recipe['results'], [{'id': 'test:out', 'chance': 0.5, 'count': 2}])
        self.assertEqual(recipe['processing_time'], 350)
        self.assertNotIn('processingTime', recipe)
        self.assertEqual(loot['neoforge:conditions'][0]['item'], 'create_connected:dye_depot_a_fan_dyeing_catalyst')

    def test_same_inputs_produce_a_byte_identical_pack(self):
        second = self.root / 'compat-again.zip'
        self.assertEqual(compat.generate(self.root, self.output), 24)
        self.assertEqual(compat.generate(self.root, second), 24)
        self.assertEqual(self.output.read_bytes(), second.read_bytes())
        # Fixed member timestamps are what make that true; a clock-derived stamp would
        # still match here and only diverge between two real runs.
        with zipfile.ZipFile(self.output) as z:
            self.assertEqual({info.date_time for info in z.infolist()}, {(1980, 1, 1, 0, 0, 0)})

    def test_refuses_to_overwrite_an_existing_output(self):
        self.output.write_text('keep')
        with self.assertRaises(FileExistsError):
            compat.generate(self.root, self.output)
        self.assertEqual(self.output.read_text(), 'keep')

    def test_rejects_a_jar_that_does_not_match_the_pinned_hash(self):
        (self.root / 'ore.jar').write_bytes(b'bad')
        with self.assertRaisesRegex(ValueError, 'unexpected jar hash'):
            compat.generate(self.root, self.output)
        self.assertFalse(self.output.exists())

    def test_rejects_unexpected_input(self):
        with self.assertRaises(ValueError):
            compat.transform_recipe(json.dumps({'type': 'create:crushing', 'processingTime': 1, 'results': [{'id': 'test:out'}]}))
        with self.assertRaises(ValueError):
            compat.transform_loot('anything.json', json.dumps({'type': 'minecraft:block', 'pools': []}))


if __name__ == '__main__':
    unittest.main()
