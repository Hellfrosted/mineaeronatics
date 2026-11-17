# W3 current server feature probe

Agent-machine only, 2026-11-17. The test used a disposable copy of the current server install and a fresh world. It ran Minecraft 1.21.1 / NeoForge 21.1.266 on Java 21. The server archive was `run/current-verified-build/server.mrpack`, SHA-256 `cbca918a2e526cbee04dafc7f7b7b8f9e5b4c61f4ed1ef513c22296e296661c8`; current `pack.toml` SHA-256 was `ca7f950d5f42687a785f78abd179d9ca7b4b1fb7388948410a9ac790425d0753` and `pack/index.toml` was `7841590708571643c170afc8d82ba4b8491b8b7b810800822d0cef601d8e8f3f`.

The server reached `Done (5.481s)`. Through loopback-only RCON, `execute if block` confirmed the six Automated Logistics registrations at known coordinates in the disposable world:

- `create_aeronautics_automated_logistics:airship_station`
- `create_aeronautics_automated_logistics:train_station`
- `create_aeronautics_automated_logistics:ship_transponder`
- `create_aeronautics_automated_logistics:logistics_terminal`
- `create_aeronautics_automated_logistics:drive_module`
- `create_aeronautics_automated_logistics:advanced_transponder`

The enabled datapack list included `openloader//.../minea-connected`. The server then received `stop`, saved all dimensions and exited cleanly. Full log: [w3-current-automated-logistics-probe.log](../server-baseline/evidence/w3-current-automated-logistics-probe.log), SHA-256 `e20087679ee29fec5d8b32a4588f56dc2cbdf3e700b2d5dcb0b221ed957444c7`.

This verifies block registration/presence on the current server archive only. It does not test player placement, station UI, route creation, ship docking, cargo transfer, unloaded travel, duplication, chunk retention, or runtime cost. Two labels in the earlier release-snapshot note (`Simurail station` and `vehicle transponder`) were incorrect; the exact registrations are `train_station` and `ship_transponder` as tested here.

## Remaining feature gates

- Automated Logistics remains a gameplay/performance trial; no route or cargo behavior is approved.
- Joy of Creation's block/item/recipe/feature-toggle/root-advancement checks are documented in [the earlier server/client records](joy-verification.md) and [multiplayer smoke test](multiplayer-smoke.md). Organic progression, active machinery, flight, docking, shader rendering and moving-ship interactions remain open.
- TMRV Updated 0.9.4 initializes its client plugins, but Iron's Spells advanced Alchemist Cauldron reports zero imported recipes. Distribution/source-to-binary review also remains open.
- Tectonic's matching parse warning is informational per upstream issue #377. Terrain behavior/config parity still needs a controlled same-seed comparison.
- No representative C2ME A/B profile, 10–15-player test, full survival progression pass, or item/EMI-bloat assessment has been completed.
