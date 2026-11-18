#!/usr/bin/env python3
"""Build deterministic, side-filtered reference-only Modrinth archives."""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import zipfile
from pathlib import Path, PurePosixPath
from typing import NoReturn
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

# Modrinth's .mrpack host allowlist covers Modrinth's CDN, CurseForge CDN and
# GitHub, while launchers may impose narrower validation. These exact private-
# development artifacts are kept out of the Packwiz export and appended to the
# generated manifests from hash-pinned downloads. Each entry fixes URL,
# SHA-512, size, destination and side.
FORK_URL = 'https://edge.forgecdn.net/files/9600/357/toomanyrecipeviewers-0.9.4-mc.21.1.jar'
FORK_SHA512 = '09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab'
FORK_SIZE = 1843232
GA2_URL = 'https://github.com/DenisMasterHerobrine/GeneratorAccelerator/releases/download/v2.0.21.1/generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar'
GA2_NAME = 'generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar'
GA2_SHA512 = '4c120b0af5f2f3d138075166b0dbe180563b0ded00c8149f3400df9a91b10e4472673e5cfad01a40f6dcd60eed263b519b69af726d209bc3e849a27d051e6c10'
GA2_SIZE = 4020858
ALLTHELEAKS_URL = 'https://edge.forgecdn.net/files/9498/307/alltheleaks-1.1.16-1.21.1-neoforge.jar'
EMBEDDED_PINS = {
    'alternate-current/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar': {
        'sha512': '7733097eb34cfddd5935e84072e8cb7455e43fd3508aa0f32fd51f19cedc1f3cd9da05ecb65180b5c255b5b17015d0d1a8a27a25c186e96834fcceb147d85b49',
        'size': 50554,
        'dest': 'mods/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar',
        'side': 'both',
    },
}
EXTERNAL_PINS = {
    FORK_URL: {
        'sha512': FORK_SHA512,
        'size': FORK_SIZE,
        'dest': 'mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar',
        'side': 'client',
    },
    ALLTHELEAKS_URL: {
        'sha512': '75e89a56bf0d6f2a61e83ceb31d5ebf40d3d7f7b9be342074fadf5c9b5de62d4b50c4c47801baec6598ff8384435e5eee8e72b5361eb8d6c996d5b39b086faa9',
        'size': 573753,
        'dest': 'mods/alltheleaks-1.1.16-1.21.1-neoforge.jar',
        'side': 'both',
    },
    GA2_URL: {
        'hosts': {'github.com', 'release-assets.githubusercontent.com'},
        'sha512': GA2_SHA512,
        'size': GA2_SIZE,
        'dest': 'mods/' + GA2_NAME,
        'side': 'both',
    },
}


class PinnedRedirects(HTTPRedirectHandler):
    def __init__(self, hosts=None):
        self.hosts = hosts if hosts is not None else {'edge.forgecdn.net', 'mediafilez.forgecdn.net'}

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urlparse(newurl)
        if (parsed.scheme != 'https' or parsed.hostname not in self.hosts
                or parsed.port not in (None, 443) or parsed.username is not None or parsed.password is not None):
            fail('unexpected external reference download redirect')
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fork_reference(name):
    return pinned_reference(FORK_URL, FORK_SHA512, FORK_SIZE, name)


PublisherRedirects = PinnedRedirects
ForkRedirects = PinnedRedirects


def embedded_reference(source, pin, args):
    """Package one explicitly reviewed local artifact without an unverified download."""
    path = args.artifacts.resolve() / source
    data = path.read_bytes()
    if len(data) != pin['size'] or hashlib.sha512(data).hexdigest() != pin['sha512']:
        fail(f'embedded artifact size or SHA-512 mismatch: {source}')
    return {'path': pin['dest'], 'hashes': {'sha1': hashlib.sha1(data).hexdigest(),
            'sha512': pin['sha512']}, 'downloads': [], 'fileSize': len(data), '_embedded': data}


def publisher_reference(name, url, expected_sha512, expected_size, hosts):
    return pinned_reference(url, expected_sha512, expected_size, name, hosts)


def pinned_reference(url, sha512_expected, size_expected, name, hosts=None):
    sha1, sha512, size = hashlib.sha1(), hashlib.sha512(), 0
    request = Request(url, headers={'User-Agent': 'Mineaeronatics-dev-builder/1.0'})
    with build_opener(PinnedRedirects(hosts)).open(request, timeout=60) as source:
        while chunk := source.read(1024 * 1024):
            size += len(chunk)
            if size > size_expected:
                fail('pinned download exceeds expected size')
            sha1.update(chunk)
            sha512.update(chunk)
    if size != size_expected or sha512.hexdigest() != sha512_expected:
        fail('pinned download size or SHA-512 mismatch')
    return {'path': name, 'hashes': {'sha1': sha1.hexdigest(), 'sha512': sha512.hexdigest()},
            'downloads': [url], 'fileSize': size}


def fail(message) -> NoReturn:
    raise ValueError(message)


def tool_digest(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def check_tool(path, expected):
    """Pin the Packwiz bytes, not just its version string."""
    if not expected:
        return
    actual = tool_digest(path)
    if actual != expected:
        fail(f'packwiz SHA-256 mismatch: expected {expected}, got {actual}')


def read_defaultconfigs(folder):
    """Pack-controlled server defaults: partial *-server.toml files, shipped to both sides."""
    files = {}
    if not folder.exists():
        return files
    if folder.is_symlink():
        fail(f'symlink not allowed: {folder}')
    for path in sorted(folder.rglob('*')):
        if path.is_symlink():
            fail(f'symlink not allowed: {path}')
        if not path.is_file():
            continue
        name = path.relative_to(folder).as_posix()
        if name.endswith('README.md'):
            continue
        if name.lower().endswith('.jar'):
            fail(f'jar not allowed in defaultconfigs: {name}')
        if not name.endswith('-server.toml'):
            fail(f'defaultconfigs/ may only hold *-server.toml files, found: {name}')
        data = path.read_bytes()
        try:
            tomllib.loads(data.decode())
        except (UnicodeDecodeError, ValueError) as exc:
            fail(f'invalid TOML in defaultconfigs/{name}: {exc}')
        add(files, 'defaultconfigs/' + name, data)
    return files


def safe(name):
    p = PurePosixPath(name)
    if not name or p.is_absolute() or any(x in ('', '.', '..') for x in name.split('/')) or '\\' in name or ':' in name:
        fail(f'unsafe path: {name!r}')
    return name


def read(root, name):
    safe(name)
    path = root / name
    for component in [path, *path.parents]:
        if component == root.parent:
            break
        if component.is_symlink():
            fail(f'symlink not allowed: {component}')
    return path.read_bytes()


def check(data, algorithm, expected, name):
    if hashlib.new(algorithm, data).hexdigest() != expected:
        fail(f'hash mismatch: {name}')


def add(files, name, data):
    safe(name)
    if name.casefold() in (x.casefold() for x in files):
        fail(f'duplicate destination: {name}')
    files[name] = data


def build(args):
    root = args.pack.resolve()
    output = args.output.resolve()
    overrides = args.overrides.resolve()
    if output == root or root in output.parents:
        fail('output must be outside pack')
    check_tool(args.packwiz, getattr(args, 'packwiz_sha256', None))
    pack_bytes = read(root, 'pack.toml')
    pack = tomllib.loads(pack_bytes.decode())
    idx = pack['index']
    index_bytes = read(root, idx['file'])
    check(index_bytes, idx['hash-format'], idx['hash'], idx['file'])
    index = tomllib.loads(index_bytes.decode())
    snapshot = {'pack.toml': pack_bytes, idx['file']: index_bytes}
    shared, mods, external_paths = {}, {}, {}
    referenced = {}
    for entry in index['files']:
        path = entry['file']
        data = read(root, path)
        check(data, entry.get('hash-format', index['hash-format']), entry['hash'], path)
        add(snapshot, path, data)
        if entry.get('metafile'):
            mod = tomllib.loads(data.decode())
            filename = safe(mod['filename'])
            if '/' in filename or mod.get('side') not in ('client', 'server', 'both'):
                fail(f'invalid mod filename or side: {path}')
            if mod.get('option', {}).get('optional', False):
                fail(f'optional mods are not supported: {path}')
            dl = mod['download']
            if dl.get('hash-format') != 'sha512':
                fail(f'only SHA-512 references are supported: {path}')
            category = path.split('/', 1)[0]
            if category not in ('mods', 'resourcepacks', 'shaderpacks', 'datapacks') or '/' not in path:
                fail(f'unsupported external file category: {path}')
            dest = category + '/' + filename
            if filename.casefold() in referenced:
                fail(f'duplicate artifact basename across references: {path}')
            referenced[filename.casefold()] = path
            add(mods, dest, mod)
            pin = EXTERNAL_PINS.get(dl.get('url'))
            embedded = dl.get('embedded')
            if embedded:
                pin = EMBEDDED_PINS.get(embedded)
                if not pin:
                    fail(f'unknown embedded artifact: {embedded}')
                if (dl['hash'] != pin['sha512'] or dest != pin['dest']
                        or mod['side'] != pin['side']):
                    fail(f'embedded pin must match its exact hash, destination and side: {path}')
                external_paths[path] = dest
            elif pin:
                if (dl['hash'] != pin['sha512'] or dest != pin['dest']
                        or mod['side'] != pin['side']):
                    if dl['url'] == GA2_URL:
                        fail(f'GA2 must match the exact pinned NeoForge release for both sides: {path}')
                    if dl['url'] == FORK_URL:
                        fail(f'fork must match the exact client-side pin: {path}')
                    fail(f'external pin must match its exact URL, hash, destination and side: {path}')
                external_paths[path] = dest
            elif not dl.get('url', '').startswith('https://cdn.modrinth.com/'):
                fail(f'unsupported download reference: {path}')
        else:
            if path.lower().endswith('.jar'):
                fail(f'jar override not allowed: {path}')
            add(shared, path, data)
    sides = {}
    notices = {}
    for name in ('OVERRIDE-NOTICES.md', 'Create-Connected-AGPL-3.0.txt', 'SparseStructures-MIT.txt', 'ServerCore-MIT.txt', 'GPL-3.0.txt'):
        add(notices, 'mineaeronatics-licenses/' + name, read(args.notices, name))
    add(notices, 'mineaeronatics-licenses/LGPL-3.0.txt', args.project_license.read_bytes())
    defaults = read_defaultconfigs(getattr(args, 'defaultconfigs', root.parent / 'defaultconfigs'))
    for side in ('client', 'server'):
        files = dict(shared)
        for name, data in notices.items():
            add(files, name, data)
        for name, data in defaults.items():
            add(files, name, data)
        folder = overrides / side
        if folder.is_symlink():
            fail(f'symlink not allowed: {folder}')
        if folder.exists():
            for path in sorted(folder.rglob('*')):
                if path.is_symlink():
                    fail(f'symlink not allowed: {path}')
                if path.is_file():
                    name = path.relative_to(folder).as_posix()
                    if name.lower().endswith('.jar'):
                        fail(f'jar override not allowed: {name}')
                    add(files, name, path.read_bytes())
        for name in mods:
            if name.casefold() in (x.casefold() for x in files):
                fail(f'override conflicts with mod: {name}')
        override_names = {x.rsplit('/', 1)[-1].casefold() for x in files} - {x.rsplit('/', 1)[-1].casefold() for x in shared}
        for basename, source in sorted(referenced.items()):
            if basename in override_names:
                fail(f'override duplicates a referenced artifact with the same basename: {basename} ({source})')
        sides[side] = files
    with tempfile.TemporaryDirectory(prefix='minea-build-') as temp:
        temp = Path(temp)
        src = temp / 'pack'
        src.mkdir()
        for name, data in snapshot.items():
            if name in external_paths:
                continue
            path = src / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        exported = temp / 'export.mrpack'
        if external_paths:
            subprocess.run([args.packwiz, 'refresh'], cwd=src, check=True)
        subprocess.run([args.packwiz, 'modrinth', 'export', '-o', str(exported)], cwd=src, check=True)
        with zipfile.ZipFile(exported) as archive:
            names = archive.namelist()
            if len(names) != len(set(names)):
                fail('duplicate export archive entries')
            manifest = json.loads(archive.read('modrinth.index.json'))
            allowed = {'modrinth.index.json'} | {'overrides/' + x for x in shared}
            actual = {name for name in names if not name.endswith('/')}
            if actual != allowed or any(name != 'overrides/' for name in names if name.endswith('/')):
                fail(f'unexpected or missing export entries: {actual ^ allowed}')
            for name, data in shared.items():
                if archive.read('overrides/' + name) != data:
                    fail(f'export changed override: {name}')
        found = {}
        for entry in manifest['files']:
            name = safe(entry['path'])
            if name not in mods or name in found:
                fail(f'unexpected or duplicate exported mod: {name}')
            mod = mods[name]
            if entry['hashes'].get('sha512') != mod['download']['hash'] or entry['downloads'] != [mod['download']['url']]:
                fail(f'exported reference mismatch: {name}')
            if len(entry['hashes'].get('sha1', '')) != 40 or not isinstance(entry.get('fileSize'), int) or entry['fileSize'] <= 0:
                fail(f'missing file size or SHA-1: {name}')
            found[name] = entry
        expected_export = set(mods) - set(external_paths.values())
        if set(found) != expected_export:
            fail(f'export missing or unexpectedly includes mods: {expected_export ^ set(found)}')
        for path, dest in external_paths.items():
            dl = mods[dest]['download']
            if dl.get('embedded'):
                found[dest] = embedded_reference(dl['embedded'], EMBEDDED_PINS[dl['embedded']], args)
            else:
                pin = EXTERNAL_PINS[dl['url']]
                found[dest] = publisher_reference(dest, dl['url'], pin['sha512'], pin['size'],
                                      pin.get('hosts', {'edge.forgecdn.net', 'mediafilez.forgecdn.net'}))
        output.mkdir(parents=True, exist_ok=True)
        for side in ('client', 'server'):
            entries = []
            for name in sorted(found):
                mod = mods[name]
                if mod['side'] not in (side, 'both'):
                    continue
                e = found[name]
                if e.get('_embedded'):
                    e.pop('downloads', None)
                    add(sides[side], name, e['_embedded'])
                    continue
                entries.append({'path': name, 'hashes': {'sha1': e['hashes']['sha1'], 'sha512': e['hashes']['sha512']},
                                'env': {'client': 'required' if side == 'client' else 'unsupported', 'server': 'required' if side == 'server' else 'unsupported'},
                                'downloads': e['downloads'], 'fileSize': e['fileSize']})
            result = {'formatVersion': 1, 'game': 'minecraft', 'versionId': pack['version'], 'name': pack['name'],
                      'summary': f'{side.capitalize()} pack; experimental', 'files': entries,
                      'dependencies': {'minecraft': pack['versions']['minecraft'], 'neoforge': pack['versions']['neoforge']}}
            content = {'modrinth.index.json': (json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode()}
            for name, data in sides[side].items():
                add(content, 'overrides/' + name, data)
            dest = output / f'{side}.mrpack'
            tmp = temp / f'{side}.mrpack'
            with zipfile.ZipFile(tmp, 'w', compression=zipfile.ZIP_STORED) as archive:
                for name, data in sorted(content.items()):
                    info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    archive.writestr(info, data)
            shutil.copyfile(tmp, dest.with_suffix('.mrpack.tmp'))
            os.replace(dest.with_suffix('.mrpack.tmp'), dest)
            print(f'{dest}: {len(entries)} mod references, {len(sides[side])} overrides')


def load_embedded_pins(path):
    if path is None:
        return {}
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    repo = Path(__file__).resolve().parents[1]
    parser.add_argument('--pack', type=Path, default=repo / 'pack')
    parser.add_argument('--overrides', type=Path, default=repo / 'side-overrides')
    parser.add_argument('--notices', type=Path, default=repo / 'licenses')
    parser.add_argument('--project-license', type=Path, default=repo / 'LICENSE')
    parser.add_argument('--output', type=Path, required=True, help='output directory outside pack/')
    parser.add_argument('--packwiz', default='packwiz')
    parser.add_argument('--packwiz-sha256', default=None,
                        help='refuse to build unless the packwiz binary has this SHA-256 (see docs/building.md#packwiz-pin)')
    parser.add_argument('--defaultconfigs', type=Path, default=repo / 'defaultconfigs',
                        help='pack-controlled *-server.toml defaults, shipped to both sides')
    parser.add_argument('--artifacts', type=Path, default=repo / 'vendor',
                        help='reviewed, hash-pinned local compatibility artifacts')
    parser.add_argument('--embedded-pins', type=Path, default=None,
                        help='reviewed local artifact pin metadata; defaults to committed JSON')
    args = parser.parse_args()
    try:
        if getattr(args, 'embedded_pins', None) is not None:
            EMBEDDED_PINS.update(load_embedded_pins(args.embedded_pins))
        build(args)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        print(f'Build failed: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
