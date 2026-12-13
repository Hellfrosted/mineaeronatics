# TMRV and JEI-requiring candidates: the HOLD premise was wrong (2026-12-12)

Rows 363 (JEP), 364 (JER), 617 (Sophisticated JEI Index) and 665 (Astral Sorcery JEI Fix)
were held on one premise: that the frozen pack's TMRV registers its `jei` mod id on the
client only, so a dedicated server has no `jei` and any `side="BOTH"` jei dependency fails
pre-load. That premise is false, and none of these rows needs a TMRV patch or a vendored
build.

## What the jar actually declares

`run/tmrv-updated-0.9.4.jar`, SHA-512
`09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`,
1,843,232 bytes, matches the frozen client pin exactly.

`META-INF/neoforge.mods.toml` declares **two** `[[mods]]` entries:

- `modId = "toomanyrecipeviewers"`, version `0.9.4+mc.21.1`, deps neoforge `[21.1.0-,21.2)`
  CLIENT, minecraft `1.21.1` CLIENT, emi `[1.1.20,)` CLIENT.
- `modId = "jei"`, version `19.70.0.469`, displayName `TMRV JEI Stub`,
  description `Provides JEI for mods that require JEI`. No dependency block of its own.

`javap -p -v dev/nolij/toomanyrecipeviewers/TooManyRecipeViewersMod.class` shows the single
`@Mod` annotation is `@Mod(value="toomanyrecipeviewers", dist=[Dist.CLIENT])`. That governs
whether the *class* is constructed on a dedicated server. It does **not** gate the TOML mod
entries: FML registers every `[[mods]]` id in every discovered jar on both distributions.
So `jei 19.70.0.469` is a present, resolvable mod id on the dedicated server as soon as the
TMRV jar is on the server.

## What was actually missing

The frozen pair is asymmetric. `pair/client.mrpack` (147 files) carries
`mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar`; `pair/server.mrpack` (112 files) does not.
The four HOLDs were therefore each staged onto a server whose mods folder had no jei
provider at all. The jei provider exists in the pack; it was simply on the wrong side for a
test that needs it on both.

## Experiment matrix

Every run is the frozen `server.zip` for 0.1.2 with loader 21.1.266, Java 21, one deterministic
seed, ports 25991-25998, booted to `Done (`:

| Server mods added | `Done (` | `requires jei` failures |
| --- | --- | --- |
| `as_jei_fix` + `astralsorcery` + `observerlib` (no jei provider) | 0 | 6 |
| + TMRV jar | 1 | 0 |
| + TMRV jar, TOML patched with a BOTH-side dependency block for `jei` | 1 | 0 |
| + a hand-built `jei` stub jar (TOML only, no classes) | 1 | 0 |
| + real JEI 19.76.1.484 and MezzConfig 0.7.1 | 1 | 0 |
| + TMRV jar, all four candidates (JEP, JER, Sophisticated JEI Index, as_jei_fix) | 1 | 0 |

The first row reproduces the recorded failure verbatim:
`Error during pre-loading phase: Mod as_jei_fix requires jei 19.0.0 or above` /
`Currently, jei is not installed`, plus the same pair for `justenoughprofessions`.

The last row is the decisive one: with TMRV on the server, `Astral Sorcery 2.0.3`,
`Astral Sorcery JEI Fix 1.0.3`, `Just Enough Professions 4.0.5`,
`Just Enough Resources 1.6.0.57` and `Sophisticated JEI Index 1.2.4` all resolve and the
server reaches `Done (11.803s)`. No patch, no vendoring, no fork.

## Consequences

- Do not patch or vendor TMRV. The TOML already exposes the stub correctly; the earlier
  duplicate-`jei`-modid crashes happen when a *real* JEI jar is added beside TMRV on the same
  side, which is a different mistake.
- The four rows are re-testable as ordinary overlays, provided the server side gets the
  frozen TMRV jar. Publisher side labels stay as recorded; this is about where the jei
  provider sits, not about relaxing a gate.
- The trial harness cannot express that today. `stage_overlay` copies every artifact to the
  row's `sides`, and a row's sides apply to its primary artifact and its dependencies alike.
  Staging TMRV on `("client", "server")` raises
  `ValueError: Trial archive already in frozen control` on the client. A per-dependency side
  rule is required, which is an `overlay_plan` change.
- That change is not free: `harness_fingerprint` walks `overlay_plan` for every row, so
  editing it rewrites the fingerprint of all existing receipts. `OVERLAY_ARCHIVES`,
  `OVERLAY_DEPENDENCIES` and `FROZEN_SHA256` are excluded from that walk, and only those may
  change without invalidating the 468 verified adds. Row 106 was added under a narrow
  AST-rewrite exemption in `harness_fingerprint`; doing that again for this rule is the
  precedent to follow, or the receipts get replayed deliberately.

## Rights

The TMRV build keeps its OSL-3.0 obligations (`research/tmrv-094-distribution-rights.md`).
Nothing here distributes a modified TMRV, because nothing here modifies one.
