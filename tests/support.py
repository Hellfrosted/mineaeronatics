"""Helpers shared by the archive tests."""
import time
from unittest.mock import patch


def wall_clock(timestamp):
    localtime, gmtime = time.localtime, time.gmtime
    return patch.multiple(
        time,
        time=lambda: timestamp,
        localtime=lambda seconds=None: localtime(timestamp if seconds is None else seconds),
        gmtime=lambda seconds=None: gmtime(timestamp if seconds is None else seconds),
    )
