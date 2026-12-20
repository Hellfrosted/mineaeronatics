<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Private Minecraft 1.21.1 / NeoForge pack for Create, Aeronautics, exploration and logistics. Intended Minecraft runtimes: Java 21 and Java 25 ([runtime notes](AGENTS.md#java-runtimes)). Client testing uses a 16 GB heap; 14 GB still stalls during EMI/TMRV reload ([receipt](research/archive/snapshots-2026-12.md#client-smoke-fixes-configs-backported-spellbooks-2026-12-16)).

Client graphics: [Luxium: Let there be light](https://www.curseforge.com/minecraft/mc-mods/luxium) 2.8.6-pre-alpha by Vinlanx is pinned as a client-only CurseForge external reference (file `9978520`) and is not bundled or rehosted; its `LICENSE.txt` permits including the official unmodified file in modpacks with credit to Vinlanx and a link to the project page. Luxium requires Sodium and is not compatible with Iris/Oculus, so the pack no longer ships Iris, Complementary Shaders, Iris Bonk, Euphoria Patcher, Colorwheel or Enhanced Celestials 2: Shader Support (removed 2026-12-19).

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
