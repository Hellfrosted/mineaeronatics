<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Private Minecraft 1.21.1 / NeoForge pack for Create, Aeronautics, exploration and logistics.
Java 21 and Java 25 are supported ([runtime and server safety](AGENTS.md#runtime-and-server-safety)).
Client testing uses a 16 GB heap; 14 GB stalls during EMI/TMRV reload.

Client graphics: shaders stay optional and off by default — no `shaderPack` is selected.
Iris 1.8.14-beta.1, Colorwheel 1.3.3, Iris Bonk 0.1.5, Euphoria Patcher 1.11.7-r5.10.1 and
Enhanced Celestials 2: Shader Support 2.0.0.4 ship alongside Sodium 0.8.15 and Create: Nowheel
2.1.1. Complementary Shaders r5.10.1 (by Complementary Development / EminGT) is referenced
unmodified through Modrinth's existing system only, under the
[Complementary License Agreement 1.8](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt),
with the pack author acknowledging responsibility for problems; the pack does not upload or
rehost the shader ZIP.

World generation: [Blooming Biosphere](https://modrinth.com/datapack/blooming-biosphere) 1.1.6
(CC-BY-NC-SA-4.0, by limesplatus) is shipped as an unmodified OpenLoader datapack with a local
Lithosphere 1.9 terrain-noise merge.

Quick starts:

- **Build and install a snapshot:** [Build and install](AGENTS.md#build-and-install-a-private-snapshot)
  — client Prism instances must add `-XX:-UseBASE64Intrinsics` to the instance JVM arguments
  and verify it with `-XX:+PrintFlagsFinal -version` (see
  [runtime and server safety](AGENTS.md#runtime-and-server-safety)).
- **Change the pack and run checks:** [Verification and evidence](AGENTS.md#verification-and-evidence)

Reference:

- [Agent guide](AGENTS.md) — direction, pipeline, sides, verification, gates, tools
- [Open work and known issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order)
- [Research reference data](research/README.md) · [Tool reference](AGENTS.md#reference)

Pack source and configuration: [LGPL-3.0-or-later](LICENSE). Third-party material retains its
own terms. [Publication is blocked](AGENTS.md#distribution-gate).
