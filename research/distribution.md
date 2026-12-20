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

The index contains three shared non-metafile overrides: `config/create_connected-common.toml`, `config/sparsestructures.json5`, and `config/tectonic.json`. The [configuration notes](../AGENTS.md#configuration) describe their changes. The exact pinned artifacts were downloaded and checked against their SHA-512; their generated strings or template correspond to the checked-in overrides. [Override notices](../licenses/OVERRIDE-NOTICES.md) document the exact artifact and source evidence, preserved license texts, and unresolved coverage and provenance questions. In particular, Sparse Structures' 1.21.1 binary includes an MIT notice while a 1.21.5 v3.0 source tag with the same template has a CC0 root license; that tag is not proven to be the binary's source; Create: Connected's binary calls itself AGPL v3 whereas Modrinth says AGPL-3.0-or-later; Tectonic's binary labels itself MIT but no license-named file was found. The builder includes the recorded notices and license texts in newly built archives; exact notice/source obligations remain to be decided before release. No client or server override files are present in this snapshot; the `side-overrides/README.md` is documentation and is not exported. Re-audit new overrides, artwork, scripts and third-party copied material when introduced.

Before a release, compare the actual archive manifest and override files to this snapshot; review exact-version licenses and bundled/nested assets, include any required credits and notices, and verify target-host policy and any user-facing distribution mechanism separately. Do not infer permission to rehost from a successful build or download.


## Distribution channel evidence: hosted packs and direct downloads

_Source: `research/distribution-platform-scope.md` (pre-consolidation path)._

Reviewed 2026-11-16 for the provisional [expanded inventory](distribution.md), index SHA-256 `9340416adf40b70437b73d4a3afbadbcfae4afc353622963b1a25f522f547e0b`. The live index matched that digest during this check, but this is not a designated frozen snapshot or release approval. The [release gate](../AGENTS.md) remains blocked.

The maintainers of [3D Skin Layers](https://github.com/tr7zw/3d-Skin-Layers) and [EntityCulling](https://github.com/tr7zw/EntityCulling) explicitly permit use in Modrinth- or CurseForge-hosted modpacks in their current READMEs, while prohibiting JAR redistribution elsewhere. This is narrower evidence than a general permission for an independent update feed. The exact pinned JARs contain protective licenses, as recorded in the expanded inventory; current README statements do not replace review of those exact-version terms or determine whether a particular off-platform reference-only distribution is authorized. Keep off-platform treatment gated pending a version- and channel-specific decision; do not mirror their JARs based on the hosted-pack statement.

Modrinth's [permission guidance](https://support.modrinth.com/en/articles/8797527-obtaining-modpack-permissions) describes a grant for Modrinth modpacks and separately emphasizes creators' wishes and applicable licenses. Its [sharing guide](https://support.modrinth.com/en/articles/8797522-sharing-modpacks) describes distributing `.mrpack` files from other hosts, but a guide to a technical sharing method is not proof that every referenced project permits that use. In particular, platform-hosted inclusion, distributing a reference-only archive from a third-party host, hosting snapshot metadata and overrides, and mirroring mod binaries are different facts requiring review. Do not treat one platform's packaging mechanics as a grant for another channel.

The [Supplementaries Team License v1.5](https://github.com/MehVahdJukaar/Supplementaries-Team-License/blob/main/LICENSE.md) permits modpack use under conditions including an unmodified copy obtained from the authors' sources and no direct bundling. The expanded inventory records that the pinned Moonlight JAR contains v1.5 and pinned Supplementaries contains v1.6; the online v1.5 text must not be substituted for the exact v1.6 artifact. Confirm the source, exact text, commercial-use restrictions and chosen delivery method before release. No rights holders were contacted.

A further exact-artifact recheck on 2026-11-16 downloaded the pins recorded in the expanded inventory and verified their SHA-512 values. The embedded Protective License texts in 3D Skin Layers 1.11.4 and EntityCulling 1.12.1 were byte-identical (SHA-256 `0e054ee82bb6043aef310490d783e8376f4ae57968ab215ef656620bd7cb5f56`) and include noncommercial restrictions. The pinned Complementary r5.9.3 `License.txt` is version 1.7 and matched the [upstream text](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt) after CRLF normalization (normalized SHA-256 `580918e9032ff0355706d33493d014db14ede5704d8f3a5911cc9b6d08b75b4e`). This comparison did not identify an explicit off-platform reference-only grant; the channel gate above remains open.

The exact Moonlight 3.8.3 and Supplementaries 4.1.1 JARs were independently rechecked against their recorded SHA-512 pins. Their embedded Supplementaries Team License versions are 1.5 and 1.6 respectively; both describe modpack use subject to unmodified official-source files without direct bundling. [Moonlight's Modrinth project metadata](https://api.modrinth.com/v2/project/twkfQtEc) labels the project LGPL with an additional clause, but its [linked author license](https://github.com/MehVahdJukaar/Moonlight/blob/1.20/license.md) is Supplementaries Team License 1.4. These conflicting versioned records do not establish which terms govern every intended distribution; review the exact artifact and channel before release.

A 2026-11-17 check independently downloaded the exact pinned Sable 2.0.6, Sodium 0.8.13 and bundled Create Aeronautics 1.3.2 artifacts and verified their SHA-512 pins in the [expanded inventory](distribution.md). Sable and Sodium embed PolyForm Shield 1.0.0; its distribution grant has permitted-purpose and noncompete conditions and a notice-or-license-URL requirement. Their outer license files have SHA-256 `80ee7a573d585da44a6b993274071240470d2645922fff9f37910418b34fb836` and `67530f8e9adfcc5d2e9d72b804500cebb7472ff84c34a6729a80a2a9be901ee6`, respectively. No Required Notice lines were found in those license files; this was not an audit of all files or nested libraries. The inspected JARs contain three and five nested JARs, respectively. The Aeronautics bundle's embedded license reserves specified component assets and applies MIT terms to other files, consistent with its [author's source license](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md); it contains the three component JARs. These observations do not establish permission to mirror the bundles or settle nested components' terms. Evaluate the actual channel, artifacts, notices and independent nested rights before distributing them.

A limited nested-JAR inspection found Apache-2.0 and PolyForm license texts in Sable's Rapier component, an MIT notice for its companion, and LGPL v3 text in Veil. Sodium's nested Sodium JAR contains PolyForm text, while four nested Fabric API JARs had no license-named entry; absence of such a file does not determine their terms. The three bundled Aeronautics component JARs each contain the same license overview. This is inventory evidence, not a complete review of nested files, attribution or source obligations.


## Expanded override provenance and distribution review

_Source: `research/expanded-override-rights.md` (pre-consolidation path)._

Observed 2026-11-16 against the then-live `pack/index.toml` SHA-256 `9340416adf40b70437b73d4a3afbadbcfae4afc353622963b1a25f522f547e0b`. The pack is changing and this is not a release freeze or a determination that distribution is authorized. Recheck the designated release index and all corresponding archive entries. The ServerCore files were subsequently moved to their expected config paths; the corrected-path archive was installed and booted on 2026-11-17, confirming startup with the files present but not verifying individual setting behavior. The later TMRV metadata change updates the current index but does not change these overrides; see the [current archive record](#tmrv-fork-private-development-archive-install). This review covers the ServerCore configuration and Connected-only OpenLoader datapack; other overrides and referenced projects need their own review.

## ServerCore configuration

At the corrected-path index `272e58d9b315361f924336dc3207cb6108f1cf1e2ee18042236a2d70572b0348`, `overrides/config/servercore/optimizations.yml` is byte-identical to the generated baseline (SHA-256 `63ba7034fdf1f45f1b40798d3212f8d838f7c299fbe5795075fbafe1e2265192`). `overrides/config/servercore/config.yml` hashes to `40f372c6850e476c5d4d4230ee767eab2da22664da56554ab11240add2f31d9e`, while the generated baseline hashes to `76cf82ca6868ca3e7f81f593d33326bed67b538dd5da3ca60bd87d13685e9f5c`; comparison shows only two trailing blank lines removed. The earlier index used the byte-identical baseline at a flat path. The earlier captured index used flat filenames, which did not match ServerCore's expected directory layout. The [configuration notes](../AGENTS.md#configuration) describe those as generated defaults. The exact [ServerCore NeoForge 1.5.19 version record](https://api.modrinth.com/v2/version/6N9hXiRa) supplies the same URL and SHA-512 as the local metadata; I downloaded the JAR and independently verified SHA-512 `55b97df4cc46f52db85b96487188d73c62d511229d98859991c115414c5f1ab37f2f40a0f2edb5692220aa94d6c48b392b0a2d8593b3c3381b1fcbde2a728c8f`. Its `MainConfig.class` and `OptimizationConfig.class` contain comment strings reproduced in these configuration files, and its `META-INF/neoforge.mods.toml` identifies MIT and author Wesley1808. There is no license-named file in the outer JAR; embedded libraries were not reviewed for distribution because the mod is a reference, not a bundled override.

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
  `disableResponseBroadcast: true`.
  Spark 1.10.124 reads its temp-dir switch only from the JVM system property
  `spark.useOsTmpDir` (not config JSON); the property is set on both sides by
  `mineaero-core` 0.1.3 at mod construction and in the dedicated-server
  `user_jvm_args.txt` (`-Dspark.useOsTmpDir=true`).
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


<!-- consolidated from research/distribution-expanded-inventory.md -->

<a id="expanded-pack-distribution-inventory"></a>
## Expanded pack distribution inventory

Inventory snapshot: 2026-11-16; pack/index.toml SHA-256 `9340416adf40b70437b73d4a3afbadbcfae4afc353622963b1a25f522f547e0b`, pack/pack.toml SHA-256 `d640965fc1454ab935dd8a9201a3beec3a2559ee53f7b2edb9a97bbe6ed41b2d`. This is a point-in-time working-tree capture, not a designated release freeze. All 139 indexed source bytes matched the captured index while read. The live pack may change.

The snapshot contains 117 external references across 117 projects and 22 indexed non-metafile overrides. Modrinth version and project API records were fetched in batches, read-only. A match requires the exact project ID, version ID, filename, URL and SHA-512; `matched; listed` means the version was listed and the project approved or archived when queried. An API label is project-level current metadata, not proof of exact-binary historical terms, nested asset rights, or permission for another host or mechanism. The table links exact version pages and the project API licensing record. The final column preserves each exact download URL and SHA-512 even if the live pack changes.

[Modrinth's permission guidance](https://support.modrinth.com/en/articles/8797527-obtaining-modpack-permissions) addresses inclusion of hosted files in Modrinth modpacks; it does not alone establish permission to redistribute binaries through independent update servers. Every destination, embedded item, override and notice requires review; the [distribution release gate](../AGENTS.md) remains blocked.

API comparison exceptions: 0. None in this captured set.

| Indexed metadata | Pinned project/version | Current project license label | Declared side | API comparison | Exact artifact and SHA-512 |
| --- | --- | --- | --- | --- | --- |
| `mods/1oe8wbn0.pw.toml` | [Prism](https://modrinth.com/project/1OE8wbN0/version/kMcz2lDj) | [CC-BY-NC-ND-4.0](https://api.modrinth.com/v2/project/1OE8wbN0) | client | matched; listed | [download](https://cdn.modrinth.com/data/1OE8wbN0/versions/kMcz2lDj/Prism-1.21.1-neoforge-1.0.11.jar) `b3539b5dba6414b5f6db126dd703a0923984c1fa11a53e50090eb1b03ec3ef3a09fc048ae2d03b8241e4d182ec4e942cc905d0f3e7366608fd8a0bb2509f55f4` |
| `mods/3d-skin-layers.pw.toml` | [3D Skin Layers](https://modrinth.com/project/zV5r3pPn/version/GJTnQGfe) | [LicenseRef-tr7zw-Protective-License](https://api.modrinth.com/v2/project/zV5r3pPn) | client | matched; listed | [download](https://cdn.modrinth.com/data/zV5r3pPn/versions/GJTnQGfe/skinlayers3d-neoforge-1.11.4-mc1.21.1.jar) `541d39edf2781676d9777e3c4a18f179f0b0c04f3ea10d279154996b165e02ae5431100f74f95125ba6df2d7f78aacb9353a02e0c2a436b878e7393788cb0a6b` |
| `mods/40fywb4z.pw.toml` | [Caelus API](https://modrinth.com/project/40FYwb4z/version/KsfI4QsR) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/40FYwb4z) | both | matched; listed | [download](https://cdn.modrinth.com/data/40FYwb4z/versions/KsfI4QsR/caelus-neoforge-7.0.1%2B1.21.1.jar) `3763f95304ade2bacb217828c74eeef7905a114f71d41537d56121af58c182c2685467a5afb7e03ddb3997ec3d7496bdfdf71a9946a9f33e3470393e7a13306d` |
| `mods/5faxolqx.pw.toml` | [Iceberg](https://modrinth.com/project/5faXoLqX/version/IMssx9du) | [CC-BY-NC-ND-4.0](https://api.modrinth.com/v2/project/5faXoLqX) | both | matched; listed | [download](https://cdn.modrinth.com/data/5faXoLqX/versions/IMssx9du/Iceberg-1.21.1-neoforge-1.3.2.jar) `19d33195cfee0a640f40fb64d82346df7ac970ddb43ed68ba2dacb4793b18d577fd57dd43a4c2e94f731487c024b8d7ebcc52721764ec9d8a87bd68fc7df5c96` |
| `mods/9s6osm5g.pw.toml` | [Cloth Config API](https://modrinth.com/project/9s6osm5g/version/izKINKFg) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/9s6osm5g) | both | matched; listed | [download](https://cdn.modrinth.com/data/9s6osm5g/versions/izKINKFg/cloth-config-15.0.140-neoforge.jar) `aaf9b010955b8cd294e5a92f069985b18729fd5e2cf22d351f1dff9680f15488688803ec41e77e941cbde130ceb535014ca4c868047d80ab69c2d508e216654d` |
| `mods/aero_cam_sync.pw.toml` | [Aeronautics Camera Sync](https://modrinth.com/project/ZGxtWu73/version/UbgVQ0qd) | [CC-BY-ND-4.0](https://api.modrinth.com/v2/project/ZGxtWu73) | client | matched; listed | [download](https://cdn.modrinth.com/data/ZGxtWu73/versions/UbgVQ0qd/aero_cam_sync-1.4.0.jar) `0af37dcf2d90c262858d07861243c0800a2aa72254a18eacf093de9a07cdaa5a51f9cfd9ca5f32a7efccf9a0936cfcda0ee9fbbb252b00377db21a3af6dffb4b` |
| `mods/aeroengine.pw.toml` | [AeroEngine](https://modrinth.com/project/CRh10iJF/version/eqi1VZul) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/CRh10iJF) | both | matched; listed | [download](https://cdn.modrinth.com/data/CRh10iJF/versions/eqi1VZul/AeroEngine-1.3.0.jar) `4312cde8482ded0f1a01010660313ac7af53ca3851d3fadb327c240297c7dc39e3f384cf4c8baf0ee88440b170f6b2cfb388a6c7ff6aeb8955d22aab82815833` |
| `mods/aeronautics-structures.pw.toml` | [Create Aeronautics Structures](https://modrinth.com/project/PZIWeQhv/version/lwgkR66t) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/PZIWeQhv) | both | matched; listed | [download](https://cdn.modrinth.com/data/PZIWeQhv/versions/lwgkR66t/structures-1.3.jar) `0f027a8023822db2cba03f129c8426ffda43958078ccee961f071ab9ef9dd10d224c62c8d7e4463a6ae313c6772c70a2cc4f9b6b5ee1e1a58d4579af61410d8e` |
| `mods/aether.pw.toml` | [The Aether](https://modrinth.com/project/YhmgMVyu/version/K5X5qMwG) | [LicenseRef-Custom](https://api.modrinth.com/v2/project/YhmgMVyu) | both | matched; listed | [download](https://cdn.modrinth.com/data/YhmgMVyu/versions/K5X5qMwG/aether-1.21.1-1.5.10-neoforge.jar) `4b004daed6d09362646e204f068dee28e80523e705e862778036c492775672071ca9cc95f9574a842f34d2e058b46138c6154c6a2f251dcdad7a8803907dad46` |
| `mods/appleskin.pw.toml` | [AppleSkin](https://modrinth.com/project/EsAfCjCV/version/uAKA6Laj) | [Unlicense](https://api.modrinth.com/v2/project/EsAfCjCV) | both | matched; listed | [download](https://cdn.modrinth.com/data/EsAfCjCV/versions/uAKA6Laj/appleskin-neoforge-mc1.21-3.0.9.jar) `f4ea46273e407334b63e262e2555c9a8204f7b5e60f23f272fbaa83ad9e88800e0ee186aca840710df2dbe0a18b37758695fef2ae1a902c10b3706e3de772937` |
| `mods/aqlf1shp.pw.toml` | [Forgified Fabric API](https://modrinth.com/project/Aqlf1Shp/version/C4eskNuR) | [Apache-2.0](https://api.modrinth.com/v2/project/Aqlf1Shp) | both | matched; listed | [download](https://cdn.modrinth.com/data/Aqlf1Shp/versions/C4eskNuR/forgified-fabric-api-0.116.15%2B2.3.6%2B1.21.1.jar) `470ae4e8569484e6942a2f7e09a37ae58a58e0ad44f49f0d483db88024db19d41bfac3c68221c38623829871ade9d89bc5aa31cf0e682e798b2f9029b808011d` |
| `mods/architectury-api.pw.toml` | [Architectury API](https://modrinth.com/project/lhGA9TYQ/version/xGfBrBzj) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/lhGA9TYQ) | both | matched; listed | [download](https://cdn.modrinth.com/data/lhGA9TYQ/versions/xGfBrBzj/architectury-13.0.12-neoforge.jar) `286127f99708d1e2723e1dcc9104ebcab258f04db92040fc2394e5b7faf36d731ef3b84e592d94ec0d0f7f899eca84f806b1e012223da4894d4d8af5030ffe0f` |
| `mods/artifacts.pw.toml` | [Artifacts](https://modrinth.com/project/P0Mu4wcQ/version/lMfuK0o7) | [MIT](https://api.modrinth.com/v2/project/P0Mu4wcQ) | both | matched; listed | [download](https://cdn.modrinth.com/data/P0Mu4wcQ/versions/lMfuK0o7/artifacts-neoforge-13.2.5.jar) `9079bc8a22c237881b22b38027bbab2a8a2e685a1f49c1e1e0e5796f3e0a5509a130d73753c7b2980f12e4f00845f8e8c967ee969f1eadcd52139c2780afe09d` |
| `mods/better-advancements.pw.toml` | [Better Advancements](https://modrinth.com/project/Q2OqKxDG/version/FjTYILOi) | [LicenseRef-Dont-Be-a-Jerk](https://api.modrinth.com/v2/project/Q2OqKxDG) | client | matched; listed | [download](https://cdn.modrinth.com/data/Q2OqKxDG/versions/FjTYILOi/BetterAdvancements-NeoForge-1.21.1-0.4.3.21.jar) `b3deafd146dc3ea6e879fbc92f00de5797319a1aa620fb3b39be64c19271dab2efa07f824cda7139f8c22f2524ea413949357f5469bb6de584d1386de069c6b7` |
| `mods/better-modlist.pw.toml` | [Better ModList](https://modrinth.com/project/sbpqhzIG/version/QRL2q28j) | [MIT](https://api.modrinth.com/v2/project/sbpqhzIG) | client | matched; listed | [download](https://cdn.modrinth.com/data/sbpqhzIG/versions/QRL2q28j/better_modlist-21.1.5.jar) `65f47d2e3d72d9411dd07ac0740c771a1ea2693a1e72d69b83ba7edf3b20abf67510abc88e6fc9f6f71899783315a62e252d08b945a13e8d1baacba6a284d680` |
| `mods/better-third-person.pw.toml` | [Better Third Person](https://modrinth.com/project/G1s2WpNo/version/aG5y4JUQ) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/G1s2WpNo) | client | matched; listed | [download](https://cdn.modrinth.com/data/G1s2WpNo/versions/aG5y4JUQ/BetterThirdPerson-neoforge-1.9.0.jar) `053acb813940aac69578810558056942966f2f0a24006a3a5de545c82888f8190b3bdc27a2401d0f70200dc4c927c0f84a45bf17821fb94fb9b886d633644619` |
| `mods/betterf3.pw.toml` | [BetterF3](https://modrinth.com/project/8shC1gFX/version/maXNB1dn) | [MIT](https://api.modrinth.com/v2/project/8shC1gFX) | client | matched; listed | [download](https://cdn.modrinth.com/data/8shC1gFX/versions/maXNB1dn/BetterF3-11.0.3-NeoForge-1.21.1.jar) `59c36a882669399dce2110db42df05e8fe935a2e1194c4bac49abffc3129b2e19373dfe3c4a3d2f8b22f21b1d66ad8cbd653944ce0a71ae05d3d65528d1b7514` |
| `mods/bettergrassify.pw.toml` | [BetterGrassify](https://modrinth.com/project/m5T5xmUy/version/Rt96zVC1) | [Apache-2.0](https://api.modrinth.com/v2/project/m5T5xmUy) | client | matched; listed | [download](https://cdn.modrinth.com/data/m5T5xmUy/versions/Rt96zVC1/BetterGrassify-1.7.0%2Bneoforge.1.21.1.jar) `467629332eb09401b662294c95f2a9058146349ea9dc1147bd65cc434257c15712eae764617e8ae722a99681da97a4c3545c6df8a19cacc2862e372e95b50b42` |
| `mods/bountiful.pw.toml` | [Bountiful](https://modrinth.com/project/BpwWFOVM/version/swTb6NU9) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/BpwWFOVM) | both | matched; listed | [download](https://cdn.modrinth.com/data/BpwWFOVM/versions/swTb6NU9/bountiful-neoforge-8.0.0-beta.2.jar) `a30c55813348a1f1f2869996e627f7357b9a47de478c477ef02b767d36a33f4ffad8836c60974146d4c6be3e75e42eba9285a84ad95e544c6f0549a12ceb08fb` |
| `mods/c2me-neoforge.pw.toml` | [Concurrent Chunk Management Engine (NeoForge)](https://modrinth.com/project/COlSi5iR/version/VACgDPOc) | [MIT](https://api.modrinth.com/v2/project/COlSi5iR) | server | matched; listed | [download](https://cdn.modrinth.com/data/COlSi5iR/versions/VACgDPOc/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar) `ad5675893a856663659b4d73285d154615e6c1924fef0f52513e3f07895ba474e3629778087aa8ec0edcfd802c21ee773f6483397bde858ff30a2b62887b208b` |
| `mods/carry-on.pw.toml` | [Carry On](https://modrinth.com/project/joEfVgkn/version/PV8oLZ1q) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/joEfVgkn) | both | matched; listed | [download](https://cdn.modrinth.com/data/joEfVgkn/versions/PV8oLZ1q/carryon-neoforge-1.21.1-2.2.6.13.jar) `e097b11d6f14e0957bab6c0276b81542e786cb86b9c31d9f25975f8c9fb04a734188b8790683298bbc5c695dc3de7d6e947616a20ad26d4a728a3beb0bb78667` |
| `mods/charm-of-undying.pw.toml` | [Charm of Undying](https://modrinth.com/project/b5GyyYkp/version/bfg1ghkD) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/b5GyyYkp) | both | matched; listed | [download](https://cdn.modrinth.com/data/b5GyyYkp/versions/bfg1ghkD/charmofundying-neoforge-9.1.0%2B1.21.1.jar) `645ac2932458a2af489e679d3a244a76d8776f72390c692e56951c069782e34e1327057f72e63132aee3ab471042765425ecc73d0c2dc1959ae649e25c55ba43` |
| `mods/chunksmith.pw.toml` | [Chunksmith](https://modrinth.com/project/4BeAEBIb/version/Po0AayNO) | [GPL-3.0-only](https://api.modrinth.com/v2/project/4BeAEBIb) | server | matched; listed | [download](https://cdn.modrinth.com/data/4BeAEBIb/versions/Po0AayNO/chunksmith-4.9.0%2B1.21.1-neoforge.jar) `3b035d56b28101db83586126d32a2cc7fe8c5b405b491c8558404868779824e9d3bb1487ed1d8db87177f100e20f879564869a6bbed0ce148630cd83ddc5fcaa` |
| `mods/citadel.pw.toml` | [Citadel](https://modrinth.com/project/jJfV67b1/version/ZkgKf4xj) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/jJfV67b1) | both | matched; listed | [download](https://cdn.modrinth.com/data/jJfV67b1/versions/ZkgKf4xj/citadel-2.7.1-1.21.1.jar) `e0d1988b9274a43fae5b5c77d022213143d2cb22a8e22caa8e38d13da35d5914cae3c97eefcc1f029afd9481f8db3362bb19ea8bd9ef18b809df15dc37570227` |
| `mods/clean-cut.pw.toml` | [CleanCut](https://modrinth.com/project/CCNUnbXG/version/6SKifXOp) | [MIT](https://api.modrinth.com/v2/project/CCNUnbXG) | client | matched; listed | [download](https://cdn.modrinth.com/data/CCNUnbXG/versions/6SKifXOp/cleancut-neoforge-1.21.1-8.1.0%2B1.21.1.jar) `c6d27382af34b47359fb3b40314b044dd98bebccdc50bfe4bd34006e5ff0c5624837e57b93d97a79aa4dfee6ac8fb5053b3d2dcc1b258e3ae14f346c99a696f0` |
| `mods/comforts.pw.toml` | [Comforts](https://modrinth.com/project/SaCpeal4/version/3kpPjcTc) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/SaCpeal4) | both | matched; listed | [download](https://cdn.modrinth.com/data/SaCpeal4/versions/3kpPjcTc/comforts-neoforge-9.0.5%2B1.21.1.jar) `e9de2952545e9e773a6e78fc501e8cd231ea19750c30404355b71df9928eb5bd0921a4429aeca9d0fa10e67717f77fcf7a2aae117ac953b8f7de246b0ad685e4` |
| `mods/controlling.pw.toml` | [Controlling](https://modrinth.com/project/xv94TkTM/version/FaNppCJJ) | [MIT](https://api.modrinth.com/v2/project/xv94TkTM) | client | matched; listed | [download](https://cdn.modrinth.com/data/xv94TkTM/versions/FaNppCJJ/Controlling-neoforge-1.21.1-19.0.5.jar) `bd01b2a38a869ea38e5f2a8fcd601e67ea9b132b9883c6ae752bc35dff6e94f6d47b965e31c1ee5c2f6a1221653549680da779fcb5319d199aec261d221d179e` |
| `mods/crafting-tweaks.pw.toml` | [Crafting Tweaks](https://modrinth.com/project/DMu0oBKf/version/IhkQpEve) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/DMu0oBKf) | both | matched; listed | [download](https://cdn.modrinth.com/data/DMu0oBKf/versions/IhkQpEve/craftingtweaks-neoforge-1.21.1-21.1.11.jar) `e1869211c2e037bdaadbe9b9f592d4ccfb7ab94d7ba6803629d6525945edc05db973db6bd7568f2af4550ae4616ae6cbb832e1684412ba439d37f523b564d9a7` |
| `mods/craftpresence.pw.toml` | [CraftPresence](https://modrinth.com/project/DFqQfIBR/version/tjZKI2uh) | [MIT](https://api.modrinth.com/v2/project/DFqQfIBR) | client | matched; listed | [download](https://cdn.modrinth.com/data/DFqQfIBR/versions/tjZKI2uh/CraftPresence-2.7.1%2B1.21.1-neoforge.jar) `d032b1699a5c83c144155c44909207bd9e2c4cfe0bc7d0703ecd48a793f6ad792821c68007ae9f8378e88e7a2c2844887edb0f2fce94ecbf9d880b5dfb1529e9` |
| `mods/create-aeronautics-automated-logistics.pw.toml` | [Create Aeronautics: Automated Logistics](https://modrinth.com/project/73ZXeRfx/version/ESwTkggq) | [MIT](https://api.modrinth.com/v2/project/73ZXeRfx) | both | matched; listed | [download](https://cdn.modrinth.com/data/73ZXeRfx/versions/ESwTkggq/create_aeronautics_automated_logistics-0.7.0.jar) `7a3e7e2942bf076e545dc7abf258b0e014244bf14aae84134f31d4e27b8d50da525ff41d23eaebcd24483c6f1206f269931038b18e7be04606fccc6c752ef103` |
| `mods/create-aeronautics-compatability.pw.toml` | [Create Aeronautics: Compatibility](https://modrinth.com/project/aLVC5usA/version/j10zlI9h) | [MIT](https://api.modrinth.com/v2/project/aLVC5usA) | both | matched; listed | [download](https://cdn.modrinth.com/data/aLVC5usA/versions/j10zlI9h/aeronauticscompat-1.1.3.jar) `405b7d581a967181c9de1289e0e6b2469b510e5a486cef5225f8b64cbdec37bd7786f9d598ef29b26587d5f7a390823708552bab6ab0163c7bae36a29d5e77fc` |
| `mods/create-aeronautics-throwable-rope-connector.pw.toml` | [Create Aeronautics: Throwable Rope Connector](https://modrinth.com/project/9xiCbKmM/version/EDzeTV17) | [MIT](https://api.modrinth.com/v2/project/9xiCbKmM) | both | matched; listed | [download](https://cdn.modrinth.com/data/9xiCbKmM/versions/EDzeTV17/create_aeronautics_throwable_rope_connector-0.4.3.jar) `0a1fc122e4c303a0903213192c32dbc6a0a819c101e70e508e989297e5e688855730a2f9e28f7107a92524cc3ee7349fc47615fd04902fda04b797a401a40c71` |
| `mods/create-aeronautics.pw.toml` | [Create Aeronautics](https://modrinth.com/project/oWaK0Q19/version/44pLdPGg) | [LicenseRef-Simulated-Project-License](https://api.modrinth.com/v2/project/oWaK0Q19) | both | matched; listed | [download](https://cdn.modrinth.com/data/oWaK0Q19/versions/44pLdPGg/create-aeronautics-bundled-1.21.1-1.3.2.jar) `dc7e8e1148fa442243889ba29412207137e1bb86206e6c92bc0a589f1374a466e93de22bdbf14f753984d86c29308fbbdc0f14a4b9618b14c0ac1666a36b46f5` |
| `mods/create-avionics.pw.toml` | [Create: Avionics — ComputerCraft for Aeronautics](https://modrinth.com/project/h4nsLvjf/version/5ONoEedX) | [MIT](https://api.modrinth.com/v2/project/h4nsLvjf) | both | matched; listed | [download](https://cdn.modrinth.com/data/h4nsLvjf/versions/5ONoEedX/create_avionics-neoforge-1.21.1-0.7.0.jar) `64723fe03ce3e2aaeb623bf7976c4ff088b43e1ed8730a4394489d3c77e952547b64a913929da489454e3c5bbd4925e76a3e71eeaf74f5fb933c3b81dd22dc04` |
| `mods/create-cc-tweaked.pw.toml` | [CC: Tweaked](https://modrinth.com/project/gu7yAYhd/version/KNdTEfUA) | [LicenseRef-CCPL](https://api.modrinth.com/v2/project/gu7yAYhd) | both | matched; listed | [download](https://cdn.modrinth.com/data/gu7yAYhd/versions/KNdTEfUA/cc-tweaked-1.21.1-forge-1.121.0.jar) `042f9c2de7f73f83dbe848c79ddab6383ecef5e6c4a9b51f50fdcae70caa4759d4a2cf5d14e8a3ba4d94ce4a79340c4d2fe0c8b33c33a268e21b164021d25ae3` |
| `mods/create-connected.pw.toml` | [Create: Connected](https://modrinth.com/project/Vg5TIO6d/version/Xe7EqzfQ) | [AGPL-3.0-or-later](https://api.modrinth.com/v2/project/Vg5TIO6d) | both | matched; listed | [download](https://cdn.modrinth.com/data/Vg5TIO6d/versions/Xe7EqzfQ/create_connected-1.3.3-mc1.21.1.jar) `485675693980a266611669857fa9cd348e2a29140b87bf0a8ab3e13c3591422cceaa36b7a2eb90084d35ec1868c8eec9f924383bb4dada2dddcb72e9f09361b0` |
| `mods/create-cyber-goggles.pw.toml` | [Create: Cyber Goggles](https://modrinth.com/project/TlQAWQCY/version/TSuYI4my) | [MIT](https://api.modrinth.com/v2/project/TlQAWQCY) | client | matched; listed | [download](https://cdn.modrinth.com/data/TlQAWQCY/versions/TSuYI4my/create_cyber_goggles-1.21.1-8.8.0-neoforge.jar) `5e157623aac53c1a7155a6e1512822229e48e174058a34041c75cc62bb3d25d282fba8ccbc89c24873fd7e5fb1d591af7f9545c9280f7def2ac5a4f9d4b57aec` |
| `mods/create-deep-seas-lava-fix.pw.toml` | [Create: Deep Seas - Lava Fix](https://modrinth.com/project/NgqP2RZb/version/9LUKMhCi) | [MIT](https://api.modrinth.com/v2/project/NgqP2RZb) | both | matched; listed | [download](https://cdn.modrinth.com/data/NgqP2RZb/versions/9LUKMhCi/submarinefix-1.0.1.jar) `e16494197df88afd076f73ea75ad055167e15ec7c343aa3a137df34a3c4bb611f1eb956a37ef2fe3378caa6312eae37e8104335d0e9a4621657a946602c91c0a` |
| `mods/create-deep-seas.pw.toml` | [Create Deep Seas [BETA]](https://modrinth.com/project/mva5q4qZ/version/ZL3n46XL) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/mva5q4qZ) | both | matched; listed | [download](https://cdn.modrinth.com/data/mva5q4qZ/versions/ZL3n46XL/create_submarine-3.4.8.jar) `5e573aee265da263ddf183dc809c5ccb4fdd2b9d66663ba1edde17df8152ee3cae65d7c89f756282bdf4bdce4d87c607df8eeccd20354a069aef95ca3ee2e6c7` |
| `mods/create-dragons-plus.pw.toml` | [Create: Dragons Plus](https://modrinth.com/project/dzb1a5WV/version/b0u9vk8C) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/dzb1a5WV) | both | matched; listed | [download](https://cdn.modrinth.com/data/dzb1a5WV/versions/b0u9vk8C/CreateDragonsPlus-1.11.9.jar) `43299e49afe7132515aa8ad545b8c9566d90f12cfb39456b3d6e1ebc8e03f05787fbc420e7cc9495df4d6b585d13e7a4c4c7385f82f20aeb829c9491b725af53` |
| `mods/create-enchantment-industry.pw.toml` | [Create: Enchantment Industry](https://modrinth.com/project/JWGBpFUP/version/L6VSDdC4) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/JWGBpFUP) | both | matched; listed | [download](https://cdn.modrinth.com/data/JWGBpFUP/versions/L6VSDdC4/create-enchantment-industry-2.5.4b.jar) `c3d8511f5eec5a4ec7240f69cf6952038d72d4e32b48a0ace7b10d729a4073c1181e6dbcb2f1a1841480e5fc7bc7da3833b8ed4793dd0c3cc057eb8ac488eb3d` |
| `mods/create-pattern-schematics.pw.toml` | [Create: Pattern Schematics](https://modrinth.com/project/cpqKG67r/version/VSJhIkG2) | [MIT](https://api.modrinth.com/v2/project/cpqKG67r) | both | matched; listed | [download](https://cdn.modrinth.com/data/cpqKG67r/versions/VSJhIkG2/create_pattern_schematics-2.0.10.jar) `c55e7d708aab59990ea123b32b5ecca3cdd8a0409e441257e87ac2bc414c15a4976ed06fb4aea3f4c216c4951f519295bb111c896642fd80520bcfc9227e24ee` |
| `mods/create-tilting-controls.pw.toml` | [Create: Tilting Controls](https://modrinth.com/project/Q6i1uFzc/version/JA0tWO5a) | [MIT](https://api.modrinth.com/v2/project/Q6i1uFzc) | both | matched; listed | [download](https://cdn.modrinth.com/data/Q6i1uFzc/versions/JA0tWO5a/create_tilting_control-0.9.0.jar) `fb6f86fc5bdab6202f6b67804fd76f9710a0aeb4c8aa2c6f3871a79657bb573fff3b4e0cff8df15ac163965d50fcb9e294d32969e5e2b254dbc5e0d9e9589f15` |
| `mods/create-towed.pw.toml` | [Create: Towed](https://modrinth.com/project/TAs7EWEs/version/lyPZNTBl) | [MIT](https://api.modrinth.com/v2/project/TAs7EWEs) | both | matched; listed | [download](https://cdn.modrinth.com/data/TAs7EWEs/versions/lyPZNTBl/towed-1.2.0.jar) `8bb89ca6c611c92e54d550b4319cdbc6343828334c53f55aa565385a819a5162a7d50fd09fdc575e4cdf6cac226672ac7237d44d3b8df8a59b3c895137eadb87` |
| `mods/create-walking-steel.pw.toml` | [Create : Walking steel](https://modrinth.com/project/YDfSQUPe/version/QcrDonC0) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/YDfSQUPe) | both | matched; listed | [download](https://cdn.modrinth.com/data/YDfSQUPe/versions/QcrDonC0/create_walking_steel-1.0.0.jar) `1b702d926f51b4394cdcbe7a740bceee69b4f17a268f5b4b139049746d3dc0910fc2342857650dc9a32b67db2c8fdc32324047bc8261914e21eda469c740c6c2` |
| `mods/create.pw.toml` | [Create](https://modrinth.com/project/LNytGWDc/version/UjX6dr61) | [LicenseRef-Create-Mod-License](https://api.modrinth.com/v2/project/LNytGWDc) | both | matched; listed | [download](https://cdn.modrinth.com/data/LNytGWDc/versions/UjX6dr61/create-1.21.1-6.0.10.jar) `11cc8fc049d2f67f6548c7abfada6b82a3adb5c7ca410a742de04bbca76e03862c518721b88d806f6e6d768a4d68531fdb903a85859b25d1484d550cc7bafd4b` |
| `mods/curios.pw.toml` | [Curios API](https://modrinth.com/project/vvuO3ImH/version/yohfFbgD) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/vvuO3ImH) | both | matched; listed | [download](https://cdn.modrinth.com/data/vvuO3ImH/versions/yohfFbgD/curios-neoforge-9.5.1%2B1.21.1.jar) `5981a267686b744e7e3c227f78cbcd5267c14ac6979a28e814695f4589273998563147207fef4a5cdb7cdbdc39797cd95d9e4abadb55869f18e02a38d0654ae5` |
| `mods/deep-aether.pw.toml` | [Deep Aether](https://modrinth.com/project/gcHIih5B/version/MSW5emg8) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/gcHIih5B) | both | matched; listed | [download](https://cdn.modrinth.com/data/gcHIih5B/versions/MSW5emg8/deep_aether-1.21.1-1.1.5.1.jar) `f848fee0a8a73d0696bf721753af1b752b067791900a19a949ce9faa0adcf1f03b29f44e5ea945404c4505891b14dadab89009253cd31cc85c241c07fe9c5684` |
| `mods/do-a-barrel-roll.pw.toml` | [Do a Barrel Roll](https://modrinth.com/project/6FtRfnLg/version/Zj604q5O) | [GPL-3.0-only](https://api.modrinth.com/v2/project/6FtRfnLg) | both | matched; listed | [download](https://cdn.modrinth.com/data/6FtRfnLg/versions/Zj604q5O/do_a_barrel_roll-neoforge-3.7.3%2B1.21.jar) `dc4a76eacc44b17c444368fdf012c5b06cd9f88463f562cc1d275e2b4e8e15b5f141373fc65de9b56167355d7a406b1dbee691b6cf20a4026b61faadb1d93c17` |
| `mods/elytra-slot.pw.toml` | [Elytra Slot](https://modrinth.com/project/mSQF1NpT/version/RX6A02W1) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/mSQF1NpT) | both | matched; listed | [download](https://cdn.modrinth.com/data/mSQF1NpT/versions/RX6A02W1/elytraslot-neoforge-9.0.2%2B1.21.1.jar) `257af1e8de11634c561e617ac64ce2c452aebd86bd0a6ba2c4d164cee9746a30c093aa5e913d553b34ae4c235d5b17b40e5f95db18f2fea8f6e6361bd405d819` |
| `mods/emi-ores.pw.toml` | [EMI Ores](https://modrinth.com/project/sG4TqDb8/version/V2MXZKsX) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/sG4TqDb8) | both | matched; listed | [download](https://cdn.modrinth.com/data/sG4TqDb8/versions/V2MXZKsX/emi_ores-1.3%2B1.21.1%2Bneoforge.jar) `c5774be0eeda90253c4fa98aaf0006ecb50dbd62ef5027420385482cea21b3339abdfbe945ab1233101bac7f52663cd2860abde04941a818ac3da312d86fc4ee` |
| `mods/emi-recipe-sharing.pw.toml` | [EMI Recipe Sharing (EMIRS)](https://modrinth.com/project/hAwuJJg9/version/1ZPkYzR8) | [MIT](https://api.modrinth.com/v2/project/hAwuJJg9) | both | matched; listed | [download](https://cdn.modrinth.com/data/hAwuJJg9/versions/1ZPkYzR8/emirecipesharing-neoforge-1.21.1-1.0.4.jar) `d81134e722a74f09263554fde7e5568806eadefbcce9d5a4dc2db36a8385c5e9a3a7f669341dd141ec148c324b1b73f419699eafaf33cef704480102f893c2c1` |
| `mods/emi.pw.toml` | [EMI](https://modrinth.com/project/fRiHVvU7/version/5sIPA1To) | [MIT](https://api.modrinth.com/v2/project/fRiHVvU7) | both | matched; listed | [download](https://cdn.modrinth.com/data/fRiHVvU7/versions/5sIPA1To/emi-1.1.24%2B1.21.1%2Bneoforge.jar) `f4c45ed686fe617311d6debadcb6ace5963e66f8cfe0cfed398231f081f87407070efc7a73c8b695d158f1d87a97180737b9107a46771e77df2bc9a7dc715ebd` |
| `mods/emiffect.pw.toml` | [EMIffect](https://modrinth.com/project/705gWllI/version/S6Q6duUj) | [MIT](https://api.modrinth.com/v2/project/705gWllI) | client | matched; listed | [download](https://cdn.modrinth.com/data/705gWllI/versions/S6Q6duUj/emiffect-neoforge-2.1.6%2Bmc1.21.1.jar) `60db5a6c2649d58de5514f851cda63c3bef9eb46a827f1f587cca1fa935fe9f8ef8d0fdf3ed71adb4b58193a72f9ce7ea2e9d4d83e274ee70faa6265b4c80dd6` |
| `mods/emixx.pw.toml` | [EMI++](https://modrinth.com/project/AWMWYMwC/version/AwvnugPB) | [MIT](https://api.modrinth.com/v2/project/AWMWYMwC) | client | matched; listed | [download](https://cdn.modrinth.com/data/AWMWYMwC/versions/AwvnugPB/emixx-2.1.0.jar) `a44d9a9f3fd6a3112cafd84facbed8fc330ac7498f8be102d0ea1e12bb669b04728c8f89396d9225369bfe9141253429094c2bb23d548a0f7d79da0f24fd463a` |
| `mods/enchantment-descriptions.pw.toml` | [Enchantment Descriptions](https://modrinth.com/project/UVtY3ZAC/version/IktklYWh) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/UVtY3ZAC) | both | matched; listed | [download](https://cdn.modrinth.com/data/UVtY3ZAC/versions/IktklYWh/enchdesc-neoforge-1.21.1-21.1.11.jar) `b12eb7f5fe460b865d54c23aee04bb72ea47fd9681d29cf46d96ad672cbe8e5bb5cbce5b87baafc69146aee468c567cf6eeedc42fec08169fb4395c39ef92252` |
| `mods/entityculling.pw.toml` | [Entity Culling](https://modrinth.com/project/NNAgCjsB/version/DDaDZQ47) | [LicenseRef-tr7zw-Protective-License](https://api.modrinth.com/v2/project/NNAgCjsB) | client | matched; listed | [download](https://cdn.modrinth.com/data/NNAgCjsB/versions/DDaDZQ47/entityculling-neoforge-1.12.1-mc1.21.1.jar) `c1818837b0e43f67fa4cd2cfffc2d57c17e579b405b215dd627e3ea68d0c000b56a79614cd41f20451ea7a687e9e9de66afe871f0b9bcec680699445ea0d9fa3` |
| `mods/etched.pw.toml` | [Etched](https://modrinth.com/project/zi3Fnfmc/version/h6eJfwiW) | [GPL-3.0-only](https://api.modrinth.com/v2/project/zi3Fnfmc) | both | matched; listed | [download](https://cdn.modrinth.com/data/zi3Fnfmc/versions/h6eJfwiW/etched-5.1.0.jar) `cfbab71feeec3ea14686916349850a640d6ce51e763ac4f2486ed2cacd8c8042c9e457a51b0822fc7c05268370edbf59a322950cd37fbd1cb55c3b2575c3e4b9` |
| `mods/euphoria-patches.pw.toml` | [Euphoria Patches](https://modrinth.com/project/4H6sumDB/version/QMsRXtSJ) | [MPL-2.0](https://api.modrinth.com/v2/project/4H6sumDB) | client | matched; listed | [download](https://cdn.modrinth.com/data/4H6sumDB/versions/QMsRXtSJ/EuphoriaPatcher-1.10.5-r5.9.3-neoforge.jar) `19e5528f6284f68d28e9e8b17a9531bb0f8e0ab862e3ab93a1b53fe3f18765cfa38cc512e66c2d4b308e6783307d132e8b5c337db4a39b016d75e6830376070a` |
| `mods/exposure.pw.toml` | [Exposure](https://modrinth.com/project/hB899VmG/version/tjX0GpFW) | [MIT](https://api.modrinth.com/v2/project/hB899VmG) | both | matched; listed | [download](https://cdn.modrinth.com/data/hB899VmG/versions/tjX0GpFW/exposure-neoforge-1.21.1-1.9.21.jar) `920602f69d1b115956553a351538a0d75b48fc7a2df3a0c8c9c83b7f046d32a46c7b77ad530f9e4119d3b6e4ed405f76133aedbf3135e5ece12435e14a84fef4` |
| `mods/farmers-delight.pw.toml` | [Farmer's Delight](https://modrinth.com/project/R2OftAxM/version/XTVZDOol) | [MIT](https://api.modrinth.com/v2/project/R2OftAxM) | both | matched; listed | [download](https://cdn.modrinth.com/data/R2OftAxM/versions/XTVZDOol/FarmersDelight-1.21.1-1.3.4.jar) `1f6f8796469f747cff36f477b4f589a3d69613882399f9ee7f86db36c7bca9aa4828731f43db15dc6c7f5a4c1bbe3d4092a232e8cef010b09cec0581848fda90` |
| `mods/fastasyncbackups.pw.toml` | [Fast Async Backups](https://modrinth.com/project/dv7rPmU8/version/9MexhgnS) | [MIT](https://api.modrinth.com/v2/project/dv7rPmU8) | server | matched; listed | [download](https://cdn.modrinth.com/data/dv7rPmU8/versions/9MexhgnS/worldbackup-3.0.0.jar) `0caea6d5f0088c7c39121b3132f7cf7ba751ecd39975c56fca33d3096aebb9ee0cbca604f9c0978f204db43742d64f5f6b090750f7007acd551130e724447287` |
| `mods/ferrite-core.pw.toml` | [FerriteCore](https://modrinth.com/project/uXXizFIs/version/x7kQWVju) | [MIT](https://api.modrinth.com/v2/project/uXXizFIs) | both | matched; listed | [download](https://cdn.modrinth.com/data/uXXizFIs/versions/x7kQWVju/ferritecore-7.0.3-neoforge.jar) `19af89a2075bb10a63884fa853ebf84b02c79dc3242430ecdad056fd764fdcde367a7303276b329df01b0736e2ef264c5d80c7dc92c6aebd244f556a230bb417` |
| `mods/functional-storage.pw.toml` | [Functional Storage](https://modrinth.com/project/cO40ZIg3/version/FWnouoF2) | [MIT](https://api.modrinth.com/v2/project/cO40ZIg3) | both | matched; listed | [download](https://cdn.modrinth.com/data/cO40ZIg3/versions/FWnouoF2/functionalstorage-1.21.1-1.5.7.jar) `703292eb514d09ed34fb4cc889fc424a9816be145a931c29069a24ed6d21f5d9b46f4d8b3b1e224dabbdb95ecafe0fad32ad034debccf6545d89dd17cda634ce` |
| `mods/fuuu3xnx.pw.toml` | [Searchables](https://modrinth.com/project/fuuu3xnx/version/iEE85X0w) | [MIT](https://api.modrinth.com/v2/project/fuuu3xnx) | client | matched; listed | [download](https://cdn.modrinth.com/data/fuuu3xnx/versions/iEE85X0w/Searchables-neoforge-1.21.1-1.0.2.jar) `d0824bac1900142ac9a53e68f7ec3b4c0d33d9366bbd3f1d0d93eed860e5eb6b5e6f5a215a69bfffa70bcb48573ff49b5a12bbaa96096ceac6636000d506027a` |
| `mods/g1hivord.pw.toml` | [Resourceful Lib](https://modrinth.com/project/G1hIVOrD/version/x99nCLTm) | [MIT](https://api.modrinth.com/v2/project/G1hIVOrD) | both | matched; listed | [download](https://cdn.modrinth.com/data/G1hIVOrD/versions/x99nCLTm/resourcefullib-neoforge-1.21-3.0.12.jar) `a9d20e345faa9bcb297bd95ac9524205834804d1bb13518397dd4f7f62b352b08c3339ee7f7870d3669078ceeb33d5c31ea527aecce4b31d62ec1ff7d8b562c8` |
| `mods/geckolib.pw.toml` | [Geckolib](https://modrinth.com/project/8BmcQJ2H/version/Grwn5rUB) | [MIT](https://api.modrinth.com/v2/project/8BmcQJ2H) | both | matched; listed | [download](https://cdn.modrinth.com/data/8BmcQJ2H/versions/Grwn5rUB/geckolib-neoforge-1.21.1-4.9.3.jar) `8dfa5f8c57224a5e34e5098367ea9819ca6dc9c11357cd3062c16da3455c8bd1a483098af7383debc4b9ce8e4d7ab3fdc799b415644eb829da83eb72a7335dfd` |
| `mods/geophilic.pw.toml` | [Geophilic](https://modrinth.com/project/hl5OLM95/version/5kFV8CEz) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/hl5OLM95) | server | matched; listed | [download](https://cdn.modrinth.com/data/hl5OLM95/versions/5kFV8CEz/Geophilic%20v3.7.mod.jar) `7731d6d7f85af0dc9eb232138b1dc1096f083d13a9f3e592b84f6c89a97cca0c642c68d5943e0e63bd35e93002708b945554991f519b754a04c6eec058305c19` |
| `mods/guard-villagers.pw.toml` | [Guard Villagers](https://modrinth.com/project/H1sntfo8/version/JyXugpy2) | [LicenseRef-Custom](https://api.modrinth.com/v2/project/H1sntfo8) | both | matched; listed | [download](https://cdn.modrinth.com/data/H1sntfo8/versions/JyXugpy2/guardvillagers-2.4.12-1.21.1.jar) `2b25eaace0b7ec4ca09ad9c428bd3ee64567bc540bf03e21231b098498a4f95f9f02da5161841e8ec48eabce6e64b49b59995d13a4cebf4efd49feb0dca1e13e` |
| `mods/handcrafted.pw.toml` | [Handcrafted](https://modrinth.com/project/pJmCFF0p/version/JfqnpP2Z) | [LicenseRef-Terrarium-Licence](https://api.modrinth.com/v2/project/pJmCFF0p) | both | matched; listed | [download](https://cdn.modrinth.com/data/pJmCFF0p/versions/JfqnpP2Z/handcrafted-neoforge-1.21.1-4.0.3.jar) `4ff5fb2aa9582b886d03f647fe9b8c12a828d29a1787e9c9b463be18192ea798e6a4ac83479623042791bce0bacbf6e3e2c2e9ef086640aeeb6970d3404e7ee4` |
| `mods/immediatelyfast.pw.toml` | [ImmediatelyFast](https://modrinth.com/project/5ZwdcRci/version/EJzmEPZV) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/5ZwdcRci) | client | matched; listed | [download](https://cdn.modrinth.com/data/5ZwdcRci/versions/EJzmEPZV/ImmediatelyFast-NeoForge-1.6.15%2B1.21.1.jar) `c115cad7b060373fc597aae08c685e2d56f173b88b792a4a2c229e222f8da293b99865e9553cf716483d3c3d6a18f31c51c5dd55be22d4625ed2c962d7b94fd0` |
| `mods/inventory-essentials.pw.toml` | [Inventory Essentials](https://modrinth.com/project/Boon8xwi/version/B2gBjJSj) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/Boon8xwi) | both | matched; listed | [download](https://cdn.modrinth.com/data/Boon8xwi/versions/B2gBjJSj/inventoryessentials-neoforge-1.21.1-21.1.20.jar) `70687fe3abd640cd6f9145e107b58b1b11a94c2cbb67cd8e5aa9a924b33e9532fe8bd6a47026250d65f379c89202a67eb32ab74105cc717b70871a0481925a9c` |
| `mods/iris.pw.toml` | [Iris Shaders](https://modrinth.com/project/YL57xq9U/version/KduFYu4t) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/YL57xq9U) | client | matched; listed | [download](https://cdn.modrinth.com/data/YL57xq9U/versions/KduFYu4t/iris-neoforge-1.8.14-beta.1%2Bmc1.21.1.jar) `33fddb430e16222902eac75b8b3d57c381b0f3cc729f3b56c4628df12ca108f23a0b11e2feb167923d6d14d1fc7e8ee1a977ec421b19d1951bdca74c4092b9c5` |
| `mods/irons-lib.pw.toml` | [Iron's Lib](https://modrinth.com/project/9nfaJPtX/version/dgH7P81J) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/9nfaJPtX) | both | matched; listed | [download](https://cdn.modrinth.com/data/9nfaJPtX/versions/dgH7P81J/irons_lib-1.21.1-2.3.0.jar) `74c609a583af1547c36ad39a7f89074a221f106fad5a246810d4921f91d0fc2df5660ef75f47f33e5f546cc51147d78ecbcff883da4a53f24002311697d0a99b` |
| `mods/irons-spells-n-spellbooks.pw.toml` | [Iron's Spells 'n Spellbooks](https://modrinth.com/project/s4OWxYQQ/version/slKLosTb) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/s4OWxYQQ) | both | matched; listed | [download](https://cdn.modrinth.com/data/s4OWxYQQ/versions/slKLosTb/irons_spellbooks-1.21.1-3.16.3.jar) `fd782f98c6c59b193c4832f33775291d2a7e639e1e23dd47510bfb494d99d182bec1253566b9394f96c733a0d0108be34bd729614b82dc29e55e096fdeb96f5b` |
| `mods/jade.pw.toml` | [Jade 🔍](https://modrinth.com/project/nvQzSEkH/version/eYz2YBGT) | [CC-BY-NC-SA-4.0](https://api.modrinth.com/v2/project/nvQzSEkH) | both | matched; listed | [download](https://cdn.modrinth.com/data/nvQzSEkH/versions/eYz2YBGT/Jade-1.21.1-NeoForge-15.10.6.jar) `dad9755dce8d85d914fc4df2baa0211f13e5839a71c1925fdd01f69081a95e30a2934e6273f8b01f0169adebe7a9dae57a8d904de0c4cb36dc17369bb474f0f2` |
| `mods/joy-of-creation.pw.toml` | [Aeronautics: Joy of Creation](https://modrinth.com/project/9hwV1OSS/version/Z7bLLekT) | [GPL-3.0-or-later](https://api.modrinth.com/v2/project/9hwV1OSS) | both | matched; listed | [download](https://cdn.modrinth.com/data/9hwV1OSS/versions/Z7bLLekT/joc-1.2.1.jar) `c001fa514007988b3f986f33436da7193798a8691be0b8f34b054c1b91d33bb8e4c78b77f568495083dd23ae53cec56fe4e6eb25af0bbacd4ebac20c690b7eee` |
| `mods/kambrik.pw.toml` | [Kambrik](https://modrinth.com/project/zfbCkvdZ/version/rCSmCZpX) | [MPL-2.0](https://api.modrinth.com/v2/project/zfbCkvdZ) | both | matched; listed | [download](https://cdn.modrinth.com/data/zfbCkvdZ/versions/rCSmCZpX/kambrik-neoforge-8.0.0-beta.2.jar) `c110728232ca6eb63df43c404cc1e9c6c4e1ba22f266de71faa665a2a07efaef2941fae13117a496782747ae3f84b1706fb017a860cc0ff7876077d4f0d91984` |
| `mods/kotlin-for-forge.pw.toml` | [Kotlin for Forge](https://modrinth.com/project/ordsPcFz/version/9ZlVvei8) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/ordsPcFz) | both | matched; listed | [download](https://cdn.modrinth.com/data/ordsPcFz/versions/9ZlVvei8/kotlinforforge-5.13.0-all.jar) `64a26f73e3299ad09b350d3421e3f97a5ccd158d1936fb50fc57f3c88bf6fd33814568bf43a0886f79ada4be65d65d232d9e20a901833150ec5b89a01c46d459` |
| `mods/legendary-tooltips.pw.toml` | [Legendary Tooltips](https://modrinth.com/project/atHH8NyV/version/BabRJO04) | [CC-BY-NC-ND-4.0](https://api.modrinth.com/v2/project/atHH8NyV) | client | matched; listed | [download](https://cdn.modrinth.com/data/atHH8NyV/versions/BabRJO04/LegendaryTooltips-1.21.1-neoforge-1.5.5.jar) `3c0de6b6597a57b0fc3a134dde03ea3aeed0a7d64db63def8eda182c8bb7717293d2e4753887dcecaa27e17051c308269039eec6e74186d5eede68f98e74feeb` |
| `mods/lithium.pw.toml` | [Lithium](https://modrinth.com/project/gvQqBUqZ/version/DDUrRVCA) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/gvQqBUqZ) | both | matched; listed | [download](https://cdn.modrinth.com/data/gvQqBUqZ/versions/DDUrRVCA/lithium-neoforge-0.15.4%2Bmc1.21.1.jar) `2735da2088b88a8bdcd4ad02a2b6fffbfd3925557cefd4fa54b5477dfb9e582ea7f521300c060f57dff1325dd21bff276b7333363ad3371ed6893e3de9eca9cd` |
| `mods/lithostitched.pw.toml` | [Lithostitched](https://modrinth.com/project/XaDC71GB/version/cZu4cHY3) | [MIT](https://api.modrinth.com/v2/project/XaDC71GB) | both | matched; listed | [download](https://cdn.modrinth.com/data/XaDC71GB/versions/cZu4cHY3/lithostitched-1.8.1-neoforge-21.1.jar) `6c02b8b269269d5aa84cb03bf824a1b5d52838e806c2fec8727eb4049925592dac9bb65c996858751fbb722f22ac59c4be09860e1f01e8f7b97c95be3faf7a57` |
| `mods/mbakmtvl.pw.toml` | [Balm](https://modrinth.com/project/MBAkmtvl/version/gMedgtzL) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/MBAkmtvl) | both | matched; listed | [download](https://cdn.modrinth.com/data/MBAkmtvl/versions/gMedgtzL/balm-neoforge-1.21.1-21.0.67.jar) `ad4f4df829b1195446486df818c2c1f0bf6738cb1b30cfdbf9eae4855ce62a66b00f2dc5e0a87409f25ce4eba9bd5c94e1b10d1940af451d5ef7dd7f4b3d8ebd` |
| `mods/modernfix.pw.toml` | [ModernFix](https://modrinth.com/project/nmDcB62a/version/ZDZENbHH) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/nmDcB62a) | both | matched; listed | [download](https://cdn.modrinth.com/data/nmDcB62a/versions/ZDZENbHH/modernfix-neoforge-5.27.27%2Bmc1.21.1.jar) `af14a35e51f1c5d94139c6225ae641e8b0ded5a8c68eb4806cf28025d6c043455ac289902cd6b854a867320ab845ad619b186d02b8341822faf03f4476dec555` |
| `mods/mouse-tweaks.pw.toml` | [Mouse Tweaks](https://modrinth.com/project/aC3cM3Vq/version/9I21YYxf) | [BSD-3-Clause](https://api.modrinth.com/v2/project/aC3cM3Vq) | client | matched; listed | [download](https://cdn.modrinth.com/data/aC3cM3Vq/versions/9I21YYxf/MouseTweaks-neoforge-mc1.21-2.26.1.jar) `f95c0cc881211ee0442434976775e07aae40b4a2ba4e3a85455bc57ca9d3c991e239cd98374a8abd442dc9c378dcd9001e2caa1bf69991d424b5652dd7f3483b` |
| `mods/nt86wuer.pw.toml` | [UniLib](https://modrinth.com/project/nT86WUER/version/ClsEQJGw) | [MIT](https://api.modrinth.com/v2/project/nT86WUER) | client | matched; listed | [download](https://cdn.modrinth.com/data/nT86WUER/versions/ClsEQJGw/UniLib-1.2.1%2B1.21.1-neoforge.jar) `6036a114ea386edb99e25314d36090ea9b2378c77526ec060a3dcea86c464e46ac9b3cc10cf061a1d6df475c2f80b40aaed7f4233af5da8902a497ce97a5512e` |
| `mods/numismatics.pw.toml` | [Create: Numismatics](https://modrinth.com/project/Jdbbtt0i/version/kVi3TESX) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/Jdbbtt0i) | both | matched; listed | [download](https://cdn.modrinth.com/data/Jdbbtt0i/versions/kVi3TESX/CreateNumismatics-1.1.0%2Bneoforge-mc1.21.1.jar) `f0a8e65828f4a36c500f4f2cad99dce89f4899711f3ebe4b8a691bf26a8be9ac8f83386507f87aaead712ab8c5f8a847cd06befb1927cb1f81de95f6cb6b7754` |
| `mods/observable.pw.toml` | [Observable](https://modrinth.com/project/VYRu7qmG/version/f8lSH3bs) | [MPL-2.0](https://api.modrinth.com/v2/project/VYRu7qmG) | both | matched; listed | [download](https://cdn.modrinth.com/data/VYRu7qmG/versions/f8lSH3bs/observable-5.4.4.jar) `e594ed3a4a211158db1282202a48ded9b824d2f326e985d86116ad1709b6111cf41eba3f6ad9a4a84a8053bc8a641f955c1d4090b5776bfb9448580c26816185` |
| `mods/open-loader.pw.toml` | [Open Loader](https://modrinth.com/project/KwWsINvD/version/Szobbnyh) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/KwWsINvD) | both | matched; listed | [download](https://cdn.modrinth.com/data/KwWsINvD/versions/Szobbnyh/OpenLoader-neoforge-1.21.1-21.1.5.jar) `3a4b0b6605f30b98a9d26954f8e211e6422f1f6402d400a9f9eb32a5af065da808dd3648a839dd60e47e50c8075b6a71624e142e50fb61273a6ba505bf6b1d09` |
| `mods/owo-lib.pw.toml` | [oωo (owo-lib)](https://modrinth.com/project/ccKDOlHs/version/wbdHEItB) | [MIT](https://api.modrinth.com/v2/project/ccKDOlHs) | both | matched; listed | [download](https://cdn.modrinth.com/data/ccKDOlHs/versions/wbdHEItB/owo-lib-neoforge-0.12.15.6-beta.1%2B1.21.jar) `fc843ef350c4af6748d9fd6ecd3c28f96262cf46d46a8329029f49ea4f9eb87238113a8a415e8bba2c4f346c718bf450194f6f5823dfbf1ae7312529a81c3e5c` |
| `mods/patchouli.pw.toml` | [Patchouli](https://modrinth.com/project/nU0bVIaL/version/BIogJv2D) | [CC-BY-NC-SA-3.0](https://api.modrinth.com/v2/project/nU0bVIaL) | both | matched; listed | [download](https://cdn.modrinth.com/data/nU0bVIaL/versions/BIogJv2D/Patchouli-1.21.1-93-NEOFORGE.jar) `0b5c172db9a6eeecb5ca44b359a83548c3a60be7ff313959acdfc1e5b8039736c18e57e947d435b52d06da31159d2d02ea36e5742668dbc826308a4c99e4039f` |
| `mods/playeranimator.pw.toml` | [playerAnimator](https://modrinth.com/project/gedNE4y2/version/HJZB6bmA) | [MIT](https://api.modrinth.com/v2/project/gedNE4y2) | both | matched; listed | [download](https://cdn.modrinth.com/data/gedNE4y2/versions/HJZB6bmA/player-animation-lib-forge-2.0.4%2B1.21.1.jar) `fc00450fb6c95ec1779021bdc726122dacb5915c6baddaacc981cd221b01b8db35f2a0dfde5d6fa6766d877266dc82f58854f571ea53cc5c4d468b80e1548a5f` |
| `mods/polymorph.pw.toml` | [Polymorph](https://modrinth.com/project/tagwiZkJ/version/9yWvrF5o) | [LGPL-3.0-or-later](https://api.modrinth.com/v2/project/tagwiZkJ) | both | matched; listed | [download](https://cdn.modrinth.com/data/tagwiZkJ/versions/9yWvrF5o/polymorph-neoforge-1.2.0%2B1.21.1.jar) `dce77fffebae80532fec39d35c9c8b5817ba756bb03569022cc0854a8a6cf1868690f91451b587bd60d813e8403b5de91adbc324796bc423ef28deecfb13c775` |
| `mods/prickle.pw.toml` | [Prickle](https://modrinth.com/project/aaRl8GiW/version/EE1FHDyD) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/aaRl8GiW) | both | matched; listed | [download](https://cdn.modrinth.com/data/aaRl8GiW/versions/EE1FHDyD/prickle-neoforge-1.21.1-21.1.11.jar) `154d42795ccf1f3e07714775cdb82fd5db17574319286ced13d86b0456b64e4cf5bb89ffbcbfcefce67b73ed0b83e4e2944e493d79d9a385ff9de23006ee7bf5` |
| `mods/qagbst4m.pw.toml` | [Puzzles Lib](https://modrinth.com/project/QAGBst4M/version/kmN5PWk9) | [MPL-2.0](https://api.modrinth.com/v2/project/QAGBst4M) | both | matched; listed | [download](https://cdn.modrinth.com/data/QAGBst4M/versions/kmN5PWk9/puzzleslib-v21.1.66-mc1.21.1%2Bneoforge.jar) `d265016586d39d7e0ac63b064fcad6fd64df79ce885ae81aa1d7a51ba32b4c6849c4b3021b563667eb392599512fe193adfa52b40d99a101ab411dd0b5c5d484` |
| `mods/resourcify.pw.toml` | [Resourcify](https://modrinth.com/project/RLzHAoZe/version/5KyUPNjh) | [LGPL-3.0-only](https://api.modrinth.com/v2/project/RLzHAoZe) | client | matched; listed | [download](https://cdn.modrinth.com/data/RLzHAoZe/versions/5KyUPNjh/Resourcify%20%281.21.1-neoforge%29-1.8.7.jar) `7549767df4e4824ff089d83fa94d9106fc36f06ddcd8659301c9eadd83675e6e315b51d529e39a68b19e7c5b7597541b63e6c7b6e6abc1696ded675b99297338` |
| `mods/sable-floaters.pw.toml` | [Sable: Floaters](https://modrinth.com/project/kjqs1O8F/version/PjmCUp0h) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/kjqs1O8F) | both | matched; listed | [download](https://cdn.modrinth.com/data/kjqs1O8F/versions/PjmCUp0h/sablefloaters-1.0.1.jar) `e50954360759db69c346375759316326e60bd796b8819ec1743060c8dec2525e9f988df453409826866b732cc5f7ddf0479ff62a6c29a9b7d52ceab6bc17d3a6` |
| `mods/sable.pw.toml` | [Sable](https://modrinth.com/project/T9PomCSv/version/fg9dTRz9) | [LicenseRef-PolyForm-Shield-License-1.0.0](https://api.modrinth.com/v2/project/T9PomCSv) | both | matched; listed | [download](https://cdn.modrinth.com/data/T9PomCSv/versions/fg9dTRz9/sable-neoforge-1.21.1-2.0.6.jar) `76d293ce751a01cb9c095a3659b0a41e03e005480bc9d76dfdc73ec7c2eabf7923740c7b077921d42616673c496cd5143569f2085ddcebe174fd91d81e2a04b8` |
| `mods/servercore.pw.toml` | [ServerCore](https://modrinth.com/project/4WWQxlQP/version/6N9hXiRa) | [MIT](https://api.modrinth.com/v2/project/4WWQxlQP) | both | matched; listed | [download](https://cdn.modrinth.com/data/4WWQxlQP/versions/6N9hXiRa/servercore-neoforge-1.5.19%2B1.21.1.jar) `55b97df4cc46f52db85b96487188d73c62d511229d98859991c115414c5f1ab37f2f40a0f2edb5692220aa94d6c48b392b0a2d8593b3c3381b1fcbde2a728c8f` |
| `mods/sodium.pw.toml` | [Sodium](https://modrinth.com/project/AANobbMI/version/uMOpc5uV) | [LicenseRef-Polyform-Shield-1.0.0](https://api.modrinth.com/v2/project/AANobbMI) | client | matched; listed | [download](https://cdn.modrinth.com/data/AANobbMI/versions/uMOpc5uV/sodium-neoforge-0.8.13%2Bmc1.21.1.jar) `4f537696af95411e9daf15795fb5fcbc49913d488a96fa912fa8f1d7db408710995e8a1461190f3cd0f8217bf9e35e9539176592428ed587ca2d7aa84450a390` |
| `mods/sophisticated-backpacks.pw.toml` | [Sophisticated Backpacks](https://modrinth.com/project/TyCTlI4b/version/tJnK2DE1) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/TyCTlI4b) | both | matched; listed | [download](https://cdn.modrinth.com/data/TyCTlI4b/versions/tJnK2DE1/sophisticatedbackpacks-1.21.1-3.26.21.2249.jar) `1373f5cdf9093e9613c82d429b6670538bf0fa1a397f5cc1e5e807fca0debd77139de67764c111bc369eea4cc1a395bbd790ec337413353fd1c987b7d9376249` |
| `mods/sophisticated-core.pw.toml` | [Sophisticated Core](https://modrinth.com/project/nmoqTijg/version/hhok4NTk) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/nmoqTijg) | both | matched; listed | [download](https://cdn.modrinth.com/data/nmoqTijg/versions/hhok4NTk/sophisticatedcore-1.21.1-1.5.38.2484.jar) `cb3db5eca2a381507f3d1f9c3b14d5dab123252c602ffbe4fefe01d2daf3710309dc65c301b8ce20bda979f38bde4938d4d22946961090b7b37a40c1fa844615` |
| `mods/sophisticated-storage.pw.toml` | [Sophisticated Storage](https://modrinth.com/project/hMlaZH8f/version/acJAaBrG) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/hMlaZH8f) | both | matched; listed | [download](https://cdn.modrinth.com/data/hMlaZH8f/versions/acJAaBrG/sophisticatedstorage-1.21.1-1.6.19.2234.jar) `ff24a1ec11cb4a9734e2dbd7e91a2fe44b54bfaee2d9899e9181f9eb33a37f29dd5156e0954f8d5cc14e405d5e61a4b01998611cfcbeb0a64ab8c665d16f5ae7` |
| `mods/spark.pw.toml` | [spark](https://modrinth.com/project/l6YH9Als/version/v5qtqRQi) | [GPL-3.0-only](https://api.modrinth.com/v2/project/l6YH9Als) | both | matched; listed | [download](https://cdn.modrinth.com/data/l6YH9Als/versions/v5qtqRQi/spark-1.10.124-neoforge.jar) `f86ce34f2759c69df82578c397ff55b666c84626229a98f598458b960c21b38c95d6bfef4772af7f963c4f4868e5e2d9aef6b99c1d51bab55bf45e0e6e6b5ed4` |
| `mods/sparsestructures.pw.toml` | [Sparse Structures](https://modrinth.com/project/qwvI41y9/version/MoJZpi20) | [MIT](https://api.modrinth.com/v2/project/qwvI41y9) | both | matched; listed | [download](https://cdn.modrinth.com/data/qwvI41y9/versions/MoJZpi20/sparsestructures-neoforge-1.21.1-3.0.jar) `adef915104fe7a010b7e3305f3bb85c3336cc764fb2b8c6dfec3b749e08d0d0b7d36b6ca470699ec85ba2474d6c726d96a2bb9c1952668202d9dfe0382fbdae9` |
| `mods/supplementaries.pw.toml` | [Supplementaries](https://modrinth.com/project/fFEIiSDQ/version/ry2Njtnv) | [LicenseRef-Supplementaries-Team-License](https://api.modrinth.com/v2/project/fFEIiSDQ) | both | matched; listed | [download](https://cdn.modrinth.com/data/fFEIiSDQ/versions/ry2Njtnv/supplementaries-1.21.1-4.1.1-neoforge.jar) `4acaddb2c7ff2cd93819fade6553b233f50ad084f8dbf1e8ad492eebc79cf1a4b477c46c775cf7fb7d93881d562d29f4e0de58701713a77cac03b72b31a04060` |
| `mods/tectonic.pw.toml` | [Tectonic](https://modrinth.com/project/lWDHr9jE/version/n4iyW7aB) | [MIT](https://api.modrinth.com/v2/project/lWDHr9jE) | both | matched; listed | [download](https://cdn.modrinth.com/data/lWDHr9jE/versions/n4iyW7aB/tectonic-3.0.28-neoforge-21.1.jar) `e07b9cb54f078b7bf74c925c5cebd6643f0b4c210b8f94474e68659b69468ece7d61432f70eafe7abaa1dfa798e4638aad297987c121dc127588c2623b7f7a81` |
| `mods/titanium.pw.toml` | [Titanium](https://modrinth.com/project/1Ro7m06l/version/ipoFMkfv) | [MIT](https://api.modrinth.com/v2/project/1Ro7m06l) | both | matched; listed | [download](https://cdn.modrinth.com/data/1Ro7m06l/versions/ipoFMkfv/titanium-1.21-4.0.56.jar) `e41f1cbbc04a5aa80ef24c377587e1eca837e1f8e7cfa2526f8f3efd6e9209875e9aa87c9964132c76e2b1d429096c28d03512cac490a52fc0dcbd70a23d8496` |
| `mods/tmrv.pw.toml` | [TooManyRecipeViewers](https://modrinth.com/project/yFypjcfd/version/pEhG9g9P) | [LicenseRef-OSL-3.0](https://api.modrinth.com/v2/project/yFypjcfd) | client | matched; listed | [download](https://cdn.modrinth.com/data/yFypjcfd/versions/pEhG9g9P/toomanyrecipeviewers-0.9.0%2Bmc.21.1.jar) `d3f628928fd823dd65ffdfcf8097b5af873287616e85ce3bab7e777f6db5d5edbb792f509b8ac33e786191b5a53ea6fd8e72eab1ccaa738582ea45cdfccaa0b7` |
| `mods/trashslot.pw.toml` | [TrashSlot](https://modrinth.com/project/vRYk0bv7/version/HY8Ybozd) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/vRYk0bv7) | both | matched; listed | [download](https://cdn.modrinth.com/data/vRYk0bv7/versions/HY8Ybozd/trashslot-neoforge-1.21.1-21.1.11.jar) `4d3b7e5a103829d4cc5adafa18e05071f59ed1eb16ef198890b615e000aaa2d8447f9651a60c981886cbeb137c96abace32e235527f9d818b06ff7ae473d9cd2` |
| `mods/twkfqtec.pw.toml` | [Moonlight Lib](https://modrinth.com/project/twkfQtEc/version/yBea1yLM) | [LicenseRef-LGPL-with-additional-dependency-clause](https://api.modrinth.com/v2/project/twkfQtEc) | both | matched; listed | [download](https://cdn.modrinth.com/data/twkfQtEc/versions/yBea1yLM/moonlight-1.21.1-3.8.3-neoforge.jar) `7b6479af8052419080bb1f5d28742daeef38a62bf33f2b47b70a1dafb01a06afd485cbc22e9f95c210e72b62364b96f539257dc8e03f5631a586ee9c4b5121bf` |
| `mods/uy4cnpcm.pw.toml` | [Bookshelf](https://modrinth.com/project/uy4Cnpcm/version/1sdJl7J1) | [LGPL-2.1-only](https://api.modrinth.com/v2/project/uy4Cnpcm) | both | matched; listed | [download](https://cdn.modrinth.com/data/uy4Cnpcm/versions/1sdJl7J1/bookshelf-neoforge-1.21.1-21.1.81.jar) `78d4577a8e8fbb241216968475dd73f5b9e5efeb7da802b18a4e6c290e49af6cb4a5676e9855d0d8ff3613f967812e4bd363bbb9196c17c954d19454f84b2214` |
| `mods/visual-workbench.pw.toml` | [Visual Workbench](https://modrinth.com/project/kfqD1JRw/version/3646RfLS) | [MPL-2.0](https://api.modrinth.com/v2/project/kfqD1JRw) | both | matched; listed | [download](https://cdn.modrinth.com/data/kfqD1JRw/versions/3646RfLS/VisualWorkbench-v21.1.2-1.21.1-NeoForge.jar) `3737a436143acc1c6f80d0633371dafb4e24026d585bf5afa80421e1d1d6bbd2243d040c43a70d6796377227c0762d058c27c2b16a3fb20d0c2602bd04ae2038` |
| `mods/vs-sable-hose-connectors.pw.toml` | [VS / Sable Hose Connectors](https://modrinth.com/project/YaZEkFmd/version/2UHpqeLs) | [MIT](https://api.modrinth.com/v2/project/YaZEkFmd) | both | matched; listed | [download](https://cdn.modrinth.com/data/YaZEkFmd/versions/2UHpqeLs/VS-Sable-HoseConnectors-0.2.2-1.21.1.jar) `601e1ba5f4d25cba01bf1cfce3e55cf5ecae0f14f7b1a072742a30f59af769636edf83c49ec0eb1a4ea67a5478687df69400bfe96f48ad136c92f09923b8f9ea` |
| `mods/xaeros-minimap.pw.toml` | [Xaero's Minimap](https://modrinth.com/project/1bokaNcj/version/irjR7dHk) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/1bokaNcj) | both | matched; listed | [download](https://cdn.modrinth.com/data/1bokaNcj/versions/irjR7dHk/xaerominimap-neoforge-1.21.1-26.6.0.jar) `d56b93ddb921285624b491d6a85aba23748bec9974867399c881c257eb25a746df92a735473adf3a6875e0928a56ff78245d5238eb9207b0e45c3fec20c896dc` |
| `mods/xaeros-world-map.pw.toml` | [Xaero's World Map](https://modrinth.com/project/NcUtCpym/version/SnQ4SoDe) | [LicenseRef-All-Rights-Reserved](https://api.modrinth.com/v2/project/NcUtCpym) | both | matched; listed | [download](https://cdn.modrinth.com/data/NcUtCpym/versions/SnQ4SoDe/xaeroworldmap-neoforge-1.21.1-1.47.0.jar) `4d2d78bc85afa002f682ef344b7284cf1baa4903cc5a11cd1d7bd260ac63952580ae717bab47079540ead633cdd5d8e4fdf230dc99a68bcb7a269500e7dada13` |
| `shaderpacks/complementary-reimagined.pw.toml` | [Complementary Shaders - Reimagined](https://modrinth.com/project/HVnmMxH1/version/Bqen1mJX) | [LicenseRef-Custom](https://api.modrinth.com/v2/project/HVnmMxH1) | client | matched; listed | [download](https://cdn.modrinth.com/data/HVnmMxH1/versions/Bqen1mJX/ComplementaryReimagined_r5.9.3.zip) `45304b1d7862afdb2177b7e6226fc9c6737911d17a4ad46cc9c519ca4deb935f05072cd337cd8b19a15bb8062b57b54eceec7bdee4cd572d94858e2946d37d85` |

<a id="priority-restrictions-and-version-discrepancies"></a>
### Priority restrictions and version discrepancies

- The exact Moonlight Lib 3.8.3 JAR's SHA-512 matched the recorded pin. Its embedded `LICENSE_Moonlight Lib.md` is **Supplementaries Team License v1.5**, even though the current Modrinth project field reports an LGPL license with an additional clause. The exact Supplementaries 4.1.1 JAR also matched its pin and embeds `LICENSE_Supplementaries.md`, Supplementaries Team License v1.6. Both embedded licenses state that public redistribution and commercial use are prohibited, and condition modpack use on obtaining an unmodified file from the authors' official sources without directly bundling it. The linked [upstream license text](https://github.com/MehVahdJukaar/Moonlight/blob/1.20/license.md) is v1.4, so it is supporting context, not a substitute for reading the exact JARs. Treat the difference between Moonlight's API label and exact JAR as an unresolved rights issue; do not mirror either JAR or assume the stated modpack clause clears a particular channel or commercial use.
- Exact SHA-512-verified 3D Skin Layers 1.11.4 and EntityCulling 1.12.1 JARs contain their [tr7zw Protective License](https://github.com/tr7zw/3d-Skin-Layers/blob/1.17/LICENSE) and [EntityCulling license](https://github.com/tr7zw/EntityCulling/blob/1.18/LICENSE-EntityCulling), respectively. Both include restrictions on commercial advantage and compensation and a notice requirement. Review proposed use and any distribution mechanism against the exact texts; an API link does not establish independent rehosting rights.
- The current project fields identify Prism, Iceberg and Legendary Tooltips as CC-BY-NC-ND-4.0, Aeronautics Camera Sync as CC-BY-ND-4.0, Jade as CC-BY-NC-SA-4.0 and Patchouli as CC-BY-NC-SA-3.0. The six exact pinned JARs were SHA-512 verified and had no filenames containing `license`; those project labels alone do not establish version-specific coverage or additional asset terms. In particular, the [CC BY-NC-ND 4.0 terms](https://creativecommons.org/licenses/by-nc-nd/4.0/) restrict commercial use and distribution of modified material and require attribution; confirm the applicable grant and use before any distribution.
- Eighteen projects currently report an All Rights Reserved custom license label. The inventory's exact Modrinth references are evidence of a platform listing, not a blanket grant to rehost a JAR or add it to another update channel. The four previously documented Complementary, Sparse Structures, Tectonic and Create: Connected issues remain independently gated.

<a id="indexed-overrides"></a>
### Indexed overrides

The following files are included directly rather than merely referenced. Hashes are SHA-256 as captured in the index. Their inclusion here does not establish authorship or distribution permission; assess exact content, provenance and applicable notices before publication.

| Path | SHA-256 |
| --- | --- |
| `config/create_connected-common.toml` | `784622c3f8e97e2d0bd21e2a26c060b8c52106f48d5da0324269a8e16e4dcdb0` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_amber_fan_dyeing_catalyst.json` | `43436ddf44d82a95ea60a180de6b0b2ae1c818674f86e2e935f759cd95b4fbe6` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_aqua_fan_dyeing_catalyst.json` | `04b8d46456c2ed52689d1f7061fe06f7180f8508a0dba570ed9b7e49381b85ec` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_beige_fan_dyeing_catalyst.json` | `9fd3c28c4eaa6792f2e0a43571c95e8fb6e5c6596d8c25bfaa6342e6f4a9d275` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_coral_fan_dyeing_catalyst.json` | `ef432e27165d09ab47958ac092fde4e27096fbe7afa9c9a8f76f326781ac0f89` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_forest_fan_dyeing_catalyst.json` | `c6cc8eca2ec89221f8a5063f32728e6207a4b2661e045737462dcbac0ec4fa37` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_ginger_fan_dyeing_catalyst.json` | `715c7f8493bc9b3979d4191202f1d37d199df4cd6ec67f6fe7d82b2eb3d1d07b` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_indigo_fan_dyeing_catalyst.json` | `dcbe2f2384baf7cf5fd02fe05df2612af0aec53186762acd238fe9a94be03b35` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_maroon_fan_dyeing_catalyst.json` | `8b3703373fd13eb45d9cf01b1a3f01ba33bd41d0bb5a84f79f445ab10ded0f5c` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_mint_fan_dyeing_catalyst.json` | `8bf5d177dce9475104bd625bef6ad56dba1afa2eff1da2db494a96588016cebf` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_navy_fan_dyeing_catalyst.json` | `260ee76a49067fb49aa3d136aa3558a78c96f00d60dd2e70af6c7e951cd28315` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_olive_fan_dyeing_catalyst.json` | `a61d0f6fbff00c2d983846fd07e1309b1bb5aef0eed58c56b446dbe85aec8f3a` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_rose_fan_dyeing_catalyst.json` | `46c8d5ac251ebf1b1e77fe70684b02c1832e8ae6028f1f9a13b119a8af566b5c` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_slate_fan_dyeing_catalyst.json` | `5695b5330818143b1563a8027ca540757208c5ac43c0e0a31739e3604eef1d0e` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_tan_fan_dyeing_catalyst.json` | `eefcc6ec99a529606bda87c7d904fca169f7efe6ca546d19b5c98d8c785402fc` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_teal_fan_dyeing_catalyst.json` | `d98d56fcab901e3f6cf2a401c33924e8844031250eac8829191753d05abb4b01` |
| `config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_verdant_fan_dyeing_catalyst.json` | `0c4119d65eef8830d1953c1d55ea4e61e2fef9549023e734bb6a1b12387c4c26` |
| `config/openloader/packs/minea-connected/pack.mcmeta` | `30f5229d0062ab3505eeeee57d07f0d35b20239f44478924c82b8b78b659ce9b` |
| `config/servercore-config.yml` | `76cf82ca6868ca3e7f81f593d33326bed67b538dd5da3ca60bd87d13685e9f5c` |
| `config/servercore-optimizations.yml` | `63ba7034fdf1f45f1b40798d3212f8d838f7c299fbe5795075fbafe1e2265192` |
| `config/sparsestructures.json5` | `37c235a91036e782e58ab0df6114607a5ef8aaf73f24a684a0bb2f46f20b5bdc` |
| `config/tectonic.json` | `a7443647c138621222c10d43ffd8a75a9415da63cdea40a4f020592acaa8409f` |

<a id="limitations"></a>
### Limitations

- Project license labels and listed status can change, and do not prove that the exact JAR and bundled assets use identical terms. Custom licenses, All Rights Reserved labels, artifact/source mismatches, and any copied material need separate version-specific examination.
- This snapshot does not include side overrides, pack tooling, generated notices, third-party installer binaries, or externally served auto-update endpoints; those need independent review of actual release inputs.
- The audit makes no legal determination, does not solicit rights-holder permission, and is not release approval. Re-run for the designated immutable snapshot, verify archive content and channel terms, and retain the decision evidence.


<!-- added 2026-12-18: W-39/W-40 current-snapshot provenance inventory and notices -->

<a id="current-snapshot-provenance-inventory-2026-12-18"></a>
## Current-snapshot provenance inventory and notices (W-39/W-40, 2026-12-18)

Scope: private-development provenance review of the current snapshot after the
W-16/W-54 changes, not a release determination. The earlier 2026-11-16
inventory above is historical; this section records the current copied
overrides, embedded JARs, client-only external references, and bundled
server-ZIP JAR inventory. Distribution gate remains **blocked**. Full
per-file/per-JAR data (paths, sizes, SHA-256, declared licenses, sources) is
in `/var/opencode-tmp/receipt-w39-w40.md` (generated by
`/var/opencode-tmp/w39-20261218/inventory.py`) and packaged hashes are in
`pakku/full-source/overrides.sha256` (332 entries).

### Snapshot and notice refresh

- Rebuilt after adding notices to `/var/opencode-tmp/w39-20261218/`:
  - `pair/client.mrpack` 48,683,803 bytes, SHA-256
    `48e03d581182b313c4354dec96e732c40a2ce5b56837fa5c07a399b2f9917ca8`
  - `pair/server.mrpack` 48,661,374 bytes, SHA-256
    `dae1ba2fb6635ca30bb7c6da80fce5904d6a522bade71e67605af23877b235e0`
  - `server.zip` 1,734,678,122 bytes (598 server mods, 1032 entries), SHA-256
    `4abff681a7d3bf016c08bd0aff09ca0a4e19c2fa0069a56b4846f6e3fa103985`
- Fresh extracted `server.zip` (isolated test copy, Java 21 `-Xmx8G`; host
  voicechat port 24455): `Done (52.264s)` (launch
  `05:58:23Z` -> Done `06:01:07Z`); **restart**: `Done (31.765s)` (launch
  `06:01:28Z` -> Done `06:03:57Z`); both exit 0, Tailcraft ready,
  `stopping=yes`, `chunks_saved=yes`, 25 DFC compiles each, no
  `cache/c2me-dfc`. Only license text files changed since the W-54
  boot-verified snapshot; no mod/config/runtime input changed.
- `licenses/OVERRIDE-NOTICES.md` updated (SHA-256
  `6416f4ae59ef5660c97716e7090897efa2425cb94ba8f9e147cebbd548d7c260`,
  now 20,216 bytes) and synced to the private `mineaeronatics-licenses`
  mirror plus `overrides.sha256`. New preserved texts:
  - `Alternate-Current-MIT.txt` (SHA-256 `a67a7a9a…`, 1,069 bytes) from
    upstream Alternate Current `LICENSE` in `vendor/alternate-current/`
  - `MagicLib-LGPL-3.0.txt` (SHA-256 `a5681bf9…`, 7,651 bytes) and
    `MixinExtras-MIT.txt` (SHA-256 `7a9004d4…`, 1,074 bytes) extracted
    verbatim from the pinned MagicLib JAR
  - `Sable-PolyForm-Shield-1.0.0.txt` (SHA-256 `80ee7a57…`, 5,747 bytes)
    extracted verbatim from the pinned Sable 2.0.6 JAR
  - `GLA-LICENSE.txt` (SHA-256 `5dc37476…`, 19 bytes) from GLA upstream at
    commit `00000009f188fe95e149905f5bf122df432bc849`
  - `Slipstream-MIT.txt` (SHA-256 `002c2696…`, 1,069 bytes) from Slipstream
    upstream at commit `2177346610a204229128dce42147e98ef1d970ff`
  - `LGPL-3.0.txt` (SHA-256 `e3a994d8…`, 7,652 bytes) added to the tracked
    `licenses/` mirror to match the repository root `LICENSE` and private
    mirror (it was previously only in the private mirror)
- Updated `mineaero-core` notice: repository root `LICENSE` is LGPL-3.0 while
  the module metadata declares MIT and the JAR bundles no license file; owner
  must reconcile before distribution.

### Copied override inventory (310 tracked `overrides/` files plus 3 side refs / 3 defaultconfig entries)

| Group | Count | Content / provenance status |
| --- | ---: | --- |
| `overrides/config/` (direct) | 34 | Pinned-mod generated configs/comments, including `adaptive_performance_tweaks/` 6, `sable_beyond/` 5, `servercore/` 2, `create_connected`, `sparsestructures`, `tectonic`, `modernfix-mixins.properties`, `spark/config.json`, `chunksmith/config.json`, `mixinhelper.json`; full list in receipt. Existing notices cover Create: Connected (AGPL scope open), Sparse Structures (MIT/CC0 ambiguity), Tectonic (missing exact MIT notice), ServerCore (MIT mapping open); other generated comments/schema provenance is not separately licensed. |
| `overrides/openloader/minea-recipe-fixes/` | 228 | Copied/adapted recipes, advancements, tags, Curios data, loot tables; 28 source namespaces. Includes W-52 fixes, W-53 merged 938-value `create:wrench_pickup` tag (`replace:true`, 15 contributors), W-55 Create: Engineering Curios fixes, W-54 IDAS overrides. Declared source-JAR licenses include MIT/GPL/LGPL and many restrictive/custom terms: `nomadictents` 137 (GPLv3), `create` 24 ("Read attached LICENSE.md"), `delightfulcreators` 17 (ARR), `create_connected` 16 (AGPL-3.0), `garnished` 15 (MIT), `aether_ores` 8 ("Not specified"), `create_compressed` 8 (ARR), `idas` 6 (ARR), `netherexp` 6 (CC-BY-NC-ND-4.0), `cbc_at` 4 (ARR), `create_creative_assembly`/`dragonsteel`/`dungeons_arise`/`createdeco`/`integrated_api` (ARR), `bountifulfares` (ARR modified), `ambush` (custom), `cmpackagecouriers` (Lambda License), `dungeonsdelight` (AZURUNE), `sable` (PolyForm Shield) plus permissive namespaces. Exact permission/source review open. |
| `overrides/openloader/minea-geology-fixes/` | 26 | 24 unchanged Create 6.0.10 recipe JSON (MIT notice embedded in `CREATE-RECIPE-NOTICE.txt`), `create_geology/recipe/mixing/svack_ingot_alloying.json` local result-id correction (`OFFsvackingot` -> `svackingot`; Create Geology 6.0.2 metadata says "Not specified"), local `pack.mcmeta`. |
| `overrides/openloader/minea-sable-fixes/` | 2 | `data/sable/tags/block/bouncy.json` adaptation adding optional entries; Sable 2.0.6 PolyForm Shield 1.0.0 notice preserved; distribution/change terms open. |
| `overrides/config/openloader/packs/minea-connected/` | 17 | 16 Create: Connected 1.3.3 loot tables (each with `item_exists` condition) + `pack.mcmeta`; earlier notice's AGPL scope/grant questions remain. |
| `overrides/config/openloader/packs/sound-of-steam-texture-alias/` | 2 | Byte-identical copy of `haunted_whistle_particle.png` from pinned Create: Sound of Steam `pipeorgans-0.9.2.2+1.21.1.jar` (metadata MIT, no license file/copyright notice) + local `pack.mcmeta`; notice gap open. |
| `side-overrides/client/` | 4 | `options.txt` (11 bytes), `config/immediatelyfast.json`, `config/epicfight-client.toml` and `config/rocketnautics-client.toml` are shipped client references; `README.md` is documentation only. Server ZIP does not include these. |
| `defaultconfigs/` | 3 | Partial defaults for Create and Create Deep Seas quoting upstream comments/defaults (Create "Read attached LICENSE.md"; Deep Seas All Rights Reserved); `README.md` is documentation only. |

Update (2026-12-18, after W-56/W-69/W-71/W-72/W-75): the tracked override inventory is
now **432** files under `overrides/` (350 in `mineaero-recipe-fixes`, including
the W-75 Spelunkery 111 override-source copies and 8 Dawn of Time recipe
templates, plus `kubejs/config/web_server.json`) and `overrides.sha256` has
457 entries. `licenses/OVERRIDE-NOTICES.md` updated (26,639 bytes, SHA-256
`604da389c29f68d813aebc1ee4b1e78cd1a45d282a82085420ebb449a3878296`) with the
Spelunkery LGPLv3, Dawn of Time MIT, KubeJS config-derived, Epic Fight client
config and Cosmonautics client config notices, and
`licenses/Dawn-of-Time-MIT.txt` (SHA-256 `92d4bdc5…`) was added and synced to
the private mirror. The earlier counts above are the frozen W-39/W-40 inventory
for `/var/opencode-tmp/w39-20261218/`, not current totals. See [W-75 stray
mod-data, Spelunkery and Dawn of Time records](archive/dec-2026-audits.md#w75-dawn-of-time-recipes-2026-12-18)
and [KubeJS web server / Epic Fight client config records](archive/dec-2026-audits.md#epic-fight-client-config-2026-12-18) and [Cosmonautics border-prompt suppression](archive/dec-2026-audits.md#cosmonautics-border-prompt-2026-12-18).
Distribution gate remains **blocked**; rights review stays W-74.

Update (2026-12-18, W-80 config audit follow-up fixes + owner follow-up): removed the all-default `everycomp-hazardous.toml` override, rebuilt `mineaero-core` 0.1.3 to set `spark.useOsTmpDir=true` for client+server, and updated the Create: Connected 1.3.4 / Sparse Structures / Tectonic / KubeJS notices; the counts and notice hash above are current for this snapshot. `mineaero-core` embedded JAR row updated to 0.1.3 above. No rights clearance changed; distribution gate remains **blocked**; rights review stays W-74. See [config audit follow-up fixes](archive/dec-2026-audits.md#config-audit-fixes-2026-12-18).

Update (2026-12-18, W-77 Reggadium client trial): added one **CLIENT-only
CurseForge external reference**, `mods/reggadium-neoforge-1.21.1-1.3-beta.jar`
(CF 9401116, 1,221,335 bytes, SHA-512 `745cf3fc…`, JAR metadata LGPL-3.0;
source `https://github.com/Reggarfgod/Reggadium`, CF page
`https://www.curseforge.com/minecraft/mc-mods/reggadium-embeddium-sodium-create`).
It is present only in the client MRPACK (63 external refs, 638 files) and absent
from the server MRPACK/ZIP (596 server mods). It is an add-on alongside Sodium,
not a Sodium replacement; client co-existence with existing CreateBetterFps /
culling / memory-leak patches remains for W-07.

Update (2026-12-18, W-78 Create: Smart Bounds client add): added one
**CLIENT-only Modrinth lock project**, `mods/smart_bounds-1.1.0.jar`
(`create-smart-bounds`, project `kSok4DxT`, version `7hxjQATG`, 132,904 bytes,
SHA-512 `1376bb34…`, JAR metadata MIT; source
`https://github.com/LIUKRAST/SmartBounds`). It is present only in the client
MRPACK (639 files, alongside Reggadium) and absent from the server MRPACK/ZIP
(596 server mods; byte-identical to the W-72/W-77 snapshot). It modifies Create
block-entity render bounds client-side; client rendering behavior remains W-07.

### Embedded JARs (4 pinned local/embedded JARs in the runnable server ZIP)

| Artifact | Bytes / SHA-256 | Source / license | Notice and status |
| --- | --- | --- | --- |
| `mods/alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar` | 50,554 / `dce99f55b2bba74bd4a5dca33943ce0a8f4361818ba35498f8df24f9f8be06b4` | Alternate Current 1.9.0 NeoForge patch; MIT; only `META-INF/neoforge.mods.toml` upper bound changed `[1.21,1.21.1)` -> `[1.21,1.21.2)` plus 3 comment lines | `Alternate-Current-MIT.txt` preserved from upstream; JAR has no license entry; private development only |
| `mods/mineaero_core-0.1.3.jar` | 12,998 / `224f70be09c8923ddfa4699dbcf70e81b9d7aed52f60758a33fc2afccec14281` | Local repo module 0.1.3; metadata declares `LGPL-3.0-or-later` matching root README/LICENSE (W-74, 2026-12-18); no license entry in JAR | `LGPL-3.0.txt` preserved; private development only |
| `mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` | 1,730,664 / `c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002` | Local metadata-only repack from Hendrix-Shen/MagicLib `0.8-patch.17` (`e3415015…`), not publisher Modrinth `t8Km6ejk` (1,752,639 / SHA-512 `ef38b9a6…`); LGPL-3 metadata, `malilib-extra` dropped | `MagicLib-LGPL-3.0.txt` + `MixinExtras-MIT.txt` extracted verbatim; notice corrected 2026-12-18; corresponding-source/notice obligations open |
| `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` | 35,753,193 / `a31f399f136c56ae4512e17983b8dedea5db829829a63f782ce52e46d2ff6f4c` | Private Tailcraft source build at `be680945…` (UDP-capable helper); BSD-3-Clause; embedded LICENSE and Go notices | `Tailcraft-BSD-3-Clause.txt`; notices complete; rights/channel review open |

### Client-only external references GLA and Slipstream

Neither is in the runnable server ZIP; both are pinned client MRPACK downloads
reviewed for the next client/channel gate:

- **GLA `gla-1.2.0.jar`** (version `3y0lo8dU`, 4,203,582 bytes, SHA-256
  `aa93f8d9612d243305a8e4a1ad38c112528c795f893468b089bce3f7267b1063`):
  JAR has no `mods.toml` or license file; Modrinth `I8Eiesvj` reports
  `LicenseRef-All-Rights-Reserved`; upstream `LICENSE` at `rhysdh540/gla`
  commit `00000009f188fe95e149905f5bf122df432bc849` contains only `All Rights
  Reserved` (`GLA-LICENSE.txt`). No redistribution permission established.
- **Slipstream `slipstream-1.21.1-neoforge-0.2.0.jar`** (version `cWsuowVF`,
  198,846 bytes, SHA-256
  `3a1f39a5886418573c7359b918ce714a3332fa7848e337fd4d83535b4f14664e`):
  metadata and Modrinth report MIT; JAR has no license file; upstream `LICENSE`
  at `rhysdh540/Slipstream` commit
  `2177346610a204229128dce42147e98ef1d970ff` is the generic MIT template with
  unexpanded `[year] [fullname]` placeholders (`Slipstream-MIT.txt`); named
  copyright holder not established.

### Runnable server ZIP bundled-JAR inventory (598 mod JARs)

- **Mod JARs:** 598 files, 1,549,452,443 bytes total in `mods/`: 594 pinned
  external downloads from `server.mrpack` (535 `cdn.modrinth.com`, 51
  `edge.forgecdn.net`, 8 `github.com`) plus 4 embedded override JARs above.
  584 load as server mods; 14 client-only JARs are renamed `.jar.client` by
  Mods Optimizer on first server boot (the ZIP itself still contains all 598
  bundled JARs). The `libraries/` NeoForge installer classpath and the 254
  nested JAR entries were not individually license-cleared.
- **Metadata coverage:** 596/598 JARs have a `license` field (missing:
  `kotlinforforge-5.13.0-all.jar`, `mezz_config-1.21.1-neoforge-0.7.4-standalone.jar`);
  181 contain a license/notice-named file, 417 do not; 123 distinct raw
  license labels; 172 JARs use ARR/custom/restrictive labels (26 labels) and
  26 use CC-family labels (12 labels). Existing priority restrictions
  (Moonlight/Supplementaries/tr7zw/CC/ARR) still apply, plus these current
  counts.
- **Nested JARs:** 108 outer JARs embed 254 nested JAR entries; 183 nested
  JARs contain mod metadata or a license-named file, 71 contain neither
  (examples include `cobalt`, `jzlib`, `snakeyaml`, `jankson`,
  `jctools-core`, `reactive-streams`, `tinypinyin`, `yamlbeans`, etc.).
  Treat as bundled material; license texts/source obligations need review
  before any distribution.
- **Interpretation:** metadata/license-file presence is inventory evidence,
  not a grant. The current inventory and exact per-JAR SHA-256/source rows are
  in `/var/opencode-tmp/receipt-w39-w40.md`. The distribution gate remains
  blocked; exact rights and channel decisions are tracked in W-74/W-41.

### Limits and follow-ups

- No legal determination or permission request was made; all unresolved
  terms remain open. `research/distribution.md` older tables reflect the
  2026-11-16 frozen index, not this snapshot.
- Not all 417 license-file-less mod JARs were individually re-read for nested
  or asset-specific terms; the review records their metadata labels and flags
  restrictive/custom/CC categories for decision. Nested JARs without metadata
  (71) and the 14 client-only JARs bundled in the server ZIP remain explicit
  review gaps.
- Client GLA/Slipstream behavior was not rerun here (W-10); notices now exist
  for any future client distribution review.

### External-pin licence note: Create: Lightworks 1.3.0 (2026-12-18)

`mods/createlightworks-neoforge-1.21.1-1.3.0.jar` (CurseForge file `10255271`,
project `1785136`, 777,290 bytes, SHA-512
`471f59efbada3d091cffb4ccde2b9343b02e5d7b189efeda52fcac20015fc87aba5d5546213b9a5af68e15ee81f720dd074d1617373113ba8864c8dbf1055916`)
is an unmodified external reference on both sides. Its `META-INF/neoforge.mods.toml`
declares `PolyForm-Shield-1.0.0`; the bundled `LICENSE_lightworks` carries
`Required Notice: Copyright (c) 2026 GoldskinMC` and additional permissions
that expressly allow "use unmodified copies of the software, and distribute
them as part of public or private modpacks and on servers". The JAR also
bundles `sable-companion-common-1.21.1-1.4.2.jar` (Sable's Companion project,
same publisher family as pinned Sable 2.0.6) as a nested JAR; boot resolves
Companion 1.6.0 from the pack's existing pins instead. Recorded here so any
future release review keeps the Required Notice with the JAR and confirms
CurseForge modpack reference rules; this note is provenance evidence, not a
release clearance, and the distribution gate remains blocked.


### W-84 swaps: Luxium, Lithosphere, Better Biome Blend (2026-12-19)

Owner-directed swaps after the 2026-12-18 notes above: Tectonic 3.0.28 and the
`config/tectonic.json` override are gone; Lithosphere 1.9 (`iv9jp2k9`,
`U5WCfdKO`, 1,178,986 bytes, Modrinth label `LicenseRef-All-Rights-Reserved`)
is referenced through Modrinth's existing system on both sides. Better Biome
Reblend 1.5.2 is replaced by Better Biome Blend 1.21.1-1.4.1-neoforge
(`Rs6c7WyL`, `qmc1SklW`, 80,512 bytes, Modrinth project label `Unlicense`, JAR
metadata `LGPL` — mismatch to resolve before release). Iris 1.8.14,
Complementary Reimagined r5.10.1, Iris Bonk, Euphoria Patcher, Enhanced
Celestials 2: Shader Support and Colorwheel are removed; Luxium: Let there be
light 2.8.6-pre-alpha (CurseForge project `1463807`, file `9978520`,
9,074,701 bytes, SHA-512 `b1f70d4a…`) is a client-only CurseForge external
reference whose bundled `LICENSE.txt` permits unmodified modpack inclusion with
credit to Vinlanx and a link to an official project page, but forbids
rehosting or modified redistribution. Any future CurseForge/Modrinth release
must use each platform's own reference mechanism for Luxium and confirm its
permission separately; this note is provenance evidence, not a release
clearance, and the distribution gate remains blocked.

Update 2026-12-20: Luxium was removed from the pack (W-88) before client
release because its NeoForge dependency metadata requires Sodium
`0.8.13+mc1.21.1` exactly, while the pack runs Sodium `0.8.15+mc1.21.1`
(required by Reeses Sodium Options 2.2.9, CreateBetterFps 1.1.6, Flerovium
1.2.1 and Sable's minimum-bearing constraints). The Luxium external pin is no
longer part of the pack; the shader stack remains absent pending an owner
choice. The prior Luxium license notes remain historical provenance only.

Update 2026-12-20 (W-91): the owner-directed restore returns the pre-W-84 Iris
stack (Iris 1.8.14-beta.1, Colorwheel 1.3.3, Iris Bonk 0.1.5, Euphoria Patcher
1.11.7-r5.10.1, Enhanced Celestials 2: Shader Support 2.0.0.4) as Modrinth lock
projects and re-instates Complementary Reimagined r5.10.1 as a reference-only
external download under its Complementary License Agreement 1.8 terms (W-37:
unmodified, Modrinth system, credited, disabled by default, no upload). Create:
Nowheel 2.1.1 (`c47YxuuI`, MIT) is a client-only Modrinth lock project. The
distribution gate remains blocked; this note is provenance evidence, not a
release clearance.


### W-86 Blooming Biosphere datapack (2026-12-20)

Terralith 2.6.2, Geophilic 3.7 and Terraphilic are removed. The Blooming
Biosphere 1.1.6 datapack (`Ds9FyUc7`, `7foC4pVm`, CC-BY-NC-SA-4.0, 369,908
bytes) is tracked unmodified under `overrides/config/openloader/packs/blooming-biosphere/`
with provenance in [OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md), plus a
locally authored compatibility pack (`zz-blooming-biosphere-lithosphere-compat`)
that merges Lithosphere 1.9's `noise`/`noise_router`/`spawn_target` into BB's
`noise_settings/overworld.json`. Any public channel must satisfy BB's
attribution/non-commercial/share-alike terms and Lithosphere's
All-Rights-Reserved data terms separately; the distribution gate remains blocked.
