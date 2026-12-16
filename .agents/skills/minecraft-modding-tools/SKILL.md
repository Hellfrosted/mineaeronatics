---
name: minecraft-modding-tools
description: Use when the user invokes /skill:minecraft-modding-tools or explicitly asks for MMT (Noisemaker111/minecraft-modding-tools) — source-built pack-check, start-check, mixin-check, data-check, compile, why, perf, or package workflows alongside this modpack's receipt/fence process.
---

# Minecraft Modding Tools (MMT) — source-built only

Use the pinned source checkout, never the GitHub release, the workspace JAR, or a downloaded portable zip.

## Pinned source and binary

- Source: `https://github.com/Noisemaker111/minecraft-modding-tools` at `/home/debian/dev/minecraft-modding-tools`, commit `168770352795b6fd7a08e3a4dd4f43537b5961e0`.
- Build from source with Java 25: `cd /home/debian/dev/minecraft-modding-tools && ./mmt package` (runs `java tools/cli/Bootstrap.java . package --json`).
- Expected JAR: `build/distributions/mmt.jar`, 5,774,444 bytes, SHA-256 `783ae2705ec544d3d1b9ccbb6cb467a454b9d9f6981ffc9590ba898195a94a35`.
- Before use, verify `git -C /home/debian/dev/minecraft-modding-tools rev-parse HEAD` equals the pin and the JAR checksum matches. If missing or mismatched, rebuild from source; do not fetch a release asset.

## Rules for this repository

- MMT is supplementary diagnostic tooling for this pack (NeoForge 1.21.1). It does not replace `tools/check.py`, `tools/receipt.py`, or the pack's boot/client gates.
- Use MMT when it fits: `start-check` for fast loader/mixin startup checks, `pack-check` for jar/loader/dependency/conflict or world-reopen checks, `mixin-check`/`data-check` for targeted jars, `why` to find the first real error in a log, `perf` and spark for profiling.
- Check current syntax with `./mmt help` and the tool's `help` output; don't assume flags.
- Capture evidence through `python3 tools/receipt.py --label "..." -- COMMAND`. Record what was tested and what remains untested.
- Heavy JVM rule: one heavy JVM at a time under `run/candidate-intake/.runtime.lock` with `MemAvailable >= 11 GiB`; use `/var/opencode-tmp/` or gitignored scratch for MMT runs/copies, never commit test artifacts or downloaded third-party files.
- Never modify pack inputs, configs, or lockfiles based only on an MMT suggestion. Apply changes only when the user asks (or a work order directs), then sync tracked overrides/private inputs, hashes, and verification per AGENTS.md.
- For client joins, use the LAN address and TCP+UDP on the game port (Sable), never Tailscale; leave workstation testing for the user unless asked.
