#!/usr/bin/env python3
"""Install the pinned, publisher-hosted TMRV fork into one local client.

This is a separate, opt-in local test step, not part of the .mrpack export.
It does not remove, update, or overwrite mods and does not grant distribution rights.
"""
import argparse
import hashlib
import os
import tempfile
import tomllib
import zipfile
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

URL = 'https://edge.forgecdn.net/files/9600/357/toomanyrecipeviewers-0.9.4-mc.21.1.jar'
FILENAME = 'toomanyrecipeviewers-0.9.4-mc.21.1.jar'
SHA512 = '09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab'
SIZE = 1843232
CONFLICTS = {'jei', 'toomanyrecipeviewers'}


class ArtifactRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urlparse(newurl)
        if (parsed.scheme != 'https' or parsed.hostname not in {'edge.forgecdn.net', 'mediafilez.forgecdn.net'}
                or parsed.port not in (None, 443) or parsed.username is not None or parsed.password is not None):
            raise ValueError('unexpected download redirect')
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def check_mods(directory):
    if not directory.is_dir() or directory.is_symlink():
        raise ValueError('mods directory must exist and must not be a symlink')
    has_emi = False
    for jar in sorted(path for path in directory.iterdir() if path.suffix.lower() == '.jar'):
        if jar.is_symlink() or not jar.is_file():
            raise ValueError(f'cannot inspect non-regular mod: {jar.name}')
        try:
            with zipfile.ZipFile(jar) as archive:
                for metadata in ('META-INF/neoforge.mods.toml', 'META-INF/mods.toml'):
                    if metadata not in archive.namelist():
                        continue
                    if archive.getinfo(metadata).file_size > 1024 * 1024:
                        raise ValueError(f'mod metadata too large: {jar.name}')
                    contents = archive.read(metadata)
                    parsed = tomllib.loads(contents.decode('utf-8'))
                    ids = {m.get('modId') for m in parsed.get('mods', [])}
                    if ids & CONFLICTS:
                        raise ValueError(f'remove conflicting JEI or TMRV mod first: {jar.name}')
                    has_emi = has_emi or 'emi' in ids
        except (zipfile.BadZipFile, UnicodeError, tomllib.TOMLDecodeError) as exc:
            raise ValueError(f'cannot inspect mod metadata for {jar.name}: {exc}') from exc
    if not has_emi:
        raise ValueError('EMI must already be present in the client mods directory')


def install(directory):
    destination = directory / FILENAME
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f'refusing to overwrite {destination}')
    check_mods(directory)
    req = Request(URL, headers={'User-Agent': 'Mineaeronatics-local-tmrv-test/1.0'})
    tmp = None
    try:
        with build_opener(ArtifactRedirects()).open(req, timeout=60) as source:
            parsed = urlparse(source.geturl())
            if parsed.scheme != 'https' or parsed.hostname not in {'edge.forgecdn.net', 'mediafilez.forgecdn.net'}:
                raise ValueError('unexpected download redirect')
            digest = hashlib.sha512()
            total = 0
            with tempfile.NamedTemporaryFile(dir=directory, prefix='.tmrv-download-', delete=False) as stream:
                tmp = Path(stream.name)
                while chunk := source.read(1024 * 1024):
                    total += len(chunk)
                    if total > SIZE:
                        raise ValueError('download exceeds pinned size')
                    digest.update(chunk)
                    stream.write(chunk)
            if total != SIZE or digest.hexdigest() != SHA512:
                raise ValueError('download size or SHA-512 does not match pinned artifact')
        # Hard link creation is atomic and refuses to replace an existing file.
        os.link(tmp, destination)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mods', required=True, type=Path, help='existing local client mods directory')
    args = parser.parse_args()
    try:
        print(f'Installed verified TMRV fork: {install(args.mods)}')
    except (OSError, ValueError) as exc:
        parser.exit(1, f'Installation failed: {exc}\n')


if __name__ == '__main__':
    main()
