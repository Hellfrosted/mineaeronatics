"""Tests for the offline index checks, including the delivery-collision guards."""
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / 'tools' / 'check-pack.py'


def sha256(data):
    return hashlib.sha256(data).hexdigest()


class CheckPackTest(unittest.TestCase):
    """Runs the real script against a throwaway tree, keyed by an injected ROOT."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pack = self.root / 'pack'
        (self.pack / 'mods').mkdir(parents=True)
        self.entries = []
        self.script = self.root / 'check.py'
        self.script.write_text(
            CHECK.read_text().replace(
                'ROOT = Path(__file__).resolve().parents[1] / "pack"',
                f'ROOT = Path({str(self.pack)!r})'))

    def write_mod(self, name, filename):
        data = (f'name = "{name}"\nfilename = "{filename}"\nside = "both"\n'
                f'[download]\nurl = "https://cdn.modrinth.com/data/x/y.jar"\n'
                f'hash-format = "sha512"\nhash = "{"a" * 128}"\n').encode()
        path = self.pack / 'mods' / f'{name}.pw.toml'
        path.write_bytes(data)
        self.entries.append((f'mods/{name}.pw.toml', sha256(data)))
        return path

    def write_override(self, side, relative, data):
        target = self.root / 'side-overrides' / side / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return target

    def index_hash(self):
        return sha256((self.pack / 'index.toml').read_bytes())

    def refresh(self):
        entries = '\n'.join(
            f'[[files]]\nfile = "{name}"\nhash = "{h}"' + ('\nmetafile = true' if name.endswith('.pw.toml') else '')
            for name, h in self.entries)
        index = ('hash-format = "sha256"\n' + entries + '\n').encode()
        (self.pack / 'index.toml').write_bytes(index)
        (self.pack / 'pack.toml').write_text(
            'name = "Fixture"\npack-format = "packwiz:1.1.0"\n'
            f'[index]\nfile = "index.toml"\nhash-format = "sha256"\nhash = "{sha256(index)}"\n'
            '[versions]\nminecraft = "1.21.1"\nneoforge = "21.1.266"\n')

    def run_check(self):
        return subprocess.run([sys.executable, str(self.script)], capture_output=True, text=True, check=False)

    def test_clean_tree_passes(self):
        self.write_mod('iris', 'iris.jar')
        self.refresh()
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_stale_index_hash_fails(self):
        self.write_mod('iris', 'iris.jar')
        self.refresh()
        pack = self.pack / 'pack.toml'
        pack.write_text(pack.read_text().replace(self.index_hash(), '0' * 64))
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('index.toml: sha256 mismatch', result.stderr)

    def test_unindexed_metadata_fails(self):
        self.write_mod('iris', 'iris.jar')
        self.refresh()
        (self.pack / 'mods' / 'orphan.pw.toml').write_text('name = "orphan"\nfilename = "orphan.jar"\nside = "both"\n'
                                                          '[download]\nhash-format = "sha512"\nhash = "' + 'a' * 128 + '"\n')
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('metadata is not indexed', result.stderr)

    def test_missing_side_fails(self):
        path = self.write_mod('iris', 'iris.jar')
        path.write_text(path.read_text().replace('side = "both"\n', ''))
        self.entries[-1] = (self.entries[-1][0], sha256(path.read_bytes()))
        self.refresh()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('specify client, server, or both side', result.stderr)

    def test_missing_artifact_hash_fails(self):
        path = self.write_mod('iris', 'iris.jar')
        path.write_text(path.read_text().replace('hash-format = "sha512"\nhash = "' + 'a' * 128 + '"\n', ''))
        self.entries[-1] = (self.entries[-1][0], sha256(path.read_bytes()))
        self.refresh()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('missing artifact hash', result.stderr)

    def test_real_jei_reference_fails(self):
        path = self.write_mod('jei', 'jei.jar')
        path.write_text(path.read_text() + '\n[update.modrinth]\nmod-id = "u6dRKJwZ"\n')
        self.entries[-1] = (self.entries[-1][0], sha256(path.read_bytes()))
        self.refresh()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('actual JEI is excluded', result.stderr)

    def test_override_duplicating_a_reference_fails(self):
        self.write_mod('iris', 'iris.jar')
        self.refresh()
        self.write_override('client', 'shaderpacks/iris.jar', b'copy')
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('override duplicates referenced artifact', result.stderr)

    def test_binary_override_requires_review(self):
        # A project's bytes delivered through an override folder, where no project
        # metadata ties the file to a license.
        self.write_mod('iris', 'iris.jar')
        self.refresh()
        self.write_override('client', 'resourcepacks/ambiental.zip', b'copy')
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('binary override', result.stderr)

    def test_duplicate_reference_basenames_fail(self):
        self.write_mod('iris', 'iris.jar')
        self.write_mod('iris-copy', 'iris.jar')
        self.refresh()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('duplicate reference basename', result.stderr)

    def test_unrelated_text_override_is_allowed(self):
        self.write_mod('iris', 'iris.jar')
        self.refresh()
        self.write_override('server', 'config/server.toml', b'ok\n')
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
