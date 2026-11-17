# Candidate audit batch 08

Date: 2026-11-16

Scope: eight unresolved or artifact-identified Create/Aeronautics candidates from
`candidate-audit-ledger-2026-11-16.csv`. These candidates were checked against
the prior batch reports 03–07 and are not covered there. No pack files were
modified.

## Hot's Aerostuff

- **Artifact:** Hot's Aerostuff `1.1.7`, NeoForge/Minecraft 1.21.1; Modrinth
  release `p1qiZ6zk`, file `hotstuff-1.1.7.jar`.
- **Purpose and compatibility:** Adds Aeronautics-oriented blocks and
  components, including link relay, redstone levitite, copycat sails,
  analog torsion spring, and link casings. The release notes specifically
  mention schematicannon, Jade, wildcard-link crash, and copycat fixes.
  Modrinth declares both client and server sides required.
- **Dependencies:** The release declares Create Aeronautics as required.
  The project metadata exposes no source repository.
- **License:** `LicenseRef-All-Rights-Reserved`; redistribution rights are not
  sufficiently clear for the pack baseline.
- **Disposition:** **Hold outside the reproducible baseline pending explicit
  redistribution permission.** It is technically relevant and should be
  re-audited if a clear license is supplied.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/hots-aerostuff),
  [Modrinth release](https://api.modrinth.com/v2/version/p1qiZ6zk).

## Create: Blueprinted

- **Artifact:** Create: Blueprinted `2.2.6+mc1.21.1-neoforge`; Modrinth
  release `NYw719l6`, file `create_blueprinted-2.2.6.jar`.
- **Purpose and compatibility:** Exports Create schematics as PNG images from
  the schematic table. The release notes state that it updates Create:
  Schematic Preview and fixes an Iris/Aeronautics rendering issue. Modrinth
  marks the client side required and server side unsupported.
- **Dependencies:** Requires Create; the release also declares Create:
  Schematic Preview as an embedded dependency. It is not a gameplay/server
  dependency.
- **License/source:** MIT; official source is
  [salem-5/Create-Blueprinted](https://github.com/salem-5/Create-Blueprinted).
- **Disposition:** **Recommend as an optional client utility**, not a server
  manifest entry. Validate rendering with the pack's Iris/shader setup before
  distributing it.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-blueprinted),
  [Modrinth release](https://api.modrinth.com/v2/version/NYw719l6),
  [GitHub source](https://github.com/salem-5/Create-Blueprinted).

## Create Aeronautics: Delivery Required

- **Artifact:** `1.0.2`, NeoForge/Minecraft 1.21.1; Modrinth release
  `NOeDEseI`, file `createdeliveryrequired-1.0.2.jar`.
- **Purpose and compatibility:** Adds buying and selling of items using
  Aeronautics contraptions. The release notes are limited to translations and
  clipboard stack-size changes. Modrinth declares both sides required.
- **Dependencies:** No dependencies are declared in the exact release,
  although the feature description implies Create Aeronautics is a runtime
  prerequisite. This discrepancy must be tested rather than assumed away.
- **License/source:** `LicenseRef-All-Rights-Reserved`; no source repository is
  exposed by Modrinth.
- **Disposition:** **Hold pending dependency and redistribution review.**
  Do not promote solely from the existence of a 1.21.1 artifact; verify
  startup with Create Aeronautics and inspect the market/contract mechanics.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-aeronautics-delivery-required),
  [Modrinth release](https://api.modrinth.com/v2/version/NOeDEseI).

## Aeronautics Camera Sync

- **Artifact:** `1.4.0`, NeoForge/Minecraft 1.21.1; Modrinth release
  `UbgVQ0qd`, file `aero_cam_sync-1.4.0.jar`.
- **Purpose and compatibility:** Adds dynamic camera tilt for Create
  Aeronautics contraptions. The release reworks aiming, adds a public API and
  suppression option, and fixes interaction with throttle-lever rods.
  Modrinth declares client required and server optional.
- **Dependencies:** Requires Sable and optionally integrates with Create
  Aeronautics. The project is therefore client-facing but still coupled to the
  pack's Aeronautics/Sable versions.
- **License/source:** CC-BY-ND-4.0; official source is
  [playsi/Aeronautics-Camera-Sync](https://github.com/playsi/Aeronautics-Camera-Sync).
  The NoDerivatives condition should be preserved in any redistribution.
- **Disposition:** **Recommend as an optional client experiment.** Keep it out
  of the server baseline and test first/third person camera behavior, throttle
  interaction, and API consumers with current Sable/Aeronautics.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/aero_cam_sync),
  [Modrinth release](https://api.modrinth.com/v2/version/UbgVQ0qd),
  [GitHub source](https://github.com/playsi/Aeronautics-Camera-Sync).

## Create: Coasters Simulated

- **Artifact:** `0.1.5`, NeoForge/Minecraft 1.21.1; Modrinth release
  `PGhQoSBq`, file `simulatedcoasters-0.1.5.jar`.
- **Purpose and compatibility:** Adds physics-based rollercoasters with loops
  and jumps. The release includes critical FPS improvements, cart-link
  changes, riveted-sublevel fixes, and a safeguard against extreme track
  placement lag. Modrinth declares both sides required.
- **Dependencies:** Requires Create and Sable. Both are already central to the
  target Create/Aeronautics stack.
- **License/source:** MIT; no source URL is exposed in Modrinth project
  metadata.
- **Disposition:** **Recommend experimental promotion after runtime testing.**
  Test dedicated-server synchronization, long/invalid track placement,
  riveted sublevels, cart snapping, and interaction with Aeronautics moving
  physics objects. Do not treat the performance fixes as proof of stability.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-coasters-simulated),
  [Modrinth release](https://api.modrinth.com/v2/version/PGhQoSBq).

## Create: Aeroworks

- **Artifact:** `1.5.0+mc1.21.1`, NeoForge; Modrinth release `6kk7ruR3`,
  file `aeroworks-1.5.0.jar`.
- **Purpose and compatibility:** Adds Aeronautics controls and modules,
  including gyroscope/joystick-related blocks, control stands, copper and
  dyed steering-wheel variants, and Drive-By-Sable compatibility. Modrinth
  declares both sides required.
- **Dependencies:** Requires Sable and Create Aeronautics.
- **License/source:** `LicenseRef-Create-Aeroworks-License`; no source
  repository is exposed in Modrinth metadata. The custom license must be
  obtained and checked before redistribution.
- **Disposition:** **Hold pending license text and compatibility testing.**
  If redistribution is permitted, test control modules, copycat control
  stands, keybind behavior, and Drive-By-Sable interactions on both client and
  dedicated server.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-aeroworks),
  [Modrinth release](https://api.modrinth.com/v2/version/6kk7ruR3).

## Create Aeronautics x Curios API Compat

- **Artifact:** `2.0`, NeoForge/Minecraft 1.21.1; Modrinth release `mFcxlsvt`,
  file `createaeronauticscurios-neoforge-1.21.1-2.2.jar`.
- **Purpose and compatibility:** Adds full Curios API support to Create
  Aeronautics. The release fixes remote-typewriter escape crashes, keybinding
  initialization hazards, and missing text/sound. Modrinth declares both
  sides required.
- **Dependencies:** Requires Create Aeronautics, Curios API, and Create.
  These are explicit release dependencies.
- **License/source:** `LicenseRef-All-Rights-Reserved`; official source is
  [titammodswa/aeronautics-curios](https://github.com/titammodswa/aeronautics-curios),
  but the artifact's redistribution terms remain unclear.
- **Disposition:** **Hold outside the baseline pending redistribution
  permission.** If cleared, test Curios slot registration, remote typewriter
  mode, keybind initialization, and server/client inventory synchronization.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/create-aeronautics-x-curios-api-compat),
  [Modrinth release](https://api.modrinth.com/v2/version/mFcxlsvt),
  [GitHub source](https://github.com/titammodswa/aeronautics-curios).

## Create: Bits 'n' Tracks Community Edition

- **Artifact:** `3.0.3`, NeoForge/Minecraft 1.21.1; Modrinth release `u76G5vP1`,
  file `bits_n_tracks-3.0.3.jar`.
- **Purpose and compatibility:** Adds flanged cogwheels and working tank tracks
  driven by Sable physics. The release fixes ModernFix creative-tab layout,
  kinetic feedback loops that could crash a server, rotated-object particles,
  wheel/track terrain interaction, and vehicle settling.
- **Dependencies:** Requires Create, Sable, Hot's Aerostuff, and Create:
  Bits 'n' Bobs. This is a substantial dependency chain; Hot's Aerostuff is
  currently held for licensing, so the chain is not presently promotable.
- **License/source:** GPL-3.0-only; official source is
  [Atmerek/bits-n-tracks-ce](https://github.com/Atmerek/bits-n-tracks-ce).
- **Disposition:** **Hold pending the Hot's Aerostuff licensing decision and
  integrated physics testing.** If the dependency chain is cleared, test
  track grip, vehicle settling, kinetic-loop protection, ModernFix
  interaction, and dedicated-server stability.
- **Sources:** [Modrinth project](https://api.modrinth.com/v2/project/bits-n-tracks-ce),
  [Modrinth release](https://api.modrinth.com/v2/version/u76G5vP1),
  [GitHub source](https://github.com/Atmerek/bits-n-tracks-ce).

## Batch disposition summary

- **Optional client candidates:** Create: Blueprinted; Aeronautics Camera Sync.
- **Promising but runtime-gated:** Create: Coasters Simulated.
- **Held for licensing/redistribution:** Hot's Aerostuff; Create Aeronautics:
  Delivery Required; Create: Aeroworks; Create Aeronautics x Curios API Compat.
- **Blocked by dependency-chain licensing plus runtime risk:** Create: Bits 'n'
  Tracks Community Edition.

