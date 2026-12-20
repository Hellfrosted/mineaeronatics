# Distribution gate status

**Blocked.** Private development may continue, but no snapshot is approved for publication,
rehosting or updates. Open blockers and rights decisions are tracked in the
[GitHub issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order)
and in [licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). This page records
the durable rules and open rights questions for the current pack; it is provenance
evidence, not a legal determination or release clearance.

## Publication requirements

To clear the gate, the owner must designate an exact snapshot and channel, then:

1. Freeze and hash inputs and build twice; compare with
   [`compare-pack-archives.py`](../AGENTS.md#reference).
2. Inventory every shipped reference and nested asset; record SHA-256/SHA-512 and sides.
3. Confirm rights, required notices/source and platform rules for that snapshot.
4. Install the exact archives cleanly and verify startup and a join.
5. Pass the gameplay and load gates, then obtain a human decision for that snapshot and
   channel. Any changed input or term reopens review.

## Platform rules

* CurseForge and Modrinth modpack references are the supported publication mechanism; each
  platform has its own rules. A listing on one platform does not grant permission to bundle
  the JAR, rehost it, or include it in an export for the other platform. Verify permissions
  per destination at release time.
* A platform license label is a lead, not proof that the exact JAR and its bundled assets use
  those terms. Custom licenses, All Rights Reserved labels, artifact/source mismatches and
  copied material need version-specific review.
* A reference-only `.mrpack` must not bundle or rehost restricted mods or shaders; keep
  restricted references unmodified and credited where required.

## Project-level restrictions

* **Complementary Reimagined r5.10.1** (referenced through Modrinth only): Complementary
  License Agreement 1.8 permits unmodified inclusion via the existing platform systems,
  credits the author in the modpack description when enabled by default, requires the pack
  author to acknowledge responsibility for resulting problems, and forbids uploading or
  directly hosting the shader ZIP. Shaders stay disabled by default; do not bundle the ZIP.
* **Create and Create Aeronautics:** code is MIT but assets are reserved
  ([Create](https://github.com/Creators-of-Create/Create/blob/HEAD/LICENSE.md),
  [Simulated Project](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md));
  neither the code terms nor the repository LGPL grant covers republishing their assets.
* **The Aether, Sable, Sodium, TooManyRecipeViewers** use custom or nonstandard license
  labels; **Iron's Lib** and **Iron's Spells 'n Spellbooks** are marked All Rights Reserved.
  Assess platform-hosted inclusion and redistribution separately and preserve notices.
* **Joy of Creation** is labeled GPL-3.0-or-later by Modrinth; that does not convert the
  modpack or other mods to that license, and binary redistribution still needs GPL
  compliance and source/notice review.
* **Moonlight Lib and Supplementaries** embed Supplementaries Team Licenses (v1.5/v1.6)
  that prohibit public redistribution and commercial use and require obtaining unmodified
  files from official sources; do not mirror either JAR or assume the modpack clause clears
  a channel.
* **3D Skin Layers and EntityCulling** embed tr7zw licenses restricting commercial advantage
  and requiring notice; review proposed use and distribution mechanism against the exact
  texts.
* **Prism, Iceberg, Legendary Tooltips** (CC-BY-NC-ND-4.0), **Aeronautics Camera Sync**
  (CC-BY-ND-4.0), **Jade** (CC-BY-NC-SA-4.0) and **Patchouli** (CC-BY-NC-SA-3.0) have
  restrictive project labels; confirm version-specific coverage and attribution terms.
* **All Rights Reserved projects** (including Lithosphere 1.9 and other ARR labels): a
  platform listing is not a blanket grant to rehost a JAR or add it to another channel.
  Better Biome Blend's Modrinth project label (`Unlicense`) and JAR metadata (`LGPL`)
  disagree; resolve before release.
* **Create: Lightworks 1.3.0** carries a Required Notice (`Copyright (c) 2026 GoldskinMC`)
  and bundles a nested Sable Companion JAR; keep the notice with the JAR and confirm
  CurseForge modpack reference rules.
* **Blooming Biosphere 1.1.6** is CC-BY-NC-SA-4.0: attribution and non-commercial/share-alike
  terms must be satisfied for any published channel. The locally authored
  `zz-blooming-biosphere-lithosphere-compat` pack adapts both it and Lithosphere data and
  inherits both packs' terms.

<a id="expanded-override-provenance-and-distribution-review"></a>
## Override provenance and remaining rights review

Every copied or modified override, generated config, embedded JAR and client-external
reference is listed with its source hashes and license labels in
[licenses/OVERRIDE-NOTICES.md](../licenses/OVERRIDE-NOTICES.md). Open points that must be
resolved before publication:

* **Copied or adapted mod data** under `overrides/openloader/minea-recipe-fixes/`
  (including Spelunkery override-source copies, Create: Connected loot tables, Dawn of Time
  recipe templates, IDAS tables and Geology fixes) is not cleared by the source mod's
  platform listing; restrictive, unspecified and custom terms need exact permission or
  source review.
* **Create: Connected** code and generated config are AGPL-3.0 (or-later label unconfirmed);
  the 16 adapted loot tables and config comments require grant/source/notice review.
* **ServerCore** config comments come from a binary labeled MIT; preserve the MIT notice and
  confirm the exact binary-to-source mapping.
* **Sparse Structures** config comments mix MIT (binary) and CC0 (upstream tag) evidence;
  the exact template source grant is unresolved.
* **MagicLib** is a local metadata-only repack from a public commit without a tracked repack
  recipe; exact LGPL corresponding-source/notice obligations remain unresolved.
* **Alternate Current** is a private metadata-only patch of the upstream NeoForge JAR; its
  patch/distribution review remains open.
* **Tailcraft** is a private source build; exact destination-channel rights and notices
  remain unconfirmed.
* **Client-only GLA and Slipstream** references: GLA is All Rights Reserved (do not bundle
  or rehost); Slipstream's MIT text has unexpanded placeholders and no named copyright
  holder, so notice attribution must be resolved before distribution.
* **Server ZIP bundled JARs:** the runnable server ZIP resolves and bundles every server
  mod JAR plus embedded overrides and notices. Many JARs carry ARR, custom, CC-family or
  missing license metadata, and nested JARs remain an explicit review gap; exact rights for
  every bundled JAR and nested library remain under the release gate.
