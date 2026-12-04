"""Remove restageable runtime copies from closed candidate-intake receipts."""

import argparse
import fcntl
import os
import re
import shutil
import signal
import subprocess
from contextlib import contextmanager
from pathlib import Path

RUNTIME_PATHS = (
    "client/mods",
    "client/shaderpacks",
    "client/assets",
    "client/libraries",
    "client/versions",
    "server/mods",
    "server/libraries",
)
RECEIPT = re.compile(r"(?:candidate-\d+|control(?:-\d+)?|batch-offroad|batch-sable-sail)-[\w-]{8}")
SAIL_CASES = ("frozen", "weightworks", "lift-patch", "combined")


def remove_runtime(receipt):
    if receipt.is_symlink():
        return
    for name in RUNTIME_PATHS:
        path = receipt / name
        if path.parent.is_symlink():
            continue
        if path.is_symlink():
            path.unlink()
        elif path.is_dir():
            shutil.rmtree(path)


GIB = 1024**3
MIN_FREE = 32 * GIB
MAX_TREE = 48 * GIB
_runtime = None


def journal_receipt(out):
    if _runtime is None:
        raise RuntimeError("Staging requires a managed candidate-intake lane")
    root, journal, _ = _runtime
    relative = out.relative_to(root)
    recover(root, journal)
    check_budget(root)
    pending = journal.with_suffix(".pending")
    pending.write_text(f"{relative}\n")
    pending.replace(journal)


def lease_fds():
    return () if _runtime is None else _runtime[2]


def recover(root, journal):
    if not journal.exists():
        return
    parts = Path(journal.read_text().strip()).parts
    head, *tail = parts or ("",)
    if not RECEIPT.fullmatch(head) or (
        tail
        and (
            not head.startswith("batch-sable-sail-") or len(tail) != 1 or tail[0] not in SAIL_CASES
        )
    ):
        raise ValueError(f"Invalid runtime journal: {journal}")
    if not (root / head).is_symlink():
        remove_runtime(root.joinpath(head, *tail))
    journal.unlink()


def check_budget(root):
    used = int(subprocess.check_output(["du", "-sB1", "--", str(root)]).split()[0])
    if shutil.disk_usage(root).free < MIN_FREE or used >= MAX_TREE:
        raise RuntimeError(
            f"Storage budget reached at {root}: {used / GIB:.1f} GiB used; "
            "requires <48 GiB in the trial tree and ≥32 GiB free. Preserve evidence and review storage before resuming."
        )


@contextmanager
def runtime_lane(root, lane):
    global _runtime
    root = root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    with (
        (root / ".runtime.lock").open("a") as gate,
        (root / f".lane-{lane}.lock").open("a") as slot,
    ):
        try:
            fcntl.flock(gate, fcntl.LOCK_SH | fcntl.LOCK_NB)
            fcntl.flock(slot, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError(
                f"Candidate-intake lane {lane} is busy or maintenance is active"
            ) from None
        journal = root / f".lane-{lane}.receipt"
        recover(root, journal)
        check_budget(root)
        _runtime = (root, journal, (gate.fileno(), slot.fileno()))
        previous = signal.getsignal(signal.SIGTERM)

        def terminate(_signum, _frame):
            raise SystemExit(143)

        signal.signal(signal.SIGTERM, terminate)
        try:
            yield
        finally:
            signal.signal(signal.SIGTERM, previous)
            recover(root, journal)
            _runtime = None


def configured_lane():
    lane = os.environ.get("MINEA_INTAKE_LANE", "1")
    if lane not in {"1", "2"}:
        raise ValueError("MINEA_INTAKE_LANE must be 1 or 2")
    return lane


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument(
        "--closed",
        action="store_true",
        required=True,
        help="Confirm that no candidate-intake processes are running",
    )
    root = parser.parse_args().root.resolve(strict=True)
    if root.name != "candidate-intake" or root.parent.name != "run":
        parser.error("expected the run/candidate-intake directory")
    with (root / ".runtime.lock").open("a") as gate:
        try:
            fcntl.flock(gate, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error("a managed trial or another cleanup is active")
        count = 0
        for receipt in root.iterdir():
            if not RECEIPT.fullmatch(receipt.name) or receipt.is_symlink() or not receipt.is_dir():
                continue
            cases = (
                [receipt / case for case in SAIL_CASES]
                if receipt.name.startswith("batch-sable-sail-")
                else [receipt]
            )
            for case in cases:
                if any(
                    (case / name).is_symlink() or (case / name).is_dir() for name in RUNTIME_PATHS
                ):
                    remove_runtime(case)
                    count += 1
        print(f"Pruned restageable runtimes from {count} trial instances; evidence retained.")


if __name__ == "__main__":
    main()
