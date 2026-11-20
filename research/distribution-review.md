# Distribution and licensing review

Snapshot: 2026-11-16; frozen pack `index.toml` SHA-256 `cebe2640fdad2101c043b9c5a66e2e4635f3aa2144c98b4c63d631cfc6ddb6a0` (see [release snapshot](../docs/release-snapshot.md)). The live pack is being edited, so rerun this review for any other index. This records evidence and release conditions, not a determination that every possible distribution is authorized.

## Scope and platform rights

All 34 indexed project entries in this snapshot resolve to listed Modrinth versions whose version API returns the exact URL and SHA-512 in the snapshot metadata. The 33 mods and one shader below are **references** in the built `.mrpack`, not files bundled into it. The URLs remain external dependencies and may disappear or change status. Project license fields are current, project-level labels, not verified historical license grants for the exact binary. See each linked version for the exact download and the corresponding project API for its reported license. Recheck releases and hashes before publishing.

Modrinth's [permission checklist](https://support.modrinth.com/en/articles/8797527-obtaining-modpack-permissions) states that a specific file hosted on Modrinth may be used in a **Modrinth modpack** under the platform's author grant. Its [terms](https://modrinth.com/legal/terms) and [content rules](https://modrinth.com/legal/rules) set conditions on the service and make uploaders responsible for rights. This does not establish a general right to rehost binaries or distribute them through another service. Verify the separate terms of any destination and do not transfer or bundle JARs or the shader ZIP without appropriate rights. A manifest link is not a blanket copyright grant. No external publication or permission requests were made in this review.

## Project records

License names below are labels returned by Modrinth's project API on the snapshot date; project authors may reserve assets or apply additional terms. `ARR` is All Rights Reserved. Each version link identifies the specific referenced file; the project API link is the source of the reported label.

| Indexed item and pinned Modrinth version | Project license field | Side |
| --- | --- | --- |
| [The Aether](https://modrinth.com/project/YhmgMVyu/version/K5X5qMwG) | [custom: Custom](https://api.modrinth.com/v2/project/YhmgMVyu) | both |
| [Create Aeronautics](https://modrinth.com/project/oWaK0Q19/version/44pLdPGg) | [custom: Simulated-Project-License](https://api.modrinth.com/v2/project/oWaK0Q19) | both |
| [Create Aeronautics: Automated Logistics](https://modrinth.com/project/73ZXeRfx/version/ESwTkggq) | [MIT](https://api.modrinth.com/v2/project/73ZXeRfx), corroborated by the source repository's MIT [LICENSE.txt](https://github.com/sprocketaudio/Create-Aeronautics-Automated-Logistics/blob/main/LICENSE.txt). The 0.7.0 jar's `neoforge.mods.toml` says "All Rights Reserved" because it is the unedited MDK template; the pack references the Modrinth file and bundles none of it, so no redistribution occurs. Keep the MIT notice with any copy. | both |
| [Create: Connected](https://modrinth.com/project/Vg5TIO6d/version/Xe7EqzfQ) | [AGPL-3.0-or-later](https://api.modrinth.com/v2/project/Vg5TIO6d) | both |
| [Create](https://modrinth.com/project/LNytGWDc/version/UjX6dr61) | [custom: Create-Mod-License](https://api.modrinth.com/v2/project/LNytGWDc) | both |
| [Curios API](https://modrinth.com/project/vvuO3ImH/version/yohfFbgD) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/vvuO3ImH) | both |
| [EMI Ores](https://modrinth.com/project/sG4TqDb8/version/V2MXZKsX) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/sG4TqDb8) | both |
| [EMI Recipe Sharing (EMIRS)](https://modrinth.com/project/hAwuJJg9/version/1ZPkYzR8) | [MIT](https://api.modrinth.com/v2/project/hAwuJJg9) | both |
| [EMI](https://modrinth.com/project/fRiHVvU7/version/5sIPA1To) | [MIT](https://api.modrinth.com/v2/project/fRiHVvU7) | both |
| [EMIffect](https://modrinth.com/project/705gWllI/version/S6Q6duUj) | [MIT](https://api.modrinth.com/v2/project/705gWllI) | client |
| [EMI++](https://modrinth.com/project/AWMWYMwC/version/AwvnugPB) | [MIT](https://api.modrinth.com/v2/project/AWMWYMwC) | client |
| [Euphoria Patches](https://modrinth.com/project/4H6sumDB/version/QMsRXtSJ) | [MPL-2.0](https://api.modrinth.com/v2/project/4H6sumDB) | client |
| [FerriteCore](https://modrinth.com/project/uXXizFIs/version/x7kQWVju) | [MIT](https://api.modrinth.com/v2/project/uXXizFIs) | both |
| [Geckolib](https://modrinth.com/project/8BmcQJ2H/version/Grwn5rUB) | [MIT](https://api.modrinth.com/v2/project/8BmcQJ2H) | both |
| [Iris Shaders](https://modrinth.com/project/YL57xq9U/version/KduFYu4t) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/YL57xq9U) | client |
| [Iron's Lib](https://modrinth.com/project/9nfaJPtX/version/dgH7P81J) | [ARR](https://api.modrinth.com/v2/project/9nfaJPtX) | both |
| [Iron's Spells 'n Spellbooks](https://modrinth.com/project/s4OWxYQQ/version/slKLosTb) | [ARR](https://api.modrinth.com/v2/project/s4OWxYQQ) | both |
| [Aeronautics: Joy of Creation](https://modrinth.com/project/9hwV1OSS/version/Z7bLLekT) | [GPL-3.0-or-later](https://api.modrinth.com/v2/project/9hwV1OSS) | both |
| [Kotlin for Forge](https://modrinth.com/project/ordsPcFz/version/9ZlVvei8) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/ordsPcFz) | both |
| [Lithium](https://modrinth.com/project/gvQqBUqZ/version/DDUrRVCA) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/gvQqBUqZ) | both |
| [Lithostitched](https://modrinth.com/project/XaDC71GB/version/cZu4cHY3) | [MIT](https://api.modrinth.com/v2/project/XaDC71GB) | both |
| [ModernFix](https://modrinth.com/project/nmDcB62a/version/ZDZENbHH) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/nmDcB62a) | both |
| [oωo (owo-lib)](https://modrinth.com/project/ccKDOlHs/version/wbdHEItB) | [MIT](https://api.modrinth.com/v2/project/ccKDOlHs) | both |
| [playerAnimator](https://modrinth.com/project/gedNE4y2/version/HJZB6bmA) | [MIT](https://api.modrinth.com/v2/project/gedNE4y2) | both |
| [Open Loader](https://modrinth.com/project/KwWsINvD/version/Szobbnyh) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/KwWsINvD) | both |
| [Prickle](https://modrinth.com/project/aaRl8GiW/version/EE1FHDyD) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/aaRl8GiW) | both |
| [Sable](https://modrinth.com/project/T9PomCSv/version/fg9dTRz9) | [custom: PolyForm-Shield-License-1.0.0](https://api.modrinth.com/v2/project/T9PomCSv) | both |
| [ServerCore](https://modrinth.com/project/4WWQxlQP/version/6N9hXiRa) | [MIT](https://api.modrinth.com/v2/project/4WWQxlQP) | both |
| [Sodium](https://modrinth.com/project/AANobbMI/version/uMOpc5uV) | [custom: Polyform-Shield-1.0.0](https://api.modrinth.com/v2/project/AANobbMI) | client |
| [spark](https://modrinth.com/project/l6YH9Als/version/v5qtqRQi) | [GPL-3.0-only](https://api.modrinth.com/v2/project/l6YH9Als) | both |
| [Sparse Structures](https://modrinth.com/project/qwvI41y9/version/MoJZpi20) | [MIT](https://api.modrinth.com/v2/project/qwvI41y9) | both |
| [Tectonic](https://modrinth.com/project/lWDHr9jE/version/n4iyW7aB) | [MIT](https://api.modrinth.com/v2/project/lWDHr9jE) | both |
| [TooManyRecipeViewers](https://modrinth.com/project/yFypjcfd/version/pEhG9g9P) | [custom: OSL-3.0](https://api.modrinth.com/v2/project/yFypjcfd) | client |
| [Complementary Shaders - Reimagined](https://modrinth.com/project/HVnmMxH1/version/Bqen1mJX) | [custom: Custom](https://api.modrinth.com/v2/project/HVnmMxH1) | client |

## Special restrictions and remaining decisions

- **Complementary Reimagined:** the exact referenced r5.9.3 ZIP was downloaded for inspection; its SHA-512 matched the snapshot record and its embedded `License.txt` is Complementary License Agreement 1.7. The [author's text](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt) permits unmodified inclusion in a modpack under conditions: use the existing Modrinth or CurseForge systems, no direct upload of the shader file, author acknowledgement of responsibility for resulting problems, and visible credit in the modpack description if enabled by default. Do not bundle or directly host the ZIP. Determine whether distribution of a reference-only `.mrpack` outside those platforms meets the author's wording before off-platform sharing; obtain clarification if needed. Keep the shader disabled by default unless the credit requirement and intended user experience are met. License 1.7 explicitly applies to copies containing that version of the license, not automatically to other shader releases.
- **Create and Create Aeronautics:** their currently linked upstream source licenses reserve assets while licensing code under MIT. See [Create](https://github.com/Creators-of-Create/Create/blob/HEAD/LICENSE.md) and [Simulated Project](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md). The respective binary releases have not been matched to source revisions in this audit. Neither MIT code terms nor the repository's LGPL grant authorizes republishing their assets.
- **The Aether**, **Sable**, **Sodium**, and **TooManyRecipeViewers** use custom or nonstandard license labels in platform metadata; **Iron's Lib** and **Iron's Spells 'n Spellbooks** are marked ARR. Platform-hosted inclusion and other forms of redistribution must be assessed separately. The project licenses are linked via each API record above. Preserve source notices and satisfy license obligations if any actual binaries or derivative material are distributed.
- The Joy of Creation project is labeled GPL-3.0-or-later by Modrinth. That label does not convert the separately distributed modpack or other mods to that license; any binary redistribution still needs its own applicable GPL compliance and source/notice review.

## Included overrides

The index contains three shared non-metafile overrides: `config/create_connected-common.toml`, `config/sparsestructures.json5`, and `config/tectonic.json`. The [configuration notes](../docs/pack-catalog-and-work-orders.md#configuration) describe their changes. The exact pinned artifacts were downloaded and checked against their SHA-512; their generated strings or template correspond to the checked-in overrides. [Override notices](../licenses/OVERRIDE-NOTICES.md) document the exact artifact and source evidence, preserved license texts, and unresolved coverage and provenance questions. In particular, Sparse Structures' 1.21.1 binary includes an MIT notice while a 1.21.5 v3.0 source tag with the same template has a CC0 root license; that tag is not proven to be the binary's source; Create: Connected's binary calls itself AGPL v3 whereas Modrinth says AGPL-3.0-or-later; Tectonic's binary labels itself MIT but no license-named file was found. The builder includes the recorded notices and license texts in newly built archives; exact notice/source obligations remain to be decided before release. No client or server override files are present in this snapshot; the `side-overrides/README.md` is documentation and is not exported. Re-audit new overrides, artwork, scripts and third-party copied material when introduced.

Before a release, compare the actual archive manifest and override files to this snapshot; review exact-version licenses and bundled/nested assets, include any required credits and notices, and verify target-host policy and any user-facing distribution mechanism separately. Do not infer permission to rehost from a successful build or download.
