# TerraFirmaGreg Modern build study — 2026-11-17

Inspected [Modpack-Modern](https://github.com/TerraFirmaGreg-Team/Modpack-Modern/tree/32e83554bfc10d279f775c7aa89c9cea59d6abb2), its composite actions, wiki and the published 0.13.18 ZIP directories by HTTP range reads. No runtime test. The upstream pack targets Minecraft 1.20.1 / Forge 47.4.13; this is a build reference, not a compatibility claim.

- Byte-pinned Pakku 1.5.0; client-only KubeJS assets use shared-glob exclusions and a client override. The same path can have different client/server bytes. The release PR shows a lock diff and needs human review; headless CI smoke does not replace a real server test.
- Inspect final archives, not just locks. The examined MRPACK bundled a resource pack marked non-redistributable and duplicated five referenced packs under overrides (23.1 MB). MultiMC/server ZIPs contained two mods correctly absent from the MRPACK. Manual override files bypass Pakku's project check; a platform-mediated reference is not the same as bundled bytes.
- All formats carried 12 old ModDirector descriptors without the consumer JAR. Don't copy inert configs, runtime downloads or full client bundles. Upstream documents clean reinstalls for updates rather than in-place launcher updates.

See [our build](../docs/building.md) and [distribution gate](../docs/distribution-release-gate.md) for current policy. Exact upstream artifact counts, names and CI notes remain in this file's Git history.
