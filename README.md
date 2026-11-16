<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

A work-in-progress Minecraft 1.21.1 NeoForge multiplayer pack centered on Create and Create: Aeronautics. It is a first playable, agent-machine-tested build, not a release: content candidates are still being evaluated and no human playtest has happened.

- [Project direction and acceptance criteria](docs/design.md)
- [Frozen manifest snapshot and archive hashes](docs/release-snapshot.md)
- [Known issues and untested areas](docs/known-issues.md)
- [Evaluation ledger](research/ledger.md)
- [Candidate intake inventory](research/candidates.csv)
- [Experimental packwiz manifest](pack/pack.toml)
- [Research notes](research/)
- [Hammer base manifest](research/hammer-modrinth.index.json)
- [Pastebin candidate list](research/pastebin-kp0rVbiX.txt)

The designated Hammer release is a client optimization pack, not a server pack. Versions, dependencies, distribution permissions, configurations, and server/client separation must be resolved before release. Do not install this repository into an existing world as-is.

The current manifest is a pinned 34-mod core plus one shaderpack: Create 6.0.10 and bundled Aeronautics 1.3.2, Sable, Sable-based Joy of Creation, Aether and Iron's Spells, EMI/TMRV, world generation, optimizations and optional shaders. Automated Logistics is present as a load-tested trial; combat, flight-control, exploration and storage candidates are still pending evaluation. See the ledger and [known issues](docs/known-issues.md). ScalableLux is excluded because the inspected Sable 2.0.6 metadata declares it incompatible.

Original pack source and configuration contributions are licensed under [LGPL-3.0-or-later](LICENSE), following the requested TerraFirmaGreg Modern model. Third-party mods, assets, shaders and other materials retain their own licenses and distribution terms; the pack license does not grant rights to them.
