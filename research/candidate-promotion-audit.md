# Candidate promotion audit

**Snapshot:** 2026-11-16  
**Target:** Minecraft 1.21.1, NeoForge 21.1.266  
**Scope:** Deep Seas, Compact Controls, and Tilting Controls. Findings are based on official Modrinth version/project APIs, the authors' project/source pages, and the official CurseForge listing. Following the audit, Deep Seas 3.4.8 and Tilting Controls 0.9.0 were staged in the Packwiz manifest as experimental trials; neither is runtime-approved.

## Recommendation

**Stage Deep Seas 3.4.8 as the marine trial and Tilting Controls 0.9.0 as the first control trial.** Both exact Modrinth artifacts match Minecraft 1.21.1 / NeoForge and have direct CDN URLs and SHA-512 values accepted by the existing builder; their required core mods are already pinned. Deep Seas remains a beta and its jar could not be tied to the latest inspected source commit. Tilting Controls is a release, but the inspected source predates that binary and the source/license correspondence remains open. Their promotion is for controlled testing only, not gameplay or release approval.

Both staged entries are active in every generated client/server archive because the builder does not support optional mods. For attributable evaluation, use separate disposable instances or manifest variants: test Deep Seas marine systems separately, then compare Tilting Controls against base controls. Do **not** add Compact Controls in the same control trial; defer **Compact Controls 1.0-pre-release** as a separate alternative if a compact-control/engine package is still wanted. None of the three has runtime approval here.

| Candidate | Exact current target artifact | Stage as experimental trial? | Runtime / release approval |
| --- | --- | --- | --- |
| Create Deep Seas | 3.4.8 beta, NeoForge 1.21.1, both sides | **Yes; recommended first, alone** | **No** — beta; recent critical fixes; no pack test; ARR distribution terms need review |
| Create: Tilting Controls | 0.9.0 release, NeoForge 1.21.1, both sides | **Yes; suitable next isolated control trial** | **No** — no runtime/balance test; source lags release and does not include an MIT license file |
| Create Aeronautics: Compact Controls | 1.0-pre-release beta, NeoForge 1.21.1, both sides | **Yes, but defer until isolated trial** | **No** — pre-release, no source or issue link, and its page says some textures derive from Create/Simulated |

## Pack and dependency fit

The current pack pins Create 6.0.10, Create Aeronautics 1.3.2, Sable 2.0.6, and client-only Sodium 0.8.13. Their current Packwiz metadata is in `pack/mods/create.pw.toml`, `pack/mods/create-aeronautics.pw.toml`, `pack/mods/sable.pw.toml`, and `pack/mods/sodium.pw.toml`. The builder accepts direct Modrinth CDN URLs with SHA-512 and rejects optional mods; therefore the three artifacts below satisfy the download-format constraint, but the controls comparison must not be represented as optional toggles in the same archive.

- **Deep Seas 3.4.8:** Modrinth's exact version record marks Create, Create Aeronautics, Sable, and Sodium as required; Fusion is marked embedded and should not be separately added on that basis. Iris & Oculus Flywheel Compat is optional. The project README also describes Create, Create Aeronautics, and Sable as dependencies. The upstream 3.0.0 release notes state minimums of Aeronautics 1.3.2+, Simulated 1.3.0+, Sable 2.0.3+, and Sodium 0.8.12+ (client); the existing Aeronautics, Sable, and Sodium pins satisfy those stated minimums, and Create 6.0.10 is already in the pack. The 3.4.8 API record does not give dependency version ranges. Sodium remains client-only; do not change its side based on the project-level required relation. The optional shader compatibility mods are not prerequisites for a no-shader trial.
- **Tilting Controls 0.9.0:** Modrinth records Create, Create Aeronautics, and Sable as required. These are all already pinned in the pack. Its version record says client and server. CurseForge's official dependencies page also names these three required projects.
- **Compact Controls 1.0-pre-release:** The latest version record lists no dependencies. Its project page describes joystick/steering/redstone-link blocks, an invisible control surface, and a small airplane engine for simulated contraptions, but there is no source/issues link to verify its actual dependency ranges or class references. The current core stack is present, but compatibility with its exact binary remains unverified. Its version record says client and server.

Modrinth's side declarations for each artifact are `client_and_server`; the pack entry should therefore be `side = "both"` if promoted after review. This declaration is not evidence that either environment boots successfully.

## Exact artifacts and release metadata

### Create Deep Seas 3.4.8 beta

- [Exact Modrinth version page](https://modrinth.com/mod/create-deep-seas/version/ZL3n46XL) · [version API record](https://api.modrinth.com/v2/version/ZL3n46XL)
- Modrinth project ID `mva5q4qZ`; version ID `ZL3n46XL`; published 2026-11-13; version type **beta**; Minecraft 1.21.1; NeoForge; both sides.
- File: `create_submarine-3.4.8.jar` (12,435,647 bytes)
- Direct URL: `https://cdn.modrinth.com/data/mva5q4qZ/versions/ZL3n46XL/create_submarine-3.4.8.jar`
- SHA-512: `5e573aee265da263ddf183dc809c5ccb4fdd2b9d66663ba1edde17df8152ee3cae65d7c89f756282bdf4bdce4d87c607df8eeccd20354a069aef95ca3ee2e6c7`
- Recent fixes in 3.4.8 address server freezes when a ship reaches an absurd position, boat-engine rocking, cable length behavior, and waterlogged blocks left after draining a decompression chamber. These are useful corrections but also show the system is actively changing; do not infer stability from a latest release label (it is explicitly beta).
- [Author source repository](https://github.com/MaxCreateMC/Create-Deep-Seas) reports an ARR license. Its [LICENSE](https://github.com/MaxCreateMC/Create-Deep-Seas/blob/main/LICENSE) allows personal, non-commercial use of compiled unmodified releases obtained from an approved official channel, while reserving redistribution and modification rights absent written permission. Modrinth labels the project ARR; CurseForge also labels it All Rights Reserved and lists the 3.4.8 NeoForge 1.21.1 file. The pack references the official Modrinth file rather than bundling the jar, but this does not establish permission for public pack distribution; retain the existing distribution review gate.
- **Source/release match risk:** the inspected source repository's latest main-branch activity was 2026-11-04, while the exact 3.4.8 Modrinth artifact was published 2026-11-13. I found no exact 3.4.8 source tag/release establishing that the inspected source corresponds to this jar. Prior source notes about hull/boat work remain code-review leads, not verified properties of this binary.

### Create: Tilting Controls 0.9.0

- [Exact Modrinth version page](https://modrinth.com/mod/create-tilting-controls/version/JA0tWO5a) · [version API record](https://api.modrinth.com/v2/version/JA0tWO5a)
- Modrinth project ID `Q6i1uFzc`; version ID `JA0tWO5a`; published 2026-10-09; version type **release**; Minecraft 1.21.1; NeoForge; both sides.
- File: `create_tilting_control-0.9.0.jar` (5,845,684 bytes)
- Direct URL: `https://cdn.modrinth.com/data/Q6i1uFzc/versions/JA0tWO5a/create_tilting_control-0.9.0.jar`
- SHA-512: `fb6f86fc5bdab6202f6b67804fd76f9710a0aeb4c8aa2c6f3871a79657bb573fff3b4e0cff8df15ac163965d50fcb9e294d32969e5e2b254dbc5e0d9e9589f15`
- **Correction to prior notes:** this is not CurseForge-only. Modrinth has a listed 0.9.0 artifact at a direct Modrinth CDN URL, so it satisfies the current builder's source/format restriction. The [official CurseForge file page](https://www.curseforge.com/minecraft/mc-mods/create-tilting-controls/files/9103696) independently lists the same filename/version for NeoForge 1.21.1 (file ID `9103696`, 5.6 MB), and its [dependencies page](https://www.curseforge.com/minecraft/mc-mods/create-tilting-controls/relations/dependencies) lists Create, Create Aeronautics, and Sable as required. Do not use the Curse Maven coordinate when a direct Modrinth artifact is available.
- The 0.9.0 changelog adds drive-by-wire support to Tilting Propeller Bearing, Gimbal Propeller Bearing, and Advanced Transmission, but explicitly says Tilting Swivel Bearing could not be made compatible yet. The [author-linked source repository](https://github.com/DArtifact/create-tilting-control-bearing) currently exposes six commits and its latest source commit is the 0.8 tag from 2026-08-18, before the 0.9.0 publication. Its root contains `TEMPLATE_LICENSE.txt` but no `LICENSE` file; Modrinth and CurseForge both label the project MIT, but the inspected repository does not corroborate an MIT notice for the exact 0.9.0 binary. Treat source/license-to-binary correspondence and notices as open distribution checks. Current source availability is a positive over Compact Controls, but it is not source for the artifact being trialed.

### Create Aeronautics: Compact Controls 1.0-pre-release

- [Exact Modrinth version page](https://modrinth.com/mod/create-aeronautics-compact-controls/version/o6WSuJTg) · [version API record](https://api.modrinth.com/v2/version/o6WSuJTg) · [project API record](https://api.modrinth.com/v2/project/Se3H3xEe)
- Modrinth project ID `Se3H3xEe`; version ID `o6WSuJTg`; published 2026-09-13; version type **beta**; Minecraft 1.21.1; NeoForge; both sides.
- File: `aerocompact-1.0-pre-release.jar` (313,851 bytes)
- Direct URL: `https://cdn.modrinth.com/data/Se3H3xEe/versions/o6WSuJTg/aerocompact-1.0-pre-release.jar`
- SHA-512: `7d12b68b134b00420fa991243d0b1c016f26fd54a626a60d6ab73af620b4e66921e4838399d725bc96328d82bd2cb3d93713524c5a6606e8ae8b254fc2725989`
- Modrinth project metadata reports MIT, but `source_url` and `issues_url` are null. The project description credits the author for code/models and says textures include parts derived from Create and Simulated textures. The upstream [Simulated license](https://github.com/Creators-of-Aeronautics/Simulated-Project/blob/main/LICENSE.md) separates MIT code from All-Rights-Reserved assets; the source of Compact Controls' derived portions and any permission/notice terms are not verifiable from its listing. This is not a finding that its MIT project label is invalid; it is a reason not to treat the label alone as a complete public-distribution review.
- It adds four blocks at once: joystick, steering column, invisible control surface, and small fuel-powered engine. That bundles accessibility/control improvements with possible propulsion and construction compression. Review recipes, engine thrust/fuel, control mappings, and progression separately; a load test alone cannot approve balance.

## Trial gates before runtime approval

For Deep Seas, test on a backed-up disposable world with matching client and dedicated server, first without shaders and then in a separate Iris/shader pass. Check server and client boot/join, a simple boat, an oxygenated submarine, ballast/trim/depth control, hull breach/flooding/repair, decompression chamber drain with partial blocks, chunk unload/reload, ship removal, and stop/restart. Record logs and server tick/heap/frame-time behavior with multiple mixed boats/submarines; do not extrapolate from a single ship. The 3.4.8 change list makes absurd-position recovery and engine stability particularly relevant. Re-test after any dependency update.

For controls, start with one add-on per isolated trial using identical baseline vehicles and recipes. Measure control usability, thrust/speed, flight stability, redstone/drive-by-wire behavior, item/recipe cost, and dedicated-server interaction; verify keyboard conflicts and multiplayer input. In particular, test Tilting Controls 0.9's swivel-bearing limitation and its optional per-block redstone input setting. For Compact Controls, do not count on the small engine or invisible surface as balanced until their recipes and capabilities have been checked in EMI and play.

A successfully built archive, matching SHA-512, clean startup, or feature registration would establish only a technical staging gate. Runtime approval requires the tests above; public distribution additionally requires the outstanding license/asset and platform review. The current research ledger's ship trial gates in [`research/flight.md`](flight.md) remain applicable.

## Sources and evidence limits

Primary artifact evidence is linked inline to each Modrinth version API record, which provides the exact loader/game version, environment, dependencies, CDN URL, file size, and SHA-512. First-party listing evidence is linked to the corresponding Modrinth pages and, for Tilting Controls and Deep Seas, official CurseForge pages. Source/license observations link to author repositories and the named upstream license. The Packwiz-side requirements cited above were read from the manifest metadata and `docs/building.md`. The research itself made no manifest changes; the later staging is recorded in the trial metadata and evaluation ledger.

No candidate jar was installed, launched, or benchmarked as part of this research or staging change. Hashes above are publisher-provided Modrinth API values, not locally recomputed digests. Staging is not runtime certification or legal advice; the gameplay, performance, and distribution gates in this report remain open.
