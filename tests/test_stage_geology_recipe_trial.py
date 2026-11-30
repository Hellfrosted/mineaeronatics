"""Keep the private alias trial narrow and collision-free."""
import io
import runpy
import unittest
from pathlib import Path
from zipfile import ZipFile

SCRIPT = Path(__file__).resolve().parents[1] / 'tools/stage-geology-recipe-trial.py'
recipe_aliases = runpy.run_path(str(SCRIPT))['recipe_aliases']


def jar_with(*names):
    buffer = io.BytesIO()
    with ZipFile(buffer, 'w') as jar:
        for name in names:
            jar.writestr(name, b'{"type":"minecraft:smelting"}\n')
    return ZipFile(buffer)


class RecipeAliasTest(unittest.TestCase):
    def test_only_aliases_eligible_recipe_paths_without_editing_payload(self):
        with jar_with(
            'data/create_geology/recipe/research/research_Sn.json',
            'data/create_geology/recipe/already_lowercase.json',
            'data/create_geology/tags/item/Sn.json',
            'data/other/recipe/Recipe.json',
            'data/create_geology/recipe/../../BAD.json',
        ) as jar:
            self.assertEqual(recipe_aliases(jar), {
                'data/create_geology/recipe/research/research_sn.json': b'{"type":"minecraft:smelting"}\n',
            })

    def test_collision_does_not_override_an_existing_recipe_or_alias(self):
        for other in ('sn.json', 'SN.json'):
            with self.subTest(other=other), jar_with(
                'data/create_geology/recipe/Sn.json',
                f'data/create_geology/recipe/{other}',
            ) as jar, self.assertRaisesRegex(ValueError, 'lowercase path collision'):
                recipe_aliases(jar)

    def test_non_object_recipe_is_rejected(self):
        buffer = io.BytesIO()
        with ZipFile(buffer, 'w') as jar:
            jar.writestr('data/create_geology/recipe/Sn.json', b'[]')
        with ZipFile(buffer) as jar, self.assertRaisesRegex(ValueError, 'expected recipe object'):
            recipe_aliases(jar)
