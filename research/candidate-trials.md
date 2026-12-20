# Candidate intake protocol

Intake rules for adding mods to the pack. The [candidate ledger](candidate-decisions.md) and
`research/candidate-trials/queue.jsonl` are an intake queue, not an install-all manifest;
dated trial receipts live in Git history and the tracking issues.

## Intake decisions

**ADD means queue for an isolated trial, not verified, adopted, or approved for release.**
Default to **ADD** when an exact pin is available. Unknown behavior, overlap, maintenance,
install size, network cost, and suspected performance cost are follow-ups, not vetoes.
Complement overlapping mods with configuration. Mark an exact repeat as `DUPLICATE` and link
the original; reserve `BASELINE` for already-installed projects or matching artifacts. Favor
additions that extend Create or Aeronautics, reward exploration, or make a mobile base more
useful. Do not edit the Pakku lock, canonical overrides, or release pins during intake.

Only three hard gates can stop an ADD:

1. **Pin missing.** Record the exact NeoForge 1.21.1 hosted file ID, download/source URL and
   artifact hash. For a Git-built JAR, record the repository, exact commit (resolve tags to
   commits), and resulting JAR hash. A bare repo link or a different loader or Minecraft
   version is not a pin.
2. **Severe runtime regression.** Require a reproducible stall/failure, controlled benchmark
   or profile, or a maintainer-confirmed severe bug that matches the exact version and
   relevant dedicated-server or weak-client setup. Rule out broken staging, test timing, and
   missing dependencies first. A failed probe by itself is not a regression.
3. **First-acquisition progression bypass.** Show the actual recipe, loot, quest, trade,
   drop, or other path that gives endgame gear/resources at the start or bypasses a core
   flight, gasbag, logistics, or ore-tier gate. Creative placement, commands, and powered
   test fixtures do not prove survival acquisition.

**Fix before rejecting.** Keep the candidate queued while testing a fix. Use trial-only
`defaultconfigs/`, `overrides/config/`, datapacks, KubeJS with the appropriate addon, or
[Reliable Recipes / Remover / Replacer](https://github.com/evanbones/Reliable-Recipes).
Preserve intentional or author-warned defaults; if a permitted hard gate still fails, record
the exact evidence, attempted fix or reason none applies, and what would reopen the decision.

Keep EMI/TMRV; disable duplicate viewer features and resolve HUD/GUI/keybind collisions
without breaking conventional bindings. Leave shaders installed but optional and off except
in an explicit render test. Respect legitimate client-only or server-only mods; content
needed in single-player must be available on both sides where required. For worldgen changes,
check Sparse Structures spacing, Tectonic interaction, flight routes, and usable base sites
in fresh terrain. Record source URLs and license notices at intake; check publication
permissions separately for each platform at release. Prefer stable files for new pins and
upgrades. Test upgrades separately and diff config keys, recipes, tags, loot, and datapack
behavior against the prior pin. No silent updates during a freeze.

## Research and performance

Search official docs, source, and issue trackers using the exact mod, versions, and error
text, and read complete discussions and maintainer dispositions. Keep upstream facts, local
results, and open questions separate.

For candidates that can affect ticks, worldgen, entities, block entities, rendering,
networking, Create kinetics/contraptions, or Aeronautics physics—and any candidate with a
prior performance complaint—inspect the source tied to the exact pin or decompile the exact
JAR. Record the commit or hash. Look for workload scaling, repeated lookups or allocations
in hot loops, hot mixins, unthrottled sync or NBT churn, repeated worldgen checks, leaked
level references, and per-frame or shader work.

- **Tier A:** exact-version severe regression demonstrated against a relevant workload. Valid
  HOLD or REJECT evidence; include workload, baseline, settings, measurements, and logs or
  matching upstream evidence.
- **Tier B:** concrete but unmeasured finding with a class/method reference. ADD and queue a
  focused paired Spark/JFR or client frame-time benchmark. Run performance comparisons
  alone, not alongside other trial lanes.
- **Tier C / unreviewed:** unlocalized concern or no exact finding yet. ADD and note the gap.
  Startup, a fast host, and a single successful gameplay probe do not establish weak-client
  or loaded-server performance.

## Verify and audit

Preflight on the agent machine: verify exact mod/dependency hashes, sides, installer/runtime
and effective configs; recover missing material only from hash-matching sources; never use
the user's workstation until final human playtesting. Stage a fresh world with the exact
candidate and required dependencies on the correct sides, boot the server, join with a
rendered client over LAN, assert one meaningful candidate-specific behavior, save and stop
cleanly. If persistence is part of the claim, restart and reassert. A screenshot is not a
substitute for a gameplay assertion; a boot is not proof of gameplay, terrain, physics,
progression, or performance. State what remains untested.

Keep one ledger row per original candidate with disposition, exact pin and provenance, gate
status, performance tier, evidence, and next check. Report ADDs out of the original total,
inherited/duplicate/non-candidate rows separately, verified isolated passes versus queued
ADDs, and each HOLD/REJECT with its hard gate. If fewer than roughly half of eligible new
candidates are ADDs, audit holds and rejects for unsupported vetoes. A low verification count
is a throughput or evidence gap, not a reason to shrink the queue.

Ledger scripts: `python3 research/candidate-trials/build_ledger.py --refresh-intake DIR`
updates reporting from validated intake receipts, and
`python3 research/candidate-trials/build_mod_registry.py` regenerates the CSV mod lists from
the ledger, queue, lock and export pins. Run both from the repo root; neither edits the lock.
