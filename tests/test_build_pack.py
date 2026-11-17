"""Offline integration tests for the side-aware pack builder."""
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'tools' / 'build-pack.py'
spec = importlib.util.spec_from_file_location('build_pack', BUILD)
build_pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_pack)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def fixture_pack(root):
    root.mkdir()
    files = {
        'mods/common.pw.toml': ('common', 'both'),
        'mods/client.pw.toml': ('client', 'client'),
        'mods/server.pw.toml': ('server', 'server'),
        'shaderpacks/visual.pw.toml': ('visual', 'client'),
    }
    entries = []
    for path, (name, side) in files.items():
        extension = 'zip' if path.startswith('shaderpacks/') else 'jar'
        data = (f'name = "{name}"\nfilename = "{name}.{extension}"\nside = "{side}"\n'
                f'[download]\nurl = "https://cdn.modrinth.com/data/example/{name}.{extension}"\n'
                f'hash-format = "sha512"\nhash = "{"a" * 128}"\n').encode()
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        entries.append(f'[[files]]\nfile = "{path}"\nhash = "{sha256(data)}"\nmetafile = true\n')
    shared = b'shared = true\n'
    (root / 'config').mkdir()
    (root / 'config' / 'shared.toml').write_bytes(shared)
    entries.append(f'[[files]]\nfile = "config/shared.toml"\nhash = "{sha256(shared)}"\n')
    index = ('hash-format = "sha256"\n' + '\n'.join(entries)).encode()
    (root / 'index.toml').write_bytes(index)
    (root / 'pack.toml').write_text(
        'name = "Fixture"\nauthor = "Test"\nversion = "1"\npack-format = "packwiz:1.1.0"\n'
        f'[index]\nfile = "index.toml"\nhash-format = "sha256"\nhash = "{sha256(index)}"\n'
        '[versions]\nminecraft = "1.21.1"\nneoforge = "21.1.266"\n')


def fake_packwiz(path, bundled=False):
    # Exported hashes are structurally realistic, with no network access.
    path.write_text('''#!/usr/bin/env python3
import json, pathlib, sys, zipfile
if sys.argv[1:] == ['refresh']:
    sys.exit(0)
assert sys.argv[1:3] == ['modrinth', 'export'] and sys.argv[3] == '-o'
assert pathlib.Path(sys.argv[4]).is_absolute()
files = []
for name, client, server in [('common', 'required', 'required'), ('client', 'required', 'unsupported'), ('server', 'unsupported', 'required')]:
    files.append({'path': f'mods/{name}.jar', 'hashes': {'sha1': 'a'*40, 'sha512': 'a'*128}, 'downloads': [f'https://cdn.modrinth.com/data/example/{name}.jar'], 'fileSize': 1, 'env': {'client': client, 'server': server}})
files.append({'path': 'shaderpacks/visual.zip', 'hashes': {'sha1': 'a'*40, 'sha512': 'a'*128}, 'downloads': ['https://cdn.modrinth.com/data/example/visual.zip'], 'fileSize': 1, 'env': {'client': 'required', 'server': 'unsupported'}})
index = {'formatVersion': 1, 'game': 'minecraft', 'versionId': '1', 'name': 'Fixture', 'dependencies': {'minecraft': '1.21.1', 'neoforge': '21.1.266'}, 'files': files}
with zipfile.ZipFile(sys.argv[4], 'w') as z:
    z.writestr('modrinth.index.json', json.dumps(index))
    z.writestr('overrides/config/shared.toml', pathlib.Path('config/shared.toml').read_bytes())
''' + ("    z.writestr('overrides/mods/bundled.jar', b'jar')\n" if bundled else ''))
    path.chmod(0o755)


class BuildPackTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pack = self.root / 'pack'
        fixture_pack(self.pack)
        self.overrides = self.root / 'overrides'
        (self.overrides / 'client' / 'config').mkdir(parents=True)
        (self.overrides / 'server' / 'config').mkdir(parents=True)
        (self.overrides / 'client' / 'config' / 'client.toml').write_text('client = true\n')
        (self.overrides / 'server' / 'config' / 'server.toml').write_text('server = true\n')
        self.packwiz = self.root / 'packwiz'
        fake_packwiz(self.packwiz)
        self.output = self.root / 'dist'
        self.notices = self.root / 'notices'
        self.notices.mkdir()
        for name in ('OVERRIDE-NOTICES.md', 'Create-Connected-AGPL-3.0.txt', 'SparseStructures-MIT.txt', 'ServerCore-MIT.txt', 'GPL-3.0.txt'):
            (self.notices / name).write_text(name)
        self.project_license = self.root / 'LICENSE'
        self.project_license.write_text('project license')

    def run_build(self, output=None):
        return subprocess.run([sys.executable, str(BUILD), '--pack', str(self.pack),
            '--overrides', str(self.overrides), '--output', str(output or self.output),
            '--notices', str(self.notices), '--project-license', str(self.project_license),
            '--packwiz', str(self.packwiz)], capture_output=True, text=True)

    def test_side_selection_and_reproducibility(self):
        result = self.run_build()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for side, included, excluded in [('client', 'client', 'server'), ('server', 'server', 'client')]:
            with zipfile.ZipFile(self.output / f'{side}.mrpack') as archive:
                index = json.loads(archive.read('modrinth.index.json'))
                paths = {entry['path'] for entry in index['files']}
                self.assertIn('mods/common.jar', paths)
                self.assertIn(f'mods/{included}.jar', paths)
                self.assertNotIn(f'mods/{excluded}.jar', paths)
                self.assertEqual('shaderpacks/visual.zip' in paths, side == 'client')
                names = set(archive.namelist())
                self.assertIn('overrides/config/shared.toml', names)
                self.assertIn('overrides/mineaeronatics-licenses/OVERRIDE-NOTICES.md', names)
                self.assertIn('overrides/mineaeronatics-licenses/SparseStructures-MIT.txt', names)
                self.assertIn('overrides/mineaeronatics-licenses/ServerCore-MIT.txt', names)
                self.assertIn(f'overrides/config/{included}.toml', names)
                self.assertNotIn(f'overrides/config/{excluded}.toml', names)
        other = self.root / 'dist-again'
        result = self.run_build(other)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for side in ('client', 'server'):
            self.assertEqual((self.output / f'{side}.mrpack').read_bytes(), (other / f'{side}.mrpack').read_bytes())

    def test_rejects_override_collision(self):
        (self.overrides / 'client' / 'config' / 'shared.toml').write_text('collision\n')
        self.assertNotEqual(self.run_build().returncode, 0)

    def test_rejects_missing_indexed_file(self):
        (self.pack / 'config' / 'shared.toml').unlink()
        self.assertNotEqual(self.run_build().returncode, 0)

    def test_rejects_bundled_jar(self):
        fake_packwiz(self.packwiz, bundled=True)
        self.assertNotEqual(self.run_build().returncode, 0)

    def test_fork_reference_is_client_only_and_unbundled(self):
        data = (f'name = "TMRV Updated"\nfilename = "toomanyrecipeviewers-0.9.4-mc.21.1.jar"\nside = "client"\n'
                f'[download]\nurl = "{build_pack.FORK_URL}"\nhash-format = "sha512"\nhash = "{build_pack.FORK_SHA512}"\n').encode()
        (self.pack / 'mods' / 'fork.pw.toml').write_bytes(data)
        index_path = self.pack / 'index.toml'
        old = index_path.read_bytes()
        new = old + f'\n[[files]]\nfile = "mods/fork.pw.toml"\nhash = "{sha256(data)}"\nmetafile = true\n'.encode()
        index_path.write_bytes(new)
        pack_path = self.pack / 'pack.toml'
        pack_path.write_text(pack_path.read_text().replace(sha256(old), sha256(new)))
        args = type('Args', (), {'pack': self.pack, 'overrides': self.overrides, 'output': self.output,
                                 'notices': self.notices, 'project_license': self.project_license,
                                 'packwiz': str(self.packwiz)})()
        ref = {'path': 'mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar',
               'hashes': {'sha1': 'b' * 40, 'sha512': build_pack.FORK_SHA512},
               'downloads': [build_pack.FORK_URL], 'fileSize': build_pack.FORK_SIZE}
        with mock.patch.object(build_pack, 'fork_reference', return_value=ref):
            build_pack.build(args)
        for side in ('client', 'server'):
            with zipfile.ZipFile(self.output / f'{side}.mrpack') as archive:
                entries = json.loads(archive.read('modrinth.index.json'))['files']
                found = [item for item in entries if item['path'] == ref['path']]
                self.assertEqual(len(found), int(side == 'client'))
                if found:
                    self.assertEqual(found[0]['downloads'], [build_pack.FORK_URL])
                    self.assertEqual(found[0]['hashes']['sha512'], build_pack.FORK_SHA512)
                self.assertFalse(any(name.endswith('.jar') for name in archive.namelist()))

    def test_fork_download_checks_size_hash_and_redirect(self):
        data = b'pinned test data'
        opener = mock.Mock()
        opener.open.side_effect = lambda *args, **kwargs: io.BytesIO(data)
        with mock.patch.object(build_pack, 'build_opener', return_value=opener), \
             mock.patch.object(build_pack, 'FORK_SIZE', len(data)), \
             mock.patch.object(build_pack, 'FORK_SHA512', hashlib.sha512(data).hexdigest()):
            ref = build_pack.fork_reference('mods/fork.jar')
            self.assertEqual(ref['hashes']['sha1'], hashlib.sha1(data).hexdigest())
        with mock.patch.object(build_pack, 'build_opener', return_value=opener), \
             mock.patch.object(build_pack, 'FORK_SIZE', len(data)), \
             mock.patch.object(build_pack, 'FORK_SHA512', '0' * 128):
            with self.assertRaisesRegex(ValueError, 'SHA-512 mismatch'):
                build_pack.fork_reference('mods/fork.jar')
        redirects = build_pack.ForkRedirects()
        for url in ('http://edge.forgecdn.net/file',
                    'https://example.com/file',
                    'https://edge.forgecdn.net:8443/file',
                    'https://user@edge.forgecdn.net/file'):
            with self.subTest(url=url), self.assertRaisesRegex(ValueError, 'unexpected fork download redirect'):
                redirects.redirect_request(None, None, 302, '', {}, url)


if __name__ == '__main__':
    unittest.main()
