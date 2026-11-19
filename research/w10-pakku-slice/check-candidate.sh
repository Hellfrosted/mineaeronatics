#!/usr/bin/env bash
# Isolated CI rehearsal; never runs Minecraft or reads the active Packwiz pack.
set -euo pipefail
if [[ $# != 4 ]]; then
  echo 'usage: check-candidate.sh SOURCE PAKKU_JAR FROZEN_W5 NEW_OUTPUT' >&2
  exit 2
fi
source_dir=$(realpath "$1")
jar=$(realpath "$2")
w5=$(realpath "$3")
output=$(realpath -m "$4")
repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
tools="$repo/research/w10-pakku-slice"
printf '%s  %s\n' 4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201 "$jar" | sha256sum --check
mkdir -- "$output"
mkdir -- "$output/source"
cp -- "$source_dir/"{pakku.json,pakku-lock.json,export-pins.json} "$output/source/"
cp -a -- "$source_dir/.pakku" "$output/source/"
(cd "$output/source" && java -jar "$jar" export)
shopt -s nullglob
native=("$output/source/build/modrinth/"*.mrpack)
[[ ${#native[@]} == 1 ]]
python3 "$tools/project-exports.py" "$output/source" "${native[0]}" "$output/pair"
python3 "$repo/tools/compare-pack-archives.py" "$w5" "$output/pair"
python3 "$repo/tools/audit-pakku.py" --source "$output/source" --inventory > "$output/audit-inventory.json"
python3 -m unittest discover -s "$repo/tests" -p 'test_*.py'
