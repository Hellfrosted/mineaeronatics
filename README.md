<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

A work-in-progress Minecraft 1.21.1 NeoForge multiplayer pack centered on Create and Create: Aeronautics. It is a first playable build: agent-machine tested, then human-playtested on 2026-11-16 with the operator reporting it good. Content candidates are still being evaluated, so it is not a release.

- [Project direction and acceptance criteria](docs/design.md)
- [Frozen manifest snapshot and archive hashes](docs/release-snapshot.md)
- [Changelog](CHANGELOG.md)
- [Known issues and untested areas](docs/known-issues.md)
- [Evaluation ledger](research/ledger.md)
- [Candidate intake inventory](research/candidates.csv)
- [Experimental packwiz manifest](pack/pack.toml)
- [Research notes](research/)
- [Pastebin candidate list](research/pastebin-kp0rVbiX.txt)

Mod candidate research began with the [Hammer modpack](https://modrinth.com/modpack/hammer/version/1.20.1%2B1.21.1.neoforge); this project is independently maintained and does not include its files or configuration. Do not install this repository into an existing world as-is.

The current manifest is a pinned 117-mod experimental set plus one shaderpack: Create 6.0.10 and bundled Aeronautics 1.3.2, Sable, Sable-based Joy of Creation, Aether, Deep Aether and Iron's Spells, EMI/TMRV, world generation, optimizations, storage, economy, audio, comfort and utility mods. The expanded list is intentionally experimental: runtime boot and interaction testing still determine which candidates remain. See the [ledger](research/ledger.md), [promotion audit](research/candidate-promotion-audit.md), [100-mod expansion](research/expansion-batch-100.md) and [known issues](docs/known-issues.md). ScalableLux is excluded because the inspected Sable 2.0.6 metadata declares it incompatible.

Original pack source and configuration contributions are licensed under [LGPL-3.0-or-later](LICENSE), following the requested TerraFirmaGreg Modern model. Third-party mods, assets, shaders and other materials retain their own licenses and distribution terms; the pack license does not grant rights to them.
