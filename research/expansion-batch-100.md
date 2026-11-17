# Expansion batch: 100-mod threshold

The candidate inventory was expanded aggressively instead of treating every missing declaration as a blocker. Exact listed NeoForge 1.21.1 artifacts were selected from Modrinth, and required Modrinth dependencies were added automatically when available.

This pass adds the following utility, storage, exploration, client, and gameplay candidates:

`AppleSkin`, `Better Advancements`, `Carry On`, `Chunky`, `Controlling`, `Jade`, `JEI`, `Sophisticated Backpacks`, `Sophisticated Core`, `Sophisticated Storage`, `Xaero's Minimap`, `Xaero's World Map`, `Mouse Tweaks`, `Polymorph`, `Patchouli`, `Farmer's Delight`, `Supplementaries`, `Handcrafted`, `Visual Workbench`, `TrashSlot`, `Entity Culling`, `ImmediatelyFast`, `BetterF3`, `Better Third Person`, `Better ModList`, `Searchables`, `MezzConfig`, `Moonlight Lib`, `Resourceful Lib`, `Puzzles Lib`, `Balm`, `Cloth Config`, `3D Skin Layers`, `Artifacts`, `BetterGrassify`, `Bountiful`, `Charm of Undying`, `Citadel`, `CleanCut`, `CraftPresence`, `Crafting Tweaks`, `Do a Barrel Roll`, `Elytra Slot`, `Enchantment Descriptions`, `Exposure`, `Geophilic`, `Guard Villagers`, `Inventory Essentials`, and `Legendary Tooltips`.

These are experimental additions, not claims of complete compatibility. The next verification pass must boot the expanded client and dedicated server, then remove only candidates that produce reproducible failures. Performance-sensitive entries such as C2ME, ImmediatelyFast, and Do a Barrel Roll require focused checks rather than metadata-only rejection.
