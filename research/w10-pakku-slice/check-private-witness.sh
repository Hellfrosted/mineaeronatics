#!/usr/bin/env bash
# W10 frozen-snapshot gate. Nothing is uploaded; all writes go to fresh scratch.
set -euo pipefail
if [[ $# != 4 ]]; then
  echo 'usage: check-private-witness.sh WITNESS PAKKU_JAR NEW_OUTPUT SERVER_JAVA' >&2
  exit 2
fi
witness=$(realpath "$1")
jar=$(realpath "$2")
output=$(realpath -m "$3")
server_java=$(realpath "$4")
here=$(cd -- "$(dirname -- "$0")" && pwd)
frozen="$witness/frozen"

# Fail before staging or export if private inputs or the known toolchain are missing.
python3 --version | grep -Fx 'Python 3.13.5'
java -version 2>&1 | grep -F 'openjdk version "25.0.5"'
"$server_java" -version 2>&1 | grep -F 'openjdk version "21.0.13"'
(
  cd "$frozen"
  sha256sum --check --strict <<'EOF'
c524e2eefb3a19738c665aed17e3c1bee72a04fc1f26975da1fdce90bd1664ba  client.mrpack
4fd70567565d8eb8129b0e95db3dfd094cfd4af0c2611d88f752288db966accf  server.mrpack
d04807773e501f1de9e79f305fb9a8a50213eecdff184786558f57345718a557  server.zip
EOF
)
repo=$(cd -- "$here/../.." && pwd)
mkdir -- "$output"
python3 "$repo/tools/audit-pakku.py" --inventory > "$output/audit-inventory.json"
python3 -m unittest discover -s "$repo/tests" -p 'test_*.py'
for attempt in build-1 build-2; do
  dir="$output/$attempt"
  mkdir -- "$dir"
  bash "$repo/tools/build-pakku.sh" "$witness/overrides" "$jar" "$dir/pair"
  python3 "$repo/tools/compare-pack-archives.py" "$frozen" "$dir/pair"
  python3 "$repo/tools/build-server-zip.py" \
    --source "$dir/pair/server.mrpack" --output "$dir/server.zip" --java "$server_java"
  cmp "$frozen/server.zip" "$dir/server.zip"
done
for archive in client.mrpack server.mrpack; do
  cmp "$output/build-1/pair/$archive" "$output/build-2/pair/$archive"
done
sha256sum "$output/build-1/pair/"*.mrpack "$output/build-1/server.zip"
echo 'Frozen W5 parity and independent canonical rebuild checks passed'
