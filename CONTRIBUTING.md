# Contributing

This is an experimental pack. Work in a fresh instance and keep worlds backed up. Java 21, Python 3.11+ and [packwiz](https://packwiz.infra.link/) are needed for development; client and dedicated-server testing additionally require Minecraft and the matching NeoForge version in `pack/pack.toml`.

`pack/` is the source of truth for the pack, including mod metadata, configuration and future scripts. `server-baseline/` is a separate minimal experiment, not the complete server distribution. `research/` records decisions and evidence; keep existing notices and provenance. Project tools and automation live in this repository, not separate repositories. See [the upstream comparison](docs/upstream-model.md) for layout and packaging decisions.

For a pack change, edit the metadata or add files under `pack/`, run `packwiz refresh` from that directory, then run `python3 tools/check-pack.py` from the repository root. Review the index and manifest diff, including versions, hashes and sides. Coordinate changes to `pack.toml` and `index.toml` with other contributors: refresh rewrites them. Never refresh from a live game directory containing worlds, logs, credentials or downloaded jars.

For experimental client and server builds, follow [the build guide](docs/building.md). Shared game files belong at game-relative paths inside `pack/`; side-specific files belong in `side-overrides/client/` or `side-overrides/server/`. Review the archive contents and distribution terms before sharing.

When KubeJS is actually added, use `pack/kubejs/{startup_scripts,server_scripts,client_scripts,data,assets}` as appropriate; group scripts by mod, use explicit recipe IDs and localization keys, and avoid generated probe data or development dependencies in exports. KubeJS is not yet a declared dependency.

Keep changes focused, describe player-visible effects and test both client and server where relevant. Record versions, configuration, test results, and limitations. Preserve third-party licenses and attribution; adding a download reference does not grant redistribution rights. Contributions to original project source and configuration are under the repository's LGPL-3.0-or-later terms as stated in the README; third-party materials retain their own terms.
