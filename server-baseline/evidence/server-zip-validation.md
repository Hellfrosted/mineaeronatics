# First bootable server ZIP — 2026-11-17

NeoForge 21.1.266 / Java 21, fresh extraction and operator EULA acceptance. Historical [boot log](server-zip-boot.log): `Done (16.546s)`, zero clients. For current commands use the [build guide](../../docs/building.md).

| Artifact | Contents | SHA-256 |
| --- | --- | --- |
| Server MRPACK | 92 refs, 30 overrides | `3be2d489997aa656b4e6fdeda2235e0c7c4149a9828caa4c1d30d43d3e904842` |
| Server ZIP | 92 mods, 230 entries, 477.9 MB | `0219f68298662d3367dd87375cad280cc27ef02f8fc5764fd7759af46df1cca3` |

The client pack had 114 refs and 30 overrides. The ZIP includes the installed loader/classpath; dropping `libraries/` broke the first build. This historical installer output was not byte-stable across runs.

The loader read both partial [default configs](../../defaultconfigs/README.md) and generated values 1024 (Create) and 40000 (Deep Seas). Towed stayed at the mod default of two ropes per mob. Cross-side and missing optional mixin messages matched earlier runs; see the [known issues](../../docs/pack-catalog-and-work-orders.md#known-issues) for Tectonic. No movement, join or load test.
