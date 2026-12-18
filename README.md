<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Private Minecraft 1.21.1 / NeoForge pack for Create, Aeronautics, exploration and logistics. Intended Minecraft runtimes: Java 21 and Java 25 ([runtime notes](AGENTS.md#java-runtimes)). Client testing uses a 16 GB heap; 14 GB still stalls during EMI/TMRV reload ([receipt](research/archive/snapshots-2026-12.md#client-smoke-fixes-configs-backported-spellbooks-2026-12-16)).

Quick starts, by mode:

- **Build and install a snapshot:** [Build and install](AGENTS.md#build-and-install-a-private-snapshot) — client Prism instances must add `-XX:-UseBASE64Intrinsics` to the instance JVM arguments and verify it with `-XX:+PrintFlagsFinal -version` (see [runtime notes](AGENTS.md#java-runtimes)).
- **Change the pack and run checks:** [Contributing](AGENTS.md#contributing)

Then, in order:

- [Learn the pack](AGENTS.md#learn-the-pack) — direction, snapshots, sides, pipeline, verification, gate, operation
- [Playtest priorities and known issues](AGENTS.md#pack-catalog-and-work-orders)
- [Research, candidates and test receipts](research/README.md)
- [Changelog](CHANGELOG.md) · [Private archive receipts](docs/release-snapshot.md) · [Tool reference](AGENTS.md#reference)

Pack source and configuration: [LGPL-3.0-or-later](LICENSE). Third-party material retains its own terms. [Publication is blocked](AGENTS.md#distribution-release-gate).
