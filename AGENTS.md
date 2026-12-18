## Upstream issue research

* **Search first:** Before asking the user for causes or fixes, search the affected project's official docs, issue tracker, and source using exact error text and mod/version combinations.
* **Verify full context:** Read complete upstream discussions (maintainer responses, follow-ups, closure status) and record matching reports and dispositions.
* **Apply dispositions accurately:** Only apply upstream conclusions when pack versions and setup match. Treat maintainer-confirmed harmless/expected errors as informational, not blockers. Only mark issues cleared after verifying the pack uses the fixed version or workaround.
* **Isolate findings:** Separate upstream-confirmed behavior, local test results, and unresolved hypotheses; track distinct unverified gameplay effects as separate checks. If no report exists, state what was checked and investigate independently.
* **Minecraft verification:** Inspect exact pinned JAR metadata/source and test the affected client or dedicated-server path on the agent machine. A successful boot only proves startup—separately verify world behavior, terrain, multiplayer, and performance as relevant.

## Workstation boundary

* Run all iteration and testing on the agent machine (the Debian host). Reserve the user's workstation strictly for final human playtesting after agent testing completes, and release it as soon as client-side testing ends.
* A local test client connects over the machine's LAN address, never Tailscale. Expose the test server on the LAN deliberately: allow TCP and UDP on the game port and TCP on any file server port in the host firewall, and verify reachability from the workstation before launching a client.

<a id="pack-direction"></a>
## Pack direction and priorities

**Problem:** flight technology can skip the progression, danger and logistics that make survival worth playing.

* Create and Aeronautics anchor engineering, exploration and logistics. Keep basic flight accessible without programming. Avoid redundant storage and progression-skipping loot. Target 10–15 players on the server and a five-year-old gaming laptop on the client. Shaders stay optional and off by default. The [gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/) plans airships before building.
* Every work order and known issue is judged against this direction. Keep Joy of Creation; do not add ScalableLux (Sable incompatibility), standalone JEI or Ars Nouveau. EMI/TMRV is the chosen recipe-viewer stack (TMRV's advanced adapter showed zero recipes).
* **Dependency closure:** only mandatory dependencies are real dependencies; `optional` means compat.
* Build and test the full-featured pack first. Allow compatible mods from CurseForge and Modrinth without a separate license review at intake. Pin the exact hosted file and preserve its provenance and notices.
* Publish through CurseForge and Modrinth using their supported modpack references and each destination’s rules. A listing on one platform does not grant permission to bundle the JAR, rehost it, or include it in an export for the other platform. Verify those permissions at release time and obtain them separately where needed. This intake policy does not clear the publication gate.

<a id="learn-the-pack"></a>
<a id="pakku-pipeline"></a>
<a id="private-snapshot"></a>
## Snapshots and the pipeline

* A *snapshot* is a frozen set of build inputs plus the archives built from them, identified by SHA-256; a *receipt* applies only to its exact archives. Archive hashes: [release snapshot](docs/release-snapshot.md). Versions: [Pakku manifest](pakku/full-source/pakku.json). Mod universe: [mod registry](research/mod-registry.csv) / [current pack mods](research/pack-mods.csv).
* **Pin:** exact publisher file, sha512+size staged in `run/candidate-intake/artifacts/`.
* **Regen:** run `promote.py` in the gm workspace from committed HEAD inputs (preserve side-chat `DIRECT_ADDS`/`EXCLUDED_FILES` edits verbatim).
* **Build:** `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT` (Java 25, Pakku 1.5.0; refuses existing output, verifies JAR checksum, runs [`validate-pack.py`](#validate-pack.py)); then `python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack --output /path/to/new/server.zip --java /path/to/java21/bin/java`. Fix inputs, never generated archives; [`audit-pakku.py`](#audit-pakku.py) reports drift without changing pins.
* **Boot test:** fresh dedicated server reaches `Done`, saves, stops cleanly; restart boot for persistence; SRTG preset boot when worldgen changes. Client verification on this machine stops at construction-to-reload; full join is RAM-bound (19 GiB), so defer human joins to the user's workstation.
* **Fence:** `python3 tools/check.py --self-test` then `python3 tools/check.py` (Ruff 0.17.5 pinned in CI, export pins/checksums, Pakku inventory, CSV schemas, unit tests including docs fence); stops at first failure. Capture evidence with `python3 tools/receipt.py --label "claim" -- COMMAND` into a dated `research/` record; link maintained facts instead of copying them.
* **Vocabulary:** *pin* = exact publisher file; *regen* = rerun `promote.py` from committed HEAD inputs; *boot test* = dedicated Done + save + clean stop (not gameplay proof); *brief* = decision-ready final summary (what changed, verification, links—never raw logs); *frozen pair* = archived client/server pair trials compare against; *side chat* = delegation thread queuing follow-up work.

<a id="sides-and-overrides"></a>
## Sides and overrides

* Every file has a *side* — client, server, or both. Stage reviewed files at their game-relative paths in the private Pakku inputs for that side, then refresh checksums with [`validate-pack.py`](#validate-pack.py). Tracked files under `overrides/`, [`side-overrides/`](side-overrides/README.md) and [`defaultconfigs/`](defaultconfigs/README.md) are references, not build inputs. Server-environment mods needed in single-player ship on both sides.
* Private `.pakku/` inputs live outside Git and are verified against [`overrides.sha256`](pakku/full-source/overrides.sha256); tracked `overrides/` mirrors them—keep both in sync. Pakku's native exports are a reference list, not a runnable pair: the server ZIP is built from the projected `server.mrpack` by [`build-server-zip.py`](#build-server-zip.py), never from Pakku's native server pack. Tracked Geology recipe fixes ship on both sides, not the experimental lowercase aliases.
<a id="build-and-install-a-private-snapshot"></a>
* **Build and install:** client → verify archive SHA-256 → **Prism → Add Instance → Import** into a fresh instance. Expect trust warnings for external publishers and embedded patched Alternate Current; do not bypass them on an unverified archive. For private hosting use a scoped, expiring URL. In-place Prism updates and save-preserving rollback are unverified. Server → extract the ZIP into a fresh directory, review/accept the EULA yourself, then use the included start script. Installing just the server MRPACK requires a hash-verifying installer that supports the pinned NeoForge version.

<a id="contributing"></a>
<a id="run-the-fence"></a>
<a id="record-evidence"></a>
<a id="verification-and-evidence"></a>
## Contributing, verification and evidence

* Review the [Pakku manifest, lock, export exceptions and checksums](pakku/full-source/) together. Keep private inputs, credentials, saves and build outputs out of Git. Put shared ignore rules in [.gitignore](.gitignore), not local excludes; follow [.gitattributes](.gitattributes) for line endings. Preserve notices and provenance.
* Search official docs, issues and source for exact errors and pinned versions. Read maintainer follow-ups and distinguish upstream findings from local results. Test the affected client or server in a fresh instance on the agent machine; reserve the user's workstation for final human playtesting. A clean boot proves almost nothing: gameplay, terrain, multiplayer or performance can still be broken; local rendered joins and command-driven motion are not human flight tests.
* **Minecraft Modding Tools (`mmt`):** use the source checkout, never the published release binaries (releases can lag the source by months). Current agent-machine checkout: `/home/debian/dev/minecraft-modding-tools`; fetch and use the latest upstream commit (`git -C /home/debian/dev/minecraft-modding-tools fetch origin && git -C /home/debian/dev/minecraft-modding-tools pull --ff-only`) and build from source with `./mmt package` (record the built `build/distributions/mmt.jar` size and checksum). Build with Java 25; CLI use needs JDK 17+ and repo dev tests need Bun 1.4.5. Use `mmt` (`start-check`, `pack-check`, `mixin-check`, `data-check`, `compile`, `fast`, `why`, `perf`, source/loader checks) as a supplementary diagnostic, wrapped in [`receipt.py`](#receipt.py); it does not replace fresh client/server tests, gameplay/load checks, or the distribution gate. Its server and game launches are heavy JVMs and must respect the runtime gate below. Repo skill `minecraft-modding-tools` (`/skill:minecraft-modding-tools`) carries the invocation workflow and rules.
* From the repo root, using the Ruff version pinned in [CI](.github/workflows/validate.yml):

```sh
python3 tools/check.py --self-test
python3 tools/check.py
```

* Record evidence with [`receipt.py`](#receipt.py):

```sh
python3 tools/receipt.py --label "claim" -- COMMAND
```

* A receipt captures command, exit code, output and environment (time, working directory, platform, Python, Git revision/dirty state); print artifact versions and hashes in the command when they matter. Keep it in a dated [research record](research/README.md). Dated records apply only to their named inputs/conditions; superseded builds and retired Packwiz commands stay readable as history; current claims link to current receipts. Keep facts where they are maintained; link instead of copying them.

<a id="operating-a-private-server"></a>
<a id="java-runtimes"></a>
<a id="network-exposure"></a>
<a id="worlds-and-rollback"></a>
## Runtime and server safety

* **Intended Minecraft runtimes: Java 21 and Java 25.** Both are intended for the modpack's client and dedicated server. C2ME's `natives_math` submodule is packaged as class-file 69 (Java 25), so Java 21 disables that optimization while C2ME core continues to run; Java 25 can run it. Java 25 also runs Pakku and MMT builds, and the server ZIP builder's `--java` NeoForge installer step still expects Java 21. For CVE-2026-114938 use a vendor build fixed for it, or set `-XX:-UseBASE64Intrinsics` for the client/HotSpot server `user_jvm_args.txt` on either runtime; verify with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version` after restart.
* **One heavy JVM at a time:** run every heavy JVM through `python3 tools/heavy-jvm.py -- COMMAND...`; it takes the exclusive `flock` on `run/candidate-intake/.runtime.lock`, requires `MemAvailable >= 11 GiB`, and records the holder before running the command (autoresearch lanes share this gate; `.auto/measure.sh` already holds it per lane). If it refuses, wait or report blocked—do not boot anyway. Analysis-class workloads need `Xmx >= 8G`, never 6G.
* **Remote playtest:** accept the EULA yourself in a fresh server directory; enable online mode and an allowlist. Sable uses UDP on the Minecraft TCP port; verify a separate `UDP authentication complete` per client. Chunksmith's optional LOD downloads use TCP on game port + 1; restrict it to intended clients. Record network conditions. Local workstation tests use the LAN address; a host firewall that allows only TCP leaves Sable timing out.
* **Worlds:** back up the complete world off-instance after a clean stop; test a restore in a fresh same-build instance; keep the old server and its untouched save together for rollback. Fast Async Backups does not schedule backups and exposes backup/retention commands to non-ops—restrict or replace before admitting untrusted players.

<a id="distribution-gate"></a>
<a id="distribution-release-gate"></a>
## Distribution gate

**Blocked.** Private development may continue; no snapshot is approved for publication, rehosting or updates. Publication requires the owner to designate an exact snapshot and channel, freeze/hash inputs, inventory every shipped reference and nested asset, and confirm rights, required notices/source and platform rules. Earlier [rights reviews](research/distribution.md#distribution-and-licensing-review) apply only to their frozen inputs.

- **Complementary:** Do not upload the shader ZIP. Verify the exact file, credit and platform terms; for an off-platform archive or update feed, obtain exact-channel clarification or review a shader-free variant ([license](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt)).
- **TMRV Updated 0.9.4:** the CurseForge CDN fails Modrinth upload validation; exact source mapping and component rights remain open ([evidence](research/distribution.md#tmrv-updated-094-version-specific-distribution-evidence)).
- **Copied configs and data:** resolve Sparse Structures MIT/CC0 provenance, Tectonic's incomplete MIT notice, Create: Connected comment and loot-table obligations, ServerCore and newer datapacks ([notices](licenses/OVERRIDE-NOTICES.md) · [review](research/distribution.md#expanded-override-provenance-and-distribution-review)).
- **Embedded JARs:** review the [patched Alternate Current](vendor/alternate-current/README.md) and every JAR in the runnable server ZIP as bundled material.
- **Unreleased mods:** Create Aviate, SeedGen Vulkanite and Caves Reflowing stay out until they release, an exact file is pinned for 1.21.1 NeoForge, compatibility/gameplay/load gates pass, and the pack's LOD path is checked (Distant Horizons was removed in 0.1.4). Open blockers and clearance details are above.

To clear: build via [Build and install](#build-and-install-a-private-snapshot) twice and compare with [`compare-pack-archives.py`](#compare-pack-archives.py); record archive SHA-256/SHA-512; inspect files, sides, hashes and notices. Install the exact archives cleanly, verify startup and a join ([evidence](#verification-and-evidence)), then pass the [gameplay/load gates](#pack-catalog-and-work-orders). Publication requires a human decision for that snapshot and channel; changed inputs or terms reopen review. [Expanded inventory](research/distribution.md) · [channel scope](research/distribution.md#distribution-channel-evidence-hosted-packs-and-direct-downloads)

<a id="pack-catalog-and-work-orders"></a>
<a id="work-order"></a>
<a id="playtest-status"></a>
<a id="data-warnings-at-startup"></a>
<a id="known-issues"></a>
<a id="configuration"></a>
## Work orders, known issues and configuration

Canonical open-work checklist: [docs/work-order.md](docs/work-order.md). Add new items there when discovered and tick them with dated evidence when done.

1. Run the authenticated two-player flight, docking and reconnect checks in the [playtest checklist](research/archive/nov-2026-receipts.md#human-playtest-acceptance), starting from the current pair ([0.1.4/0.1.5 receipt](research/promotions.md#trial-promotion-2026-12-13-014)). Local rendered joins and command-driven motion are not human flight tests.
2. Test survival progression separately with the [exact-JAR Geology alias trial](research/archive/nov-2026-receipts.md#recipe-defect-and-isolated-mitigation). Stock Geology 6.0.2 skips 75 uppercase recipe paths; four restored actions do not prove full progression ([pin history](research/archive/nov-2026-receipts.md#w3-geology-and-tfmg-pin-history)).
3. Measure frame pacing, optional shaders, new terrain generation and 10–15-player load. [Chunk workload evidence](research/archive/nov-2026-receipts.md#stock-dedicated-chunk-workload) does not establish a GA2 speedup or stall-free flight.
4. Freeze candidates during the controls. Defer Windows transport, voice and publication. (Create Deco shipped in 0.1.3; Simulated Copycats was removed again in 0.1.5 — [0.1.4/0.1.5 receipt](research/promotions.md#trial-promotion-2026-12-13-014).) [Candidate decisions](research/candidate-decisions.md) · [mod registry](research/mod-registry.csv) · [current pack mods](research/pack-mods.csv).

* **Known issues:** Tectonic #377/#482 overlay warning is informational (Fabric overlay condition parsed on NeoForge; local boots clean), not an explanation for same-seed terrain variation. C2ME's dedicated client-module warning is harmless log noise (`clientSideOnly` ignored; client mixins in the common list; upstream #57 WAI). Lithium/ModernFix `getTemperature` overlap is harmless (identical overwrites; ModernFix applies first). Veil/Sodium's declared incompatibility is bypassed by Veil Bonk 0.3.4; revisit when Sable ships Veil >=4.5.3. OpenLoader guards suppress 16 Connected catalyst errors without Dye Depot; the present-item drop branch remains untested. Aether: Basic Ores was removed.
* **Configuration:** tracked files live in [config references](overrides/config/) — Connected restrictions, Sparse Structures spacing, Tectonic height changes, generated ServerCore defaults — and [server defaults](defaultconfigs/README.md), which spell out separate Create and physics limits. GA2 stays CPU-first with takeover disabled; its experimental settings live in `config/` on both sides. Every tracked config file format and key must be checked against the pinned mod JAR (or its exact upstream docs/source) before shipping; remove guessed filenames, dead keys and keys for removed mods.

<a id="reference"></a>
<a id="not-public-surface"></a>
## Tool reference

One entry per public tool in `tools/` (trial apparatus listed at the end).

<a id="build-pakku.sh"></a>
`build-pakku.sh` — `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT`: builds the canonical private MRPACK pair into a new directory; refuses existing output, verifies the Pakku JAR checksum, runs [`validate-pack.py`](#validate-pack.py) first. Learn: [Pakku pipeline](#snapshots-and-the-pipeline).

<a id="build-server-zip.py"></a>
`build-server-zip.py` — `python3 tools/build-server-zip.py --source server.mrpack --output server.zip [--java JAVA21]`: builds a bootable dedicated-server ZIP from the projected server MRPACK (NeoForge installed in place, client mods filtered, configs/overrides applied, start script included). The ZIP holds resolved mods and is a distribution artifact under the [distribution gate](#distribution-gate). Starts nothing; does not accept the EULA.

<a id="check.py"></a>
`check.py` — `python3 tools/check.py [--self-test]`: verification fence (Ruff, export pins/checksums, Pakku metadata, unit tests), same locally and in CI, stops at first failure; `--self-test` proves failing checks are refused. Learn: [Verification and evidence](#verification-and-evidence).

<a id="heavy-jvm.py"></a>
`heavy-jvm.py` — `python3 tools/heavy-jvm.py [--lock-file PATH] [--meminfo PATH] -- COMMAND...`: runs one heavy JVM under the shared runtime lock and 11 GiB memory gate; refuses with exit 75 when the lock is held or memory is short, records the holder, and releases the lock when the command exits. Tests pass temporary lock/meminfo paths; production uses `run/candidate-intake/.runtime.lock` and `/proc/meminfo`. Learn: [Runtime and server safety](#runtime-and-server-safety).

<a id="audit-pakku.py"></a>
`audit-pakku.py` — `python3 tools/audit-pakku.py [--source SOURCE] [--inventory]`: reports read-only drift from the reviewed Pakku lock and external-pin policy; `--inventory` lists all pins offline. Learn: [Snapshots and the pipeline](#snapshots-and-the-pipeline).

<a id="validate-pack.py"></a>
`validate-pack.py` — `python3 tools/validate-pack.py`: validates tracked export pins and override checksums before a build/test run; no arguments. Learn: [Sides and overrides](#sides-and-overrides). Internal `validate-csvs.py` applies the same before-build refusal to tracked research CSVs (pinned header schemas, no blank rows, contiguous `row` ids).

<a id="receipt.py"></a>
`receipt.py` — `python3 tools/receipt.py --label LABEL [--out FILE] -- COMMAND...`: turns a command into a receipt (command, exit code, output, environment). Learn: [Verification and evidence](#verification-and-evidence).

<a id="compare-pack-archives.py"></a>
`compare-pack-archives.py` — `python3 tools/compare-pack-archives.py REFERENCE_DIR CANDIDATE_DIR [--reference-path PATH]`: read-only semantic comparison of client/server MRPACK archive pairs; `--reference-path` limits the reference side, candidate extras still fail. Learn: [Verification and evidence](#verification-and-evidence), [Snapshots and the pipeline](#snapshots-and-the-pipeline).

**Not public surface:** `audit-versions.py` is a shared library with no CLI. `compat-generate.py` is trial apparatus for dated research records, not a supported entry point. One-off trial tools `install-tmrv-local.py`, `make-tmrv-test-mrpack.py` and `stage-geology-recipe-trial.py` were deleted in the 2026-12-13 ponytail-audit cleanup, PR #3. Pakku manifest and lock are build inputs, not exports. Coverage is enforced by `tests/test_docs.py`: every file in `tools/` is either an entry above or named here.

## Balance tuning loop

* Trigger: user request only. Every run sweeps the full power framework (`research/power-balance.md` + `research/power-generation.csv`); formula estimates from config/CSV suffice except unknown formulas needing in-game metering.
* Scoring: `score = typical_power / input_score` (input_score minimum 1), scored separately per type (kinetic SU rows, FE rows). Exclude converters (priced via source rows), modifiers, propulsion, placeholders, and creative-tier reference rows from medians/targeting; the median row itself is judged against the pre-cut median.
* Band: in-band when score is within **[0.25x, 5x] of its type median**; out-of-band gets a knob proposal toward the nearer band edge, preserving method identity, capped at **±50% per knob per sweep**. Second axis: flag for explicit disposition (exempt/cap/rescore/verify-first, recorded in `research/power-balance.md` before knobs move) if typical SU/block exceeds 10x the type median or typical absolute power exceeds 32,768 SU; a flag is not an auto-nerf.
* Checkpoint: one final brief only—knob diff table (`config_knob`, old → new), expected power deltas, per-change justification; whole-diff approval; no mid-run questions.
* Apply/verify/record: edit tracked override + private input + sha256; rebuild pair/ZIP; dedicated boot (Done + save + clean stop); client construction check when client mixins/configs are touched. On boot failure, bisect the diff automatically, apply the passing half, re-brief the failing remainder. Update CSV values/notes, append `research/power-balance.md`, commit + push, final brief. One sweep = one commit (bisect remainder as a follow-up commit).
* Guardrails: creative-tier reference sources are never retuned without explicit user ask; Steam Engines are endgame-anchor exempt (code-fixed per boiler level, out of band by design; rescore on in-game metering proof of a knob); no method is removed by a balance run; every applied change boots clean before commit.

## Evidence and docs map

* Dated evidence in `research/` applies only to its named inputs and conditions; `run/` and `runs/` paths are local, not in a clone. Tool commands: [Tool reference](#reference). Module/provenance: [mineaero-core/README.md](mineaero-core/README.md), [vendor/alternate-current/README.md](vendor/alternate-current/README.md), [licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md), [server-baseline/README.md](server-baseline/README.md), [research/README.md](research/README.md).
* Remaining tracked docs: [README](README.md) (landing), [CHANGELOG](CHANGELOG.md), [release receipts](docs/release-snapshot.md), module/legal READMEs above, and dated evidence under `research/`/`analysis/`.

<!-- OPENWIKI:START -->

## OpenWiki

This repository has a generated `openwiki/` evidence index. It is optional just-in-time context, not required startup reading.

- Do not enumerate, preload, or search wikis at task start. Use retrieval when the user asks for it, when unfamiliar architecture or dependency behavior materially affects the task, or when source inspection leaves an important uncertainty. Stop once the question is grounded.
- When those conditions apply and OpenWiki retrieval tools are available, use `openwiki_search` for just-in-time context and `openwiki_read` for the relevant complete sections. If search returns `workspace_required`, ask which listed workspace to use and retry with its ID.
- Use `openwiki_list_workspaces` or `openwiki_list_wikis` when workspace membership itself needs to be discovered.
- If the retrieval tools are unavailable, read `openwiki/quickstart.md` and follow its links to the relevant pages.
- Treat source code and tests as authoritative. A brief's unknowns and review items are verification gaps, not automatic requirements.
- Prefer the narrowest quiet validation that proves the changed behavior. Preserve complete failure output.

Use the repository's documented maintenance process to refresh generated pages after source changes. Check its configuration and completed runs before relying on automatic updates. Do not hand-edit generated OpenWiki pages unless explicitly asked; prefer updating source code/docs and letting OpenWiki regenerate.

<!-- OPENWIKI:END -->

## Past-thread mistake rules

From the 2026-12-14 review of all 88 past top-level threads + 76 subagents in this repo (wiki: agent-workspace `wiki/mineaeronatics-mistake-classes-2026-12-14.md`), plus the 2026-12-15 coordinator follow-up corrections. A class counts at ≥2 occurrences; judgment rows have no repo enforcement by design — that is stated, not hidden.

| Mistake class | Rule | Enforced by |
| --- | --- | --- |
| CSV/ledger corruption (shifted/dropped rows, dropped columns) | Never hand-write CSV rows or add columns in an ad-hoc script; update `tools/validate-csvs.py` with any schema change | `tools/check.py` → `csv schemas` (pinned headers, local + CI), `017b9c1` |
| Stale generated-doc links | Keep tracked OpenWiki and living-doc links resolving when docs move; preserve old anchors with an id alias | `tools/check.py` → unit tests (`tests/test_docs.py` checks living docs plus `openwiki/*.md`) |
| RAM contention (concurrent JVMs) | One heavy JVM on this host; launch through the shared gate wrapper | `tools/heavy-jvm.py` refuses held lock or <11 GiB (`tests/test_heavy_jvm.py`); `.auto/receipt_cleanup.runtime_lane` (autoresearch lanes) |
| Duplicate parallel launches of one ask | Search/list threads for the same ask first; reuse or link, never launch a twin | Judgment (T3 thread lifecycle) |
| Stop-at-checkpoint / résumé churn | A long loop's work order carries its own next action + state file; ending a turn is not a checkpoint | Judgment; autoresearch `.auto/` state |
| False blocker / premature reject | Search upstream disposition before escalating (see above) | Judgment (Upstream issue research section) |
| Workstation before agent-machine testing | Agent machine first, human playtest last (see above) | Judgment (Workstation boundary section) |
| Formatter churn in cleanup diffs | Deletion/prune tasks report net diff; no formatter pass over touched files unless asked | Judgment |
| Handoff message loss (`thread_not_found`) | Save work to its file before messaging any coordinator; the message is a notification, not the record | Judgment |
| Slash command sent as chat text | `/goal-*`, `/autoresearch` only act as commands; if posted as text, verify activation before assuming state | Judgment |
| Claim before verify | Receipts before claims; a boot is not gameplay proof (see above) | `tools/check.py --self-test`; `tools/receipt.py` |
| Plain-text questions / approval rounds | Obvious next step: just do it. Genuinely the user's call: ask through the T3 question tool with options, never plain text | Judgment (T3 interaction surface) |
| Silent long-running work | Post a short state update at every phase boundary and delegate return; long loops keep their next action and state in a file | Judgment; autoresearch `.auto/` state |
| Unverified config schema / guessed keys | Check file format and key names against the pinned mod JAR or exact upstream docs/source before shipping; remove guessed or dead config entries | Judgment; `AGENTS.md` Configuration section |
| Local test server over Tailscale / half-open firewall | Local client joins use the LAN address; open TCP+UDP on the game port and TCP on the file port, and verify reachability first | Judgment; `AGENTS.md` Runtime and server safety section |
