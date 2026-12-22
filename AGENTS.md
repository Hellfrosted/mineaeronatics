# Mineaeronatics agent guide

Durable context: how this repository works now. Dated evidence lives in Git history and [work-order issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order).

## Pack direction

**Problem:** flight technology can skip the progression, danger and logistics that make survival worth playing.

* **Greenfield:** zero playtests, no worlds to preserve; never add migration or backward-compatibility gates.
* Create and Aeronautics anchor engineering, exploration and logistics. Basic flight stays accessible without programming; no redundant storage or progression-skipping loot. Target 10–15 server players and a five-year-old gaming laptop; shaders optional and off by default. Use the [gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/) to plan airships.
* Keep Joy of Creation; never add ScalableLux (Sable incompatibility), standalone JEI or Ars Nouveau. EMI/TMRV is the recipe-viewer stack. Judge every issue/change against this direction.
* **Dependencies:** only mandatory deps are real deps; `optional` means compat.
* Build/test the full-featured pack first. Compatible CurseForge/Modrinth mods need no separate intake license review: pin the exact hosted file and preserve provenance/notices. Publication permissions are separate ([Distribution gate](#distribution-gate)).

## Workstation boundary

* Iterate/test on the Debian agent machine; reserve the user's workstation for final human playtesting and release it as soon as client testing ends.
* Test clients use the LAN address, never Tailscale. Open TCP+UDP on the game port (plus TCP on any file-server port) in the host firewall and verify workstation reachability before launch.

## Upstream issue research

* **Search first:** use the project's official docs, issue tracker and source with exact error text and mod/version combinations before asking the user.
* **Read it all:** record matching reports and dispositions; apply only when pack versions/setup match. Maintainer-confirmed harmless errors are informational; clear an issue only with the fixed version or workaround.
* **Isolate findings:** keep upstream-confirmed behavior, local tests and hypotheses separate; track distinct unverified gameplay effects separately. If no report exists, state what was checked and investigate.
* **Verify in Minecraft:** inspect exact pinned JAR metadata/source and test the affected client or dedicated-server path. A boot proves startup only; verify world behavior, terrain, multiplayer and performance separately.

## Snapshots and the pipeline

* **Snapshot** = frozen build inputs + archives built from them (SHA-256); a **receipt** covers only its exact archives. Inputs: [Pakku manifest](pakku/full-source/pakku.json), [mod registry](research/mod-registry.csv), [pack mods](research/pack-mods.csv).
* **Pin:** exact publisher file, sha512+size in `run/candidate-intake/artifacts/`. **Regen:** `promote.py` in the gm workspace (`run/gm`, agent-local) from committed HEAD; preserve side-chat `DIRECT_ADDS`/`EXCLUDED_FILES` edits verbatim.
* **Build:** `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT` (Java 25, Pakku 1.5.0; refuses existing output, verifies the JAR checksum, runs [`validate-pack.py`](#validate-pack.py)); then `python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack --output /path/to/new/server.zip --java /path/to/java21/bin/java`. Fix inputs, never generated archives; [`audit-pakku.py`](#audit-pakku.py) reports drift read-only.
* **Boot test:** fresh dedicated server reaches `Done`, saves and stops cleanly; restart once for persistence; SRTG preset boot when worldgen changes. Agent-machine client verification stops at construction-to-reload (full join is RAM-bound); human joins are workstation work.
* **Fence/receipts:** [`check.py`](#check.py) ([Verification and evidence](#verification-and-evidence)) and [`receipt.py`](#receipt.py); link facts, don't copy them.
* **Vocabulary:** *pin* exact publisher file · *regen* rerun `promote.py` from HEAD · *boot test* dedicated Done + save + clean stop (not gameplay proof) · *brief* decision-ready summary (no raw logs) · *frozen pair* archived pair trials compare against · *side chat* delegation thread queueing follow-ups.

## Sides and overrides

* Every file has a *side* (client, server or both). Stage reviewed files at game-relative paths in private Pakku inputs for that side, add each hash to `pakku/full-source/overrides.sha256`, and run [`validate-pack.py`](#validate-pack.py). Tracked `overrides/`, [`side-overrides/`](side-overrides/README.md), [`defaultconfigs/`](defaultconfigs/README.md) and `modrinth-overrides/` are references, not build inputs. Server-environment mods needed in single-player ship on both sides. `modrinth-overrides/` mirrors `.pakku/modrinth-overrides/` and holds projected-channel-only override files listed in `export-pins.json` `modrinth_overrides`; `modrinth_override_removals` lists base overrides omitted from that projection (full pack unchanged).
* Private `.pakku/` inputs live outside Git and are verified against [`overrides.sha256`](pakku/full-source/overrides.sha256); tracked overrides mirror them—keep both in sync. Pakku native exports are reference lists, not a runnable pair: build the server ZIP from the projected `server.mrpack` with [`build-server-zip.py`](#build-server-zip.py), never Pakku's native server pack.
* **Config/copied data:** tracked overrides must match their pinned JAR or exact upstream docs/source. Verify filenames, formats and keys before shipping; remove guessed files, dead keys and entries for removed mods. Preserve required notices/provenance: [OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md).

## Verification and evidence

* Review [pakku/full-source/](pakku/full-source/) manifest, lock, export exceptions and checksums together. Keep private inputs, credentials, saves and build outputs out of Git; shared ignores in [.gitignore](.gitignore), not local excludes; line endings follow [.gitattributes](.gitattributes).
* Test affected client/server behavior in a fresh instance on the agent machine; reserve the workstation for final human playtesting. A clean boot proves almost nothing: gameplay, terrain, multiplayer and performance can still be broken; rendered joins and command motion are not human flight tests.
* Fence from the repo root with Ruff 0.17.5 (repo `.venv` if `python3 -m ruff` is unavailable):

```sh
python3 tools/check.py --self-test
python3 tools/check.py
```

* Evidence with [`receipt.py`](#receipt.py):

```sh
python3 tools/receipt.py --label "claim" -- COMMAND
```

* Receipts record command, exit code, output and environment (time, cwd, platform, Python, git revision/dirty). Print versions/hashes when relevant; post receipts/dated evidence in the tracking issue or Git history; link facts, never raw logs/chronology in docs. Save work to its file before messaging a coordinator—it is a notification, not the record.
* **Minecraft Modding Tools (`mmt`):** source-built supplemental diagnostic through [`receipt.py`](#receipt.py); build, invocation and profiling rules live in repo skill `minecraft-modding-tools` (`/skill:minecraft-modding-tools`). Never a replacement for boot/client tests, gameplay/load checks or the distribution gate; heavy JVM launches use the runtime gate below.
* **Never hand-write CSV rows or add columns ad hoc;** update `tools/validate-csvs.py` for schema changes; the fence enforces pinned headers and ids.

## Build and install a private snapshot

* **Client:** verify archive SHA-256 → Prism → Add Instance → Import into a fresh instance. Before first launch add `-XX:-UseBASE64Intrinsics` to Settings → Java → JVM arguments for CVE-2026-114938 (or use a vendor-fixed build), restart, and verify as in [Runtime and server safety](#runtime-and-server-safety). Trust warnings for external publishers and embedded patched JARs are expected; never bypass them on an unverified archive. Use a scoped, expiring URL for private hosting. In-place Prism updates and save-preserving rollback are unverified.
* **Server:** extract into a fresh directory, review and accept the EULA yourself, use the included start script. Installing from the server MRPACK follows the manual, reference-based [server install guide](SERVER-INSTALL.md) (official NeoForge 21.1.266 installer, hash-verified publisher references, applied overrides); the private bundled `server.zip` stays a boot-test artifact only under the [Distribution gate](#distribution-gate).

## Runtime and server safety

* **Java 21 and Java 25 are supported** for client and dedicated server. Java 25 runs C2ME's `natives_math` class-file-69 optimization and the MMT/Pakku build tools; the server ZIP builder's `--java` NeoForge installer step expects Java 21.
* **CVE-2026-114938:** use a vendor-fixed build, or set `-XX:-UseBASE64Intrinsics` in the client instance's JVM arguments or the server's `user_jvm_args.txt` on either runtime. Verify with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version` (server) or `<java> -XX:-UseBASE64Intrinsics -XX:+PrintFlagsFinal -version` (client) and confirm `UseBASE64Intrinsics = false` after restart.
* **One heavy JVM at a time:** use [`heavy-jvm.py`](#heavy-jvm.py) for every heavy JVM. It takes the exclusive `flock` on `run/candidate-intake/.runtime.lock`, requires `MemAvailable >= 11 GiB`, records the holder, exits 75 when locked or short, and releases on exit. `.auto/measure.sh` already holds it per autoresearch lane. If refused, wait or report blocked—do not boot anyway. Analysis workloads need `Xmx >= 8G`, never 6G.
* **Remote playtest:** accept the EULA yourself in a fresh server directory; enable online mode and an allowlist. Sable uses UDP on the Minecraft TCP port; verify a separate `UDP authentication complete` per client. Chunksmith's optional LOD downloads use TCP on game port + 1; restrict to intended clients. Record network conditions; use the LAN address—a TCP-only host firewall leaves Sable timing out.
* **Worlds:** back up the complete world off-instance after a clean stop; test a restore in a fresh same-build instance; keep the old server and untouched save together for rollback. Before admitting untrusted players, verify backup scheduling and restrict backup/retention commands to ops.

## Distribution gate

**Blocked.** Private development continues; no snapshot is approved for publication, rehosting or updates. Blockers and rights decisions: [GitHub Issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order). Publication requirements, platform rules, project restrictions and open rights questions live in [research/distribution.md](research/distribution.md); per-artifact provenance and notices in [OVERRIDE-NOTICES.md](licenses/OVERRIDE-NOTICES.md); required credits and the listing credit/terms block in [CREDITS-AND-TERMS.md](licenses/CREDITS-AND-TERMS.md). Changed inputs or terms reopen review.

## Work orders and configuration

* Open-work tracker: [GitHub Issues](https://github.com/Hellfrosted/mineaeronatics/issues?q=is%3Aissue+is%3Aopen+label%3Awork-order); changes go through pull requests. Add/update issues for discovered or completed work, link evidence/receipts and the closing PR; keep status, playtest state and log triage in issues, not docs.
* Config lives in tracked [overrides/config](overrides/config/) references and [defaultconfigs](defaultconfigs/README.md); verify keys against the pinned mod JAR or exact upstream source before shipping.

<a id="reference"></a>
## Tool reference

One row per public tool in `tools/`.

| Tool | Command and behavior | Learn |
|---|---|---|
| <a id="build-pakku.sh"></a>`build-pakku.sh` | `bash tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT [--modrinth-target]` — canonical private MRPACK pair into a new directory; refuses existing output, verifies the Pakku JAR checksum and runs [`validate-pack.py`](#validate-pack.py). `--modrinth-target` omits the `modrinth_split` external pins, overlays `modrinth_overrides` and applies `modrinth_override_removals` in the projected pair (Modrinth-channel build); without it the full/private pair keeps the full mod set and shared overrides. | [Snapshots and the pipeline](#snapshots-and-the-pipeline) |
| <a id="build-server-zip.py"></a>`build-server-zip.py` | `python3 tools/build-server-zip.py --source server.mrpack --output server.zip [--java JAVA21]` — bootable dedicated-server ZIP from the projected server MRPACK (NeoForge installed in place, client mods filtered, configs/overrides applied, start script); starts nothing, accepts no EULA, distribution material under the gate. | [Distribution gate](#distribution-gate) |
| <a id="check.py"></a>`check.py` | `python3 tools/check.py [--self-test]` — verification fence (Ruff, export pins/checksums, CSV schemas, Pakku metadata, unit tests), stopping at the first failure; `--self-test` proves failing checks are refused. | [Verification and evidence](#verification-and-evidence) |
| <a id="heavy-jvm.py"></a>`heavy-jvm.py` | `python3 tools/heavy-jvm.py [--lock-file PATH] [--meminfo PATH] -- COMMAND...` — one heavy JVM under the shared lock and 11 GiB gate; exit 75 when locked or short on memory; records/releases the holder. Tests may pass temporary lock/meminfo paths. | [Runtime and server safety](#runtime-and-server-safety) |
| <a id="audit-pakku.py"></a>`audit-pakku.py` | `python3 tools/audit-pakku.py [--source SOURCE] [--inventory]` — read-only drift from the reviewed Pakku lock and external-pin policy; `--inventory` lists all pins offline. | [Snapshots and the pipeline](#snapshots-and-the-pipeline) |
| <a id="validate-pack.py"></a>`validate-pack.py` | `python3 tools/validate-pack.py` — validates tracked export pins (including `modrinth_split`/`modrinth_overrides`/`modrinth_override_removals`) and override checksums before builds/tests; no arguments. `validate-csvs.py` gives tracked research CSVs the same refusal (pinned headers, no blank rows, contiguous `row` ids). | [Sides and overrides](#sides-and-overrides) |
| <a id="receipt.py"></a>`receipt.py` | `python3 tools/receipt.py --label LABEL [--out FILE] -- COMMAND...` — turns a command into a receipt (command, exit code, output, environment). | [Verification and evidence](#verification-and-evidence) |
| <a id="compare-pack-archives.py"></a>`compare-pack-archives.py` | `python3 tools/compare-pack-archives.py REFERENCE_DIR CANDIDATE_DIR [--reference-path PATH]` — read-only semantic comparison of client/server MRPACK pairs; `--reference-path` limits the reference side, candidate extras still fail. | [Verification and evidence](#verification-and-evidence) |

**Not public surface:** `audit-versions.py` is a shared library with no CLI; `compat-generate.py` is trial apparatus; `validate-csvs.py` is the internal CSV validator. Pakku manifest and lock are build inputs, not exports. Coverage is enforced by `tests/test_docs.py`: every file in `tools/` is either a row above or named here.

## Balance tuning loop

Trigger: user request only. The full procedure, scoring, bands, guardrails and sweep record rules live in [power-balance.md](research/power-balance.md#balance-tuning-loop) and [power-generation.csv](research/power-generation.csv).

## Working rules

* Keep living-doc links resolving; change the pinned anchor list in `tests/test_docs.py` only with an explicit old-anchor alias on the new heading.
* Do not duplicate parallel work for one ask; search/list existing threads and reuse or link them.
* Long-running loops keep next action and state in the tracking issue (or autoresearch state file); ending a turn is not a checkpoint—post a brief progress update at phase boundaries.
* Do not escalate a false blocker; search upstream disposition first ([Upstream issue research](#upstream-issue-research)).
* Claims need receipts and current evidence; a boot is not gameplay proof.
* Obvious next step: do the work. Genuinely user-owned decisions: T3 question tool with options, never a plain-text approval round.
* Cleanup/prune diffs report the net diff; do not format untouched files unless asked.
* Slash commands (`/goal-*`, `/autoresearch`) only act as commands; if posted as chat text, verify activation before assuming state.

## Docs map

[README](README.md) · [research](research/README.md) · [distribution](research/distribution.md) · [power balance](research/power-balance.md) · [defaultconfigs](defaultconfigs/README.md) · [side-overrides](side-overrides/README.md) · [server-baseline](server-baseline/README.md) · [server install](SERVER-INSTALL.md) · [mineaero-core](mineaero-core/README.md) · [Alternate Current](vendor/alternate-current/README.md) · [OVERRIDE-NOTICES](licenses/OVERRIDE-NOTICES.md). Paths under `run/` or `runs/` are local to the agent machine, not in a clone.
