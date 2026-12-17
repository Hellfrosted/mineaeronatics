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

## Train-candidate smoke run — 2026-12-16 (exact client `a3d01608…e6b4`)

Source: workstation `mineaeronatics-train-smoke` creative world run; full log retained on
the workstation (`train-smoke\latest-smoke-world.log`), not in Git. Client exited cleanly
at 13:03:36; no crash/FATAL/OOM. New observations, still uninvestigated:

- **Tick stalls / YAMO**: ModernFix watchdog ERRORs for 42.3s and 40.0s single server
  ticks; multiple "Can't keep up!" spans (612s/12247 ticks behind, 147s, 35s, 158s, 30s).
  YAMO started synchronous background structure scan of 15,305 structures; progress was
  151 (0% updated) at 12:56:41 and 452 (72 updated, 2%) at 13:00:18 — linear projection
  ~4.8h. Decide whether to keep/reduce YAMO structure scanning.
- **EMI**: in-world reload 582,807ms (~9m43s), recipe bake 63,304ms; 18 NullPointerException
  search errors while `EmiSearch.names` unready; `extra_mod_integrations_rechiseled`
  plugin load failure and vanillabackport `ModItems` NoClassDefFoundError repair-recipe
  errors.
- **Memory**: AllTheLeaks 90% heap warning ~2.5 min after world visible; 14,336 MB heap
  was 87% at splash and hit 90% quickly. `BlockTestLevel` (supplementaries) leak entry.
- **Cosmonautics/Sable**: first-join prompt recommends limiting world size because Sable
  is unstable at large coordinates; answer/click target not tested and default left as-is.
- **Worldgen**: Chunksmith overreach WARNs (create_geology rutile/wolframite veins,
  tfmg:oil_deposit; up to 48 chunks/60,131 blocks refused in one run); StreamsReflowing
  5 chunks fell back after 180s preload wait (`generating on`).
- **Config corrections**: FML rewrote 7 configs as "not correct" on the instance:
  quark-common.toml, mineaero_core-common.toml, create_connected-common.toml,
  thaumaturge-common.toml, electroenergetics-server.toml, aeronautics-server.toml,
  create_fantasizing-server.toml.
- **Other**: fabric:overlays metadata errors x2; MC3-Zouzs-Edition missing metadata WARN
  x35; C2ME static binding violation (c2me-opts-worldgen-vanilla `getBuryContribution`
  PRIVATE @Overwrite); EMI/Sodium `StackBatcher$UnlitFacade$Consumer` unsupported vertex
  path WARN; LMFT "some tags are a bit cooked"; Epic Fight web-server ConnectException;
  Simple Voice Chat timeout during 42s watchdog stall; Diorama tile bake averages
  22.7s/tile at first (later 2.5s/1.5s); 4 advancements failed; EMI/Sable/Vista warnings
  as above.

## Chunksmith pin 5.1.1 validation (2026-12-16, Debian only)

Request relayed from the RW server thread: bump Chunksmith to 5.1.1 + validate.
- Pin: already `chunksmith-5.1.1+1.21.1-neoforge.jar` (sha1
  f1b5757f6cb9af775fa51c94971f5a473fd25fd6) in HEAD (carried by 6fe76ed).
- Config schema: `javap` of `GsonConfig$ConfigModel` in the pinned
  5.1.1 JAR has 41 fields; all 40 keys in our tuned
  `config/chunksmith/config.json` exist; only jar-side `tasks` is absent
  from ours and default-fills. No dead or guessed keys.
- Boot: 5.1.1 boots were run today at Xmx8G and Xmx6G (fresh+restart,
  Done, clean FIFO stop) in the Sable-fix verification (e3b7361), which
  ships this pin.
Untested: live-load behavior of the tuned throttle values at 6G (empty
world only so far).
