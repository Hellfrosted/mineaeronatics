#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(git rev-parse --git-common-dir)/.." && pwd)
export MINEA_ARTIFACT_ROOT="$root"
if [[ "${MINEA_FULL_REPLAY:-}" == 1 && $# == 0 ]]; then
  set -- --full-replay
fi
if (( $# == 0 )); then
  printf '%s\n' 'Routine native intake requires a verified receipt index. Use --row ROW only for diagnostics, or explicitly authorize a full replay.' >&2
  exit 2
fi
python="$root/run/w5-20261117/venv-uv/bin/python"
frozen="$root/run/mod-upgrade-followup.lDr2lj/canonical-0.1.2"
[[ -x "$python" ]] || { printf 'Missing candidate-intake Python environment: %s\n' "$python" >&2; exit 1; }
for archive in pair/client.mrpack pair/server.mrpack server.zip; do
  [[ -r "$frozen/$archive" ]] || { printf 'Missing frozen archive: %s\n' "$frozen/$archive" >&2; exit 1; }
done
exec xvfb-run --auto-servernum --server-args='-screen 0 980x640x24 -nolisten tcp' \
  "$python" .auto/trial.py "$@"
