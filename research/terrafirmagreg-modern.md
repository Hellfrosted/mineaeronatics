# TerraFirmaGreg Modern: build system and distribution study

Research snapshot: 2026-11-17. Default branch `dev` at `32e83554bfc10d279f775c7aa89c9cea59d6abb2`. Read-only inspection of the public repository, its `TerraFirmaGreg-Team/Actions` composite actions, the published `0.13.18` release archives, and the project wiki. This is an independent project; nothing here is proposed for copying. It is the pack named as Mineaeronatics' model in [upstream model](../docs/building.md#upstream-model).

Method note: archives were read by HTTP range requests against the release URLs, parsing central directories and individual compressed entries. No archive was installed and no pack was run, so nothing below is a runtime result.

## What it is

| Fact | Value |
| --- | --- |
| Repository | `TerraFirmaGreg-Team/Modpack-Modern`, default branch `dev` |
| Scale | 548 stars, 268 forks, ~166 contributors, 3,796 commits in the last 52 weeks |
| Tracked content | 16,945 blobs, 283 MB of Git objects |
| Pack target | Minecraft 1.20.1, Forge `47.4.13`, `pakku-lock.json` target `multiplatform` |
| Projects | 280 (269 mods, 9 resource packs, 2 shader packs) |
| License | LGPL-3.0 |
| Active branches | `dev`, `main` (stable), `0.14` (next), `current_private_server_branch`, six `feature/*` |

Top-level layout: `config/`, `defaultconfigs/`, `kubejs/`, `tacz/`, `.pakku/`, `.github/`, `.devcontainer/`, plus `pakku.json`, `pakku-lock.json`, `pakku.jar`, `CHANGELOG.md`, `LICENSE`.

File distribution by area (blobs / tracked bytes):

| Area | Files | Size |
| --- | --- | --- |
| `kubejs/` | 16,154 | 120.7 MB |
| `config/` | 569 | 76.5 MB |
| `.github/` | 60 | 43.2 MB |
| `tacz/` | 6 | 16.0 MB |
| `.pakku/` | 87 | 6.2 MB |
| `defaultconfigs/` | 61 | 0.5 MB |

Two-thirds of the `kubejs/` tree is `kubejs/assets` (14,036 files, 112 MB) and `kubejs/data` (3,328 files). Scripts are grouped per mod: 471 server scripts, 176 startup scripts, 5 client scripts.

## Tooling: Pakku, vendored

The pack is managed by [Pakku](https://github.com/juraj-hrivnak/Pakku) (170 stars, v1.5.0 released 2026-07-18). The repository commits `pakku.jar` at 18.8 MB; its SHA-256 is `4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201`, byte-identical to the v1.5.0 release asset, and CI runs it as `pakku_jar: local`. The tool version is therefore pinned by committed bytes rather than by a version string.

`pakku.json` is the hand-maintained layer, `pakku-lock.json` the generated one. This split is the main structural difference from our Packwiz layout, where side and download live together in each `*.pw.toml`:

- `pakku.json` carries name, `version: "DEV"`, `release_type`, override globs, and an 89-entry `projects` map holding per-project `side` / `export` overrides. `autopack-director` and `probejs` are `export: false`. `export_server_side_projects_to_client` is `true`.
- `pakku-lock.json` carries 280 projects with per-platform files, SHA-1/SHA-512 or SHA-1/MD5 hashes, `required_dependencies`, `side`, `export`, `redistributable`, and `pakku_links`.

`redistributable` is derived, not hand-written: Modrinth maps it to `license.id != "ARR"`, CurseForge to `allowModDistribution ?: isAvailable`, GitHub to a non-ARR SPDX id. Twelve projects end up false. Platform coverage: 217 projects have both CurseForge and Modrinth ids, 61 are CurseForge-only, and 2 are Modrinth-only (`cc-tweaked`, `create-steam-powered`).

## The override layering, and the one technique worth stealing

`pakku.json` splits content three ways, and the split is expressed as glob negation:

```
overrides:        config, defaultconfigs, kubejs, tacz,
                  !kubejs/assets/**, !defaultconfigs/tfc-server.toml,
                  !config/ftbbackups2.json, !defaultconfigs/ftbranks/ranks.snbt, ...
client_overrides: resourcepacks, shaderpacks, kubejs/assets/**,
                  defaultconfigs/tfc-server.toml, config/ftbbackups2.json,
                  defaultconfigs/ftbranks/ranks.snbt
server_overrides: []            # populated instead by .pakku/server-overrides/
```

The effect on the `0.13.18` Modrinth archive: 14,012 `client-overrides/kubejs` entries against 3,986 `overrides/kubejs` entries. All 112 MB of mod assets stay off the server, while shared scripts ship to both. The same directory path can also carry different bytes per side — `config/ftbbackups2.json` is excluded from shared, delivered to the client, and replaced under `.pakku/server-overrides/` with the server backup cron.

This is directly applicable to us: when KubeJS arrives, `pack/kubejs/assets/**` would otherwise push client-only assets into the dedicated-server archive. Our current `side-overrides/client/` mechanism can express the same split, but our `tools/build-pack.py` has no glob-negation layer, so the exclusion has to be remembered per file.

## CI: nine jobs, one composite-action repo

`.github/workflows/build.yml` triggers on push to `dev`/`main` with path filters on `.pakku/`, `config/`, `defaultconfigs/`, `kubejs/`, `CHANGELOG.md`, `pakku-lock.json`, `pakku.json`, plus `workflow_dispatch` with an optional version. Every step delegates to `TerraFirmaGreg-Team/Actions` (61 files, `modpack/{info,build,test,route,release,export,discord,changelog,pakku-diff}`).

```
info ──┬─ create-pr ─┐
       ├─ build ─────┼─ route ─┬─ test ────┐
       │             ├─ release ┼─ message  │
       │             └─ export  │           │
       └──────────────  changelog            │
                                  (route decides each downstream job)
```

Details that matter:

- **Version is changelog-driven, not tag-driven.** `modpack/info` parses `CHANGELOG.md` with `coditory/changelog-parser`, tests tag existence with `mukunku/tag-exists-action`, and computes `make_pr` (dev push, tag absent) and `make_release` (stable push, tag absent, changelog entry not marked `unreleased`). On `dev`, `project_version` is `build-${GITHUB_RUN_NUMBER}`.
- **"DEV" is a placeholder.** `modpack/build` sed-replaces `DEV`, `LOADER_VERSION`, `LOADER_TYPE`, `MINECRAFT_VERSION` in seven named files (`pakku.json`, `config/mod-director/modpack.json`, fancymenu customization, `mmc-pack.json`, `instance.cfg`, `server.properties`, `docker-compose.yml`).
- **The release gate is a human PR.** Dev pushes open a release PR with the changelog and a `pakku diff` of the lock against the last stable tag. `automerge.yml` merges only `dev` → `main`, only when the PR is marked ready. The wiki confirms the gate: assign the maintainer as reviewer; approval starts publishing.
- **Two-stage testing.** `modpack/test` builds HeadlessMC from a pinned commit (a WAIT-step fix exists only on master), runs a client test and a server test through `headlesshq/mc-runtime-test` and `mc-server-test`, injects spark, and drives `spark healthreport` / `spark tps` / `spark profiler stop` via a KubeJS `ServerEvents.loaded` hook plus a JSON step file. It greps `logs/kubejs/*.log` for errors and comments on the PR on failure. It needs `earlyWindowControl = false` in `fml.toml` because Forge 47 blocks on a `y/n` prompt headless.
- **No caching of correctness.** The mods download cache is keyed `hashFiles('pakku-lock.json')`, which is the right key, but the composite action's server test sets `cache-mc: 'false'` deliberately so the seeded `version.json` JVM pin is not clobbered.

## Artifacts

`0.13.18` (published 2026-11-07), five assets totalling 1,712 MB:

| Artifact | Size | Contents |
| --- | --- | --- |
| `-multimc.zip` | 740.0 MB | `mmc-pack.json`, `instance.cfg`, `flame/manifest.json`, 19,107 `.minecraft/**` entries including 268 mod jars (592 MB) and 99 resource packs |
| `-serverpack.zip` | 536.6 MB | 217 mod jars (501 MB), `server.properties`, `start_server.sh`/`.bat`, `minecraft_server.jar`, `forge-auto-install.txt`, no `libraries/` |
| `-modrinth.mrpack` | 235.6 MB | 219 references (all `cdn.modrinth.com`) plus 18,922 zip entries |
| `-curseforge.zip` | 199.4 MB | `manifest.json` with 277 project/file pairs plus 18,840 override entries |
| `-docker.yml` | <1 MB | `itzg/minecraft-server` compose, `GENERIC_PACKS` pointed at the GitHub release URL |

Release cadence: 30 releases listed, 0.13.11 → 0.13.18 in about five weeks, roughly 1.6–2.0 GB of assets each time. The same pack payload is thus distributed three times per release: as references, as a full-jar MultiMC instance, and as a full-jar server pack.

### How the Modrinth archive is actually assembled

`mrpack` reconstruction of the 280 lock entries:

| Delivery | Count |
| --- | --- |
| Referenced from `cdn.modrinth.com` | 214 mods + 3 resource packs + 2 shaders |
| Bundled as bytes under `overrides/mods/` or `client-overrides/` | 52 mods + 6 resource packs |
| Absent | 3 |

The bundled set is 51 jars (46.1 MB) under `overrides/mods/` plus `inventoryhud` under `client-overrides/mods/`. Fifty of those 51 are CurseForge-only projects, which is the intended mechanism: a project missing from Modrinth cannot be referenced in an `.mrpack`, so the exporter falls back to writing its bytes into an override folder. Modrinth-side `env` flags come out as 164 `required/required`, 55 `required/unsupported`, and 19 server-side projects at `required/required` because `export_server_side_projects_to_client` is true.

The CurseForge archive inverts this correctly: 277 manifest entries, and only three `overrides/mods` entries — the two Modrinth-only projects (`cc-tweaked`, `steampowered`) plus the directory. `probejs` (`export: false`) is correctly absent.

## Defects found

Not hypotheticals; each is visible in the published `0.13.18` bytes.

1. **A non-redistributable resource pack is bundled verbatim.** `tfc-ambiental-refreshed` is `redistributable: false` in the lock, yet `TFC_Ambiental_Refreshed_1.18-1.21.1.zip` ships in `client-overrides/resourcepacks/`. Pakku blocks that path for projects — `exportAsOverride` returns `NotRedistributable` before writing — so the file must have entered through a manual override under `.pakku/client-overrides/`, which bypasses the project check entirely. The manual-override directory is an unguarded door in an otherwise guarded pipeline.

2. **Five packs are both referenced and bundled.** `ComplementaryUnbound_r5.9.3.zip`, `TerraFirmaGreg-Shaders-Complementary-3.1.6.zip`, `Icon Xaero's 1.22.zip`, `ComputerCraft Greg Refreshed 1.1 - 1.20.1.zip`, and the Ambiental pack appear as full CDN references in `modrinth.index.json` *and* as identical-size payload in `client-overrides/`. That is 23.1 MB duplicated per client install, and it makes the Ambiental item above reachable through two paths where only one is guarded.

3. **Dead configuration ships in every artifact.** Twelve `config/mod-director/*` descriptors ship in the Modrinth, CurseForge, MultiMC, and server pack, but no AutoPack-Director, FileDirector, or ModDirector jar ships — that project is `export: false`. All nine FTB jars the descriptors point at are already bundled, and all nine project IDs are in the CurseForge manifest, so the runtime-download apparatus is inert. It was superseded by direct bundling and the config was never pruned.

4. **Two `redistributable: false` mods ship in the MultiMC and server archives.** `deafission` and `desert-behemoths-sandworms-fix` are correctly absent from the `.mrpack` (Pakku refused them) but are present as jars in `-multimc.zip` and `-serverpack.zip`, and are listed in the CurseForge manifest. Whether the platform-mediated CurseForge case is acceptable is a terms question; the MultiMC full-jar bundle is the same unguarded redistribution as defect 1.

5. **Repository weight.** 283 MB tracked: 120.7 MB of KubeJS assets, 43.2 MB of `.github/images/gallery` screenshots, and about 54 MB of committed resource-pack and shader zips (a single 29.7 MB `Vexxed_Visuals_TFC` zip, 18.9 MB `Icon Xaero's`). Plus the 18.8 MB vendored jar. This is sustainable for a 166-contributor project and would not be for ours.

## The published release process is manual, and admits it

The wiki's developer page is unusually candid and worth reading before trusting any automation claim above it: check for mod updates but never update Drippy Loading Screen, FancyMenu, KubeJS `2001.6.5-build.26`, PandaLib, Panda's Falling Trees, TFC Astikor Carts, ModernFix past `5.27.51`, or TMRV past `0.8.1`; copy `pakku-lock.json` into the instance; run `java -jar pakku.jar update <mod>`, then `pakku fetch`, then copy the lock back; run `PakkuLockChecker` from `Tools-Modern` for CurseForge/Modrinth version mismatches; copy `config/crash_assistant/modlist.json` back from the instance; get a real Linux server test; only then publish.

Player-side updates are **clean reinstall**, not an updater. The wiki instructs Prism users to add a new CurseForge instance, work through the "Blocked mods found" dialog, then copy `saves`, `xaero`, `backups`, `options.txt`, `emi.json`, and `emi.css` across, and warns that launcher "update" buttons "frequently do not update the modpack correctly". Server operators extract the server pack and run `start_server`, which uses a bundled `ServerStarter` (`de.hallbz.forge.ServerStarter`, 565 KB, Java 8) driven by `forge-auto-install.txt` and `server_starter.conf` to install Forge on first boot.

## What applies to Mineaeronatics

Current state for comparison: `pack/` is 640 KB with 116 `*.pw.toml` refs (115 Modrinth CDN, 1 pinned CurseForge TMRV fork), 139 indexed files, 21 non-metadata override files; `tools/{build-pack,build-prism-instance,check-pack,verify-pack}.py`; `side-overrides/` present but unpopulated; no KubeJS, no `defaultconfigs/`, no vendored binary; CI validates the index only.

| TFG practice | Verdict for us | Reason |
| --- | --- | --- |
| Vendored, byte-pinned tool (`pakku.jar`) | **Adopt** | We pin Packwiz by pseudo-version string (`v0.0.0-20261014010756-170b22d78595`) in [building.md](../docs/building.md), which is only as stable as the Go module proxy. Recording a SHA-256 for the binary, or committing it, makes the build reproducible the way our archive hashes already claim to be. |
| Glob-negation override split (`!kubejs/assets/**` plus a client copy) | **Adopt when KubeJS lands** | Prevents client-only assets entering the server archive. Our builder enforces side separation but has no negation layer, so this would otherwise be per-file bookkeeping. |
| Changelog-driven `make_pr` / `make_release` plus tag-existence check | **Adopt** | Cheap, and it is the only mechanical part of their release gate. Our gate is manual and per-item; a tag/changelog precondition does not weaken it. |
| Exact-filename pruning of `export: false` from the lock | **Adopt if we add excludable entries** | Their comment records the reason: a key-prefix glob for `ae2` also matched `ae2stuff*`. We have no such list today, but the TMRV entry is the obvious first member. |
| HeadlessMC client+server smoke test in CI | **Adapt, do not adopt as-is** | We already do this on the agent machine with logged evidence. Porting it would still only prove boot and join, which their own wiki says is insufficient — they keep a separate human Linux server test. |
| Bundling unhostable mods into `overrides/` | **Reject as a default; allow only through the gate** | This is the direct cause of defects 1, 2, and 4. Our TMRV CurseForge pin is the same shape of problem, and [the release gate](../docs/distribution-release-gate.md) already blocks it for publication. Keep the per-item evidence model. |
| `mod-director` runtime download | **Reject** | Inert in their own archives (defect 3), and it adds a runtime fetch we cannot hash-verify at install time. |
| Committing resource-pack and shader zips | **Reject** | ~54 MB for them. Our shader is a Modrinth reference with a documented gate entry; do not let zips into `pack/`. |
| Full-jar MultiMC and server archives per release | **Reject** | 1.3 GB of the 1.7 GB per release is redundant with the references. Our Prism bundle is kilobytes because `packwiz-install` resolves refs at launch. |
| `defaultconfigs/` as a separate layer | **Consider** | We have none. A 10–15-player dedicated server needs settings that must not be overwritten by client config sync; this is the Forge/NeoForge mechanism for that. |
| Bootable server pack (`ServerStarter` + `forge-auto-install.txt`) | **Consider** | Our server `.mrpack` is explicitly not bootable and needs `mrpack-install`. Either document a start script or ship a NeoForge auto-install descriptor; the current gap is real for the dedicated-server side of [design.md](../docs/pack-catalog-and-work-orders.md#pack-direction). |
| LGPL-3.0 for pack source, third-party terms separate | **Already aligned** | Our README and LICENSE state the same boundary. |

Two concrete checks this study suggests for `tools/build-pack.py` or `tools/check-pack.py`, both cheap and both catching defects that exist upstream:

1. Fail if a path in `modrinth.index.json` has a basename that also exists under an override directory — that is defect 2, 23 MB of duplicated payload with one guarded and one unguarded copy.
2. Fail if any file under `side-overrides/` and `.pakku`-equivalent manual-override paths collides by filename with an indexed project marked non-redistributable — that is defect 1, which upstream's tool guards for projects but not for manual overrides.

## Open questions not answered here

No TFG archive was installed or run, so nothing above speaks to whether the pack boots, to `pakku export` determinism across runs, to `PakkuLockChecker` behaviour, or to the actual difference in `defaultconfigs/tfc-server.toml` bytes between the client and server archives. The `0.14` branch was not inspected beyond its tip. `Tools-Modern` had no `PakkuLockChecker` directory at the inspected commit despite the wiki referencing it, and the `Actions` repo's `modpack/test` was read but not executed.

## What was adopted

Implemented on 2026-11-17, limited to the items this study marked adopt:

- **Tool byte pin.** `tools/build-pack.py --packwiz-sha256` refuses a Packwiz binary whose SHA-256 does not match; the recorded digest and rationale are in [docs/building.md#packwiz-pin](../docs/building.md#packwiz-pin), and [building.md](../docs/building.md) requires the flag for evidence builds. This is the observable benefit of upstream's vendored jar without the 18.8 MB blob.
- **The two guards this study proposed** are now in both `tools/build-pack.py` and `tools/check-pack.py`: a duplicated artifact basename across references, and an override whose basename matches a reference. The checker additionally fails on any `.jar` or `.zip` under `side-overrides/`, which is the packwiz-visible shape of defects 1 and 4: packwiz has no `redistributable` flag, so the binary file itself is the only detectable proxy. Five checker tests and three builder tests cover them.

Deliberately not adopted, beyond the earlier list: the glob-negation override split waits for KubeJS, because there are no assets to split yet and adding a negation layer to the builder now would be unexercised code. The `defaultconfigs/` layer and a bootable server artifact remain open design questions for the dedicated-server side, not tooling changes.

Two corrections to the guards as proposed earlier in this note. The builder already rejected an override colliding with a mod at the exact same destination path, so only the differing-path case needed new code, and that is what the test exercises. And the "non-redistributable" check cannot be written as intended: with no redistributable flag in packwiz metadata, the first draft inferred it from a missing download URL, which is a different condition and a false signal. The shipped check keys on the binary extension instead, which catches the same two defects without claiming to know a project's terms.
