# Pinned Packwiz build

`tools/build-pack.py` accepts `--packwiz-sha256` and refuses to run when the binary at
`--packwiz` does not match. Pin the bytes, not just the version string: a pseudo-version
such as `v0.0.0-20261014010756-170b22d78595` names a module revision, not an artifact, and
the module proxy does not promise that `go install` reproduces the same bytes later.

This mirrors the vendored-jar pin used by the TerraFirmaGreg build (see
[the study](../research/terrafirmagreg-modern.md)). Unlike that project we do not commit
the binary; we record its digest and check it at build time.

## Recorded digest

Builds on 2026-11-17 used a local `packwiz` installed from
`github.com/packwiz/packwiz@v0.0.0-20261014010756-170b22d78595`:

```
SHA-256  468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3
```

That digest was produced on this machine's Linux amd64 install and is the value CI or a
release run should pass. A binary built for another platform, or from a different
revision, has a different digest by design — do not reuse this value there. Record the
digest alongside each archive hash in [the release snapshot](release-snapshot.md) when a
run is used as evidence, so the tool is as reproducible as the output.

Verify a candidate binary before trusting it:

```sh
sha256sum "$(go env GOPATH)/bin/packwiz"
```

## Usage

```sh
python3 tools/build-pack.py \
  --packwiz "$(go env GOPATH)/bin/packwiz" \
  --packwiz-sha256 468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3 \
  --output /path/to/build-output
```

Omitting `--packwiz-sha256` keeps the previous behaviour and is acceptable for local
iteration. Any build whose archives are recorded as evidence should pass it.
