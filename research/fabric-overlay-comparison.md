# Tectonic overlay and dedicated startup warnings — 2026-11-16–17

Tectonic 3.0.28 (JAR SHA-256 `cf188c70e7dd94f6e3a81cef9fe99f1151f13217809f7576aaedb0c3e6547ae1`) ships both `fabric:overlays` and `neoforge:overlays`. With Forgified Fabric API 0.116.15+2.3.6 and Do a Barrel Roll 3.7.3, the Fabric parser rejects the NeoForge-specific `tectonic:config` condition. The root Tectonic datapack still loads; overlay selection and terrain parity are not established.

| Dedicated comparison | Observed result |
| --- | --- |
| [Original](../server-baseline/evidence/current-full-pack-boot.log) | `Couldn't load fabric:overlays metadata`, unknown `tectonic:config`. |
| [Remove both](../server-baseline/evidence/no-fabric-server-comparison.log) | `Done (18.537s)`, warning absent; not a single-variable test. |
| [Remove only Fabric API](../server-baseline/evidence/tectonic-barrel-no-fabric.log) | Mandatory `fabric_api` missing, no `Done` despite exit 0. |
| [Remove only Barrel Roll](../server-baseline/evidence/tectonic-fabric-no-barrel.log) | `Done (13.293s)`, warning persists. |

[Tectonic #377](https://github.com/Apollounknowndev/tectonic/issues/377) calls the matching warning harmless on a different version/loader; [#482](https://github.com/Apollounknowndev/tectonic/issues/482) reports it with Forgified API on NeoForge. Treat the log as informational, not proof of terrain behavior. [Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) says omitting its server half loses other players' roll visuals; no side change tested in multiplayer. [Later A/B terrain results](w2-performance-benchmark-20261117.md#terrain-comparison)

- **C2ME 0.4.0-alpha.0.124:** nested `c2me_client_uncapvd` declares `clientSideOnly=true`, deps `side="CLIENT"`; dedicated scanning logs absent `Options`/`LevelRenderer`. Boots completed, no exact maintainer disposition found for either this or the separate `getBuryContribution` static-binding warning.
- **Lithium 0.15.4 / ModernFix 5.27.27:** older logs show `SortedArraySet.removeIf` overwrite conflicts; the [corrected-path server](current-expanded-server-test.md) logs separate `getTemperature` conflicts. [Lithium #698](https://github.com/CaffeineMC/lithium/issues/698) closed will-not-fix for `removeIf` on 0.15.1/5.25.1 with reverse order. Related, not exact-version clearance; no matching `getTemperature` disposition or local behavior test.
