"""Turn a command into a pasteable, number-bearing research receipt."""
import argparse
import re
import shlex
import subprocess
import sys


def format_receipt(label, command, exit_code, output):
    body = output.rstrip('\n') or '(no output)'
    fence = '`' * max(3, 1 + max(map(len, re.findall(r'`+', command + '\n' + body)), default=0))
    return (
        f'### Receipt - {label}\n\n'
        f'- Exit: {exit_code}\n\n'
        f'Command:\n\n{fence}sh\n{command}\n{fence}\n\n'
        f'Output:\n\n{fence}text\n{body}\n{fence}\n\n'
    )


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if '--' not in argv:
        print('usage: receipt.py --label LABEL [--out FILE] -- COMMAND ...', file=sys.stderr)
        return 2
    split = argv.index('--')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--label', required=True, help='the claim this evidence supports')
    parser.add_argument('--out', help='append to this file instead of printing')
    args = parser.parse_args(argv[:split])
    command = argv[split + 1:]
    if not command:
        parser.error('a command is required after --')

    try:
        result = subprocess.run(command, capture_output=True, text=True, errors='replace', check=False)
    except OSError as exc:
        exit_code, output = (127 if isinstance(exc, FileNotFoundError) else 126), str(exc)
    else:
        exit_code = result.returncode if result.returncode >= 0 else 128 - result.returncode
        output = result.stdout
        if result.stderr:
            output = '\n'.join(filter(None, [output.rstrip('\n'), f'[stderr]\n{result.stderr}']))
    text = format_receipt(args.label, shlex.join(command), exit_code, output)
    if args.out:
        with open(args.out, 'a', encoding='utf-8') as handle:
            handle.write(text)
    else:
        sys.stdout.write(text)
    return exit_code


if __name__ == '__main__':
    raise SystemExit(main())
