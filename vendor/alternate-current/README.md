# Alternate Current 1.9.0: Mineaeronatics compatibility patch

The bundled override JAR is `alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar`: Alternate
Current 1.9.0 for NeoForge `21.0.0-beta+`, MIT, with one metadata fix.

- Upstream project: https://modrinth.com/mod/alternate-current
- Upstream JAR: https://cdn.modrinth.com/data/r0v8vy1s/versions/PCNyL6v4/alternate_current-mc1.21-1.9.0.jar
- Upstream SHA-512: `e7715d92987ad902f316ae657558a58e647b4f076d6962e6ac5b6bdb802755f1a37c2380b69002ce930b29dc02fe96989d41818462f7bc236c4ad709b0842480`
- Upstream issues: https://github.com/SpaceWalkerRS/alternate-current/issues

The `neoforge-mc1.21-1.9.0` release declares `minecraft [1.21,1.21.1)`, excluding the 1.21.1
patch release. That is a metadata upper-bound error for this 1.21.1 pack, not evidence that the
implementation is incompatible. The bundled JAR changes **only** that dependency bound to
`[1.21,1.21.2)`; all mod classes, mixins, resources and other metadata are byte-identical.

- Patched SHA-512: `7733097eb34cfddd5935e84072e8cb7455e43fd3508aa0f32fd51f19cedc1f3cd9da05ecb65180b5c255b5b17015d0d1a8a27a25c186e96834fcceb147d85b49`
- Patched SHA-256: `dce99f55b2bba74bd4a5dca33943ce0a8f4361818ba35498f8df24f9f8be06b4`

MIT permission notice: upstream declares `license="MIT"` in mod metadata; the exact upstream
`LICENSE` from the `1.21` branch is included alongside the JAR (Copyright (c) 2022 Space Walker),
also as [Alternate-Current-MIT.txt](../../licenses/Alternate-Current-MIT.txt).

This directory is the tracked origin and patch record for the bundled JAR. The tracked copied
and adapted data is published under the owner's 2026-12-29 confirmation of permission. Do not
silently replace it with a different upstream build.
