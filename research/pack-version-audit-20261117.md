# Pack version audit — 2026-11-17

## Scope

Every pinned mod in `pack/mods/*.pw.toml` was compared against the newest release the
upstream project publishes for Minecraft 1.21.1 on NeoForge. The audit was triggered by
the discovery that Accessories had been pinned at the first working version (beta49) while
five newer releases had shipped; the question was whether any other pin had drifted the
same way.

116 of 117 pinned mods are Modrinth-sourced. One is CurseForge-sourced
(`toomanyrecipeviewers`), and the reference shaderpack is a GitHub/author download rather
than a mod-registry entry.

## Method

For each metafile the pinned `[update.modrinth].version` was read from the manifest, then
compared against `GET https://api.modrinth.com/v2/project/{id}/version` filtered to
`game_versions=["1.21.1"]` and `loaders=["neoforge"]`. The newest returned version was
treated as current. Ordering by the API's returned sequence was used rather than comparing
version strings, because several pack mods use non-semver schemes (dates, MC-version
prefixes, `+1.21.1-neoforge` suffixes).

Because filtering can hide a newer file that is tagged only `1.21` (not `1.21.1`), every
project was re-queried with **no** filters and its newest version whose `game_versions`
includes either `1.21` or `1.21.1` and whose loaders include `neoforge` was compared to the
filtered result. Exactly one discrepancy appeared, and it was a false positive: CleanCut
publishes `8.1.0+1.21.1-neoforge` (newer) alongside `8.1.0+1.21-neoforge` (older); the
pinned `1.21.1` build is correct.

## Result

| Finding | Count |
| --- | --- |
| Already current | 114 |
| Behind current | 2 |
| Not auditable without a CurseForge key | 1 |

The two behind-mods had both been published within hours of the audit:

| Mod | Pinned | Current | Type |
| --- | --- | --- | --- |
| Create Aeronautics: Throwable Rope Connector | 0.4.3 (`EDzeTV17`) | 0.5.0 (`xWhHGjw5`) | release |
| Create: Cyber Goggles | 1.21.1-8.8.0-neoforge (`TSuYI4my`) | 1.21.1-8.8.1-neoforge (`ESGzkVjz`) | beta |

Both were updated in the same pass; see below.

Accessories itself had already been brought to beta54 (`dy9BbDEy`) in the preceding
change, which is the current release; details are in
[the W9 Accessories report](w9-accessories-control.md).

## The two updates

**Throwable Rope Connector 0.5.0** — "Redocking & Ammunition". Adds Rope Coupling
ammunition, redocking from either launcher, Jade tooltip integration, a custom 3D item
model, and claim-aware anchor placement/removal for FTB Chunks. Behaviour changes worth
knowing for later gameplay validation: right-click while mounted now disconnects and
leaves the anchor, and sprint+right-click removes the anchor when permitted. Required
dependencies are Create Aeronautics (`oWaK0Q19`) and Create (`LNytGWDc`), both already in
the pack at the pinned versions. Artifact: 199,746 bytes, SHA-512
`cdf8eb1b5dae7463fc0dc82331a647d00cc3d840022b8912f43a38d6970e5dc3e9f218aa456b8d689e74eddffedae9c403cacaf5064bbdfad5ef168fdd1226ca`.

**Cyber Goggles 1.21.1-8.8.1-neoforge** — beta. Adds configs for walking while sneaking on
a contraption and for the player/camera following contraption rotation, plus a config
i18n fix. Requires Create (`LNytGWDc`), optional Create Aeronautics. Artifact: 1,198,429
bytes, SHA-512
`1f98e86d456653ad9e86a78dfb102884edba789384e137e4cbdb83a0735cd3c9781e86c80e9b3dceebd2c768e8436a29b4bd125d2a26a539059e3fda162450f7`.

Both are `side = both` / `side = client` respectively in the manifest and were carried
unchanged into the reference build (client 114 mod references, 31 overrides; server 92
references, 31 overrides).

## Runtime validation

The two new JARs were swapped into the existing isolated validated client
(`run/acc54-client/`), replacing 0.4.3 and 8.8.0, and the client was launched on the same
Temurin 21.0.13 toolchain and `:119` Xvfb display as the preceding beta54 check.

| Check | Result |
| --- | --- |
| Mod list | `Create Aeronautics: Throwable Rope Connector 0.5.0` and `Create: Cyber Goggles 8.8.1` both loaded |
| Startup | Reached the world without mixin, registry, or class-load errors |
| World load | Existing full-pack world loaded via quick-play; `Loaded 6081 recipes`, spawn preparation completed in 5017 ms, `PackTest joined the game` |
| Crash reports | None written |
| Cleanup | Session ended by terminating the client process rather than a menu quit, so no `Stopping server` / `All dimensions are saved` lines exist in this log |

Screenshot: `run/acc54-update-world.png`, SHA-256
`cfaf1b5d356daff62893e5d9ce577b5f3df6f1e7442c17d34c6214002af523ea`. Log:
`run/acc54-update.log`.

This validates that both updated mods load and coexist in the full pack. It does not
exercise the new 0.5.0 docking/ammunition behaviour, the new Cyber Goggles contraption
configs, or any in-game function of either mod; those need a later gameplay pass. No
performance claim is made.

## Known limits

**CurseForge pins are unaudited.** The CurseForge Core API is not self-service: per
[CurseForge's support article](https://support.curseforge.com/en/support/solutions/articles/9000208346-about-the-curseforge-api-and-how-to-apply-for-a-key),
keys are granted only after an application is reviewed by Overwolf, through
[this form](https://forms.monday.com/forms/dce5ccb7afda9a1c21dab1a1aa1d84eb3?r=use1). No key
is configured on the agent machine, so `toomanyrecipeviewers` was not version-checked. Its
current pin (0.9.4) is a CurseForge-only fork whose source/build correspondence and
distribution rights are already tracked as separate open work in
[the pack catalog](../docs/pack-catalog-and-work-orders.md); the missing version check
adds no new risk beyond that existing item.

All other mods are Modrinth-sourced and were checked. The reference shaderpack
(Complementary Reimagined) is distributed by the author rather than through a mod
registry, so it was not version-checked here.

**This audit is a snapshot.** Two of the 116 Modrinth pins went stale within hours of
being current. A one-off check cannot prevent recurrence, so the check is now automated
(see below).

## Ongoing detection

`tools/audit-versions.py` repeats the Modrinth half of this audit on demand:

```sh
python3 tools/audit-versions.py            # human-readable, exits 1 if anything is behind
python3 tools/audit-versions.py --json     # machine-readable rows
python3 tools/audit-versions.py --only 9xiCbKmM --only TlQAWQCY   # narrow to project ids
```

It reads the pinned id and project id from each metafile, asks Modrinth for that project's
versions, and compares **ids** rather than version strings, because pack mods use date and
MC-prefixed schemes that do not sort usefully as semver. An exact `1.21.1` match is
preferred over a `1.21` prefix build; that rule exists because an earlier revision of the
tool produced exactly the CleanCut false positive described above, comparing a newer-dated
`1.21` build against the correct pinned `1.21.1` one.

A GitHub Actions workflow for this check was written and then set aside: the repository's
workflow only fires once a commit is pushed, and the scheduled local check below covers the
agent machine today. The workflow file is parked at `run/stashed/audit-versions.yml` (in the
git-ignored `run/` tree) to revive when the check should also gate pushed commits. Nothing
currently runs it in CI.

### Scheduled runs on the agent machine

The repository's GitHub workflow only fires once a commit is pushed, so the check is also
wired into the existing 75-minute coordinator schedule, which runs on this machine:

```sh
python3 tools/audit-versions.py \
  --state run/version-audit-state.json --max-age 43200 --quiet-if-unchanged
```

`--max-age 43200` means a real audit at most every 12 hours; a full sweep takes about 31
seconds and makes one API call per Modrinth project (117 requests), which is far more than
a 75-minute cadence warrants. `--quiet-if-unchanged` keeps quiet runs silent so the
coordinator's own report is not buried in repeated identical findings. State lives in
`run/`, which is git-ignored, so it stays machine-local.

When the state file records a drift entry that later disappears (the pin was updated), the
fingerprint changes and the next real drift is reported as new again. The comparison is on
`project:pinned->latest` tuples, so re-pinning an updated mod clears its entry rather than
leaving a stale one behind.

Two bugs were found and fixed by exercising these paths rather than trusting them:

- The first selection rule compared a newer-dated `1.21` build against the pinned `1.21.1`
  one and reported CleanCut as stale. Exact MC-version matches now win.
- The first `--quiet-if-unchanged` run returned before writing the state file, so every
  later scheduled run would have re-queried all 117 projects. State is now persisted
  before any early return, and a regression test pins that behaviour.

There are now 18 tests in `tests/test_audit_versions.py`; the full suite is 68.

The tool reports drift. It does not fetch artifacts, judge changelogs, or approve an
update; those remain manual steps, as they were for the two updates above.

**Known gap:** CurseForge-sourced pins stay invisible to this tool. Adding them requires
the reviewed CurseForge key described above.

## Commands

```sh
python3 tools/check-pack.py          # index/metafile integrity, no downloads
tools/verify-pack.py                 # all 140 indexed artifacts, hash-checked
python3 tools/build-pack.py --packwiz ~/go/bin/packwiz \
  --packwiz-sha256 468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3 \
  --output run/acc54-packbuild
```

`check-pack.py`, `verify-pack.py`, `audit-versions.py`, the 68-test suite, and
`git diff --check` all pass on the current tree.
