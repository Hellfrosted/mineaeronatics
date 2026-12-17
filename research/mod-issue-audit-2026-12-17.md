# Per-mod issue audit (2026-12-17, Debian only)

Every one of the 641 mods in the current client pack went through a static
per-mod scan; findings were verified in four parallel subagent reviews
against the actual JAR bytes. No JVM was launched for this audit.

## Inputs and artifacts (exact)
- Mod set: `/var/opencode-tmp/audit-cur/mods` - all 641 JARs of the current
  client pack, hash-verified (592 matched from the MMT cache + 49 downloaded
  from their pinned URLs, sha1-checked; 0 failed).
- Pack pair at time of audit: `/var/opencode-tmp/build-hd/`
  client `1a31400a…`, server `279b83c6…` (HEAD `84eeba5` lineage).
- Class index (pack + MC server jar + nested jarjar, one level):
  `/var/opencode-tmp/audit-cur/class-index.tsv` (169,245 entries).
- Scanner: `/var/opencode-tmp/audit-cur/scan.py` → `findings-all.jsonl`
  (270 raw findings; fixed 3 scanner bugs during the run: first-modId-only
  pack set, missing nested-jar modIds, `[[mods]] #comment` header parsing).
- Subagent reports: `/var/opencode-tmp/audit-cur/reports/A..D-*.md`.

## What the scan checks
mods.toml declared MC/loader ranges, required deps absent from the pack,
declared incompatible/discouraged deps that are present, mixin target
classes missing from the pack+MC+nested class index, nested jarjar libs,
duplicate classes across JARs.

## Verified findings

### Declared incompatibilities (A): 20 → 1 applies
- 19 are version-scoped out (range excludes the shipped version).
- 1 applies statically: **Sodium 0.8.15 declares Veil <4.5.3 incompatible**;
  Sable 2.0.6 nests **Veil 4.3.2** (confirmed loaded at runtime in server log).
  NeoForge does NOT enforce it (client boots and plays), Sable 2.0.6 is the
  latest release (no upstream fix to bump to). Watch for rendering bugs;
  no pin change.

### Dependencies and mixin targets (B): all non-issues
- 2 "missing required" deps are provided by nested jarjar libraries.
- ballastmod declares an old NeoForge range; it boots fine in real runs.
- All 6 missing mixin targets are from unregistered leftover/dev/example
  configs (`devenvironment`, `examplemod`, modmenu compat…) whose classes
  never load. (The one real case earlier was CarryOnAeroCompat, removed in
  `fdd49dc`.)

### Nested jarjar libraries (C): 13 libraries at >1 version
Top risks: MixinSquared (6 versions / 8 JARs, mixin-critical), Mezz config
(top-level 0.7.4 vs 0.5.12 in TMRV), Sable Companion (17 copies, 3
versions). One reported case was a false positive (same version, different
filename). Which copy JarJar selects is loader logic, not static.

### Duplicate classes across JARs (D): 3,917 paths
- 2,635 identical content (harmless), 1,282 differ, **zero strict
  mod-class collisions** - every duplicate is a shared/shaded library or a
  bundled copy of another mod.
- Version-skew candidates: TerraBlender 4.1.0.3/4.1.0.8, MixinExtras
  0.5.0/0.5.5, Mezz config 0.5.12/0.7.4, YACL 3.6.6/3.8.2, Accessories
  beta.48/54, Fusion 1.2.12/1.3.17, Kotlin 2.1.20/2.4.21, MixinSquared,
  MixinConstraints, Apollib, Cobalt.
- Runtime winners read from the real server mod table: **TerraBlender
  4.1.0-8, Accessories beta.54, Fusion 1.3.17, Apollib 1.2.0** - i.e. the
  loader resolves skew to the newest copy, which lowers the practical risk.

## Limits
- Static only: classpath order at runtime, nested depth beyond one level
  (the 3,917 is a floor), and client-only mixin paths were not re-booted.
- Notes/warnings here are leads, not gameplay proof.

## Follow-ups worth a work order (not done)
- MixinExtras / MixinSquared multi-version skew: confirm resolved version in
  a client log when the next client session runs.
- Veil/Sodium declared incompat: watch rendering anomalies; revisit when
  Sable updates Veil.
