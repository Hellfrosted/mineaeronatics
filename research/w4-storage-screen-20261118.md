# W4 storage screen — 2026-11-18

**Defer both Sophisticated leads.** Exact-JAR inspection only, no pin changes or runtime. Input `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`; raw evidence and hashes in `run/w4-storage-screen-20261118/` and Git history.

- [Create Integration 0.1.23.246 (`xePmjcI1`)](https://api.modrinth.com/v2/version/xePmjcI1) registers `MountedItemStorageType` and `SophisticatedStorageMovementBehaviour` for ordinary Create contraptions; no Sable/Aeronautics references in 52 classes. [#18](https://github.com/P3pp3rF1y/SophisticatedStorageCreateIntegration/issues/18) reports broken controller links on assembly and has no maintainer fix. [#17](https://github.com/P3pp3rF1y/SophisticatedStorageCreateIntegration/issues/17) is an older duplication report closed after Sophisticated Storage itself added `Clearable`; the tested 1.6.19.2234 JAR contains it. Inventory clearing is not mounted storage.
- [In Motion 0.10.38.395 (`rI1VsVeC`)](https://api.modrinth.com/v2/version/rI1VsVeC) registers storage minecarts and boats, no Create dependency and no Sable/Aeronautics path in 110 classes.
- [Functional Storage: Create & Aero 1.0.0 (`3x3kSOMY`)](https://api.modrinth.com/v2/version/3x3kSOMY) has a real Sable path (`SableAssemblyMixin`, `BlockSubLevelAssemblyListener`), but targets drawers and needs Functional Storage ≥1.5.8, above the tested 1.5.7. Its [open ender-drawer report](https://github.com/Buuz135/Functional-Storage-Create-Aero/issues/1) does not demonstrate Sophisticated compatibility.

Reopen on an exact build with Sophisticated Storage sublevel support, then test assembling, moving and reconnecting storage.
