# Pack version audit — 2026-11-17

Historical Packwiz snapshot: of 116 Modrinth mods, 114 matched the newest API result for NeoForge 1.21.1 and two were updated. An unfiltered 1.21/1.21.1 cross-check found only CleanCut's older 1.21 build; the existing 1.21.1 pin was correct. CurseForge-only TMRV and the separately hosted shader were not audited. [Accessories beta54](w9-accessories-control.md) had already been updated.

- Throwable Rope Connector 0.4.3 (`EDzeTV17`) → 0.5.0 (`xWhHGjw5`), both sides. Adds ammunition, redocking and claim-aware anchors; mounted right-click disconnects and sprint-right-click removes the anchor if allowed.
- Cyber Goggles 8.8.0 (`TSuYI4my`) → 8.8.1 beta (`ESGzkVjz`), client. Adds sneaking and contraption-follow options.

Both exact JARs loaded in the existing `run/acc54-client/` world (6,081 recipes, spawn 5,017 ms, no crash report). `run/acc54-update.log` records entry but not clean save: the client was terminated. No new feature or performance was exercised. For live pins use `python3 tools/audit-pakku.py`.
