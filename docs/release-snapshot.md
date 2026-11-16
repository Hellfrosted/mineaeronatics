# Release snapshot and frozen-archive gate

Snapshot 2026-11-16. This records the exact manifest state, the archives built from it, and what has and has not been tested. It supersedes the per-stage archive hashes in [client archive check](../research/client-mrpack-check.md) and [server validation](../server-baseline/evidence/mrpack-server-validation.md) for release purposes.

## Snapshot

- Minecraft 1.21.1, NeoForge 21.1.266, pack format `packwiz:1.1.0`, pack version `0.1.0-dev`.
- 34 mod references plus one shaderpack reference; 38 indexed files (34 mod metadata, 1 shader metadata, 3 config overrides). `create-aeronautics-automated-logistics` 0.7.0 is a load-tested trial, not an approved balance decision.
- `pack/index.toml` SHA-256 `cebe2640fdad2101c043b9c5a66e2e4635f3aa2144c98b4c63d631cfc6ddb6a0`; `pack/pack.toml` SHA-256 `59a8a030346c96145aa009d24c92a9bc200a7e8c2a0d3307ce6eb8f6b412cfb4`.
- Built with Packwiz revision `v0.0.0-20261014010756-170b22d78595` through `tools/build-pack.py`; every indexed file matched its index hash before the build.

| Archive | References | SHA-256 | SHA-512 |
| --- | --- | --- | --- |
| `client.mrpack` | 35 (34 mods + 1 shader) | `46fe74e96408640da54ad4df864e5f0afefa3b333a3ba5e2ef2aa1b2540776ce` | `727a50d9cafb1d2725d62b846761e4515ca493df5e1f7754e173a5c502b20a904aadee152755324f7b248ffca94351975a3c900615d683b6caa115e4fba81dd5` |
| `server.mrpack` | 28 (28 mods, no shader) | `be6aa6a5db3b33644549e85c37095a547f66d1c5fbdceeb3c7d63acbad2f17c6` | `255480873b0ed05118fd0144834f5845667252a011d0ba102f6f256b1d0f5b38b84516ffa85592ea1eefff80e491a101d384e30e0d5b761c37386ada76c461a8` |

A rebuild of an earlier edit of this tree produced byte-identical archives to the ones used in the corresponding runs, so the builder's output is reproducible for a fixed tree.

## Gate result

`server.mrpack` was installed with `mrpack-install` into an empty directory, including NeoForge 21.1.266. All 28 mod files and the eight overrides matched the archive. A fresh world booted to `Done (11.150s)` with exactly the 24 known data warnings and no new ERROR-level lines. A headless client joined over loopback, and in that session:

- all six `create_aeronautics_automated_logistics` blocks (airship station, Simurail station, vehicle transponder, logistics terminal, drive module, advanced transponder) placed successfully with `setblock`;
- giving `joc:seeker` completed the `joc:root` advancement, confirmed by `advancement grant PackTest only joc:root` replying "Couldn't grant advancement [Seek the Truth] to PackTest as they already have it";
- the server saved all dimensions and stopped cleanly.

Evidence: [server log](../server-baseline/evidence/frozen-server-gate2.log), [client log](../server-baseline/evidence/frozen-client-gate2.log). The same gate was also run on the previous 33-mod tree, where a fresh install booted to `Done (14.138s)` with the same 24 warnings; that result is superseded by this one.

Not verified by this gate: a signed-in account, real GPU rendering, shaders enabled, flight and moving-ship behaviour, Automated Logistics route recording, docking, cargo transfer or unloaded travel, machine operation under player interaction, 10–15-player load, and any client installation other than the agent-machine test instance. Human playtest is the last step.

## Indexed files

| File | SHA-256 |
| --- | --- |
| `config/create_connected-common.toml` | `784622c3f8e97e2d0bd21e2a26c060b8c52106f48d5da0324269a8e16e4dcdb0` |
| `config/sparsestructures.json5` | `37c235a91036e782e58ab0df6114607a5ef8aaf73f24a684a0bb2f46f20b5bdc` |
| `config/tectonic.json` | `a7443647c138621222c10d43ffd8a75a9415da63cdea40a4f020592acaa8409f` |
| `mods/aether-basic-ores.pw.toml` | `5d09be98d5fac1a4b0ee18e98c67efeb1c60105723fb165108e6abc23d418e06` |
| `mods/aether.pw.toml` | `cc3f6e6e8f1838d16e47cce9241e32176279673efb1438ff4451ccffa9579b14` |
| `mods/create-aeronautics-automated-logistics.pw.toml` | `39c088076ac598ef07bb287d525160504cb3f6aad61931a45beecd7cf4d9b7c2` |
| `mods/create-aeronautics.pw.toml` | `3b8895369640b2a52d3e05f7186185ba6798e44d513f11c5427a0fe9c16769e9` |
| `mods/create-connected.pw.toml` | `6ac362d60bc8b13e03a5b6b9cdf9c7676f65d3e89e87c66f18514e7ee164cdb0` |
| `mods/create.pw.toml` | `dcaf5f2e28db0b9a127d0167456832341045ddc9aec058c3d9fcf53f618d2404` |
| `mods/curios.pw.toml` | `36debf7653e95a855b4fedacc19027cf2e01960fc0b6d55ef2ffbffbcb455690` |
| `mods/emi-ores.pw.toml` | `f2cbcb3d01017133313e1594cb89f052923592b7fa0c78eb9b6d09fb6e03bfb5` |
| `mods/emi-recipe-sharing.pw.toml` | `220997281fd28da6a21ded3b3092a1426922bb4fbc4d2960fb686c1b761f64c4` |
| `mods/emi.pw.toml` | `67bb77eae0b644960be3b1074178ceb5d54facbb42f326981b9d94625238a54a` |
| `mods/emiffect.pw.toml` | `b53c40130b7c2f91237cf62480877414296fbea3525f2c824351c0c07f136ddb` |
| `mods/emixx.pw.toml` | `4a36c2ae2b91369b7c15b42c5090c36def29400a2917fdaefefdadbcfa31f9f2` |
| `mods/euphoria-patches.pw.toml` | `a245469cf91e7f3c8aec3b0f5ad3d79b1846ac0696543f892b426faea5f91cab` |
| `mods/ferrite-core.pw.toml` | `73360e397134d238ee8fd21d33fd7f9275e9441f74f8f1b6ed92278877c0b9f1` |
| `mods/geckolib.pw.toml` | `35779b39ddc06059ec483b33de2ecfdc3adb95c0a49e69b6701fb0024827e2f5` |
| `mods/iris.pw.toml` | `db1c1e6382878b78e994dba1b9026935f8d1c5ca685c89d2437858e0a0dcab58` |
| `mods/irons-lib.pw.toml` | `8941da7290825037921249274369a39440567f667df2eead412cf54423168f7e` |
| `mods/irons-spells-n-spellbooks.pw.toml` | `4623bbc102dd3b7648a96569a1ab49b868774d46355b305ac40c4c79ad1c74e2` |
| `mods/joy-of-creation.pw.toml` | `89d53fff09bae84652cd165471afaaa8b1b4eeb63462439f48e7878f5d67648b` |
| `mods/kotlin-for-forge.pw.toml` | `52be2f8af37fa9a10f817b3a676e56c9cdf33a3632048d8e922312878244b794` |
| `mods/lithium.pw.toml` | `51e129832b04acd57da470fc41725bad5e101b6a6b1d4901fd8ea7a92b14e13d` |
| `mods/lithostitched.pw.toml` | `c0611d8448bc043f372a008a435e14aa238ba8fca52fd1d79634424576ea9e12` |
| `mods/modernfix.pw.toml` | `ef65836e005bd42a0f40df30a94eba1ad7ee5ed3194b11eafbeadc64edb44252` |
| `mods/open-loader.pw.toml` | `904c4adb3f8087a2c5381efd5d210183484934540372a5c839ab4790325e5cff` |
| `mods/owo-lib.pw.toml` | `6514f98b34602b789fc2dbcafe7a67468d1c94d74965a0142a79b7ab23628a9a` |
| `mods/playeranimator.pw.toml` | `93284ca7f2f23f0bb76d42b797cabf2aea1914ee9825bec82bf6ffe4c60dda0d` |
| `mods/prickle.pw.toml` | `c99c5bac469e8d6ece5aae80f08635e3bbb8367f0c586b6288573c725faefe69` |
| `mods/sable.pw.toml` | `fadb5c9cfe145e51992894fe57209fc8f1696ef892ee9702a24c6205f042e9b2` |
| `mods/servercore.pw.toml` | `860d3b3e2c407980ece69e51896fb5e2e1ffcdb63b6956d440f331cf73777c83` |
| `mods/sodium.pw.toml` | `2a001cdb3d5ac4970d422914083c27380eba8ebd40dfd435754fe6566ba78beb` |
| `mods/spark.pw.toml` | `593fa7b30ab016aa45be07bd6bef3a9f160ed0f24689850d60bf84995d69b843` |
| `mods/sparsestructures.pw.toml` | `993b4e4970e1a5ef2fe7c6712212f57a84dcf8b31d4b6863540b6395c4f9ce09` |
| `mods/tectonic.pw.toml` | `dd46fad79cf33a00123be0a74c73581da72cd98503ef23822a624a08f4b10ff2` |
| `mods/tmrv.pw.toml` | `40f7d1c072b54e11492e7774835901d4f5d757b01cac54947657695f580afd3a` |
| `shaderpacks/complementary-reimagined.pw.toml` | `75d1d2488a0c332a9a58af7e57f980a1b006c02b3a1c580fbd50443088e4eab0` |
