# Changelog

Pack versioning follows the `version` field in the [Pakku manifest](research/w10-pakku-slice/full-source/pakku.json). Archive hashes for frozen builds are recorded in [docs/release-snapshot.md](docs/release-snapshot.md); rebuilds are reproducible for a fixed tree and toolchain.

## Unreleased

Pakku is now the authoritative builder. The Packwiz-oriented `tools/build-pack.py` and `tools/check-pack.py` described in older entries have been retired; their guards are superseded by [`build-pakku.sh`](tools/build-pakku.sh), [`project-exports.py`](research/w10-pakku-slice/project-exports.py), [`audit-pakku.py`](tools/audit-pakku.py) and [`audit-versions.py`](tools/audit-versions.py).

- **W10 cutover:** exact client/server MRPACK parity, dedicated runtime, GitHub-hosted CI and private Prism first acquisition passed for the cutover snapshot. See [Pakku cutover evidence](research/w10-pakku-cutover-20261119.md).
- **Pins:** Create: Geology 6.0.2 and TFMG Community Edition 1.3.3a are pinned on both sides with a shared recipe-fix datapack; `diegesis-api` and `handson-delight` are pinned. Earlier W4 promotions (Another Furniture, Create Train Lights, Sound of Steam, Copycats+) are pinned for private playtest. See [W3 combined trial](research/w3-tfmg-geology-combined-trial.md) and the [pack catalog](docs/pack-catalog-and-work-orders.md).
- **Single-player sides:** Geophilic, C2ME, Chunksmith, Fast Async Backups and Immersive Optimization are configured `BOTH` instead of inheriting their provider's `SERVER` default. A client archive must carry server-environment mods so they run on the integrated server in single-player; `servercore` was already handled this way. All 144 manifest projects now use exact pins (`update_strategy: NONE`).
- **Server ZIP:** [`build-server-zip.py`](tools/build-server-zip.py) builds a bootable dedicated-server archive from the projected server MRPACK with pinned installer and per-mod hashes. The native Pakku ServerPack output is discarded.
- **Server defaults:** partial `*-server.toml` files in [`defaultconfigs/`](defaultconfigs/README.md) lower Create's contraption limit to 1,024 blocks and Deep Seas' HYBRID threshold to 40,000. Rationale and the Create-vs-physics distinction are recorded in that README. The server ZIP embeds third-party JARs, so the [release gate](docs/distribution-release-gate.md) still applies.
- **Research:** the [2026-11-22 reconsideration](research/candidate-reconsideration-2026-11-22.md) records dispositions for 647 candidates; its [ledger](research/candidate-reconsideration-ledger-2026-11-22.csv) is authoritative. An `ADD` is permission to stage a trial, not a baseline pin.

Verification for the latest rebuild is indexed in [docs/release-snapshot.md](docs/release-snapshot.md). A successful boot does not prove gameplay, terrain, multiplayer or performance.

## 0.1.0 — 2026-11-16

First playable build. Minecraft 1.21.1, NeoForge 21.1.266. The frozen 0.1.0 archive had 33 mods plus one optional shaderpack; the experimental manifest at that time added Deep Seas, Tilting Controls, Create: Enchantment Industry and its Dragons Plus dependency.

- Create 6.0.10 with bundled Create: Aeronautics 1.3.2, Sable 2.0.6 and Joy of Creation 1.2.1 (assessed, tested and added with its dependencies).
- The Aether 1.5.10 and Iron's Spells and Spellbooks. Aether: Basic Ores was removed because it is ARR and its Create 6 recipes do not parse.
- EMI, TMRV, EMI Ores, EMIffect, EMI++ and EMI Recipe Sharing; no JEI.
- Tectonic, Lithostitched and Sparse Structures world generation.
- Create: Connected, Automated Logistics (load-tested trial), OpenLoader and Prickle.
- Staged Create Deep Seas 3.4.8 (beta) and Create: Tilting Controls 0.9.0 as experimental trials; neither had runtime approval in this snapshot.
- Added Create: Enchantment Industry 2.5.4b and required Create: Dragons Plus 1.11.9; runtime and balance testing remained pending.
- Sodium, Iris, Lithium, FerriteCore, ModernFix, ServerCore and Spark; optional Complementary Reimagined with matching Euphoria Patches, shaders off by default.
- Reference-only downloads: the pack links pinned Modrinth files and bundles no mod JARs.

Verification for the frozen archive: dedicated-server install, fresh-world boot and clean stop; a headless client joined and placed Joy of Creation and Automated Logistics content; the operator then played that frozen snapshot on the target laptop and reported it good. The manifest with the two new trials was not installed or playtested in this snapshot. Untested areas were listed in the pack catalog, including 10–15-player load, shaders in a world, and Automated Logistics route/docking behaviour.

Known startup noise: 16 upstream Create: Connected Dye Depot catalyst loot-table warnings; Aether: Basic Ores is not shipped. See [known issues](docs/pack-catalog-and-work-orders.md#known-issues).

This version is not published. Distribution clearance is still open for the Complementary off-platform wording and other items in [research/distribution-review.md](research/distribution-review.md).
