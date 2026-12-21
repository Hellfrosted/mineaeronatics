<img src="assets/icon.svg" width="64" height="64" alt="">

# Mineaeronatics

Private Minecraft 1.21.1 / NeoForge pack for Create, Aeronautics, exploration and logistics.
Java 21 and Java 25 are supported ([runtime and server safety](AGENTS.md#runtime-and-server-safety)).
Client testing uses a 16 GB heap; 14 GB stalls during EMI/TMRV reload.

Shaders stay optional and off by default (no `shaderPack` selected). Complementary Shaders r5.10.1
(by Complementary Development / EminGT) is referenced unmodified through Modrinth's existing
system only, under the
[Complementary License Agreement 1.8](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt);
the pack author acknowledges responsibility for problems, and the pack does not upload or rehost
the shader ZIP.

World generation: [Blooming Biosphere](https://modrinth.com/datapack/blooming-biosphere) 1.1.6
(CC-BY-NC-SA-4.0, by limesplatus) is shipped unmodified as an OpenLoader datapack; the copied
Lithosphere 1.9 terrain-noise merge pack was removed (W-74).

**Start here**

- **Build and install a snapshot:** [Build and install](AGENTS.md#build-and-install-a-private-snapshot)
  — client Prism instances must add `-XX:-UseBASE64Intrinsics` and verify it; see
  [runtime and server safety](AGENTS.md#runtime-and-server-safety).
- **Run a dedicated server:** [server install guide](SERVER-INSTALL.md) — manual, reference-based
  steps (official NeoForge 21.1.266 installer, hash-verified server mod references, pack
  overrides); no bundled server archive.
- **Change the pack and run checks:** [Verification and evidence](AGENTS.md#verification-and-evidence).
- **Agent guide:** [AGENTS.md](AGENTS.md) — direction, pipeline, sides, gates and tools.
- **Reference:** [research reference data](research/README.md) · [tool reference](AGENTS.md#reference)
  · [open work and known issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order).

Pack source and configuration: [LGPL-3.0-or-later](LICENSE). Third-party material retains its
own terms; required credits and the draft listing terms block are in
[licenses/CREDITS-AND-TERMS.md](licenses/CREDITS-AND-TERMS.md) and provenance notices in
[licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md).
[Publication is blocked](AGENTS.md#distribution-gate).
