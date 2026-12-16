#!/usr/bin/env bash
# Build only the canonical private candidate MRPACK pair, never native exports.
set -euo pipefail
if [[ $# != 3 ]]; then
  echo 'usage: build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT' >&2
  exit 2
fi
candidate=$(cd -- "$(dirname -- "$0")/../pakku" && pwd)
private=$(realpath -e -- "$1")
jar=$(realpath -e -- "$2")
output=$3
mkdir -p -- "$(dirname -- "$output")"
output=$(cd -- "$(dirname -- "$output")" && pwd)/$(basename -- "$output")
if [[ -e "$output" || -L "$output" ]]; then
  printf 'Output already exists: %s\n' "$output" >&2
  exit 2
fi
printf '%s  %s\n' 4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201 "$jar" | sha256sum --check
python3 "$(dirname -- "$0")/validate-pack.py"
scratch=$(mktemp -d -- "$(dirname -- "$output")/.pakku-build.XXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
bash "$candidate/stage-private-inputs.sh" "$private" "$scratch/source"
geology_fixes="$candidate/../overrides/openloader/minea-geology-fixes"
openloader_packs="$scratch/source/.pakku/overrides/config/openloader/packs"
mkdir -p -- "$openloader_packs"
cp -R -T -- "$geology_fixes" "$openloader_packs/minea-geology-fixes"
# The native serverpack download is unused: build-server-zip.py uses the projected server.mrpack.
(cd "$scratch/source" && java -jar "$jar" export --no-server)
shopt -s nullglob
native=("$scratch/source/build/modrinth/"*.mrpack)
if [[ ${#native[@]} != 1 ]]; then
  echo 'Expected exactly one native Pakku Modrinth export' >&2
  exit 1
fi
python3 "$candidate/project-exports.py" "$scratch/source" "${native[0]}" "$scratch/pair"
mv -T --no-clobber -- "$scratch/pair" "$output"
if [[ -d "$scratch/pair" ]]; then
  printf 'Output appeared during build: %s\n' "$output" >&2
  exit 2
fi
