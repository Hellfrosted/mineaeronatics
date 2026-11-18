# Contributing

This is an experimental pack. Work in a fresh instance and back up worlds before testing. The pack targets Minecraft 1.21.1 and the NeoForge version pinned in `pack/pack.toml`.

## Pack changes

- `pack/` is the source of truth for shared files, mod metadata, and pins. Put side-only game files under `side-overrides/client/` or `side-overrides/server/`; keep partial server defaults in `defaultconfigs/`.
- After changing Packwiz metadata or indexed files, run `packwiz refresh` from `pack/`, then review the index and manifest diff. Coordinate changes to `pack.toml` and `index.toml`; refresh rewrites them. Never refresh from a live game directory.
- Run lint, the metadata check, and unit tests from the repository root:

  ```sh
  python3 -m pip install ruff==0.17.5
  python3 -m ruff check tools tests
  python3 tools/check-pack.py
  python3 -m unittest discover -s tests -v
  ```

- Describe player-visible effects and test the affected client and server paths. A successful boot does not prove gameplay, terrain, multiplayer, or performance.

See the [build guide](docs/building.md) for artifact commands and the [pack catalog](docs/pack-catalog-and-work-orders.md) for priorities. Keep dated evidence in `research/`; update an existing fact's owner rather than duplicating it. Preserve provenance, notices, and third-party terms. See the [distribution gate](docs/distribution-release-gate.md) before sharing artifacts.
