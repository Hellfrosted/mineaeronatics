# mineaero-core

Pack-compat core mod for the Mineaero NeoForge 1.21.1 pack. Built with ModDevGradle
(`net.neoforged.moddev`), NeoForge 21.1.266, Parchment 2024.11.17 mappings, Java 21.
Build: `./gradlew build`. License: LGPL-3.0-or-later (module metadata matches the repository
root README/LICENSE).

## Behavior

- **Structure distance gradient:** vanilla/modded placement uses a uniform random-spread grid,
  while the pack stacks ~30 structure mods. `StructurePlacementMixin` gates
  `StructurePlacement.isStructureChunk` with a smoothstep ramp over distance from world origin
  (0,0): `surface_floor` (default 0.25) at/below `ramp_start_blocks` (default 1000), rising
  smoothly to 1.0 at `ramp_end_blocks` (default 15000), multiplied by `global_density_scale`
  (default 1.0) and by `underground_multiplier` (default 0.7) for structure sets listed in
  `underground_structure_sets`. Rolls are deterministic per (world seed, structure set id, chunk
  position). Natural cave carving/features are untouched; only structure starts are gated.
  Defaults stand as measured; `surface_floor` and `global_density_scale` are the tuning knobs.
  Config: `config/mineaero_core-common.toml` (generated on first run).
- **C2ME density-function-compiler debug dumps:** C2ME's `GenDumper` writes compiled `.class`
  files and Graphviz `.gv` dumps to `./cache/c2me-dfc` on every world load.
  `C2meGenDumperMixin` targets that class by name and HEAD-cancels `dumpClass` and `dumpDot`,
  keeping compilation active; `GenDumper.<clinit>` still clears the old cache directory once.
- **NTGL datapack listing cache:** NTGL 3.2.0 `ConfigUtils.getConfigMap` calls
  `ResourceManager.listResources` once per registry entry (upstream issue Jetug/NukaTeamGunLib#22;
  pinned release has no fix). `NtglConfigUtilsMixin` HEAD-returns from private static
  `getJsonResources` using `ListingCache`: list all `.json` files under a
  `(ResourceManager, path)` once per resource reload (weak owner key), then apply the original
  `path.endsWith(id.getPath() + ".json")` suffix filter locally. Results and fallback order match
  the original; cache entries disappear with the reload's `ResourceManager`.
- **World-unload leak guard:** some BOTH-side mods leave static references to the
  integrated server/world after a world stops, keeping the whole server graph (all dimensions,
  chunk caches and players) alive after quitting to the title screen. `WorldUnloadLeakGuard`
  listens on `ServerStoppingEvent`/`ServerStoppedEvent` at `EventPriority.LOWEST` and nulls
  the stale static fields in `aeroclaims` (`RegisteredSublevelManager.server`,
  `UnregisteredSublevelManager.server`), Open Parties and Claims
  (`CommonEvents.lastServerStarted`) and Neruina (`PersitanceHandler.level`), and clears
  static `ServerLevel`-keyed maps that accumulate one entry per played world:
  `aeronauticsdiscovery` (`BridgeSubLevelObserver.INSTANCES`,
  `PinSubLevelObserver.INSTANCES`, `BuoyancyStabilizationManager.INSTANCES`,
  `SubLevelImpactManager.INSTANCES`, `FlyoverSubLevelObserver.pendingSplitFlyoverRoot`) and the
  `TaskScheduler` singleton (`server` field), plus Cosmonautics
  (`SkyDataHandler.HANDLERS`) and Thaumaturge Optimization (`RelayNearCache.CACHE`);
  chunksmith (`HorizonGuard.server`, `CsLodDhSupport.server`, `WorldEnterPregen.server`,
  `CsLodServerNet.server`, and the event-bus listener `ChunksmithNeoForge.chunky`/`bossBars`);
  Exposure (`ExposureServer.vault`/`frameHistory`); Easy Mob Farm (`LootManager.fakePlayer`);
  Simple Voice Chat channel `serverListener`s; and Forgified Fabric API
  `NeoCommonNetworking` payload-handler `localReceivers` maps (which pin both
  ServerGamePacketListenerImpl and ClientPacketListener, and with them the world);
  all via fail-soft reflection. Missing mods
  or renamed fields are ignored silently; errors are logged, never thrown; no mixin into
  third-party classes is used.
- **Spark temp directory:** `spark.useOsTmpDir=true` is set during mod construction so spark
  1.10.124 uses the OS temp directory on client and server JVMs (spark reads only the system
  property, not config JSON). All other behavior is unchanged.

## Shipping and pin

Wired into the embedded pins like the patched Alternate Current jar: `export-pins.json` embedded
sha512, `overrides.sha256` line, JAR vendored at `vendor/mineaero-core/`, pack config shipped at
`overrides/config/mineaero_core-common.toml` with the expanded underground set list. Unit tests
cover `DistanceGradient`, `ListingCache` and `WorldUnloadLeakGuard`.

`vendor/mineaero-core/mineaero_core-0.1.4.jar` (26,735 bytes):
SHA-256 `635ba23a424dfc8021f1d95940aac1f9dc7fb93d26d87d5921741b6f33c1568f`,
SHA-512 `046625e50638343dd7a41f9f36ddd0f1f40b472d347a693743d8959730d3d01c9189c6366db9d31a4729c0c20b8c83b95a27a185c787550f6ce8c0acdabe0198`.
