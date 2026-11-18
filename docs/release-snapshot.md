# Release snapshot and frozen-archive gate

## Latest expanded local verification (not a release freeze)

The current private-development manifest was rebuilt on 2026-11-17. `pack.toml` SHA-256: `ca7f950d5f42687a785f78abd179d9ca7b4b1fb7388948410a9ac790425d0753`; index SHA-256: `7841590708571643c170afc8d82ba4b8491b8b7b810800822d0cef601d8e8f3f`; client archive SHA-256: `78858f2d1453df638490a69667cc271990e4eecbc456bf704d7ebb4eea5a2eef`; server archive SHA-256: `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8`. The server archive is byte-identical to the corrected-path archive that reached `Done (11.567s)` and stopped cleanly; the current client archive installed and reached the first-run welcome screen, but no world was opened. See the [server test record](../research/current-expanded-server-test.md) and [current archive install](../research/tmrv-fork-archive-install.md). Tectonic issue #377 classifies the matching `tectonic:config` warning as harmless; terrain behavior remains a separate check. C2ME client-module discovery errors are nonfatal; pack-specific performance value remains unmeasured.

This result does not designate a stable release candidate. Rights and publication path for the TMRV fork, Iron's Spells cauldron recipe coverage, terrain/config comparison, C2ME benchmark decision, multiplayer gameplay, and target-scale performance tests remain open.

## Earlier post-change local test (superseded)

The subsequent working manifest removed the actual JEI and MezzConfig entries and moved the Connected loot overrides into an OpenLoader datapack. Its `pack.toml` SHA-256 is `d640965fc1454ab935dd8a9201a3beec3a2559ee53f7b2edb9a97bbe6ed41b2d` and its index SHA-256 is `9340416adf40b70437b73d4a3afbadbcfae4afc353622963b1a25f522f547e0b` (139 indexed files). The exact server archive was installed, hash-checked, booted and stopped on the agent machine; the moved datapack loaded and the 16 Connected loot errors disappeared. See [post-change server test](../research/postchange-server-test.md).

The [working snapshot inventory](../research/working-snapshot-9340416a.json) records the individual indexed files, referenced artifacts and local builder/notice inputs. It is a hash-checked record of this experimental state, not an immutable freeze; any subsequent input change requires a new inventory and test.

This state was **not a release candidate**. The staged original TMRV advertises a synthetic JEI version below optional dependency ranges in selected mods; the expanded server reported a Tectonic/Fabric overlay error and C2ME client-class warnings. The newer TMRV fork has now passed a local client world test, but its distribution path and exact recipe coverage remain open. The earlier 140-file capture immediately below is historical, not the current manifest.

## Historical 140-file working-tree capture (superseded)

The 2026-11-16 working tree was captured in [manifest-snapshot-2026-11-16.json](../research/manifest-snapshot-2026-11-16.json): 140 indexed files, including 118 mod metadata entries, one shader metadata entry, five configs and 16 data files. Its pack and index hashes are preserved in the JSON, which records indexed-file and external-artifact hashes. It is an **uncommitted historical capture**, not a release approval, an immutable lock, or evidence that this expanded set passed a runtime gate. Recheck hashes before building; any later edit invalidates the capture.

This historical capture included JEI alongside TMRV and placed adapted Connected data files at the game root. The newer manifest removes actual JEI and relocates the Connected data into an OpenLoader pack; current test and release blockers are documented above.

Snapshot 2026-11-16. This records the exact pre-promotion manifest state, its archives, and what was tested. It is now historical: the current manifest removes Aether: Basic Ores and adds Deep Seas and Tilting Controls as experimental trials; its hashes are not current. See the [candidate promotion audit](../research/candidate-promotion-audit.md). This snapshot supersedes the older per-stage archive hashes in [client archive check](../research/client-mrpack-check.md) and [server validation](../server-baseline/evidence/mrpack-server-validation.md) only for the manifest it records.

## Snapshot

- Minecraft 1.21.1, NeoForge 21.1.266, pack format `packwiz:1.1.0`, pack version `0.1.0`.
- 33 mod references plus one shaderpack reference; 37 indexed files (33 mod metadata, 1 shader metadata, 3 config overrides). `create-aeronautics-automated-logistics` 0.7.0 is a load-tested trial, not an approved balance decision. Aether: Basic Ores is intentionally absent.
- `pack/index.toml` SHA-256 `2a964a3a5b74a924c9eaf69aef96617df74736f355ccba27636dab2aa6be6595`; `pack/pack.toml` SHA-256 `e5e945b7d53fc108a3a24dc6a55cf5da18440c53ec32bde6d578de2f7de25c97`.
- Built with Packwiz revision `v0.0.0-20261014010756-170b22d78595` through `tools/build-pack.py`; every indexed file matched its index hash before the build.

| Archive | References | SHA-256 | SHA-512 |
| --- | --- | --- | --- |
| `client.mrpack` | 34 (33 mods + 1 shader) | `a8b2a287bc21944d3f4e871bc9dba2ad1e83e770d91720b82f3e42bf68d6269d` | `314bf5dd45ef4af413e233f3c8d25f3b6d7106f2a0f7ec25cf38d479f75be7b9fd41b0bb864185feef5ff4df78062f4e5ad1ac398b503cc712d265631c9d4323` |
| `server.mrpack` | 27 (27 mods, no shader) | `6c87aee24756b1f093ef2fb587341a62b6d357d1b250961d469c3bfdc3e57844` | `01e30ee93ec2993e63ee35b67c7b6c71d5851bf0647313204963c0880b706e6505b6a700799fedabb53ef1299fa2995d648fcdc15c2768ec3732ca61dae50718` |

These archives were rebuilt when the pack version changed from `0.1.0-dev` to `0.1.0`. Apart from `versionId` in `modrinth.index.json`, every entry is byte-identical to the archives that were installed, booted and joined in the gate below; the manifest, file list, hashes and overrides are unchanged. The earlier tested archives had client SHA-256 `46fe74e9…76ce` and server SHA-256 `be6aa6a5…17c6`.

## Historical promoted manifest export (superseded 2026-11-17)

This capture described an intermediate expanded export. Its pack/index hash and archive status are superseded by the latest exact hashes in the [2026-11-17 test record](../research/current-expanded-server-test.md) and [machine-readable inventory](../research/agent-machine-test-snapshot-2026-11-17.json).

The pinned Packwiz revision exported client and server archives successfully after the Deep Seas 3.4.8 and Tilting Controls 0.9.0 trials were staged, followed by the approved Aeronautics addon batch and exact ServerCore-generated config overrides:

| Archive | References | Overrides | SHA-256 | SHA-512 |
| --- | --- | --- | --- | --- |
| `client.mrpack` | 115 references (114 mods + 1 shader) | 10 | export verified in `/tmp/mineaeronatics-build-approved` | not recorded |
| `server.mrpack` | 94 mods | 10 | export verified in `/tmp/mineaeronatics-build-approved` | not recorded |

These are export-only results from the 2026-11-16 snapshot. At that time the archives had not been installed, booted, or playtested, and the previous runtime gate below did not cover these additions. The agent machine was then reported to have Java 25 only, while NeoForge 21.1.266 requires Java 21 for the runtime gate. That environment observation was superseded on 2026-11-17, when Java 21 was available and used for the later expanded server test above.

## Gate result

The previous frozen archive was installed with `mrpack-install` into an empty directory, including NeoForge 21.1.266. All 28 mod files and the eight overrides matched that archive. A fresh world booted to `Done (11.150s)` with the historical 24 known data warnings and no new ERROR-level lines. After removing Aether: Basic Ores, the updated manifest was rebuilt but not reinstalled or booted in this historical gate. Deep Seas and Tilting Controls were also staged later and were outside its scope; the separate current-archive W3 probe is recorded below.

- the earlier frozen-archive gate accepted `setblock` for all six Automated Logistics IDs: `airship_station`, `train_station`, `ship_transponder`, `logistics_terminal`, `drive_module`, and `advanced_transponder` (see [frozen server log](../server-baseline/evidence/frozen-server-gate2.log));
- giving `joc:seeker` completed the `joc:root` advancement, confirmed by `advancement grant PackTest only joc:root` replying "Couldn't grant advancement [Seek the Truth] to PackTest as they already have it";
- the server saved all dimensions and stopped cleanly.

Evidence: [server log](../server-baseline/evidence/frozen-server-gate2.log), [client log](../server-baseline/evidence/frozen-client-gate2.log). The same gate was also run on the previous 33-mod tree, where a fresh install booted to `Done (14.138s)` with the same 24 warnings; that result is superseded by this one.

Not verified by this gate: the current archive's install/boot after the manifest change, a signed-in account, real GPU rendering, shaders enabled, flight and moving-ship behaviour, Automated Logistics route recording, docking, cargo transfer or unloaded travel, machine operation under player interaction, 10–15-player load, and any client installation other than the agent-machine test instance. The previous frozen snapshot received a human playtest; the current snapshot needs a repeat before publication — see [known issues](pack-catalog-and-work-orders.md#playtest-status).

## Current W3 registration probe (2026-11-17)

A separate W3 probe on the current server archive (`cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8`) reached `Done (5.481s)` in a fresh disposable world and confirmed the six block IDs above at known coordinates. See the [probe record](../research/w3-current-feature-probes.md) and [full log](../server-baseline/evidence/w3-current-automated-logistics-probe.log). This confirms registration and presence only, not player placement, station UI, routes, cargo, docking, chunk tickets, or performance.

## Indexed files

| File | SHA-256 |
| --- | --- |
| `config/create_connected-common.toml` | `784622c3f8e97e2d0bd21e2a26c060b8c52106f48d5da0324269a8e16e4dcdb0` |
| `config/sparsestructures.json5` | `37c235a91036e782e58ab0df6114607a5ef8aaf73f24a684a0bb2f46f20b5bdc` |
| `config/tectonic.json` | `a7443647c138621222c10d43ffd8a75a9415da63cdea40a4f020592acaa8409f` |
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
