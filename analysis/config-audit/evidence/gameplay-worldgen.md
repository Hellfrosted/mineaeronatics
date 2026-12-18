# SEAM gameplay-worldgen — evidence notes

Audit date: 2026-12-18. Baseline HEAD `3fac32990155636a9a0feaf2815ba46a1c149a1c`.
Scope: 8 tracked files (see `gameplay-worldgen.json`). No tracked file edited, no JVM/Minecraft launched
(only `javap`, `unzip`, `curl` of pinned-tag source tarballs, Python stdlib `tomllib`).

## 0. Pin verification (all 8 owners)

```sh
python3 - <<'EOF'   # sha512 of each candidate JAR vs pakku-lock.json files[] + export-pins.json embedded/external_refs
...
EOF
```

| owner | pinned file | sha512 prefix | lock source |
|---|---|---|---|
| Quark | `Quark-4.1-490.jar` | `21ca6eb4a94ec62b` | pakku-lock `quark` (modrinth `QOz6M04q`) |
| Tectonic | `tectonic-3.0.28-neoforge-21.1.jar` | `e07b9cb54f078b7b` | pakku-lock `tectonic` (`n4iyW7aB`) |
| Sparse Structures | `sparsestructures-neoforge-1.21.1-3.0.jar` | `adef915104fe7a01` | pakku-lock `sparsestructures` (`MoJZpi20`) |
| Every Compat | `everycomp-1.21-2.11.64-neoforge.jar` | `d55ffc0a2c1962ca` | pakku-lock `every-compat` (`4HpI9x7u`) |
| Create: Connected | `create_connected-1.3.4-mc1.21.1.jar` | `05dd0871ae5813b4` | pakku-lock `create-connected` (`yCJtp2K0`) |
| Thaumaturge | `thaumaturge-1.21.1-NeoForge-1.1.1.jar` | `182f280b0efc2ec3` | export-pins `external_refs` (CF 9815157) |
| mineaero-core | `mineaero_core-0.1.2.jar` | `88f0d6ffbb391138` | export-pins `embedded` |
| KubeJS | `kubejs-neoforge-2101.7.2-build.381.jar` | `f8286f9f371d0c1f` | pakku-lock `kubejs` (`GDXCpKlp`) |

All 8 tracked files also match `pakku/full-source/overrides.sha256` (`.pakku/overrides/...`) - tracked ↔ private mirror sync OK:
`quark 51aaa775…, tectonic a7443647…, sparse 2e867dc7…, everycomp 690479fe…, create_connected 1658d6a4…,
thaumaturge 319c000d…, mineaero_core 0653d253…, web_server bafa949b…`.

Note on Quark artifacts: `run/candidate-intake/artifacts/` holds only `Quark-4.1-488.jar` and `Quark-4.1-489.jar`.
The pinned 4.1-490 JAR was taken from the MMT pack cache
`/home/debian/.mmt/packs/modrinth-files/5c8accd6aac0a80ba65ce5ab63324baaa7c1e5a0/Quark-4.1-490.jar` after the
sha512 match above. 4.1-488/489 bytecode has the same `@ZetaLoadModule` annotation and
`enableDoors/enableFenceGates = true` for `DoubleDoorOpeningModule`.

## 1. Quark — `overrides/config/quark-common.toml` (999 keys, 3 deviations)

Method (no default resource in the jar; Quark writes no `# Default:` comments):

1. Zeta's config naming is deterministic (`ConfigObjectMapper.readInto` in Zeta 1.1-41):
   * leaf name = `@Config(name=...)` else `WordUtils.capitalizeFully(field.replaceAll("(?<=.)([A-Z])", " $1"))`
   * `IConfigType` subtree section = `displayName.toLowerCase().replace(' ','_')`
   * module section = `module.lowerCaseName()` under its category section; module flag = `displayName()` with default `enabledByDefault()` (default `true`); `"Ignore Anti Overlap" = false` when `antiOverlap` is non-empty
   * categories = `categories.<category> = true`; server skips `clientReplacement` modules
2. Extracted every `@Config` field and `@ZetaLoadModule` module from the exact upstream tags
   `VazkiiMods/Quark@release-4.1-490+1.21.1` and `VazkiiMods/Zeta@release-1.1-41+1.21.1`
   (downloads: `codeload.github.com/VazkiiMods/Quark/tar.gz/refs/tags/release-4.1-490%2B1.21.1`,
   `.../Zeta/tar.gz/refs/tags/release-1.1-41%2B1.21.1`) with `/tmp/ca-wg/javaparse.py`.
3. Built the expected TOML key set with `/tmp/ca-wg/cmp3.py` and compared to `tomllib.load` of the shipped file:
   **999 expected keys == 999 shipped keys (0 missing, 0 extra, 0 unknown)** before any value comparison -
   this validates both the naming rules and the version match.
4. Value comparison: 929 leaf values machine-compared; 57 values whose Java initialiser calls a helper
   were compared against manually-read pinned source; 13 `Enabled` leaves from
   `BigStoneClusterConfig.Builder.enabled = true`.
5. Final tally: `{'OK': 986 + 10 categories, 'DIFF': 3, 'UNEXPECTED-LEAF': 10 (= the categories.* defaults)}`
   i.e. 996 keys equal the pinned default, 3 differ.

Files: `/tmp/ca-wg/javaparse.py`, `/tmp/ca-wg/build_keys.py`, `/tmp/ca-wg/cmp3.py`, `/tmp/ca-wg/quark_cmp.json`.

### Deviations (all in the double-door module)

```
$ grep -n -E "Double Door Opening|Enable Doors|Enable Fence Gates" overrides/config/quark-common.toml
511:	"Double Door Opening" = false
581:		"Enable Doors" = false
582:		"Enable Fence Gates" = false
```

Pinned defaults:
* source `DoubleDoorOpeningModule`: `@ZetaLoadModule(category = "tweaks", antiOverlap = "utilitix")` (no `enabledByDefault` → true),
  `@Config(flag="doors_open_together") enableDoors = true`, `enableFenceGates = true`.
* `javap -v` on `Quark-4.1-490.jar!/org/violetmoon/quark/content/tweaks/module/DoubleDoorOpeningModule.class`
  shows the same annotation; `<clinit>` has `iconst_1 -> putstatic enableDoors` / `enableFenceGates`.
* Zeta `ConfigManager` line 78: module flag `defaultValue(module.enabledByDefault())`.

Why: **no recorded rationale** in `docs/`, `research/`, `CHANGELOG.md` or commit messages
(`grep -rn -i "double door"` only hits the Serilum *Double Doors* candidate/pack rows).
Inference: the pack ships the standalone **Double Doors** mod (`research/pack-mods.csv` row 295,
modrinth `n4Yl6BD`), which provides the same behaviour.

Timeline check on how `false` got there: fresh boots without a staged Quark override
(`run/candidate-intake/candidate-347-*/…`, `candidate-410-*/server/config/quark-common.toml`) contain
`"Double Door Opening" = true`; boots from 2026-12-13 (`run/gm/2026-12-13-promote-473/*/config/quark-common.toml`,
4.1-489) already contain `false`, before the file was committed at 8652924. So the value came from an earlier
private override/in-game state, not from a documented pack decision.

### Client rewrite caveat

`/var/opencode-tmp/client-test-029/config/quark-common.toml` (client boot) vs the shipped file:
same 999 values (0 diffs) plus one extra client-only key `management.hotbar_changer.Animation Time`
and a different section order (`[tweaks]` first). The tracked copy is the server-side flavour.

### Prior work cross-check

`research/archive/dec-2026-audits.md` §"Config-key inconclusives (W-26)" already cleared the
capitalised Quark keys against Quark 4.1-490 + Zeta 1.1-41; my key-set reconstruction agrees
(0 unmatched keys).

## 2. Tectonic — `overrides/config/tectonic.json` (45 keys, 1 deviation)

* Defaults from the pinned JAR: `dev/worldgen/tectonic/config/ConfigState$*` build a `DEFAULT` instance in
  `<clinit>`; field order taken from `<init>` `putfield`s; helper objects `HeightLimits` (min_y −64 / max_y 320)
  and `NoiseState` (`create()` = scale 0.25 / multiplier 1.0 / offset 0.0; Islands `NOISE` = 0.11/1.0/0.0).
  Extractor: `/tmp/ca-wg/tec3.py`; `javap -cp tectonic-3.0.28-neoforge-21.1.jar -c -p dev.worldgen.tectonic.config.ConfigState\$Oceans`.
* Independent corroboration: untracked `server-baseline/generated-config/tectonic.json` (boot-generated
  default, 2026-11-16) differs from the shipped file only in `elevation_boost`:

```sh
diff -u server-baseline/generated-config/tectonic.json overrides/config/tectonic.json
-    "elevation_boost": 0.0,
+    "elevation_boost": 0.05,
```

* 44/45 keys equal defaults. `minor_version: 1` is written by Tectonic itself.
* `elevation_boost` 0.0 → 0.05: `licenses/OVERRIDE-NOTICES.md:8` says only "The local `elevation_boost` was changed";
  `research/archive/nov-2026-receipts.md:182` records "Tectonic 3.0.28, `elevation_boost=0.05`, `vertical_scale=1.125`"
  as the benchmark config. No design rationale recorded → confidence `none`.
* Commit history: added at `b09fc88` (2026-11-16), moved by `b293e3f`; value never changed in git.

## 3. Sparse Structures — `overrides/config/sparsestructures.json5` (3 keys, 1 deviation)

* Jar ships the template: `unzip -p …/sparsestructures-neoforge-1.21.1-3.0.jar sparse-structures-default-config.json5`
  → `/tmp/ca-wg/sparse-structures-default-config.json5` (also produced by boot at
  `server-baseline/generated-config/sparsestructures.json5`).
* Difference: `customSpreadFactors` is empty; template has `{"structure": "minecraft:mansion", "factor": 2}`.
  `spreadFactor` 2.0 == default 2; `idBasedSalt` true == default.
* Git: `b09fc88` created the file with `spreadFactor` **1.25**; `7e57179` ("ship mineaero-core gradient mod +
  Sparse 2.0", 2026-12-15) changed it to `2.0` after the 2026-12-14 structure-density audit and the phase-2
  measurement ("no config changes from measurement; defaults stand").
* The mansion entry removal is numerically a no-op (factor 2 == global 2.0).
* **The brief's `1.25` was stale** — same stale statement is in `research/archive/audits-2026-12.md`
  (§2 table) and in `licenses/OVERRIDE-NOTICES.md:7` ("The local configuration changes the spread factor").

## 4. Every Compat — `overrides/config/everycomp-hazardous.toml` (6 keys, 0 effective changes)

* Owner class found by string search: `net/mehvahdjukaar/every_compat/configs/UnsafeDisablerConfigs.class`
  in the pinned 2.11.64 jar; it defines exactly 6 keys:
  `woodtype.blacklist`, `leavestype.blacklist`, `block.blacklist`, `entryset.blacklist`, `module.blacklist`
  (`defineSuggestionList(..., List.of(), ...)`) and `other.include_all_wood_modules` (`define(..., true)`).
* Shipped file has those 6 keys, all equal to the defaults (the 5 lists empty, `include_all_wood_modules = true`).
* History: `6b149e7` added the file with `module.blacklist = ["rechiseled"]`; `6c9f7b3` (Rechiseled removal)
  reset it to `[]`. **The brief said "Chipped blacklist" — the removed entry was `rechiseled`.**
* Prior context: `research/archive/dec-2026-audits.md` and `research/archive/snapshots-2026-12.md` carry the
  consolidated records for `6b149e7`/`6c9f7b3` (Chipped itself was removed in `6b149e7`).
* Candidate follow-up: with 0 differences the file can be dropped, or kept as the canonical generated copy.

## 5. Create: Connected — `overrides/config/create_connected-common.toml` (42 keys, 13 deviations)

* Defaults: `javap -c -p com.hlysine.create_connected.config.CFeatures` → `registerAll` lambda does
  `builder.define(r.getPath(), true)` for every `FeatureToggle.TOGGLEABLE_FEATURES`;
  `CFeatureCategories.registerAll` does `define(serializedName, true)` per category;
  `CCommon.<init>` uses `b(true, "migrateCopycatsOnBlockUpdate"…)`, `b(true, "migrateCopycatsOnInitialize"…)`.
  Cross-checked with upstream source tag `1.3.4-mc1.21.1`
  (`hlysine/create_connected` `src/main/java/com/hlysine/create_connected/config/`), which matches the bytecode.
* Version drift check: `diff -rq create_connected-1.3.3-mc1.21.1/src/main/java/... create_connected-1.3.4-mc1.21.1/src/main/java/...`
  shows no changes under `config/` and no feature-registration changes (only Ponder/behaviour classes), so the
  35-feature + 5-category key set is current for 1.3.4. Every shipped feature/category name also exists as a
  string literal in the pinned 1.3.4 jar.
* Shipped `false` values (default `true` for all): `empty_fan_catalyst`, `redstone_link_wildcard`,
  `six_way_gearbox`, the 9 `copycat_*` features, and `feature_categories.copycats`.
* Why: `copycat_*` + `copycats` category documented in `40af91b`
  ("set its copycat_* features and the copycats category to false (pack ships no copycat mods after 0.1.5)").
  `empty_fan_catalyst`, `redstone_link_wildcard`, `six_way_gearbox` have **no recorded rationale** and have been
  `false` since the initial commit `b09fc88`.
* No-op keys: `migrateCopycatsOnBlockUpdate` / `migrateCopycatsOnInitialize` = true (default true, only used when
  Create: Copycats+ is loaded). Removed as dead in `40af91b`, re-added in `1b28abc` to match the jar schema.
* Stale notice: `licenses/OVERRIDE-NOTICES.md` bullet 1 cites **1.3.3** binary/tag `c9eb8382…` while HEAD pins 1.3.4
  (content identical between 1.3.3 and 1.3.4 for `CCommon`).

## 6. Thaumaturge — `overrides/config/thaumaturge-common.toml` (50 keys, 2 deviations)

* `javap -c -p com.leclowndu93150.thaumaturge.config.ThaumaturgeCommonConfig` on the pinned 1.1.1 jar;
  extractor `/tmp`-script reproduces `define/defineInRange(name, default, min, max)` first constants.
  Self-check: it reproduced all 33 in-file `# Default:` comments exactly (33/33), then compared all 50 keys.
* Deviations confirmed against 1.1.1 bytecode:
  * `world.energizedNodeVisPerPoint` shipped 7.5, default `6.0d` — deliberate: balance sweep #1 `cfb6e1c`
    ("thaumaturge energizedNodeVisPerPoint 6.0 -> 7.5 (Vis FE +25%)"), recorded in `research/power-balance.md:372`
    and `:541-548` (notes 7.5 does not raise the vis_generator 20 FE/t cap).
  * `world.taintedLandsStartingFlux` shipped 1.0, default `0.35d` in 1.1.1 — **unintended**:
    the 1.1.0 jar (`run/candidate-intake/artifacts/thaumaturge-1.21.1-NeoForge-1.1.0.jar`) has default `1.0`
    (`dconst_1`). The file was created at 1.1.0 (`cfb6e1c`), the mod bumped to 1.1.1 in `7632255` (2026-12-15),
    and `8652924` refreshed the `# Default: 0.35` comment but kept `1.0`. No rationale recorded.
* `research/archive/audits-2026-12.md` §2 row for this file lists only `energizedNodeVisPerPoint` because it was
  comparing against the 1.1.0 jar.

## 7. Mineaeronatics core — `overrides/config/mineaero_core-common.toml` (7 keys, 1 deviation)

* Source of truth: `mineaero-core/src/main/java/io/mineaero/core/MineaeroConfig.java`
  (`enabled=true`, `surface_floor=0.25`, `ramp_start_blocks=1000.0`, `ramp_end_blocks=15000.0`,
  `global_density_scale=1.0`, `underground_multiplier=0.7`, `underground_structure_sets` = 3 vanilla ids).
  In-file `# Default:` comments (lines 4-18) match the source for the 5 numeric keys.
* Shipped values equal the source defaults for 6 keys; `underground_structure_sets` is expanded to 11 ids.
  All 11 resolve to real `worldgen/structure_set/<path>.json` resources in pinned jars:
  * `minecraft:mineshafts|ancient_cities|trial_chambers` → `server-1.21.1-…-extra.jar`
  * `terralith:underground`, `terralith:underground_dungeon` → `Terralith_1.21.1_v2.6.2_Neoforge.jar`
  * `bettermineshafts:mineshafts` → `YungsBetterMineshafts-1.21.1-NeoForge-5.1.1.jar`
  * `repurposed_structures:mineshafts_{overworld,nether,end,ocean}` → `repurposed_structures-7.5.22+1.21.1-neoforge.jar`
  * `spelunkery:cinnabar_wires` → `spelunkery-1.21.1-0.4.5-neoforge.jar`
* Why: structure-density gradient (README `#structure-distance-gradient`), 2026-12-14 audit ranking of dense
  underground set families; Alex's Caves set ids removed in `0aa62aa`; comments/format normalised in `8652924`.
  Behaviour covered by `mineaero-core/src/test/java/io/mineaero/core/DistanceGradientTest.java`
  (floor 0.25 at origin, smoothstep midpoint 0.625, global-scale clamp, underground 0.7, deterministic roll).
  Measurement recorded in README: origin 48×48 = 8 starts (target ≤24), far ring ≈35 scaled.
* Notice: `licenses/OVERRIDE-NOTICES.md` "Embedded JAR: mineaero-core" (LGPL-3.0-or-later, rebuilt 0.1.2 with
  metadata-only change) and the "Generated configuration and defaults" list.

## 8. KubeJS — `overrides/kubejs/config/web_server.json` (4 keys, 2 deviations)

`javap -c -p dev.latvian.mods.kubejs.web.WebServerProperties` (pinned `kubejs-neoforge-2101.7.2-build.381.jar`) `load()`:

```
enabled       = get("enabled", true)                    # iconst_1
port          = get("port", 61423)
public_address= get("public_address", "")
auth          = get("auth", Base64.urlEncoder(random 33 bytes))
```

* `enabled=false` (deviation): W-69 owner decision 2026-12-18; `docs/work-order.md#W-69`,
  `research/archive/dec-2026-audits.md#kubejs-web-server-override-2026-12-18`, commit `b91d7d2`.
  Booting with the override produces 0 `Started the local web server` lines and leaves the file unchanged
  (recorded in the audit note).
* `auth=""` (deviation from the generated random token): inert while disabled. `javap` on
  `LocalWebServerRegistry$AuthHandler` shows the check order: empty `Authorization` header → 401
  `Missing Authorization header`; non-empty header ≠ configured token → 403
  `Authorization header does not match configured auth token`. With an empty configured token every request is
  refused, so the override fails closed. No recorded rationale for writing `""`.
* `port` 61423 and `public_address` `""` are defaults. `LocalWebServer` binds `127.0.0.1` unless
  `public_address` is non-empty.
* Notice: `licenses/OVERRIDE-NOTICES.md` "KubeJS web server config (`overrides/kubejs/config/web_server.json`)"
  (LGPL-3.0 notice text reproduced as `licenses/LGPL-3.0.txt`).

## Open questions / recommended follow-ups (for the coordinator)

1. **`thaumaturge world.taintedLandsStartingFlux` 1.0 vs 0.35** — accidental carry-over across the 1.1.0→1.1.1
   bump; decide restore-default vs document a Tainted Lands buff. Only live undocumented balance deviation in
   this seam.
2. **Quark double-door false** — confirm the intended rationale (Double Doors mod present) and, if desired,
   mention it in the notice/CHANGELOG; nothing documents it today.
3. **Create: Connected `empty_fan_catalyst`, `redstone_link_wildcard`, `six_way_gearbox`** — undocumented since
   pack genesis; document or restore.
4. **`tectonic.json elevation_boost 0.05`** — no design rationale recorded.
5. **KubeJS `auth: ""`** — harmless while disabled; if the server is ever enabled it would be unreachable, and
   setting a token in a shared config file is a secret-handling question for the owner.
6. **Notices drift** — Create: Connected notice still cites 1.3.3; Sparse Structures notice still says the spread
   factor was changed (it equals default at HEAD).
7. **everycomp-hazardous.toml** — zero effective changes; optionally delete from pack inputs.
