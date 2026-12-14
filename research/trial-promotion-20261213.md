# Trial promotion — 2026-12-13 (0.1.4)

The 473-row isolated-trial index merged in PR #1 (`8447992`) is now pinned in the Pakku
source as pack **0.1.4**: 600 Modrinth lock projects (176 → 600), 79 external pins
(5 → 79), 3 embedded JARs. Client export has 678 files, server export 644 index files
plus 3 embedded JARs (647 server mods in the ZIP). Generation script (kept with the
evidence, outside git): `run/gm/2026-12-13-promote-473/promote.py`, driven by the
receipt index in [receipts.md](candidate-trials/receipts.md) — every row's
`run/candidate-intake/<receipt>/completed.json` JAR list (primary + staged
dependencies, exact SHA-512s, staged sides), cross-checked against the index pins.
The 27 rows + dependencies already promoted in 0.1.3 matched by SHA-512 and were not
re-pinned. Publication remains blocked by [the release gate](distribution-release-gate.md);
this is a private pin change plus boot tests, not a gameplay verdict.

## What was added

- **424 Modrinth pins** (414 trial primaries/deps + direct adds below) from the 473
  index: every distinct trial JAR not already in 0.1.3, staged sides mapped to Pakku
  sides (both → BOTH; the one server-only trial, row 106, → SERVER lock / BOTH manifest
  per pack convention).
- **74 external pins**: 65 CurseForge (forgecdn URLs derived from CF file ids, SHA-512
  verified against trial bytes), 6 GitHub releases, 1 FTB maven, 1 bare-CF-id, SRTG
  (GitHub). Modrinth lock URLs are stored fully decoded (the 0.1.3 alloyed convention);
  Pakku re-encodes once on export.
- **Embedded JARs** (private Pakku overrides, pattern follows Alternate Current):
  `mineaero-shipregistry-shim-1.0.0.jar` (row 93 Ship Manager dedicated-server payload
  shim, source in `research/candidate-trials/shipregistry-shim/`, trial-exact bytes) and
  `MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` (intake-repacked trial bytes:
  placeholders expanded, malilib-extra submod dropped; the publisher file now served at
  the same Modrinth version id contains an unexpanded `${mod_id}` template FML rejects).
- **TMRV flipped CLIENT → BOTH** in export pins: its `jei` provider must sit server-side
  for rows 363/364/617/665 ([evidence](tmrv-jei-server-side.md)).
- **Mods Optimizer override** shipped as a private override
  (`config/mods_optimizer/mods-database-override.json`): `both` for `toomanyrecipeviewers`,
  `jei`, `photon`, `betterbiomeblend(+reblend)`, `jeresources`, `libipn`, `mafglib`,
  `malilib`, `particle_core`, `rollingtones`, `emi_create_schematics`, `emitrades` —
  BOTH-side content/libs its database misclassifies as client-only (photon is
  hard-required by AeroIE; without the override the optimizer renames JARs to
  `.jar.client` on the dedicated server and mod loading fails).
- **Server heap default raised 6 → 8 GiB** in `tools/build-server-zip.py`
  (`USER_JVM_ARGS`): 6 GiB OOMs during datapack load at this mod count; 8 GiB boots clean.

## Direct adds (user-requested 2026-12-13, not in the 473 index)

19 JARs pinned exactly and included in the boot tests: Create Electro-Energetics
1.21.1-1.1.4, Create More: Package Couriers 2.3.1, Create: Gears n' Kinetics 1.0m,
Create: Mixed Casing 1.1.1, Create: Upsizing 1.2.0 (+ required Pehkui 3.8.3),
Create: Delete and Repeat 1.3.0, Create:Treadmill 1.17, LocalizedWeather 1.4.3,
Cosmonautics: Planetary Expansion 1.0.5.1 (CF beta), Cosmonautics Low Earth Objects
1.2.1 (CF), Create Nuclear 2.0.2 (Planetary Expansion's required dep), CC: Graphics
0.2.1, CC:Tweaked Unicode Support **1.0.4** (substituted: user's linked 1.0.2 hard-pins
computercraft exactly 1.120.2, pack has 1.122.0), Advanced Peripherals 0.8.2a,
CC: HUD Glasses 0.1.4-beta, CC: Terminals 0.1.1, KubeJS Tweaks 1.0.7 (CF), SRTG
1.0.1 (GitHub). Create: Full Bloom 1.0.2 was direct-added then removed (below).
Dynamic Clouds was not added: zero 1.21.1 builds exist on any loader.

## Not promoted, and why

Detail lives in the generator's `EXCLUDED_FILES` / notes; summary:

- **Row 642** (Universal Grid): hard-pins `refinedstorage 2.0.0-beta.7` exactly;
  rows 556/607 require `[2.0.0,)`/`[2.0,)` — one RS version cannot satisfy both.
- **Rows 637/648**: need `pondererlib-0.1.2-nofw`; CF file 9747865 now serves a build
  bundling Flywheel (duplicate mod id), the -nofw bytes are unavailable.
- **Row 592** (More Wizards): compiled against spell_engine 1.8.19's Armor API, removed
  in kept 1.10.9; its RegisterEvent CNFE cascades registry failures to other mods.
- **Rows 602 + 31** (PonderJS + Delivery Required): three-way jarjar Flywheel resolution
  (Create 1.0.6 + PonderJS 1.0.5 + pre-existing Vanillin 1.0.4) resolves **1.0.4** on the
  client, breaking simulated/simulatedcoasters/synaxis (≥1.0.6). Excluding the new
  PonderJS restores the 0.1.3 resolution; Vanillin (frozen pack) stays.
- **Row 171** (vbextras): combined-pack client crash — `BabyModels` static-init failure
  via its RenderType mixin during mod construction.
- **Row 373** (Lightspeed): combined-pack crash at `SharedConstants` init
  (CNFE for its bootstrap-agent class); isolated pass stands.
- **Row 160** (LongNBTKiller): its FriendlyByteBuf mixin breaks LittleTiles' redirect.
- **Row 161** (Streamotes): JPMS split package `com.madgag.gif.fmsware`, also bundled by KubeJS.
- **Row 536** (Create Track Map): JPMS split package `com.typesafe.config.impl`, also
  bundled by TabTps (kept).
- **Row 39** (Iron's Sable Compat): `RaycastBuilderMixin` redirect finds 0 targets combined.
- **Row 502** (BetterBiomeBlend 1.4.1): same modid as kept bbrb 1.5.2 (row 501).
- **Dimensional Sable standalone** (row 52 dep): bundled inside Cosmonautics (row 51).
- **Full Bloom** (direct add): clean `stop` crashes — its config-unload handler throws
  after all dimensions save, hanging JVM exit on live worker threads.
- **Duplicate-project variant pins** (one kept per project): create-radars kept
  0.4.9.4-1.21.1 (row 46 hard range `[0.4.9.4,0.5.0)`; row 99's 5.1.1 consequently ships
  older than trialed), vanillabackport kept 1.2.2 (row 171 `[1.2,)`), creativecore kept
  2.13.57 (row 580 `[2.13.56,)`), fragmentum 5.4.0, quark 488, zeta 1.1-40, relics
  0.12.11, spell_engine 1.10.9, refinedstorage 2.0.9 (primary pins kept where ranges allow).
- **Moonlight 3.9.3** (row 625 dep): project already locked at 3.8.5; locked pin kept.
- **Publisher-replaced Modrinth files**: ponderjs (excluded), mezz_config (API now serves
  the `-standalone` file at the same version id — accepted, row 379), MagicLib (embedded
  trial repack instead, above).
- **User-requested removals** (side-chat directives, all verified absent from HEAD):
  Create: New Age, Distant Horizons (+ SeedGen direct-add dropped), Regions Unexplored,
  Nature's Spirit (+ natures_delight dependent), Atmospheric, Let's Do: BloomingNature,
  Environmental, Northstar (+ cnbridge dependent), Noisiumed (Fast Noise kept), Deep Space,
  Flowing Fluids (Streams Reflowing stays), Create: Autonavigation, Create: AeroFreight.
- Rows 260/514 (Chunky replacements) remain out; Chunksmith stays.

## Boot verification (agent machine, Java 21, dedicated)

`tools/build-server-zip.py` built a 647-mod server ZIP (1,897.6 MB) from the Pakku pair
(client.mrpack 2,240,573 B / server.mrpack 2,223,341 B). Results:

| Check | Result |
| --- | --- |
| Fresh dedicated boot | `Done (66.973s)`, all dimensions saved, clean `stop`, exit 0 |
| Restart on same world | `Done (42.517s)`, saved, exit 0 |
| SRTG preset world (`terraintool:continents`) | `Done (78.546s)`, exit 0, natives load on x86_64 Linux |
| Mods Optimizer on server | renames only 15 pure-client JARs; protected modids load |

Known non-fatal noise: 188 recipe-parse errors at datapack load, all candidate-internal
(top: delightfulcreators 34, createframed 32, garnished 30, create_compressed 16,
aether_ores 16 — the known legacy `item`-key schema, already documented for row 10).
Those specific recipes are broken until upstream/datapack fixes; the mods load.

**Client join is NOT verified for the combined pack.** The client passes mod loading
and reaches resource reload/model baking every attempt; on this 19 GiB machine it then
either heap-OOMs at 4–6 GiB (model bake) or is kernel-killed at 8–10 GiB co-resident
with the server. vbextras and the PonderJS/Flywheel resolution were the only client
mod-loading faults found and are excluded above. A rendered join on a machine with
≥8 GiB client heap (separate from the server host) remains a required pre-play gate —
see [playtest priorities](../docs/pack-catalog-and-work-orders.md).

## 0.1.5 copycat and lift-patch removal

User directive 2026-12-13: remove Create Aeronautics Lift Patch (quadratic Sable lift)
and every mod whose sole purpose is adding copycat blocks or patching the added ones.
Removed pins (595 Modrinth projects, 76 external, 639 server mods):

- `create-aeronautics-lift-patch` (modid `ldfix`; no dependents found).
- `copycats` (Copycats+), `simulated-copycats`, `create-copyfoxes` (Copycat Extension),
  `copycats-plus-additions` (CF), `weightworks` (mass-values patch for Copycats blocks).
- Forced collateral: `aeromodular` (hard-requires `copycats`) and Create MoreFix
  (hard mixin reference to `com.copycatsplus.copycats…ICopycatBlockEntity`; FATAL without
  Copycats+). No mod hard-requires either (verified by mods.toml scan).
- The minea-connected datapack selector `copycats:copycat_board` physics file was
  removed (tracked override + private input + sha256 line): with Copycats+ gone it logged
  Sable `Unknown block` errors. Remaining mentions are guarded optional-compat WARNs in
  create_connected/railwaysuntold. Follow-up same day: Create Connected's own
  `copycat_*` feature toggles and `copycats` category in
  `create_connected-common.toml` set to `false` and the dead Copycats+ migration
  settings deleted (tracked override + private input + sha256 refreshed); deleting
  the lines alone would regenerate defaults. Rebuilt and re-booted clean
  (`Done (105.417s)`, exit 0); remaining copycat log lines are the guarded WARNs.
- Lock `required_dependencies` metadata on aeronautics-structures and
  aeronautics-military-structures still lists the removed Copycats+ project id; inert
  metadata, same as the pre-existing dangling entries tolerated since 0.1.3.

Verified: Pakku pair + server ZIP rebuilt (639 server mods); fresh dedicated boot
`Done (109.091s)`, all dimensions saved, clean stop exit 0, no copycat errors.

Same-day follow-ups: `flw-vanillin` (pre-existing frozen-pack CLIENT mod) removed —
its nested Flywheel 1.0.4 (legacy `META-INF/jars/` path, artifact id `neoforge`)
races Create's jarjar Flywheel 1.0.6 in resolution and on the client resolves to
1.0.4, fatally breaking simulated/simulatedcoasters/synaxis/sable (≥1.0.6);
discovery-order dependent, hence removed for determinism. Create: Easy Schematics
1.0.0 (`cmbrowser`, CF 10139823) added CLIENT-only; absent from server MRPACK/ZIP
(verified), TwelveMonkeys 3.12.0 jarjar artifacts identical to YACL's (dedupes).
Client-only boot reaches mod construction/registry and resource reload with
Flywheel 1.0.6 resolved and cmbrowser loaded; full title/join still RAM-bound
on the agent machine (6 GiB heap OOM in model bake) as noted above.

Later same-day direct adds (user-requested): Easy Mob Farm 11.2.0, Glow Sticks
7.5.1, Wicked Hands 1.0.0 with required Easy NPC Core 7.22.2 + Easy Model Entities
2.6.0 (599 projects). Verified: present BOTH sides in both MRPACKs, fresh dedicated
boot `Done (78.219s)` saved/clean stop, client construction clean into reload
(same RAM bound as above). Create: Engine Engineer 2.9.0 (GitHub-only, `create_engines`)
added the same day as an external pin (680 pack JARs): dedicated boot
`Done (121.038s)` saved/clean stop at the Create 6.0.10 boundary, client construction
clean into reload including its client mixins and KubeJS plugin.
Client join remains unverified as above (its Copycats removal also removes the
PonderJS/Flywheel three-way conflict contributors in part — PonderJS itself was
already excluded in 0.1.4).

Later same-day direct adds (user-requested): First-person Model 2.8.0
(`UnFqHSAN`, tr7zw Protective License) and Bathymetry 1.0.5 (`MVaUr2ix`,
CC-BY-ND-4.0 per Modrinth; repo LICENSE takes precedence), both CLIENT-only
exact Modrinth pins (601 projects), sha512 verified against the downloaded
JARs. Bathymetry's required MossyLib is already pinned at 2.0.0 (needs
>=1.5.0) and optional YACL is present. Firstperson's jar hard-requires only
Minecraft/NeoForge (TRansition/TRender are jarjar-bundled); the
Modrinth-metadata required Not Enough Animations (`MPCX6s5C`, recorded in
lock `required_dependencies`) was deliberately not added — it is not
jar-required and would change third-person animations pack-wide. Verified:
rebuilt pair (678 client / 642 server files) carries both JARs client-only
and absent from the server MRPACK; client staged from the new
`client.mrpack` completes mod construction and resource reload with
`mod/firstperson` and `mod/bathymetry` packs loaded (FPM `PlayerModelMixin`
applied; `getCloak` overwrite conflict vs PlayerAnimator skipped as WARN;
GA2 disabled its `fluids.hiddenWater` hook over the
StreamsReflowing+Bathymetry `FluidTintMixin` conflict). Title/join NOT
reached: agent-machine RAM bound — at 6 GiB heap the client was host-OOM
killed (the unchanged 0.1.5 control client was killed identically the same
evening) and at 4 GiB it heap-OOM'd in the model bake/rendering overlay;
machine-wide one-heavy-JVM lock now queues any retest. Upstream issues on
record: FPM × Epic Fight camera-in-head reports and an open FPM × Sable
physics-chair offset report (tr7zw/FirstPersonModel; FPM also warns
non-vanilla player-model mods may show the inside of the head), and
Bathymetry notes some shaders overwrite/ignore its water colour.
Human playtesting of the first-person body view (Epic Fight, Sable ships)
and water tint vs Complementary remains outstanding.

Interim boot iterations (all resolved as documented above): duplicate `dimensional_sable`,
MagicLib `${mod_id}`, duplicate betterbiomeblend, Lightspeed bootstrap CNFE, spell_power
missing (dep pin recorded the project id; keeper RFCD8Aio restored), LongNBTKiller →
LittleTiles, Streamotes/KubeJS and TrackMap/TabTps JPMS split packages, morewizardsmod
registry cascade, Sable `ChunkMap.tick` wrap failure in interim sets (final set boots
with VMP present; the interim failure tracked the VMP interaction before other
exclusions landed), Full Bloom shutdown crash, optimizer renaming photon/TMRV.
