# Create: Enchantment Industry audit

Snapshot: 2026-11-16. This is a metadata and source audit, not a runtime or balance qualification.

## Exact candidate

[Create: Enchantment Industry 2.5.4b](https://modrinth.com/mod/create-enchantment-industry/version/L6VSDdC4) is a NeoForge 1.21.1 release published 2026-10-09. The primary jar is `create-enchantment-industry-2.5.4b.jar`, SHA-512:

`c3d8511f5eec5a4ec7240f69cf6952038d72d4e32b48a0ace7b10d729a4073c1181e6dbcb2f1a1841480e5fc7bc7da3833b8ed4793dd0c3cc057eb8ac488eb3d`

The [Modrinth version API](https://api.modrinth.com/v2/version/L6VSDdC4) and the exact JAR metadata agree on Minecraft 1.21.1, NeoForge, Create `>=6.0.10`, and Create: Dragons Plus `>=1.11.9`. The experimental manifest now pins Create 6.0.10 and Dragons Plus 1.11.9.

The jar declares optional integrations for Apothic Enchanting, Apotheosis, Apothic Spawners, Sable `>=2.0.3`, and Touhou Little Maid. Sable 2.0.6 is already present, so the optional Sable mixin path may activate in this pack. The exact jar declares `LGPL-3.0-or-later`; the [Modrinth project API](https://api.modrinth.com/v2/project/create-enchantment-industry) reports the same license and links the [official source repository](https://github.com/DragonsPlusMinecraft/CreateEnchantmentIndustry).

## Decision

**Conditional experimental trial; not promoted.** The candidate and required Dragons Plus dependency are staged in the expanded manifest, but neither has runtime or balance qualification. The Sable integration needs a boot and behavior check. Adding the dependency may also change the existing missing-Dragons-Plus data-map warning, so test the dependency closure rather than treating that warning as proof of compatibility.

Before promotion:

1. Add only the exact Dragons Plus dependency closure to an isolated branch/installation and verify fresh server boot, client join, and clean stop.
2. Compare recipes and progression in EMI: fluid enchantment, experience handling, enchanting automation, disenchanting and any added Create/Dragon content.
3. Exercise Sable integration on a moving ship, including item/fluid transport, save/reload and client synchronization.
4. Confirm the Dragons Plus and Enchantment Industry licenses and notices for the chosen distribution platform; reference-only Modrinth metadata is preferred.
5. Capture the exact archive hashes and check whether the prior Dragons Plus data-map warning disappears or changes.
