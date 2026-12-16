---
name: minecraft-modding-tools
description: Use when the user invokes /skill:minecraft-modding-tools or asks for MMT (Noisemaker111/minecraft-modding-tools), ModPackToolKit (Hellfrosted/ModPackToolKit), pack jar/dependency/conflict scanning, crash-log mod attribution, or dependency-aware mod bisection — source-built diagnostics alongside this modpack's receipt/fence process.
---

# Minecraft modding diagnostics (MMT + ModPackToolKit)

Both tools are supplementary diagnostics for this pack (NeoForge 1.21.1). They do not replace `tools/check.py`, `tools/receipt.py`, or the pack's boot/client gates. Use source-built binaries only; never fetch a release asset.

## Pinned sources and binaries

### Minecraft Modding Tools (MMT)

- Source: `https://github.com/Noisemaker111/minecraft-modding-tools` at `/home/debian/dev/minecraft-modding-tools`, commit `168770352795b6fd7a08e3a4dd4f43537b5961e0`.
- Build from source with Java 25: `cd /home/debian/dev/minecraft-modding-tools && ./mmt package` (runs `java tools/cli/Bootstrap.java . package --json`).
- Expected JAR: `build/distributions/mmt.jar`, 5,774,444 bytes, SHA-256 `783ae2705ec544d3d1b9ccbb6cb467a454b9d9f6981ffc9590ba898195a94a35`.
- Before use, verify `git -C /home/debian/dev/minecraft-modding-tools rev-parse HEAD` equals the pin and the JAR checksum matches. If missing or mismatched, rebuild from source.
- MMT is treated as a pinned upstream tool: do not edit its source to work around a result; apply pack-side fixes only when the user asks or a work order directs.

### ModPackToolKit

- Source: `https://github.com/Hellfrosted/ModPackToolKit` at `/home/debian/dev/modpack-toolkit`, commit `3be114c7d98e26dc0ca1b92cb5a4373955db1143` (no release tags upstream; version `0.1.0`, GPL-3.0).
- Build the CLI-only static binary from source (no CGO/GUI/X11):
  `cd /home/debian/dev/modpack-toolkit && CGO_ENABLED=0 go build -tags cli_only -o build/modpacktoolkit .`
  `go.mod` pins Go 1.27.5; with an older installed Go, let `GOTOOLCHAIN=auto` fetch the toolchain.
- Expected binary: `build/modpacktoolkit`, 13 MB, SHA-256 `eb9a8008728474ecde2f859b81d2a743494a5e5898705ce055e285027f93e4ad`.
- Before use, verify `git -C /home/debian/dev/modpack-toolkit rev-parse HEAD` equals the pin and the binary checksum matches. If missing or mismatched, rebuild from source.
- **Local modifications are allowed for this tool:** modify the ModPackToolKit source as you see fit to fit the situation better — add checks the pack needs, fix false positives, adjust report fields or output — then rebuild the CLI binary and record what changed, why, and the new checksum. Keep the modified source checkout outside the pack repo; do not commit GPL source or binaries into the pack repository.

## Choosing and running the tool

### Use MMT for

- `start-check` for fast loader/mixin startup checks; `pack-check` for jar/loader/dependency/conflict or world-reopen checks.
- `mixin-check`/`data-check` for targeted jars; `why` to find the first real error in a log; `perf` and spark for profiling; `compile`/`fast` for source-level diagnostics.
- Check current syntax with `./mmt help` and the tool's own `help` output; flags vary by command. Invoke via `java -jar build/distributions/mmt.jar ...` or the `./mmt` wrapper.

### Use ModPackToolKit for

- Static pack inventory and dependency/conflict checks across a mods folder, Prism/MultiMC/CurseForge zip, or `.mrpack`: duplicate mod IDs or files, missing required deps, ambiguous embedded providers, incompatible/breaks conflicts, version-range evaluation, loader/game-version mismatch, manifest hash mismatches, unsafe declared paths, unreferenced mods, and hanging libraries (detected libraries with no transitive dependents).
- Log and crash attribution: scans `<root>/logs/*.log` (newest 50, 8 MiB tail each) and `<root>/crash-reports/*.txt` and ties error lines or `Mod ID:`/`Mod File:` fields to scanned mods. Point `scan` at the instance/server root containing `logs/` and `crash-reports/` when you want attribution; pointing at only `mods/` skips logs.
- Dependency-aware crash bisection (GUI/manual-launch flow): moves suspect jars in/out across launch rounds, keeps dependents and required mods pinned, writes `journal.json` before the first move, and restores jars on every exit path. Run bisection on a throwaway copy, never on authoritative private inputs or a running test server; if a run is interrupted, recover with `modpacktoolkit -recover <instance-or-mods-dir>`.
- Typical invocation: `build/modpacktoolkit scan <path> -json` prints exactly one JSON document on stdout (diagnostics on stderr). Add `-md` for Markdown, `-out report.json|report.md` to write a file, `-online` for Modrinth SHA-1 identity/title/category enrichment, `-updates` for newer Modrinth releases (requires online), `-curseforge` for CurseForge fingerprint matching (needs `CURSEFORGE_API_KEY`; `MODRINTH_TOKEN` for private/draft access). Prefer environment keys; never write secrets into reports or the repo. `build/modpacktoolkit version` prints the version.
- Exit codes: `0` clean, `1` usage/scan error, `2` scan completed but found error-severity problems (still read the JSON/report). In CLI-only builds use `scan` (or `-cli`); never try to open the Fyne GUI on a headless Debian agent machine.
- Limits: jar-in-jar inspection is one level deep; logs are a static snapshot (no live tailing); online deps from Modrinth are not merged into resolution; no mixin/config editing or auto-fix; no execution of the game — combine with fresh boot/client tests for gameplay proof.
- `MODPACKTOOLKIT_PROFILE=1` starts pprof on `localhost:6060`; leave it unset unless profiling the tool.

## Rules for this repository

- Capture evidence through `python3 tools/receipt.py --label "..." -- COMMAND`. Record what was tested and what remains untested.
- Heavy JVM rule: one heavy JVM at a time under `run/candidate-intake/.runtime.lock` with `MemAvailable >= 11 GiB`; this applies to MMT game launches/profiling and client/server boots, not to a standalone ModPackToolKit scan. Use `/var/opencode-tmp/` or gitignored scratch for tool runs/copies; never commit test artifacts, reports, downloaded mod files, or third-party sources.
- Never modify pack inputs, configs, or lockfiles based only on a tool suggestion (MMT or ModPackToolKit). Apply changes only when the user asks (or a work order directs), then sync tracked overrides/private inputs, hashes, and verification per AGENTS.md.
- A tool finding is a lead, not gameplay proof: verify against the pinned JARs/configs and a fresh boot or client test as the claim requires.
- For client joins, use the LAN address and TCP+UDP on the game port (Sable), never Tailscale; leave workstation testing for the user unless asked.
