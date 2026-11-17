#!/usr/bin/env python3
"""Build a preconfigured Prism Launcher instance for a Packwiz client pack."""
import argparse
import json
from pathlib import Path
import tempfile
import tomllib
import zipfile


def fail(message):
    raise ValueError(message)


def safe_relative(path):
    path = Path(path)
    if path.is_absolute() or any(part in ('', '.', '..') for part in path.parts):
        fail(f'unsafe archive path: {path}')
    return path.as_posix()


def command(platform, pack_url):
    if platform == 'windows':
        return f'"%INST_DIR%\\packwiz\\packwiz-install.exe" install --dir "%INST_MC_DIR%" "{pack_url}"'
    if platform in ('linux', 'macos'):
        return f'"$INST_DIR/packwiz/packwiz-install" install --dir "$INST_MC_DIR" "{pack_url}"'
    fail(f'unsupported platform: {platform}')


def build(args):
    pack = tomllib.loads(args.pack.read_bytes().decode())
    pack_url = args.pack_url
    if not pack_url.startswith(('http://', 'https://')):
        fail('pack URL must use http:// or https://')

    binary_name = 'packwiz-install.exe' if args.platform == 'windows' else 'packwiz-install'
    binary_path = Path(args.binary)
    if not binary_path.is_file():
        fail(f'packwiz-install binary not found: {binary_path}')
    license_path = Path(args.license)
    if not license_path.is_file():
        fail(f'packwiz-install license not found: {license_path}')

    instance_cfg = '\n'.join([
        'InstanceType=OneSix',
        f'name={pack["name"]}',
        f'PreLaunchCommand={command(args.platform, pack_url)}',
        '',
    ]).encode()
    mmc_pack = {
        'components': [
            {
                'cachedName': 'Minecraft',
                'cachedVersion': pack['versions']['minecraft'],
                'uid': 'net.minecraft',
                'version': pack['versions']['minecraft'],
            },
            {
                'cachedName': 'NeoForge',
                'cachedVersion': pack['versions']['neoforge'],
                'uid': 'net.neoforged',
                'version': pack['versions']['neoforge'],
            },
        ],
        'formatVersion': 1,
    }
    readme = (
        f'{pack["name"]} Prism Launcher instance\n\n'
        'Import this ZIP into Prism Launcher. The first launch downloads the '
        'client files from the Packwiz repository; later launches update them '
        'before Minecraft starts.\n'
    ).encode()

    files = {
        'instance.cfg': instance_cfg,
        'mmc-pack.json': (json.dumps(mmc_pack, indent=2) + '\n').encode(),
        'README.txt': readme,
        f'packwiz/{binary_name}': binary_path.read_bytes(),
        'packwiz/LICENSE.packwiz-install.txt': license_path.read_bytes(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=args.output.parent, suffix='.tmp', delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_STORED) as archive:
            for name, data in sorted(files.items()):
                info = zipfile.ZipInfo(safe_relative(name), (1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100755 << 16 if name.startswith('packwiz/') and not name.endswith('.txt') else 0o100644 << 16
                archive.writestr(info, data)
        temporary.replace(args.output)
    finally:
        temporary.unlink(missing_ok=True)
    print(f'{args.output}: Prism {args.platform} instance')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    repo = Path(__file__).resolve().parents[1]
    parser.add_argument('--pack', type=Path, default=repo / 'pack' / 'pack.toml')
    parser.add_argument('--pack-url', required=True, help='public URL of pack.toml')
    parser.add_argument('--platform', choices=('windows', 'linux', 'macos'), required=True)
    parser.add_argument('--binary', type=Path, required=True, help='platform-specific packwiz-install binary')
    parser.add_argument('--license', type=Path, default=repo / 'licenses' / 'packwiz-install-MIT-0.txt')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        build(args)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(f'Build failed: {exc}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
