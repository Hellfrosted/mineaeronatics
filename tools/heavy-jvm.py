#!/usr/bin/env python3
"""Run one heavy JVM command under the shared runtime lock and memory gate."""

import argparse
import fcntl
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOCK = ROOT / "run/candidate-intake/.runtime.lock"
DEFAULT_MEMINFO = Path("/proc/meminfo")
MIN_AVAILABLE_KB = 11 * 1024 * 1024  # 11 GiB, per AGENTS.md runtime gate


def available_kb(meminfo):
    for line in Path(meminfo).read_text(encoding="utf-8").splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1])
    raise ValueError(f"no MemAvailable line in {meminfo}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Run a heavy JVM under the shared lock and 11 GiB memory gate.",
        usage="%(prog)s [--lock-file PATH] [--meminfo PATH] -- COMMAND...",
    )
    parser.add_argument("--lock-file", type=Path, default=DEFAULT_LOCK)
    parser.add_argument("--meminfo", type=Path, default=DEFAULT_MEMINFO)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command
    if command and command[0] == "--":
        command = command[1:]
    if not command:
        parser.error("a command is required after --")

    lock_path = args.lock_file
    holder_path = lock_path.with_suffix(".holder")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with open(lock_path, "a+", encoding="utf-8") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            held = (
                holder_path.read_text(encoding="utf-8").strip()
                if holder_path.exists()
                else "unknown holder"
            )
            print(
                f"heavy-jvm: runtime lock is held ({held}); wait or report blocked", file=sys.stderr
            )
            return 75
        try:
            try:
                free = available_kb(args.meminfo)
            except (OSError, ValueError) as exc:
                print(
                    f"heavy-jvm: cannot read MemAvailable ({exc}); refusing to run", file=sys.stderr
                )
                return 75
            if free < MIN_AVAILABLE_KB:
                print(
                    f"heavy-jvm: MemAvailable {free} kB < {MIN_AVAILABLE_KB} kB (11 GiB); wait or report blocked",
                    file=sys.stderr,
                )
                return 75
            line = " ".join(command)
            holder_path.write_text(
                f"pid={os.getpid()} started={int(time.time())} command={line}\n", encoding="utf-8"
            )
            try:
                return subprocess.run(command, check=False).returncode
            finally:
                holder_path.unlink(missing_ok=True)
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
