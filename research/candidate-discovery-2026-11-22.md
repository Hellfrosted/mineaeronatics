# Candidate discovery — 2026-11-22

Intake only. This pass grows the candidate list and records artifact evidence; it makes no
promotion decisions, changes no pins or Pakku manifest/lock entries, installs nothing, launches
nothing, and asserts nothing about runtime behaviour, performance or licensing.

**Result: 154 new rows in `research/candidates.csv` (492 → 646 candidate rows).**
A ledger copy, `research/candidate-audit-ledger-2026-11-22.csv`, carries the same 154 rows as
`new discovery — pending audit` (491 → 645 rows); the original 2026-11-16 ledger is untouched.

Two pruning passes reduced this batch after the initial append — 7 rows on "too easy" and
duplicate grounds (§6b), then 42 on overlap grounds after the pack owner's second review
(§6c). §2's counts table records the whole funnel so the arithmetic is auditable.

## 1. Method

### 1a. Gap list read first

The search vocabulary came from the gap analysis already on disk, not from popular-mod lists:

- `research/w11-consolidation-review.md` — deferred Create/Aeronautics addons, storage
  integrations that do not understand Sable assemblies, and "consolidation lead, not drop-in"
  client QoL.

- `research/candidate-inventory-sweep-2026-11-16.md` — the 492-row dedup baseline, which
  explicitly recommends future passes work **functional batches** (Create/Aeronautics addons,
  combat, worldgen, storage, Thaumaturge, food, railways, server utilities) and add required
  dependencies instead of treating them as exclusion criteria. Its CurseForge failures are
  source-access limits, not rejections.

- `docs/pack-catalog-and-work-orders.md` — pack direction (Create + Aeronautics anchor), the
  no-redundant-storage/backpack rule, 10–15 player target, five-year-old laptop, and the
  "Sable declares ScalableLux incompatible" note.

- `research/reference-packs.md` and `research/expansion-batch-2026-11-16.md` — reference-pack
  composition and what the pack has already added.

Thinnest areas in the existing pool, and therefore searched hardest: **Create/Aeronautics and
Sable addons, Thaumaturge-like magic and Iron's Spells spellbook addons, railways, and combat**.
Storage and backpacks were searched but deliberately deprioritised per the catalog.

### 1b. Sources and exact queries

Primary source: **Modrinth v2 API**, filtered server-side to Minecraft 1.21.1 + NeoForge.
Search URL template (saved with each response):

```
https://api.modrinth.com/v2/search?query=<q>&facets=%5B%5B%22versions%3A1.21.1%22%5D%2C%5B%22categories%3Aneoforge%22%5D%5D&limit=100&index=relevance
```
Then per candidate, two record reads:

```
https://api.modrinth.com/v2/project/<slug>
https://api.modrinth.com/v2/version?game_versions=%5B%221.21.1%22%5D&loaders=%5B%22neoforge%22%5D
```
All 64 searches ran **2026-11-22T00:16Z – 2026-11-22T00:20Z**; all version records were read
**2026-11-22T00:24Z – 2026-11-22T00:38Z**. Requests were serialised (~1/s) to stay well inside
Modrinth's published rate limits. Raw responses:
`research/evidence/candidate-discovery-2026-11-22/search-<query>.json` (query, full URL,
`accessed_utc`, complete response) and `verify-batch1..9.json` (per-project and per-version
records with `checked_utc`).

**Queries issued (all with the 1.21.1 + neoforge facets):**

`aeronautics`, `aeronautics addon`, `airship`, `alchemy`, `armor`, `backpack`, `backup`, `biome`  
`boats`, `boss`, `brew`, `chemistry`, `chunk loading`, `combat`, `contraption`, `cooking`  
`copycat`, `create addon`, `create aeronautics`, `dedicated server`, `diesel`, `dungeon`, `economy`, `enchantment`  
`food farming`, `guns`, `industry`, `iron's spells`, `irons spells addon`, `logistics automation`, `magic`, `memory leak`  
`mining`, `optimization`, `performance`, `performance optimization`, `physics`, `ponder`, `propeller`, `quest`  
`rails`, `railway train`, `sable`, `schematic`, `seasons`, `ships`, `sorting`, `spell`  
`steam`, `storage`, `sublevel`, `teleport`, `terrain`, `thaum`, `thaumaturge`, `thaumcraft`  
`trade`, `train`, `villager`, `waystone`, `weather`, `windmill`, `worldgen structure`, `zeppelin`  

Aggregate: **3,749 hits** returned across 8,397 total matches (100-hit page cap).
`zeppelin` returned zero 1.21.1 NeoForge hits.

**CurseForge: used, but only through the browser, and only for identity checks.**
Scripted HTTP from this host gets **HTTP 403 with a Cloudflare "Just a moment..." interstitial**
for project pages *and* for `/api/v1/mods/search`. That is a source-access limitation and is
recorded as such — it is not evidence that any mod is unavailable. Verbatim capture:
`research/evidence/candidate-discovery-2026-11-22/curseforge-access-attempt.txt`. The browser
could load the pages, so four identity checks were made by reading the rendered file tables;
they are logged in `curseforge-browser-checks.md`. No version number, hash or date in this pass
comes from a CurseForge page.

### 1c. Filter and verification bar

A hit was accepted only if (a) the project had at least one **published 1.21.1 NeoForge
version**, and (b) that version could be read from the **version API record** — never a search
snippet. From the record: exact version name, version URL, `date_published`, release type,
client/server sideness, declared dependencies resolved to project titles, license, source repo,
and the publisher `sha512` plus byte size of the primary file.
The exception is `autotools`, which lists no version files at all; it was rejected at intake for
that reason rather than padded with guesses. Where a field genuinely does not exist (e.g. no
published source repository) it is left empty and the row `review` says so.

## 2. Counts

| Stage | Count |
|---|---|
| Search queries issued | 64 |
| Hits returned | 3,749 |
| Unique projects across all hits | 3,182 |
| Already tracked (candidates.csv, ledger, research CSVs, pin set) | 280 |
| New to the candidate pool | 2,902 |
| Triaged out on pack-direction fit, or no citable 1.21.1 artifact | 2,662 |
| Sent to artifact verification (project + version + dependencies + hash) | 240 reads / 239 projects |
| Already-tracked projects caught during verification | 28 |
| New projects that reached a verification verdict | 211 |
| — rejected at intake (includes the 2 alias duplicates) | 14 |
| — withdrawn because the artifact is already pinned | 3 |
| — initially appended to candidates.csv | 194 |
| — withdrawn on review (6 too-easy, 1 TFMG duplicate, §6b) | 7 |
| — pruned on overlap grounds (§6c) | 33 |
| — re-classified from kept to cut (§6c) | 3 |
| — **final rows in candidates.csv** | **154** |

The 240 verification reads cover 239 distinct projects (`labels` was read under both its slug and
its project ID). Of the 211 new projects that reached a verdict, 194 were appended, 14 were
rejected at intake (§6 — two of those are the alias duplicates), and 3 were withdrawn because the
artifact is already in the pinned set (§7). 194 + 14 + 3 = 211 checks out against the 240 reads.

**Seven of those 194 rows were then withdrawn by the pack owner (2026-11-22) and deleted from both
files, so the count after this pass is 187** — six for making the pack too easy and one
(`create-diesel-generators`) because it duplicates the pinned TFMG. All seven are listed with
reasons in §6b. A second pruning pass (§6c) then took another 36 rows — 33 on overlap grounds
plus 3 the report had wrongly described as retained — leaving **154**. Everything below reflects
the 154.

Build-type mix of the 154 remaining rows: **143 release, 9 beta, 2 alpha**. Both alphas
(`sable_beyond`, `superresolution`) and all 9 beta rows carry an explicit build flag in
`review`. 17 rows have under 50,000 downloads — kept on capability grounds and marked as
skepticism rather than exclusion, per the intake rule.

## 3. Functional gaps addressed

Every appended row is labelled with its gap in `user_constraint`; the counts below are rows,
not judgement, and a row can serve two gaps (it is filed under its primary one).

| Gap | Rows | What was missing before |
|---|---|---|
| Create + Aeronautics / Sable flight & physics | 5 | thin in the 492-row baseline |
| Create industry, power, automation, materials | 6 | thin in the 492-row baseline |
| Create decoration, schematics, authoring | 6 | thin in the 492-row baseline |
| Railways / trains | 11 | searched hardest — largest prior blind spot |
| Thaumaturge-like magic and Iron's Spells spellbooks | 29 | searched hardest — largest prior blind spot |
| Exploration, worldgen, dungeons | 7 | deliberately capped — see below |
| Logistics, teleport, maps | 5 | deliberately capped — see below |
| Storage and inventory | 26 | searched hardest — largest prior blind spot |
| Combat and RPG progression | 9 | deliberately capped — see below |
| Food and farming | 15 | searched hardest — largest prior blind spot |
| Performance and server utilities | 25 | searched hardest — largest prior blind spot |
| Decoration, building, atmosphere | 8 | thin in the 492-row baseline |
| Social / voice | 3 | thin in the 492-row baseline |

The tables total 155 entries for 154 candidates because `xaero-train-map` is filed under both
railways and mapping.

**Three groups were pruned rather than grown (2026-11-22, §6c).** Worldgen/structure content,
teleport/backpack logistics and RPG gear were each trimmed for overlap rather than added to: a
second and third structure mod on top of Sparse Structures + Structure Layout Optimizer +
Create Aeronautics Structures would stack loot density, and two backpacks or two teleport
networks is a decision the pack owner already made by pinning Sophisticated Backpacks and by
never pinning Waystones.

The two structural blind spots the baseline flagged are both now covered: **Create/Aeronautics
addons and Sable-aware physics/schematic tooling** (5 rows in the primary group after the
withdrawals in §6b, including an Aeronautics addon published three days before capture and two
Sable-side tools), and
**Thaumaturge-like magic** (33 rows), where the pool previously had no alchemy/ritual candidate
at all — `theurgy` (classical alchemy and transmutation, Modonomicon-driven) is the closest
analogue to the deferred Thaumcraft niche and is now the leading candidate there.

**Interactions worth auditing first** (recorded per row in `review`):

- **Create / Sable / Aeronautics:** `sablecompat` (All-Rights-Reserved, tags modded blocks for
  Sable physics), `big-contraptions` (client-required/server-unsupported — a dedicated-server
  problem by construction), `sable_beyond` (alpha), and `waystones-sable`, which is the only
  candidate that makes teleportation work inside Sable sub-levels. Six convenience-oriented
  candidates in this group were withdrawn by the pack owner — see §6b.

- **Datapack / worldgen overrides:** `structurify` overlaps the pinned Sparse Structures
  spread and `noisiumforked` + `noisiumed` overlap each other; `biome-replacer`,
  `improved-village-placement` (needs Lithostitched) and `tectonic`-adjacent terrain candidates
  all touch the same Tectonic/GA2/Geophilic layer and must not stack blindly.

- **Shaders / client visual:** `bbrb` (better biome blend, needs Fabric API) and
  `better-biome-blend` are alternatives, not complements; `superresolution` is alpha and
  renderer-adjacent, so it interacts with the pinned Sodium/Iris/Complementary stack.

- **Create rails:** `create-threaded-trains` moves the rail network onto its own thread and
  `create-trainutilities` lists Steam 'n' Rails as optional; `movable-tracks`, `railways-untold`
  and `quality-railway` all write procedural track geometry and will fight each other.

- **Magic stacking:** `spell-engine` + `spell-power` + `magiclib` are libraries, not content;
  `easy-magic` and `sortilege` are rival spell systems to Iron's Spells and should be treated
  as mutually exclusive, not additive.

## 4. New candidates

One row per appended candidate. `Artifact` is the exact version + version URL taken from the
version API record; `sha512` is the first 16 hex characters of the publisher-provided hash of
the primary file (the full hash, byte size and jar name are in the CSV `metadata` column and
in the raw `verify-batch*.json`). `Side` is Modrinth sideness translated to plain English: `both`, `client only`, `server only`. The type column
is that version's own type, with **ALPHA** and **BETA** called out explicitly.

### Create + Aeronautics / Sable flight & physics

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `create-aeronautics-encased-fluid-pipes` | Create Aeronautics: Encased Fluid Pipes | `1.0.8` ([version](https://modrinth.com/mod/create-aeronautics-encased-fluid-pipes/version/sTW1HNzB)) | 2026-11-18 | release | both | 636,954 | MIT | req: Create, Create Aeronautics | `e0bdb9468991d6fd` | [https://github.com/EvanTrow/Create-Aeronautics-Encased-Fluid-Pipes](https://github.com/EvanTrow/Create-Aeronautics-Encased-Fluid-Pipes) |
| `carryon-aeronautics-compat` | Carry On + Create Aeronautics Compat | `1.1.1` ([version](https://modrinth.com/mod/carryon-aeronautics-compat/version/z7xbAdje)) | 2026-05-17 | release | server only | 734,812 | MIT | req: Carry On; opt: Create Aeronautics | `93684af538863a27` | [https://git.gay/copygirl/carryon-aeronautics-compat](https://git.gay/copygirl/carryon-aeronautics-compat) |
| `big-contraptions` | Create: Big Contraptions | `1.0` ([version](https://modrinth.com/mod/big-contraptions/version/F92BjGXG)) | 2025-10-06 | release | client only | 997,534 | MIT | none | `70830507e68f9c12` | [https://github.com/muriplz/createbigcontraptionsmultiloader](https://github.com/muriplz/createbigcontraptionsmultiloader) |
| `sablecompat` | Sable: Physics Compat | `1.3.0` ([version](https://modrinth.com/mod/sablecompat/version/Ucq7afTi)) | 2026-04-24 | release | server only | 809,438 | LicenseRef-All-Rights-Reserved | none | `8da8791d255aeae2` | not published |
| `sable_beyond` | Sable Beyond | `neoforge1.21.1+v0.5.0` ([version](https://modrinth.com/mod/sable_beyond/version/BWQxgVOj)) | 2026-07-03 | **ALPHA** | both | 611,626 | MIT | req: Sable; opt: Create | `2b0faffcde079b6f` | [https://github.com/YassiGame/SableBeyond](https://github.com/YassiGame/SableBeyond) |

### Create industry, power, automation, materials

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `create-new-age` | Create: New Age | `1.2.0+mc1.21.1` ([version](https://modrinth.com/mod/create-new-age/version/IwtuwMZy)) | 2026-06-08 | release | both | 5,821,795 | BSD-3-Clause | req: Create | `5075c6482b800af7` | [https://gitlab.com/antarcticgardens/create-new-age](https://gitlab.com/antarcticgardens/create-new-age) |
| `create-ca` | Create: Components and Additions | `2.3` ([version](https://modrinth.com/mod/create-ca/version/6SvDFvET)) | 2026-06-12 | release | both | 1,002,973 | LGPL-3.0-or-later | req: Create | `1f49614244f07653` | [https://github.com/Sshmoob/Create-Components-and-Additions](https://github.com/Sshmoob/Create-Components-and-Additions) |
| `create_oxidized` | Create: Oxidized | `0.1.3` ([version](https://modrinth.com/mod/create_oxidized/version/z8PFRVBs)) | 2025-03-10 | release | server only | 2,435,822 | MIT | req: Create | `e13c938efe11bf23` | not published |
| `create-copper-zinc` | Create: Copper & Zinc | `2.0.0` ([version](https://modrinth.com/mod/create-copper-zinc/version/1Z1LCW5Z)) | 2026-01-13 | release | both | 1,433,064 | LicenseRef-All-Rights-Reserved | req: Create | `c7aa3c1c35ff7aa2` | not published |
| `azimuth-api` | Azimuth API | `1.4.10` ([version](https://modrinth.com/mod/azimuth-api/version/dxtZVosY)) | 2026-10-04 | release | both | 519,724 | MIT | req: Create | `29d2ee1b146d9104` | not published |
| `create-big-pharma` | Create: Big Pharma | `0.3.1-b` ([version](https://modrinth.com/mod/create-big-pharma/version/X0pTOp4r)) | 2026-07-25 | **BETA** | both | 2,011 | Apache-2.0 | req: Create; opt: Just Enough Items (JEI) | `40d851094218843d` | not published |

### Create decoration, schematics, authoring

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `create-framed` | Create: Framed | `1.8.2+1.21.1` ([version](https://modrinth.com/mod/create-framed/version/yioQUGiO)) | 2026-07-08 | release | both | 2,915,452 | MIT | req: Create; opt: Dye Depot | `38a3ad408a563543` | [https://github.com/DakotaPride/create-framed](https://github.com/DakotaPride/create-framed) |
| `createschematicchecker` | Create: SchematicChecker | `1.21.1-2.27.47-6.0-neoforge` ([version](https://modrinth.com/mod/createschematicchecker/version/RFQJoh8W)) | 2026-09-27 | release | optional both | 427,565 | GPL-3.0-only | req: Create; opt: Just Enough Items (JEI), Observable | `0157a5289f0815e3` | [https://github.com/duckgun13476/Create-SchematicChecker](https://github.com/duckgun13476/Create-SchematicChecker) |
| `the-ponderer` | Ponderer - 思索者 | `1.12.0` ([version](https://modrinth.com/mod/the-ponderer/version/8UWz9exc)) | 2026-11-18 | release | optional both | 1,870,946 | MIT | req: Ponderer - 思索者; opt: Just Enough Items (JEI) | `e392ded78ac82c63` | [https://github.com/Nobodiiiii/Ponderer](https://github.com/Nobodiiiii/Ponderer) |
| `ponder-kjs` | Ponder for KubeJS | `1.21.1-2.4.0+neoforge` ([version](https://modrinth.com/mod/ponder-kjs/version/BqhDf7W8)) | 2026-01-09 | release | client only | 1,585,929 | MIT | req: KubeJS | `6390c4bf631561c2` | [https://github.com/AlmostReliable/ponderjs](https://github.com/AlmostReliable/ponderjs) |
| `create-fast-schematic-cannon` | Create: FastSchematicCannon | `1.21.1-2.6.1-neoforge` ([version](https://modrinth.com/mod/create-fast-schematic-cannon/version/bG6IJw6J)) | 2026-09-02 | **BETA** | optional both | 741,713 | MIT | req: Create; opt: Observable, Just Enough Items (JEI) | `43488e4adc9ec92f` | [https://github.com/duckgun13476/Create-FastCannon](https://github.com/duckgun13476/Create-FastCannon) |
| `create-let-the-adventure-begin` | Create: Let The Adventure Begin | `4.1.1` ([version](https://modrinth.com/mod/create-let-the-adventure-begin/version/BQPhIZA4)) | 2026-11-09 | release | optional client | 1,406,227 | GPL-3.0-only | none | `4cdf61c004010585` | [https://github.com/not-jun0/Create-Let-The-Adventure-Begin](https://github.com/not-jun0/Create-Let-The-Adventure-Begin) |

### Railways / trains

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `blocks-bogies` | Create: Blocks & Bogies | `1.0.8-1.21.1` ([version](https://modrinth.com/mod/blocks-bogies/version/nC19ZMKK)) | 2026-08-24 | release | both | 1,104,594 | LGPL-3.0-only | req: Create | `9f40b8c13f3acad6` | [https://github.com/WeidosOddities/Blocks-And-Bogies](https://github.com/WeidosOddities/Blocks-And-Bogies) |
| `create-train-parts` | Create Train Parts | `0.6.0` ([version](https://modrinth.com/mod/create-train-parts/version/dnQAZL4P)) | 2026-11-13 | release | both | 581,441 | MIT | req: Create | `0a967d7f550a683d` | [https://github.com/TiesToetToet/Create-Train-Parts](https://github.com/TiesToetToet/Create-Train-Parts) |
| `create-train-perspective` | Create: Train Perspective | `1.1.1+neoforge-1.21.1` ([version](https://modrinth.com/mod/create-train-perspective/version/dR2F5bfH)) | 2026-06-07 | release | client only | 374,153 | MIT | req: Create; opt: Cloth Config API | `e41edde5aefad71a` | [https://github.com/der-fruhling/create-train-perspective](https://github.com/der-fruhling/create-train-perspective) |
| `create-trainutilities` | Create Train Utilities (Create Train Doors) | `3.1.0` ([version](https://modrinth.com/mod/create-trainutilities/version/MeF3ulWd)) | 2026-08-16 | release | both | 349,692 | AGPL-3.0-only | req: Architectury API, DragonLib, Create; opt: Steam 'n' Rails Neoforge | `a892b0b06947830c` | [https://github.com/ProgrammerLP/Create-Trainutilities](https://github.com/ProgrammerLP/Create-Trainutilities) |
| `track-api` | Track API | `1.21.1-neoforge-1.3` ([version](https://modrinth.com/mod/track-api/version/HUL3JKm5)) | 2026-06-14 | release | both | 171,935 | MIT | none | `b79e5962e0fd9bef` | [https://github.com/TeamOpenIndustry/TrackAPI](https://github.com/TeamOpenIndustry/TrackAPI) |
| `create-rail-grinding` | Create: Train Track Rail Grinding | `1.2.2+mc1.21.1` ([version](https://modrinth.com/mod/create-rail-grinding/version/CXkzFrZ9)) | 2026-07-30 | release | both | 112,940 | MIT | none | `5b6cb02081ef2947` | [https://github.com/JuniKnytt/CreateRailGrinding](https://github.com/JuniKnytt/CreateRailGrinding) |
| `railways-untold` | Railways Untold | `1.2.2` ([version](https://modrinth.com/mod/railways-untold/version/guWxFvi4)) | 2026-08-28 | release | both | 35,023 | LicenseRef-All-Rights-Reserved | none | `36f7f2f6717ec251` | not published |
| `create-immersive-signals` | Create: Immersive Signals | `1.9.35-beta` ([version](https://modrinth.com/mod/create-immersive-signals/version/cxiA1g35)) | 2026-10-24 | **BETA** | both | 9,385 | LGPL-3.0-only | none | `f9c3557e454dfb17` | [https://github.com/VenomiXeD/Swe-Signal](https://github.com/VenomiXeD/Swe-Signal) |
| `create-train-track-updated` | Create Train Track Updated | `1.4` ([version](https://modrinth.com/mod/create-train-track-updated/version/JFgW1zav)) | 2026-08-26 | release | both | 4,387 | MIT | none | `2654a0e1d354b4ef` | not published |
| `moretraffic` | MoreTraffic | `0.2.7-beta` ([version](https://modrinth.com/mod/moretraffic/version/Q7LwNzmY)) | 2026-09-12 | **BETA** | both | 2,473 | GPL-2.0-only | none | `cee8a37e478840b9` | [https://github.com/tomas65107/moretraffic](https://github.com/tomas65107/moretraffic) |
| `xaero-train-map` | Xaero Train Map | `1.0.0` ([version](https://modrinth.com/mod/xaero-train-map/version/mgDpAA4x)) | 2025-06-27 | release | client only | 93,503 | MIT | req: Create, Xaero's World Map | `6bdd0cc65492523c` | [https://github.com/1foxy2/xaero-train-map](https://github.com/1foxy2/xaero-train-map) |

### Thaumaturge-like magic and Iron's Spells spellbooks

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `theurgy` | Theurgy | `1.21.1-neoforge-1.80.0` ([version](https://modrinth.com/mod/theurgy/version/lFzzW1Ux)) | 2026-11-16 | release | both | 231,645 | MIT | req: Modonomicon, Geckolib; opt: Just Enough Items (JEI), Jade 🔍 | `e6212c399a388689` | [https://github.com/klikli-dev/theurgy](https://github.com/klikli-dev/theurgy) |
| `modonomicon` | Modonomicon | `1.21.1-1.123.1` ([version](https://modrinth.com/mod/modonomicon/version/B0Pncoub)) | 2026-11-16 | release | both | 1,523,507 | MIT AND CC-BY-4.0 | opt: Just Enough Items (JEI) | `ced29058dfd33e29` | [https://github.com/klikli-dev/modonomicon](https://github.com/klikli-dev/modonomicon) |
| `easy-magic` | Easy Magic | `v21.1.4-1.21.1-NeoForge` ([version](https://modrinth.com/mod/easy-magic/version/MxbfrOEv)) | 2025-10-26 | release | both | 14,655,645 | MPL-2.0 | req: Puzzles Lib; opt: Forge Config Screens | `30c7383c0f3b6d76` | [https://github.com/Fuzss/easymagic](https://github.com/Fuzss/easymagic) |
| `spell-engine` | Spell Engine | `1.10.9+1.21.1-neoforge` ([version](https://modrinth.com/mod/spell-engine/version/IYoY9AHA)) | 2026-09-29 | release | both | 6,458,184 | GPL-3.0-only | req: playerAnimator, Curios API, Cloth Config API, Spell Power Attributes | `5b8006be48584abe` | [https://github.com/ZsoltMolnarrr/SpellEngine](https://github.com/ZsoltMolnarrr/SpellEngine) |
| `spell-power` | Spell Power Attributes | `1.6.0+1.21.1-neoforge` ([version](https://modrinth.com/mod/spell-power/version/RFCD8Aio)) | 2026-08-12 | release | both | 6,172,567 | LGPL-3.0-only | none | `b4f9ae2524783a2f` | [https://github.com/ZsoltMolnarrr/SpellPower](https://github.com/ZsoltMolnarrr/SpellPower) |
| `magiclib` | MagicLib | `v0.8.882-mc1.21.1-neoforge` ([version](https://modrinth.com/mod/magiclib/version/t8Km6ejk)) | 2026-09-27 | release | both | 900,617 | LGPL-3.0-only | opt: MaFgLib | `ef38b9a682b6ce65` | [https://github.com/Hendrix-Shen/MagicLib](https://github.com/Hendrix-Shen/MagicLib) |
| `thaumon` | Thaumon | `2.3.0+1.21` ([version](https://modrinth.com/mod/thaumon/version/rx9dpWVN)) | 2024-07-01 | release | both | 1,478,356 | MIT | none | `4a980fa5e0717eb7` | [https://github.com/shizotoaster/thaumon](https://github.com/shizotoaster/thaumon) |
| `create-wizardry` | Create: Wizardry | `1.21.1-0.5.1-pre1` ([version](https://modrinth.com/mod/create-wizardry/version/K1xkNKKf)) | 2026-06-28 | **BETA** | both | 473,237 | LicenseRef-All-Rights-Reserved | none | `273078193837b10c` | [https://github.com/TTZPlayz/create_wizardry-1.21.1](https://github.com/TTZPlayz/create_wizardry-1.21.1) |
| `forcemaster-rpg-class` | Forcemaster (RPG Series Plus) | `3.2.0+1.21.1-neoforge` ([version](https://modrinth.com/mod/forcemaster-rpg-class/version/fyug07lZ)) | 2026-10-11 | release | both | 750,411 | LicenseRef-All-Rights-Reserved | req: Spell Engine, More RPG Library, Armor Model API | `1984102770001c95` | [https://github.com/ProfessorFichte/Forcemaster-RPG-Class](https://github.com/ProfessorFichte/Forcemaster-RPG-Class) |
| `elemental-wizards-rpg` | Elemental Wizards (RPG Series Plus) | `3.2.2+1.21.1-neoforge` ([version](https://modrinth.com/mod/elemental-wizards-rpg/version/ILCiLArI)) | 2026-10-25 | release | both | 655,866 | LicenseRef-All-Rights-Reserved | req: Spell Engine, More RPG Library, Wizards (RPG Series); opt: LNE Wizards Add-On | `4ed741dc63c878a5` | [https://github.com/ProfessorFichte/Elemental-Wizards-RPG-Class](https://github.com/ProfessorFichte/Elemental-Wizards-RPG-Class) |
| `dark-doppelganger` | Dark Doppelganger - Irons Spells And Spellbooks Addon | `4.6.0-1.21.1` ([version](https://modrinth.com/mod/dark-doppelganger/version/zJRFfQvM)) | 2026-11-18 | release | both | 459,399 | LicenseRef-All-Rights-Reserved | req: Iron's Spells 'n Spellbooks | `970cacc4fe4578ef` | [https://github.com/Bandit-bytes/darkdoppelganger](https://github.com/Bandit-bytes/darkdoppelganger) |
| `aces-spell-utils` | Ace's Spell Utils | `1.2.7.5-1.21.1` ([version](https://modrinth.com/mod/aces-spell-utils/version/TqHb6wO4)) | 2026-10-23 | release | both | 195,967 | MIT | req: Iron's Spells 'n Spellbooks | `b521273ca9500cae` | [https://github.com/AceTheEldritchKing/Aces_Spell_Utils](https://github.com/AceTheEldritchKing/Aces_Spell_Utils) |
| `apprentices-codex` | Apprentice's Codex | `1.0.1` ([version](https://modrinth.com/mod/apprentices-codex/version/4Wz2Dikf)) | 2026-11-01 | release | both | 243,840 | MIT | req: Iron's Spells 'n Spellbooks; INCOMPAT: Accessories Compatibility Layer | `972cab3c8a1c8527` | [https://github.com/hexqua/apprentice_codex](https://github.com/hexqua/apprentice_codex) |
| `the-magic-mirror` | The Magic Mirror | `1.21.1-1.0.1.2703` ([version](https://modrinth.com/mod/the-magic-mirror/version/IwljwFUh)) | 2026-10-04 | release | both | 94,529 | GPL-3.0-only | none | `a769cfa449b5026c` | [https://github.com/TBoshoven/MinecraftMods](https://github.com/TBoshoven/MinecraftMods) |
| `irons-spellbooks-arcane-essence-blocks` | iron's spellbooks arcane essence blocks | `1.0.1` ([version](https://modrinth.com/mod/irons-spellbooks-arcane-essence-blocks/version/Amnk4kDG)) | 2025-01-20 | release | both | 400,564 | LicenseRef-All-Rights-Reserved | req: Iron's Spells 'n Spellbooks | `d3552483a71090ee` | not published |
| `irons-spells-n-spellbooks-restricitons` | Irons Spells 'n Spellbooks Restrictions | `1.21.1-5.2.0` ([version](https://modrinth.com/mod/irons-spells-n-spellbooks-restricitons/version/CZzeonys)) | 2026-07-17 | release | both | 135,730 | LicenseRef-All-Rights-Reserved | req: Iron's Spells 'n Spellbooks | `4dede15acea9d561` | [https://codeberg.org/NanaCantCode/Irons-Restrictions](https://codeberg.org/NanaCantCode/Irons-Restrictions) |
| `irons-spells-n-spellbooks-unstable-magic` | Iron's Spells 'n Spellbooks: Unstable Magic | `0.6.0` ([version](https://modrinth.com/mod/irons-spells-n-spellbooks-unstable-magic/version/P00uc9cs)) | 2026-07-02 | release | both | 2,202 | LicenseRef-All-Rights-Reserved | req: Iron's Spells 'n Spellbooks | `bba2be92f7b8a9cb` | not published |
| `spells-gone-wrong` | Spells Gone Wrong (Iron's Spells N Spellbooks) | `1.21.1-2.0.1` ([version](https://modrinth.com/mod/spells-gone-wrong/version/wXXqyskO)) | 2026-07-04 | release | both | 42,982 | LicenseRef-All-Rights-Reserved | req: Iron's Spells 'n Spellbooks, JinxedLib | `00389f516532c5e7` | [https://github.com/KekeCreations/Spells-Gone-Wrong](https://github.com/KekeCreations/Spells-Gone-Wrong) |
| `iss-food-spelling` | ISS: Food Spelling | `1.0.1` ([version](https://modrinth.com/mod/iss-food-spelling/version/HPxTZpb5)) | 2026-01-25 | release | both | 32,947 | MIT | req: Iron's Spells 'n Spellbooks | `4d894aee97beaf13` | [https://github.com/mrqx0195/ISS-FoodSpelling](https://github.com/mrqx0195/ISS-FoodSpelling) |
| `aeromancy-additions` | SnackPirate's Aeromancy Additions | `1.2.8` ([version](https://modrinth.com/mod/aeromancy-additions/version/BIUbXz9g)) | 2026-06-15 | release | both | 36,098 | MIT | none | `07b6ec26de94216a` | [https://github.com/snackerpirater/aero-additions](https://github.com/snackerpirater/aero-additions) |
| `elemental-metals-magical-metallurgy-series` | Elemental Metals [Magical Metallurgy Series] | `0.0.4-1.21.1` ([version](https://modrinth.com/mod/elemental-metals-magical-metallurgy-series/version/qkJeD0T9)) | 2026-01-30 | release | both | 59,555 | LicenseRef-All-Rights-Reserved | none | `879877f4683707f0` | not published |
| `more-runes-more-magic-series` | More Runes [More Magic Series] | `0.0.2-1.21.1` ([version](https://modrinth.com/mod/more-runes-more-magic-series/version/fv9NdYZJ)) | 2026-01-30 | release | both | 49,072 | LicenseRef-All-Rights-Reserved | req: Runes | `4bbcdcd644346057` | not published |
| `more-craftings-of-runes` | More Craftings of Runes  [More Magic Series] | `0.0.2-1.21.1` ([version](https://modrinth.com/mod/more-craftings-of-runes/version/L2pgt4wb)) | 2026-01-30 | release | both | 59,380 | LicenseRef-All-Rights-Reserved | req: Runes | `86b65dcae602a537` | not published |
| `more-wizards-more-magic-series` | More Wizards [More Magic Series] | `0.1.8-1.21.1` ([version](https://modrinth.com/mod/more-wizards-more-magic-series/version/5iDYC0gf)) | 2026-01-30 | release | both | 47,284 | LicenseRef-All-Rights-Reserved | req: Elemental Metals [Magical Metallurgy Series], More Craftings of Runes  [More Magic Series], Spell Power Attributes, AzureLib Armor, Spell Engine, Dragonsteel & Star Alloy [Magical Metallurgy Series], Runes; opt: Better Combat, Wizards (RPG Series) | `7d0b7c573f98a1ac` | not published |
| `the-ancient-trinkets-index` | The Ancient Trinkets Index [More Magic Series] | `1.0.0-1.21.1` ([version](https://modrinth.com/mod/the-ancient-trinkets-index/version/x941Bok3)) | 2026-01-30 | release | both | 42,334 | LicenseRef-All-Rights-Reserved | req: Ranged Weapon API, Spell Power Attributes, OR-Lib; opt: More Wizards [More Magic Series], Paladins & Priests (RPG Series), Wizards (RPG Series) | `c61fe44a88c0a96a` | not published |
| `spellbooks-of-twilight-irons-spells-x-the-twilight-forest-add` | Spellbooks Of Twilight : Iron's Spells x The Twilight Forest Add | `0.1` ([version](https://modrinth.com/mod/spellbooks-of-twilight-irons-spells-x-the-twilight-forest-add/version/SmIrYfka)) | 2026-09-09 | release | both | 1,264 | MIT | req: Iron's Spells 'n Spellbooks, Ace's Spell Utils | `7cb897d9329b4cff` | [https://github.com/RedReaper28/ISS-Spells_Of_The_Twilight-](https://github.com/RedReaper28/ISS-Spells_Of_The_Twilight-) |
| `easy-arcane-an-irons-spells-spellbooks-addon` | Easy Arcane: An Iron's Spells 'n Spellbooks Addon | `1.0.0` ([version](https://modrinth.com/mod/easy-arcane-an-irons-spells-spellbooks-addon/version/MtNCLMOX)) | 2026-08-24 | release | both | 1,540 | MIT | req: Iron's Spells 'n Spellbooks | `fd2e93ce74f1055b` | not published |
| `valiant-irons-spells-n-spellbooks-addon` | Valiant - Iron's Spells 'n Spellbooks Addon | `0.0.1` ([version](https://modrinth.com/mod/valiant-irons-spells-n-spellbooks-addon/version/KLiRy3iX)) | 2026-04-21 | release | both | 1,254 | LicenseRef-All-Rights-Reserved | req: Iron's Spells 'n Spellbooks | `50064377080bcce8` | not published |
| `ironsable-x-winds-spellbooks` | IronSable X Wind's Spellbooks | `1.0.0` ([version](https://modrinth.com/mod/ironsable-x-winds-spellbooks/version/hygv0Cx2)) | 2026-08-07 | release | both | 1,948 | LicenseRef-duble | req: IronSable, Iron's Spells 'n Spellbooks, Create Aeronautics | `007627a738974ce3` | not published |

### Exploration, worldgen, dungeons

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `nullscape` | Nullscape | `1.2.14` ([version](https://modrinth.com/mod/nullscape/version/3fv8O3xX)) | 2025-10-07 | release | optional client | 5,988,603 | LicenseRef-Stardust-Labs-License | none | `b35a9dfdc7180ca8` | [https://github.com/Stardust-Labs-MC/Nullscape](https://github.com/Stardust-Labs-MC/Nullscape) |
| `amplified-nether` | Amplified Nether | `1.2.16` ([version](https://modrinth.com/mod/amplified-nether/version/agiByWs3)) | 2026-07-13 | release | optional client | 2,437,376 | LicenseRef-Stardust-Labs-License | none | `1d778f0df10a97b9` | [https://github.com/Stardust-Labs-MC/Amplified-Nether](https://github.com/Stardust-Labs-MC/Amplified-Nether) |
| `spelunkery` | Spelunkery | `1.21.1-0.4.5` ([version](https://modrinth.com/mod/spelunkery/version/A9ac6DN7)) | 2026-11-15 | release | both | 2,480,204 | LGPL-3.0-only | req: Moonlight Lib | `fa5c0d8a537bb5c4` | [https://github.com/AstralOrdana/Spelunkery](https://github.com/AstralOrdana/Spelunkery) |
| `mythic-upgrades` | Mythic Upgrades | `5.1.1` ([version](https://modrinth.com/mod/mythic-upgrades/version/VBEYC2jr)) | 2026-09-28 | release | both | 2,644,802 | MIT | req: Cloth Config API | `6568a21f01fa1844` | [https://github.com/TriQue06/mythic-upgrades-multiloader](https://github.com/TriQue06/mythic-upgrades-multiloader) |
| `the-roads-more-travelled` | The Roads More Travelled [TRMT] | `0.5.1-1.21.1-neoforge` ([version](https://modrinth.com/mod/the-roads-more-travelled/version/JbhahSQp)) | 2026-05-31 | **BETA** | both | 247,496 | CC-BY-NC-4.0 | none | `9f9c621358216896` | [https://github.com/milkucha/trmt](https://github.com/milkucha/trmt) |
| `structurify` | Structurify - Structure Control | `neoforge-2.0.43+mc1.21.1` ([version](https://modrinth.com/mod/structurify/version/KDqZzIc2)) | 2026-10-12 | release | both | 3,421,915 | LicenseRef-CC-BY-NC-ND-4.0 | req: YetAnotherConfigLib (YACL) | `2a7ee8d9776c9d95` | [https://github.com/Faboslav/structurify](https://github.com/Faboslav/structurify) |
| `noisiumed` | Noisiumed | `3.0.6` ([version](https://modrinth.com/mod/noisiumed/version/U3gpLtpO)) | 2026-07-21 | release | server only | 181,661 | GPL-3.0-only | none | `327f828d09b0a736` | [https://github.com/imbavirus/noisiumed](https://github.com/imbavirus/noisiumed) |

### Logistics, teleport, maps

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `create-contraption-terminals` | Create Contraption Terminals | `1.21.1-1.4.0` ([version](https://modrinth.com/mod/create-contraption-terminals/version/gBvq8zOa)) | 2026-08-12 | release | both | 2,764,661 | MIT | req: Tom's Simple Storage Mod, Create | `7ee2c06c244223e6` | [https://github.com/tom5454/Create-Contraption-Terminals](https://github.com/tom5454/Create-Contraption-Terminals) |
| `create-xaeros-map` | Create - Xaero's map | `1.4.2` ([version](https://modrinth.com/mod/create-xaeros-map/version/x8eDZf7t)) | 2026-10-25 | release | client only | 17,412 | MIT | req: Xaero's World Map | `98f9d99ec23c8ad7` | not published |
| `xaero-train-map` | Xaero Train Map | `1.0.0` ([version](https://modrinth.com/mod/xaero-train-map/version/mgDpAA4x)) | 2025-06-27 | release | client only | 93,503 | MIT | req: Create, Xaero's World Map | `6bdd0cc65492523c` | [https://github.com/1foxy2/xaero-train-map](https://github.com/1foxy2/xaero-train-map) |
| `journeymap` | JourneyMap | `1.21.1-6.0.9+neoforge` ([version](https://modrinth.com/mod/journeymap/version/CtFE7hwT)) | 2026-09-19 | release | optional both | 15,632,827 | LicenseRef-All-Rights-Reserved | none | `8900ee4cdb7d1ffb` | [https://github.com/TeamJM/journeymap](https://github.com/TeamJM/journeymap) |
| `map-atlases-forge` | Map Atlases [Forge] | `1.21-7.0.1` ([version](https://modrinth.com/mod/map-atlases-forge/version/ecuMnNO4)) | 2026-09-26 | release | both | 1,005,173 | GPL-3.0-only | req: Moonlight Lib | `28146573e0c274c1` | [https://github.com/MehVahdJukaar/mapatlases-neoforge](https://github.com/MehVahdJukaar/mapatlases-neoforge) |

### Storage and inventory

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `toms-storage` | Tom's Simple Storage Mod | `1.21-2.4.2` ([version](https://modrinth.com/mod/toms-storage/version/WQAMoIMC)) | 2026-08-30 | release | both | 21,408,651 | MIT | opt: EMI, Roughly Enough Items (REI), Polymorph, Just Enough Items (JEI), Sophisticated Storage | `53db61b4486616b3` | [https://github.com/tom5454/Toms-Storage](https://github.com/tom5454/Toms-Storage) |
| `storagedrawers` | Storage Drawers | `1.21.1-13.11.4` ([version](https://modrinth.com/mod/storagedrawers/version/px0CCB06)) | 2025-09-14 | release | both | 4,384,400 | MIT | none | `df97b8b5053a9022` | [https://github.com/jaquadro/StorageDrawers](https://github.com/jaquadro/StorageDrawers) |
| `create-compatible-storage` | Create: Compatible Storage | `2.14.0-mc1.21.1-neoforge` ([version](https://modrinth.com/mod/create-compatible-storage/version/EJPTNOry)) | 2026-10-18 | release | both | 1,188,730 | GPL-3.0-or-later | req: Create; opt: Moonlight Lib, [Let's Do] Vinery, [Let's Do] Bakery - Farm&Charm Compat, Farmer's Delight, Hexerei, Every Compat (Wood Good), [Let's Do] Furniture, [Let's Do] Candlelight - Farm&Charm compat, Immersive Engineering, Storage Delight, TerraFirmaCraft, Handcrafted, Chipped, Quark, Another Furniture, Carved Wood, Every Compat (Stone Zone), Iron Chests, Ars Nouveau, Goety - The Dark Arts, More Chests Variants (MCV), Alex's Caves, Iron Shulker Boxes, ArborFirmaCraft (AFC), [Let's Do] Beachparty, [Let's Do] Meadow, [Let's Do] Brewery - Farm&Charm Compat, Stone Chest, Woodworks | `ac77f62083c57776` | [https://github.com/DadamaldaDad/create-compatible-storage](https://github.com/DadamaldaDad/create-compatible-storage) |
| `create-storage-neo-forge` | Create: Storage [Neo/Forge] | `1.3.9` ([version](https://modrinth.com/mod/create-storage-neo-forge/version/6LuJGX9g)) | 2026-11-19 | release | both | 943,102 | GPL-3.0-or-later | none | `98230e2425cab13b` | [https://github.com/ausmez/create-storage-neo-forge](https://github.com/ausmez/create-storage-neo-forge) |
| `create-compressed` | Create Compressed | `2.2.0` ([version](https://modrinth.com/mod/create-compressed/version/rW8MeyAL)) | 2025-03-01 | release | both | 846,233 | LicenseRef-All-Rights-Reserved | req: Create | `b0f9f1a324c30cd6` | not published |
| `beyond_storage_addon` | Beyond storage addon | `1.4.0-1.21.1-neoforge` ([version](https://modrinth.com/mod/beyond_storage_addon/version/jZNalXSi)) | 2026-07-26 | release | both | 1,437,371 | MIT | req: Beyond Dimensions | `dcd911c4235200ff` | not published |
| `enderchests` | EnderChests | `1.21.1-1.0` ([version](https://modrinth.com/mod/enderchests/version/h1wflNQi)) | 2025-08-22 | release | both | 951,690 | LicenseRef-All-Rights-Reserved | req: ShetiPhianCore | `511749a3f7c3398f` | not published |
| `ender-storage` | Ender Storage | `2.13.0.191` ([version](https://modrinth.com/mod/ender-storage/version/iDxzdaLT)) | 2025-02-05 | release | both | 707,913 | MIT | req: CodeChicken Lib | `4a65d6c2d098e4db` | [https://github.com/TheCBProject/EnderStorage](https://github.com/TheCBProject/EnderStorage) |
| `simple-storage-network` | Simple Storage Network | `1.21.1-1.13.2` ([version](https://modrinth.com/mod/simple-storage-network/version/uD3jUj5S)) | 2026-08-23 | release | both | 471,584 | LicenseRef-All-Rights-Reserved | none | `080ff0e463c013e6` | not published |
| `stacked-blocks` | Stacked Blocks | `25.02.13-1.21-neoforge` ([version](https://modrinth.com/mod/stacked-blocks/version/3kRZPPGM)) | 2025-02-13 | release | both | 323,694 | MIT | none | `09e03e2e3d5ec6e4` | [https://github.com/axperty/stackedblocks](https://github.com/axperty/stackedblocks) |
| `universal-grid` | Universal Grid | `1.21.1-0.3.3` ([version](https://modrinth.com/mod/universal-grid/version/8vN1cVJh)) | 2026-11-12 | release | both | 295,193 | MIT | req: Refined Storage - Quartz Arsenal, Refined Storage; opt: Curios API | `fca6f37199ea1462` | [https://github.com/starforcraft/Universal-Grid](https://github.com/starforcraft/Universal-Grid) |
| `extrastorage` | ExtraStorage | `5.1.0` ([version](https://modrinth.com/mod/extrastorage/version/7jMnOIzn)) | 2026-10-17 | release | both | 225,939 | AGPL-3.0-only | req: Refined Storage, EdivadLib | `29e58ba1cf5aff86` | [https://github.com/Edivad99/ExtraStorage](https://github.com/Edivad99/ExtraStorage) |
| `storage-drawers-create-compat` | Create: Storage Drawers compat | `1.0.1+mod` ([version](https://modrinth.com/mod/storage-drawers-create-compat/version/akK0oNH8)) | 2025-05-28 | release | optional client | 262,453 | MIT | req: Create, Storage Drawers | `6c317f53d5bb5bbd` | [https://github.com/GnegDev/Storage-Drawers-Create-compat](https://github.com/GnegDev/Storage-Drawers-Create-compat) |
| `displaycase` | Display Case | `1.2` ([version](https://modrinth.com/mod/displaycase/version/RvZYsas0)) | 2025-03-28 | release | both | 1,320,179 | LicenseRef-All-Rights-Reserved | none | `d089b578c0450d08` | not published |
| `labels` | Storage Labels | `1.21-2.1.1` ([version](https://modrinth.com/mod/labels/version/oQH8Om8c)) | 2026-07-24 | release | both | 1,692,263 | LicenseRef-All-Rights-Reserved | req: Moonlight Lib | `d1418dad839434e9` | [https://github.com/MehVahdJukaar/labels-multi](https://github.com/MehVahdJukaar/labels-multi) |
| `storage-delight` | Storage Delight | `26.09.17-1.21-neoforge` ([version](https://modrinth.com/mod/storage-delight/version/7I2UUB9l)) | 2026-09-18 | release | both | 2,179,761 | MIT | none | `9acf5df836d82c2c` | [https://github.com/axperty/storagedelight](https://github.com/axperty/storagedelight) |
| `crate-delight` | Crate Delight | `26.07.01-1.21-neoforge` ([version](https://modrinth.com/mod/crate-delight/version/8x7j76JV)) | 2026-07-01 | release | both | 4,005,893 | MIT | none | `8378c2b0289f2b76` | [https://github.com/axperty/cratedelight](https://github.com/axperty/cratedelight) |
| `sort-it-out` | Sort It Out! | `1.5.0+1.21.1` ([version](https://modrinth.com/mod/sort-it-out/version/gmT31oC7)) | 2026-07-22 | release | optional both | 262,419 | MIT | req: JamLib | `abe1d9fc56498ad0` | [https://github.com/JamCoreModding/sort-it-out](https://github.com/JamCoreModding/sort-it-out) |
| `clientsort` | Client Sort | `3.89.2+1.21.1` ([version](https://modrinth.com/mod/clientsort/version/2c4hM8Ut)) | 2026-09-26 | release | optional server | 6,592,875 | Apache-2.0 | req: Cloth Config API | `64fbd0f381e01c69` | [https://github.com/TerminalMC/ClientSort](https://github.com/TerminalMC/ClientSort) |
| `nemos-inventory-sorting` | Nemo's Inventory Sorting | `1.21.1-1.8.2.1` ([version](https://modrinth.com/mod/nemos-inventory-sorting/version/Foc0173y)) | 2025-05-02 | release | client only | 1,558,330 | LicenseRef-All-Rights-Reserved | none | `8e9318f92c82adc1` | [https://github.com/NemoNotFound/NemosInventorySorting](https://github.com/NemoNotFound/NemosInventorySorting) |
| `sophisticated-sorter` | Sophisticated Sorter | `1.1.1` ([version](https://modrinth.com/mod/sophisticated-sorter/version/NBVaQWhY)) | 2026-09-14 | release | unknown/unknown | 168,793 | GPL-3.0-only | none | `09ecb7bfdedfc445` | [https://github.com/Tower-of-Sighs/SophisticatedSorter](https://github.com/Tower-of-Sighs/SophisticatedSorter) |
| `sophisticated-jei-index` | Sophisticated JEI Index | `1.2.4` ([version](https://modrinth.com/mod/sophisticated-jei-index/version/D9N5WqWP)) | 2026-10-08 | release | both | 167,304 | MIT | none | `c34c1857f6d87fe4` | [https://github.com/AmicBeam/Sophisticated-JEI-Index](https://github.com/AmicBeam/Sophisticated-JEI-Index) |
| `inventory-interactions` | Inventory Interactions | `2.3.0+1.21.1+neoforge` ([version](https://modrinth.com/mod/inventory-interactions/version/i2LLrcFh)) | 2026-11-20 | release | client only | 336,616 | CC-BY-ND-4.0 | req: Inventory Particles, MossyLib; opt: YetAnotherConfigLib (YACL) | `cc3342d5119d2e11` | [https://github.com/LopyMine/Inventory-Interactions/](https://github.com/LopyMine/Inventory-Interactions/) |
| `sophisticated-inventory-interactions` | Sophisticated Inventory Interactions | `1.21.1-0.1.16.239` ([version](https://modrinth.com/mod/sophisticated-inventory-interactions/version/7oGWifbP)) | 2026-11-16 | release | both | 267,654 | LicenseRef-All-Rights-Reserved | req: Sophisticated Core | `cfa45d53fcbec956` | [https://github.com/P3pp3rF1y/SophisticatedInventoryInteractions](https://github.com/P3pp3rF1y/SophisticatedInventoryInteractions) |
| `bundle-api` | Bundle API | `1.1.0-neoforge` ([version](https://modrinth.com/mod/bundle-api/version/w5F5wdko)) | 2025-09-17 | release | both | 567,050 | MIT | none | `b9775122f35f84a3` | [https://github.com/TheRedBrain/bundle-api](https://github.com/TheRedBrain/bundle-api) |
| `libipn` | libIPN | `neoforge-1.21.1-6.6.3` ([version](https://modrinth.com/mod/libipn/version/BGe4KMlE)) | 2026-03-25 | release | client only | 37,063,998 | AGPL-3.0-or-later | req: Kotlin for Forge | `89383465eb8dfa29` | [https://github.com/blackd/libIPN](https://github.com/blackd/libIPN) |

### Combat and RPG progression

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `l_enders-cataclysm` | L_Ender's Cataclysm | `3.33` ([version](https://modrinth.com/mod/l_enders-cataclysm/version/PsPYpoCC)) | 2026-09-20 | release | both | 19,527,358 | CC-BY-NC-ND-4.0 | req: Lionfish-API, Curios API | `289f6e8364a6e432` | [https://github.com/lender544/new1.20.1/tree/master](https://github.com/lender544/new1.20.1/tree/master) |
| `better-combat` | Better Combat | `2.4.0+1.21.1-neoforge` ([version](https://modrinth.com/mod/better-combat/version/VhIOvcXP)) | 2026-07-14 | release | both | 17,658,393 | LicenseRef-All-Rights-Reserved | req: playerAnimator, Cloth Config API | `db24730a42ae7e2d` | [https://github.com/ZsoltMolnarrr/BetterCombat](https://github.com/ZsoltMolnarrr/BetterCombat) |
| `mowzies-mobs` | Mowzie's Mobs | `1.8.2` ([version](https://modrinth.com/mod/mowzies-mobs/version/xgAXTl17)) | 2026-03-15 | release | both | 8,949,805 | LicenseRef-Mowzies-Mobs-License | req: Geckolib | `ab10d2f759df613d` | [https://github.com/BobMowzie/MowziesMobs](https://github.com/BobMowzie/MowziesMobs) |
| `immersive-armors` | Immersive Armors | `1.7.6+1.21.1` ([version](https://modrinth.com/mod/immersive-armors/version/B2YtQYCh)) | 2026-05-12 | release | both | 7,765,659 | GPL-3.0-only | none | `875852a2d6710c1b` | [https://github.com/Luke100000/ImmersiveArmors](https://github.com/Luke100000/ImmersiveArmors) |
| `combat-roll` | Combat Roll | `2.0.6+1.21.1-neoforge` ([version](https://modrinth.com/mod/combat-roll/version/FT7t1n1a)) | 2025-12-17 | release | both | 6,941,078 | GPL-3.0-only | req: Cloth Config API, playerAnimator | `2f75b0865c6f342b` | [https://github.com/ZsoltMolnarrr/CombatRoll](https://github.com/ZsoltMolnarrr/CombatRoll) |
| `bosses-of-mass-destruction-forge` | Bosses of Mass Destruction Forge | `1.3.3` ([version](https://modrinth.com/mod/bosses-of-mass-destruction-forge/version/snhDYBxP)) | 2026-07-17 | release | both | 4,704,561 | LGPL-3.0-only | req: Geckolib, CERBON's API, Cloth Config API | `29a35ed7ce6d0832` | [https://github.com/CERBON-MODS/Bosses-of-Mass-Destruction-FORGE](https://github.com/CERBON-MODS/Bosses-of-Mass-Destruction-FORGE) |
| `epic-fight` | Epic Fight | `21.17.3.1-mc1.21.1-neoforge` ([version](https://modrinth.com/mod/epic-fight/version/8HHhJt6i)) | 2026-05-31 | release | both | 4,025,514 | GPL-3.0-or-later | none | `d39c1d4a2198e7f2` | [https://github.com/Yesssssman/epicfightmod](https://github.com/Yesssssman/epicfightmod) |
| `more-bows-and-arrows` | More Bows and Arrows | `5.0.5` ([version](https://modrinth.com/mod/more-bows-and-arrows/version/i3UZqTTK)) | 2026-08-23 | release | both | 610,754 | LicenseRef-All-Rights-Reserved | req: MonoLib | `e7dcfcafd905d541` | [https://github.com/Cursee-Development/More-Bows-And-Arrows](https://github.com/Cursee-Development/More-Bows-And-Arrows) |
| `the-graveyard-fabric` | The Graveyard (Fabric/Neoforge) | `4.0.1+mc1.21.1-neoforge` ([version](https://modrinth.com/mod/the-graveyard-fabric/version/cA7hmRfp)) | 2026-10-27 | release | both | 5,676,734 | GPL-3.0-only | req: VillagersTradingPlus, Geckolib | `32eb4da37ee7fcfe` | [https://github.com/finallion/The_Graveyard](https://github.com/finallion/The_Graveyard) |

### Food and farming

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `chefs-delight` | Chef's Delight - Farmer's Delight Villagers | `1.0.6-neoforge-1.21.1` ([version](https://modrinth.com/mod/chefs-delight/version/N8hZwT7r)) | 2026-10-03 | release | both | 9,542,369 | MIT | none | `a9052c7343ead876` | not published |
| `autochefs-delight` | Autochef's Delight | `2.0.3+neoforge` ([version](https://modrinth.com/mod/autochefs-delight/version/ENpbCFK1)) | 2026-04-30 | release | both | 4,054,569 | LicenseRef-All-Rights-Reserved | req: Farmer's Delight | `458e857dfb7e1720` | [https://github.com/Snownee/AutochefsDelight](https://github.com/Snownee/AutochefsDelight) |
| `brewin-and-chewin` | Brewin' And Chewin' | `4.5.0+1.21.1-neoforge` ([version](https://modrinth.com/mod/brewin-and-chewin/version/MbcR48Ou)) | 2026-06-24 | release | both | 3,824,332 | LicenseRef-All-Rights-Reserved | none | `2d4d264564d12784` | [https://github.com/Monad-Modding/BrewinAndChewin](https://github.com/Monad-Modding/BrewinAndChewin) |
| `bountiful-fares` | Bountiful Fares | `3.0.13` ([version](https://modrinth.com/mod/bountiful-fares/version/w8uM2PS4)) | 2026-09-18 | release | both | 3,685,915 | LicenseRef-Heccology-License | req: NexusLib | `3ac45025ced7a063` | [https://github.com/Hecco56/Bountiful-Cuisine](https://github.com/Hecco56/Bountiful-Cuisine) |
| `refined-cooking` | Refined Cooking | `6.4.1+neoforge-1.21.1` ([version](https://modrinth.com/mod/refined-cooking/version/dZHwwuLT)) | 2026-07-29 | release | both | 941,963 | MIT | req: Refined Storage, Balm, Cooking for Blockheads; opt: Jade 🔍, Just Enough Items (JEI), The One Probe, Patchouli | `13ec212ce757a173` | [https://github.com/Sebastrn/RefinedCooking](https://github.com/Sebastrn/RefinedCooking) |
| `create-garnished` | Create: Garnished | `2.1.9.2+1.21.1-neoforged` ([version](https://modrinth.com/mod/create-garnished/version/EKUHxs6i)) | 2026-07-28 | release | both | 855,555 | MIT | req: Create | `fe29eb676d6534e0` | [https://github.com/DakotaPride/create-garnished](https://github.com/DakotaPride/create-garnished) |
| `firmalife` | Firmalife | `3.0.16` ([version](https://modrinth.com/mod/firmalife/version/399OE1al)) | 2026-11-01 | release | both | 279,492 | MIT | req: TerraFirmaCraft, Patchouli; opt: Just Enough Items (JEI) | `3cd754deb6f50961` | [https://github.com/eerussianguy/firmalife](https://github.com/eerussianguy/firmalife) |
| `extradelight` | ExtraDelight | `2.7.2` ([version](https://modrinth.com/mod/extradelight/version/QQ4o8Xu6)) | 2026-11-17 | release | both | 259,652 | CC-BY-NC-SA-4.0 | req: Farmer's Delight; opt: Butchercraft | `89a94d5eed30a1c1` | [https://github.com/Lance5057/ExtraDelight](https://github.com/Lance5057/ExtraDelight) |
| `farmers-pizzeria` | Farmer's Pizzeria | `1.3.0` ([version](https://modrinth.com/mod/farmers-pizzeria/version/gBsjDqcT)) | 2026-07-09 | release | both | 52,701 | LicenseRef-All-Rights-Reserved | none | `1d92e3d979bdd91c` | not published |
| `dungeons_delight` | Dungeon's Delight | `1.5.3` ([version](https://modrinth.com/mod/dungeons_delight/version/VivvjN5p)) | 2026-11-14 | release | both | 2,161,791 | LicenseRef-AZURUNE-License | none | `bcdc7867d82afcf3` | [https://github.com/Yirmiri/Dungeons-Delight](https://github.com/Yirmiri/Dungeons-Delight) |
| `etcetera` | Etcetera | `2.3.0-1.21.1-neoforge` ([version](https://modrinth.com/mod/etcetera/version/K5RYytzB)) | 2026-11-05 | release | both | 2,135,927 | LicenseRef-All-Rights-Reserved | req: YetAnotherConfigLib (YACL) | `58b1c3befee0891f` | [https://github.com/N1nn1/etcetera](https://github.com/N1nn1/etcetera) |
| `lets-do-farm-charm` | [Let's Do] Farm & Charm | `1.1.29` ([version](https://modrinth.com/mod/lets-do-farm-charm/version/2eW1JdC8)) | 2026-10-16 | release | both | 8,046,785 | LicenseRef-Custom | req: Architectury API | `b9ac57d7fd005631` | [https://github.com/Let-s-Do-Collection/FarmAndCharm](https://github.com/Let-s-Do-Collection/FarmAndCharm) |
| `lets-do-herbalbrews` | [Let's Do] HerbalBrews | `1.1.4` ([version](https://modrinth.com/mod/lets-do-herbalbrews/version/kGYbyn9P)) | 2026-09-19 | release | both | 9,130,451 | LicenseRef-custom | req: Architectury API | `281bac102511bf77` | [https://github.com/Let-s-Do-Collection/HerbalBrews](https://github.com/Let-s-Do-Collection/HerbalBrews) |
| `lets-do-camping` | [Let's Do] Camping | `2.1.6` ([version](https://modrinth.com/mod/lets-do-camping/version/GdYcZwHn)) | 2026-10-16 | release | both | 2,228,596 | LicenseRef-All-Rights-Reserved | req: Curios API | `f47a9dac957faea4` | [https://github.com/Let-s-Do-Collection/Camping](https://github.com/Let-s-Do-Collection/Camping) |
| `lets-do-bloomingnature` | [Let's Do] BloomingNature | `1.1.12` ([version](https://modrinth.com/mod/lets-do-bloomingnature/version/EKgADGat)) | 2026-10-08 | release | both | 5,057,819 | LicenseRef-Custom | req: Biolith, Architectury API | `769d21901af97fe8` | [https://github.com/Let-s-Do-Collection/BloomingNature](https://github.com/Let-s-Do-Collection/BloomingNature) |

### Performance and server utilities

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `create-threaded-trains` | Create: Threaded Trains | `1.21.1-1.0.0` ([version](https://modrinth.com/mod/create-threaded-trains/version/ry1hvo4l)) | 2025-11-10 | release | server only | 974,872 | GPL-3.0-or-later | req: Create | `93511d32e8c7484f` | [https://github.com/MisterJulsen/Create-Threaded-Trains](https://github.com/MisterJulsen/Create-Threaded-Trains) |
| `leaves-be-gone` | Leaves Be Gone | `v21.1.1-1.21.1-NeoForge` ([version](https://modrinth.com/mod/leaves-be-gone/version/kAbmpvF3)) | 2026-05-04 | release | server only | 13,668,892 | MPL-2.0 | req: Puzzles Lib; opt: Forge Config Screens | `4a9103e5c4e8da84` | [https://github.com/Fuzss/leavesbegone](https://github.com/Fuzss/leavesbegone) |
| `fast-paintings` | Fast Paintings | `1.21-1.3.1` ([version](https://modrinth.com/mod/fast-paintings/version/rmMrheaC)) | 2026-09-25 | release | both | 10,445,664 | LicenseRef-All-Rights-Reserved | req: Moonlight Lib | `530358ac0a45e389` | not published |
| `redirected` | Redirected | `neoforge-1.21.1-1.0.0` ([version](https://modrinth.com/mod/redirected/version/B9DLRbbX)) | 2025-02-02 | release | both | 5,875,723 | LGPL-3.0-only | req: TxniLib | `029439eed72acb85` | [https://github.com/txnimc/Redirected](https://github.com/txnimc/Redirected) |
| `saturn` | Saturn | `mc1.21.1-0.1.5` ([version](https://modrinth.com/mod/saturn/version/V5lIEjKs)) | 2025-01-30 | release | optional both | 5,832,117 | LGPL-3.0-only | none | `e328d85d449bf61a` | not published |
| `fast-item-frames` | Fast Item Frames | `v21.1.6-1.21.1-NeoForge` ([version](https://modrinth.com/mod/fast-item-frames/version/gAkkWcSn)) | 2025-09-04 | release | both | 4,043,958 | MPL-2.0 | req: Puzzles Lib; opt: Forge Config Screens | `3c8a0cf3909ecf63` | [https://github.com/Fuzss/fastitemframes](https://github.com/Fuzss/fastitemframes) |
| `rsls` | Raise Sound Limit Simplified | `1.1.18` ([version](https://modrinth.com/mod/rsls/version/GuMYbmfF)) | 2026-11-19 | release | client only | 3,499,440 | MIT | none | `a654dfefdaca4a23` | [https://github.com/ishland/raise-sound-limit-simplified](https://github.com/ishland/raise-sound-limit-simplified) |
| `obe` | Optimized Block Entities [OBE] | `1.2.13` ([version](https://modrinth.com/mod/obe/version/W0jhVSEw)) | 2026-11-19 | release | client only | 2,371,402 | LGPL-3.0-or-later | none | `6d969eadc52ec100` | [https://github.com/maDU59/OptimisedBlockEntities](https://github.com/maDU59/OptimisedBlockEntities) |
| `achievements-optimizer` | Achievements Optimizer | `2.1.0` ([version](https://modrinth.com/mod/achievements-optimizer/version/qHMtEGz4)) | 2025-08-17 | release | optional client | 1,262,459 | MIT | none | `534b4ded28497933` | not published |
| `superresolution` | Super Resolution | `1.21-0.9.2-alpha.2+gl-neo` ([version](https://modrinth.com/mod/superresolution/version/5duqM9dF)) | 2026-10-03 | **ALPHA** | client only | 970,185 | GPL-3.0-or-later | none | `cdbb0398f738298b` | [https://github.com/IReallyWantToSleep/superresolution](https://github.com/IReallyWantToSleep/superresolution) |
| `graphene` | Graphene | `2.1.1` ([version](https://modrinth.com/mod/graphene/version/tJWeR9F1)) | 2025-10-28 | release | optional both | 708,019 | MIT | req: Cloth Config API, Forge Config API Port | `b95d94e861ed7947` | [https://github.com/CarbonMC-CN/Graphene](https://github.com/CarbonMC-CN/Graphene) |
| `smart-particles` | Smart Particles | `21.8.10` ([version](https://modrinth.com/mod/smart-particles/version/bsUPkcRL)) | 2026-01-16 | release | client only | 485,518 | MIT | none | `d291d94be533abe6` | [https://github.com/chedidandrew/Smart_Particles](https://github.com/chedidandrew/Smart_Particles) |
| `zerocore` | ZeroCore | `1.21.1-2.4.9` ([version](https://modrinth.com/mod/zerocore/version/6AlNHOWo)) | 2024-09-18 | release | both | 391,287 | LicenseRef-All-Rights-Reserved | none | `955cbf2729f03e53` | [https://github.com/ZeroNoRyouki/ZeroCore2](https://github.com/ZeroNoRyouki/ZeroCore2) |
| `sound-culling` | Sound Culling | `2.1.0` ([version](https://modrinth.com/mod/sound-culling/version/slFd6BMg)) | 2026-10-11 | release | client only | 308,471 | MIT | none | `981f21dc574e1230` | [https://github.com/Cukkoo12/SoundCulling](https://github.com/Cukkoo12/SoundCulling) |
| `mods-optimizer` | Mods Optimizer | `4.3.0` ([version](https://modrinth.com/mod/mods-optimizer/version/YsuxMxVa)) | 2025-12-13 | release | both | 220,690 | MIT | none | `afcac014cf7f24b3` | [https://github.com/MarkusBordihn/BOs-Mods-Optimizer](https://github.com/MarkusBordihn/BOs-Mods-Optimizer) |
| `cull-particles-multiloader` | Cull Particles MultiLoader | `1.0.0` ([version](https://modrinth.com/mod/cull-particles-multiloader/version/4ilDItnE)) | 2024-10-10 | release | client only | 217,977 | CC0-1.0 | none | `10a48aa01a009c68` | [https://github.com/Commander07/CullParticles](https://github.com/Commander07/CullParticles) |
| `random-optimization` | Random Optimization | `1.7.7` ([version](https://modrinth.com/mod/random-optimization/version/5n7HtT4g)) | 2026-11-12 | release | optional both | 194,948 | LGPL-3.0-only | none | `869f0088ad9007ff` | [https://github.com/colinxu2020/Random-Optimization/](https://github.com/colinxu2020/Random-Optimization/) |
| `put-a-plug-in-it` | Put A Plug In it! (PAPI) | `neoforge-1.21.1-1.3.0` ([version](https://modrinth.com/mod/put-a-plug-in-it/version/Fuex2ZXs)) | 2026-10-07 | release | optional server | 156,864 | MIT | none | `c7a5ef9b7485cf62` | [https://github.com/dipilo/Put-A-Plug-In-it-](https://github.com/dipilo/Put-A-Plug-In-it-) |
| `no-see-no-tick` | No See, No Tick | `2.0.0` ([version](https://modrinth.com/mod/no-see-no-tick/version/jfiXrYaK)) | 2024-08-22 | release | server only | 93,196 | MIT | none | `a180f7b7dceedbbe` | not published |
| `flowing-fluids` | Flowing Fluids | `1.0.8-neoforge-1.21` ([version](https://modrinth.com/mod/flowing-fluids/version/eacsLDPg)) | 2026-11-06 | release | optional client | 242,326 | LGPL-3.0-only | none | `0f52b6e0e6e04c9b` | [https://github.com/Traben-0/flowing_fluids](https://github.com/Traben-0/flowing_fluids) |
| `ftb-quests-optimizer` | FTB Quests Optimizer | `3.2.0-1.21.1` ([version](https://modrinth.com/mod/ftb-quests-optimizer/version/T0bGa7Hg)) | 2026-02-08 | release | optional client | 343,238 | MIT | none | `06f26506641451d7` | [https://github.com/bigenergy/ftb-quests-optimizer](https://github.com/bigenergy/ftb-quests-optimizer) |
| `adaptive-performance-tweaks` | Adaptive Performance Tweaks | `12.10.0` ([version](https://modrinth.com/mod/adaptive-performance-tweaks/version/j305BcJG)) | 2026-10-07 | release | server only | 107,741 | MIT | none | `4af03da80043aae6` | [https://github.com/MarkusBordihn/BOs-Adaptive-Performance-Tweaks](https://github.com/MarkusBordihn/BOs-Adaptive-Performance-Tweaks) |
| `tabtps` | TabTPS | `1.3.25` ([version](https://modrinth.com/mod/tabtps/version/JkFbz8lE)) | 2024-09-10 | release | server only | 351,737 | MIT | none | `fa38198aedea225e` | [https://github.com/jpenilla/TabTPS](https://github.com/jpenilla/TabTPS) |
| `chunkyborder` | Chunky Border | `1.2.18` ([version](https://modrinth.com/mod/chunkyborder/version/Pj0tqKnE)) | 2024-06-17 | release | optional both | 398,139 | GPL-3.0-only | none | `796fa11d0f481b0a` | [https://github.com/pop4959/ChunkyBorder](https://github.com/pop4959/ChunkyBorder) |
| `simple-backups` | Simple Backups | `1.21-4.0.30` ([version](https://modrinth.com/mod/simple-backups/version/tHyCDNNH)) | 2026-04-22 | **BETA** | optional both | 1,068,896 | Apache-2.0 | opt: Cherished Worlds | `a1a9953182cc6fd9` | [https://github.com/ChaoticTrials/SimpleBackups](https://github.com/ChaoticTrials/SimpleBackups) |

### Decoration, building, atmosphere

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `chipped` | Chipped | `4.0.2` ([version](https://modrinth.com/mod/chipped/version/eqVowbGc)) | 2024-10-15 | release | both | 24,170,859 | LicenseRef-All-Rights-Reserved | req: Athena, Resourceful Lib | `f3083b01267e7c67` | [https://github.com/terrarium-earth/Chipped](https://github.com/terrarium-earth/Chipped) |
| `macaws-windows` | Macaw's Windows | `2.4.2` ([version](https://modrinth.com/mod/macaws-windows/version/rQUE4LCz)) | 2025-12-10 | release | both | 11,841,835 | LicenseRef-All-Rights-Reserved | none | `7628aa390a689a21` | not published |
| `macaws-fences-and-walls` | Macaw's Fences and Walls | `1.2.1` ([version](https://modrinth.com/mod/macaws-fences-and-walls/version/jVdb0r4W)) | 2025-12-08 | release | both | 11,630,688 | MIT | none | `9bf496a8db8c6074` | [https://github.com/sketchmacaw/Fences](https://github.com/sketchmacaw/Fences) |
| `macaws-bridges` | Macaw's Bridges | `3.1.2` ([version](https://modrinth.com/mod/macaws-bridges/version/aQ7rY7ng)) | 2026-02-15 | release | both | 9,889,116 | LicenseRef-All-Rights-Reserved | none | `e98e476324229564` | [https://github.com/sketchmacaw/Bridges](https://github.com/sketchmacaw/Bridges) |
| `macaws-roofs` | Macaw's Roofs | `2.3.2` ([version](https://modrinth.com/mod/macaws-roofs/version/jiXRXiSt)) | 2025-05-04 | release | both | 8,363,880 | LicenseRef-All-Rights-Reserved | none | `c0e82a3d0a3ab2f2` | not published |
| `littletiles` | LittleTiles | `1.6.0-pre240` ([version](https://modrinth.com/mod/littletiles/version/ezWWNhHQ)) | 2026-11-20 | **BETA** | both | 237,672 | LGPL-3.0-only | req: CreativeCore | `264c2eadcec31dfb` | [https://github.com/CreativeMD/LittleTiles](https://github.com/CreativeMD/LittleTiles) |
| `bbrb` | Better Biome Reblend | `1.5.2` ([version](https://modrinth.com/mod/bbrb/version/HZlLCOct)) | 2025-04-05 | release | client only | 3,149,978 | LGPL-3.0-only | req: Fabric API; opt: Sodium | `dbd8caa967f2537a` | [https://github.com/UntitledModGroup/better-biome-blend-reblend](https://github.com/UntitledModGroup/better-biome-blend-reblend) |
| `better-biome-blend` | Better Biome Blend | `1.21.1-1.4.1-neoforge` ([version](https://modrinth.com/mod/better-biome-blend/version/qmc1SklW)) | 2026-07-08 | release | client only | 2,098,151 | Unlicense | none | `54e3a0d71fcc7daa` | [https://github.com/FionaTheMortal/better-biome-blend](https://github.com/FionaTheMortal/better-biome-blend) |

### Social / voice

| candidate | title | artifact | released | type | side | downloads | license | dependencies | sha512 (16) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| `simple-voice-chat` | Simple Voice Chat | `neoforge-1.21.1-2.6.27` ([version](https://modrinth.com/mod/simple-voice-chat/version/iR08ksVF)) | 2026-10-28 | **BETA** | optional both | 77,629,858 | LicenseRef-All-Rights-Reserved | opt: Cloth Config API, Simple Voice Chat | `35a9411d71de8607` | [https://github.com/henkelmax/simple-voice-chat](https://github.com/henkelmax/simple-voice-chat) |
| `emotecraft` | Emotecraft | `2.4.12+1.21.1-forge` ([version](https://modrinth.com/mod/emotecraft/version/fu6N0NgM)) | 2025-08-29 | release | optional server | 8,093,883 | GPL-3.0-or-later | none | `b9e59249f1fd2ad3` | [https://github.com/KosmX/emotes](https://github.com/KosmX/emotes) |
| `online-emotes` | Online Emotes | `3.3.1+mc1.21.1-forge` ([version](https://modrinth.com/mod/online-emotes/version/bMa9R0SG)) | 2025-03-09 | release | client only | 428,986 | OSL-3.0 | req: Emotecraft | `b33ea89ad3476bb8` | [https://github.com/dima-dencep/online-emotes](https://github.com/dima-dencep/online-emotes) |

## 5. Ranked shortlist

Ranking is intake triage, not a promotion recommendation. It weights (a) how directly the
candidate fills a gap the existing W4/W11 material actually records, (b) how clean its 1.21.1
NeoForge artifact is — release build, resolvable dependencies, published source and hash, and
(c) recency. Download counts only break ties; they never carry a row on their own.

### 5a. Top 10 — audit these first

**1. `create-aeronautics-encased-fluid-pipes` — Create Aeronautics: Encased Fluid Pipes**

- Artifact: `1.0.8`, release, published 2026-11-18T15:54:40.274181Z, Minecraft 1.21.1 / NeoForge, side: both.
- Version record: https://modrinth.com/mod/create-aeronautics-encased-fluid-pipes/version/sTW1HNzB
- Primary file: `aeroencasedpipe-1.0.8.jar`, sha512 `e0bdb9468991d6fd…`, Modrinth project `DdAlVT8M`, status `approved`.
- Declared dependencies: req: Create, Create Aeronautics.
- License: MIT. Source: https://github.com/EvanTrow/Create-Aeronautics-Encased-Fluid-Pipes. Downloads at capture: 636,954.
- Why first: Fills the gap that shows up every time the pack builds a moving machine: fluid pipes that survive being on a Sable sub-level. Requires exactly Create + Create Aeronautics (both pinned), MIT, own source repo, three days old at capture.

**2. `carryon-aeronautics-compat` — Carry On + Create Aeronautics Compat**

- Artifact: `1.1.1`, release, published 2026-05-17T16:07:32.719459Z, Minecraft 1.21.1 / NeoForge, side: server only.
- Version record: https://modrinth.com/mod/carryon-aeronautics-compat/version/z7xbAdje
- Primary file: `CarryOnAeroCompat-1.21.1-1.1.1.jar`, sha512 `93684af538863a27…`, Modrinth project `MpnDZ1Lx`, status `approved`.
- Declared dependencies: req: Carry On; opt: Create Aeronautics.
- License: MIT. Source: https://git.gay/copygirl/carryon-aeronautics-compat. Downloads at capture: 734,812.
- Why first: Carry On is a pack-wide interaction habit; without this, picking up a block on a moving sub-level misbehaves. Server-required/client-unsupported — the reverse of the usual client-side compat, so it needs a dedicated-server check first.

**3. `big-contraptions` — Create: Big Contraptions**

- Artifact: `1.0`, release, published 2025-10-06T14:47:22.640837Z, Minecraft 1.21.1 / NeoForge, side: client only.
- Version record: https://modrinth.com/mod/big-contraptions/version/F92BjGXG
- Primary file: `bigcontraptions-neoforge-1.0.jar`, sha512 `70830507e68f9c12…`, Modrinth project `jv0UKGOX`, status `approved`.
- Declared dependencies: none required.
- License: MIT. Source: https://github.com/muriplz/createbigcontraptionsmultiloader. Downloads at capture: 997,534.
- Why first: Directly extends Create contraption size limits, the ceiling that bites on large airships. But the version is explicitly client-required/server-unsupported, so it is only viable if the pack accepts a client-side-only mod — that is the first audit question.

**4. `sablecompat` — Sable: Physics Compat**

- Artifact: `1.3.0`, release, published 2026-04-24T02:28:38.818854Z, Minecraft 1.21.1 / NeoForge, side: server only.
- Version record: https://modrinth.com/mod/sablecompat/version/Ucq7afTi
- Primary file: `sablephysicscompat-1.3.0.jar`, sha512 `8da8791d255aeae2…`, Modrinth project `sZbcIrJb`, status `approved`.
- Declared dependencies: none required.
- License: LicenseRef-All-Rights-Reserved. Source: **no published repository**. Downloads at capture: 809,438.
- Why first: Physics tagging for modded blocks so third-party blocks behave under Sable. All-Rights-Reserved with no published source: the single most load-bearing unknown in the Sable set, needing a licence conversation before anything else.

**5. `create-new-age` — Create: New Age**

- Artifact: `1.2.0+mc1.21.1`, release, published 2026-06-08T07:57:10.810928Z, Minecraft 1.21.1 / NeoForge, side: both.
- Version record: https://modrinth.com/mod/create-new-age/version/IwtuwMZy
- Primary file: `create-new-age-1.2.0+neoforge-mc1.21.1.jar`, sha512 `5075c6482b800af7…`, Modrinth project `FTeXqI9v`, status `approved`.
- Declared dependencies: req: Create.
- License: BSD-3-Clause. Source: https://gitlab.com/antarcticgardens/create-new-age. Downloads at capture: 5,821,795.
- Why first: Adds the power tier TFMG does not: multi-block nuclear reactors feeding Create boilers, solar panels and heat transport. Additive to the pinned set rather than duplicative — but it changes how much power infrastructure a player must build, so weigh it deliberately.

**6. `the-ponderer` — Ponderer - 思索者**

- Artifact: `1.12.0`, release, published 2026-11-18T09:09:13.295654Z, Minecraft 1.21.1 / NeoForge, side: optional (both).
- Version record: https://modrinth.com/mod/the-ponderer/version/8UWz9exc
- Primary file: `ponderer-1.21.1-neoforge-1.12.0.jar`, sha512 `e392ded78ac82c63…`, Modrinth project `voXQB5Hr`, status `approved`.
- Declared dependencies: req: Ponderer - 思索者; opt: Just Enough Items (JEI).
- License: MIT. Source: https://github.com/Nobodiiiii/Ponderer. Downloads at capture: 1,870,946.
- Why first: In-game authoring for Ponder scenes, the pack's own documentation medium. Makes existing Create content easier to teach and adds no mechanics that skip work. MIT, own repo, released four days before capture.

**7. `create-let-the-adventure-begin` — Create: Let The Adventure Begin**

- Artifact: `4.1.1`, release, published 2026-11-09T16:34:17.998370Z, Minecraft 1.21.1 / NeoForge, side: client optional, server required.
- Version record: https://modrinth.com/mod/create-let-the-adventure-begin/version/BQPhIZA4
- Primary file: `create_ltab-4.1.1.jar`, sha512 `4cdf61c004010585…`, Modrinth project `fUa6OtBG`, status `approved`.
- Declared dependencies: none required.
- License: GPL-3.0-only. Source: https://github.com/not-jun0/Create-Let-The-Adventure-Begin. Downloads at capture: 1,406,227.
- Why first: Create-themed structures for the exploration gap, server-required so it works on the dedicated server. GPL-3.0, 58 versions, no hard dependencies. Content that has to be found and dismantled, not a shortcut.

**8. `create-framed` — Create: Framed**

- Artifact: `1.8.2+1.21.1`, release, published 2026-07-08T16:18:16.984722Z, Minecraft 1.21.1 / NeoForge, side: both.
- Version record: https://modrinth.com/mod/create-framed/version/yioQUGiO
- Primary file: `createframed-1.21.1-1.8.2.jar`, sha512 `38a3ad408a563543…`, Modrinth project `15fFZ3f4`, status `approved`.
- Declared dependencies: req: Create; opt: Dye Depot.
- License: MIT. Source: https://github.com/DakotaPride/create-framed. Downloads at capture: 2,915,452.
- Why first: Purely decorative Create glass variants at 2.9M downloads with a clean MIT licence and no capability overlap. Included to keep the shortlist honest about the decoration gap rather than padding it with convenience tools.

**9. `azimuth-api` — Azimuth API**

- Artifact: `1.4.10`, release, published 2026-10-04T13:34:02.663192Z, Minecraft 1.21.1 / NeoForge, side: both.
- Version record: https://modrinth.com/mod/azimuth-api/version/dxtZVosY
- Primary file: `azimuth-1.4.10.jar`, sha512 `29d2ee1b146d9104…`, Modrinth project `RpH8tmT1`, status `approved`.
- Declared dependencies: req: Create.
- License: MIT. Source: **no published repository**. Downloads at capture: 519,724.
- Why first: A Create API/foundation addon, which matters only because several Create addons found this pass list it as a required dependency — auditing it first tells us whether that family is even installable. Requires Create alone.

**10. `createschematicchecker` — Create: SchematicChecker**

- Artifact: `1.21.1-2.27.47-6.0-neoforge`, release, published 2026-09-27T09:29:07.720822Z, Minecraft 1.21.1 / NeoForge, side: optional (both).
- Version record: https://modrinth.com/mod/createschematicchecker/version/RFQJoh8W
- Primary file: `createschematicchecker-2.27.47-6.0-neoforge-1.21.1.jar`, sha512 `0157a5289f0815e3…`, Modrinth project `ULzrAD1U`, status `approved`.
- Declared dependencies: req: Create; opt: Just Enough Items (JEI), Observable.
- License: GPL-3.0-only. Source: https://github.com/duckgun13476/Create-SchematicChecker. Downloads at capture: 427,565.
- Why first: Schematic validation for Create builds — it checks a contraption before the player commits, which is the counterweight to the withdrawn structure-printing mods rather than another one. GPL-3.0, own repo, requires Create.

Overall rank of each of the ten in the full ordering: create-aeronautics-encased-fluid-pipes #1, carryon-aeronautics-compat #2, big-contraptions #3, sablecompat #4, create-new-age #5, the-ponderer #6, create-let-the-adventure-begin #7, create-framed #8, azimuth-api #9, createschematicchecker #10.

### 5b. Ranks 11–100 (capability order)

| # | candidate | gap | type | downloads | one-line evidence |
|---|---|---|---|---|---|
| 11 | `create-ca` | Create addon | release | 1,002,973 | `2.3` 2026-06-12, LGPL-3.0-or-later, req Create |
| 12 | `create_oxidized` | Create addon (materials) | release | 2,435,822 | `0.1.3` 2025-03-10, MIT, req Create |
| 13 | `ponder-kjs` | Create authoring | release | 1,585,929 | `1.21.1-2.4.0+neoforge` 2026-01-09, MIT, req KubeJS |
| 14 | `create-threaded-trains` | performance (Create) | release | 974,872 | `1.21.1-1.0.0` 2025-11-10, GPL-3.0-or-later, req Create |
| 15 | `sable_beyond` | Sable / physics | **ALPHA** | 611,626 | `neoforge1.21.1+v0.5.0` 2026-07-03, MIT, req Sable |
| 16 | `create-copper-zinc` | Create addon (materials) | release | 1,433,064 | `2.0.0` 2026-01-13, LicenseRef-All-Rights-Reserved, req Create |
| 17 | `create-fast-schematic-cannon` | Create addon | **BETA** | 741,713 | `1.21.1-2.6.1-neoforge` 2026-09-02, MIT, req Create |
| 18 | `create-wizardry` | magic / Create | **BETA** | 473,237 | `1.21.1-0.5.1-pre1` 2026-06-28, LicenseRef-All-Rights-Reserved, no req deps |
| 19 | `spell-engine` | magic | release | 6,458,184 | `1.10.9+1.21.1-neoforge` 2026-09-29, GPL-3.0-only, req playerAnimator, Curios API, Cloth Config API, Spell Power Attributes |
| 20 | `create-train-parts` | railways | release | 581,441 | `0.6.0` 2026-11-13, MIT, req Create |
| 21 | `blocks-bogies` | railways | release | 1,104,594 | `1.0.8-1.21.1` 2026-08-24, LGPL-3.0-only, req Create |
| 22 | `spell-power` | magic | release | 6,172,567 | `1.6.0+1.21.1-neoforge` 2026-08-12, LGPL-3.0-only, no req deps |
| 23 | `easy-magic` | magic | release | 14,655,645 | `v21.1.4-1.21.1-NeoForge` 2025-10-26, MPL-2.0, req Puzzles Lib |
| 24 | `modonomicon` | documentation / magic | release | 1,523,507 | `1.21.1-1.123.1` 2026-11-16, MIT AND CC-BY-4.0, no req deps |
| 25 | `create-big-pharma` | Create addon | **BETA** | 2,011 | `0.3.1-b` 2026-07-25, Apache-2.0, req Create |
| 26 | `magiclib` | magic (API) | release | 900,617 | `v0.8.882-mc1.21.1-neoforge` 2026-09-27, LGPL-3.0-only, no req deps |
| 27 | `create-train-perspective` | railways | release | 374,153 | `1.1.1+neoforge-1.21.1` 2026-06-07, MIT, req Create |
| 28 | `create-trainutilities` | railways | release | 349,692 | `3.1.0` 2026-08-16, AGPL-3.0-only, req Architectury API, DragonLib, Create |
| 29 | `track-api` | railways (API) | release | 171,935 | `1.21.1-neoforge-1.3` 2026-06-14, MIT, no req deps |
| 30 | `apprentices-codex` | magic | release | 243,840 | `1.0.1` 2026-11-01, MIT, req Iron's Spells 'n Spellbooks |
| 31 | `theurgy` | magic | release | 231,645 | `1.21.1-neoforge-1.80.0` 2026-11-16, MIT, req Modonomicon, Geckolib |
| 32 | `create-rail-grinding` | railways | release | 112,940 | `1.2.2+mc1.21.1` 2026-07-30, MIT, no req deps |
| 33 | `aces-spell-utils` | magic | release | 195,967 | `1.2.7.5-1.21.1` 2026-10-23, MIT, req Iron's Spells 'n Spellbooks |
| 34 | `thaumon` | magic (decoration) | release | 1,478,356 | `2.3.0+1.21` 2024-07-01, MIT, no req deps |
| 35 | `forcemaster-rpg-class` | magic / RPG | release | 750,411 | `3.2.0+1.21.1-neoforge` 2026-10-11, LicenseRef-All-Rights-Reserved, req Spell Engine, More RPG Library, Armor Model API |
| 36 | `elemental-wizards-rpg` | magic / RPG | release | 655,866 | `3.2.2+1.21.1-neoforge` 2026-10-25, LicenseRef-All-Rights-Reserved, req Spell Engine, More RPG Library, Wizards (RPG Series) |
| 37 | `the-magic-mirror` | magic | release | 94,529 | `1.21.1-1.0.1.2703` 2026-10-04, GPL-3.0-only, no req deps |
| 38 | `dark-doppelganger` | magic | release | 459,399 | `4.6.0-1.21.1` 2026-11-18, LicenseRef-All-Rights-Reserved, req Iron's Spells 'n Spellbooks |
| 39 | `xaero-train-map` | railways / mapping | release | 93,503 | `1.0.0` 2025-06-27, MIT, req Create, Xaero's World Map |
| 40 | `create-contraption-terminals` | logistics / storage | release | 2,764,661 | `1.21.1-1.4.0` 2026-08-12, MIT, req Tom's Simple Storage Mod, Create |
| 41 | `railways-untold` | railways | release | 35,023 | `1.2.2` 2026-08-28, LicenseRef-All-Rights-Reserved, no req deps |
| 42 | `irons-spells-n-spellbooks-restricitons` | magic | release | 135,730 | `1.21.1-5.2.0` 2026-07-17, LicenseRef-All-Rights-Reserved, req Iron's Spells 'n Spellbooks |
| 43 | `irons-spellbooks-arcane-essence-blocks` | magic | release | 400,564 | `1.0.1` 2025-01-20, LicenseRef-All-Rights-Reserved, req Iron's Spells 'n Spellbooks |
| 44 | `create-train-track-updated` | railways | release | 4,387 | `1.4` 2026-08-26, MIT, no req deps |
| 45 | `iss-food-spelling` | magic / food | release | 32,947 | `1.0.1` 2026-01-25, MIT, req Iron's Spells 'n Spellbooks |
| 46 | `spells-gone-wrong` | magic | release | 42,982 | `1.21.1-2.0.1` 2026-07-04, LicenseRef-All-Rights-Reserved, req Iron's Spells 'n Spellbooks, JinxedLib |
| 47 | `create-immersive-signals` | railways | **BETA** | 9,385 | `1.9.35-beta` 2026-10-24, LGPL-3.0-only, no req deps |
| 48 | `more-craftings-of-runes` | magic | release | 59,380 | `0.0.2-1.21.1` 2026-01-30, LicenseRef-All-Rights-Reserved, req Runes |
| 49 | `elemental-metals-magical-metallurgy-series` | magic | release | 59,555 | `0.0.4-1.21.1` 2026-01-30, LicenseRef-All-Rights-Reserved, no req deps |
| 50 | `spellbooks-of-twilight-irons-spells-x-the-twilight-forest-add` | magic | release | 1,264 | `0.1` 2026-09-09, MIT, req Iron's Spells 'n Spellbooks, Ace's Spell Utils |
| 51 | `more-runes-more-magic-series` | magic | release | 49,072 | `0.0.2-1.21.1` 2026-01-30, LicenseRef-All-Rights-Reserved, req Runes |
| 52 | `more-wizards-more-magic-series` | magic | release | 47,284 | `0.1.8-1.21.1` 2026-01-30, LicenseRef-All-Rights-Reserved, req Elemental Metals [Magical Metallurgy Series], More Craftings of Runes  [More Magic Series], Spell Power Attributes, AzureLib Armor, Spell Engine, Dragonsteel & Star Alloy [Magical Metallurgy Series], Runes |
| 53 | `the-ancient-trinkets-index` | magic | release | 42,334 | `1.0.0-1.21.1` 2026-01-30, LicenseRef-All-Rights-Reserved, req Ranged Weapon API, Spell Power Attributes, OR-Lib |
| 54 | `ironsable-x-winds-spellbooks` | magic / compat | release | 1,948 | `1.0.0` 2026-08-07, LicenseRef-duble, req IronSable, Iron's Spells 'n Spellbooks, Create Aeronautics |
| 55 | `moretraffic` | railways | **BETA** | 2,473 | `0.2.7-beta` 2026-09-12, GPL-2.0-only, no req deps |
| 56 | `easy-arcane-an-irons-spells-spellbooks-addon` | magic | release | 1,540 | `1.0.0` 2026-08-24, MIT, req Iron's Spells 'n Spellbooks |
| 57 | `irons-spells-n-spellbooks-unstable-magic` | magic | release | 2,202 | `0.6.0` 2026-07-02, LicenseRef-All-Rights-Reserved, req Iron's Spells 'n Spellbooks |
| 58 | `valiant-irons-spells-n-spellbooks-addon` | magic | release | 1,254 | `0.0.1` 2026-04-21, LicenseRef-All-Rights-Reserved, req Iron's Spells 'n Spellbooks |
| 59 | `the-graveyard-fabric` | combat / worldgen | release | 5,676,734 | `4.0.1+mc1.21.1-neoforge` 2026-10-27, GPL-3.0-only, req VillagersTradingPlus, Geckolib |
| 60 | `structurify` | worldgen control | release | 3,421,915 | `neoforge-2.0.43+mc1.21.1` 2026-10-12, LicenseRef-CC-BY-NC-ND-4.0, req YetAnotherConfigLib (YACL) |
| 61 | `mythic-upgrades` | worldgen / progression | release | 2,644,802 | `5.1.1` 2026-09-28, MIT, req Cloth Config API |
| 62 | `spelunkery` | worldgen | release | 2,480,204 | `1.21.1-0.4.5` 2026-11-15, LGPL-3.0-only, req Moonlight Lib |
| 63 | `amplified-nether` | worldgen | release | 2,437,376 | `1.2.16` 2026-07-13, LicenseRef-Stardust-Labs-License, no req deps |
| 64 | `nullscape` | worldgen | release | 5,988,603 | `1.2.14` 2025-10-07, LicenseRef-Stardust-Labs-License, no req deps |
| 65 | `noisiumed` | worldgen perf | release | 181,661 | `3.0.6` 2026-07-21, GPL-3.0-only, no req deps |
| 66 | `toms-storage` | storage | release | 21,408,651 | `1.21-2.4.2` 2026-08-30, MIT, no req deps |
| 67 | `clientsort` | storage / inventory | release | 6,592,875 | `3.89.2+1.21.1` 2026-09-26, Apache-2.0, req Cloth Config API |
| 68 | `storage-delight` | food / storage | release | 2,179,761 | `26.09.17-1.21-neoforge` 2026-09-18, MIT, no req deps |
| 69 | `crate-delight` | food / storage | release | 4,005,893 | `26.07.01-1.21-neoforge` 2026-07-01, MIT, no req deps |
| 70 | `create-compatible-storage` | storage | release | 1,188,730 | `2.14.0-mc1.21.1-neoforge` 2026-10-18, GPL-3.0-or-later, req Create |
| 71 | `create-storage-neo-forge` | storage | release | 943,102 | `1.3.9` 2026-11-19, GPL-3.0-or-later, no req deps |
| 72 | `journeymap` | mapping | release | 15,632,827 | `1.21.1-6.0.9+neoforge` 2026-09-19, LicenseRef-All-Rights-Reserved, no req deps |
| 73 | `storagedrawers` | storage | release | 4,384,400 | `1.21.1-13.11.4` 2025-09-14, MIT, no req deps |
| 74 | `beyond_storage_addon` | storage | release | 1,437,371 | `1.4.0-1.21.1-neoforge` 2026-07-26, MIT, req Beyond Dimensions |
| 75 | `inventory-interactions` | storage / QoL | release | 336,616 | `2.3.0+1.21.1+neoforge` 2026-11-20, CC-BY-ND-4.0, req Inventory Particles, MossyLib |
| 76 | `universal-grid` | storage | release | 295,193 | `1.21.1-0.3.3` 2026-11-12, MIT, req Refined Storage - Quartz Arsenal, Refined Storage |
| 77 | `extrastorage` | storage | release | 225,939 | `5.1.0` 2026-10-17, AGPL-3.0-only, req Refined Storage, EdivadLib |
| 78 | `the-roads-more-travelled` | worldgen | **BETA** | 247,496 | `0.5.1-1.21.1-neoforge` 2026-05-31, CC-BY-NC-4.0, no req deps |
| 79 | `map-atlases-forge` | mapping | release | 1,005,173 | `1.21-7.0.1` 2026-09-26, GPL-3.0-only, req Moonlight Lib |
| 80 | `sophisticated-sorter` | storage | release | 168,793 | `1.1.1` 2026-09-14, GPL-3.0-only, no req deps |
| 81 | `sophisticated-jei-index` | storage / recipe viewer | release | 167,304 | `1.2.4` 2026-10-08, MIT, no req deps |
| 82 | `labels` | storage / decoration | release | 1,692,263 | `1.21-2.1.1` 2026-07-24, LicenseRef-All-Rights-Reserved, req Moonlight Lib |
| 83 | `sort-it-out` | storage | release | 262,419 | `1.5.0+1.21.1` 2026-07-22, MIT, req JamLib |
| 84 | `ender-storage` | storage | release | 707,913 | `2.13.0.191` 2025-02-05, MIT, req CodeChicken Lib |
| 85 | `sophisticated-inventory-interactions` | storage / QoL | release | 267,654 | `1.21.1-0.1.16.239` 2026-11-16, LicenseRef-All-Rights-Reserved, req Sophisticated Core |
| 86 | `stacked-blocks` | storage | release | 323,694 | `25.02.13-1.21-neoforge` 2025-02-13, MIT, no req deps |
| 87 | `nemos-inventory-sorting` | storage / inventory | release | 1,558,330 | `1.21.1-1.8.2.1` 2025-05-02, LicenseRef-All-Rights-Reserved, no req deps |
| 88 | `simple-storage-network` | storage | release | 471,584 | `1.21.1-1.13.2` 2026-08-23, LicenseRef-All-Rights-Reserved, no req deps |
| 89 | `storage-drawers-create-compat` | storage | release | 262,453 | `1.0.1+mod` 2025-05-28, MIT, req Create, Storage Drawers |
| 90 | `displaycase` | storage / decoration | release | 1,320,179 | `1.2` 2025-03-28, LicenseRef-All-Rights-Reserved, no req deps |
| 91 | `enderchests` | storage | release | 951,690 | `1.21.1-1.0` 2025-08-22, LicenseRef-All-Rights-Reserved, req ShetiPhianCore |
| 92 | `create-compressed` | storage | release | 846,233 | `2.2.0` 2025-03-01, LicenseRef-All-Rights-Reserved, req Create |
| 93 | `rsls` | performance | release | 3,499,440 | `1.1.18` 2026-11-19, MIT, no req deps |
| 94 | `obe` | performance | release | 2,371,402 | `1.2.13` 2026-11-19, LGPL-3.0-or-later, no req deps |
| 95 | `fast-paintings` | performance | release | 10,445,664 | `1.21-1.3.1` 2026-09-25, LicenseRef-All-Rights-Reserved, req Moonlight Lib |
| 96 | `leaves-be-gone` | performance | release | 13,668,892 | `v21.1.1-1.21.1-NeoForge` 2026-05-04, MPL-2.0, req Puzzles Lib |
| 97 | `redirected` | performance | release | 5,875,723 | `neoforge-1.21.1-1.0.0` 2025-02-02, LGPL-3.0-only, req TxniLib |
| 98 | `saturn` | performance | release | 5,832,117 | `mc1.21.1-0.1.5` 2025-01-30, LGPL-3.0-only, no req deps |
| 99 | `adaptive-performance-tweaks` | server performance | release | 107,741 | `12.10.0` 2026-10-07, MIT, no req deps |
| 100 | `create-xaeros-map` | mapping | release | 17,412 | `1.4.2` 2026-10-25, MIT, req Xaero's World Map |

## 6. Rejected at intake

Nothing here says a mod is bad or unavailable — only that it does not belong on this candidate
list yet. Alias duplicates and pinned-set withdrawals are listed separately in §7.

| candidate | why it was not appended |
|---|---|
| `alchemy-expanded` | rejected at intake: Minestuck addon; Minestuck is not in the pack and the project source branch is 1.20.4 — off pack direction |
| `antique-trains` | rejected at intake: hard-requires Antique Atlas 4, which has no 1.21.1 NeoForge artifact (verified on Modrinth), so the dependency cannot resolve |
| `async` | rejected at intake: alpha build that declares Open Parties and Claims and Moonrise incompatible; server-stability risk with no vetted release |
| `autotools` | rejected at intake: Modrinth lists zero version files for this project (version_count 0, no 1.21.1 NeoForge artifact to cite) |
| `chloride` | rejected at intake: Sodium-derived renderer; overlaps the pinned Sodium/Iris stack without a distinct capability |
| `create-molten-vents-plus` | rejected at intake: requires Create: Molten Vents base mod, which is absent from the pack and unverified for 1.21.1 NeoForge; 173 downloads |
| `embeddium` | rejected at intake: drop-in Sodium replacement; duplicating the pinned Sodium renderer stack buys nothing and risks double-install |
| `exclusive-weapons-armor-and-tools` | rejected at intake: hard-requires SuperOreBlock (untracked) and adds power-creep tier gear; no gap of that shape |
| `eyelib` | rejected at intake: rendering library with no identified dependent mod in this pack (no consumer found at intake) |
| `modern-train-parts` | dedupe: same artifact as the tracked CurseForge candidate create-modern-train-parts (CurseForge page "Create: Modern Train Parts", author dugske, lists moderntrainparts-0.2.5-neoforge-mc1.21.1-cr6.0.10.jar) |
| `railspeed` | rejected at intake: published jar is a vanilla-minecart speed tweak (spaces-faster-minecarts), not a Create rail-network mod; capability does not map to the railway gap |
| `scalablelux` | rejected at intake: alpha, and the pinned Sable explicitly declares ScalableLux incompatible |
| `x-shield-anti-cheater` | rejected at intake: 1.0K downloads, single version, ARR, anti-X-ray enforcement — the pack is a private 10-15 player co-op run, not a public anti-cheat surface |
| `zfastnoise` | dedupe: same artifact as the tracked candidate "Fast Noise Mod" (project OnlVIpq5 / version 9vSFkDAr, already recorded in research/w11-candidate-shard-3.csv) |

## 6b. Withdrawn on review — removed after append (2026-11-22)

These seven were appended earlier the same day and then removed from both
`research/candidates.csv` and the ledger copy at the pack owner's direction, for one of two
reasons: six make the pack too easy by removing work it is built around, and one duplicates a
capability TFMG already provides. The rows are deleted, not marked, so the CSV is back to a clean
superset of HEAD. Recorded here so the decision is not silently lost and the same artifacts are
not re-proposed next pass.

| candidate | artifact (was appended) | why withdrawn |
|---|---|---|

**The TFMG duplicate, decided from the pinned jar.** `create-diesel-generators` was kept in the
earlier pass on the grounds that the pack "has no diesel/combustion tier". That was wrong, and
the pinned artifact says so. `tfmg-1.21.1-1.3.3a-community.jar` (version `o8aSx7yp`, project
`hC1xYvnS`, sha512 `fe59e45a6da83bad…` — hash verified against the lock after download) contains:

| TFMG package | What it covers | Duplicates in `create-diesel-generators` |
|---|---|---|
| `content/machinery/oil_processing/pumpjack/` | pumpjack base, crank, hammer, hammer parts, contraption + generator | Pumpjacks |
| `content/machinery/oil_processing/distillation_tower/` | distillation controller, industrial pipe, output block with `DistillationOutputMode` | crude oil refinery |
| `content/engines/` + `engines/fuels/` | `EngineBlock`, `EngineBlockEntity`, `EngineFuelType` registry, gearbox, and regular/radial/turbine/large engine types | Engines + fuel types |
| `content/electricity/` | `ElectricalNetwork`, `ElectricNetworkManager`, transformers, `IVoltageChanger`, cable hubs/insulators, `Electric Motor`, 18 generator classes, FE/t | wires/cables, power distribution |

Its `en_us.json` (1,251 keys) names Crude Oil, Heavy Oil, Diesel, Gasoline, Kerosene, Naphtha,
Lubrication Oil, Oil Deposit, Pumpjack Hammer, Engine Gearbox, Large/Radial/Turbine Engine,
Transformer, Accumulator, Electric Motor and an "Energy Production: %1$s fe/t" tooltip. The
overlap is on the whole oil-to-engine-to-FE chain, so the row was withdrawn as a duplicate of a
pinned mod rather than as a difficulty change.

**Consequence for `create-new-age`, which was kept.** TFMG has FE generation but **no nuclear or
solar content** — `en_us.json` has zero keys matching `nuclear`, `reactor` or `solar`, and TFMG's
own electricity starts at diesel. `create-new-age` supplies multi-block nuclear reactors (heat
into Create boilers), solar panels and a heat-transfer system, which TFMG does not. It is
therefore *additive* to the pinned set, not a duplicate, and stays on the list — while remaining
flagged as a capability to weigh deliberately, since a working reactor changes how much power
infrastructure a player must build.

**What the pack actually has for electricity.** The pinned lock has no general tech mod: no
Immersive Engineering, Mekanism, Powah, Ender IO, Flux Networks or Create Crafts & Additions.
Energy in the delivered pack comes from exactly two pinned projects — Create: TFMG Community
Edition (diesel engines, FE generators, transformers, cables, electric motors) and Create: TFMG's
own heat blocks — plus each addon's own FE bridge. This is why several energy-adjacent candidates
found during the sweep were left unappended rather than treated as gaps: there is no FE consumer
in the pack for them to serve.

Everything else in this report — the counts in §2, the gap tables in §3, the candidate tables in
§4, the shortlist in §5 and the evidence in §8 — reflects the post-prune state (154 rows).

Two borderline rows were **kept** and are flagged here so the next audit does not have to
rediscover the question:

- `create-new-age` (5.8M dl) adds a whole power *tier* (nuclear reactors, solar, heat transport)
  that TFMG does not provide, so it is additive rather than duplicative. It changes how much a
  player has to build, not whether they build it — but it is worth the same "too easy" look
  before promotion, which is why it is called out here.
- `the-ponderer` and `ponder-kjs` are authoring tools for documentation scenes; they make Create
  easier to *learn*, not easier to skip.

## 6c. Pruned on review — narrowed by overlap (2026-11-22)

Thirty-three further rows were removed after the pack owner reviewed the appended list: nine
named outright, and twenty-four withdrawn as the same reasoning extended across their groups.
Alongside them, three rows moved from "kept" to "cut" after re-reading the owner's instruction
(`moogs-voyager-structures`, `trading-post`, `biome-replacer`) — the report had described them
as retained while the files still held them, which was the report's error, not the owner's.

### 6c-i. Named for removal

| candidate | artifact | why removed |
|---|---|---|
| `create-ultimate-factory` | `2.2.4`, 1,403,891 dl, ARR | automation shortcuts that bypass assembling Create machines by hand — the §6b "too easy" ground |
| `movable-tracks` | `1.21.1-1.0.1`, 47,015 dl, ARR | moves track with contraptions; under the 50k skepticism line **and** ARR with no source repo, so it could not be audited even if wanted |
| `quality-railway` | `1.0.0`, 17,682 dl, MIT | Chinese-rail rolling stock at 17k downloads, competing for the rolling-stock slot the pack already covers — weakest candidate in the railway group |
| `minecraft-transit-railway` | `4.0.0-beta`, 2,220,805 dl, MIT | a whole parallel transit network with its own signalling and vehicles; competes with Create's trains instead of extending them |
| `mahou-tsukai` | `1.36.31`, 454,416 dl, ARR | standalone spell system competing with the Iron's Spells family the pack is built around |
| `sortilege` | `neo-1.21.1-9.2`, 1,269,800 dl, AGNYA licence | a second magic framework (staffs, enchanting, brewing) on SolLib; AGNYA needs its own review |
| `spells-shields` | `1.21.1-2.19.0`, 43,414 dl, MIT | mana and spell trees — a third parallel magic progression at 43k downloads |
| `biomes-o-plenty` | `21.1.0.14`, 39,093,105 dl, ARR (beta) | 50+ biomes via GlitchCore + TerraBlender; would fight Tectonic/Geophilic and the pinned terrain, and the build is beta |
| `oh-the-biomes-weve-gone` | `2.6.3-NeoForge`, 12,148,896 dl, ARR | same terrain collision, needing CorgiLib + Oh The Trees You'll Grow + TerraBlender + GeckoLib |

### 6c-ii. World generation: structures and dungeons — thinned 13 → 8

The pack pins **Sparse Structures**, **Structure Layout Optimizer** and **Create Aeronautics
Structures**; the owner's point was that stacking more structure mods overlaps badly rather than
adding value. Cut:

| candidate | downloads | why cut |
|---|---|---|
| `ati-structures-vanilla-edition` | 4,026,461 | large custom structure/dungeon collection — pure density competition, no unique mechanic |
| `moogs-voyager-structures` | 9,208,855 | 130+ vanilla-style structures; the largest density addition available, i.e. the opposite of what Sparse Structures is for |
| `mss-moogs-soaring-structures` | 3,735,141 | floating-island loot dungeons — overlaps Aeronautics Structures' aerial role specifically |
| `reds-more-structures` | 1,052,290 | generic "more structures", no distinct hook |
| `decubed-dungeons` | 1,719,267 | remakes vanilla dungeons — a redesign of content a density mod would also touch |
| `dimensional-dungeons` | 1,189,930 | an entire dungeon dimension: a separate progression axis, not a gap-filler |
| `nether-dungeons` | 222,049 | Nether-only dungeon expansion at 222k, duplicating Nether content already covered |
| `underground-worlds` | 3,100,394 | underground biomes *and* dungeons — a worldgen overhaul competing with Tectonic |
| `starter-structure` | 194,933 | spawn-schematic placement — a build shortcut, close to the withdrawn structure-printing mods |
| `improved-village-placement` | 2,891,652 | forces villages onto flat terrain, needs Lithostitched, collides with the Tectonic layer |
| `noisiumforked` | 2,851,800 | a fork of the same upstream as `noisiumed`, which was kept; two forks of one mod is exactly the overlap to avoid |

**Retained:** `create-let-the-adventure-begin` (Create-themed, server-required, content that has
to be found and dismantled), `structurify` (the *control* mod — it spreads and prunes structures,
the counterweight to density), `the-graveyard-fabric` (structures plus mobs and bosses, filed as
combat/worldgen), `mythic-upgrades`, `spelunkery`, `nullscape`, `amplified-nether`,
`the-roads-more-travelled` (terrain and cave character, not loot sites) and `noisiumed`
(worldgen *speed*, which the owner's instruction does not touch).

### 6c-iii. Exploration, RPG progression and gear — thinned

Owner's constraints: no backpack, no waystone teleport, no PlayerEX if avoidable. The pack
already pins **Sophisticated Backpacks**, so every backpack row was redundant by definition, and
no Waystones mod is pinned, so its whole addon family is out.

| candidate | downloads | why cut |
|---|---|---|
| `playerex-dc` | 53,648 | PlayerEX-derived; needs Kotlin for Forge + Data Attributes + Fzzy Config to duplicate attributes the pack gets elsewhere — the "avoid if we can" case |
| `travelersbackpack` | 22,087,927 | a second backpack system on top of pinned Sophisticated Backpacks |
| `resource-backpacks` | 173,339 | third backpack system, needing Resource Config API + Resource Library |
| `enderpack` | 665,843 | fourth backpack; an ender variant with its own progression |
| `waystones` | 28,215,056 | the whole teleport-network mod — excluded by instruction, and it drags in Balm |
| `waystones-sable` | 264,366 | Sable compat for a mod that is not going in |
| `waystones-teleport-pets` | 439,254 | Waystones addon, same dependency |
| `xaeros-maps-x-waystones` | 348,350 | Waystones map overlay; Xaero's Minimap and World Map are pinned, so only the excluded half is new |
| `create-waystones-recipes` | 209,458 | Waystones recipe integration, same dependency |
| `epic-knights-shields-armor-and-weapons` | 1,740,120 | stat-bearing armour sets needing Architectury + Cloth Config; overlaps `immersive-armors`, kept because it is vanilla-faithful rather than stat-bearing |
| `archers-expansion` | 1,771,877 | Spell Engine add-on on the Archers RPG series — a second ranged-progression stack over `more-bows-and-arrows` |
| `trading-post` | 9,699,520 | village trade UI: convenience, and it was filed in the logistics group the owner is capping |
| `biome-replacer` | 6,040,037 | removes biomes; a datapack-tuning tool whose job the pack's own datapacks already do |

**Retained combat/RPG (9):** `l_enders-cataclysm`, `mowzies-mobs`,
`bosses-of-mass-destruction-forge`, `better-combat`, `combat-roll`, `epic-fight`,
`immersive-armors`, `more-bows-and-arrows`, `the-graveyard-fabric`. These are encounter and feel
mods rather than parallel progression systems. Five of the nine still compete for one "combat
overhaul" slot, so the audit should choose one of `better-combat` / `epic-fight` / `combat-roll`
rather than stacking them — flagged here rather than cut, because the owner's instruction was
about backpacks, teleports and PlayerEX, not about combat mods as a class.

**Magic retained (28 rows).** `mahou-tsukai`, `sortilege` and `spells-shields` were the three
that stood alone as separate frameworks; what remains is the Iron's Spells addon family plus the
Spell Engine line, the Thaumaturge analogues (`theurgy`, `thaumon`, `modonomicon`,
`the-magic-mirror`, `the-ancient-trinkets-index`) and `create-wizardry` / `easy-magic`. One
family plus analogues matches the stated direction; three extra frameworks did not.

**Untouched:** storage (26), food (14), performance (24), railways (11), Create/Aeronautics (19).
No storage, food or performance row was cut, because none duplicated a pinned artifact the way
the backpacks and structure packs did.

## 7. Dedupe outcomes (not appended, and why)

**Alias / renamed-display-name duplicates caught during verification**

- `modern-train-parts` (Modrinth) is the *same artifact* as the already-tracked CurseForge
  candidate `create-modern-train-parts`. Confirmed in the browser: CurseForge h1 "Create:
  Modern Train Parts", author dugske, file `moderntrainparts-0.2.5-neoforge-mc1.21.1-cr6.0.10.jar`;
  the Modrinth project carries the same artifact under a different display name.

- `zfastnoise` ("Fast Noise") is the same artifact as the tracked "Fast Noise Mod" (project
  `OnlVIpq5`, version `9vSFkDAr`, already in `research/w11-candidate-shard-3.csv`).

**Withdrawn because the artifact is already pinned**
`research/w10-pakku-slice/full-source/pakku-lock.json` already pins `clumps`,
`immersive-optimization` and `structure-layout-optimizer`, so those three verified records were
dropped rather than re-proposed.

**Verified but already tracked (28)** — recorded so the next pass does not re-verify them:
`ai-improvements`, `alexs-caves`, `alexs-mobs`, `chunky`, `create-aeroworks`, `create-big-cannons`,
`create-steam-n-rails-1.21.1`, `createbetterfps`, `cull-leaves`, `entityculling`, `etched`,
`every-compat`, `galosphere`, `inventory-profiles-next`, `iris`, `lithium`, `lmd`, `modernfix`,
`moreculling`, `open-parties-and-claims`, `patchouli`, `quark`, `regions-unexplored`, `sodium`,
`structory`, `tectonic`, `terralith` — plus `aeroclaims`, which is covered in the next section.

**Task-named items deliberately not appended**

- `create-aeronautics-climbable-ropes` — already fully audited in `research/candidate-audits.md`
  (row 86); a second row would duplicate an existing candidate. For the record its Modrinth
  project is `jImqv1M5`, 350,852 downloads, MIT, source
  `github.com/matejhozlar/Create-Aeronautics-Climbable-Ropes`.

- `aeroclaims` — the existing `aeronautics-claims` row only ever recorded a 1.20.1 Forge file, but
  `research/candidate-audits.md` already carries a full audit of the 1.21.1 NeoForge artifact
  (`0.9.5`, version `GBQG9g6R`, MIT, no published source). The browser check confirmed the
  CurseForge page does serve `aeroclaims-0.9.5.jar` on 1.21.1, so the artifact is real — it just
  is not new to the pool.

- `inventory-profiles-next` (`O7RBXm3n`) — tracked in the W11 consolidation review as a
  consolidation lead; `every-compat` — tracked in W11 shard 3.

- `Steam 'n' Rails` — already a candidate (W11 shard 2, `create-steam-n-rails-1.21.1`,
  version `czVeSmZo`); current 1.21.1 NeoForge build is `0.3.0-beta.2+neoforge-mc1.21.1` (beta).
  Its user-named row in `candidates.csv` still reads "project identification required" and could
  be closed out from this evidence in a later pass.
- `Create: Big Cannons` and `Create: Aeroworks` — already candidates.

**Dependencies checked and absent from the 1.21.1 NeoForge line**

`Antique Atlas 4` (this is what blocks `antique-trains`), `Create: Molten Vents` (blocks
`create-molten-vents-plus`), and `SuperOreBlock` (blocks `exclusive-weapons-armor-and-tools`).
`Data Attributes` lists no 1.21.1 NeoForge file either, but `playerex-dc` itself does ship one
and was accepted.

## 8. Source-access limitations

### 8a. CurseForge — blocked for scripted access, usable in the browser

`curl` to CurseForge returns **HTTP 403** with a Cloudflare interstitial, for both project
pages and the public `/api/v1/mods/search` endpoint. Verbatim, saved to
`research/evidence/candidate-discovery-2026-11-22/curseforge-access-attempt.txt`:

```
=== curl CurseForge project page, 2026-11-22T00:21:42Z
http_code=403
<title>Just a moment...</title>
=== CurseForge files page
http_code=403
```
Consequence and handling: **this is a source-access limitation, not a rejection and not evidence
of unavailability.** No CurseForge project was marked unavailable on the basis of it. The browser
could load the pages, so four identity checks were made by reading rendered file tables
(`curseforge-browser-checks.md`); nothing else in this pass relies on CurseForge, and no version,
hash or date was taken from a CurseForge page. Projects that exist only on CurseForge (FTB
Quests and its libraries were confirmed absent from Modrinth) therefore remain untriaged here.

### 8b. Modrinth

All 240 project/version reads succeeded. No rate-limit responses were encountered (requests
were serialised). Three projects have **no 1.21.1 NeoForge version file at all** — `autotools`,
`alex-caves`, `alexs-mobs` — which is a fact about the listing, not an access failure.
`autotools` was rejected for that reason; the Alex's pair were already tracked candidates.

### 8c. Fields that could not be verified

- **No published source repository** — left blank in the CSV and stated in that row's `review`:
  `sablecompat`, `azimuth-api`, and a small number of All-Rights-Reserved content packs whose
  authors never linked a repo. For these the Modrinth project page and file hash are the only
  provenance available.
- **No publisher hash available** where the project has no primary file on the 1.21.1 NeoForge
  version (none of the appended rows; all 154 carry a sha512).
- **Jar-declared metadata** (as opposed to Modrinth-declared dependencies) was *not* opened for
  these 154 rows. The `candidate-audits.md` style jar inspection that caught `aeroclaims`
  declaring Sable `>=2.0.5` is still outstanding for this batch and is the next audit step —
  Modrinth dependency records can under-report hard jar constraints.

### 8d. Evidence retention

`research/evidence/` is excluded from version control by this checkout's machine-local
`.git/info/exclude`, so the 75 raw JSON/txt files behind this report stay on this machine. This
report is therefore the durable record: every candidate's version, version URL, release date,
license, dependency resolution and hash prefix appear in §4 and in the CSV rows themselves, so an
audit does not need the raw dumps to survive.

## 9. What this pass deliberately did not do

No promotion, no pin or Pakku manifest/lock edit, no install, no game launch, no runtime or
performance claim, no licensing or distribution conclusion, and no jar execution or gameplay
testing. Everything any of the 154 rows asserts comes from a version API record or a rendered
project page, and every claim that could not be sourced that way is marked as outstanding above.
The next step this report hands over is jar-metadata inspection (§8c), then a normal audit pass
against the existing W11 dispositions.
