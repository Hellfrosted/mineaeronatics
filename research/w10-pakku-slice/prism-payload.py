"""Offline managed-payload replacement for a closed, disposable Prism instance.

Prism owns launcher metadata, Java and game components. This tool only stages
.minecraft content; it does not implement a Prism prelaunch hook.
"""
import argparse
import hashlib
import json
import shutil
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

STATE = '.w10-managed.json'
ROOTS = {'mods', 'shaderpacks', 'resourcepacks', 'config', 'defaultconfigs', 'mineaeronatics-licenses'}


def destination(name):
    parts = name.split('/')
    if (len(parts) < 2 or parts[0] not in ROOTS or any(p in ('', '.', '..') for p in parts)
            or '\\' in name or ':' in name):
        raise ValueError(f'unsupported managed path: {name}')
    return PurePosixPath(name)


def payload(archive_path, cache):
    files = {}

    def put(name, data):
        path = destination(name)
        if any(str(other).casefold() == name.casefold() for other in files):
            raise ValueError(f'duplicate managed path: {name}')
        files[path] = data

    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        if len(set(names)) != len(names):
            raise ValueError('duplicate ZIP members')
        try:
            index = json.loads(archive.read('modrinth.index.json'))
        except (KeyError, ValueError) as exc:
            raise ValueError('invalid modrinth index') from exc
        for ref in index['files']:
            if ref['env'] != {'client': 'required', 'server': 'unsupported'}:
                raise ValueError(f'not a projected client reference: {ref["path"]}')
            path = destination(ref['path'])
            data = (cache / path).read_bytes()
            if len(data) != ref['fileSize'] or hashlib.sha512(data).hexdigest() != ref['hashes']['sha512']:
                raise ValueError(f'cached bytes fail pin: {path}')
            put(ref['path'], data)
        for name in names:
            if name.endswith('/') or name == 'modrinth.index.json':
                continue
            if not name.startswith('overrides/'):
                raise ValueError(f'unsupported ZIP entry: {name}')
            put(name.removeprefix('overrides/'), archive.read(name))
    return files


def replace(game, archive, cache, backup):
    if game.is_symlink() or (game.exists() and not game.is_dir()):
        raise ValueError('game path must be a real directory')
    if backup.exists() or backup.is_symlink() or backup.parent != game.parent or backup == game:
        raise ValueError('backup must be a new sibling of game directory')
    if any(p.is_symlink() for p in game.rglob('*')):
        raise ValueError('symlinks are unsupported in disposable instance')
    files = payload(archive, cache)
    with tempfile.TemporaryDirectory(dir=game.parent, prefix='.w10-stage-') as work:
        stage = Path(work) / 'game'
        if game.exists():
            shutil.copytree(game, stage)
        else:
            stage.mkdir()
        old = stage / STATE
        try:
            managed = {destination(n): h for n, h in json.loads(old.read_text()).items()} if old.exists() else {}
        except (OSError, ValueError) as exc:
            raise ValueError('invalid managed state') from exc
        for name, sha in managed.items():
            target = stage / name
            if target.exists() and hashlib.sha512(target.read_bytes()).hexdigest() != sha:
                raise ValueError(f'locally changed managed file: {name}')
            target.unlink(missing_ok=True)
        for name, data in sorted(files.items()):
            target = stage / name
            if target.exists():
                raise ValueError(f'unmanaged path collision: {name}')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        old.write_text(json.dumps({str(n): hashlib.sha512(b).hexdigest() for n, b in sorted(files.items())}, indent=2) + '\n')
        if game.exists():
            game.rename(backup)
        try:
            stage.rename(game)
        except OSError:
            if backup.exists():
                backup.rename(game)
            raise


def rollback(game, backup, displaced):
    if (len({game, backup, displaced}) != 3 or len({p.parent for p in (game, backup, displaced)}) != 1
            or any(p.is_symlink() for p in (game, backup, displaced)) or displaced.exists()
            or not game.is_dir() or not backup.is_dir()):
        raise ValueError('rollback requires two existing directories and a new sibling destination')
    if any(p.is_symlink() for tree in (game, backup) for p in tree.rglob('*')):
        raise ValueError('symlinks are unsupported in disposable instance')
    with tempfile.TemporaryDirectory(dir=game.parent, prefix='.w10-rollback-') as work:
        stage = Path(work) / 'game'
        shutil.copytree(backup, stage)
        try:
            if (stage / 'saves').exists():
                shutil.rmtree(stage / 'saves')
            if (game / 'saves').exists():
                shutil.copytree(game / 'saves', stage / 'saves')
        except OSError as exc:
            raise ValueError('cannot stage current saves; active instance unchanged') from exc
        game.rename(displaced)
        try:
            stage.rename(game)
        except OSError:
            displaced.rename(game)
            raise


def recover(game, snapshot):
    """Restore the last active tree if interrupted between directory renames."""
    if (game.exists() or game.is_symlink() or snapshot.is_symlink()
            or game.parent != snapshot.parent or not snapshot.is_dir()):
        raise ValueError('recovery requires absent game and an existing sibling snapshot')
    snapshot.rename(game)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command, names in [('replace', ('game', 'archive', 'cache', 'backup')),
                           ('rollback', ('game', 'backup', 'displaced')),
                           ('recover', ('game', 'snapshot'))]:
        sub = commands.add_parser(command)
        for name in names:
            sub.add_argument(name, type=lambda value: Path(value).absolute())
    args = vars(parser.parse_args())
    command = args.pop('command')
    {'replace': replace, 'rollback': rollback, 'recover': recover}[command](**args)


if __name__ == '__main__':
    main()
