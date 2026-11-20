# W4 storage screen — defer both leads

Frozen input: worktree `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`. No pins changed. No Minecraft runtime. Raw files: `/home/debian/.t3/projects/mineaeronatics/run/w4-storage-screen-20261118/`.

Question from `research/w11-consolidation-review.md` storage row: can Sophisticated Storage Create Integration `xePmjcI1` or Sophisticated Storage in Motion `rI1VsVeC` put the pinned Sophisticated Storage inventory on a Sable/Aeronautics assembly, not only on a Create contraption? Functional Storage: Create & Aero is reference only.

**Decision: defer both.** Neither artifact registers Sable or Aeronautics. Do not queue an isolated W4 trial for either. Do not treat a Create contraption boot as the missing assembly probe.

## Pins used as controls (not changed)

| Role | Version id | File | Range that matters |
| --- | --- | --- | --- |
| Sophisticated Storage | `acJAaBrG` | `sophisticatedstorage-1.21.1-1.6.19.2234.jar` | pinned control |
| Sophisticated Core | `hhok4NTk` | `sophisticatedcore-1.21.1-1.5.38.2484.jar` | required by both leads |
| Functional Storage | `FWnouoF2` | `functionalstorage-1.21.1-1.5.7.jar` | pinned control |
| Create | `UjX6dr61` | `create-1.21.1-6.0.10.jar` | pinned |
| Aeronautics | `44pLdPGg` | `create-aeronautics-bundled-1.21.1-1.3.2.jar` | pinned |
| Sable | `fg9dTRz9` | `sable-neoforge-1.21.1-2.0.6.jar` | pinned |

Control jars were read from `run/w5-20261117/client-fresh-4/mods/`. They were not re-downloaded.

## Leads

### Sophisticated Storage Create Integration `xePmjcI1`

Modrinth project `MJ0hdevs`, slug `sophisticated-storage-create-integration`. Version `1.21.1-0.1.23.246`, published 2026-10-12, 34,267 version downloads, project 817,619 downloads. License All Rights Reserved. Source: https://github.com/P3pp3rF1y/SophisticatedStorageCreateIntegration

File `sophisticatedstoragecreateintegration-1.21.1-0.1.23.246.jar`, 148,042 bytes.

- sha1 `423cc6d71f686935ad894cef433c563532bfea51`
- sha512 `b11bcf02333f4957141711a5c5e93d2d1c6a950e3a8bf031db3357c07de92f4de9496a39c90c65027cb9aec75312c3cd15cb607269bf5f80399469edfc77c749`
- local sha256 `ece3894ea81637a56c2afee1a0b6948f4ccda561731a54d8ac02d0be2086a51e`

Changelog: "Allowed Backpacks and Storage to share linked storage groups."

Modrinth dependencies: required Sophisticated Core `nmoqTijg`, Create `LNytGWDc`, Sophisticated Storage `hMlaZH8f`; optional JEI `u6dRKJwZ`. JAR `META-INF/neoforge.mods.toml` matches that and adds ranges: `sophisticatedstorage [1.6.3,)`, `create [6.0.7,)`, `jei [19.32.0.359,)` client, `neoforge [21.1.229,)`, `minecraft [1.21.1,1.21.2)`. No `sable`. No `aeronautics`.

Attachment is Create mounted storage only. `net.p3pp3rf1y.sophisticatedstoragecreateintegration.init.ModContent` registers `MountedItemStorageType` into Create's `MOUNTED_ITEM_STORAGE_TYPE` registry as `sophisticated_storage`. `onModSetup` binds every `StorageBlockBase` to `SOPHISTICATED_MOUNTED_STORAGE_TYPE` and `SophisticatedStorageMovementBehaviour`, allows movement for `StorageBlockBase`, and registers chest transformers plus wooden/shulker NBT writers. `MountedSophisticatedStorageType.mount` returns `MountedSophisticatedStorage` only when the block entity is `StorageBlockEntity`. Menus are `mounted_storage`, `mounted_storage_settings`, `mounted_limited_barrel`, `mounted_limited_barrel_settings`. Class-file scan of all 52 classes: `dev/ryanhcode/sable`, `SubLevelAssembly`, and `aeronautics` are absent.

### Sophisticated Storage in Motion `rI1VsVeC`

Modrinth project `6vtFbyaJ`, slug `sophisticated-storage-in-motion`. Version `1.21.1-0.10.38.395`, published 2026-10-31, 6,129 version downloads, project 219,860 downloads. License All Rights Reserved. Source: https://github.com/P3pp3rF1y/SophisticatedStorageInMotion

File `sophisticatedstorageinmotion-1.21.1-0.10.38.395.jar`, 429,321 bytes.

- sha1 `cc2fb14d22a56fb3988468c105833870268242cc`
- sha512 `86371d2312f0ba105acb7f851b54e4a3a4c9c556cb0b5b5a44178adbbcc03c46f4132786cdd363d45effaac665f3ca19030c55d509d61e68a4a8c79fd1b27c87`
- local sha256 `61ab6a361be768b86846a79af2839017a4ff6da2aa139cc21bff809542613eb5`

Changelog: EMI crafting-table transfers for moving-storage recipes. Not an assembly change.

Modrinth dependencies: required Core and Sophisticated Storage; optional JEI. JAR toml: `sophisticatedstorage [1.6.13,)`, `jei [19.9.0,)` client, same NeoForge/Minecraft ranges. No Create dependency. `ModEntities` registers `StorageMinecart` and `StorageBoat` plus moving-storage menus and item/fluid/energy capabilities. Mixins are horse/living-entity renderer only. All 110 classes: no Create mounted-storage type, no Sable, no Aeronautics.

Project text says minecarts and boats, with "other entities" only as a future description. That is not Sable coverage.

## Reference: Functional Storage: Create & Aero `3x3kSOMY`

Project `DvdmuWPu`. Version `1.21-1.0.0`, published 2026-08-21, 3,539 downloads, beta, empty changelog. MIT. Source: https://github.com/Buuz135/Functional-Storage-Create-Aero

File `functionalstoragecreateaero-1.0.0.jar`, 39,630 bytes. sha1 `0a87d396e1001e7e6eb50f7cab5b257df8b46079`. sha512 `22bebc848b4ab01e8c2fb3e5287cfac950162ee01397aae5a5819d210741b580023e78820f94997dc466b2c68dea5e27d395fae351dc4b9d4d74bd275f20783f`. sha256 `7e641625eb880225dc56b9a8e304472af0f02e6a59709e8b9c907a28530342f6`.

This is the only inspected jar with an actual Sable path, and it targets Functional Storage drawers, not Sophisticated Storage.

- Required: Functional Storage `[1.21.1-1.5.8,1.21.2)` AFTER, Create `[6.0.10,6.1.0)` AFTER. Pinned Functional Storage `1.21.1-1.5.7` is below that range, so this jar cannot load on the current pin.
- Optional: Sable `[2.0.0,3.0.0)` and Aeronautics `[1.3.0,2.0.0)`. Pinned Sable `2.0.6` and Aeronautics `1.3.2` sit inside those ranges. No class references `aeronautics`; the optional mod edge is only the toml dependency.
- Create path: `FunctionalStorageCreateAero.commonSetup` registers item and fluid `MountedItemStorageType` / `MountedFluidStorageType` providers for `com.buuz135.functionalstorage.block.Drawer`. `FunctionalDrawerMountedStorageType.mount` accepts `ItemControllableDrawerTile`, rejects `EnderDrawerTile`, and copies `BigInventoryHandler` or `CompactingInventoryHandler`.
- Sable path, applied only when the mixin plugin sees mod id `sable`: `SableAssemblyMixin` injects `SubLevelAssemblyHelper$AssemblyTransform` begin/finish into `SableAssemblyContext`. `StorageControllerAssemblyMixin` implements `BlockSubLevelAssemblyListener` and `beforeMove` captures `StorageControllerTile`. Mixin config: `functionalstoragecreateaero.mixins.json`.

Open issue [Buuz135/Functional-Storage-Create-Aero#1](https://github.com/Buuz135/Functional-Storage-Create-Aero/issues/1) ("Ender Storage on aero sublevel bricks world", 2026-10-09, no comments) is an ender-drawer crash on an aero sublevel. It does not add Sophisticated Storage coverage. The mounted-storage type already returns null for `EnderDrawerTile`.

## Maintainer discussions

GitHub issue lists, state=all, per_page=100, no `Link` header: Sophisticated Storage Create Integration 29 issues, In Motion 26, Functional Storage Create & Aero 1. Issue search `aeronautics OR sable` across the two lead repos returned total_count 2, `incomplete_results: false`:

- [Create Integration #18](https://github.com/P3pp3rF1y/SophisticatedStorageCreateIntegration/issues/18), open, dextermorgan1030, 2026-05-09. "Create: Aeronautics". Wireless and proximity controller links stop when physics is enabled. FLSoz (2026-05-25) confirms assemble breaks IO, disassemble restores it only if blocks return to original coordinates, and replacing the storage block is otherwise required. No maintainer reply. No code change in `xePmjcI1` addresses it.
- [Create Integration #17](https://github.com/P3pp3rF1y/SophisticatedStorageCreateIntegration/issues/17), closed by owner P3pp3rF1y on 2026-04-23. Reported dupe: golden stack upgrade ejected on Physics Assembler toggle. Reporter pins were Create 6.0.9, Aeronautics 1.0.3, Sophisticated Storage 1.5.30, Core 1.4.11, Create Integration 0.1.13, Sable 1.0.6. Owner reply: "you have a really ancient version of sophisticated storage. I have added support for Clearable interface that Sable (dep of Create Aeronautics) uses in one of the last releases. So just update and this is gone."

That Clearable claim is in Sophisticated Storage itself, not in either lead. Modrinth version `MXXD8bZI` `1.21.1-1.5.39.1644` (2026-04-21) changelog: "Added Clearable support to storage block entities." Upstream issue [SophisticatedStorage#857](https://github.com/P3pp3rF1y/SophisticatedStorage/issues/857) closed 2026-04-22 and points at https://github.com/ryanhcode/sable/issues/170. Pinned `1.6.19.2234` is after that release. Its `StorageBlockEntity`, `TankBlockEntity`, `TankItemContents`, `TankItemLinkedStorageEndpointAdapter`, and `DecorationTableBlockEntity` contain `clearContent` / `Clearable`. That is inventory-clear support. It is not mounted storage and not a sublevel listener.

In Motion issue titles/bodies have minecart, boat, EMI, and recipe hits only. No Sable or Aeronautics issue.

## Search limits

- Unauthenticated GitHub code search returned HTTP 401 (`search/code` for `repo:P3pp3rF1y/SophisticatedStorageCreateIntegration sable`). Source attachment claims come from the downloaded class files, not from GitHub code search.
- Core REST remaining was 2 of 60 at retrieval (`x-ratelimit-reset` 1795015174). Issue lists fit in one page. Discord `https://discord.gg/ZNxRYScDS7` was not searched. CurseForge was not queried.
- "sable" substring matches inside Sophisticated Storage are false positives (`DropPackedDisabledCondition` and disabled-tooltip strings).
- No claim is made that pinned storage works, or fails, on a ship. No client or server was started.

## Trial

None. A registration probe of either lead would only restate the jar scan: Create mounted storage, or minecart/boat entities. It would not be the required Sable/Aeronautics assembly probe. Functional Storage: Create & Aero is the wrong inventory family and is version-blocked on pinned Functional Storage `1.5.7`.

Next useful work, outside this screen, is a different addon that declares Sable or `BlockSubLevelAssemblyListener` against Sophisticated Storage, or a maintainer reply on Create Integration #18 that names a fixed version. Until then leave both leads off the W4 queue.
