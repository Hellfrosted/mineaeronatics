# Changelog

Versions follow the [Pakku manifest](pakku/full-source/pakku.json). [Archive receipts](docs/release-snapshot.md)

- **Private snapshot (2026-12-15, APT distance fix):** Disabled Adaptive Performance Tweaks' dynamic view and simulation distance features; ServerCore remains the single dynamic owner. Server-only boot showed view-distance flapping eliminated (200 → 2 post-Done changes) and the simulation-distance overlap warning gone. Fresh dedicated server boot verified clean. [Receipt](research/apt-distance-config-2026-12-15.md)

- **Private snapshot (2026-12-15, map cleanup):** Removed Map Atlases 1.21-7.0.1 (user request).
  Its only hard dependency, Moonlight Lib, is retained because eight other mods require it; no
  other library was exclusive to Map Atlases. Fresh dedicated server boot verified clean after
  removal. [Receipt](research/map-atlases-removal-2026-12-15.md)

- **Private snapshot (2026-12-15):** Replaced the Xaero map stack (Xaero's Minimap,
  Xaero's World Map, Create - Xaero's map, Xaero Train Map) with Diorama 0.14.0 on both
  sides (MIT). 3D Maps remains. Fresh and restarted dedicated server boots
  reached `Done`, saved, and stopped cleanly; client join, gameplay, frame pacing, and
  publication gates remain untested. [Receipt](research/diorama-map-2026-12-15.md)

- **0.1.5 (private, 2026-12-13):** Removed Create Aeronautics Lift Patch and every mod whose
  sole purpose is adding Copycats blocks or patching them: Copycats+, Simulated Copycats,
  Copyfoxies, Weightworks, Copycats+ Additions. Forced collateral (hard Copycats
  dependencies): Create: Modular Propellers (aeromodular) and Create MoreFix (hard mixin
  reference). Also removed the minea-connected copycat physics datapack selector.
  Dedicated boot verified clean. Also removed flw-vanillin (its nested Flywheel 1.0.4
  raced Create's 1.0.6 in jarjar resolution and broke simulated/sable on the client) and
  added Create: Easy Schematics 1.0.0 as a client-only pin, and Easy Mob Farm 11.2.0,
  Glow Sticks 7.5.1, Wicked Hands 1.0.0 (+ Easy NPC Core 7.22.2, Easy Model Entities 2.6.0),
  and Create: Engine Engineer 2.9.0 (GitHub). Added the client-only Fresh Animations
  stack: Fresh Animations 1.11.2, All Extensions 1.10.2, and Player Extension 1.1
  resource packs on Entity Model Features 3.3.16 + Entity Texture Features 7.2.9
  (enable all three in-game, Extensions/Player above base), plus TryItOut 0.2.1-beta
  (both sides) and the preserved side-chat pins First-person Model 2.8.0 and
  Bathymetry 1.0.5 (client-only). Also removed LocalizedWeather (user request,
  2026-12-13; Create: Sky stays for world generation).
  [Receipt](research/promotions.md#015-copycat-and-lift-patch-removal)

- **0.1.4 (private, 2026-12-13):** Promoted the 473-row candidate intake index into the
  Pakku source: 424 additional Modrinth pins (600 total), 74 external pins (CurseForge,
  GitHub, FTB maven; 79 total), and the ShipRegistry shim + repacked MagicLib as embedded
  JARs, plus 19 user-requested direct adds. TMRV now ships server-side too, so its `jei`
  provider resolves for rows 363/364/617/665. Combined-set exclusions (boot-tested):
  row 642 (Refined Storage pin conflict), PonderJS + Delivery Required (Flywheel jarjar
  resolution), vbextras, Lightspeed, and others — see the receipt. Dedicated boot,
  restart, and SRTG preset world verified; combined client join not yet verified.
  [Receipt](research/promotions.md#trial-promotion-2026-12-13-014)

- **0.1.3 (private, 2026-12-04):** Promoted the 0.1.2 trial winners and their exact
  dependencies into the Pakku source: 26 candidates plus six dependency pins, and the
  CurseForge More Envelopes pin. Kept Chunksmith, so Chunky and ChunkyBorder stay out.
  [Receipt](research/promotions.md#trial-promotion-2026-12-04)

- **0.1.2 (private, 2026-11-25):** Eight mod updates. Held Sodium 0.8.13 and Flerovium 1.2.0 together after the newer pair failed with Sable's bundled Veil. [Receipt](research/promotions.md#private-pack-upgrade-to-012-2026-11-25)
- **0.1.1 (private, 2026-11-24):** Updated 20 mods and Complementary Reimagined r5.10. Held Sodium after a beta crash. [Receipt](research/promotions.md#private-pack-mod-upgrade-2026-11-24)
- **November 2026 development:** [Pakku replaced Packwiz](pakku/w10-pakku-cutover-20261119.md), with a runnable ZIP built from the server MRPACK. Server-environment mods needed in single-player now ship on both sides. Added [Geology/TFMG and recipe fixes](research/archive/nov-2026-receipts.md#w3-geology-and-tfmg-pin-history), [partial server defaults](defaultconfigs/README.md), and [four W4 trial pins](research/archive/nov-2026-receipts.md#w4-four-candidate-trial-2026-11-17). [Pre-upgrade verification](research/archive/nov-2026-receipts.md)
- **0.1.0 (2026-11-16):** First playable frozen archive: Create/Aeronautics, Aether, EMI, terrain mods, and optional shaders. The frozen artifact and later experimental pins are distinct. [Frozen archive evidence](docs/release-snapshot.md#first-frozen-010)
