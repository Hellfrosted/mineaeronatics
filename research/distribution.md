# Distribution gate status

**Blocked.** Private development may continue, but no snapshot is approved for publication,
rehosting or updates. Open blockers and rights decisions are tracked in the
[GitHub issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order)
and in [licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). Required credits and the
owner-approved non-commercial listing credit/terms block are in
[licenses/CREDITS-AND-TERMS.md](../licenses/CREDITS-AND-TERMS.md). This page records the durable
rules and open rights questions; it is provenance evidence, not a legal determination or release
clearance.

## Publication requirements

The owner must designate an exact snapshot and channel, then:

1. Freeze and hash inputs, build twice and compare with
   [compare-pack-archives.py](../AGENTS.md#compare-pack-archives.py).
2. Inventory every shipped reference and nested asset with SHA-256/SHA-512 and sides.
3. Confirm rights, required notices/source and platform rules for that snapshot.
4. Install the exact archives cleanly and verify startup and a join.
5. Pass the gameplay and load gates, then obtain a human decision for that snapshot and channel.
   Any changed input or term reopens review.

## Platform rules

* CurseForge and Modrinth modpack references are the supported publication mechanism, each with
  its own rules. A listing on one platform does not grant permission to bundle the JAR, rehost it
  or include it in an export for the other platform. Verify permissions per destination at
  release time.
* A platform license label is a lead, not proof that the exact JAR and its bundled assets use
  those terms. Custom licenses, All Rights Reserved labels, artifact/source mismatches and copied
  material need version-specific review.
* A reference-only `.mrpack` must not bundle or rehost restricted mods or shaders; keep restricted
  references unmodified and credited where required.
* Modrinth `.mrpack` upload validation accepts download URLs only from `cdn.modrinth.com`,
  `github.com`, `raw.githubusercontent.com` and `gitlab.com` (HTTP 3xx redirects are followed;
  URIs must not contain unencoded spaces or other illegal RFC 3986 characters). GitHub release
  asset URLs 302-redirect to GitHub's release-asset CDN (observed
  `release-assets.githubusercontent.com`) and are accepted because redirects are followed;
  Forgejo and `edge.forgecdn.net` are not. Mirror only byte-identical files on an allowed host with the same
  SHA-1/SHA-512/size, or split the mod out with an explicit owner decision (see
  [OVERRIDE-NOTICES](../licenses/OVERRIDE-NOTICES.md) for pinned replacements).
* **Public server deliverable (owner decision 2026-12-21):** manual, reference-based
  installation steps live in [SERVER-INSTALL.md](../SERVER-INSTALL.md) — server admins install
  NeoForge 21.1.266 with the official installer, fetch the release `server.mrpack` references
  from their publisher URLs with hash checks, and apply its `overrides/`. No bundled third-party
  or Mojang/NeoForge files go into a public artifact; the private `server.zip` stays a boot-test
  artifact only under this gate.
* **CurseForge-pin host migration (owner decisions 2026-12-21, #23/#25):** permitted-licence
  pins are mirrored byte-identically in the public release
  `Hellfrosted/mineaeronatics-pin-mirror` tag `pins-2026-12-21` (28 JARs plus per-file
  attribution, licence texts, embedded licence files and copyleft source offers in `NOTICES.md`
  / `SOURCE-OFFER.md`; every URL re-downloaded unauthenticated and hash-verified). TMRV 0.9.4 is
  in `Hellfrosted/tmrv-0.9.4-mirror` tag `tmrv-0.9.4` with its OSL-3.0 source archive, licence
  and written source offer. Reggadium moved to its official GitHub `v1.3-beta` release and
  Planetary Expansion to its official GitHub `v1.0.5` release (accepted by the owner with
  re-test; if a re-test fails the pin reverts and the mod joins the split list).
* **Split-out from the Modrinth-target pack (16 pins, pending mechanism):** the remaining
  All-Rights-Reserved, custom-restricted, unknown-terms or source-unavailable pins
  (`createsky`, `cbcaeronauticsmissiles`, `CA_Ship_Front_Decorations`, `Cca`,
  `aeronautical_explorations`, `thaumic_aeronautics`, `thaumaturge`, `casters_gauntlet`,
  `thaumaturge_tinkerer`, `thaumicbases`, `visual_keybinder`, `VanillaBackportXNET`,
  `FarmersStructures`, `AstralSorcery`, `sta`, `tryitout`) are **not** mirrored. Structural
  finding: the repository defines a single pack (`pakku.json` "W10 full candidate"); external
  pins live only in `pakku/full-source/export-pins.json` and
  `pakku/project-exports.py` adds every ref to both projected MRPACKs, while
  `build-server-zip.py` builds the runnable ZIP from `server.mrpack`. There is no channel or
  second-export concept, so simply deleting or excluding these refs would also remove the mods
  from the full-featured private pair/ZIP (and would strand dependents such as
  `thaumaturge`'s addons, `AstralSorcery`'s JEI/KubeJS addons, and `sta`'s library `ruminate`).
  Implemented (owner decision 2026-12-21): `pakku/full-source/export-pins.json` carries a
  tracked `modrinth_split` list of those 16 external-pin paths; `validate-pack.py` and
  `pakku/project-exports.py` validate that every entry is a unique external pin, and
  `python3 pakku/project-exports.py ... --modrinth-target` (or
  `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT --modrinth-target`) omits
  the listed pins from the projected client/server MRPACK pair. The default build (no flag)
  is unchanged and keeps the full private pair with all 16 pins; the Modrinth-target pair
  drops only those references (their URLs and the 16 `edge.forgecdn.net` downloads remain in
  `export-pins.json` for the full build). Unit tests cover the flag, validation and refusals;
  pack composition/gameplay with the 16 mods absent from the Modrinth-channel build and the
  dependent-mod side effects still need owner review before that pair is released. Until
  then the 16 pins stay unchanged on `edge.forgecdn.net` in the full pack.

## Project-level restrictions

* **Complementary Reimagined r5.10.1** (Modrinth reference only): Complementary License
  Agreement 1.8 permits unmodified inclusion via existing platform systems, requires credit in
  the modpack description when enabled by default and pack-author responsibility for resulting
  problems, and forbids uploading or directly hosting the shader ZIP. Shaders stay disabled by
  default; do not bundle the ZIP. Credit text and responsibility statement are drafted in
  [licenses/CREDITS-AND-TERMS.md](../licenses/CREDITS-AND-TERMS.md).
* **Create and Create Aeronautics:** code is MIT but assets are reserved
  ([Create](https://github.com/Creators-of-Create/Create/blob/HEAD/LICENSE.md),
  [Simulated Project](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md));
  neither the code terms nor the repository LGPL grant covers republishing their assets.
* **The Aether, Sable, Sodium, TooManyRecipeViewers** use custom or nonstandard license labels;
  **Iron's Lib** and **Iron's Spells 'n Spellbooks** are All Rights Reserved. Assess platform-hosted
  inclusion and redistribution separately and preserve notices.
* **Joy of Creation** is labeled GPL-3.0-or-later by Modrinth; that does not convert the modpack
  or other mods to that license, and binary redistribution still needs GPL compliance and
  source/notice review.
* **Moonlight Lib and Supplementaries** embed Supplementaries Team Licenses (v1.5/v1.6/v1.1)
  that prohibit public redistribution and commercial use and require obtaining unmodified files
  from official sources; do not mirror either JAR or assume the modpack clause clears a channel.
  Owner-approved non-commercial posture and family credits are drafted in
  [licenses/CREDITS-AND-TERMS.md](../licenses/CREDITS-AND-TERMS.md).
* **3D Skin Layers and EntityCulling** embed tr7zw licenses restricting commercial advantage and
  requiring notice; review proposed use and distribution against the exact texts. The pack is
  non-commercial and credits tr7zw in
  [licenses/CREDITS-AND-TERMS.md](../licenses/CREDITS-AND-TERMS.md).
* **Prism, Iceberg, Legendary Tooltips** (CC-BY-NC-ND-4.0), **Aeronautics Camera Sync**
  (CC-BY-ND-4.0 project label vs MIT JAR metadata), **Jade** (CC-BY-NC-SA-4.0), **Patchouli**
  (CC-BY-NC-SA-3.0), **Quark** (CC-BY-NC-SA-3.0) and the other 25 CC-family JARs have restrictive
  labels; confirm version-specific coverage and attribution. Non-commercial/attribution credits
  and applicable CC license texts are in
  [licenses/CREDITS-AND-TERMS.md](../licenses/CREDITS-AND-TERMS.md). Quark's generated config
  override was default-only and is now empty (no copied comments or changed values).
* **All Rights Reserved projects** (including Lithosphere 1.9): a platform listing is not a
  blanket grant to rehost a JAR or add it to another channel. Better Biome Blend's Modrinth label
  (`Unlicense`) and JAR metadata (`LGPL`) disagree; resolve before release. The local
  `zz-blooming-biosphere-lithosphere-compat` merge that copied Lithosphere ARR noise values was
  removed on 2026-12-21 per the owner W-74 decision; Lithosphere 1.9 stays an unmodified
  reference and its terrain merge no longer applies to the overworld.
* **Create: Lightworks 1.3.0** carries a Required Notice (`Copyright (c) 2026 GoldskinMC`) and
  bundles a nested Sable Companion JAR; keep the notice with the JAR and confirm CurseForge
  modpack reference rules. The notice is transcribed in
  [licenses/CREDITS-AND-TERMS.md](../licenses/CREDITS-AND-TERMS.md).
* **Blooming Biosphere 1.1.6** by limesplatus is CC-BY-NC-SA-4.0: attribution, non-commercial and
  share-alike terms apply to any published channel; the pack is non-commercial and the datapack
  ships unmodified with [CC-BY-NC-SA-4.0.txt](../licenses/CC-BY-NC-SA-4.0.txt) packaged in
  `mineaeronatics-licenses/`. The local Lithosphere merge compat pack was removed 2026-12-21; no
  copied Lithosphere data ships. W-74 fresh/restart boot probes confirmed the winning
  `minecraft:worldgen/noise_settings/overworld.json` is now
  `openloader/.../blooming-biosphere` while the live overworld dimension type remains
  Lithosphere's `height=576`/`logical=512`/`minY=-64`; Blooming Biosphere's noise settings use
  vanilla height 384, so the pair now combines BB terrain noise at 384 height with Lithosphere's
  576-height dimension type. Both fresh (`Done (147.124s)`, wall 254 s) and restart
  (`Done (106.396s)`) boots plus the SRTG `terraintool:continents` fresh boot
  (`Done (144.332s)`) completed cleanly with no new error class, but this terrain/height
  combination is a gameplay/visual outcome left for owner/playtest review, not proven terrain.

<a id="expanded-override-provenance-and-distribution-review"></a>
## Override provenance and remaining rights review

Per-artifact sources, hashes, license labels and modifications are recorded in
[licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). Open before publication:

* **Copied/adapted mod data** under `overrides/openloader/minea-recipe-fixes/` (including
  Spelunkery copies, Create: Connected loot tables, Dawn of Time recipe templates, IDAS tables)
  and `minea-geology-fixes/`: a source mod's platform listing does not clear restrictive,
  unspecified or custom terms; exact permission or source review is needed. W-74 cleanup added
  the missing MIT/LGPL/CC notice and attribution files (Garnished, CreateTreadmill, Aero Cables,
  Big Tires, Just Enough Breeding, Create: Engineering, Compact Controls, Aeromancy Additions,
  MoreTraffic LGPL-2.1, Curios, Nomadic Tents, Cosmonautics/GPL, Create, Dawn of Time, Spelunkery,
  Blooming Biosphere, Jaden's Nether Expansion, Theurgy, Quark, Sound of Steam) listed in
  [licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). Restrictive/unspecified copied
  namespaces stay private-only until permissions/terms are settled (owner decision 2026-12-21,
  no P0 removals).
* **Create: Connected** code and generated config are AGPL-3.0 (or-later label recorded); the
  owner accepted AGPL scope on 2026-12-21. The 16 adapted loot tables stay with the AGPL notice
  and corresponding-source offer in
  [licenses/Create-Connected-SOURCE-OFFER.md](../licenses/Create-Connected-SOURCE-OFFER.md); the
  config override was minimized to its 13 local non-default feature switches with no upstream
  comments.
* **ServerCore** config comments come from an MIT binary; preserve the MIT notice and confirm
  binary-to-source mapping. **Sparse Structures** config comments mix MIT (binary) and CC0
  (upstream tag) evidence; the exact template grant is unresolved. W-74 minimised the
  ARR/custom/AGPL generated configs (`aeronautics_military_structures`, `createnuclear`,
  `thaumaturge`, `sablefloaters`, `sable-common`/`sable-server`, `quark`, `create_connected`, both
  defaultconfigs) to changed keys or empty files checked against fresh pinned-mod defaults.
* **MagicLib** is a local metadata-only repack from a public commit; the owner approved the
  embedded-JAR route on 2026-12-21 with a tracked recipe and corresponding-source bundle in
  [vendor/magiclib/](../vendor/magiclib/README.md) and the written offer in
  [licenses/MagicLib-CORRESPONDING-SOURCE.md](../licenses/MagicLib-CORRESPONDING-SOURCE.md).
  **Alternate Current** is a private metadata-only patch of the upstream NeoForge JAR;
  **Tailcraft** is a private source build; their license texts and notices are packaged in each
  MRPACK and server ZIP under `mineaeronatics-licenses/`.
* **Server ZIP bundled JARs:** the refreshed #25 inventory of the 580 server-ZIP JARs (576
  external downloads + 4 embedded overrides) found 370 standard-label, 151 ARR, 32 other
  restrictive/custom and 25 CC-family JARs, 2 without metadata, 404 without a license/notice-named
  file, 119 distinct raw labels, and 243 nested entries in 102 outer JARs (66 undocumented);
  `libraries/` adds 102 classpath entries. Both stale removed-mod license files were dropped from
  the private inputs/checksums and the untracked `mods_optimizer/mods-database-override.json` is
  now tracked. Rights for every bundled JAR and nested library remain under the release gate;
  the server ZIP stays private-only.
