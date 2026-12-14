#!/usr/bin/env bash
# Read-only private witness inputs; output must be a new local directory.
set -euo pipefail
private=$(realpath "$1")
reviewed=$(cd -- "$(dirname -- "$0")/full-source" && pwd)
output=$(realpath -m "$2")
mkdir -- "$output"
cp -- "$reviewed/"{pakku.json,pakku-lock.json,export-pins.json} "$output/"
while IFS= read -r line || [[ -n $line ]]; do
  path=${line:66}
  [[ "$path" == .pakku/* && "$path" != *..* && -f "$private/$path" ]]
  install -D -- "$private/$path" "$output/$path"
done < "$reviewed/overrides.sha256"
(cd "$output" && sha256sum --check --strict "$reviewed/overrides.sha256")
