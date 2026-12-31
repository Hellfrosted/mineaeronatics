"""Static checks for the tracked Dye Depot colour-variant resource pack."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / 'side-overrides/client/config/openloader/packs/minea-dye-depot-assets'
COLORS = (
    'maroon', 'rose', 'coral', 'indigo', 'navy', 'slate', 'olive', 'amber',
    'beige', 'teal', 'mint', 'aqua', 'verdant', 'forest', 'ginger', 'tan',
)
TFMG_FAMILIES = (
    'concrete', 'concrete_slab', 'concrete_stairs', 'concrete_wall',
    'rebar_concrete', 'rebar_concrete_slab', 'rebar_concrete_stairs',
    'rebar_concrete_wall', 'liquid_concrete',
)
OTHER_FAMILIES = (
    ('bits_n_bobs', ('nixie_board', 'large_nixie_tube')),
    ('createdeco', ('shipping_container',)),
    ('create_high_seas', ('sail',)),
    ('joc', ('balloon',)),
)


class DyeDepotAssetsTest(unittest.TestCase):
    def test_pack_meta_and_blockstate_coverage(self):
        meta = json.loads((PACK / 'pack.mcmeta').read_text(encoding='utf-8'))
        self.assertEqual(meta['pack']['pack_format'], 34)
        states = {path.name for path in PACK.rglob('blockstates/*.json')}
        expected = {
            (f'liquid_{color}_concrete.json' if family == 'liquid_concrete'
             else f'{color}_{family}.json')
            for color in COLORS
            for family in TFMG_FAMILIES
        }
        for namespace, families in OTHER_FAMILIES:
            expected.update(
                f'{color}_{family}.json'
                for color in COLORS
                for family in families
            )
        self.assertEqual(len(states), 224)
        self.assertEqual(states, expected)

    def test_json_and_png_files_are_well_formed(self):
        pack_files = [path for path in PACK.rglob('*') if path.is_file()]
        self.assertGreaterEqual(len(pack_files), 1000)
        for path in pack_files:
            if path.suffix == '.json':
                json.loads(path.read_text(encoding='utf-8'))
            elif path.suffix == '.png':
                self.assertEqual(
                    path.read_bytes()[:8], b'\x89PNG\r\n\x1a\n', path.as_posix()
                )


if __name__ == '__main__':
    unittest.main()
