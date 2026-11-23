# Candidate in-game trials — 2026-11-23

Systematic agent-machine trials of candidates the authoritative ledger marks `ADD` (permission to stage and test) with a retrievable exact artifact. This file records what was actually executed. It does not change dispositions, the authoritative manifest/lock, or release status. Publication remains BLOCKED.

## Scope and method

- **Population:** 88 `ADD` rows in [the authoritative ledger](candidate-reconsideration-ledger-2026-11-22.csv). 65 have a direct HTTPS artifact (Modrinth CDN or CurseForge CDN) with either a publisher SHA-512 or a hash captured locally from the exact download. 23 have only a CurseForge project page and remain on the hash-capture gate.
- **Baseline:** the freshly rebuilt `run/rebuild-singleplayer-sides-20261123/server.zip` (extracted for trials, with `eula=true` set locally for private testing) and the W10-verified client from `run/w10-migration.B7Sy5V/runtime/client`, both copied per trial with `cp -a --reflink=auto`; the authoritative tree was not edited. An earlier pass using `run/current-verified-server` was discarded because that older baseline omits current pins such as Copycats.
- **Artifacts:** every JAR was downloaded from its exact URL and verified against the ledger SHA-512; where the ledger had no hash, the local SHA-512 was captured and recorded. Extra libraries named in the staged implementation proposal were fetched from exact Modrinth version IDs and hash-verified.
- **Server trial:** one candidate per fresh copy, dedicated boot on a unique loopback port, wait for `Done`, in-game console probes (`forge tps`, `save-all flush`, `stop`), clean exit and save check.
- **Client trial:** one candidate per fresh copy, launch under Xvfb with the pinned NeoForge 21.1.266 runtime, then a loopback join to that candidate's staged server, world screenshot, console probes, save and clean shutdown.
- **Evidence:** per-candidate JSON, full server/client logs and screenshots under `runs/candidate-trials-20261123/`. Results are aggregated by `runs/candidate-trials-20261123/summarize.py`.

## Limits

A successful boot or join is startup and registration evidence, not gameplay, progression, balance, worldgen, multiplayer load or performance proof. Per-candidate behavior gates in the [staged implementation proposal](candidate-reconsideration-2026-11-22.md#staged-implementation-proposal) still apply. A failed gate is recorded verbatim; it does not by itself flip a disposition.

## Results

_Pending completion of the trial runs._
