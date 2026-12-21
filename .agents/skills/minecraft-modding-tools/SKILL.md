---
name: minecraft-modding-tools
description: Use when the user invokes /skill:minecraft-modding-tools or asks for MMT (Noisemaker111/minecraft-modding-tools), ModPackToolKit (Hellfrosted/ModPackToolKit), pack jar/dependency/conflict scanning, crash-log mod attribution, or dependency-aware mod bisection — source-built diagnostics alongside this modpack's receipt/fence process.
---

# Minecraft modding diagnostics (MMT + ModPackToolKit)

Supplementary diagnostics for this NeoForge 1.21.1 pack. They never replace `tools/check.py`,
`tools/receipt.py` or the boot/client gates. Use source-built binaries only; never fetch a release asset.

## Upstream sources and binaries

- **MMT** — `https://github.com/Noisemaker111/minecraft-modding-tools`, checkout at
  `/home/debian/dev/minecraft-modding-tools`. Update:
  `git -C /home/debian/dev/minecraft-modding-tools fetch origin && git -C /home/debian/dev/minecraft-modding-tools pull --ff-only`.
  Rebuild with Java 25: `cd /home/debian/dev/minecraft-modding-tools && ./mmt package`
  (runs `java tools/cli/Bootstrap.java . package --json`). Record build JAR size and checksum.
  Treat MMT as read-only upstream; never edit its source to work around a result.
- **ModPackToolKit** — `https://github.com/Hellfrosted/ModPackToolKit`, checkout at
  `/home/debian/dev/modpack-toolkit` (version `0.1.0`, GPL-3.0, no release tags). Update the same
  way, then build the CLI-only static binary:
  `cd /home/debian/dev/modpack-toolkit && CGO_ENABLED=0 go build -tags cli_only -o build/modpacktoolkit .`
  `go.mod` pins Go 1.27.5; with older Go let `GOTOOLCHAIN=auto` fetch it. Record binary size and checksum.
  Local source modifications are allowed here to fit the pack better (checks, false positives,
  report fields); rebuild, record what/why/new checksum, and keep the modified checkout outside this repo.

## Running the tools

- **MMT:** `java -jar build/distributions/mmt.jar ...` or `./mmt ...`; check `./mmt help` and each
  command's `help` for flags. Use `start-check` for loader/mixin startup, `pack-check` for
  jar/loader/dependency/conflict or world-reopen checks, `mixin-check`/`data-check` for targeted jars,
  `why` for the first real error in a log, `perf`/spark for profiling, and `compile`/`fast` for
  source-level diagnostics.
- **ModPackToolKit:** `build/modpacktoolkit scan <path> -json` prints one JSON document on stdout
  (diagnostics on stderr); `version` prints the version. Add `-md` for Markdown,
  `-out report.json|report.md` to write a file, `-online` for Modrinth SHA-1 identity/title/category
  enrichment, `-updates` for newer Modrinth releases (requires online), `-curseforge` for CurseForge
  fingerprint matching (`CURSEFORGE_API_KEY`; `MODRINTH_TOKEN` for private/draft access). Prefer
  environment keys; never write secrets into reports or the repo. Exit codes: `0` clean, `1`
  usage/scan error, `2` scan completed with error-severity problems (still read the output).
  Point `scan` at the instance/server root containing `logs/` to include log and crash attribution;
  point at `mods/` only to skip logs. Static checks cover duplicate mod IDs/files, missing required
  deps, ambiguous embedded providers, incompatible/breaks conflicts, version ranges, loader/game
  mismatch, manifest hash mismatches, unsafe paths, unreferenced mods and hanging libraries.
- **Bisection:** ModPackToolKit's dependency-aware bisection moves suspect jars across launch rounds,
  pins dependents/required mods, writes `journal.json` before the first move and restores on every
  exit path. Run on a throwaway copy, never authoritative private inputs or a running test server;
  recover an interrupted run with `modpacktoolkit -recover <instance-or-mods-dir>`.
- **Limits:** jar-in-jar inspection is one level deep; logs are a static snapshot (no live tailing);
  online deps from Modrinth are not merged into resolution; no mixin/config editing or auto-fix; no
  game execution. Use the CLI (`scan`, `-cli`); never open the Fyne GUI on the headless Debian host.
  Leave `MODPACKTOOLKIT_PROFILE` unset unless profiling the tool (`localhost:6060`).

## Profiling and crash triage

- Spark's normal background profiling starts after boot and misses mod loading. For boot profiling,
  set `mixin.feature.spark_profile_launch=true` in the test instance's
  `config/modernfix-mixins.properties`, launch Java with `-Dmodernfix.profileSaveToFile=true`, and
  wait for the log confirming the profile was written (export can outlast the stop timeout) before
  stopping. The profile is typically `profile-launch.sparkprofile` in the run directory. Enable
  `backgroundProfiler` in `config/spark/config.json` only when a post-boot profile is wanted.
- In a `.sparkprofile`, separate launch/mod-loading phases from post-`Done` ticks and attribute
  self-time by thread and method. Strip hidden-class `$$Lambda/0x...` suffixes before matching
  classes to JARs; vanilla/platform loading often hides mod work nested under vanilla methods.
- For a live hang or crash, the watchdog crash report's thread dump (`Server thread` state and full
  stack) is authoritative: read the transformed stack (`TRANSFORMER/<mod>@...`) and mixin chain,
  not just the headline exception or first log line. An unexpected watchdog exit or `Can't keep up!`
  stall means the test is not a clean pass.

## Repo rules

- Capture evidence through `python3 tools/receipt.py --label "..." -- COMMAND`; record what was
  tested and what remains untested.
- Heavy JVM launches (MMT game launches/profiling and client/server boots, not a standalone
  ModPackToolKit scan) go through `tools/heavy-jvm.py` / the runtime gate in
  [AGENTS.md](../../../AGENTS.md#runtime-and-server-safety): one at a time under the shared lock
  and 11 GiB memory gate. Use `/var/opencode-tmp/` or gitignored scratch for runs/copies; never
  commit test artifacts, reports, downloaded mod files or third-party sources.
- Launch long-running boots, profilers and file servers with
  `systemd-run --user --unit=<name> --collect -- ...`, record the unit name, wait for an explicit
  readiness marker (not fixed sleeps), and check/stop the unit before declaring the host idle.
- Tool findings are leads, not gameplay proof. Never modify pack inputs, configs or lockfiles on a
  tool suggestion alone; apply changes only when the user asks or a work order directs, then sync
  tracked overrides/private inputs, hashes and verification per
  [AGENTS.md](../../../AGENTS.md#sides-and-overrides). Verify against pinned JARs/configs and a
  fresh boot or client test as the claim requires.
- For client joins use the LAN address and TCP+UDP on the game port (Sable), never Tailscale; leave
  workstation testing to the user unless asked. If authorized, time-box it, verify firewall rules
  and reachability first, watch the server process/timeline/exit marker during the session, and
  stop servers/file servers and release the workstation immediately when testing ends or crashes.
