# Candidate audit batch 13

Date: 2026-11-16  
Scope: the next ten inventory candidates after batch 12, reviewed individually in inventory order. Sources were limited to Modrinth project/version APIs, Modrinth artifact metadata, official repositories/READMEs/issues, and license files or embedded metadata. No pack contents were changed.

## Disposition summary

- **Runtime-gated recommendation:** Create: Blueprinted; Create: Coasters Simulated; Coasters: Engineered (only as a paired disposable experiment); Create: Bits 'n' Tracks Community Edition.
- **Hold:** Hot's Aerostuff; Create Aeronautics: Delivery Required; Aeronautics Camera Sync; Create: Aeroworks; Create Aeronautics x Curios API Compat.
- **Hold from baseline pending reproduction:** Create: Aero Cables. A prior note reports invalid recipes and unknown registry references, but the cited batch 12 audit contains no Aero Cables test evidence and no supporting log is retained here.

## 1. Hot's Aerostuff (`hots-aerostuff`)

- **Exact 1.21.1 NeoForge artifact:** Modrinth project `UFCtLrRv`, version `p1qiZ6zk` / `1.1.7`, `hotstuff-1.1.7.jar`; SHA-512 `9bfaa27a2640a6d183470ce61b8cb931302fc4da3e928d81a71eab1752b69eb5e4803f2c9477b96013602d44a195d359f646c310b4692eb0badfda371933856d`.
- **Evidence:** Modrinth identifies the project as an Aeronautics addon and marks it **All Rights Reserved**; there is no source or issue URL in the project metadata. The release targets Minecraft 1.21.1/NeoForge and requires Create Aeronautics (`oWaK0Q19`). Embedded metadata also says All Rights Reserved and declares Create/Sable.
- **Fit/dependencies:** The levitite, sails, torsion spring, and link-casing additions fit Aeronautics, but the absence of source and redistribution permission prevents pack adoption. Dependency identity is not fully represented by the newest release metadata.
- **Disposition:** **Hold.**
- **Recommendation:** Do not distribute or add to the baseline unless the author publishes a matching source/license permission and the exact Create/Sable dependency matrix is verified.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/UFCtLrRv), [version API](https://api.modrinth.com/v2/version/p1qiZ6zk), [artifact](https://cdn.modrinth.com/data/UFCtLrRv/versions/p1qiZ6zk/hotstuff-1.1.7.jar).

## 2. Create: Blueprinted (`create-blueprinted`)

- **Exact artifact:** Project `nJM6buSc`, version `NYw719l6` / `2.2.6+mc1.21.1-neoforge`, `create_blueprinted-2.2.6.jar`; SHA-512 `58d7987f3036d9cf1929b44766374a8dd72f59ff6f1093b9c98c5ccdc36b6acda62d3f0aa80caca029f90da88c05b6623f6a41e217376cdbfeb40aeb688764af`.
- **Evidence:** MIT project with official source `salem-5/Create-Blueprinted`. The README documents high-resolution schematic-to-PNG export, orientation, fluids, background processing, and an embedded MIT Create: Schematic Preview dependency. The version targets 1.21.1 NeoForge and requires Create; Modrinth marks the preview dependency embedded.
- **Fit/dependencies:** Strong pack fit for documenting and sharing Aeronautics/Create builds; it is primarily client/UI/export functionality and does not add worldgen or server load. Export/share commands write schematic images, so multiplayer permissions and disk behavior still need testing.
- **Disposition:** **Recommend runtime-gated client/server experiment.**
- **Recommendation:** Test schematic rendering for large moving-vehicle builds, 8192px limits, fluids, resource reloads, dedicated-server join, and output-directory permissions before promotion.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/nJM6buSc), [version API](https://api.modrinth.com/v2/version/NYw719l6), [official README](https://github.com/salem-5/Create-Blueprinted), [artifact](https://cdn.modrinth.com/data/nJM6buSc/versions/NYw719l6/create_blueprinted-2.2.6.jar).

## 3. Create Aeronautics: Delivery Required (`create-aeronautics-delivery-required`)

- **Exact artifact:** Project `hSTW3jx7`, version `NOeDEseI` / `1.0.2`, `createdeliveryrequired-1.0.2.jar`; SHA-512 `2a19b78b3f6f12d3e7f60892eefaf853af75e51b68e08f6d3d3067e46ef46e252a975f0e37e55e1834727e17ba1da0f515b397561cbfef8a4c6cfa57bd0c4963`.
- **Evidence:** Modrinth describes contract delivery using Aeronautics contraptions. The project and embedded metadata say **All Rights Reserved**, with no official source repository. The newest release declares no dependencies despite the feature description and older release metadata naming Numismatics, LDLib, KubeJS, Ponder for KubeJS, Create Aeronautics, and other integrations.
- **Fit/dependencies:** The contract/currency loop is relevant, but the dependency declaration change and closed artifact make exact reproducibility and compatibility uncertain. It also introduces economy/progression and moving-contraption interaction that require gameplay testing.
- **Disposition:** **Hold.**
- **Recommendation:** Do not baseline. Revisit only after source/license clearance and a version-matched dependency manifest; then test contract persistence, currency balance, failed deliveries, chunk unload, and multiplayer permissions.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/hSTW3jx7), [version API](https://api.modrinth.com/v2/version/NOeDEseI), [artifact](https://cdn.modrinth.com/data/hSTW3jx7/versions/NOeDEseI/createdeliveryrequired-1.0.2.jar).

## 4. Aeronautics Camera Sync (`aeronautics-camera-sync`)

- **Exact artifact:** Project `ZGxtWu73`, version `UbgVQ0qd` / `1.4.0`, `aero_cam_sync-1.4.0.jar`; SHA-512 `0af37dcf2d90c262858d07861243c0800a2aa72254a18eacf093de9a07cdaa5a51f9cfd9ca5f32a7efccf9a0936cfcda0ee9fbbb252b00377db21a3af6dffb4b`.
- **Evidence:** Official source README says it rotates the camera with Sable structures, supports client-only visual tilt or synchronized client/server aiming, and provides item blacklists and compatibility diagnostics. Modrinth project license is CC-BY-ND-4.0; embedded jar metadata says MIT, a material license conflict. The release requires Sable and optionally Create Aeronautics; project source is `playsi/Aeronautics-Camera-Sync`.
- **Fit/dependencies:** Excellent Aeronautics UX fit, but synchronized look/throw/ray behavior is a high-impact interaction surface. The license mismatch must be resolved before redistribution.
- **Disposition:** **Hold pending license reconciliation and runtime test.**
- **Recommendation:** Confirm the governing license with the author; then test flight banking, potato cannon/buckets/projectiles, Create goggles, client-only/server-client modes, blacklists, and mixed-client multiplayer.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/ZGxtWu73), [version API](https://api.modrinth.com/v2/version/UbgVQ0qd), [official README](https://github.com/playsi/Aeronautics-Camera-Sync/blob/master/README.md), [artifact](https://cdn.modrinth.com/data/ZGxtWu73/versions/UbgVQ0qd/aero_cam_sync-1.4.0.jar).

## 5. Create: Coasters Simulated (`create-coasters-simulated`)

- **Exact artifact:** Project `W1ZUfWdr`, version `PGhQoSBq` / `0.1.5`, `simulatedcoasters-0.1.5.jar`; SHA-512 `1fd31aaac63755e7cdf76de1498e9c0e38973977e66aaf49e380774ec30a1b09834f1c44e3e9ccc965403d440e4cafc46bce42f83307979bf790b6689d3cfb1f`.
- **Evidence:** Modrinth marks it MIT and targets Minecraft 1.21.1 NeoForge. The project README describes loops, inversions, jumps, chain lifts, and simulated coaster physics. The exact release requires Create and Sable; no source URL is exposed in project metadata.
- **Fit/dependencies:** Strong optional Create/Aeronautics entertainment fit, but physics entities/rails and Sable moving structures are a new runtime subsystem with likely chunk, collision, and synchronization cost.
- **Disposition:** **Recommend only as a disposable runtime-gated experiment; not baseline-ready.**
- **Recommendation:** Test coaster save/load, loops/jumps, chunk borders/unload, collisions, passengers, contraption interaction, and dedicated-server performance before pairing with Coasters: Engineered.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/W1ZUfWdr), [version API](https://api.modrinth.com/v2/version/PGhQoSBq), [project README](https://modrinth.com/mod/create-coasters-simulated), [artifact](https://cdn.modrinth.com/data/W1ZUfWdr/versions/PGhQoSBq/simulatedcoasters-0.1.5.jar).

## 6. Coasters: Engineered (`coasters-engineered`)

- **Exact artifact:** Project `guKf87OB`, version `pzBMM4ER` / `1.1.1`, `coastersengineered-1.21.1-1.1.1.jar`; SHA-512 `437633b806a579fbceec72894ebaacd151b77da0f6b951a957316171c199f67310bc270c4b0206566a4cb4ed7fd2968704d4f3c63922ae6ff5ea095978e64a80`.
- **Evidence:** Modrinth marks it MIT and identifies it as a NeoForge 1.21.1 addon for Coasters Simulated. Its project description/README names linear motors, controller, observer, and splashdown scoop. The exact release requires Coasters Simulated and Create; no source URL is exposed.
- **Fit/dependencies:** Useful only with the parent coaster system; linear motors add force/braking behavior and therefore multiply the physics/runtime risk.
- **Disposition:** **Recommend only as a paired disposable experiment with Coasters Simulated.**
- **Recommendation:** Do not add independently. Test motor acceleration/braking, control permissions, redstone behavior, derailment/collision, chunk unload, and server tick cost after the parent mod is stable.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/guKf87OB), [version API](https://api.modrinth.com/v2/version/pzBMM4ER), [project page](https://modrinth.com/mod/coasters-engineered), [artifact](https://cdn.modrinth.com/data/guKf87OB/versions/pzBMM4ER/coastersengineered-1.21.1-1.1.1.jar).

## 7. Create: Aeroworks (`create-aeroworks`)

- **Exact artifact:** Project `P26k79kP`, version `6kk7ruR3` / `1.5.0+mc1.21.1`, `aeroworks-1.5.0.jar`; SHA-512 `d79435aaf9c8d8697d1cb5a95b2189ab00ac1387dcbcdc0fbd701a25a22678eba2107e55b8da47bf0089282280ee2b3ff36418d9d7bda744b210d5fa5f4ca697`.
- **Evidence:** Modrinth describes gyroscope and joystick blocks for Create Aeronautics. The release targets 1.21.1 NeoForge and requires Sable and Create Aeronautics. Embedded metadata says `MIT (code), All Rights Reserved (assets)`; the project points to a separate Aeroworks license repository but exposes no source URL.
- **Fit/dependencies:** Directly relevant to steering/flight controls, but the asset restriction blocks normal pack redistribution and the control blocks need physics/multiplayer validation.
- **Disposition:** **Hold.**
- **Recommendation:** Obtain explicit asset redistribution terms and a source/release mapping first; only then test joystick/gyroscope authority, orientation limits, redstone/input behavior, and ship save/load.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/P26k79kP), [version API](https://api.modrinth.com/v2/version/6kk7ruR3), [project README](https://modrinth.com/mod/create-aeroworks), [license reference](https://github.com/aeroworks-hangar/aeroworks-license/blob/main/LICENSE.md), [artifact](https://cdn.modrinth.com/data/P26k79kP/versions/6kk7ruR3/aeroworks-1.5.0.jar).

## 8. Create Aeronautics x Curios API Compat (`create-aeronautics-x-curios-api-compat`)

- **Exact artifact:** Project `XdeUdp2p`, version `mFcxlsvt` / `2.0`, file `createaeronauticscurios-neoforge-1.21.1-2.2.jar`; SHA-512 `b1ef38a5e9492f7b9295d8d2c4535e74e058d6c4b96fbfc8a5d8f37039f39a220e5ec162754b90ec8f2245a82c6b3ec726e6e706e0f11149ffd620ba69861f98`.
- **Evidence:** Modrinth marks the project and embedded metadata All Rights Reserved. It requires Curios, Create, and Create Aeronautics. The project source URL is `titammodswa/aeronautics-curios`, but the release version (`2.0`) conflicts with the jar filename (`2.2`), weakening artifact provenance. The README says it adds Curios slots for Aviator Goggles and Linked Typewriter.
- **Fit/dependencies:** The slot integration is useful for Aeronautics ergonomics, but the license restriction and release/filename mismatch are unacceptable for a reproducible baseline.
- **Disposition:** **Hold pending provenance and redistribution clearance.**
- **Recommendation:** Require a matching tagged source release, exact version metadata, and explicit permission; then test Curios slot behavior, keybinds, linked redstone, goggles, death/respawn, and client/server mismatch.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/XdeUdp2p), [version API](https://api.modrinth.com/v2/version/mFcxlsvt), [official source](https://github.com/titammodswa/aeronautics-curios), [artifact](https://cdn.modrinth.com/data/XdeUdp2p/versions/mFcxlsvt/createaeronauticscurios-neoforge-1.21.1-2.2.jar).

## 9. Create: Bits 'n' Tracks Community Edition (`bits-n-tracks-ce`)

- **Exact artifact:** Project `g9koB07q`, version `u76G5vP1` / `3.0.3`, `bits_n_tracks-3.0.3.jar`; SHA-512 `a0c67782bb86dafb5b49485383687b4aed9c535f801ab4ee39a0a16edb5d81a6ecb76dc01017121d2597528dd53926d0fce229674260a0e12c5ae044c1e92432`.
- **Evidence:** Official README/source (`Atmerek/bits-n-tracks-ce`) states Minecraft 1.21.1 with NeoForge >=21.1.228, Create >=6.0.10, Sable 2.0.x, Create: Bits 'n' Bobs >=2.3.5, and Create Aeronautics >=1.3.1. It documents flanged cogwheels, belts/treads, suspension, routing, and terrain grip. Modrinth and embedded metadata identify GPL-3.0-only; a sources jar is supplied.
- **Fit/dependencies:** Excellent Aeronautics/Sable vehicle fit and unusually strong primary-source evidence, but it adds collision-heavy tracked vehicles and a broad dependency chain including Bits 'n' Bobs. GPL distribution obligations must be respected.
- **Disposition:** **Recommend runtime-gated experiment, not immediate baseline promotion.**
- **Recommendation:** Pin the exact dependency set, then test track assembly, suspension, terrain grip, wide wheels, brakes, chunk unload/save, collision with players/contraptions, and server tick cost. Preserve GPL notices/source availability if distributed.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/g9koB07q), [version API](https://api.modrinth.com/v2/version/u76G5vP1), [official README/source](https://github.com/Atmerek/bits-n-tracks-ce), [license](https://github.com/Atmerek/bits-n-tracks-ce/blob/main/LICENSE), [artifact](https://cdn.modrinth.com/data/g9koB07q/versions/u76G5vP1/bits_n_tracks-3.0.3.jar).

## 10. Create: Aero Cables (`create-aero-cables`)

- **Exact artifact:** Project `AHTfty0S`, version `Wn81ihHo` / `1.21-0.4.0`, `aerocables-0.4.0.jar`; SHA-512 `3c4fc5ef77ca99c34b97a9249b4e5def572d9d9314c75b9a4105950486900582c2f2e1919f829e13de6231b5a8f2d885f6425de61aa93c892c9212addb2c2310`.
- **Evidence:** MIT project with official source `tom5454/AeroCables`. README describes FE, Applied Energistics, Refined Storage, and CC:Tweaked cables wrapped around ropes. The exact release targets 1.21.1 NeoForge and requires Create Aeronautics and Create, with optional integration dependencies.
- **Fit/dependencies:** Conceptually strong logistics fit and a cleaner license/source story than many candidates. A prior runtime note reports invalid recipes and unknown `aerocables:ae_cable` / `aerocables:rs_cable` registry references, but its cited batch 12 audit has no Aero Cables result and no supporting log is retained in the reviewed evidence. Treat the failure as unverified.
- **Disposition:** **Hold from the current baseline pending reproduction.**
- **Recommendation:** Reproduce the reported errors with the exact artifact in an isolated server, retain the full log, and verify current upstream status. If the errors are confirmed, require a fixed/new verified artifact, a clean dedicated-server boot, and cable transfer tests before reconsideration.
- **Primary sources:** [project API](https://api.modrinth.com/v2/project/AHTfty0S), [version API](https://api.modrinth.com/v2/version/Wn81ihHo), [official README/source](https://github.com/tom5454/AeroCables), [issues](https://github.com/tom5454/AeroCables/issues), [artifact](https://cdn.modrinth.com/data/AHTfty0S/versions/Wn81ihHo/aerocables-0.4.0.jar).

## Batch conclusion

The strongest candidates are Blueprinted (low-risk schematic UX) and Bits 'n' Tracks CE (excellent source/dependency evidence with substantial physics risk). Coasters and its Engineered companion are worthwhile only in a disposable paired experiment. The remaining candidates are held for licensing/provenance or dependency clarity. Aero Cables remains out of the baseline until its reported runtime failure is reproduced and documented. No pack contents were modified.
