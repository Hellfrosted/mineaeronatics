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

from support import varying_clock_env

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

    def run_build(self, output=None, *extra, env=None):
        return subprocess.run([sys.executable, str(BUILD), '--pack', str(self.pack),
            '--overrides', str(self.overrides), '--output', str(output or self.output),
            '--notices', str(self.notices), '--project-license', str(self.project_license),
            '--packwiz', str(self.packwiz), *extra], capture_output=True, text=True, env=env)

    def add_metafile(self, name, data):
        """Write a .pw.toml and re-seal the index the way `packwiz add` does."""
        (self.pack / 'mods' / name).write_bytes(data)
        index_path = self.pack / 'index.toml'
        old = index_path.read_bytes()
        new = old + f'\n[[files]]\nfile = "mods/{name}"\nhash = "{sha256(data)}"\nmetafile = true\n'.encode()
        index_path.write_bytes(new)
        pack_path = self.pack / 'pack.toml'
        pack_path.write_text(pack_path.read_text().replace(sha256(old), sha256(new)))

    def test_side_selection(self):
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

    def test_build_is_reproducible(self):
        other = self.root / 'dist-again'
        env = varying_clock_env(self.root / 'clock')
        first = self.run_build(env=env)
        self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
        second = self.run_build(other, env=env)
        self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
        for side in ('client', 'server'):
            self.assertEqual((self.output / f'{side}.mrpack').read_bytes(), (other / f'{side}.mrpack').read_bytes())

    def test_rejects_override_collision(self):
        # The override lands on the same destination as an indexed shared file, so the
        # archive would otherwise contain one file twice with different bytes.
        (self.overrides / 'client' / 'config' / 'shared.toml').write_text('collision\n')
        result = self.run_build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('duplicate destination: config/shared.toml', result.stderr)

    def test_rejects_missing_indexed_file(self):
        (self.pack / 'config' / 'shared.toml').unlink()
        result = self.run_build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('No such file or directory', result.stderr)
        self.assertIn('config/shared.toml', result.stderr)

    def test_rejects_exported_jar_that_should_stay_a_reference(self):
        fake_packwiz(self.packwiz, bundled=True)
        result = self.run_build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('unexpected or missing export entries', result.stderr)

    def build_in_process(self):
        args = type('Args', (), {'pack': self.pack, 'overrides': self.overrides, 'output': self.output,
                                 'notices': self.notices, 'project_license': self.project_license,
                                 'packwiz': str(self.packwiz)})()
        build_pack.build(args)

    def test_fork_reference_is_client_only_and_unbundled(self):
        self.add_metafile('fork.pw.toml', (
            f'name = "TMRV Updated"\nfilename = "toomanyrecipeviewers-0.9.4-mc.21.1.jar"\nside = "client"\n'
            f'[download]\nurl = "{build_pack.FORK_URL}"\nhash-format = "sha512"\nhash = "{build_pack.FORK_SHA512}"\n').encode())
        ref = {'path': 'mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar',
               'hashes': {'sha1': 'b' * 40, 'sha512': build_pack.FORK_SHA512},
               'downloads': [build_pack.FORK_URL], 'fileSize': build_pack.FORK_SIZE}
        with mock.patch.object(build_pack, 'fork_reference', return_value=ref):
            self.build_in_process()
        for side in ('client', 'server'):
            with zipfile.ZipFile(self.output / f'{side}.mrpack') as archive:
                entries = json.loads(archive.read('modrinth.index.json'))['files']
                found = [item for item in entries if item['path'] == ref['path']]
                self.assertEqual(len(found), int(side == 'client'))
                if found:
                    self.assertEqual(found[0]['env'], {'client': 'required', 'server': 'unsupported'})
                self.assertFalse(any(name.endswith('.jar') for name in archive.namelist()))

    def test_fork_reference_hashes_the_publisher_bytes(self):
        data = b'pinned test data'
        opener = mock.Mock()
        opener.open.side_effect = lambda *args, **kwargs: io.BytesIO(data)
        with mock.patch.object(build_pack, 'build_opener', return_value=opener), \
             mock.patch.object(build_pack, 'FORK_SIZE', len(data)), \
             mock.patch.object(build_pack, 'FORK_SHA512', hashlib.sha512(data).hexdigest()):
            ref = build_pack.fork_reference('mods/fork.jar')
        self.assertEqual(ref['hashes']['sha1'], hashlib.sha1(data).hexdigest())
        self.assertEqual(ref['fileSize'], len(data))

    def test_fork_reference_rejects_unpinned_bytes(self):
        opener = mock.Mock()
        opener.open.side_effect = lambda *args, **kwargs: io.BytesIO(b'pinned test data')
        with mock.patch.object(build_pack, 'build_opener', return_value=opener), \
             mock.patch.object(build_pack, 'FORK_SIZE', len(b'pinned test data')), \
             mock.patch.object(build_pack, 'FORK_SHA512', '0' * 128):
            with self.assertRaisesRegex(ValueError, 'SHA-512 mismatch'):
                build_pack.fork_reference('mods/fork.jar')

    def test_fork_redirects_are_pinned_to_the_publisher_host(self):
        redirects = build_pack.ForkRedirects()
        request = build_pack.Request('https://edge.forgecdn.net/files/9600/357/file.jar')
        followed = redirects.redirect_request(request, None, 302, '', {},
                                            'https://mediafilez.forgecdn.net/files/9600/357/file.jar')
        self.assertEqual(followed.full_url, 'https://mediafilez.forgecdn.net/files/9600/357/file.jar')
        for url in ('http://edge.forgecdn.net/file',
                    'https://example.com/file',
                    'https://edge.forgecdn.net:8443/file',
                    'https://user@edge.forgecdn.net/file'):
            with self.subTest(url=url), self.assertRaisesRegex(ValueError, 'unexpected fork download redirect'):
                redirects.redirect_request(request, None, 302, '', {}, url)

    def test_fork_must_be_the_exact_client_only_pin(self):
        # The fork is only licensed for local client testing, so a manifest that asks for it
        # on the server side must stop the build rather than ship it to clients and servers.
        self.add_metafile('fork.pw.toml', (
            f'name = "TMRV Updated"\nfilename = "toomanyrecipeviewers-0.9.4-mc.21.1.jar"\nside = "both"\n'
            f'[download]\nurl = "{build_pack.FORK_URL}"\nhash-format = "sha512"\nhash = "{build_pack.FORK_SHA512}"\n').encode())
        result = self.run_build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('fork must match the exact client-side pin', result.stderr)

    def test_override_matching_a_referenced_basename_fails(self):
        # The TerraFirmaGreg defect: one artifact shipped both as a reference and as bytes.
        # Here the override lands at a different destination path than the reference, so the
        # exact-path collision check does not fire and only the basename check can catch it.
        (self.overrides / 'client' / 'config' / 'mods').mkdir(parents=True)
        (self.overrides / 'client' / 'config' / 'mods' / 'visual.zip').write_bytes(b'copy')
        result = self.run_build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('override duplicates a referenced artifact', result.stderr)

    def test_duplicate_referenced_basenames_fail(self):
        self.add_metafile('duplicate.pw.toml', (
            f'name = "duplicate"\nfilename = "common.jar"\nside = "both"\n'
            f'[download]\nurl = "https://cdn.modrinth.com/data/example/other.jar"\n'
            f'hash-format = "sha512"\nhash = "{"b" * 128}"\n').encode())
        result = self.run_build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('duplicate artifact basename', result.stderr)

    def test_packwiz_pin_is_enforced(self):
        digest = hashlib.sha256(self.packwiz.read_bytes()).hexdigest()
        good = self.run_build(None, '--packwiz-sha256', digest)
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        bad = self.run_build(None, '--packwiz-sha256', '0' * 64)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn('packwiz SHA-256 mismatch', bad.stderr)


if __name__ == '__main__':
    unittest.main()
