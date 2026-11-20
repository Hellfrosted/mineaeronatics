# Contributing

This is an experimental pack. Work in a fresh instance and back up worlds before testing. The pack targets Minecraft 1.21.1 and the NeoForge version pinned in the [Pakku lock](research/w10-pakku-slice/full-source/pakku-lock.json).

## Pack changes

- Review changes to `pakku.json`, `pakku-lock.json`, and `export-pins.json` together. Keep exact versions and intentional sides; use the audit to report updates, not to apply them automatically.
- For configuration changes, stage the reviewed private `.pakku/` inputs outside the checkout, retaining shared, client-only and server-only scopes. Update the tracked checksum list for intentional changes and inspect both projected archives. Do not commit private input bytes. Tracked configuration references live under `overrides/config/`; the build reads the reviewed private inputs, not that directory.
- Run lint, the metadata check, and unit tests from the repository root:

  ```sh
  python3 -m pip install ruff==0.17.5
  python3 -m ruff check tools tests
  python3 tools/audit-pakku.py --inventory
  python3 -m unittest discover -s tests -v
  ```

- Describe player-visible effects and test the affected client and server paths. A successful boot does not prove gameplay, terrain, multiplayer, or performance.

See the [build guide](docs/building.md) for artifact commands and the [pack catalog](docs/pack-catalog-and-work-orders.md) for priorities. Keep dated evidence in `research/`; update an existing fact's owner rather than duplicating it. Preserve provenance, notices, and third-party terms. See the [distribution gate](docs/distribution-release-gate.md) before sharing artifacts.

If you add a toolchain or output directory, add its rules to `.gitignore` in the matching section and record the producer in the [version-control hygiene note](docs/version-control-hygiene.md). Do not add machine-specific paths to `.git/info/exclude`; they will not travel with the repository.
