# SEAM flight-physics — deliberate-config audit notes

Scope: the 17 tracked config files listed in the brief (7 mod physics/balance server configs,
Sable + Floaters, 5 Sable Beyond JSONs, 2 partial `defaultconfigs/`). Repo HEAD
`3fac32990155636a9a0feaf2815ba46a1c149a1c` (matches `/tmp/config-audit/baseline-head.txt`).
Nothing tracked was edited; no Minecraft/JVM game instance was launched. All work was
read-only inspection of already-built artifacts plus local scratch copies under `/tmp/ffp-work`
(the two deliverables in `/tmp/config-audit/parts/` are the only outputs).

## 1. Pin resolution (who owns which file, at which exact version)

`sha512` of the boot-instance mods was compared against `pakku/full-source/pakku-lock.json`
and `export-pins.json`:

```sh
cd /var/opencode-tmp/server-test-030/mods
sha512sum create-aeronautics-bundled-1.21.1-1.3.3.jar sable-neoforge-1.21.1-2.0.6.jar \
  sablebeyond-neoforge-1.21.1-v0.5.0.jar sablefloaters-1.0.1.jar \
  electroenergetics-1.21.1-1.1.4.jar createnuclear-2.0.2-neoforge.jar \
  create_fantasizing-1.21.1-1.2.1-hotfix.jar create_submarine-3.4.8.jar \
  create-1.21.1-6.0.10.jar offroadstepup-0.5.1.jar | cut -c1-40,128-
```

All 10 prefixes match the lock/external-pin entries (`e28026fd…`, `76d293ce…`, `2b0faffc…`,
`e5095436…`, `022ba387…`, `7eaea918…`, `f6bc7570…`, `5e573aee…`, `11cc8fc0…`, `cadf2f05…`).

| Config file | Owner modId | Pinned version / pin id | Where the jar lives |
|---|---|---|---|
| `aeronautics-server.toml` | `aeronautics` | 1.3.3, lock `Wbcd3uZDO5VhJT8j`, Modrinth `demX2roU` | nested in `create-aeronautics-bundled-1.21.1-1.3.3.jar` |
| `offroad-server.toml` | `offroad` | 1.3.3, same bundle | nested (`dev.ryanhcode.offroad…1.3.3.jar`) |
| `simulated-server.toml` | `simulated` | 1.3.3, same bundle | nested (`dev.simulated_team.simulated…1.3.3.jar`) |
| `createpropellers-server.toml` | `createpropellers` | 0.4.0, CF 9312964 (`export-pins.json` external_ref) | `createpropellers-0.4.0.jar` |
| `create_fantasizing-server.toml` | `create_fantasizing` | 1.2.1-hotfix, Modrinth `lJEqLIYS` | top-level |
| `createnuclear-server.toml` | `createnuclear` | 2.0.2-neoforge, Modrinth `uTHdAs6t` | top-level |
| `electroenergetics-server.toml` | `electroenergetics` | 1.21.1-1.1.4, Modrinth `ZMfRgLy5` | top-level |
| `sable-common.toml`, `sable-server.toml` | `sable` | 2.0.6, Modrinth `fg9dTRz9` | top-level |
| `sablefloaters-common.toml` | `sablefloaters` | 1.0.1, Modrinth `PjmCUp0h` | top-level |
| `sable_beyond/*.json` (5) | `sable_beyond` | v0.5.0, Modrinth `BWQxgVOj` | `sablebeyond-neoforge-1.21.1-v0.5.0.jar` + source checkout |
| `defaultconfigs/create-server.toml` | `create` | 6.0.10, Modrinth `UjX6dr61` | top-level |
| `defaultconfigs/create_submarine-server.toml` | `create_submarine` | 3.4.8, Modrinth `ZL3n46XL` | top-level |

Bundle layout (`unzip -l create-aeronautics-bundled-1.21.1-1.3.3.jar` → `META-INF/jarjar/` +
`metadata.json`): `aeronautics` 1.3.3, `offroad` 1.3.3, `simulated` 1.3.3. Root modId is
`aeronautics_bundled`. So the three "owner" configs move together on any bundle bump.

`modId` confirmation came from each jar's `META-INF/neoforge.mods.toml`.

**Artifact-dir caution:** `run/candidate-intake/artifacts/` is not a safe pin source for these
mods — it holds `offroadstepup-0.4.jar` (pinned 0.5.1), `aeronauticsdiscovery-2.2.0.jar`
(pinned 2.4.0), `createaeronauticscurios…2.2.jar` (pinned 2.3), `ambush-1.1.8.jar` (pinned
1.1.10), `thaumic_aeronautics-1.0.3.jar` (pinned 1.1.0), and does **not** contain the 1.3.3
aeronautics/offroad/simulated jars at all.

## 2. How defaults were established

Priority followed per the brief: in-file `# Default:` comment (NeoForge TOML) first, then the
pinned jar. Booleans and `stressValues` entries get **no** `# Default:` comment in NeoForge
output, so 90+ entries were read from jar bytecode:

```sh
# scratch extraction (outside the repo)
mkdir -p /tmp/ffp-work && cd /tmp/ffp-work
unzip -o -q /var/opencode-tmp/server-test-030/mods/create-aeronautics-bundled-1.21.1-1.3.3.jar \
  'META-INF/jarjar/*' -d bundle

# bytecode check (spot check of the catnip ConfigBase pattern f(default,min,max,key,comments...))
javap -p -c aero/dev/eriksonn/aeronautics/config/server/AeroPhysics.class
javap -p -c aero/dev/eriksonn/aeronautics/config/server/AeroBlockConfigs.class

# readable source for the same classes (CFR 0.152 already on the box)
java -jar /var/opencode-tmp/review-src/cfr.jar \
  bundle/META-INF/jarjar/dev.eriksonn.aeronautics.aeronautics-neoforge-1.21.1-1.3.3.jar \
  --outputdir src/aero --jarfilter 'dev.eriksonn.aeronautics.(config|neoforge.service).*' --silent true
```

Same pattern for: `dev.ryanhcode.offroad.config.*` + `dev.ryanhcode.offroad.index.OffroadBlocks`,
`dev.simulated_team.simulated.config.*` + `…index.SimBlocks`, `dev.ufuk.createpropellers.config.*`
+ `…content.PropellerType|PropellerMedium|SizeMath`, `dev.hail.create_fantasizing.CFAConfig`,
`net.nuclearteam.createnuclear.infrastructure.config.*`,
`com.george_vi.electroenergetics.config.*`, `dev.ryanhcode.sable.(SableConfig|SableServerConfig)`,
`com.pixelwasd.sablefloaters.Config`,
`me.yassigame.sable_beyond.(config.*|neoforge.config.SableBeyondNeoForgeConfig)`,
`com.simibubi.create.infrastructure.config.CKinetics`,
`com.maxenonyme.createsubmarine.submarine.config.(HullStrengthConfig|SubmarineConfig)`.

Stress defaults are not in config classes: they come from registrate `setImpact()/setCapacity()`
calls at block registration, so they were read from `AeroBlocks`, `OffroadBlocks`, `SimBlocks`
and `createpropellers.content.PropellerType.defaultStressImpact` / `PropellerFamily` scaling.

Tool versions: `java -version` → OpenJDK 25.0.5.1; CFR `/var/opencode-tmp/review-src/cfr.jar`.

Sable Beyond defaults were doubly confirmed from the pinned v0.5.0 **source** checkout
(`/var/opencode-tmp/sablebeyond-src`, `gradle.properties` → `mod_version=0.5.0`):
`DynamicMassConfig.DEFAULT_ENABLED = false`, `EntityMassConfig.DEFAULT_ENABLED = false`,
`EntityMass.DEFAULT_BASE_MASS = 0.5`, `DEFAULT_VOLUME_MULTIPLIER = 4.0`,
`DEFAULT_ENTITY_FORMULA = "min(auto_mass, 15)"`, `DEFAULT_ITEM_ENTITY_FORMULA =
"min(block_mass * count, 120)"`, `DEFAULT_ITEM_ENTITY_FALLBACK_MASS = 0.2`; plus the
`neoforge-compatibility.json` defaults from `SableBeyondNeoForgeConfig`.

### Value-diff sweep (in-file `# Default:` vs shipped)

A throwaway script parsed every shipped TOML (section path + key + value + preceding
`# Default:`) and reported differences. Result:

| File | keys | differ from in-file default | keys without any `# Default:` comment (defaults read from jar) |
|---|---:|---:|---:|
| `aeronautics-server.toml` | 22 | 4 | 7 (1 bool + 6 stress) |
| `offroad-server.toml` | 6 | 0 | 3 (1 bool + 2 stress) |
| `simulated-server.toml` | 58 | 0 | 25 (2 bool + 23 stress) |
| `createpropellers-server.toml` | 111 | 0 | 32 (1 bool + 31 stress) |
| `create_fantasizing-server.toml` | 18 | 4 | 4 (booleans) |
| `createnuclear-server.toml` | 29 | 3 | 4 (3 bool + list) |
| `electroenergetics-server.toml` | 54 | 1 | 9 (booleans) |
| `sable-common.toml` | 14 | 0 | 6 (booleans) |
| `sable-server.toml` | 2 | 0 | 1 (boolean) |
| `sablefloaters-common.toml` | 4 | 0 | 1 (boolean) |

Every no-comment entry was then checked against the jar and found **equal to default**.
`createpropellers-server.toml` was fully recomputed (all 111 keys) from the 0.4.0 enum +
`SizeMath.areaRatio` (float32 arithmetic) — 0 mismatches; this also proves the key set is
complete (no key in the pinned jar is missing from the file).

### Runtime drift check (emitted configs)

All 10 tracked TOML overrides are **byte-identical** to the pinned-jar-emitted configs from two
boots:

```sh
for f in aeronautics-server.toml offroad-server.toml simulated-server.toml \
         createpropellers-server.toml create_fantasizing-server.toml \
         createnuclear-server.toml electroenergetics-server.toml \
         sable-common.toml sable-server.toml sablefloaters-common.toml; do
  diff -q /var/opencode-tmp/server-test-030/config/$f overrides/config/$f
done   # no output = identical (same for /var/opencode-tmp/macos-optional-20261216/server3-run/config)
```

The 5 `sable_beyond/*.json` are JSON-equal to `/var/opencode-tmp/server-test-030/config/sable_beyond/*.json`
(that copy has pack values applied, so it is consistency evidence only — the default evidence is
the pinned jar/source).

`defaultconfigs/` merge behaviour was confirmed from the booted files:
`/var/opencode-tmp/server-test-030/config/create-server.toml` → `maxBlocksMoved = 1024`,
`…/create_submarine-server.toml` → `shapeMaxBlocks = 40000` with the rest of each file at defaults.

## 3. Rationale sources ("why")

* **Aeronautics small-propeller tiering** — commit `ab2631f` ("Aeronautics small propellers tiered
  by material (wooden 0.8, smart 1.15, andesite anchor 1.0; airflow scaled likewise): upstream
  defaulted all three to 1.0 despite different material costs") and
  `research/aeronautics-physics.csv` rows `woodenPropellerThrust` / `woodenPropellerAirflow` /
  `andesitePropellerThrust` / `smartPropellerThrust` / `smartPropellerAirflow` (thrust-per-SU
  1.12 / 1.40 / 1.60 @256 RPM).
* **Pin-the-generated-configs** (why the 10 zero-change files ship) — commit `bf98eed`: "Ship the
  generated physics configs as tracked overrides … so the flight balance surface is explicit and
  drift-proof. Values unchanged from upstream defaults (author tuning ladders)".
* **Create: Fantasizing Again** — `research/power-balance.md`
  `#sweep-1-2026-12-13-proposal-stage-awaiting-approval` (hydraulic/wind 8192 → 4096, score
  819 = 8.5× the 96.4 kinetic median) and
  `#sweep-2-2026-12-13-grilled-q1q11-whole-diff-approved` (sculk 8192 → 4096 by precedent,
  yin-yang 32768 → 16384 on explicit owner ask, grilled Q3). Commits `cfb6e1c`, `f97ecae`.
* **Create Nuclear rod lifetimes** — `research/power-balance.md`
  `#ordering-run-1-2026-1314-p-core-rod-lifetime`; commit `f0a107e`. Mod cap = 5000 ticks, so the
  ±50 % policy edge (5400) is unreachable.
* **Electro Energetics alternator** — `research/power-balance.md` sweep #1 row
  "Alternator (Electro Energetics) | 12.1 (0.22×) | wattFeTConversionRate 34 → 25 (+36 % FE)";
  `research/power-generation.csv` row 24; commit `cfb6e1c`.
* **Sable Beyond dynamic mass** — `research/aeronautics-physics.csv` Mass row ("closes
  filled-tank free-lift exploit … ENABLED 2026-12-13 per owner directive"), commit `ab2631f`,
  and sweep #2 ("dynamic-mass stays ON, flight A/B vs pre-registered thresholds (full-tank climb
  ≥70 %, accel ≥60 % of empty) — bucket-mass ladder 1.0→0.5→0.25 pre-approved on fail").
* **defaultconfigs** — `defaultconfigs/README.md` (both files) and commit `157e1d3`.
* **Notices** — `licenses/OVERRIDE-NOTICES.md` §"Current-snapshot copied overrides (2026-12-18)",
  bullet **"Generated configuration and defaults"** (35 files under `overrides/config/`, incl.
  `sable*`, `createpropellers-server.toml`, `simulated-server.toml`, `offroad-server.toml`,
  `create_fantasizing-server.toml`, `createnuclear-server.toml`, `electroenergetics-server.toml`;
  plus the `defaultconfigs/` sentence and the Create / Deep Seas JAR license notes).

### History that shapes the current file contents

* `bf98eed` (2026-12-13) shipped the pins (incl. `cablecars-server.toml`).
* `985eb2d` removed Cablecars/Railways Untold and with them `overrides/config/cablecars-server.toml`
  — `bf98eed`'s file list is stale, the tree is not.
* `ab2631f` (2026-12-13) enabled dynamic mass + tiered the small propellers + replaced
  `aeronautics-physics.md` with `aeronautics-physics.csv`.
* `cfb6e1c` / `f97ecae` (2026-12-13) balance sweeps #1 / #2.
* `f0a107e` (2026-12-14) rod lifetimes 3600 → 5000 for **all three** rod types.
* `8652924` (2026-12-16) canonicalized generated overrides: the hand-written rationale comments
  were **removed** from `aeronautics-server.toml`, `create_fantasizing-server.toml`,
  `electroenergetics-server.toml` (and others) because FML rewrote them as "not correct".
  Recorded in `research/archive/snapshots-2026-12.md#2-generated-configs-canonicalized-yamo-structure-scan-disabled`
  and `research/archive/dec-2026-audits.md` line 1431 ("FML rewrote 7 configs as 'not correct'").
  Practical consequence: no in-file rationale survives in HEAD for those three files.

## 4. Discrepancies found vs prior documents

* 2026-12-14 audit table (`research/archive/audits-2026-12.md`, §2) lists `createnuclear-server.toml`
  as 2 tuned values — HEAD has 3 (thorium too, from `f0a107e`).
* Same table says `sable_beyond/*.json` "not extracted (custom JSON loader; no spec defaults in
  file)". Now extracted: defaults live in `CommonConfig` / `DynamicMassConfig` / `EntityMassConfig`
  / `OtherConfig` / `SableBeyondNeoForgeConfig`; only `dynamic-mass.enabled` differs.
* `research/aeronautics-physics.csv` coaxial rotor thrust "~57 / ~76" (11x11 / 13x13) vs actual
  enum/area-scaled values 60.984 / 85.176 in the pinned 0.4.0 config.
* W-26 (`createpropellers-server.toml` keys) stays valid: keys are runtime-composed camelCase of
  `PropellerType` / `PropellerMedium` ids. This audit closes the "values not validated" limit of
  that 2026-12-16 string-presence check — all 111 values equal the pinned defaults.

## 5. Open questions / unverified gameplay (tracked, not faked)

1. **dynamic-mass flight A/B** — still the only Sable Beyond gameplay change and unproven in play
   (workstation/in-game probe; `research/power-balance.md` open probes, W-46 / W-03 / W-07).
2. **Fantasizing hidden inputs** — sculk/yin-yang post-cut scores rest on unmeasured input costs.
3. **Water wheel realistic mode** — probe-gated, deliberately NOT applied
   (`water_wheel.realistic_thrust_mode` stays `false`); revisit after submersion probe.
4. **Fan force ×0.2** — "revisit if boats dominate" (CSV). No change.
5. **create `maxBlocksMoved` 1024 / create_submarine `shapeMaxBlocks` 40000** — chosen by
   reasoning, explicitly not player-load or performance measured (`defaultconfigs/README.md`).
6. **Small-propeller tiering** — per-SU numbers are static formula estimates; no in-game
   measurement exists for 0.8 / 1.0 / 1.15.
7. Not asked by the brief but noticed: these owner mods also emit *unstaged* configs that run at
   defaults (`createnuclear-common.toml`, `createnuclear-telemetry*.toml`,
   `create_fantasizing-startup.toml`, `create_submarine-common.toml`); and their *client* configs
   are not tracked in `side-overrides/client/config`. Neither is a flight-balance knob.
