# Distribution gate status

**Blocked.** Private development may continue, but no snapshot is approved for publication,
rehosting or updates. Open blockers and rights decisions are tracked in the
[GitHub issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order)
and in [licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). This page records the
durable rules and open rights questions; it is provenance evidence, not a legal determination or
release clearance.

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

## Project-level restrictions

* **Complementary Reimagined r5.10.1** (Modrinth reference only): Complementary License
  Agreement 1.8 permits unmodified inclusion via existing platform systems, requires credit in
  the modpack description when enabled by default and pack-author responsibility for resulting
  problems, and forbids uploading or directly hosting the shader ZIP. Shaders stay disabled by
  default; do not bundle the ZIP.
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
* **Moonlight Lib and Supplementaries** embed Supplementaries Team Licenses (v1.5/v1.6) that
  prohibit public redistribution and commercial use and require obtaining unmodified files from
  official sources; do not mirror either JAR or assume the modpack clause clears a channel.
* **3D Skin Layers and EntityCulling** embed tr7zw licenses restricting commercial advantage and
  requiring notice; review proposed use and distribution against the exact texts.
* **Prism, Iceberg, Legendary Tooltips** (CC-BY-NC-ND-4.0), **Aeronautics Camera Sync**
  (CC-BY-ND-4.0), **Jade** (CC-BY-NC-SA-4.0) and **Patchouli** (CC-BY-NC-SA-3.0) have restrictive
  labels; confirm version-specific coverage and attribution.
* **All Rights Reserved projects** (including Lithosphere 1.9): a platform listing is not a
  blanket grant to rehost a JAR or add it to another channel. Better Biome Blend's Modrinth label
  (`Unlicense`) and JAR metadata (`LGPL`) disagree; resolve before release.
* **Create: Lightworks 1.3.0** carries a Required Notice (`Copyright (c) 2026 GoldskinMC`) and
  bundles a nested Sable Companion JAR; keep the notice with the JAR and confirm CurseForge
  modpack reference rules.
* **Blooming Biosphere 1.1.6** is CC-BY-NC-SA-4.0: attribution and non-commercial/share-alike terms
  apply to any published channel. The local `zz-blooming-biosphere-lithosphere-compat` pack
  adapts both it and Lithosphere data and inherits both packs' terms.

<a id="expanded-override-provenance-and-distribution-review"></a>
## Override provenance and remaining rights review

Per-artifact sources, hashes, license labels and modifications are recorded in
[licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). Open before publication:

* **Copied/adapted mod data** under `overrides/openloader/minea-recipe-fixes/` (including
  Spelunkery copies, Create: Connected loot tables, Dawn of Time recipe templates, IDAS tables)
  and `minea-geology-fixes/`: a source mod's platform listing does not clear restrictive,
  unspecified or custom terms; exact permission or source review is needed.
* **Create: Connected** code and generated config are AGPL-3.0 (or-later label unconfirmed);
  the 16 adapted loot tables and config comments need grant/source/notice review.
* **ServerCore** config comments come from an MIT binary; preserve the MIT notice and confirm
  binary-to-source mapping. **Sparse Structures** config comments mix MIT (binary) and CC0
  (upstream tag) evidence; the exact template grant is unresolved.
* **MagicLib** is a local metadata-only repack from a public commit with no tracked repack
  recipe; **Alternate Current** is a private metadata-only patch of the upstream NeoForge JAR;
  **Tailcraft** is a private source build. Exact rights, notices and LGPL corresponding-source
  obligations remain open for each.
* **Server ZIP bundled JARs:** the runnable server ZIP resolves and bundles every server mod JAR
  plus embedded overrides and notices. Many JARs carry ARR, custom, CC-family or missing license
  metadata, and nested JARs remain an explicit review gap; rights for every bundled JAR and nested
  library remain under the release gate.
