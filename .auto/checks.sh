#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  '')
    python3 -m unittest discover -s .auto -p test_receipt_cleanup.py
    root=$(cd "$(git rev-parse --git-common-dir)/.." && pwd)
    export MINEA_ARTIFACT_ROOT="$root"
    if [ -x "$root/run/w5-20261117/venv-uv/bin/python" ]; then
      "$root/run/w5-20261117/venv-uv/bin/python" -m unittest discover -s .auto -p test_trial_receipt.py
    else
      echo "skip test_trial_receipt (intake venv not present)"
    fi
    exit 0
    ;;
  --groups) ;;
  *) printf 'Usage: %s [--groups]\n' "$0" >&2; exit 2 ;;
esac
root=$(cd "$(git rev-parse --git-common-dir)/.." && pwd)
export MINEA_ARTIFACT_ROOT="$root"
for batch in offroad_batch sail_batch; do
  xvfb-run --auto-servernum --server-args='-screen 0 980x640x24 -nolisten tcp' \
    "$root/run/w5-20261117/venv-uv/bin/python" ".auto/$batch.py"
done
