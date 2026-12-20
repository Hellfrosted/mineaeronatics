<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Private Minecraft 1.21.1 / NeoForge pack for Create, Aeronautics, exploration and logistics. Intended Minecraft runtimes: Java 21 and Java 25 ([runtime notes](AGENTS.md#java-runtimes)). Client testing uses a 16 GB heap; 14 GB still stalls during EMI/TMRV reload ([receipt](research/archive/snapshots-2026-12.md#client-smoke-fixes-configs-backported-spellbooks-2026-12-16)).

Client graphics: the 2026-12-20 W-91 restore returned the pre-W-84 shader stack (Iris 1.8.14-beta.1, Colorwheel 1.3.3, Iris Bonk 0.1.5, Euphoria Patcher 1.11.7-r5.10.1 and Enhanced Celestials 2: Shader Support 2.0.0.4) and added Create: Nowheel 2.1.1 after Luxium 2.8.6-pre-alpha was removed for requiring Sodium `0.8.13+mc1.21.1` exactly against the pack's Sodium `0.8.15+mc1.21.1`. Shaders stay optional and off by default: no `shaderPack` is selected, and Complementary Shaders r5.10.1 (by Complementary Development / EminGT) is referenced unmodified through Modrinth's existing system only, under the [Complementary License Agreement 1.8](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt), with the pack author acknowledging responsibility for problems; the pack does not upload or rehost the shader ZIP.

World generation: [Blooming Biosphere](https://modrinth.com/datapack/blooming-biosphere) 1.1.6 (CC-BY-NC-SA-4.0, by limesplatus) is shipped as an unmodified OpenLoader datapack with a local Lithosphere 1.9 terrain-noise merge; Terralith, Geophilic and Terraphilic were removed 2026-12-20.

Quick starts, by mode:

- **Build and install a snapshot:** [Build and install](AGENTS.md#build-and-install-a-private-snapshot) — client Prism instances must add `-XX:-UseBASE64Intrinsics` to the instance JVM arguments and verify it with `-XX:+PrintFlagsFinal -version` (see [runtime notes](AGENTS.md#java-runtimes)).
- **Change the pack and run checks:** [Contributing](AGENTS.md#contributing)

Then, in order:

- [Learn the pack](AGENTS.md#learn-the-pack) — direction, snapshots, sides, pipeline, verification, gate, operation
- [Playtest priorities and known issues](AGENTS.md#pack-catalog-and-work-orders)
- [Research, candidates and test receipts](research/README.md)
- [Changelog](CHANGELOG.md) · [Private archive receipts](docs/release-snapshot.md) · [Tool reference](AGENTS.md#reference)

Pack source and configuration: [LGPL-3.0-or-later](LICENSE). Third-party material retains its own terms. [Publication is blocked](AGENTS.md#distribution-release-gate).
