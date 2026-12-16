# Client log follow-up backlog — 2026-12-16

Status: **unofficial backlog, not investigated**. Log observations from the previous
`mineaeronatics-final-smoke` workstation client run (source log on the workstation,
not copied into Git). Tracked for follow-up; none of these were changed by the train
consolidation or the current performance-cut work.

## Reported log flags

- **Sable**: `Could not parse sable physics block properties ... Not a JSON object`;
  TagLoader ERROR `sable:bouncy unreadable`.
- **KubeJS**: 23 missing tag references for `create:wrench_pickup`.
- **LootDataType**: 532 unregistered `dndecor:slate_dark_metal_plating` + 527 error lines;
  `idas` chests referencing Ice and Fire items.
- **ReloadableServerRegistries**: 339 unknown loot tables in `miscnetcompat/*` and
  `quarkxnet/*`.
- **PathPackResources**: 238 invalid `*.json_condition.json` filenames in
  `create_geology` and `railways`.
- **TooManyRecipeViewers**: 47 WARN / 9 ERROR duplicate EMI categories, broken recipe,
  plugin exceptions.
- **EMI**: 37 WARN / 6 ERROR, plus repeated `ClassNotFoundException:
  com.blackgear.vanillabackport.common.registries.ModItems`.
- **RecipeManager**: `bountifulfares:rice_from_rice_panicle_milling` missing `"primary"`.
- **Curios**: `clipboardslot` unregistered.
- **IntegratedAPI**: missing banners/spawner, 15 occurrences.
- **Every Compat**: 16 occurrences.
- **GeckoLib**: parse errors.
- **Spelunkery**: 111 occurrences.
- **CBCGoingBallistic**: 188 unregistered mappings.
- **Epic Fight**: web-server `ConnectException`.
- **Advancements**: 7 advancements failed to load.

## Previously discussed causes (still to verify against current inputs)

- **C2ME**: `natives_math` compiled for Java 25 while the runtime is Java 21.
- **Vista / Iris**: hard incompatibility; Sable's Vista mixin target missing.

Verification for any fix should use a fresh client run and a receipt-backed record; this
file is only the queue entry.
