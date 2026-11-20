# Pack version audit — 2026-11-17

## Scope

Every pinned mod in `pack/mods/*.pw.toml` was compared against the newest release the
upstream project publishes for Minecraft 1.21.1 on NeoForge. The audit was triggered by
the discovery that Accessories had been pinned at the first working version (beta49) while
five newer releases had shipped; the question was whether any other pin had drifted the
same way.

116 of 117 pinned mods are Modrinth-sourced. One is CurseForge-sourced
(`toomanyrecipeviewers`), and the reference shaderpack is a GitHub/author download rather
than a mod-registry entry.

## Method

For each metafile the pinned `[update.modrinth].version` was read from the manifest, then
compared against `GET https://api.modrinth.com/v2/project/{id}/version` filtered to
`game_versions=["1.21.1"]` and `loaders=["neoforge"]`. The newest returned version was
treated as current. Ordering by the API's returned sequence was used rather than comparing
version strings, because several pack mods use non-semver schemes (dates, MC-version
prefixes, `+1.21.1-neoforge` suffixes).

Because filtering can hide a newer file that is tagged only `1.21` (not `1.21.1`), every
project was re-queried with **no** filters and its newest version whose `game_versions`
includes either `1.21` or `1.21.1` and whose loaders include `neoforge` was compared to the
filtered result. Exactly one discrepancy appeared, and it was a false positive: CleanCut
publishes `8.1.0+1.21.1-neoforge` (newer) alongside `8.1.0+1.21-neoforge` (older); the
pinned `1.21.1` build is correct.

## Result

| Finding | Count |
| --- | --- |
| Already current | 114 |
| Behind current | 2 |
| Not auditable without a CurseForge key | 1 |

The two behind-mods had both been published within hours of the audit:

| Mod | Pinned | Current | Type |
| --- | --- | --- | --- |
| Create Aeronautics: Throwable Rope Connector | 0.4.3 (`EDzeTV17`) | 0.5.0 (`xWhHGjw5`) | release |
| Create: Cyber Goggles | 1.21.1-8.8.0-neoforge (`TSuYI4my`) | 1.21.1-8.8.1-neoforge (`ESGzkVjz`) | beta |

Both were updated in the same pass; see below.

Accessories itself had already been brought to beta54 (`dy9BbDEy`) in the preceding
change, which is the current release; details are in
[the W9 Accessories report](w9-accessories-control.md).

## The two updates

**Throwable Rope Connector 0.5.0** — "Redocking & Ammunition". Adds Rope Coupling
ammunition, redocking from either launcher, Jade tooltip integration, a custom 3D item
model, and claim-aware anchor placement/removal for FTB Chunks. Behaviour changes worth
knowing for later gameplay validation: right-click while mounted now disconnects and
leaves the anchor, and sprint+right-click removes the anchor when permitted. Required
dependencies are Create Aeronautics (`oWaK0Q19`) and Create (`LNytGWDc`), both already in
the pack at the pinned versions. Artifact: 199,746 bytes, SHA-512
`cdf8eb1b5dae7463fc0dc82331a647d00cc3d840022b8912f43a38d6970e5dc3e9f218aa456b8d689e74eddffedae9c403cacaf5064bbdfad5ef168fdd1226ca`.

**Cyber Goggles 1.21.1-8.8.1-neoforge** — beta. Adds configs for walking while sneaking on
a contraption and for the player/camera following contraption rotation, plus a config
i18n fix. Requires Create (`LNytGWDc`), optional Create Aeronautics. Artifact: 1,198,429
bytes, SHA-512
`1f98e86d456653ad9e86a78dfb102884edba789384e137e4cbdb83a0735cd3c9781e86c80e9b3dceebd2c768e8436a29b4bd125d2a26a539059e3fda162450f7`.

Both are `side = both` / `side = client` respectively in the manifest and were carried
unchanged into the reference build (client 114 mod references, 31 overrides; server 92
references, 31 overrides).

## Runtime validation

The two new JARs were swapped into the existing isolated validated client
(`run/acc54-client/`), replacing 0.4.3 and 8.8.0, and the client was launched on the same
Temurin 21.0.13 toolchain and `:119` Xvfb display as the preceding beta54 check.

| Check | Result |
| --- | --- |
| Mod list | `Create Aeronautics: Throwable Rope Connector 0.5.0` and `Create: Cyber Goggles 8.8.1` both loaded |
| Startup | Reached the world without mixin, registry, or class-load errors |
| World load | Existing full-pack world loaded via quick-play; `Loaded 6081 recipes`, spawn preparation completed in 5017 ms, `PackTest joined the game` |
| Crash reports | None written |
| Cleanup | Session ended by terminating the client process rather than a menu quit, so no `Stopping server` / `All dimensions are saved` lines exist in this log |

Screenshot: `run/acc54-update-world.png`, SHA-256
`cfaf1b5d356daff62893e5d9ce577b5f3df6f1e7442c17d34c6214002af523ea`. Log:
`run/acc54-update.log`.

This validates that both updated mods load and coexist in the full pack. It does not
exercise the new 0.5.0 docking/ammunition behaviour, the new Cyber Goggles contraption
configs, or any in-game function of either mod; those need a later gameplay pass. No
performance claim is made.

## Known limits

**CurseForge pins are unaudited.** The CurseForge Core API is not self-service: per
[CurseForge's support article](https://support.curseforge.com/en/support/solutions/articles/9000208346-about-the-curseforge-api-and-how-to-apply-for-a-key),
keys are granted only after an application is reviewed by Overwolf, through
[this form](https://forms.monday.com/forms/dce5ccb7afda9a1c21dab1a1aa1d84eb3?r=use1). No key
is configured on the agent machine, so `toomanyrecipeviewers` was not version-checked. Its
current pin (0.9.4) is a CurseForge-only fork whose source/build correspondence and
distribution rights are already tracked as separate open work in
[the pack catalog](../docs/pack-catalog-and-work-orders.md); the missing version check
adds no new risk beyond that existing item.

All other mods are Modrinth-sourced and were checked. The reference shaderpack
(Complementary Reimagined) is distributed by the author rather than through a mod
registry, so it was not version-checked here.

**This audit is a snapshot.** Two of the 116 Modrinth pins went stale within hours of
being current. A one-off check cannot prevent recurrence, so the check is now automated
(see below).

## Current audit

Use `python3 tools/audit-pakku.py` to report drift without changing pins.
