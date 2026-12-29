"""Tests for the server ZIP builder's path safety and overwrite refusal."""
import hashlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    'build_server_zip', ROOT / 'tools' / 'build-server-zip.py')
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load build-server-zip module')
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class WriteOverridesTest(unittest.TestCase):
    def test_writes_new_override_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            staged = Path(tmp)
            builder.write_overrides(staged, {'config/x.toml': b'data'})
            self.assertEqual((staged / 'config/x.toml').read_bytes(), b'data')

    def test_refuses_to_clobber_downloaded_mod_or_installer_library(self):
        with tempfile.TemporaryDirectory() as tmp:
            staged = Path(tmp)
            (staged / 'mods').mkdir()
            (staged / 'mods/good.jar').write_bytes(b'checked')
            (staged / 'libraries').mkdir()
            for name in ('mods/good.jar', 'libraries/neoforged.jar'):
                target = staged / 'libraries/neoforged.jar'
                target.write_bytes(b'checked')
                with self.subTest(name=name), self.assertRaisesRegex(
                        ValueError, 'overwrite'):
                    builder.write_overrides(staged, {name: b'evil'})
                self.assertEqual((staged / name).read_bytes(), b'checked')

    def test_refuses_to_overwrite_generated_files(self):
        for name in builder.GENERATED_FILES:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                staged = Path(tmp)
                with self.assertRaisesRegex(ValueError, 'generated file'):
                    builder.write_overrides(staged, {name: b'evil'})
                self.assertFalse((staged / name).exists())

    def test_safe_rejects_unsafe_paths(self):
        for name in ('../evil', 'mods/../../evil', '/abs/path', 'mods\\evil.jar',
                     'C:/evil', 'a//b', ''):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'unsafe'):
                builder.safe(name)


class DownloadUrlTest(unittest.TestCase):
    def test_percent_encoded_plus_and_brackets_survive(self):
        entry = {'downloads': ['https://cdn.example.test/mod%2B1%5Btest%5D.jar']}
        self.assertEqual(builder.download_url(entry),
                         'https://cdn.example.test/mod+1[test].jar')


class FetchTest(unittest.TestCase):
    def test_checksum_mismatch_deletes_and_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'file.jar'
            with patch.object(builder.urllib.request, 'urlopen',
                              return_value=io.BytesIO(b'bad bytes')), \
                    self.assertRaisesRegex(ValueError, 'checksum mismatch'):
                builder.fetch('https://example.test/file.jar', path, 'sha512',
                              hashlib.sha512(b'other').hexdigest())
            self.assertFalse(path.exists())


if __name__ == '__main__':
    unittest.main()
