# Tailcraft 0.1.0: embedded JAR provenance

`vendor/tailcraft/tailcraft-0.1.0-neoforge.1.21.1.jar` is the prebuilt embedded override JAR.
It ships at `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` in both pack MRPACKs and is staged into
`.pakku/overrides/mods/` by `luajit tools/packtools.lua stage-public-inputs`.

- File: 35,753,193 bytes; SHA-256
  `a31f399f136c56ae4512e17983b8dedea5db829829a63f782ce52e46d2ff6f4c`; SHA-512
  `c6bbd8cced42d335244e2237fab81bbc3fad0d3fabbc3f0b97df52472fc28205afe22537745686eea82427a2d36b247b67df4436934e3ef55f101502a45e9e28`.
- Upstream source: <https://github.com/Hellfrosted/tailcraft> at commit
  `be680945b9a825c5acdefc5869bfa8228302623a`, a NeoForge port of
  [RefinedChicken/tailcraft](https://github.com/RefinedChicken/tailcraft) at commit
  `31328bf18bc54f8b42b27efbeb6e23624eea9c80`.
- Mod metadata (`META-INF/neoforge.mods.toml`): `modId="tailcraft"`,
  `version="0.1.0-neoforge.1.21.1"`, license `BSD-3-Clause`.
- License: BSD-3-Clause. The text is tracked at
  [licenses/Tailcraft-BSD-3-Clause.txt](../../licenses/Tailcraft-BSD-3-Clause.txt) and packaged
  in the pack's `mineaeronatics-licenses/` directory. Its bytes are identical (SHA-256
  `733b3ccfb4321e37c2485aeb6b864196235bd33e0e34f244c9c48d9456edc0da`) to
  `META-INF/LICENSE-tailcraft.txt` inside the JAR. The JAR also embeds
  `META-INF/TAILCRAFT-NOTICES.txt` with the bundled Go helper notices (Tailscale and Go runtime
  licenses); the copyright lines retained in the license include Tailscale Inc & contributors
  and Josiah Raymond.
- Contents: 53 entries, including the Tailcraft Java classes/mixins and five platform helper
  binaries under `assets/tailcraft/native/`.

The source build comes from the public Tailcraft repository at the commit above and is not
produced from files tracked here. The prebuilt binary is tracked so a clean clone can build the
pack without first building Tailcraft. `luajit tools/packtools.lua stage-public-inputs` verifies its SHA-256
against `pakku/full-source/overrides.sha256` before staging it. Do not silently replace it with a
different build.
