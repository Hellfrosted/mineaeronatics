# Config-key audit vs pinned JARs (2026-12-16, Debian only)

Method (per AGENTS.md Configuration rule: check tracked config keys against the
pinned mod JAR before shipping):

- Read-only script (kept outside Git at `/var/opencode-tmp/config-key-audit.py`):
  for every tracked file under `overrides/config/` and
  `side-overrides/client/config/` with suffix `.toml/.json/.properties`, map it
  to the owning JAR by **exact declared modId** (first `modId` in each JAR's
  `neoforge.mods.toml`; config stem with `-client/-server/-common` stripped,
  normalized), then check each extracted key is present as a string in that
  JAR's `.class/.json/.toml/.properties` entries.
- Scope: 44 tracked config files; 37 mapped to a JAR (the rest belong to
  datapack/config-only content). 75 keys flagged across 3 files.

## Flagged files and dispositions

- `createpropellers-server.toml` (createpropellers 0.4.0): keys such as
  `airPropellerAirEfficiency`, `coaxialRotor11x11Thrust`. **Not dead**:
  `javap` of `CPPhysics` shows per-propeller `thrust`/`airflow` maps keyed by
  the `PropellerType` enum (`COAXIAL_ROTOR_11X11`, ...) and
  `PropellerMedium` efficiency maps, so keys are composed at runtime and can
  never appear as literals. Naming matches enum members.
- `quark-common.toml` (Quark 4.1-490): `Aliases`, `Customs`, `Foods`,
  `Leniency`. Jar contains lowercase `aliases`/`leniency` only; the TOML
  capitalised names sit inside nested tables and are produced by Quark's
  config serialization of map-backed values. **Inconclusive**, not proven dead.
- `thaumaturge-common.toml` (thaumaturge 1.1.0): `generateMagicalForest`,
  `generateMagicalForestCaves`, `generateTaintedLands`. Jar has the biome ids
  (`thaumaturge:magical_forest`, `thaumaturge:tainted_lands`) but not the
  literal `generate…` key; likely composed from a biome list.
  **Inconclusive**, not proven dead.

## Limits

- String presence in a JAR proves a key exists somewhere in code; absence does
  not prove a key is dead when names are runtime-composed. Values/types are
  not validated at all by this method.
- A conclusive check per mod needs upstream source or a runtime config load
  (server boot with the config and a logged config dump). The 3 files above
  are the only ones worth that effort; no file was changed on this evidence.
