"""Helpers shared by the tool tests. Not a test module itself."""
import os
from pathlib import Path


def varying_clock_env(directory):
    """Environment for a subprocess whose wall clock keeps moving across processes.

    A build that stamps archive members with `time.time()` or `time.gmtime()` then
    differs between two otherwise identical runs, so a reproducibility test using
    this environment fails on the regression instead of depending on luck. The tick
    counter lives in a file, because each build is its own process.
    """
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    counter = directory / 'ticks'
    (directory / 'sitecustomize.py').write_text(
        'import pathlib, time as _time\n'
        f'COUNTER = pathlib.Path({str(counter)!r})\n'
        '_real_gmtime, _real_localtime = _time.gmtime, _time.localtime\n'
        'def _tick():\n'
        '    count = int(COUNTER.read_text()) if COUNTER.exists() else 0\n'
        '    COUNTER.write_text(str(count + 1))\n'
        '    return 1_600_000_000 + count * 61\n'
        'def _time_():\n'
        '    return _tick()\n'
        'def _gmtime(seconds=None):\n'
        '    return _real_gmtime(_tick() if seconds is None else seconds)\n'
        'def _localtime(seconds=None):\n'
        '    return _real_localtime(_tick() if seconds is None else seconds)\n'
        '_time.time = _time_\n'
        '_time.gmtime = _gmtime\n'
        '_time.localtime = _localtime\n')
    env = dict(os.environ)
    env['PYTHONPATH'] = str(directory)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    return env
