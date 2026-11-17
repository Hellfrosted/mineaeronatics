# Known issues and playtest status

Snapshot 2026-11-16, frozen manifest recorded in [release-snapshot.md](release-snapshot.md). These are accepted or open defects and gaps, not a claim of completeness.

The expanded manifest was freshly exported and installed to an isolated agent-machine server on 2026-11-17. It reached `Done`, loaded the corrected Connected OpenLoader pack with no catalyst loot parse errors, and stopped cleanly. The exact archive and log hashes are in the [current server test record](../research/current-expanded-server-test.md). This remains an experimental snapshot, not a release candidate.

## Playtest status

The operator ran the previous frozen snapshot (index `cebe2640`, 34 mods plus one shaderpack) in a human playtest on 2026-11-16 and reported it as verified good, with no blocking defect raised. The current expanded manifest removes Aether: Basic Ores and includes Deep Seas 3.4.8 and Tilting Controls 0.9.0 as untested trials. The corrected-path expanded archive passed an isolated agent-machine server install and boot, but the client has not received a human playtest. Repeat the playtest before publication. The earlier result does not by itself prove the specific stress items further down — multiplayer headcount, shader performance, ship and route behaviour under load, Windows and launcher installs — and no defect list was supplied, so those stay open as unexercised rather than fixed.

## Data warnings at startup

The previous frozen pack logged 24 ERROR-level data warnings on every boot. Removing Aether: Basic Ores clears its eight invalid recipe warnings. The post-change expanded server archive loaded the Connected OpenLoader datapack and suppressed all 16 missing-item errors on a fresh world; see the [exact archive test](../research/postchange-server-test.md). This is not a release or gameplay verification.

- 16 `create_connected:blocks/dye_depot_*_fan_dyeing_catalyst` loot tables reference items that are only registered when the Dye Depot mod is installed. Dye Depot is not in the pack. A conditionally loaded datapack suppresses these tables when the referenced items are absent; its present-item branch and block drops have not been tested. The datapack's upstream licensing must be reviewed before release. See [compatibility evidence](../research/datapack-delivery.md).
- The eight Aether: Basic Ores crushing warnings belonged to the previous pack and no longer apply because Aether: Basic Ores was removed. The compatibility ZIP in [datapack delivery](../research/datapack-delivery.md) remains operator-only and is not distributed.

## Compatibility limits

- **Recipe viewer:** The current client archive references EMI and TMRV Updated 0.9.4, with no standalone JEI JAR. The pinned fork's synthetic JEI API version satisfies the inspected optional ranges, and an earlier full-override client world test loaded it; the current direct-reference archive reached only the first-run welcome screen. Source-to-binary and distribution rights remain unresolved, and Modrinth does not accept its CurseForge CDN URL. Iron's Spells' advanced cauldron recipe-manager plugin returns zero recipes through TMRV's unsupported manager-plugin path; verify or provide an EMI-native integration before claiming complete recipe coverage. See [recipe-viewer investigation](../research/recipe-viewer-conflict.md), the [server snapshot](../research/current-expanded-server-test.md), and the [current archive install](../research/tmrv-fork-archive-install.md).
- **Tectonic overlay warning:** the matching `tectonic:config` parse warning is classified harmless by the Tectonic maintainer in [issue #377](https://github.com/Apollounknowndev/tectonic/issues/377), so it is informational, not a release blocker. A same-seed comparison under the custom elevation/vertical-scale config found terrain differences between repeats, including within each C2ME treatment; cause is unresolved, and visual terrain review remains open. The pinned C2ME bundle has a nested client-only view-distance module, but its dedicated-server warnings have no exact-version upstream disposition. The fixed-window W2 runs do not establish a performance gain; the [throughput follow-up](../research/w2-throughput-followup-20261117.md) found a synthetic fixed-region gain without changing pack inclusion. See the [benchmark](../research/w2-performance-benchmark-20261117.md) and [overlay comparison](../research/fabric-overlay-comparison.md).

- **Automated Logistics 0.7.0** is included as a load-tested trial. Its routes, docking, cargo transfer, unloaded travel and chunk-loading cost have not been exercised; stations can keep chunks loaded by design. Its license is MIT: Modrinth and the source repository's `LICENSE.txt` both say MIT, and the jar's "All Rights Reserved" line is the unedited NeoForge MDK template. The pack links the official Modrinth download and bundles none of the jar. Remove it if playtesting shows lag, duplication or broken routes.

- **Deep Seas 3.4.8** is a beta, and its boat/submarine mechanics, shader interaction, saves and tick cost have not been tested in this pack. Its project is ARR; reference-only pack distribution remains subject to the platform and licensing review.
- **Tilting Controls 0.9.0** is staged as the first control-addon trial. Vehicle handling, drive-by-wire, recipes and the exact release's source/license correspondence are unverified. Do not add Compact Controls to the same trial; it overlaps.
- **Create: Enchantment Industry 2.5.4b** and **Create: Dragons Plus 1.11.9** were added because the exact Enchantment Industry jar requires both Create 6.0.10 and Dragons Plus >=1.11.9. Their server boot, Sable integration, recipe balance and client behavior are not yet tested.
- **Joy of Creation vs Create: Envelope compat:** both ship the `net.multyfora` root package, so they cannot load together. The pack keeps Joy of Creation and carries neither Envelope entry.
- **ModernFix and Lithium** both modify `Biome.getTemperature` and `SortedArraySet.removeIf`; Lithium wins and ModernFix logs skipped overwrites. This is a warning-level conflict whose behaviour has not been profiled. Do not flip ModernFix mixin flags to hide it without an A/B test.
- **Sable declares ScalableLux incompatible.** ScalableLux is not in the pack, but the client must not add it later without resolving that.


## Remaining untested areas

- Signed-in Microsoft account, Realms, and authentication paths.
- Real GPU frame times on laptop-class hardware; all client runs used Xvfb plus Mesa llvmpipe at 1–4 fps.
- Shaders enabled in a world (Iris pipes and Flywheel shader compilation were observed only).
- Flight, ship assembly, docking, moving-ship spell behaviour, gyroscopic seat stabilization.
- Machine operation, targeting and shattering in Joy of Creation beyond block placement and one crafter recipe.
- Organic advancement progression; only the root `inventory_changed` criterion was exercised.
- 10–15-player load, chunk-loading budgets, Spark profiles on realistic contraptions.
- Save migration from earlier pack snapshots and client updates through a launcher.
- One unreproduced dedicated-server hang during an early multiplayer smoke test, where the server stopped accepting connections at an autosave and needed `SIGKILL`. Two later sessions, including the frozen-archive gate, did not reproduce it. Treat server stability as open until repeated timed sessions are logged.
