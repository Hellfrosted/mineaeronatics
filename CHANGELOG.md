# Changelog

Pack versioning follows the `version` field in `pack/pack.toml`. Archive hashes for a frozen manifest are recorded in [docs/release-snapshot.md](docs/release-snapshot.md); rebuilds are reproducible for a fixed tree.

## Unreleased

Tooling, server defaults, and mod pin updates. The current manifest differs from the recorded 0.1.0 snapshot.

- `tools/build-pack.py` accepts `--packwiz-sha256` and refuses to build when the Packwiz binary does not match. The recorded digest is in [docs/building.md#packwiz-pin](docs/building.md#packwiz-pin). A pseudo-version names a module revision, not bytes, so the old version-string pin did not make a rebuild reproducible.
- `tools/build-pack.py` and `tools/check-pack.py` now refuse two delivery shapes copied from the TerraFirmaGreg 0.13.18 archives, where they produced unguarded duplicate copies: two references sharing an artifact basename, and a side override whose filename matches a reference. The checker also fails on any `.jar` or `.zip` placed under `side-overrides/`, because an override file carries no project metadata tying it to a license. Neither shape exists in the current tree; the guards are preventive.
- New tests: five for the index checker, four for the builder, and seven for the server default layer.
- `defaultconfigs/` added: partial `*-server.toml` files that the NeoForge loader applies over generated values. Two entries, both verified against the exact JAR comment strings rather than inferred from key names: Create `kinetics.contraptions.maxBlocksMoved` 2048→1024 (deliberate incentive to push large builds onto the physics system, not a performance cap) and Deep Seas `hullStrength.shapeMaxBlocks` 200000→40000 (HYBRID-mode accuracy/performance tradeoff). Rationale and the Create-vs-physics distinction in [defaultconfigs/README.md](defaultconfigs/README.md).
- `tools/build-server-zip.py` added: builds a bootable dedicated-server archive from the server reference list, with the pinned NeoForge installer SHA-256 checked, every server mod verified against its indexed SHA-512 and size, and `server.properties`, `user_jvm_args.txt` and `start.sh`/`start.bat` written. One build reached `Done (12.510s)` from a fresh extract with both defaults applied; evidence in [server-zip-validation.md](server-baseline/evidence/server-zip-validation.md).
- The server `defaultconfigs/` and the server ZIP are new distribution surface. The ZIP embeds third-party JARs, so the [release gate](docs/distribution-release-gate.md) applies to it.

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

Verification for the frozen archive: dedicated-server install, fresh-world boot and clean stop; a headless client joined and placed Joy of Creation and Automated Logistics content; the operator then played that frozen snapshot on the target laptop and reported it good. The current manifest with the two new trials has not been installed or playtested. Untested areas are listed in [pack catalog](docs/pack-catalog-and-work-orders.md#known-issues), including 10–15-player load, shaders in a world, and Automated Logistics route/docking behaviour.

Known startup noise: 16 upstream Create: Connected Dye Depot catalyst loot-table warnings; Aether: Basic Ores is not shipped. See [known issues](docs/pack-catalog-and-work-orders.md#data-warnings-at-startup).

This version is not published. Distribution clearance is still open for the Complementary off-platform wording and other items in [research/distribution-review.md](research/distribution-review.md).
