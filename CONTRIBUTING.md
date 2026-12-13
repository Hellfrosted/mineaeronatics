# Contributing

Assumes the [build guide](docs/building.md). Concepts: [Sides and overrides](docs/learn.md#sides-and-overrides), [Verification and evidence](docs/learn.md#verification-and-evidence).

- Review the [Pakku manifest, lock, export exceptions and checksums](research/w10-pakku-slice/full-source/) together. Fix inputs, not generated archives. [`audit-pakku.py`](docs/reference.md#audit-pakku.py) reports Modrinth drift without changing pins.
- Stage intentional override changes on the correct [side](docs/learn.md#sides-and-overrides), refresh their checksums, and inspect both exports.
- Keep private inputs, credentials, saves and build outputs out of Git. Put shared ignore rules in [.gitignore](.gitignore), not local excludes; follow [.gitattributes](.gitattributes) for line endings. Preserve notices and provenance.

## Run the fence

From the repository root, using the Ruff version pinned in [CI](.github/workflows/validate.yml):

```sh
python3 tools/check.py --self-test
python3 tools/check.py
```

Search official docs, issues and source for exact errors and pinned versions. Read maintainer follow-ups and distinguish upstream findings from local results. Test the affected client or server in a fresh instance on the agent machine; reserve the user's workstation for final human playtesting. Boot does not prove gameplay, terrain, multiplayer or performance — [why](docs/learn.md#verification-and-evidence).

## Record evidence

Capture evidence with [`receipt.py`](docs/reference.md#receipt.py):

```sh
python3 tools/receipt.py --label "claim" -- COMMAND
```

Keep the command, exit code, output, versions, artifact hashes and environment in a dated [research record](research/README.md). Keep facts where they are maintained; link instead of copying them.
