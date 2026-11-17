# Candidate audit batch 09

Date: 2026-11-16

Scope: the next eight ledger candidates not covered by batches 03–08, selected in
ledger order with priority given to Create/Aeronautics and adjacent candidates.
No pack files were modified.

## Create AeroFreight

- **Primary-source status:** No exact Modrinth project or 1.21.1 NeoForge release
  was returned by the Modrinth project search for `Create AeroFreight`; no
  official source repository was verified in the available primary-source
  searches.
- **Compatibility/dependencies:** Without an exact artifact, Minecraft/NeoForge,
  Create, Aeronautics/Sable requirements, and side declaration cannot be
  established.
- **Licensing:** No verifiable artifact license or source license.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** Do not
  promote from the CurseForge inventory name or versionless row alone.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Create%20AeroFreight&limit=5)

## Create Aeronautics: Claims

- **Artifact:** `0.9.5`, NeoForge/Minecraft 1.21.1; Modrinth release `GBQG9g6R`,
  file `aeroclaims-0.9.5.jar`. The jar declares NeoForge `>=21.1.200`, Sable
  `>=2.0.5`, and Minecraft `[1.21.1,1.22)` on both sides.
- **Purpose/compatibility:** Adds claim blocks for Aeronautics sub-levels and
  integrates optionally with FTB Teams, Open Parties and Claims, FTB Chunks, and
  Create Big Cannons. The current pack's Sable `2.0.6` satisfies the declared
  minimum; the claims/permission behavior still needs dedicated-server testing.
- **Dependencies:** Sable is required. FTB Teams, OPAC, FTB Chunks, and Create
  Big Cannons are optional according to `META-INF/neoforge.mods.toml`.
- **License:** MIT in both Modrinth metadata and the jar.
- **Disposition:** **Recommend experimental promotion after runtime testing.**
  Test claim creation on ships/aircraft, resize/refresh after structural edits,
  Create machine interaction protection, permissions, and persistence across
  unload/reload. Avoid treating optional claim integrations as required.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aeroclaims),
  [Modrinth release](https://api.modrinth.com/v2/version/GBQG9g6R),
  [jar metadata](https://cdn.modrinth.com/data/CwZ8q37q/versions/GBQG9g6R/aeroclaims-0.9.5.jar)

## Iron's Spells 'n Spellbooks Aeronautics

- **Primary-source status:** No exact Modrinth project/release or official source
  repository for the named Aeronautics compatibility candidate was verified.
  Modrinth search returns unrelated packs/projects rather than an exact addon.
- **Compatibility/dependencies:** The required Iron's Spells 'n Spellbooks,
  Create, Aeronautics, and Sable versions and client/server side are therefore
  unverified.
- **Licensing:** No exact artifact or source license was verified.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** The
  candidate must not be inferred from a modpack that merely contains both
  Create Aeronautics and Iron's Spells.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Iron%27s%20Spells%20n%20Spellbooks%20Aeronautics&limit=5)

## Create Kinetic Grip

- **Primary-source status:** No exact Modrinth project/release or official source
  repository was verified for this candidate.
- **Compatibility/dependencies:** Create/Sable/Aeronautics requirements,
  Minecraft/NeoForge target, side, and the behavior of its physics or grip
  changes cannot be established without the exact artifact.
- **Licensing:** No verifiable artifact or source license.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** Physics
  patches should not be installed based only on the candidate name.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Create%20Kinetic%20Grip&limit=5)

## Create Aeronautics Shield Generator: Force Field

- **Primary-source status:** No exact Modrinth project/release or official source
  repository was verified for the named candidate.
- **Compatibility/dependencies:** No authoritative evidence establishes its
  1.21.1 status, Create/Aeronautics/Sable dependencies, side, or interaction with
  moving sub-levels.
- **Licensing:** No verifiable artifact or source license.
- **Disposition:** **Hold pending exact primary artifact/source evidence.** Do not
  add an unpinned force-field implementation to the baseline.
- **Sources:** [Modrinth search](https://api.modrinth.com/v2/search?query=Create%20Aeronautics%20Shield%20Generator%20Force%20Field&limit=5)

## Create Big Cannons

- **Artifact:** `5.11.7`, NeoForge/Minecraft 1.21.1; Modrinth release `bOiDu0LS`,
  file `createbigcannons-5.11.7+mc.1.21.1.jar`.
- **Compatibility/dependencies:** Jar metadata requires NeoForge `21.1.228`,
  Minecraft 1.21.1, Create `[6.0.7,6.1.0)`, and Ritchie's Projectile Library
  `>=2.1.2`. Optional integrations include Copycats, FramedBlocks, Curios,
  Sable, Create: Simulated, Aeronautics, and Offroad. The current Create `6.0.10`
  fits the range; RPL is not currently present in the pack and must be added and
  audited separately before promotion.
- **Purpose:** Adds multiblock cannons, autocannons, projectiles, kinetic aiming/
  loading, fuzes, and configurable artillery systems. Release `5.11.7` includes
  Sable compatibility and fixes a Sable shell-impact `NoSuchMethodError` crash.
- **License:** Mixed licensing: source/localization under MIT; handmade textures
  and models under CC BY-NC-SA 4.0. Redistribution must preserve both terms and
  the noncommercial/share-alike asset restrictions.
- **Disposition:** **Recommend experimental promotion after dependency pinning.**
  Add only with an exact RPL release and test Create/Sable/Aeronautics loading,
  cannon assembly, projectile synchronization, schematic behavior, datapack
  materials, and dedicated-server performance. It is not a harmless decoration
  addon: it adds destructive multiplayer gameplay and significant projectile
  simulation.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-big-cannons),
  [Modrinth release](https://api.modrinth.com/v2/version/bOiDu0LS),
  [jar metadata](https://cdn.modrinth.com/data/GWp4jCJj/versions/bOiDu0LS/createbigcannons-5.11.7%2Bmc.1.21.1.jar),
  [official source](https://github.com/Cannoneers-of-Create/CreateBigCannons),
  [license](https://github.com/Cannoneers-of-Create/CreateBigCannons/blob/0b3e23456f38bac359112d82d6aad1b5430c04d1/LICENSE.md)

## Create: Rolling Tones

- **Artifact:** `rolling_tones_0.2.2`, NeoForge/Minecraft 1.21.1; Modrinth release
  `6QNmBE48`, file `rolling-tones-0.2.2.jar`.
- **Purpose/compatibility:** Client-only terrain-aware rolling and skidding sounds
  for Aeronautics wheels, with optional Create: Tracks support. Jar metadata
  requires Create `[6.0.10,6.1.0)`, Sable `[2.0.0,3.0.0)`, Offroad `>=1.3.0`,
  and SN Assets `>=1.0.0`; Tracks `1.0.1–<1.1.0` is optional. The current pack
  does not contain the required Offroad, SN Assets, or Tracks chain.
- **License:** GPL-3.0-only for code; assets are all-rights-reserved. The source
  repository is public, but asset redistribution terms must be respected.
- **Disposition:** **Hold as an optional client experiment pending dependency
  chain review.** It must stay out of the server archive; first verify the exact
  Offroad/SN Assets versions and then test sound registration, volume/config
  behavior, and Aeronautics wheel/track movement.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-rolling-tones),
  [Modrinth release](https://api.modrinth.com/v2/version/6QNmBE48),
  [jar metadata](https://cdn.modrinth.com/data/eMSbM34C/versions/6QNmBE48/rolling-tones-0.2.2.jar),
  [official source](https://github.com/SnailPerson/Create-Rolling-Tones)

## Aeronautics Wind Sound

- **Artifact:** `1.0.1`, NeoForge/Minecraft 1.21.1; Modrinth release `9p7pjRKb`,
  file `aeronautics_windsound-1.0.1.jar`.
- **Purpose/compatibility:** Adds speed- and shelter-sensitive wind audio while
  riding an Aeronautics vehicle. The jar requires Minecraft 1.21.1, NeoForge, and
  the client-side `aeronautics_bundled` module; the Modrinth release identifies
  Create Aeronautics as the required project. The current pack already contains
  Create Aeronautics `1.3.2`.
- **Licensing:** MIT. No official source repository is exposed in Modrinth
  metadata; retain the official Modrinth artifact and license notice.
- **Disposition:** **Recommend as an optional client experiment.** Keep it out of
  the server-only archive and test seated versus standing riders, sheltered
  attenuation, speed thresholds, config loading, and client behavior on moving
  Aeronautics sub-levels.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aeronautics-wind-sound),
  [Modrinth release](https://api.modrinth.com/v2/version/9p7pjRKb),
  [jar metadata](https://cdn.modrinth.com/data/XU9MYvTx/versions/9p7pjRKb/aeronautics_windsound-1.0.1.jar)

## Batch disposition summary

- **Recommend experimental promotion after testing:** Create Aeronautics: Claims;
  Create Big Cannons after adding/pinning Ritchie's Projectile Library.
- **Optional client experiment:** Aeronautics Wind Sound.
- **Hold for missing dependency chain:** Create: Rolling Tones.
- **Hold pending exact primary artifact/source evidence:** Create AeroFreight;
  Iron's Spells 'n Spellbooks Aeronautics; Create Kinetic Grip; Create
  Aeronautics Shield Generator: Force Field.

The batch found no basis for modifying pack files. The strongest actionable
candidate is Create Aeronautics: Claims because its exact release matches the
current Sable version; Create Big Cannons is technically compatible with the
current Create version but has a required, currently absent projectile-library
dependency and mixed asset licensing.
