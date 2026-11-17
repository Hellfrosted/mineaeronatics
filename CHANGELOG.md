# Changelog

Pack versioning follows the `version` field in `pack/pack.toml`. Archive hashes for a frozen manifest are recorded in [docs/release-snapshot.md](docs/release-snapshot.md); rebuilds are reproducible for a fixed tree.

## 0.1.0 — 2026-11-16

First playable build. Minecraft 1.21.1, NeoForge 21.1.266. The frozen 0.1.0 archive had 33 mods plus one optional shaderpack; the current experimental manifest adds Deep Seas, Tilting Controls, Create: Enchantment Industry and its Dragons Plus dependency.

- Create 6.0.10 with bundled Create: Aeronautics 1.3.2, Sable 2.0.6 and Joy of Creation 1.2.1 (assessed, tested and added with its dependencies).
- The Aether 1.5.10 and Iron's Spells and Spellbooks. Aether: Basic Ores was removed because it is ARR and its Create 6 recipes do not parse.
- EMI, TMRV, EMI Ores, EMIffect, EMI++ and EMI Recipe Sharing; no JEI.
- Tectonic, Lithostitched and Sparse Structures world generation.
- Create: Connected, Automated Logistics (load-tested trial), OpenLoader and Prickle.
- Staged Create Deep Seas 3.4.8 (beta) and Create: Tilting Controls 0.9.0 as experimental trials; neither has runtime approval.
- Added Create: Enchantment Industry 2.5.4b and required Create: Dragons Plus 1.11.9; runtime and balance testing remain pending.
- Sodium, Iris, Lithium, FerriteCore, ModernFix, ServerCore and Spark; optional Complementary Reimagined with matching Euphoria Patches, shaders off by default.
- Reference-only downloads: the pack links pinned Modrinth files and bundles no mod JARs.

Verification for the frozen archive: dedicated-server install, fresh-world boot and clean stop; a headless client joined and placed Joy of Creation and Automated Logistics content; the operator then played that frozen snapshot on the target laptop and reported it good. The current manifest with the two new trials has not been installed or playtested. Untested areas are listed in [docs/known-issues.md](docs/known-issues.md), including 10–15-player load, shaders in a world, and Automated Logistics route/docking behaviour.

Known startup noise: 16 upstream Create: Connected Dye Depot catalyst loot-table warnings; Aether: Basic Ores is not shipped. See [known issues](docs/known-issues.md#data-warnings-at-startup).

This version is not published. Distribution clearance is still open for the Complementary off-platform wording and other items in [research/distribution-review.md](research/distribution-review.md).
