# Candidate audit batch 01

This is the first substantive candidate-by-candidate audit, beyond the source-reachability sweep.

| Candidate | Evidence-based disposition |
| --- | --- |
| AutoModpack | Rejected for this pack's distribution model. Packwiz/Modrinth/CurseForge distribution already supplies the pack; runtime synchronization is intentionally not delegated to an in-game downloader. |
| Create Loconautics | Held for focused overlap testing. It is an Aeronautics-adjacent content candidate, but the available CurseForge artifact/dependency evidence was not accessible from this environment. |
| Create Deep Seas | Experimental inclusion. Exact NeoForge artifact and declared Create/Aeronautics/Sable/Sodium relationships were checked; runtime/performance and redistribution review remain open. |
| SSRD | Still pending required-library resolution and a Distant Horizons/Voxy test. It is a render-distance extension for Sable physics objects, not a backup or storage mod. |
| Chunksmith | Experimental server inclusion for pre-generation/LOD transfer; no required dependencies listed in the exact version record. |
| C2ME NeoForge | Experimental server inclusion. The pinned artifact is explicitly alpha; it needs dedicated-server stability testing with Sable/Create. |
| Fast Async Backups | Experimental server inclusion. The exact artifact is the single `worldbackup` mod, with async copy/zip, lock retries and rotation; “Simple Backups” is only its version display name. |
| The Aether | Required base dependency for Deep Aether and already present in the manifest. |
| Deep Aether | Included based on the user's actual 1.21.1 boot log; declared version range remains a risk, not an automatic veto. |
| Aether: Basic Ores | Rejected: ARR material plus broken Create 6 recipe keys in the exact artifact. |
| AllTheLeaks | Pending CurseForge artifact/source review; no rejection inferred from blocked page access. |
| Create: Bits 'n' Bobs | Pending CurseForge artifact/source review; candidate is also named as a target of the Aeronautics Compatibility mod. |
| Comforts | Experimental inclusion; exact NeoForge artifact has no required dependencies in its version record. |
| Create Aeronautics: Compatibility | Added. Exact release 1.1.3 requires Sable and documents fixes for Etched, storage drawers, camera and other mods relevant to this pack. |
| Another Furniture | Pending CurseForge artifact/source review; compatibility candidate is specifically covered by Aeronautics Compatibility. |
| Etched | Experimental inclusion; exact NeoForge artifact, with Sophisticated Core integration optional. |
| CC: Tweaked | Added as the dependency and platform for Avionics/CCBR; exact 1.21.1 NeoForge artifact is beta. |
| Create: Avionics | Added as an alpha experimental candidate. Exact release requires CC: Tweaked, Create and Sable and adds ComputerCraft peripherals for Aeronautics ships. |
| Create: CCBR | Held, not added: the exact pinned release notes explicitly label version 1.2.1 “BROKEN.” |
| Create: Pattern Schematics | Added. Exact release is a listed NeoForge 1.21.1 artifact requiring Create. |
| Functional Storage Create Aero | Added. Exact beta artifact requires Functional Storage and Create; optional Sable/Aeronautics integration is relevant to the pack. |
