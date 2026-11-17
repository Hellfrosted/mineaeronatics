"""Offline tests for the preconfigured Prism instance builder."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'tools' / 'build-prism-instance.py'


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

    def run_build(self, platform='linux'):
        return subprocess.run([
            sys.executable, str(BUILD), '--pack', str(self.pack),
            '--pack-url', 'https://example.test/pack.toml',
            '--platform', platform, '--binary', str(self.binary),
            '--license', str(self.license), '--output', str(self.output),
        ], capture_output=True, text=True)

    def test_builds_deterministic_prism_instance(self):
        result = self.run_build()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual({
                'README.txt', 'instance.cfg', 'mmc-pack.json',
                'packwiz/LICENSE.packwiz-install.txt', 'packwiz/packwiz-install',
            }, set(archive.namelist()))
            self.assertIn(
                'PreLaunchCommand="$INST_DIR/packwiz/packwiz-install" '
                'install --dir "$INST_MC_DIR" "https://example.test/pack.toml"',
                archive.read('instance.cfg').decode(),
            )
            manifest = json.loads(archive.read('mmc-pack.json'))
            self.assertEqual(manifest['formatVersion'], 1)
            self.assertEqual(manifest['components'][1]['uid'], 'net.neoforged')
        first = self.output.read_bytes()
        self.assertEqual(self.run_build().returncode, 0)
        self.assertEqual(first, self.output.read_bytes())

    def test_windows_uses_executable_name_and_command(self):
        result = self.run_build('windows')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with zipfile.ZipFile(self.output) as archive:
            self.assertIn('packwiz/packwiz-install.exe', archive.namelist())
            command = archive.read('instance.cfg').decode()
            self.assertIn(
                'PreLaunchCommand="%INST_DIR%\\packwiz\\packwiz-install.exe" '
                'install --dir "%INST_MC_DIR%"',
                command,
            )

    def test_rejects_non_http_pack_url(self):
        result = subprocess.run([
            sys.executable, str(BUILD), '--pack', str(self.pack),
            '--pack-url', 'file:///pack.toml', '--platform', 'linux',
            '--binary', str(self.binary), '--license', str(self.license),
            '--output', str(self.output),
        ], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)


if __name__ == '__main__':
    unittest.main()
