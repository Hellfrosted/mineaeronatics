# Hands-on staged-overlay trial receipts — 2026-11-22

Companion runtime evidence for `research/candidate-reconsideration-2026-11-22.md`. This file
records only what was actually executed on the agent machine; it does not change the
reconsideration dispositions, the authoritative manifest/lock, or any release decision.

## 1. Scope and boundary

- Fresh agent-machine instance and disposable world under
  `runs/2026-11-22-05-32-49-04f9c8/instances/` and `instances-filtered/`. The user's
  workstation was not used.
- Trials were staged in a separate overlay built from the authoritative pair, not in the
  authoritative tree. This run did **not** edit `research/w10-pakku-slice/full-source/pakku.json`
  or `pakku-lock.json`. (The working-tree diff there adds `diegesis-api` and
  `handson-delight`; both files are dated 2026-11-20 10:46, which predates this run's
  2026-11-22 05:32 start, so that diff is a separate earlier task and is out of scope here.)
- Exact publisher file names, URLs and SHA-512 hashes are recorded in
  `evidence/stage-and-download.json`, `evidence/overlay-inventory.json`,
  `evidence/client-install.json` and `evidence/server-install.json`.
- Publication/distribution remains **BLOCKED**; no licensing or release work was done.

## 2. Staging verified

- `stage.py` produced the overlay source and both instances; `build-overlay*.sh` and
  `install-instances.py` installed NeoForge 21.1.266 and the overlay JARs. Loaded-JAR
  inventories are in `evidence/overlay-inventory.json` (28 KB) and the install logs.
- The staging record is complete enough to reproduce the exact artifacts; local SHA-256
  verification per publisher SHA-512 is the gate for any follow-up baseline adoption.

## 3. Explicit candidate failures — one TRIAL, one REJECT

First unfiltered boot: `evidence/server-boot-result.json` shows `exit_code 0` but
`ready false`, `ModLoadingException: Loading errors encountered`. This is **not** a
successful boot. Full failure output is preserved in `evidence/server-boot-console.log`.

| Candidate | Version | Failed gate | Exact error | Disposition |
| --- | --- | --- | --- | --- |
| chunky | 1.4.23 (`LuFhm4eU`) | Dedicated-server boot with Chunksmith | "The original Chunky mod is installed alongside Chunksmith. They share internal classes and will conflict - remove the Chunky jar and keep only Chunksmith." | REJECT (owner decision 2026-11-23: Chunksmith is a Chunky fork and feature superset; keep only Chunksmith) |
| create-fantasizing-again | 1.2.1-1.21.1 (`K7O1CgV2`) | Dedicated-server mod initialization | "Critical injection failure: Redirector cfa$acceptSturdyGirder(...) in create_fantasizing.mixins.json:TrackBlockItemMixin from mod create_fantasizing failed injection check, (0/1) succeeded. Scanned 0 target(s). No refMap loaded." | TRIAL (not silently dropped) |

Source: `evidence/trial-failures.json` and `evidence/server-boot-console.log`. The cascade
also hit `createrailwaysnavigator`, `rechiseledcreate` and `aeronautics` via the same mixin
transformer error; those are collateral to the create-fantasizing injection failure, not
independent new findings. Per the task boundary, a failed gate keeps the candidate as TRIAL
with the exact failing check. For `chunky`, the owner additionally decided on 2026-11-23 to
REJECT it outright: the pinned Chunksmith is a Chunky fork and feature superset (LOD rendering,
world-enter pregen, plugin mode) and refuses to coexist with it, so only Chunksmith is kept.

## 4. Filtered overlay: successful server boot and Spark sample

- `evidence/filtered-server-boot-result.json`: `ready true`, `exit_code 0`,
  `Done (8.416s)! For help, type "help"`, `ready_seconds 37.06`, `elapsed_seconds 106.13`,
  `children_max_rss_kb 2,922,624` (~2.79 GiB), `children_cpu_seconds 222.36`.
- `evidence/server-log-analysis.json` records 150 `create_geology` recipe path errors and the
  Done line. The remaining console errors are pre-existing baseline issues (tectonic
  resource-condition warnings, Sable "Unknown block" physics-tag warnings for
  `copycats`/`framedblocks`, a `createdeco:placard` recipe parse error, AllTheLeaks
  `VarHandler is null`, and HTTP timeouts). They are recorded as informational and are not
  claimed to be caused by any staged addition.
- Spark profiler ran roughly one minute; two uploads:
  `https://spark.lucko.me/1DpuMTn28K` and `https://spark.lucko.me/nYzNx7K9yq`. This is a
  fixed post-load sample only — it is not worldgen, long-run, or A/B proof of performance.

## 5. Client join — UNRESOLVED (gate NOT passed)

- `evidence/screen-probe-results.json`: `joined false`, `passed false`, `server_exit 0`,
  screenshot `evidence/stalled-client.png`, `local_offline_profile_only true`,
  `startup_only true`.
- The screenshot shows a loading screen, not an in-world connection. Client logs
  (`evidence/join-client-console.log`, `join-retry-client-console.log`,
  `screen-probe-client-console.log`) end with repeated
  `java.net.http.HttpConnectTimeoutException` and `X connection to :99 broken (explicit
  kill or server shutdown)`; no `joined the game` line was captured.
- Therefore the filtered **server boot** is proven, but **world join, terrain, multiplayer,
  Sable ship behavior, client rendering and client performance are NOT proven**. These remain
  open gates on the affected candidates. A fresh controlled two-client loopback join is
  required; this run does not clear it.

## 6. Static configuration diagnostics — false positives, runtime evidence unchanged

- `evidence/config-format-check.json`: `lithostitched.json` and `tectonic.json` are valid
  JSON5 (with comments) and match the baseline (`json5_valid true`, `baseline_match true`).
  Earlier plain-JSON parser findings were false positives; the files were not rewritten.
- `evidence/yaml-format-check.json`: `krypton_fnp.yaml` valid and baseline-matching;
  `nerb/server.yaml` valid with no baseline copy; both flagged `nonblocking_lint true`.
- `evidence/shader-file-check.json`: `ph_lights.json`, `world0/voxy.json` and
  `world-1/voxy.json` match baseline SHA-256 and are shader preprocessor input, not JSON —
  a JSON parser does not apply.
- The screen/probe helper's remaining static diagnostics (optional-stdin access) are tool
  issues, not pack issues. No runtime evidence was altered while addressing them.

## 7. Outcome

- One shortlisted ADD candidate (`create-fantasizing-again`) failed a concrete gate in this
  trial and stays TRIAL with the exact error above. `chunky` was rejected outright by owner
  decision on 2026-11-23 (Chunksmith is a Chunky fork and feature superset; keep only
  Chunksmith). All other staged candidates keep their report dispositions pending their own
  isolated behavior/performance gates.
- Disposition history: `chunky` moved from ADD to REJECT on 2026-11-23, then the owner
  directed further ADD changes the same day (synaxis, the Vanilla Backport cluster, TMRV
  Updated fork and The Ponderer). Current authoritative counts live in
  `research/candidate-reconsideration-ledger-2026-11-22.csv`; these receipts record trial
  evidence only and do not re-derive the disposition tally.
- No authoritative manifest/lock edit and no publication. This is private, reference-only
  evidence awaiting review.

## Paths

- Report: `research/candidate-reconsideration-2026-11-22.md`
- Ledger: `research/candidate-reconsideration-ledger-2026-11-22.csv`
- Staged-pin evidence: `runs/2026-11-22-02-28-50-4d99ea/evidence/staged-pin-evidence.csv`
- Trial evidence directory: `runs/2026-11-22-05-32-49-04f9c8/evidence/`
- This receipts file: `research/candidate-trial-receipts-2026-11-22.md`
- Authoritative dispositions: `research/candidate-reconsideration-ledger-2026-11-22.csv`;
  the report carries a doc map at the top. This file records runtime evidence only.
