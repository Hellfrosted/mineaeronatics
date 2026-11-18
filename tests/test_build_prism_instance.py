"""Offline tests for the preconfigured Prism instance builder."""
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from support import varying_clock_env

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'tools' / 'build-prism-instance.py'
PACK_URL = 'https://example.test/pack.toml'


class BuildPrismInstanceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pack = self.root / 'pack.toml'
        self.pack.write_text(
            'name = "Fixture"\nversion = "1"\n'
            '[versions]\nminecraft = "1.21.1"\nneoforge = "21.1.266"\n'
        )
        self.binary = self.root / 'packwiz-install'
        self.binary.write_bytes(b'binary')
        self.license = self.root / 'LICENSE'
        self.license.write_text('license')
        self.output = self.root / 'fixture-prism.zip'

    def run_build(self, platform='linux', pack_url=PACK_URL, env=None):
        return subprocess.run([
            sys.executable, str(BUILD), '--pack', str(self.pack),
            '--pack-url', pack_url,
            '--platform', platform, '--binary', str(self.binary),
            '--license', str(self.license), '--output', str(self.output),
        ], capture_output=True, text=True, env=env, check=False)

    def prelaunch_command(self):
        with zipfile.ZipFile(self.output) as archive:
            for line in archive.read('instance.cfg').decode().splitlines():
                if line.startswith('PreLaunchCommand='):
                    return line.split('=', 1)[1]
        self.fail('instance.cfg has no PreLaunchCommand')

    def test_instance_declares_the_requested_loader_and_pack(self):
        result = self.run_build()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual({
                'README.txt', 'instance.cfg', 'mmc-pack.json',
                'packwiz/LICENSE.packwiz-install.txt', 'packwiz/packwiz-install',
            }, set(archive.namelist()))
            self.assertIn('name=Fixture', archive.read('instance.cfg').decode().splitlines())
            manifest = json.loads(archive.read('mmc-pack.json'))
        versions = {component['uid']: component['version'] for component in manifest['components']}
        self.assertEqual(versions, {'net.minecraft': '1.21.1', 'net.neoforged': '21.1.266'})

    def test_linux_prelaunch_runs_the_bundled_installer(self):
        result = self.run_build()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        command = self.prelaunch_command()
        self.assertIn('"$INST_DIR/packwiz/packwiz-install"', command)
        self.assertIn('install --dir "$INST_MC_DIR"', command)
        self.assertIn(PACK_URL, command)

    def test_windows_uses_executable_name_and_command(self):
        result = self.run_build('windows')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with zipfile.ZipFile(self.output) as archive:
            self.assertIn('packwiz/packwiz-install.exe', archive.namelist())
        command = self.prelaunch_command()
        self.assertIn('"%INST_DIR%\\packwiz\\packwiz-install.exe"', command)
        self.assertIn('install --dir "%INST_MC_DIR%"', command)
        self.assertIn(PACK_URL, command)

    def test_rebuild_with_same_inputs_is_byte_identical(self):
        # A clock-derived member timestamp passes within one run and fails across two.
        env = varying_clock_env(self.root / 'clock')
        first = self.run_build(env=env)
        self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
        original = self.output.read_bytes()
        second = self.run_build(env=env)
        self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
        self.assertEqual(original, self.output.read_bytes())

    def test_rejects_non_http_pack_url(self):
        result = self.run_build(pack_url='file:///pack.toml')
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())


if __name__ == '__main__':
    unittest.main()
