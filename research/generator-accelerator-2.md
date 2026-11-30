# Generator Accelerator 2 trial

Owner-requested alpha trial, 2026-11-17. NeoForge 1.21.1 build `2.0.21.259` from [tag v2.0.21.1](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/releases/tag/v2.0.21.1), not the moving dev branch. SHA-256 `b007fd6bad28580b0f9958909997166abb336c995102f77ba3c416863fb1e638`; exact pin, size and SHA-512 in the [Pakku source](w10-pakku-slice/full-source/). PolyForm Shield 1.0.0; private publisher reference, not mirror permission.

## Overlap and controls

Tagged `Takeover.java` uses MixinSquared to cancel selected C2ME (noise, aquifer, structure sampling, surface, ore and chunk I/O), ModernFix (surface/cache) and Lithium (palette serialization) mixins, not whole mods. No confirmed Aether/Deep Aether/Aeronautics structure adapters; that is not proof of incompatibility.

Both archives use global [GA2 config references](../overrides/config/generatoraccelerator2/): `takeOver = false` keeps overlapping paths with the existing mods; read before config load, so restart to change it. `worldgenWarnings = "all"` preserves diagnostics. GPU and biome OpenCL off. Check generated config on the exact archive; test takeover and GPU separately.

## Evidence

- First merged dedicated smoke (6e9d8ca + GA2): Java 21, 99 refs, server MRPACK SHA-256 `4b3d6835b053c20827b7d61ef1da2c379b03fb5cc070f8d8b51dd374613f483a`, Aether loaded, `Done (14.878s)!`; settings persisted and GA2 skipped overlapping hooks.
- [Later rendered client join](ga2-final-client-world-join.md) passed on a different merged snapshot. Neither establishes a benefit, save equivalence or live capacity.
- [#76](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/76) concerns older 2.0.20.255 Lithium/ModernFix behavior; [#93](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/93) and [#100](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/100) do not match this pack.

Compare fresh worlds with/without GA2 across repeated seeds, keeping the rest fixed. Check caves/aquifers, structures, Aether, flight, unload/reload and restart; measure pregen, frontier stalls and heap. Drop the trial if it regresses behavior or offers no worthwhile gain.
