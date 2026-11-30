"""Validate tracked export pins and override checksums before a build or a test run."""
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import TypeGuard

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'research/w10-pakku-slice/full-source'

SIDES = {'CLIENT', 'SERVER', 'BOTH'}
SHA256 = re.compile(r'^[0-9a-f]{64}$')
SHA1 = re.compile(r'^[0-9a-f]{40}$')
SHA512 = re.compile(r'^[0-9a-f]{128}$')
ARTIFACT_URL = re.compile(r'https://[^/\s]+/\S+')


def safe_path(path: object, prefix: str) -> TypeGuard[str]:
    return (
        isinstance(path, str)
        and path.startswith(prefix)
        and not any(part in ('', '.', '..') for part in path.split('/'))
        and not any(char in path for char in '\\:\x00')
    )


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def pin_errors(policy):
    if (not isinstance(policy, dict) or not isinstance(policy.get('external_refs'), list)
            or not isinstance(policy.get('embedded'), dict)):
        return ['export-pins.json requires an external_refs list and an embedded object']

    errors = []
    paths = set()
    for pin in policy['external_refs']:
        if not isinstance(pin, dict):
            errors.append(f'external pin must be an object: {pin!r}')
            continue
        path = pin.get('path')
        if not safe_path(path, 'mods/') or path.casefold() in paths:
            errors.append(f'bad or duplicate external pin path: {path!r}')
        else:
            paths.add(path.casefold())
        side = pin.get('side')
        if not isinstance(side, str) or side not in SIDES:
            errors.append(f'bad side on {path}: {side!r}')
        hashes = pin.get('hashes')
        for name, pattern in (('sha1', SHA1), ('sha512', SHA512)):
            if not isinstance(hashes, dict) or not matches(pattern, hashes.get(name)):
                errors.append(f'bad {name} on {path}')
        size = pin.get('fileSize')
        if type(size) is not int or size <= 0:
            errors.append(f'bad fileSize on {path}')
        downloads = pin.get('downloads')
        if (not isinstance(downloads, list) or len(downloads) != 1
                or not matches(ARTIFACT_URL, downloads[0])):
            errors.append(f'bad downloads on {path}: expected one HTTPS artifact URL')
    for path, digest in policy['embedded'].items():
        if not safe_path(path, 'mods/') or path.casefold() in paths:
            errors.append(f'bad or duplicate embedded pin path: {path!r}')
        else:
            paths.add(path.casefold())
        if not matches(SHA512, digest):
            errors.append(f'bad sha512 on {path}')

    return errors


def checksum_errors(checksum_text, defaults_dir):
    errors = []
    checksums = {}
    for line in checksum_text.splitlines():
        if not line:
            continue
        digest, sep, path = line.partition('  ')
        if not sep or not SHA256.fullmatch(digest):
            errors.append(f'bad checksum line: {line[:80]!r}')
            continue
        if (not safe_path(path, '.pakku/') or '..' in path
                or path.casefold() in checksums):
            errors.append(f'bad or duplicate checksum path: {path!r}')
            continue
        checksums[path.casefold()] = (path, digest)

    for default in sorted(defaults_dir.glob('*-server.toml')):
        path = f'.pakku/overrides/defaultconfigs/{default.name}'
        recorded = checksums.get(path.casefold())
        if not recorded or recorded[0] != path:
            errors.append(f'shared defaultconfig missing from overrides.sha256: {path}')
            continue
        # The checkout may retain CRLF even though Git stores the reference as LF.
        digest = hashlib.sha256(default.read_bytes().replace(b'\r\n', b'\n')).hexdigest()
        if recorded[1] != digest:
            errors.append(f'tracked defaultconfig differs from reviewed hash: {default.name}')
    return errors


def validate(source=SOURCE, defaults_dir=ROOT / 'defaultconfigs'):
    """Return errors in the export policy and reviewed override inventory."""
    try:
        policy = json.loads((source / 'export-pins.json').read_text())
        checksum_text = (source / 'overrides.sha256').read_text()
        return pin_errors(policy) + checksum_errors(checksum_text, defaults_dir)
    except (OSError, ValueError) as exc:
        return [f'unreadable validation input for {source}: {exc}']


def main():
    errors = validate()
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f'{len(errors)} configuration error(s)', file=sys.stderr)
        return 1
    print('export pins and override checksums valid')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
