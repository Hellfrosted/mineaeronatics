#!/usr/bin/env bash
# Build the canonical client/server MRPACK pair from staged Pakku inputs, never native exports.
set -euo pipefail
if [[ $# != 3 && $# != 4 ]] || [[ ${4:-} != '' && ${4:-} != --modrinth-target ]]; then
  echo 'usage: build-pakku.sh STAGED_INPUTS PAKKU_JAR NEW_OUTPUT [--modrinth-target]' >&2
  exit 2
fi
candidate=$(cd -- "$(dirname -- "$0")/../pakku" && pwd)
staged=$(realpath -e -- "$1")
jar=$(realpath -e -- "$2")
output=$3
mkdir -p -- "$(dirname -- "$output")"
output=$(cd -- "$(dirname -- "$output")" && pwd)/$(basename -- "$output")
if [[ -e "$output" || -L "$output" ]]; then
  printf 'Output already exists: %s\n' "$output" >&2
  exit 2
fi
# Pakku 1.5.0 is the pinned build tool.
printf '%s  %s\n' 4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201 "$jar" | sha256sum --check
python3 "$(dirname -- "$0")/validate-pack.py"
scratch=$(mktemp -d -- "$(dirname -- "$output")/.pakku-build.XXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
bash "$candidate/stage-private-inputs.sh" "$staged" "$scratch/source"
# Only the projected pair is used: the native export is the input, never a release artifact.
(cd "$scratch/source" && java -jar "$jar" export --no-server)
shopt -s nullglob
native=("$scratch/source/build/modrinth/"*.mrpack)
if [[ ${#native[@]} != 1 ]]; then
  echo 'Expected exactly one native Pakku Modrinth export' >&2
  exit 1
fi
if [[ ${4:-} == --modrinth-target ]]; then
  python3 "$candidate/project-exports.py" "$scratch/source" "${native[0]}" "$scratch/pair" --modrinth-target
else
  python3 "$candidate/project-exports.py" "$scratch/source" "${native[0]}" "$scratch/pair"
fi
mv -T --no-clobber -- "$scratch/pair" "$output"
if [[ -d "$scratch/pair" ]]; then
  printf 'Output appeared during build: %s\n' "$output" >&2
  exit 2
fi
