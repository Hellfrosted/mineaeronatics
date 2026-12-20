## Upstream issue research

* **Search first:** Before asking the user for causes or fixes, search the affected project's official docs, issue tracker, and source using exact error text and mod/version combinations.
* **Verify full context:** Read complete upstream discussions (maintainer replies, follow-ups, closure status) and record matching reports and dispositions.
* **Apply dispositions accurately:** Only apply upstream conclusions when pack versions and setup match. Treat maintainer-confirmed harmless/expected errors as informational, not blockers. Clear an issue only after verifying the pack uses the fixed version or workaround.
* **Isolate findings:** Separate upstream-confirmed behavior, local test results, and unresolved hypotheses. Track distinct unverified gameplay effects as separate checks. If no report exists, state what was checked and investigate independently.
* **Minecraft verification:** Inspect exact pinned JAR metadata/source and test the affected client or dedicated-server path on the agent machine. A successful boot proves startup only—verify world behavior, terrain, multiplayer, and performance separately as relevant.

## Workstation boundary

* Run all iteration and testing on the agent machine (the Debian host). Reserve the user's workstation for final human playtesting after agent testing completes, and release it as soon as client-side testing ends.
* A local test client connects over the machine's LAN address, never Tailscale. Expose the test server on the LAN deliberately: allow TCP and UDP on the game port and TCP on any file server port in the host firewall, and verify reachability from the workstation before launching a client.

<a id="pack-direction"></a>
## Pack direction and priorities

**Problem:** flight technology can skip the progression, danger and logistics that make survival worth playing.

* **Greenfield pack:** Mineaeronatics is a greenfield modpack with zero playtests so far. There are no existing player worlds or saves to preserve; do not add or require migration work, migration tests, or backward-compatibility gates for removals or changes.
* Create and Aeronautics anchor engineering, exploration and logistics. Keep basic flight accessible without programming. Avoid redundant storage and progression-skipping loot. Target 10–15 players on the server and a five-year-old gaming laptop on the client. Shaders stay optional and off by default. The [gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/) plans airships before building.
* Judge every work order and known issue against this direction. Keep Joy of Creation; do not add ScalableLux (Sable incompatibility), standalone JEI or Ars Nouveau. EMI/TMRV is the chosen recipe-viewer stack.
* **Dependency closure:** only mandatory dependencies are real dependencies; `optional` means compat.
* Build and test the full-featured pack first. Compatible CurseForge and Modrinth mods are allowed at intake without a separate license review; pin the exact hosted file and preserve provenance and notices.
* Publish through CurseForge and Modrinth using their supported modpack references and each destination's rules. A listing on one platform does not grant permission to bundle the JAR, rehost it, or include it in an export for the other platform. Verify those permissions at release time and obtain them separately where needed. Intake does not clear the publication gate.

<a id="learn-the-pack"></a>
<a id="pakku-pipeline"></a>
<a id="private-snapshot"></a>
## Snapshots and the pipeline

* A *snapshot* is a frozen set of build inputs plus the archives built from them, identified by SHA-256; a *receipt* applies only to its exact archives. See the [release snapshot](docs/release-snapshot.md), [Pakku manifest](pakku/full-source/pakku.json), [mod registry](research/mod-registry.csv) and [current pack mods](research/pack-mods.csv).
* **Pin:** exact publisher file, sha512+size staged in `run/candidate-intake/artifacts/`.
* **Regen:** run `promote.py` in the gm workspace from committed HEAD inputs (preserve side-chat `DIRECT_ADDS`/`EXCLUDED_FILES` edits verbatim).
* **Build:** `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT` (Java 25, Pakku 1.5.0; refuses existing output, verifies the JAR checksum, runs [`validate-pack.py`](#validate-pack.py)); then `python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack --output /path/to/new/server.zip --java /path/to/java21/bin/java`. Fix inputs, never generated archives; [`audit-pakku.py`](#audit-pakku.py) reports drift without changing pins.
* **Boot test:** fresh dedicated server reaches `Done`, saves, and stops cleanly; restart boot for persistence; SRTG preset boot when worldgen changes. Client verification on the agent machine stops at construction-to-reload because a full join is RAM-bound; defer human joins to the user's workstation.
* **Fence:** run `python3 tools/check.py --self-test` then `python3 tools/check.py`. It runs Ruff, export pins/checksums, CSV schemas, Pakku metadata, and unit tests (including docs and tool coverage), stopping at the first failure. Capture evidence with `python3 tools/receipt.py --label "claim" -- COMMAND` in a dated `research/` record; link maintained facts instead of copying them.
* **Vocabulary:** *pin* = exact publisher file; *regen* = rerun `promote.py` from committed HEAD inputs; *boot test* = dedicated Done + save + clean stop (not gameplay proof); *brief* = decision-ready final summary (what changed, verification, links—never raw logs); *frozen pair* = archived client/server pair trials compare against; *side chat* = delegation thread queuing follow-up work.

<a id="sides-and-overrides"></a>
## Sides and overrides

* Every file has a *side* — client, server, or both. Stage reviewed files at their game-relative paths in the private Pakku inputs for that side, then refresh checksums with [`validate-pack.py`](#validate-pack.py). Tracked files under `overrides/`, [`side-overrides/`](side-overrides/README.md) and [`defaultconfigs/`](defaultconfigs/README.md) are references, not build inputs. Server-environment mods needed in single-player ship on both sides.
* Private `.pakku/` inputs live outside Git and are verified against [`overrides.sha256`](pakku/full-source/overrides.sha256); tracked `overrides/` mirrors them—keep both in sync. Pakku's native exports are a reference list, not a runnable pair: the server ZIP is built from the projected `server.mrpack` by [`build-server-zip.py`](#build-server-zip.py), never from Pakku's native server pack.
* **Config and copied data:** every tracked config or data override must match its pinned mod JAR or exact upstream docs/source. Check filenames, formats and key names before shipping; remove guessed filenames, dead keys, and entries for removed mods. Preserve required notices and provenance; see [licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md).

<a id="build-and-install-a-private-snapshot"></a>
<a id="contributing"></a>
<a id="run-the-fence"></a>
<a id="record-evidence"></a>
<a id="verification-and-evidence"></a>
## Contributing, verification and evidence

* Review the [Pakku manifest, lock, export exceptions and checksums](pakku/full-source/) together. Keep private inputs, credentials, saves and build outputs out of Git. Put shared ignore rules in [.gitignore](.gitignore), not local excludes; follow [.gitattributes](.gitattributes) for line endings.
* Test affected client or server behavior in a fresh instance on the agent machine; reserve the workstation for final human playtesting. A clean boot proves almost nothing: gameplay, terrain, multiplayer and performance can still be broken; local rendered joins and command-driven motion are not human flight tests.
* **Minecraft Modding Tools (`mmt`):** use the source checkout, never published release binaries (releases can lag source). Current agent-machine checkout: `/home/debian/dev/minecraft-modding-tools`; update with `git -C /home/debian/dev/minecraft-modding-tools fetch origin && git -C /home/debian/dev/minecraft-modding-tools pull --ff-only`, then build with `./mmt package` (record the built `build/distributions/mmt.jar` size and checksum). Build with Java 25; CLI use needs JDK 17+ and repo dev tests need Bun 1.4.5. Use `mmt` (`start-check`, `pack-check`, `mixin-check`, `data-check`, `compile`, `fast`, `why`, `perf`, source/loader checks) as a supplementary diagnostic wrapped in [`receipt.py`](#receipt.py); it does not replace fresh client/server tests, gameplay/load checks, or the distribution gate. Its heavy JVM launches must use the runtime gate below. Repo skill `minecraft-modding-tools` (`/skill:minecraft-modding-tools`) carries the invocation workflow and rules.
* From the repo root, using Ruff 0.17.5:

```sh
python3 tools/check.py --self-test
python3 tools/check.py
```

* Record evidence with [`receipt.py`](#receipt.py):

```sh
python3 tools/receipt.py --label "claim" -- COMMAND
```

* A receipt captures command, exit code, output and environment (time, working directory, platform, Python, Git revision/dirty state). Print artifact versions and hashes in the command when they matter. Keep receipts in a dated [research record](research/README.md). Dated records apply only to their named inputs/conditions; superseded builds and retired commands stay readable as history. Keep current claims linked to current receipts; link maintained facts instead of copying them. Save work to its file before messaging a coordinator—the message is a notification, not the record.
* **Build and install:** client → verify archive SHA-256 → **Prism → Add Instance → Import** into a fresh instance. Before the first launch, add `-XX:-UseBASE64Intrinsics` to the instance's **Settings → Java → JVM arguments** for CVE-2026-114938 (or use a vendor build fixed for it), restart the instance, and verify the Java executable Prism uses (Java 21 or 25) with `<java> -XX:-UseBASE64Intrinsics -XX:+PrintFlagsFinal -version`; confirm `bool UseBASE64Intrinsics = false {product} {command line}`. Expect trust warnings for external publishers and embedded patched JARs; do not bypass them on an unverified archive. For private hosting use a scoped, expiring URL. In-place Prism updates and save-preserving rollback are unverified. Server → extract the ZIP into a fresh directory, review and accept the EULA yourself, then use the included start script. Installing just the server MRPACK requires a hash-verifying installer that supports the pinned NeoForge version.

<a id="operating-a-private-server"></a>
<a id="java-runtimes"></a>
<a id="network-exposure"></a>
<a id="worlds-and-rollback"></a>
## Runtime and server safety

* **Intended Minecraft runtimes: Java 21 and Java 25.** Both are supported for client and dedicated server. Java 25 runs C2ME's `natives_math` class-file-69 optimization and the MMT/Pakku build tools; the server ZIP builder's `--java` NeoForge installer step still expects Java 21. For CVE-2026-114938 use a vendor build fixed for it, or set `-XX:-UseBASE64Intrinsics` in the client instance's JVM arguments (see [Build and install](#build-and-install-a-private-snapshot)) or the server's `user_jvm_args.txt` on either runtime; verify the server with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version`, or the client runtime with `<java> -XX:-UseBASE64Intrinsics -XX:+PrintFlagsFinal -version`, and confirm `UseBASE64Intrinsics = false` after restart.
* **One heavy JVM at a time:** run every heavy JVM through `python3 tools/heavy-jvm.py -- COMMAND...`; it takes the exclusive `flock` on `run/candidate-intake/.runtime.lock`, requires `MemAvailable >= 11 GiB`, and records the holder before running (autoresearch lanes share this gate; `.auto/measure.sh` already holds it per lane). If it refuses, wait or report blocked—do not boot anyway. Analysis-class workloads need `Xmx >= 8G`, never 6G.
* **Remote playtest:** accept the EULA yourself in a fresh server directory; enable online mode and an allowlist. Sable uses UDP on the Minecraft TCP port; verify a separate `UDP authentication complete` per client. Chunksmith's optional LOD downloads use TCP on game port + 1; restrict it to intended clients. Record network conditions. Local workstation tests use the LAN address; a host firewall that allows only TCP leaves Sable timing out.
* **Worlds:** back up the complete world off-instance after a clean stop; test a restore in a fresh same-build instance; keep the old server and its untouched save together for rollback. Before admitting untrusted players, verify backup scheduling and restrict backup/retention commands to ops.

<a id="distribution-gate"></a>
<a id="distribution-release-gate"></a>
## Distribution gate

**Blocked.** Private development may continue; no snapshot is approved for publication, rehosting or updates. Current blockers and rights decisions are tracked in [GitHub Issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order), [research/distribution.md](research/distribution.md), and [licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md).

Publication requires the owner to designate an exact snapshot and channel, freeze/hash inputs, inventory every shipped reference and nested asset, and confirm rights, required notices/source, and platform rules. Earlier rights reviews apply only to their frozen inputs. To clear: build twice and compare with [`compare-pack-archives.py`](#compare-pack-archives.py); record SHA-256/SHA-512; inspect files, sides, hashes and notices; install the exact archives cleanly; verify startup and a join; pass the gameplay/load gates; then obtain a human decision for that snapshot and channel. Changed inputs or terms reopen review.

<a id="pack-catalog-and-work-orders"></a>
<a id="work-order"></a>
<a id="playtest-status"></a>
<a id="data-warnings-at-startup"></a>
<a id="known-issues"></a>
<a id="configuration"></a>
## Work orders, known issues and configuration

* Canonical open-work tracker: [GitHub Issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order), with changes proposed and reviewed through pull requests. Add or update issues when work is discovered or completed, link dated evidence/receipts and the PR that closes them, and keep project status, playtest state and log triage in issues and dated [research records](research/README.md), not in this file.
* Dated evidence applies only to its named inputs and conditions; current claims should link to current evidence. Do not paste raw logs or investigation chronology here.
* Configuration lives in tracked [overrides/config](overrides/config/) references and [defaultconfigs](defaultconfigs/README.md); verify keys against the pinned mod JAR or exact upstream source before shipping.

<a id="reference"></a>
<a id="not-public-surface"></a>
## Tool reference

One entry per public tool in `tools/`.

<a id="build-pakku.sh"></a>
`build-pakku.sh` — `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT`: builds the canonical private MRPACK pair into a new directory; refuses existing output, verifies the Pakku JAR checksum, and runs [`validate-pack.py`](#validate-pack.py) first. Learn: [Snapshots and the pipeline](#snapshots-and-the-pipeline).

<a id="build-server-zip.py"></a>
`build-server-zip.py` — `python3 tools/build-server-zip.py --source server.mrpack --output server.zip [--java JAVA21]`: builds a bootable dedicated-server ZIP from the projected server MRPACK (NeoForge installed in place, client mods filtered, configs/overrides applied, start script included). Starts nothing and does not accept the EULA; the ZIP is distribution material under the distribution gate. Learn: [Distribution gate](#distribution-gate).

<a id="check.py"></a>
`check.py` — `python3 tools/check.py [--self-test]`: runs the verification fence (Ruff, export pins/checksums, CSV schemas, Pakku metadata, unit tests), stopping at the first failure; `--self-test` proves failing checks are refused. Learn: [Verification and evidence](#verification-and-evidence).

<a id="heavy-jvm.py"></a>
`heavy-jvm.py` — `python3 tools/heavy-jvm.py [--lock-file PATH] [--meminfo PATH] -- COMMAND...`: runs one heavy JVM under the shared runtime lock and 11 GiB memory gate; refuses with exit 75 when locked or short on memory, records the holder, and releases the lock on exit. Tests may pass temporary lock/meminfo paths. Learn: [Runtime and server safety](#runtime-and-server-safety).

<a id="audit-pakku.py"></a>
`audit-pakku.py` — `python3 tools/audit-pakku.py [--source SOURCE] [--inventory]`: reports read-only drift from the reviewed Pakku lock and external-pin policy; `--inventory` lists all pins offline. Learn: [Snapshots and the pipeline](#snapshots-and-the-pipeline).

<a id="validate-pack.py"></a>
`validate-pack.py` — `python3 tools/validate-pack.py`: validates tracked export pins and override checksums before builds/tests; no arguments. `validate-csvs.py` applies the same before-build refusal to tracked research CSVs (pinned header schemas, no blank rows, contiguous `row` ids). Learn: [Sides and overrides](#sides-and-overrides).

<a id="receipt.py"></a>
`receipt.py` — `python3 tools/receipt.py --label LABEL [--out FILE] -- COMMAND...`: turns a command into a receipt (command, exit code, output, environment). Learn: [Verification and evidence](#verification-and-evidence).

<a id="compare-pack-archives.py"></a>
`compare-pack-archives.py` — `python3 tools/compare-pack-archives.py REFERENCE_DIR CANDIDATE_DIR [--reference-path PATH]`: read-only semantic comparison of client/server MRPACK pairs; `--reference-path` limits the reference side and candidate extras still fail. Learn: [Verification and evidence](#verification-and-evidence).

**Not public surface:** `audit-versions.py` is a shared library with no CLI; `compat-generate.py` is trial apparatus for dated research records; `validate-csvs.py` is the internal CSV validator. Pakku manifest and lock are build inputs, not exports. Coverage is enforced by `tests/test_docs.py`: every file in `tools/` is either an entry above or named here.

## Balance tuning loop

* Trigger: user request only. Every run sweeps the full power framework ([power-balance.md](research/power-balance.md) + [power-generation.csv](research/power-generation.csv)); formula estimates from config/CSV suffice except unknown formulas needing in-game metering.
* Scoring: `score = typical_power / input_score` (input_score minimum 1), scored separately per type (kinetic SU rows, FE rows). Exclude converters (priced via source rows), modifiers, propulsion, placeholders, and creative-tier reference rows from medians/targeting; judge the median row against the pre-cut median.
* Band: in-band when score is within **[0.25x, 5x] of its type median**; out-of-band gets a knob proposal toward the nearer band edge, preserving method identity, capped at **±50% per knob per sweep**. Second axis: flag for explicit disposition (exempt/cap/rescore/verify-first, recorded in [power-balance.md](research/power-balance.md) before knobs move) if typical SU/block exceeds 10x the type median or typical absolute power exceeds 32,768 SU; a flag is not an auto-nerf.
* Checkpoint: one final brief only—knob diff table (`config_knob`, old → new), expected power deltas, per-change justification; whole-diff approval; no mid-run questions.
* Apply/verify/record: edit tracked override + private input + sha256; rebuild pair/ZIP; dedicated boot (Done + save + clean stop); client construction check when client mixins/configs are touched. On boot failure, bisect the diff automatically, apply the passing half, re-brief the failing remainder. Update CSV values/notes, append [power-balance.md](research/power-balance.md), commit and push, final brief. One sweep = one commit (bisect remainder as a follow-up commit).
* Guardrails: creative-tier reference sources are never retuned without explicit user ask; Steam Engines are endgame-anchor exempt (code-fixed per boiler level, out of band by design; rescore on in-game metering proof of a knob); no method is removed by a balance run; every applied change boots clean before commit.

## Evidence and docs map

* Dated evidence in `research/` applies only to its named inputs and conditions; `run/` and `runs/` paths are local, not in a clone.
* Tool commands: [Tool reference](#reference). Module/provenance: [mineaero-core/README.md](mineaero-core/README.md), [vendor/alternate-current/README.md](vendor/alternate-current/README.md), [licenses/OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md), [server-baseline/README.md](server-baseline/README.md), [research/README.md](research/README.md).
* Remaining tracked docs: [README](README.md), [CHANGELOG](CHANGELOG.md), [release receipts](docs/release-snapshot.md), module/legal READMEs above, and dated evidence under `research/`/`analysis/`.

<!-- OPENWIKI:START -->

## OpenWiki

This repository has a generated `openwiki/` evidence index. It is optional just-in-time context, not required startup reading.

- Do not enumerate, preload, or search wikis at task start. Use retrieval when the user asks for it, when unfamiliar architecture or dependency behavior materially affects the task, or when source inspection leaves an important uncertainty. Stop once the question is grounded.
- When those conditions apply and OpenWiki retrieval tools are available, use `openwiki_search` for just-in-time context and `openwiki_read` for the relevant complete sections. If search returns `workspace_required`, ask which listed workspace to use and retry with its ID.
- Use `openwiki_list_workspaces` or `openwiki_list_wikis` when workspace membership itself needs to be discovered.
- If the retrieval tools are unavailable, read `openwiki/quickstart.md` and follow its links to the relevant pages.
- Treat source code and tests as authoritative. A brief's unknowns and review items are verification gaps, not automatic requirements.
- Prefer the narrowest quiet validation that proves the changed behavior. Preserve complete failure output.

Use the repository's documented maintenance process to refresh generated pages after source changes. Check its configuration and completed runs before relying on automatic updates. Do not hand-edit generated OpenWiki pages unless explicitly asked; prefer updating source code/docs and let OpenWiki regenerate.

<!-- OPENWIKI:END -->

## Past-thread mistake rules

Recurring failure modes from earlier threads. These are working rules; their dated history lives in research records, not here.

* Never hand-write CSV rows or add columns in an ad-hoc script; update `tools/validate-csvs.py` with any schema change, and let the fence enforce pinned headers and ids.
* Keep living-doc and OpenWiki links resolving when docs move; preserve the old anchor id as an alias on the new heading when renaming one.
* Do not launch duplicate parallel work for one ask; search/list existing threads first and reuse or link them.
* Long-running loops keep their next action and state in the tracking GitHub issue (or autoresearch state file). Ending a turn is not a checkpoint; post a short progress update at phase boundaries.
* Do not reject or escalate on a false blocker; search upstream disposition first (see [Upstream issue research](#upstream-issue-research)).
* Test on the agent machine before asking for workstation playtesting; keep the workstation boundary and LAN firewall rules.
* Claims need receipts and current evidence; a boot is not gameplay proof.
* Obvious next step: do the work. Genuinely user-owned decisions: ask with the T3 question tool and options, never as a plain-text approval round.
* In cleanup or prune diffs, report the net diff; do not run a formatter pass over touched files unless asked.
* Slash commands (`/goal-*`, `/autoresearch`) only act as commands; if posted as chat text, verify activation before assuming state.
