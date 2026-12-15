# Distribution (consolidated 2026-12-14)

Merged verbatim from the dated source files listed per section; each section heading is the source file's original title. Consolidation commit: see `research/README.md` layout note.


## Distribution and licensing review

_Source: `research/distribution-review.md` (pre-consolidation path)._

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


## Distribution channel evidence: hosted packs and direct downloads

_Source: `research/distribution-platform-scope.md` (pre-consolidation path)._

Reviewed 2026-11-16 for the provisional [expanded inventory](distribution-expanded-inventory.md), index SHA-256 `9340416adf40b70437b73d4a3afbadbcfae4afc353622963b1a25f522f547e0b`. The live index matched that digest during this check, but this is not a designated frozen snapshot or release approval. The [release gate](../docs/distribution-release-gate.md) remains blocked.

The maintainers of [3D Skin Layers](https://github.com/tr7zw/3d-Skin-Layers) and [EntityCulling](https://github.com/tr7zw/EntityCulling) explicitly permit use in Modrinth- or CurseForge-hosted modpacks in their current READMEs, while prohibiting JAR redistribution elsewhere. This is narrower evidence than a general permission for an independent update feed. The exact pinned JARs contain protective licenses, as recorded in the expanded inventory; current README statements do not replace review of those exact-version terms or determine whether a particular off-platform reference-only distribution is authorized. Keep off-platform treatment gated pending a version- and channel-specific decision; do not mirror their JARs based on the hosted-pack statement.

Modrinth's [permission guidance](https://support.modrinth.com/en/articles/8797527-obtaining-modpack-permissions) describes a grant for Modrinth modpacks and separately emphasizes creators' wishes and applicable licenses. Its [sharing guide](https://support.modrinth.com/en/articles/8797522-sharing-modpacks) describes distributing `.mrpack` files from other hosts, but a guide to a technical sharing method is not proof that every referenced project permits that use. In particular, platform-hosted inclusion, distributing a reference-only archive from a third-party host, hosting snapshot metadata and overrides, and mirroring mod binaries are different facts requiring review. Do not treat one platform's packaging mechanics as a grant for another channel.

The [Supplementaries Team License v1.5](https://github.com/MehVahdJukaar/Supplementaries-Team-License/blob/main/LICENSE.md) permits modpack use under conditions including an unmodified copy obtained from the authors' sources and no direct bundling. The expanded inventory records that the pinned Moonlight JAR contains v1.5 and pinned Supplementaries contains v1.6; the online v1.5 text must not be substituted for the exact v1.6 artifact. Confirm the source, exact text, commercial-use restrictions and chosen delivery method before release. No rights holders were contacted.

A further exact-artifact recheck on 2026-11-16 downloaded the pins recorded in the expanded inventory and verified their SHA-512 values. The embedded Protective License texts in 3D Skin Layers 1.11.4 and EntityCulling 1.12.1 were byte-identical (SHA-256 `0e054ee82bb6043aef310490d783e8376f4ae57968ab215ef656620bd7cb5f56`) and include noncommercial restrictions. The pinned Complementary r5.9.3 `License.txt` is version 1.7 and matched the [upstream text](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt) after CRLF normalization (normalized SHA-256 `580918e9032ff0355706d33493d014db14ede5704d8f3a5911cc9b6d08b75b4e`). This comparison did not identify an explicit off-platform reference-only grant; the channel gate above remains open.

The exact Moonlight 3.8.3 and Supplementaries 4.1.1 JARs were independently rechecked against their recorded SHA-512 pins. Their embedded Supplementaries Team License versions are 1.5 and 1.6 respectively; both describe modpack use subject to unmodified official-source files without direct bundling. [Moonlight's Modrinth project metadata](https://api.modrinth.com/v2/project/twkfQtEc) labels the project LGPL with an additional clause, but its [linked author license](https://github.com/MehVahdJukaar/Moonlight/blob/1.20/license.md) is Supplementaries Team License 1.4. These conflicting versioned records do not establish which terms govern every intended distribution; review the exact artifact and channel before release.

A 2026-11-17 check independently downloaded the exact pinned Sable 2.0.6, Sodium 0.8.13 and bundled Create Aeronautics 1.3.2 artifacts and verified their SHA-512 pins in the [expanded inventory](distribution-expanded-inventory.md). Sable and Sodium embed PolyForm Shield 1.0.0; its distribution grant has permitted-purpose and noncompete conditions and a notice-or-license-URL requirement. Their outer license files have SHA-256 `80ee7a573d585da44a6b993274071240470d2645922fff9f37910418b34fb836` and `67530f8e9adfcc5d2e9d72b804500cebb7472ff84c34a6729a80a2a9be901ee6`, respectively. No Required Notice lines were found in those license files; this was not an audit of all files or nested libraries. The inspected JARs contain three and five nested JARs, respectively. The Aeronautics bundle's embedded license reserves specified component assets and applies MIT terms to other files, consistent with its [author's source license](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md); it contains the three component JARs. These observations do not establish permission to mirror the bundles or settle nested components' terms. Evaluate the actual channel, artifacts, notices and independent nested rights before distributing them.

A limited nested-JAR inspection found Apache-2.0 and PolyForm license texts in Sable's Rapier component, an MIT notice for its companion, and LGPL v3 text in Veil. Sodium's nested Sodium JAR contains PolyForm text, while four nested Fabric API JARs had no license-named entry; absence of such a file does not determine their terms. The three bundled Aeronautics component JARs each contain the same license overview. This is inventory evidence, not a complete review of nested files, attribution or source obligations.


## Expanded override provenance and distribution review

_Source: `research/expanded-override-rights.md` (pre-consolidation path)._

Observed 2026-11-16 against the then-live `pack/index.toml` SHA-256 `9340416adf40b70437b73d4a3afbadbcfae4afc353622963b1a25f522f547e0b`. The pack is changing and this is not a release freeze or a determination that distribution is authorized. Recheck the designated release index and all corresponding archive entries. The ServerCore files were subsequently moved to their expected config paths; the corrected-path archive was installed and booted on 2026-11-17, confirming startup with the files present but not verifying individual setting behavior. The later TMRV metadata change updates the current index but does not change these overrides; see the [current archive record](#tmrv-fork-private-development-archive-install). This review covers the ServerCore configuration and Connected-only OpenLoader datapack; other overrides and referenced projects need their own review.

## ServerCore configuration

At the corrected-path index `272e58d9b315361f924336dc3207cb6108f1cf1e2ee18042236a2d70572b0348`, `overrides/config/servercore/optimizations.yml` is byte-identical to the generated baseline (SHA-256 `63ba7034fdf1f45f1b40798d3212f8d838f7c299fbe5795075fbafe1e2265192`). `overrides/config/servercore/config.yml` hashes to `40f372c6850e476c5d4d4230ee767eab2da22664da56554ab11240add2f31d9e`, while the generated baseline hashes to `76cf82ca6868ca3e7f81f593d33326bed67b538dd5da3ca60bd87d13685e9f5c`; comparison shows only two trailing blank lines removed. The earlier index used the byte-identical baseline at a flat path. The earlier captured index used flat filenames, which did not match ServerCore's expected directory layout. The [configuration notes](../docs/pack-catalog-and-work-orders.md#configuration) describe those as generated defaults. The exact [ServerCore NeoForge 1.5.19 version record](https://api.modrinth.com/v2/version/6N9hXiRa) supplies the same URL and SHA-512 as the local metadata; I downloaded the JAR and independently verified SHA-512 `55b97df4cc46f52db85b96487188d73c62d511229d98859991c115414c5f1ab37f2f40a0f2edb5692220aa94d6c48b392b0a2d8593b3c3381b1fcbde2a728c8f`. Its `MainConfig.class` and `OptimizationConfig.class` contain comment strings reproduced in these configuration files, and its `META-INF/neoforge.mods.toml` identifies MIT and author Wesley1808. There is no license-named file in the outer JAR; embedded libraries were not reviewed for distribution because the mod is a reference, not a bundled override.

The upstream [README at commit `5ffab9c18b5da9992a732db67dd362259e5acf91`](https://github.com/Wesley1808/ServerCore/blob/5ffab9c18b5da9992a732db67dd362259e5acf91/README.md) describes a mixed project: files marked GPL-3.0 at their top carry that license; other files are MIT. The upstream [MIT notice at that commit](https://github.com/Wesley1808/ServerCore/blob/5ffab9c18b5da9992a732db67dd362259e5acf91/licenses/MIT.md) identifies copyright 2021 Wesley1808 and requires preservation of the copyright and permission notice in copies or substantial portions. That commit was the latest returned by the repository API before the listed artifact publication time; it is **not proven to be the binary's exact source commit**. The project's [Modrinth metadata](https://api.modrinth.com/v2/project/4WWQxlQP) also reports MIT at the project level, which does not by itself settle the exact generated material.

A further source-history check found author commit [`6363219446c93b811d634c3420dcff001bd357c7`](https://github.com/Wesley1808/ServerCore/commit/6363219446c93b811d634c3420dcff001bd357c7), titled `1.5.19`, on the `ver/1.21.1` branch, and a successful manually dispatched [release workflow run](https://github.com/Wesley1808/ServerCore/actions/runs/28099883848) shortly before the pinned version was published. At that commit, the [README](https://github.com/Wesley1808/ServerCore/blob/6363219446c93b811d634c3420dcff001bd357c7/README.md) assigns MIT to files without GPL headers; the config source files have no GPL headers and the [MIT notice](https://github.com/Wesley1808/ServerCore/blob/6363219446c93b811d634c3420dcff001bd357c7/licenses/MIT.md) matches the preserved notice. This narrows the likely source revision but does not cryptographically establish that the pinned binary came from that run.

**Release action:** preserve the applicable upstream MIT copyright and permission notice with distributed configuration if the exact source/grant review confirms it applies; check whether any copied material comes from a file with a different header, and record the exact source mapping. The current builder's packaged notice set did not include a ServerCore-specific notice when this review began. No assumption is made that generating a file automatically places all its contents under the same license as its program. Do not publish these files based solely on a platform label or this observation.

## Connected-only OpenLoader datapack

The live index contains `config/openloader/packs/minea-connected/pack.mcmeta` and 16 JSON files under `data/create_connected/loot_table/blocks/`. `pack.mcmeta` describes this local pack and has SHA-256 `30f5229d0062ab3505eeeee57d07f0d35b20239f44478924c82b8b78b659ce9b`. This folder is included as indexed override content, unlike the separate Aether/Connected generated ZIP, which the [delivery decision](archive/nov-2026-receipts.md#openloader-datapack-evidence-2026-11-16) reserves for local operator generation and does not distribute.

I independently downloaded the exact [Create: Connected 1.3.3 artifact](https://modrinth.com/project/Vg5TIO6d/version/Xe7EqzfQ), verified its SHA-512 `485675693980a266611669857fa9cd348e2a29140b87bf0a8ab3e13c3591422cceaa36b7a2eb90084d35ec1868c8eec9f924383bb4dada2dddcb72e9f09361b0`, and compared all 16 indexed JSON tables against the matching JAR resources. Each local JSON object exactly matches the upstream object after removing a newly added `neoforge:conditions` array containing the matching `neoforge:item_exists` test. This is adapted upstream material, not merely an external mod reference. The [tagged upstream amber resource](https://github.com/hlysine/create_connected/blob/c9eb83823253feb27d62f06d24fb0440bdb11f7e/src/generated/resources/data/create_connected/loot_table/blocks/dye_depot_amber_fan_dyeing_catalyst.json) provides additional provenance, and the [upstream tagged license](https://github.com/hlysine/create_connected/blob/c9eb83823253feb27d62f06d24fb0440bdb11f7e/LICENSE) contains AGPL version 3. The binary identifies AGPL v3, while project metadata reports AGPL-3.0-or-later; exact scope and grant remain open. [NeoForge's condition documentation](https://docs.neoforged.net/docs/1.21.1/resources/server/conditions/) explains the condition mechanism, not a grant for the copied tables.

**Release action:** retain the upstream provenance and existing AGPL text, review the exact version's rights and what source, modification, notice and attribution obligations apply to the adapted resources, and record a documented decision for the distribution channel. The existing [override notice](../licenses/OVERRIDE-NOTICES.md) and license text are evidence, not final clearance. Do not infer that the operator-only restriction on the separate ZIP covers these 16 shipped files. Recompare any changed tables and retest runtime behavior before approval.

## Tectonic source-history check

Tectonic's historical [3.0 beta 2 source license](https://github.com/Apollounknowndev/tectonic/blob/daf72c46c139/LICENSE) was CC0. Upstream [removed the root license in its 3.0.4 history](https://github.com/Apollounknowndev/tectonic/commit/927bf352af2f00a89a2aa19b40c83c7b5141b6ab); the pinned 3.0.28 JAR instead identifies MIT. This historical record does not establish the applicable grant for the pinned generated config or supply an exact-version MIT copyright notice. The Tectonic release gate remains blocked pending suitable evidence or a reviewed replacement.


## TMRV Updated 0.9.4: version-specific distribution evidence

_Source: `research/tmrv-094-distribution-rights.md` (pre-consolidation path)._

Reviewed 2026-11-17 for the working pack index SHA-256 `7841590708571643c170afc8d82ba4b8491b8b7b810800822d0cef601d8e8f3f`. This is not a frozen release snapshot, legal clearance, or a decision to publish. The pack references, but does not embed, the unmodified client JAR. Rights and platform constraints depend on the actual distribution target and mechanism.

## Artifact and source evidence

The pinned CurseForge CDN file and the maintainer's [0.9.4 release asset](https://git.tysontheember.dev/TysonTheEmber/TMRV/releases/tag/release/0.9.4) both have SHA-256 `3f21c92821e80c4a27ede1d33dba8d655b240cf7d981448a7c2d8173b61f2e02` and SHA-512 `09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab` for 1,843,232 bytes, as previously recorded in [the compatibility investigation](archive/nov-2026-receipts.md#emi-and-tmrv-compatibility-2026-11-17). The maintainer's Git tag `release/0.9.4` resolves to commit `9b5610c960d47fb465cc26c158553e1c99da8821`. A clone of that tag contains `stonecutter_version = 0.9.4`; its root LICENSE is byte-identical to the JAR's `LICENSE_toomanyrecipeviewers` (SHA-256 `be4741d827008446e5e8bf9ee42f9e57b57245b6aed260fbdaf00ffebe958fb7`). This is evidence of a source release and matching license, **not** proof that a build from that revision reproduces the binary.

The pinned JAR's `META-INF/neoforge.mods.toml` declares `OSL-3.0`. Its `LICENSE_toomanyrecipeviewers`, `LICENSE_libnolij`, and `LICENSE_zson` are identical OSL texts. `LICENSE_emi` is an MIT notice for Emi (2022); `LICENSE_jei` is an MIT notice for mezz (2014–2015). The tagged [README](https://git.tysontheember.dev/TysonTheEmber/TMRV/src/tag/release%2F0.9.4/README.md) says the project contains copied EMI and JEI code and identifies OSL-3.0 for the project. Attribution and scope should be checked against the exact materials when any distribution is planned.

The tagged `src/main/resources/LICENSE_emi` and `jei-api/src/main/resources/LICENSE_jei` are byte-identical to their corresponding JAR entries (SHA-256 `4623d7438a9f4216078f2ae97685858502fec529f0e220c165650ec134618fea` and `108c93a97f3011c196b8226f5019a9c09ade318fe3a802be2f7f5ddb2c3a0d04`). Matching these texts does not prove executable correspondence.

The JAR also embeds `META-INF/jarjar/mezz_config-1.21.1-neoforge-0.5.12.jar`, SHA-256 `d6140c4f3aa25d36fad430148978037cc6991376354a58008525d6f65949f93d`; `META-INF/jarjar/metadata.json` identifies its version. Its NeoForge metadata declares MIT, and it contains MIT notices for MezzConfig, DeduplicatingRunner and FileWatcher, copyright 2026 mezz. This inventory does not establish that all nested content or transitive dependencies have been completely reviewed.

## Conditions and channel limits

The [Open Source Initiative's OSL-3.0 text](https://opensource.org/license/OSL-3.0) includes conditions concerning licensing of distributed work, source availability, attribution, external deployment and reasonable efforts to obtain recipients' express assent. Its application to a particular act and the relationship between this mod and a separate collection require release-specific review; neither an OSL label nor an unchanged JAR by itself resolves that analysis. The OSL source requirement in section 3 is explicitly stated as an obligation of the licensor; do not simply describe every obligation in that section as automatically applying to a downstream reference-only pack. Preserve the artifact's MIT and OSL notices when distributing material to which they apply.

The current build references `edge.forgecdn.net` and contains no fork JAR. The documented [Modrinth upload host list](https://support.modrinth.com/en/articles/8802351-modrinth-modpack-format-mrpack) includes `cdn.modrinth.com`, GitHub and GitLab, but neither the CurseForge CDN nor the maintainer's independent Git host. That upload constraint is distinct from what an individual launcher may accept; private launcher installation already succeeded as [recorded locally](#tmrv-fork-private-development-archive-install). A CurseForge-format release or other destination needs its own host, platform and rights assessment. No rights holder was contacted and no external artifact was published.


## TMRV fork: private development archive install

_Source: `research/tmrv-fork-archive-install.md` (pre-consolidation path)._

On 2026-11-17, a private experimental client archive had SHA-256 `78858f2d1453df638490a69667cc271990e4eecbc456bf704d7ebb4eea5a2eef`. Its manifest references the unmodified TMRV Updated 0.9.4 directly on the publisher's CurseForge CDN; it contains no bundled mod JARs. Its server counterpart had SHA-256 `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8` and did not reference the fork. Rebuilding the same source inputs produced byte-identical files.

`minecraft-launcher-lib` 8.0 installed that client archive into a new agent-machine directory, using its test option to skip Minecraft and NeoForge dependency installation. Independent validation checked size, SHA-1 and SHA-512 for all 113 external references, and compared all 28 extracted overrides byte-for-byte with the archive. The sole TMRV filename was `toomanyrecipeviewers-0.9.4-mc.21.1.jar`, with no original TMRV JAR. This tests one installer and the precise archived contents; it does not establish that other launchers accept the CurseForge URL, that Modrinth accepts an upload, or that a complete release is ready. The publisher-hosted download was used directly, without repackaging. `tools/make-tmrv-test-mrpack.py` reproduced this one historical transformation from the pinned earlier client archive; it was deleted once the pack pinned TMRV 0.9.4 directly. This record is the evidence.

A subsequent startup diagnostic used the freshly installed directory as the game directory, the previously installed Minecraft 1.21.1/NeoForge 21.1.266 libraries and assets, Java 21, an isolated Xvfb display, software rendering and a placeholder unauthenticated identity. The client reached Minecraft's first-run accessibility welcome screen. The diagnostic then sent SIGTERM (exit 143); it did not exercise a normal quit, enter a world, check recipe UI or test multiplayer. The logs include expected placeholder-identity authentication errors, a missing headless sound device and the software renderer's unsupported GLSL 4.60 warning. This startup check does not establish actual GPU or shader behavior. Its raw log and screenshot remain in the isolated local test directory, not in the pack.


## TMRV and JEI-requiring candidates: the HOLD premise was wrong (2026-12-12)

_Source: `research/tmrv-jei-server-side.md` (pre-consolidation path)._

Rows 363 (JEP), 364 (JER), 617 (Sophisticated JEI Index) and 665 (Astral Sorcery JEI Fix)
were held on one premise: that the frozen pack's TMRV registers its `jei` mod id on the
client only, so a dedicated server has no `jei` and any `side="BOTH"` jei dependency fails
pre-load. That premise is false, and none of these rows needs a TMRV patch or a vendored
build.

## What the jar actually declares

`run/tmrv-updated-0.9.4.jar`, SHA-512
`09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`,
1,843,232 bytes, matches the frozen client pin exactly.

`META-INF/neoforge.mods.toml` declares **two** `[[mods]]` entries:

- `modId = "toomanyrecipeviewers"`, version `0.9.4+mc.21.1`, deps neoforge `[21.1.0-,21.2)`
  CLIENT, minecraft `1.21.1` CLIENT, emi `[1.1.20,)` CLIENT.
- `modId = "jei"`, version `19.70.0.469`, displayName `TMRV JEI Stub`,
  description `Provides JEI for mods that require JEI`. No dependency block of its own.

`javap -p -v dev/nolij/toomanyrecipeviewers/TooManyRecipeViewersMod.class` shows the single
`@Mod` annotation is `@Mod(value="toomanyrecipeviewers", dist=[Dist.CLIENT])`. That governs
whether the *class* is constructed on a dedicated server. It does **not** gate the TOML mod
entries: FML registers every `[[mods]]` id in every discovered jar on both distributions.
So `jei 19.70.0.469` is a present, resolvable mod id on the dedicated server as soon as the
TMRV jar is on the server.

## What was actually missing

The frozen pair is asymmetric. `pair/client.mrpack` (147 files) carries
`mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar`; `pair/server.mrpack` (112 files) does not.
The four HOLDs were therefore each staged onto a server whose mods folder had no jei
provider at all. The jei provider exists in the pack; it was simply on the wrong side for a
test that needs it on both.

## Experiment matrix

Every run is the frozen `server.zip` for 0.1.2 with loader 21.1.266, Java 21, one deterministic
seed, ports 25991-25998, booted to `Done (`:

| Server mods added | `Done (` | `requires jei` failures |
| --- | --- | --- |
| `as_jei_fix` + `astralsorcery` + `observerlib` (no jei provider) | 0 | 6 |
| + TMRV jar | 1 | 0 |
| + TMRV jar, TOML patched with a BOTH-side dependency block for `jei` | 1 | 0 |
| + a hand-built `jei` stub jar (TOML only, no classes) | 1 | 0 |
| + real JEI 19.76.1.484 and MezzConfig 0.7.1 | 1 | 0 |
| + TMRV jar, all four candidates (JEP, JER, Sophisticated JEI Index, as_jei_fix) | 1 | 0 |

The first row reproduces the recorded failure verbatim:
`Error during pre-loading phase: Mod as_jei_fix requires jei 19.0.0 or above` /
`Currently, jei is not installed`, plus the same pair for `justenoughprofessions`.

The last row is the decisive one: with TMRV on the server, `Astral Sorcery 2.0.3`,
`Astral Sorcery JEI Fix 1.0.3`, `Just Enough Professions 4.0.5`,
`Just Enough Resources 1.6.0.57` and `Sophisticated JEI Index 1.2.4` all resolve and the
server reaches `Done (11.803s)`. No patch, no vendoring, no fork.

## Consequences

- Do not patch or vendor TMRV. The TOML already exposes the stub correctly; the earlier
  duplicate-`jei`-modid crashes happen when a *real* JEI jar is added beside TMRV on the same
  side, which is a different mistake.
- The four rows are re-testable as ordinary overlays, provided the server side gets the
  frozen TMRV jar. Publisher side labels stay as recorded; this is about where the jei
  provider sits, not about relaxing a gate.
- The trial harness cannot express that today. `stage_overlay` copies every artifact to the
  row's `sides`, and a row's sides apply to its primary artifact and its dependencies alike.
  Staging TMRV on `("client", "server")` raises
  `ValueError: Trial archive already in frozen control` on the client. A per-dependency side
  rule is required, which is an `overlay_plan` change.
- That change is not free: `harness_fingerprint` walks `overlay_plan` for every row, so
  editing it rewrites the fingerprint of all existing receipts. `OVERLAY_ARCHIVES`,
  `OVERLAY_DEPENDENCIES` and `FROZEN_SHA256` are excluded from that walk, and only those may
  change without invalidating the 468 verified adds. Row 106 was added under a narrow
  AST-rewrite exemption in `harness_fingerprint`; doing that again for this rule is the
  precedent to follow, or the receipts get replayed deliberately.

## Rights

The TMRV build keeps its OSL-3.0 obligations (`research/tmrv-094-distribution-rights.md`).
Nothing here distributes a modified TMRV, because nothing here modifies one.

## Diagnostics: Spark profiling

Source: side-chat grilling concluded 2026-12-15 (user-confirmed spec).

- Shipped `config/spark/config.json` (both packs):
  `backgroundProfiler: false`, `backgroundProfilerEngine: "java"`,
  `disableResponseBroadcast: true`, `useOsTmpDir: true`.
  Interval (10ms) and lucko.me endpoints stay at spark defaults.
- **Manual profiles must always add `--force-java-sampler`**
  (client: `/sparkc profiler start --force-java-sampler`;
  server: `/spark profiler start --force-java-sampler`).
  The async engine silently captures zero samples on VMs/containers
  without perf counters; the Java sampler works everywhere.
- Background profiling is shipped off: there is no instant lag
  capture. Reproduce the lag with a manual profiler running.
- JVM-flag-only settings (not in config.json): `-Dspark.maxStackDepth`
  (default 300), `-Dspark.continuousProfilingHistorySize` (default 60).
- ModernFix `spark_profile_launch` / `spark_profile_world_join` stay
  shipped off in `modernfix-mixins.properties`. Enable temporarily
  per boot-time investigation only, with
  `-Dmodernfix.allowSparkProfiling=true` on the launch command
  (ModernFix gates uploads behind this flag by design).
