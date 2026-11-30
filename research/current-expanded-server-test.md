# Corrected ServerCore paths — dedicated boot (2026-11-17)

Minecraft 1.21.1 / NeoForge 21.1.266. Historical Packwiz snapshot with corrected `config/servercore/` paths.

| Input | SHA-256 |
| --- | --- |
| `pack/pack.toml` | `9e805f9f9bf5b427e299f55ec82ccf9a5b4f47dadb3cc9767c96975d787d2777` |
| `pack/index.toml` | `272e58d9b315361f924336dc3207cb6108f1cf1e2ee18042236a2d70572b0348` |
| Client MRPACK (113 refs, 28 overrides) | `b833884f7f9ee8faaf2878d419587afe4edb5202a4cced4bd4e5ca56622b58a7` |
| Server MRPACK (91 refs, 28 overrides) | `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8` |

Fresh `mrpack-install` installed all 91 refs and 28 overrides, including both ServerCore YAML files. Java 21, loopback, one player maximum, view/simulation distance 3. `Done (11.567s)`, `minea-connected` enabled, no Connected catalyst parse errors, save and clean stop. No loot, terrain, flight or capacity check. [Full log](../server-baseline/evidence/current-servercore-path-boot.log), SHA-256 `1074819274128f538786d0a31ed96220cd4138e7d48373c95cb062b8dab190de`. [Tectonic and C2ME warnings](fabric-overlay-comparison.md)

The subsequent TMRV 0.9.4 client export left this server archive byte-identical. [Client install](tmrv-fork-archive-install.md) · [recipe-viewer findings](recipe-viewer-conflict.md)
