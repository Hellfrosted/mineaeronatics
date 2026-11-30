import hashlib
import importlib.util
import io
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('install_tmrv_local', ROOT / 'tools/install-tmrv-local.py')
if spec is None or spec.loader is None:
    raise ImportError('cannot load install-tmrv-local module')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class FakeResponse(io.BytesIO):
    def geturl(self):
        return installer.URL


def make_jar(path, mod_id):
    with zipfile.ZipFile(path, 'w') as jar:
        jar.writestr('META-INF/neoforge.mods.toml', f'[[mods]]\nmodId = "{mod_id}"\n')


class TmrvInstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.mods = Path(self.tmp.name)
        make_jar(self.mods / 'emi.jar', 'emi')
        self.artifact = b'fake pinned file'
        self.opener = mock.Mock()
        self.opener.open.side_effect = lambda *args, **kwargs: FakeResponse(self.artifact)
        self.url = patch.object(installer, 'build_opener', return_value=self.opener)
        self.sha = patch.object(installer, 'SHA512', hashlib.sha512(self.artifact).hexdigest())
        self.size = patch.object(installer, 'SIZE', len(self.artifact))
        self.url.start()
        self.sha.start()
        self.size.start()
        self.addCleanup(self.url.stop)
        self.addCleanup(self.sha.stop)
        self.addCleanup(self.size.stop)

    def test_installs_the_pinned_artifact(self):
        installer.install(self.mods)
        self.assertEqual((self.mods / installer.FILENAME).read_bytes(), self.artifact)

    def test_refuses_to_replace_an_installed_copy(self):
        existing = self.mods / installer.FILENAME
        existing.write_bytes(b'existing copy')
        with self.assertRaises(FileExistsError):
            installer.install(self.mods)
        self.assertEqual(existing.read_bytes(), b'existing copy')

    def test_rejects_conflicting_real_jei_or_tmrv(self):
        for mod_id, filename in (('jei', 'conflicting.jar'),
                                 ('toomanyrecipeviewers', 'conflicting.JAR')):
            with self.subTest(mod_id=mod_id):
                target = self.mods / filename
                make_jar(target, mod_id)
                with self.assertRaisesRegex(ValueError, 'conflicting JEI or TMRV'):
                    installer.install(self.mods)
                target.unlink()

    def test_failed_hash_does_not_leave_artifact(self):
        with (
            patch.object(installer, 'SHA512', '0' * 128),
            self.assertRaisesRegex(ValueError, 'SHA-512'),
        ):
            installer.install(self.mods)
        self.assertEqual([p.name for p in self.mods.iterdir()], ['emi.jar'])

    def test_rejects_bad_redirect_before_following_it(self):
        handler = installer.ArtifactRedirects()
        request = installer.Request(installer.URL)
        allowed = handler.redirect_request(
            request, None, 302, '', {},
            'https://mediafilez.forgecdn.net/files/9600/357/file.jar')
        self.assertEqual(allowed.full_url, 'https://mediafilez.forgecdn.net/files/9600/357/file.jar')
        for url in ('http://edge.forgecdn.net/artifact.jar',
                    'https://untrusted.example/artifact.jar',
                    'https://edge.forgecdn.net:8443/artifact.jar',
                    'https://user@edge.forgecdn.net/artifact.jar'):
            with self.subTest(url=url), self.assertRaisesRegex(ValueError, 'redirect'):
                handler.redirect_request(request, None, 302, '', {}, url)

    def test_requires_emi(self):
        (self.mods / 'emi.jar').unlink()
        with self.assertRaisesRegex(ValueError, 'EMI must already be present'):
            installer.install(self.mods)


if __name__ == '__main__':
    unittest.main()
