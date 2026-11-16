# Known issues before playtest

Snapshot 2026-11-16, frozen manifest recorded in [release-snapshot.md](release-snapshot.md). These are accepted or open defects and gaps, not a claim of completeness.

## Data warnings at startup

The pack logs 24 ERROR-level data warnings on every boot. None is new to this snapshot and none stops the world, but they are real broken resources:

- 16 `create_connected:blocks/dye_depot_*_fan_dyeing_catalyst` loot tables reference items that are only registered when the Dye Depot mod is installed. Dye Depot is not in the pack. Create: Connected has no config toggle for this integration. Adding Dye Depot would register them; that is an untested content and licensing decision (the project is All Rights Reserved on Modrinth).
- 8 `aether_ores:crushing/*` recipes use Create's old `item`/`processingTime` keys and fail to parse under Create 6.0.10. The compatibility ZIP in [datapack delivery](../research/datapack-delivery.md) fixes both sets, but it is not distributed, so the shipped pack keeps the warnings.

## Compatibility limits

- **Automated Logistics 0.7.0** is included as a load-tested trial. Its routes, docking, cargo transfer, unloaded travel and chunk-loading cost have not been exercised; stations can keep chunks loaded by design. Its jar metadata still says All Rights Reserved while Modrinth and its source say MIT — resolve that before redistributing anything derived from it. Remove it if the playtest shows lag, duplication or broken routes.

- **Joy of Creation vs Create: Envelope compat:** both ship the `net.multyfora` root package, so they cannot load together. The pack keeps Joy of Creation and carries neither Envelope entry.
- **ModernFix and Lithium** both modify `Biome.getTemperature` and `SortedArraySet.removeIf`; Lithium wins and ModernFix logs skipped overwrites. This is a warning-level conflict whose behaviour has not been profiled. Do not flip ModernFix mixin flags to hide it without an A/B test.
- **Sable declares ScalableLux incompatible.** ScalableLux is not in the pack, but the client must not add it later without resolving that.
- **Hammer base pack** pins NeoForge 21.1.244 for the client; this pack uses 21.1.266 on both sides. The two must not be mixed.

## Untested before playtest

- Signed-in Microsoft account, Realms, and authentication paths.
- Real GPU frame times on laptop-class hardware; all client runs used Xvfb plus Mesa llvmpipe at 1–4 fps.
- Shaders enabled in a world (Iris pipes and Flywheel shader compilation were observed only).
- Flight, ship assembly, docking, moving-ship spell behaviour, gyroscopic seat stabilization.
- Machine operation, targeting and shattering in Joy of Creation beyond block placement and one crafter recipe.
- Organic advancement progression; only the root `inventory_changed` criterion was exercised.
- 10–15-player load, chunk-loading budgets, Spark profiles on realistic contraptions.
- Save migration from earlier pack snapshots and client updates through a launcher.
- One unreproduced dedicated-server hang during an early multiplayer smoke test, where the server stopped accepting connections at an autosave and needed `SIGKILL`. Two later sessions, including the frozen-archive gate, did not reproduce it. Treat server stability as open until repeated timed sessions are logged.
