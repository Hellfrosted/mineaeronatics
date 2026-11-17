# Side-specific overrides

Put files at their game-relative paths in `client/` or `server/` below this directory. For example, `client/config/example.toml` installs as `config/example.toml` only in the client archive. Ordinary indexed files under `pack/` remain shared. The builder rejects duplicate destinations, symlinks and JAR overrides. Do not put game installations, generated data, credentials or worlds here. Check the redistribution terms and attribution for every included asset before sharing an archive. This README is not included in builds.

## Artifact files need their own review

`tools/check-pack.py` fails on any `.jar` or `.zip` under this directory, and on any file whose name matches a Modrinth reference. That is deliberate, for two reasons found in a reference pack's published archives ([study](../research/terrafirmagreg-modern.md)): an artifact shipped both as a reference and as bytes ends up with one guarded and one unguarded copy, and an override file carries no project metadata, so nothing ties it to a license. Before adding a binary here, record its exact version, source URL, SHA-256 and applicable terms in this file, or put the material behind the [distribution gate](../docs/distribution-release-gate.md) instead.
