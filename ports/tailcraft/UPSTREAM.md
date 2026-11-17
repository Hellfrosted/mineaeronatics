# Tailcraft source provenance

This directory is vendored source for the Mineaeronatics repository and should
be tracked there, not as a submodule or an independent nested repository.

- Upstream: https://github.com/RefinedChicken/tailcraft
- Imported revision: `31328bf18bc54f8b42b27efbeb6e23624eea9c80`
- Original reference: https://github.com/tailscale/tailcat-for-minecraft
- Original reference revision: `c561a896f3e48c98bde36b0a810b29f560b074a5`

Local changes port the Fabric implementation to Minecraft 1.21.1 / NeoForge
21.1.266. Preserve upstream license and contributor notices. Implementation,
build instructions, and validation evidence are recorded in
`../../research/w9-tailcraft-port.md`.

Build outputs, caches, native helpers, and test instances belong under the
parent project's ignored `run/w9-tailcraft/` directory. Source files and the
Gradle wrapper belong in version control. The parent-level CI workflow is
`.github/workflows/tailcraft.yml`; Tailcraft does not publish independent
releases from this repository.
