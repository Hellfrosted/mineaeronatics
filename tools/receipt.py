"""Turn a command into a pasteable, number-bearing research receipt."""

import argparse
import os
import platform
import re
import shlex
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def _git_state():
    try:
        rev = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=Path.cwd(),
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        if rev.returncode:
            return "unavailable"
        status = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=Path.cwd(),
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        state = "dirty" if status.stdout.strip() else "clean"
        return f"{rev.stdout.strip()} ({state})"
    except (OSError, subprocess.SubprocessError):
        return "unavailable"


def environment_lines():
    recorded = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return [
        f"- Recorded: {recorded}",
        f"- Working directory: {os.getcwd()}",
        f"- Platform: {platform.platform()}",
        f"- Python: {platform.python_version()}",
        f"- Git: {_git_state()}",
    ]


def format_receipt(label, command, exit_code, output, environment=None):
    body = output.rstrip("\n") or "(no output)"
    fence = "`" * max(3, 1 + max(map(len, re.findall(r"`+", command + "\n" + body)), default=0))
    env = "\n".join(environment or environment_lines())
    return (
        f"### Receipt - {label}\n\n"
        f"- Exit: {exit_code}\n"
        f"{env}\n\n"
        f"Command:\n\n{fence}sh\n{command}\n{fence}\n\n"
        f"Output:\n\n{fence}text\n{body}\n{fence}\n\n"
    )


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--" not in argv:
        print("usage: receipt.py --label LABEL [--out FILE] -- COMMAND ...", file=sys.stderr)
        return 2
    split = argv.index("--")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", required=True, help="the claim this evidence supports")
    parser.add_argument("--out", help="append to this file instead of printing")
    args = parser.parse_args(argv[:split])
    command = argv[split + 1 :]
    if not command:
        parser.error("a command is required after --")

    try:
        result = subprocess.run(
            command, capture_output=True, text=True, errors="replace", check=False
        )
    except OSError as exc:
        exit_code, output = (127 if isinstance(exc, FileNotFoundError) else 126), str(exc)
    else:
        exit_code = result.returncode if result.returncode >= 0 else 128 - result.returncode
        output = result.stdout
        if result.stderr:
            output = "\n".join(filter(None, [output.rstrip("\n"), f"[stderr]\n{result.stderr}"]))
    text = format_receipt(args.label, shlex.join(command), exit_code, output)
    if args.out:
        with open(args.out, "a", encoding="utf-8") as handle:
            handle.write(text)
    else:
        sys.stdout.write(text)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
