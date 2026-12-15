# Candidate trials and intake (consolidated 2026-12-15)

Consolidated dated evidence; each section preserves its original source path and heading anchors. Applies only to the inputs and conditions named in that section.


<!-- consolidated from research/candidate-trials/README.md -->

<a id="isolated-1211-neoforge-trials"></a>
## Isolated 1.21.1 NeoForge trials

The [candidate ledger](../candidate-decisions.md) and `queue.jsonl` are an intake queue, not an install-all manifest. Each entry names one exact primary artifact. Required dependencies must be resolved to their own exact pins, compared with the frozen control, and put on the sides required by the JAR before its overlay can run. The publisher's side label is a lead, not proof; check dedicated and local single-player parity. A historical dependency string is not an install instruction.

<a id="first-runs"></a>
### First runs

The control is the private 0.1.2 client/server artifact pair, Minecraft 1.21.1 and NeoForge 21.1.266, on the agent machine. From the repository root, run `./.auto/measure.sh --row ROW` for a configured single-row diagnostic or `./.auto/measure.sh --validate-receipt ROW DIRECTORY` to check an eligible existing receipt. Neither command emits a metric. Score one ready row with Pi's native `experiment` tool and `./.auto/measure.sh --score-row ROW` (`asi.mode=isolated-intake`). Plain `./.auto/measure.sh` refuses to run without an explicit row or replay authorization. For an authorized baseline-change or release replay, use `./.auto/measure.sh --full-replay` through the native runner after verifying the frozen inputs. It uses `.auto/selection.json` as the replay inventory, not as evidence of a pass. See the [intake policy](candidate-trials.md) and [frozen-pair receipts](candidate-trials.md).

| Row | First probe | Layout and checks |
| --- | --- | --- |
| 133 | Place the orange vertical and horizontal shipping containers; assert block state and real block-entity NBT before and after a dedicated restart. | Separate both-side overlay, exact existing local JAR. Server-command placement smoke only; normal survival craft, player placement and multiblock transfer still need separate checks. |
| 76 | Place Sticky Copycats via server command, assemble with stone, and confirm mass 3.0 before and after a restart. | Both sides; compare against the historical 0.1.0 receipt. Friction and gameplay disassembly remain separate probes. |
| 20 | Assemble one full Copycat block in Sable and compare mass with the unchanged control. | Server-only. Verify 1.0 in the control and 0.01 before and after overlay reload. Other shapes and ship balance are separate. |
| 84 / 254 | Place a cover / spawn and interact with one Born in Chaos mob. | Separate overlays. Test exact JEI dependency ranges and sides. Do not add a duplicate viewer UI. |
| 260 | Pregenerate nine Overworld chunks outside the spawn area and verify their saved status before any visit and after restart. | Isolated replacement for Chunksmith on both sides. Compare larger workloads separately before preferring either tool. |
| 514 | Cross the ChunkyBorder boundary on ground and in flight. | Requires exact row 260 in a separate replacement overlay; no Chunksmith. |
| 4 / 372 | Ships under repeated chunk tracking / named and spawner-managed mobs at known despawn distances. | Separate overlays. Pair Spark or JFR control/candidate captures at matched counts, seed and player route. Record p95/p99 MSPT and weak-client frame times where relevant. Static findings alone never block. |
| 80 / 242 / 244 / 296 | Generate fresh world regions; check flight routes, landing/base sites, spacing and first-visit loot. | Separate fresh worlds; preserve intentional author-warned dimensions such as Sky Lands' Y=527. Patch unintended spacing or loot conflicts and re-test. |

Every launch copies the frozen artifacts into a new scratch world. Keep the full server and client logs, the exact JAR hashes, the render witness, and what the probe did or did not establish. Loader startup is not a client join; a join is not gameplay; a server command is not proof that the survival recipe is gated correctly. Use separate paired workloads for performance. Record exact methods and hashes for Tier B observations. Unknown and unreviewed cases remain queued, not excluded.

<a id="storage-and-lanes"></a>
### Storage and lanes

A lane refuses to stage at 48 GiB allocated in `run/candidate-intake/` or below 32 GiB filesystem free space; these are staging limits, not a peak-usage guarantee. Lane 1 is the default and `MINEA_INTAKE_LANE=2` is only for an explicit throughput comparison. A lane journals its one staged pair and removes restageable copies on exit, including failures, while preserving worlds, configs, logs, screenshots, `pin.json` and probe outputs. Active JVMs are watched every 15 seconds; abort below 24 GiB free or above 2 GiB of trial logs and crash dumps. After an unjournalled interruption, confirm no trial process is live and then run `python3 .auto/receipt_cleanup.py run/candidate-intake --closed` from the main checkout; the sweep refuses to run while a managed lane is active and must not touch unrelated `run/` data. The launcher environment for `measure.sh` and `checks.sh` is `run/w5-20261117/venv-uv`.

Schema 3 `completed.json` includes exact candidate/dependency hashes and sides, frozen artifact and launcher identities, effective settings, selected probe/shared harness fingerprint and phase witnesses. `--audit-index` rebuilds the ignored index from validated intake receipts under a lock; replay and diagnostic receipts are never counted there. Older schemas are historical only unless their actual tested inputs can be reconstructed. The selection list and ledger do not score trials.

<a id="regenerate-and-check"></a>
### Regenerate and check

In the original Pi session worktree, run `python3 research/candidate-trials/build_ledger.py --refresh-intake /path/to/run/candidate-intake` after native runs. This audits receipts and updates reporting only. The old publisher-metadata rendering mode replaces the decision and queue files; don't run it over the current audit. Inspect the queue for `performance: "B"` and `static_review_sha512` to find paired benchmark TODOs and exact inspected hashes.

Run `./.auto/checks.sh` for storage, dispatch and receipt tests. At each threshold of ten new additions run `./.auto/checks.sh --groups`; record any failing combinations separately from isolated passes.

<a id="fix-and-keep"></a>
### Fix and keep

Put candidate-only default fixes in `defaultconfigs/` or `overrides/config/` within the overlay; use a small recipe/tag/loot patch where config is insufficient. Record the before/after and rerun the same probe. Keep EMI/TMRV as the viewer stack, shaders installed and off, ordinary keybinds intact, and the published lock untouched. New pins introduced to correct a mistaken project or missing old file ID are recorded in the ledger; frozen, correctly identified pins are not updated. Publication rights are checked separately at release. No testing on the user's workstation.


<!-- consolidated from research/candidate-intake-prompt.md -->

/autoresearch Grow the Create + Aeronautics pack by curating the supplied candidate list for NeoForge 1.21.1. **Your job is to add mods.** Prefer a larger, richer pack. **ADD means queue for an isolated trial, not verified, adopted, or approved for release.** Keep promising candidates moving even when runtime verification or native scoring is blocked. Do not edit the Pakku lock, canonical overrides, or release pins.

<a id="intake-decisions"></a>
### Intake decisions

Default to **ADD** when an exact pin is available. Unknown behavior, overlap, maintenance, install size, network cost, and suspected performance cost are follow-ups, not vetoes. Complement overlapping mods with configuration. Mark an exact repeat as `DUPLICATE` and link to the original; do not use duplication to exclude mods with distinct content or use cases. Reserve `BASELINE` for already-installed projects or matching artifacts. Favor additions that extend Create or Aeronautics, reward exploration, or make a mobile base more useful. Costed repeatable farming after first acquisition is fine if it doesn't undercut Create automation.

Only three hard gates can stop an ADD:

1. **Pin missing.** Record the exact NeoForge 1.21.1 hosted file ID, download/source URL and artifact hash. For a Git-built JAR, record the repository, exact commit (resolve tags to commits), and resulting JAR hash. A bare repo link or a different loader or Minecraft version is not a pin. Record what you checked and revisit if a valid file appears.
2. **Severe runtime regression.** Require a reproducible stall/failure, controlled benchmark or profile, or a maintainer-confirmed severe bug that matches the exact version and relevant dedicated-server or weak-client setup. Rule out broken staging, test timing, and missing dependencies first. A failed probe by itself is not a regression.
3. **First-acquisition progression bypass.** Show the actual recipe, loot, quest, trade, drop, or other path that gives endgame gear/resources at the start or bypasses a core flight, gasbag, logistics, or ore-tier gate. Creative placement, commands, and powered test fixtures do not prove survival acquisition.

**Fix before rejecting.** Keep the candidate queued while testing a fix. Use trial-only `defaultconfigs/`, `overrides/config/`, datapacks, KubeJS with the appropriate addon, or [Reliable Recipes / Remover / Replacer](https://github.com/evanbones/Reliable-Recipes). Record the change and rerun the affected behavior. Preserve intentional or author-warned defaults; don't override them just to silence a warning or pass a probe. If a permitted hard gate still fails, record the exact evidence, attempted fix or reason none applies, and what would reopen the decision.

Keep EMI/TMRV; disable duplicate viewer features and resolve HUD/GUI/keybind collisions without breaking conventional bindings. Leave shaders installed but optional and off except in an explicit render test. Respect legitimate client-only or server-only mods; content needed in single-player must be available on both sides where required. For worldgen changes, check Sparse Structures spacing, Tectonic interaction, flight routes, and usable base sites in fresh terrain. Record source URLs and license notices at intake; check publication permissions separately for each platform at release. Prefer stable files for new pins and upgrades. Test upgrades separately and diff config keys, recipes, tags, loot, and datapack behavior against the prior pin. No silent updates during a freeze.

<a id="research-and-performance"></a>
### Research and performance

Search official docs, source, and issue trackers using the exact mod, versions, and error text. Read the full relevant discussions and maintainer disposition. Apply a fix or harmless-warning finding only when the pack version and setup match. Keep upstream facts, local results, and open questions separate.

For candidates that can affect ticks, worldgen, entities, block entities, rendering, networking, Create kinetics/contraptions, or Aeronautics physics—and any candidate with a prior performance complaint—budget a few minutes to inspect the source tied to the exact pin or decompile the exact JAR. Record the commit or hash. Look for workload scaling, repeated lookups or allocations in hot loops, hot mixins, unthrottled sync or NBT churn, repeated worldgen checks, leaked level references, and per-frame or shader work.

- **Tier A:** exact-version severe regression demonstrated against a relevant workload. Valid HOLD or REJECT evidence. Include workload, baseline, settings, measurements, and logs or matching upstream evidence.
- **Tier B:** concrete but unmeasured finding with a class/method reference. ADD and queue a focused paired Spark/JFR or client frame-time benchmark. Run performance comparisons alone, not alongside other trial lanes.
- **Tier C / unreviewed:** unlocalized concern or no exact finding yet. ADD and note the gap. Startup, a fast host, and a single successful gameplay probe do not establish weak-client or loaded-server performance.

<a id="verify-one-candidate-at-a-time"></a>
### Verify one candidate at a time

Use `research/candidate-trials/queue.jsonl` and `research/candidate-decisions.md` to choose new or invalidated rows, and [`research/candidate-trials.md`](candidate-trials.md) for the storage, lane and receipt rules of the current session. Keep Chunksmith in the current 0.1.2 baseline; Chunky (260) and ChunkyBorder (514) were replacement-only trials, outside the current isolated score.

Preflight on the **agent machine**: check for active trials and finished receipts before restaging. Verify the frozen client/server archives, installer/runtime and launcher inputs, exact mod/dependency hashes and effective configs. Recover missing material from hash-matching sources or reproducible builds; never silently swap in a different baseline. Missing inputs block the affected runtime or receipt reuse, not the ADD decision. Do not use the user's workstation until final human playtesting.

Stage a fresh world with the exact candidate and required dependencies on the correct sides. Boot the dedicated server and join it with a rendered client over loopback (Sable UDP for this baseline). Assert one meaningful candidate-specific behavior, save, and cleanly shut down. If persistence is part of the claim, restart, rejoin, and assert both retained state and fresh behavior where meaningful. Wait for exact observed results with bounded timeouts instead of assuming fixed sleeps mean crafting, placement, or rendering finished. Preserve client and server logs, probe results, and screenshots. A screenshot is not a substitute for a gameplay assertion; a boot is not proof of gameplay, terrain, physics, progression, or performance. State which of those remain untested.

Record each finished receipt immediately in [`research/candidate-trials.md`](candidate-trials.md#frozen-012-isolated-trial-receipts) and update exact-hash runtime evidence in `research/candidate-trials/build_ledger.py`; regenerate the ledger and queue. Keep partial and failed attempts for diagnosis without counting them. Keep one shared read-only cache and disjoint writable worlds/configs. Protect pinned artifacts, launcher inputs and evidence before cleanup; reclaim only closed trial staging that can be rebuilt. Use two isolated lanes only if a measured comparison beats serial verified passes per machine hour without more flaky failures. Give lanes distinct ports/displays and merge receipts through one writer.

<a id="score-and-checkpoint"></a>
### Score and checkpoint

`verified_trial_adds` counts distinct isolated ADD rows with valid receipts for the current inputs. No credit for queue or selection entries, startup-only tests, partial runs, or grouped results. Reuse a receipt only after validating the frozen baseline, candidate and dependency hashes and sides, effective configs and overrides, and the relevant harness/probe fingerprint. Reconstruct missing fingerprints only from the tested revision and archived inputs; otherwise rerun the affected row. A single probe change does not invalidate unrelated receipts. Never make native scores match the ledger by copying a count.

Use the existing native autoresearch session and its experiment tool for scored attempts; don't reinitialize it or run a shell-only scoring loop. If routine native scoring is still blocked on validated receipt reuse, keep recording isolated diagnostics and report their verified ledger count separately from the last native score. Run relevant fresh-world compatibility groups after every 10 new isolated passes. Group results neither earn isolated credit nor erase valid isolated receipts; investigate interactions separately. Replay the full eligible suite on a changed frozen baseline and before release; cached isolated passes do not satisfy that gate.

<a id="audit"></a>
### Audit

Keep one ledger row per original candidate with disposition, exact pin and provenance, gate status, performance tier, evidence, and next check. Report ADDs out of the original total, inherited/duplicate/non-candidate rows separately, verified isolated passes versus queued ADDs, the last native score if different, and each HOLD/REJECT with its hard gate. If fewer than roughly half of eligible new candidates are ADDs, audit the holds and rejects for unsupported vetoes. A low verification count is a throughput or evidence gap, not a reason to shrink the queue.


<!-- consolidated from research/candidate-trials/receipts.md -->

<a id="frozen-012-isolated-trial-receipts"></a>
## Frozen 0.1.2 isolated trial receipts

All runs used Minecraft 1.21.1, NeoForge 21.1.266, and the private client/server pair on the agent machine. Each candidate used a separate world and an exact, hash-checked JAR. Rows 24, 37, 48, 65, 67, 69, 73, 74, 76, 78, 86, 96, 108, 120, 131, 133, 135, 165, 254, 260 and 514 were staged on both sides; rows 20, 79 and 372 were staged only on the server. Row 65 also staged exact Deployer 1.1.0; row 78 staged exact Linear Bearings Fix 1.0.3; row 165 staged exact Config Lib 1.1.8 and Core Lib 1.1.26b; row 372 staged exact Almanac 1.26.11.1 with bundled Dungeon Config. Rows 260 and 514 each removed frozen Chunksmith from both scratch instances. Row 514 also staged the exact Chunky dependency from row 260. Every counted phase had a rendered loopback client, Sable UDP authentication, `save-all flush`, and a dedicated exit of 0. These narrow tests do not establish a full survival progression path, general compatibility, or performance.

Raw logs, screenshots, and `pin.json` files are under the agent's ignored `run/candidate-intake/` (relative to the main checkout). Native history through run #55 is recorded in `.auto/log.jsonl` at the `autoresearch-intake-archive` tag (`4e57b99`), which holds the retired candidate-intake branch tip. The last native keep was 24 with Chunksmith retained. That score excludes the later local isolated passes for rows 125, 92 and 146.

| Run | Row | Receipt | What passed |
| --- | --- | --- | --- |
| 1 | Control | `control-y_xx_iz4` | Frozen pair without an overlay; join, world render, message, save and stop. Zero additions. |
| 3–5 | 133 — Vibrant Vaults 0.3.2 (`t17qYXjn`) | `candidate-133-fa9vu0wf`, `candidate-133-t301awer`, `candidate-133-_687ktdd` | Both orange shipping containers passed server-command placement, block state and `create:item_vault` NBT checks before and after a dedicated restart. Both rendered on the rejoined client. |
| 4, 5 | 76 — Simulated Copycats 1.3.2 (`6zbD44Qe`) | `candidate-76-vfhp_k66`, `candidate-76-mrs118ce` | Sticky Copycat and stone assembled as a two-block Sable body. `sable info @l` showed mass `3.0` before and after a dedicated restart. The joined client rendered both blocks after reload. |
| 5 | 20 — Weightworks 1.0.1 (`CFwGl4Gr`) | `control-20-stn8irjh`, `candidate-20-a2gaz3nl` | A single `copycats:copycat_block` assembled in Sable at mass `1.0` in the unchanged control and `0.01` in the overlay, still `0.01` after dedicated restart. Both used the unmodified client and frozen Copycats+ 3.0.11 / Sable 2.0.6. |
| 6 | 86 — Dyeable Components 1.0.4 (`kOW3VwPl`) | `candidate-86-hquibjjp` | Two powered vanilla crafters made a normal `offroad:tire` from dried kelp and a Create shaft, then a red tire from that output and red dye. The red tire persisted in the output chest and rendered in the player's hand after restart. The placed red levitite block also persisted. |
| 6 | Replay | `control-20-0u1x6qgt`, `candidate-20-iu_6k8f4`, `candidate-133-11ex1cnp`, `candidate-76-6y2mfys8` | All previous probes passed again in separate worlds. |
| 11 | 254 — Born in Chaos 1.7.6 (`ttcWWp3r`) | `candidate-254-5h2cgw8t` | On Normal, a tagged pig used as damage source lost one health to the stationary Thornshell Crab's retaliation (`10.0 → 9.0`). The crab's loot table yielded `born_in_chaos_v1:spiny_shell` in a chest. Both mobs and the shell persisted; retaliation worked again (`9.0 → 8.0`), and the rejoined client rendered the crab. |
| 11 | Replay | `control-20-_adxfpyz`, `candidate-86-muu9bx9q`, `candidate-20-jj685llq`, `candidate-133-fzgkgrwj`, `candidate-76-j1j3kx36` | All four previously kept overlays passed again in separate worlds. |
| 12 | 260 — Chunky 1.4.23 (`LuFhm4eU`) | `candidate-260-2uagcowy` | With the client at spawn, `chunky start minecraft:overworld square 16408 16408 16` completed 9/9 chunks in an initially absent region. `placement-chunks.json` records all nine selected chunks at `minecraft:full` after save and clean stop, before the client visited. After restart the client rejoined and teleported there; `reload-chunks.json` verified the same nine saved statuses. |
| 12 | Replay | `control-20-g248v4cs`, `candidate-254-_1kd7z_t`, `candidate-86-qprkqbb5`, `candidate-20-kkdm8b3m`, `candidate-133-isdw2yzo`, `candidate-76-7nchlu95` | All five previously kept overlays passed again in separate worlds. |
| 14 | 514 — ChunkyBorder 1.2.18 (`Pj0tqKnE`) | `candidate-514-jmpzek2f` | Without a border, the non-op client reached `(20, 202, 0)`. After adding a radius-16 square, the same teleport landed at `(13, 203, 0)`. With temporary bypass the client again reached `(20, 202, 0)`; disabling bypass triggered the periodic X-wrap to `(-13, 203, 0)` without any teleport command. The saved border still listed radius 16 after restart, and both enforcement paths repeated without setting the border or wrap again. |
| 14 | Replay | `control-20-avgzksuw`, `candidate-260-cnlqbswe`, `candidate-254-ogy7iokk`, `candidate-86-qfdfzevt`, `candidate-20-yeam32rv`, `candidate-133-nhw1wuv2`, `candidate-76-drz049lb` | All six previously kept overlays passed again in separate worlds. |
| 15 | 74 — Aeronautics Burner Fuel 1.0.2 (`e0B0nsFU`) | `candidate-74-8e8cimqb` | The empty adjustable burner stayed off with redstone applied. With power off, a vanilla hopper inserted a lava bucket and the reserve stayed at zero. Redstone started the burner, leaving an empty bucket in its slot, and the reserve counted down. After power-off and restart, the reserve still read `19936.0` ticks; restoring redstone resumed countdown (`19906.0 → 19887.0`). The rejoined client rendered the flame. |
| 15 | Replay | `control-20-rs3ob4py`, `candidate-514-1wt1rnje`, `candidate-260-z806icx_`, `candidate-254-5vzbjg7d`, `candidate-86-o3fohsfk`, `candidate-20-7aayitq9`, `candidate-133-_05wrow9`, `candidate-76-8rxasgpm` | All seven previously kept overlays passed again in separate worlds. |
| 16 | 65 — Simulated Gauges 1.1.0 (`LWK7hUmm`) | `candidate-65-suwiqbwh` | An Altitude Gauge at Y=202 wrote `202.50` to an oak sign through a Create Display Link on a falling redstone edge. The gauge type and sign text survived restart. With the saved gauge and link untouched, replacing the sign and pulsing redstone wrote `202.50` to the new blank sign, also visible on the rejoined client. |
| 16 | Replay | `control-20-8aqfwbvv`, `candidate-74-y6s8ffzy`, `candidate-514-50k6g_1j`, `candidate-260-p23lni3a`, `candidate-254-izw6ohdv`, `candidate-86-lhwrpxhg`, `candidate-20-dg_fkfm8`, `candidate-133-vty8929u`, `candidate-76-7s2aheh2` | All eight previously kept overlays passed again in separate worlds. |
| 17 | 96 — Docking Connectors+ 2.1.1 (`DakIvSv7`) | `candidate-96-88v826pz` | A Create motor drove the input connector at 16 RPM while the separate output shaft was stationary. Applying redstone to both opposing connectors paired them across a three-block offset; each recorded the other connector, and the output reached 16 RPM. After dedicated restart, the same output and a freshly replaced shaft both read 16 RPM without reconfiguring the pair. The joined client rendered both connected faces. |
| 17 | Replay | `control-20-iijoyqvz`, `candidate-65-2enmo3nh`, `candidate-74-q4svxitk`, `candidate-514-odb0rx06`, `candidate-260-c33t6tp4`, `candidate-254-d1jpir_d`, `candidate-86-efed6mgk`, `candidate-20-6gdp5s_h`, `candidate-133-eeudlm6c`, `candidate-76-rzqumjg_` | All nine previously kept overlays passed again in separate worlds. |
| 19 | 37 — Create Aeronautics x Curios API Compat 2.0 (`mFcxlsvt`) | `candidate-37-d1mlwe7v` | The client earned `create:stressometer` after equipping Aviator’s Goggles in the Curios head slot. The pre-equip check had an alternate path through Cyber Goggles; see runs 22–24. After restart, the slot persisted and the vanilla helmet slot was still empty. With the previous advancement revoked, looking at a fresh 16 RPM stressometer earned it again. The rejoined client displayed Create’s gauge information and the advancement toast. |
| 19 | Replay | `control-20-r49xr8_4`, `candidate-96-vxvdtbtn`, `candidate-65-znn0v5u5`, `candidate-74-qfxkxdyb`, `candidate-514-n2aaear5`, `candidate-260-ftkumqs2`, `candidate-254-dgzwtfuf`, `candidate-86-3_p0dbp2`, `candidate-20-2ssez5u1`, `candidate-133-4v7ibghf`, `candidate-76-1jlujkkp` | All ten previously kept overlays passed again in separate worlds. |
| 20 | 24 — Copyfoxies 2.2.1 (`3p7AS7dV`) | `candidate-24-ue4s7pvj` | Two small armor stands fell onto opposite halves of the same block, landing at Y=202.5625 (one layer) and Y=202.75 (four layers). A third fell past an empty half to the stone floor at Y=202.0. A separate one-layer and four-layer pair assembled in Sable at mass 0.5. After restart, fresh drops reproduced all three heights and the saved body still weighed 0.5. The rejoined client showed the colored layers and stands. |
| 20 | Replay | `control-20-7qmqybvh`, `candidate-37-xq80cdtn`, `candidate-96-cuz_p25b`, `candidate-65-xkd_7gbe`, `candidate-74-wvalgt0x`, `candidate-514-ikflxl5i`, `candidate-260-jxorktzs`, `candidate-254-muo38mfm`, `candidate-86-d3lm8b2r`, `candidate-20-p9kbcx4m`, `candidate-133-oullcwvn`, `candidate-76-komqr6hd` | All eleven previously kept overlays passed again in separate worlds. |
| 21 | 372 — Let Me Despawn 1.26.11.1 (`83U4ROV4`) | `control-372-4nvrahvo`, `candidate-372-3iake81k` | The caged zombies picked up loose swords. Moving the player 142 blocks up in the same chunk despawned the unequipped sentinel in both worlds. The frozen control retained the unnamed sword carrier; the overlay despawned it and left one diamond sword. After restart a second unnamed carrier still held the golden sword it had picked up before saving; the same move produced one golden sword only in the overlay. Both worlds retained the named zombie with its iron sword. The rejoined overlay client showed the remaining keeper and both dropped items. |
| 21 | Replay | `control-20-rcwj6o95`, `candidate-24-v4a8yljw`, `candidate-37-be60i51q`, `candidate-96-4lyaf5k3`, `candidate-65-aqr5zhdh`, `candidate-74-lv9qbbqk`, `candidate-514-956a0dhl`, `candidate-260-p1wfci7h`, `candidate-254-se928ht0`, `candidate-86-csw1jq2h`, `candidate-20-rhz8gayd`, `candidate-133-4hqh68sb`, `candidate-76-1s4fxks1` | All twelve previously kept overlays passed again in separate worlds. |
| 24 | 78 — Linear Bearing 1.3.5 (`8SJdnoXS`) | `candidate-78-6gyophsq` | A powered vanilla crafter made a redstone converter, and its output stayed in the chest after restart. A separate converter driven at 16 RPM raised its adjacent Andesite Lamp from power 0 to 2. After restart the lamp read 2, fell to 0 when the motor was removed, and returned to 2 when it was replaced. The client rendered the assembly and showed 16 RPM. |
| 24 | Replay | `control-372-isn3zzln`, `control-20-w76ungn3`, `candidate-372-6ireh0z6`, `candidate-24-akh5ck6t`, `candidate-37-liwwloy9`, `candidate-96-q1_wc39x`, `candidate-65-e2dtlw63`, `candidate-74-1vguqla6`, `candidate-514-wlmca48h`, `candidate-260-ngsdcd_c`, `candidate-254-aov7tblv`, `candidate-86-sbp7niwq`, `candidate-20-yppeo5to`, `candidate-133-u7_ivgre`, `candidate-76-_tsqebq_` | All thirteen previously kept overlays passed again in separate worlds. The Curios pre-equip check used the scratch setting described below. |
| 26 | 73 — Narrow Roads 0.4 (`oArFA0XU`) | `candidate-73-va0dipn9` | Powered vanilla crafters produced two compact mounts, one lateral mount using the compact output, and two tiny tires. Both mounts ran at −16 RPM, but only the lateral mount drove its perpendicular shaft; the compact side shaft stayed at 0. All three outputs persisted in their chests, and a fresh lateral shaft reached −16 RPM after restart. The rejoined client rendered the setup and held the tiny tires. |
| 26 | Replay | `control-372-ftq5ns_t`, `control-20-gxx6n9vp`; 14 separate overlay receipts listed in the run log | All fourteen previously kept overlays passed again in separate worlds. |
| 30 | 48 — Aeronautics Lift Patch 1.1.0 (`b5GqYXEI`) | `control-48-g35vest7`, `candidate-48-7r963ztx` | Both sails started at rest at Y=210.5 with mass 0.25. At tick 20, the frozen sail was at Y=208.01718 and −3.53838 blocks/s vertically; the patched sail was at Y=207.69559 and −3.72232 blocks/s. Both worlds reproduced their exact samples with a fresh sail after verifying that the saved body survived restart. The rejoined client rendered the airborne sail. |
| 30 | Replay | `control-372-io2zp6l8`, `control-20-0nzcxqt9`; 15 separate overlay receipts listed in the run log | All fifteen previously kept overlays passed again in separate worlds. |
| 31 | 120 — Create Deco 2.1.3 (`qrcMVoBD`) | `candidate-120-fruazbxj` | A powered vanilla crafter turned four gold coins into one gold coin stack and delivered it to a chest. Destroying one-, three- and eight-layer fixtures produced one item entity at each spot, carrying 4, 12 and 32 gold coins respectively. The crafted output persisted and destroying a second, saved row after dedicated restart produced the same counts. The rejoined client rendered an intact gold stack and the drops. |
| 31 | Replay | `control-48-qqqcv7g6`, `control-372-5vgq3oia`, `control-20-9ulifb4y`; 16 separate overlay receipts listed in the run log | All sixteen previously kept overlays passed again in separate worlds. |
| 32 | 131 — Alloyed 3.0.12 (`VtGEohEU`) | `candidate-131-34hylyfi` | Without fuel the loaded forge made no progress. A side hopper supplied charcoal and a lower hopper delivered three steel ingots to a chest. After dedicated restart those ingots were still present, and a second forge made one bronze ingot from the copper, Create zinc and cinder flour saved before shutdown. The rejoined client rendered both lit forges. |
| 32 | Replay | `control-48-5sqxvkdq`, `control-372-jy9afrht`, `control-20-0t129ffb`; 17 separate overlay receipts listed in the run log | All seventeen previously kept overlays passed again in separate worlds. |
| 33 | 135 — Torchmaster 21.1.13 (`JmlakQNo`) | `candidate-135-fy16o7j3` | A placed Feral Flare Lantern generated ten tracked invisible lights. Ordinary block destruction cleared all ten. A second lantern saved eleven tracked lights; after dedicated restart all eleven were present among 42 tracked light blocks, and destruction cleared all 42. The joined client rendered the second lantern before shutdown. |
| 33 | Replay | `control-48-lxz3ofzn`, `control-372-rxwmkn59`, `control-20-hzl8isym`; 18 separate overlay receipts listed in the run log | All eighteen previously kept overlays passed again in separate worlds. |
| 37 | 165 — Trash Cans 1.1.2 (`TbzPls06`) | `candidate-165-pmyhqfqn` | A vanilla hopper fed 105 plain cobblestone, then five renamed cobblestone into an Item Trash Can allowlisted for cobblestone. Seven iron ingots stayed in the hopper. After restart, the filter and separate recovery stacks of 5 renamed, 41 plain and 64 plain persisted. A fresh 11 plain cobblestone formed a new recovery entry. The rejoined client rendered the can and hopper. |
| 37 | Replay | `control-48-hbpqh5fm`, `control-372-smt9dfwd`, `control-20-l_cr3u6u`; 19 separate overlay receipts listed in the run log | All nineteen previously kept overlays passed again in separate worlds. |
| 40 | 79 — Aeronautics Structures 1.0.0 (`zqu3Dyza`) | `candidate-79-wie1x43k` | On seed 20261124, `/locate` found a naturally generated basic hangar at X −832, Z 448. The saved full chunk at (−52, 28) held one `basic_hangar_1` piece at (−832, 63, 448), rotated `CLOCKWISE_180`. The burner (setting 500), bearing, Copycat board, and barrel passed live checks. The saved piece and all four markers matched after a dedicated restart, and both clients rendered the hangar. No `/place` or worldgen override was used. |
| 40 | Replay | `control-48-bwiau2kh`, `control-372-o6gg2xou`, `control-20-9rjfoa5o`; 20 separate overlay receipts listed in the run log | All twenty previously kept overlays passed again in separate worlds. |
| 41 | 69 — Sticky Wheels 0.0.3 (`deDogNwF`) | `candidate-69-ct5cogie` | A powered vanilla crafter made `offroad:sticky_tire` from a normal Offroad tire and four honey bottles. Commands loaded the actual output into two wheel mounts. Both retained the tire after restart, and one remained on display and rendered on the rejoined client. Destroying the other mount dropped one Sticky Tire; a freshly crafted and mounted tire did the same. |
| 41 | Replay | Three controls and 21 separate overlays listed in the run log | All twenty-one previously kept overlays passed again in separate worlds. |
| 42 | 108 — Glass Envelopes (`CF 9208985`) | `candidate-108-rr008j4k` | Powered crafters made two horizontal envelopes from glass and a white Aeronautics envelope, then one vertical envelope from that output. Both chest outputs and the two placed blocks persisted through restart. After restart a fresh craft made two vertical envelopes, then converted that output to one horizontal envelope. Both placed orientations matched `#aeronautics:envelope` and `#aeronautics:airtight` in both sessions. The rejoined client showed both translucent models with the colored backing visible. |
| 42 | Replay | Three controls and 22 separate overlays listed in the run log | All twenty-two previously kept overlays passed again in separate worlds. |
| 45 | 67 — Discovery 2.2.0 (`bhDula1K`) | `candidate-67-ufbygej4` | `spawnprefab` assembled one named `balloon_loot` into a Sable body above a stone pad. The UUID, Discovery/template tags, mass 19.25 and height near Y215.125 survived a dedicated restart. Both sessions rendered the balloon. |
| 45 | Replay | Three controls and 23 separate overlays listed in the run log | All 23 previously kept overlays passed again in separate worlds. |
| 50 | 90 — Big Tires 1.0.0-beta3 (`K2JKOkgi`) | `candidate-90-5ogxubpo` | Powered crafters made two wooden wheels from stripped oak logs and two iron wheels. Both exact item IDs stayed in their output chests and on their Offroad mounts after a dedicated restart. A fresh craft with stripped birch logs produced two more wooden wheels. All 24 previously kept overlays passed again in separate worlds. |

<a id="combined-offroad-trial-no-isolated-credit"></a>
### Combined Offroad trial (no isolated credit)

Run 51 replayed all 25 isolated overlays unchanged, then ran a separate check with Sticky Wheels 0.0.3 (`deDogNwF`), Narrow Roads 0.4 (`oArFA0XU`), and Big Tires 1.0.0-beta3 (`K2JKOkgi`) installed together on both sides. Powered crafters made compact and lateral mounts, a sticky tire, and two wooden wheels from stripped spruce. Commands copied the two wheel outputs into separate lateral mounts. Each perpendicular shaft went from 0 to −16 RPM when its motor was attached. After dedicated restart both mounts retained their wheels, and both saved and newly fitted shafts ran at −16 RPM. Both phases had rendered joins, Sable UDP, saves and clean dedicated exits. Evidence: `batch-offroad-7m4uz6gr/batch-pins.json`, phased logs and screenshots in the same directory. This verifies the stationary mixed setup, not manual installation, moving contact or grip, shaders, performance, or compatibility with other overlays.

<a id="aeronautics-covers-row-84-historical-failures-and-current-retry"></a>
### Aeronautics Covers (row 84): historical failures and current retry

Runs 7–10 staged [Covers 1.0.1](https://modrinth.com/mod/create-aeronautics-covers/version/R35biaZf) and [Cable Facades 2.1.4](https://modrinth.com/mod/cable-facades/version/XWCAtdzJ) on both sides. Veil came from the frozen Sable JAR. The client used its existing EMI/TMRV stack; no JEI JAR was added.

- Run 8 (`candidate-84-a2vd95p7`): a player applied a magenta-concrete Cover to stone. It rendered and moved from packed position `203` to `5629783292103393409` when assembled into a two-block Sable body. The rejoin screenshot showed the same magenta face, and the saved data after stop retained the plot position. The full check did not complete: the harness expected mass `2.0`, but the pinned Sable `#sable:heavy` rule assigns two units to each stone block, for `4.0` total.
- Runs 7, 9 and 10 (`candidate-84-agxcu6jj`, `candidate-84-vi8x_23o`, `candidate-84-i5rlwg82`) did not reliably get past input. Run 7 recorded neither item consumption nor saved cover data. Run 9's lever was on by the failure screenshot but not at the console check; run 10's lever remained off even with bounded polling. The input check came before applying the Cover. No candidate crash or rejection was established.
- Current native run #30 passed in 3m51s (`candidate-84-sb9w3g9w`). Covers JAR `R35biaZf` (44,232 bytes; SHA-512 `635fbdba8eba8527a0de944d77a9f0c10eca47135ecbca4070e7cae9609e41e61723ed2c70108b71be45021cbdc78c1bb746420e37e268100342995d42dd978d`) and Cable Facades JAR `XWCAtdzJ` (285,434 bytes; SHA-512 `c7753e7eeeb76b55dee2b66fb6b311d358688dbd20f2b42977cd9366bb9a8be690635ffc5243d470321364d6b1f041673f2a021e43b37794f42c6fcc45671f86`) were staged on both sides. No datapack fix; the scratch client rebound use-item to F8 for local input. The server confirmed the player consumed the Cover, then saved it at packed position `203`. Sable assembled the two stone blocks at mass `4.0` and moved the Cover into plot position `5629783292103393409`, with no block at the source. The persisted key and mass matched after dedicated restart. All three crops (placed, assembled, rejoined) had 3,068 magenta pixels out of 3,136. Both phases joined over rendered loopback with Sable UDP, saved, and exited cleanly.
- Still pending: shaft-bracket rotation ([open #2](https://github.com/Leclowndu93150/Aeronautics-Covers/issues/2)), unpaused flight and performance. [Open #1](https://github.com/Leclowndu93150/Aeronautics-Covers/issues/1) reports a crash with an Extra Copycats grid block not present in the frozen pair. The Covers JAR declares MIT while Modrinth lists All Rights Reserved; Cable Facades declares ARR. No publication permission was established.
- Tier B: `CoverContraptionRenderer#renderCovers` iterates cover entries on the Create contraption render path, allocates a translucent `AlphaWrapper` per applicable render type within that loop, and submits baked quads. Compare matched visible Create contraptions at increasing cover density, measuring frame times and allocations on the weak client. The paused Sable screenshot test does not exercise this Create renderer path or quantify its cost.

<a id="slice-dice-basin-cutting-tool-durability-and-restart-persistence"></a>
### Slice & Dice: basin cutting, tool durability, and restart persistence

[Slice & Dice 4.3.4](https://modrinth.com/mod/slice-and-dice/version/D6mQaFRW) (row 146) passed an isolated run in `candidate-146-6itar1d_`. The exact Modrinth JAR `sliceanddice-4.3.4-neoforge.jar` was staged on both sides with no extra dependency overlay: it bundles Atmosphere 1.0.18 and the frozen Kotlin for Forge 5.13.0 and Create 6.0.10 satisfy its declared requirements. SHA-512: `18fc9c70d2958ad6a0e7106ca2a5659d664fe9d5001a02afbd0c7d6980749764fcd90203abb2b9c6d7b1c8e564e421be04dfca1aeb25974371d7deeabf4b96a3`. Both phases had rendered loopback joins, Sable UDP authentication, `save-all flush`, and dedicated exit 0. An identical earlier pass is retained at `candidate-146-5rsh_yh4`; both used harness `.auto/trial.py` SHA-256 `85fb7408b052b2329ae8bc35de5df40bacc7596a12915e423935af2d489bc1d8`.

The candidate ships no built-in cutting recipes, so the probe adds a trial-only datapack (`world/datapacks/intake_slicer_fixture`, recipe `intake_fixture:kelp_cut`: one `minecraft:kelp` to two `minecraft:dried_kelp`, tool `#c:tools/knife`). A hopper fed kelp into a Create Basin with a Slicer one block above holding an iron knife, driven at `-32.0f` RPM by a Creative Motor through a small cogwheel. The slicer cannot sit directly on a basin (`SlicerBlock.canSurvive` rejects it), so the fixture leaves an air gap, which matches the inherited two-blocks-below `getBasin()`. Observed: `Running` went to `1b`, the basin produced two dried kelp, the knife took damage `1`, and `Running` returned to `0b`. After a dedicated restart the two dried kelp were still in the basin and the knife still had damage `1`; a second kelp then drove `Running` to `1b` again, the count reached four, and the knife took damage `2`. This does not test belt/depot cutting, the mixing and filling recipes, secondary outputs, or performance.

The fixture proves basin cutting works. The converted Farmer's Delight cabbage recipe remains unverified. `FarmersDelightCompat.toBasin` injects every `CuttingBoardRecipe` (excluding `*_manual_only` paths) as `sliceanddice:cutting/<ns>/<path>`, and the server loaded 112 cutting recipes into the basin trie. Adding a second fixture recipe with the same shape as converted cabbage (`farmersdelight:cabbage` to five dried kelp, tool `#c:tools/knife`) produced the fixture's five rather than Farmer's Delight's two cabbage leaves, so the injected copy either loses recipe arbitration or is not reachable in this basin path. That is a gameplay-compatibility follow-up, not evidence of a crash or bypass. The fixture recipe is trial-only.

The earlier failed attempts are retained for diagnosis and earn no credit. `candidate-146-uevki_85` drove -16 RPM, below the scratch `create-server.toml` MEDIUM threshold of 30 that `SlicerBlock.getMinimumRequiredSpeedLevel` requires. `candidate-146-fv2_loun` reached a connected -32 RPM drive but timed out waiting for cabbage output; the cause in that fixture was not established. The exact implementation accepts `speed < 0` unless `ignore_rotation` is enabled. `candidate-146-k_s3l4rj` was a harness regex bug on `0.0f`. `candidate-146-fgws8l29`, `candidate-146-h5shbq0v`, and `candidate-146-zzm54bpd` established that the slicer's held item, `Speed`, and `NeedsUpdate` were all correct while `Running` stayed `0`, which pointed at recipe matching rather than scheduling. `candidate-146-8i7hstzt` failed only because the fixture JSON carried `processing_time`, which `ProcessingRecipe.validate` rejects for a recipe whose `canSpecifyDuration()` is false. No trial-only config override was applied; the exact-pin defaults `consume_tool_durability=true` and `ignore_rotation=false` were preserved.

<a id="aether-basic-ores-row-10-historical-failures-and-current-retry"></a>
### Aether: Basic Ores (row 10): historical failures and current retry

- Run 46 staged [Aether: Basic Ores 1.0.0](https://modrinth.com/mod/aether-basic-ores/version/KhqgoxtV) on both sides with Aether 1.5.10 and Deep Aether 1.1.5.1. The rendered client joined and entered the Aether. The server successfully marked 81 chunks for force-loading, but the harness expected `for force loading` instead of the actual `to be force loaded`. The trial stopped before loot, smelting, or restart. The saved full Aether chunk contained natural `aether_ores:holystone_iron_ore` at `(-52, 41, -61)`, decoded from the section palette and packed block states before any fixture was placed. Raw: `candidate-10-m874z_z5`, `/tmp/pi-experiment-c851355ef443db90.log`.
- All eight candidate `aether_ores:crushing/holystone_*_ore` recipes failed to parse against frozen Create 6.0.10. Their exact output objects use `item` where the codec expects `id`; the log reports `No key id` for those objects. Create [#9220](https://github.com/Creators-of-Create/Create/issues/9220) and duplicate [#10002](https://github.com/Creators-of-Create/Create/issues/10002) describe the same schema mismatch for a different mod, not a fix for this archive. No matching Aether: Basic Ores report was located. The standalone smelting recipe has an `id` result but remains unverified at runtime.
- Run 47 (`candidate-10-hm_vo784`, `/tmp/pi-experiment-5505c85a5287ed77.log`) stopped before world load with `bind(..) failed: Address already in use`. Port 46477 was already bound by a wildcard UDP socket on the agent; the harness had probed only TCP. The updated selector checks both protocols, and a local socket test confirmed that it skips a wildcard UDP collision. Unlike open Sable [#655](https://github.com/ryanhcode/sable/issues/655), this trial identified a live external socket and did not disable UDP.
- Run 48 (`candidate-10-5onlh6b3`, `/tmp/pi-experiment-31c69a60c86120db.log`) joined with Sable UDP, found the same natural ore and queried it live. `loot ... mine -52 41 -61 minecraft:iron_pickaxe` returned `Dropped 1 [Holystone Iron Ore] from loot table aether_ores:blocks/holystone_iron_ore`, not raw iron. The unenchanted tool was explicit. The exact candidate uses the old direct `predicate.enchantments` key for its Silk Touch branch, whereas the frozen vanilla iron loot table nests it at `predicate.predicates.minecraft:enchantments`. That mismatch is consistent with the observed drop; no matching upstream report was found. The harness stopped at the loot assertion before testing smelting or restart. Row 10 remains pending and the last passing 24-row selection was restored.

- Native #31 failed after 2m20s (`candidate-10-ygqu0tle/placement-native.log`) with the exact both-sides 75,695-byte `KhqgoxtV` JAR, SHA-512 `e8b4f553c3dc418c586436ff0ea2a317fc1d9f590f67b8cd2c049352b9feaf94eca47add5212256a6bca4d1d818b354b159843cb94573b269fdc2393815df2cf`. The scratch datapack ported eight loot predicates and eight crushing recipes to the frozen codecs without changing their ingredients, timing, yields or probabilities. The same generated ore at `(-52, 41, -61)` yielded one raw iron for a normal pick and one Holystone Iron Ore for Silk Touch. No candidate crushing parse error recurred, but no wheels ran. The direct-inventory furnace fixture gave no ingot within 30 seconds and no reload ran. This was not a pass or a hard gate. Lithium 0.15.4's exact furnace mixin sleeps idle furnaces and wakes on `setChanged`; use normal hopper inputs and capture inventory/timer diagnostics if the furnace still fails. First-acquisition progression remains untested.

- Native #32 passed in 4m07s (`candidate-10-w88svsd5`) with the same pins and scratch schema port. At the ore position decoded from a saved full Aether chunk, direct loot evaluation reproduced one raw iron for a normal pick and one Holystone Iron Ore for Silk Touch. Hoppers fed the actual Silk Touch drop and coal into a vanilla furnace, producing one ingot. The first ingot and natural ore persisted after a clean dedicated restart; a second hopper-fed furnace smelted a fresh drop. Both phases rendered over Sable UDP and saved cleanly. The result does not establish why the direct-slot fixture stalled, prove physical mining or crushing wheel output, or assess the first acquisition of diamond or other ores. The scratch datapack is not a baseline change.

<a id="compact-controls-row-75-historical-failure-and-current-retry"></a>
### Compact Controls (row 75): historical failure and current retry

Run 49 staged [Compact Controls 1.0-pre-release](https://modrinth.com/mod/create-aeronautics-compact-controls/version/o6WSuJTg) on both sides. The exact MIT JAR reports `1.0-beta` internally and loaded with NeoForge 21.1.266, Create 6.0.10, Sable 2.0.6 and the Aeronautics/Simulated 1.3.3 bundle. The rendered client joined and authenticated over Sable UDP. The small engine item registered, but the server rejected its bundled recipe `aerocompact:small_airplane_engine`: ingredient `F` is `aeronautics:portable_engine`, which the frozen registry does not recognize. The powered-crafter fixture stopped on `Unknown item 'aeronautics:portable_engine'` before ignition or restart. The frozen Simulated JAR instead contains color-specific engines in the `simulated` namespace (for example, its recipe yields `simulated:red_portable_engine`). No matching report or publisher issue tracker was found. No recipe override or ingredient substitution was applied in run 49. Raw: `candidate-75-h79qoqzp`, `/tmp/pi-experiment-27ea671d76731145.log`.

Current native run #29 passed (`candidate-75-tusd9qfr`, 3m49s). Both sides used the same 313,851-byte MIT JAR, SHA-512 `7d12b68b134b00420fa991243d0b1c016f26fd54a626a60d6ab73af620b4e66921e4838399d725bc96328d82bd2cb3d93713524c5a6606e8ae8b254fc2725989`, with frozen dependencies and Chunksmith intact. The fingerprinted trial datapack changed only recipe key `F` from `aeronautics:portable_engine` to `simulated:red_portable_engine`, which requires an engine assembly, an iron plate, and a blast furnace. A powered vanilla crafter consumed the ingredients and deposited one small engine. A separate placed engine with fixture-seeded fuel and frequencies responded to its matching Create Redstone Link (`0 → 15 → 0`), used one of two coal, and held its paused reserve at 1,535 ticks. After a rendered Sable UDP rejoin, the output and 1,535-tick reserve persisted; restoring the signal resumed the burn, and cutting it paused the reserve at 1,469 ticks. No thrust, moving assembly, player UI, other controls, or performance result. The fix is not applied to the frozen or release pack.

Tier B: in this exact JAR, `EngineBlockEntity#serverTick` calls `ReceivingLink#readNetwork` for linked engines. Each receiver scans its same-frequency peers until it finds signal 15 or runs out. Compare matched engine counts with unique and shared frequencies at idle and partial signal, on the dedicated server, and report tick time and allocation profiles before drawing a severity conclusion.

<a id="combined-weightworks-lift-patch-trial-no-isolated-credit"></a>
### Combined Weightworks / Lift Patch trial (no isolated credit)

Run 53 replayed 23 isolated overlays with Chunksmith retained and passed both combined checks. In `batch-sable-sail-eesfv099`, four fresh worlds used the same up-facing white sail above one full Copycat block. Each sampled exactly 20 game ticks from rest, then repeated with a fresh assembly after dedicated restart. The samples were identical across the two phases.

| Overlay | Mass | Vertical velocity after 20 ticks (blocks/s) |
| --- | ---: | ---: |
| None | 1.25 | −8.064 |
| Weightworks | 0.26 | −3.653 |
| Lift Patch | 1.25 | −7.160 |
| Both | 0.26 | −3.793 |

Weightworks changed mass in both comparisons. Lift Patch slowed descent at the original mass and sped it up with Weightworks in this fixture. The test establishes coexistence and a direction change for this loadout, not general flight behavior or performance. Exact staged pins, phase logs and `samples.json` are in the batch receipt. The prior attempt stopped before a baseline result and earned no credit.

<a id="more-girder-brass-recipes-and-encased-shaft"></a>
### More Girder: brass recipes and encased shaft

Run 54 tested row 151 (More Girder 2.3.0 `24zvpwoC` and mandatory Strut Your Stuff 1.3.1 `BOTN7zzN`, exact hashes and both sides in `candidate-151-jnp0twqo/pin.json`). Powered crafters made eight brass beams, then six struts using the beam output. The brass beam encased shaft drove the output shaft at −16 RPM from rest; the saved fixture, a replacement shaft and a fresh beam craft passed after dedicated restart. This did not test walk-on strut collision, schematics or moving assemblies. Upstream [#16](https://github.com/Agent772/Create-More-Girder/issues/16) and [#17](https://github.com/Agent772/Create-More-Girder/issues/17) were closed with maintainer-reported fixes in 2.2.0; those paths were not exercised here.

Run 54 stopped during the separate Dyeable Components replay (`candidate-86-7h0jwt5d`). The one-shot chest query found no red tire, but the saved Anvil chunk held one exact red tire in that chest and recorded the intended recipe on the empty crafter. Run 55 polled for the same exact recipe outputs and kept the original restart checks. It passed 24 isolated overlays and both no-credit batches. The fresh receipts are `candidate-151-4yqrosw3` and `candidate-86-80hk0quj`; raw logs: `/tmp/pi-experiment-1d6fe43ca1763b4c.log` (54) and `/tmp/pi-experiment-415900ed89debaed.log` (55).

<a id="design-n-decor-paired-stationary-millstones"></a>
### Design n’ Decor: paired stationary millstones

[Design n’ Decor 2.2b](https://modrinth.com/mod/create-design-n-decor/version/uQsIRky8) (row 125) passed an isolated 5m22s run in `candidate-125-8kpum2yk`. The exact JAR was staged on both sides with no additional dependencies or mod-config overrides. Base and veridium millstones each processed one cobblestone into one gravel at 64 RPM. Each retained that gravel on dedicated restart and processed a fresh cobblestone, reaching two gravel. Both phases rendered, authenticated Sable UDP, saved and stopped cleanly. Moving assemblies, other variants and performance were not tested. Raw output: `/tmp/pi-experiment-1757aa10306101b6.log`.

The run used all three byte-identical [frozen 0.1.2 archives](../promotions.md#private-artifacts); the missing 23 client references were restored and checked against the frozen manifest. SHA-256 inputs for reuse review: `.auto/trial.py` `496299d9da00441b8c06f30e0b522c3f4ba228f3399870c3a1909a54a2126111`, `.auto/measure.sh` `f46efa053e3c4633274459c1d830800b6aadd9ae948400e57e9f675a07971767`, `.auto/receipt_cleanup.py` `c1ac2adf53dffacf2e93bed2b801180cb3cce886c8be69e0818fe7f501bd850b`, baseline `options.txt` `1661b70c68eeed8944675aa0087af2e800acac92af6e7079b8225a7a29d502d8`. The pin and staged sides are in the receipt. This is a local isolated pass, not a native cumulative keep: single-row mode emits no metric. The last native keep remains #55 at 24.

<a id="create-wings-plus-angled-sail-recipe-and-sable-persistence"></a>
### Create: Wings Plus: angled-sail recipe and Sable persistence

[Create: Wings Plus 1.4.5](https://modrinth.com/mod/create-wings-plus/version/NmJER9Ru) (row 92) passed an isolated diagnostic run in `candidate-92-ymlokehr`. The exact Modrinth JAR `createwingsplus-1.4.5.jar` was staged on both sides with no extra dependencies or config overrides; frozen Create 6.0.10, Aeronautics/Simulated 1.3.3 and Sable 2.0.6 satisfy the embedded manifest. SHA-512: `140e4ac40a4411fce82111ad51c98443764a8ded2f14a8857b3f9e5a733a5b6afebb39983def0b87f72bf5f6bf7c835eed7542d31e68c59d39fc654efab3e7e2`. Both phases had rendered loopback joins, Sable UDP authentication, `save-all flush`, and dedicated exit 0. Tested `.auto/trial.py` SHA-256: `536dc9812e18fa85e48c65ced774c9bf4a84a653272dfa8617769ddb78243dbe`. Raw output: `/tmp/candidate-92-run5.log`.

A powered vanilla crafter consumed the real `WW` / `W ` pattern of three Create white sails and delivered three `createwingsplus:angled_sail`. The placed block assembled into a one-block Sable body with effective mass `0.25`. After dedicated restart, the output chest still held three angled sails and the saved Sable body still reported `0.25`. The body was then removed, and a fresh powered craft again delivered three angled sails. This does not test windmill rotation, lift, moving assemblies, the other recipes, or performance.

The `0.25` mass is not the candidate's intended value: its `half_sail.json` repeats the `selector` key, so Gson retains only the final selector and the intended priority-1005 `0.125` rule does not select `angled_sail`. The ordinary angled sail is in `create:windmill_sails`, matched by Sable's priority-1001 `#create:windmill_sails` super-light rule at mass `0.25`. The probe records the resulting effective behavior without editing the archive. No matching upstream report was checked here. JAR and Modrinth notices are All Rights Reserved; the JAR also embeds the source link.

Earlier uncounted attempts were harness corrections only: `candidate-92-u0nljvfn` expected the intended `0.125` before inspecting the duplicate selectors; `candidate-92-jid1cb50` looked for the block at its original world position after Sable moved it into a sub-level; `candidate-92-ejt0z6em` tried to replace an already-identical chest; and `candidate-92-qozj_nw6` tried to re-place an already-powered redstone block. Each reached a rendered client and saved evidence; none was a candidate crash or a counted failure.

<a id="chunksmith-stays-in-the-pack"></a>
### Chunksmith stays in the pack

Rows 260 and 514 are historical comparisons, not active candidates. Both trials removed Chunksmith. The exact ChunkyBorder 1.2.18 NeoForge manifest declares `chunky` mandatory (`[1.4.10,)`, `side="BOTH"`); the [publisher](https://github.com/pop4959/ChunkyBorder) describes it as a Chunky add-on. The results do not establish compatibility with Chunksmith alone. Neither row counts toward the active isolated passes; the pre-scope-change best of 25 included both. No pack pins changed.

Scratch cleanup retains worlds, logs, screenshots, saved sample files and pin manifests. Staged mod and runtime copies are removed after trials, so an old receipt directory is evidence rather than a launchable instance.

<a id="limits-and-follow-ups"></a>
### Limits and follow-ups

- **90 — tested setup and scope:** The exact MIT beta3 JAR was staged on both sides with frozen Create 6.0.10 and Offroad 1.3.3. [Upstream #2](https://github.com/Ughdhdh/Big-Tires/issues/2) was closed after the maintainer reported a crafting fix. The exact recipe uses `c:stripped_logs` and `create:shaft`; the local recipes passed with both oak and birch. Commands copied the real outputs into the mounts, so manual fitting, moving contact, shader emissivity ([open #3](https://github.com/Ughdhdh/Big-Tires/issues/3)), and performance remain untested. Raw run: `/tmp/pi-experiment-53226ed742531585.log`.

- **67 — tested setup:** Both sides used [Discovery 2.2.0](https://modrinth.com/mod/create-aeronautics-discovery/version/bhDula1K), All Rights Reserved, with frozen Create 6.0.10, Aeronautics 1.3.3 and Sable 2.0.6. A stone pad below the unchanged template limited its drop when normal server physics resumed. The pad remained in the world and was not assembled into the balloon. No mod config changed. Natural flyovers, other templates, flight, and performance were not tested.
- **67 — earlier observations:** Run 43 stopped in the frozen Let Me Despawn control during client loading, before Discovery staged. In run 44 (`candidate-67-mb0vnm01`), the unsupported balloon retained its UUID but fell from Y215.12 to Y173.40 by rejoin. Mass fell from 19.25 to 15.5, and the saved plot lacked parts of the basket, the altitude sensor and the burner. The exact template has an impact-triggered pin; terrain impact is consistent with the evidence, but the cause of the damage was not isolated. Run 45 does not clear that result. Flyovers re-enabled on restart after being toggled off, reproducing [#15](https://github.com/Corvinoo/CreateAeronauticsDiscovery/issues/15) on this pin. A later upstream change is not evidence of a fix in 2.2.0.

- **108 — tested setup and scope:** The [exact CurseForge file](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-more-envelopes/files/9208985) has a 5.0.0 display name, a `create_more_envelopes-10.0.0-neoforge-1.21.1.jar` archive name and an internal 9.0.0 version. The MIT archive introduces new blocks and models. This trial staged it on both sides despite the catalog's `Server` label. Frozen NeoForge 21.1.266 meets the JAR's 21.1.232 minimum, and the publisher's Aeronautics requirement is met by frozen 1.3.3. The publisher metadata exposed no source or issue tracker, and exact namespace searches found no matching report. Commands placed the display blocks and copied the crafted stacks between crafters. Tag membership does not prove balloon sealing or lift; those, moving assemblies, doors, manual placement and performance remain untested.

- **69 — tested setup and scope:** The [exact Sticky Wheels JAR](https://modrinth.com/mod/create-aeronautics-offroad-addon-stickywheels/version/deDogNwF) declares All Rights Reserved and requires NeoForge 21.1.228 or later and Aeronautics 1.2.1 or later on both sides. Frozen NeoForge 21.1.266, Aeronautics 1.3.3, bundled Offroad 1.3.3, and Sable 2.0.6 were unchanged. No extra mods or config changes were needed. The [publisher tracker](https://github.com/Gr00ze/minecraft-neoforge-stickywheels/issues) returned no issues. This checks the standard tire's recipe, mount storage, client rendering and ordinary block-drop path. The command transferred the stack, so manual installation, the other three sizes, config and sound behavior, and grip on moving wall or ceiling rigs are unverified.
- **69 — performance follow-up:** The exact `WheelMountBlockEntityMixin` invokes `StickyPhysics.applyStickyForces` during Sable physics for eligible tire contacts, allocating vectors and a context. Tier B, unmeasured: compare a matched route, wheel and body count with and without the overlay; record Spark tick time and JFR allocation data separately from whether the vehicle stays on the surface.
- **79 — tested setup and scope:** Only the server received [Aeronautics Structures 1.0.0](https://modrinth.com/mod/create-aeronautics-structures/version/zqu3Dyza). The unchanged client rendered the hangar using the frozen content mods. Create 6.0.10, Aeronautics 1.3.3, Copycats+ 3.0.11, Tectonic 3.0.28 and Sparse Structures 3.0 stayed installed, with default-for-pack spreading factor 1.25 and ID-based salts enabled. No matching issue was found in the publisher listing or GitHub issue search. [Sparse Structures #60](https://github.com/MaxenceDC/sparsestructures/issues/60) describes a different setup with a zero spread factor; [#32](https://github.com/MaxenceDC/sparsestructures/issues/32) concerns the diagnostic dump command, not generation. Other templates or seeds, frequency, loot, working machinery, existing-world migration and generation cost remain unverified. The exact JAR's license is unspecified; Modrinth lists All Rights Reserved. Resolve publication permission separately.
- **79 — harness corrections:** Run 38 (`candidate-79-a9el2kr9`) reached the live markers and render, then waited for `force loaded` where vanilla reported `for force loading`. Run 39 (`candidate-79-s7a38l24`) completed placement and found the same hangar after reload, but setting an already-spectating player's game mode emitted no acknowledgement. Run 40 checked explicit spectator state and completed both phases. Neither earlier interruption was a candidate crash.
- **165:** Both sides used [Trash Cans 1.1.2](https://modrinth.com/mod/trash-cans/version/TbzPls06), [Config Lib 1.1.8](https://modrinth.com/mod/supermartijn642s-config-lib/version/qKL9jM75), and [Core Lib 1.1.26b](https://modrinth.com/mod/supermartijn642s-core-lib/version/Bmsxj5pY), all All Rights Reserved. No Mekanism was added. Run 36 (`candidate-165-h7q_6ps7`) wrongly expected a custom name to protect an allowlisted item. The saved world showed all five named cobblestone in recovery history and only the iron left in the hopper. In the exact JAR, `matchesItemFilter` compares item IDs via `ItemStack.isSameItem`, while `pushDeletedItem` preserves components via `ItemStack.isSameItemSameComponents`. Run 37 waited for each hopper batch to drain and checked the resulting history. [Upstream #47](https://github.com/SuperMartijn642/TrashCans/issues/47) is open about component-sensitive filtering; the maintainer reported a GUI insertion/recovery fix in 1.1.2 in [#64](https://github.com/SuperMartijn642/TrashCans/issues/64). This trial seeded only the filter and did not test GUI recovery, other can types, oversized individual stacks, or performance.

- **135 — scope:** The [exact Torchmaster 21.1.13 JAR](https://modrinth.com/mod/torchmaster/version/JmlakQNo) was staged on both sides with no added dependency. Commands placed and destroyed lanterns; the lights were generated by the lantern, and bounded snapshots with ticks frozen checked the actual blocks at every tracked position. [Upstream #247](https://github.com/Xalcon/TorchMaster/issues/247) was closed after the maintainer explained that tools such as WorldEdit or Building Gadgets can bypass ordinary removal. The local test covered ordinary destruction in loaded chunks, not those tools, the Frozen Pearl, light levels, spawn suppression, or crafting.
- **135 — warning and performance:** Both sides logged `Reference map 'torchmaster.refmap.json' for torchmaster.mixins.json could not be read`. The exact JAR omits that file and has empty common and NeoForge mixin lists. No matching issue was found; [#265](https://github.com/Xalcon/TorchMaster/issues/265) was an older Fabric injection failure, not this warning. Tier B, unmeasured: the lantern tick checks one tracked light and periodically looks for a placement; `removeChildLights` visits the entire tracked list. Profile light generation with matched lantern counts and measure bulk removal separately.
- **131 — scope:** The [exact MIT Alloyed JAR](https://modrinth.com/mod/alloyed/version/VtGEohEU) was staged on both sides with frozen Create 6.0.10 and Farmer’s Delight 1.3.4, without added dependencies. Commands loaded recipe inputs; real hoppers supplied fuel and extracted output. The test did not cover manual UI, mid-cook restart, tool recipes, or moving assemblies. Both client boots logged `Missing sound for event: alloyed:forge_crackle`; the exact `assets/alloyed/sounds.json` defines only the bronze bell. No matching issue was found in the publisher tracker. The forge rendered and cooked; this does not clear its missing audio.
- **131 — upstream and performance:** The older [startup report #25](https://github.com/cassiancc/Alloyed/issues/25) has follow-ups after closure. Neither local boot hit it, but the exact build still calls `CommonEventsHandler.setupCommon` directly from `NeoForgeEntrypoint.commonSetup`; this is not proof that the dispenser-registration race is fixed. [Open #48](https://github.com/cassiancc/Alloyed/issues/48) concerns connected textures with Create Deco, which was not installed in this isolated overlay. Tier B, unmeasured: `ForgeBlockEntity.tick` marks the block entity dirty while cooking. Compare matched fueled and idle forge counts using Spark/JFR and measure save timing separately.
- **120 — scope:** The [exact Create Deco 2.1.3 JAR](https://modrinth.com/mod/create-deco/version/qrcMVoBD) requires Create and was staged on both sides with frozen Create 6.0.10. [#241](https://github.com/talrey/CreateDeco/issues/241) was closed after the maintainer added individual coin drops for the next 1.21 release; the exact loot table and local block destruction agree. The test used commands to place and destroy blocks, so it did not exercise manual placement (the older [#116](https://github.com/talrey/CreateDeco/issues/116) was fixed for Forge 1.20.1 in 2.0.1), tool behavior, other metals, cage lamps, catwalks, schematics, shaders, or performance. The archive declares All Rights Reserved while Modrinth lists MIT; resolve before publication.
- **120 — white placard defect:** Both overlay server boots logged `Parsing error loading recipe createdeco:placard`, absent in the frozen control. The exact recipe has `{ "id": "minecraft:white_dye" }` as an ingredient where this Minecraft version expects `item`. [#268](https://github.com/talrey/CreateDeco/issues/268) and [#282](https://github.com/talrey/CreateDeco/issues/282) were closed as fixed for the next release; [#306](https://github.com/talrey/CreateDeco/pull/306) merged the key correction after this JAR was published. The pin still rejects the recipe. Both dedicated boots reached play; the singleplayer world-open failure reported in #268 was not tested. No datapack or mod override was applied.
- **120 — startup follow-up:** [#262](https://github.com/talrey/CreateDeco/issues/262) reported a parallel sprite initialization crash with Deco 2.1.3, Create 6.0.9, Ponder 1.0.81 and NeoForge 21.1.227. The exact Deco JAR still calls `CTSpriteShifter.getCT` in `SpriteShifts.lambda$vault$0`. Neither local boot reproduced the error with Create 6.0.10, nested Ponder 1.0.82 and NeoForge 21.1.266; this does not clear a possible race.
- **48 — tested setup:** Both sides staged the [exact MIT Lift Patch JAR](https://modrinth.com/mod/create-aeronautics-lift-patch/version/b5GqYXEI) with frozen Sable 2.0.6, Create 6.0.10 and Aeronautics 1.3.3. The hosted version is 1.1.0; the JAR identifies itself as `ldfix` 1.0.0. Runs 27–28 did not establish the intended launch velocity in the frozen control, so the impulse fixture was dropped. Run 29 found faster descent, the opposite of its prediction. Run 30 replicated that difference in fresh worlds, including after dedicated restart. Only the controlled drop of one horizontal Create sail was tested; a faster descent does not establish improved lift or flight.
- **48 — upstream and performance:** The single-sail climb report ([open #1](https://github.com/TheShaggyCreeper/Create-Aeronautics-Lift-Fix/issues/1)) was acknowledged by the author; this fall test does not clear it. The closed copycat-sail report ([#3](https://github.com/TheShaggyCreeper/Create-Aeronautics-Lift-Fix/issues/3)) describes a multiplier workaround, not tested here. For [open #5](https://github.com/TheShaggyCreeper/Create-Aeronautics-Lift-Fix/issues/5) the maintainer suspects an overwrite conflict with Wind Tunnel, which was not installed. Propeller handling ([open #7](https://github.com/TheShaggyCreeper/Create-Aeronautics-Lift-Fix/issues/7)) was not tested. Tier B, unmeasured: the overwritten `BlockSubLevelLiftProvider.sable$contributeLiftAndDrag` adds speed-squared soft-cap terms inside `ServerSubLevel.prePhysicsTick`’s provider loop. Compare physics CPU time at matched sail counts and flight speeds.
- **73 — tested setup:** Both sides staged [Narrow Roads 0.4](https://modrinth.com/mod/create-offroad-narrow-roads/version/oArFA0XU) with frozen Create 6.0.10, Offroad 1.3.3 and Simulated 1.3.3; no extra dependency was added. Run 25 (`candidate-73-gbrlwnln`) crafted all three outputs but the harness expected +16 RPM. Create’s north-facing motors generate −16 RPM, confirmed on both motors and mounts in saved chunk data. The same save showed −16 RPM on the lateral side shaft, its source set to the lateral mount, and 0 on the compact side shaft. Run 26 corrected the sign without changing the fixture or injecting kinetic NBT.
- **73 — upstream and limits:** No matching report for this fixture was found in the publisher listing or GitHub issue search. The [0.5 notes](https://modrinth.com/mod/create-offroad-narrow-roads/version/1xu3aQWh) announce schematic tire persistence and lateral-shaft Z-fighting fixes; the [0.5.1 notes](https://modrinth.com/mod/create-offroad-narrow-roads/version/aaIULYZb) announce a loot-table fix. The exact 0.4 archive has no loot tables of its own. This run did not test block drops, schematics, visual stability in motion, mounted tires, driving, or performance. The JAR declares All Rights Reserved while Modrinth lists MIT; resolve before publication.
- **78 — tested setup:** Both sides staged [Linear Bearing 1.3.5](https://modrinth.com/mod/linear-bearing/version/8SJdnoXS) and [Linear Bearings Fix 1.0.3](https://modrinth.com/mod/linear-bearings-fix/version/MQ6XuOMQ) with frozen Create 6.0.10, Simulated 1.3.3 and Sable 2.0.6. [Fix issue #4](https://github.com/Mr-Zombii/linearbearingsfix/issues/4) was closed after the maintainer released the dedicated constructor fix in 1.0.3. Both local boots logged `Patched Linear Bearing for dedicated server: removed 2 client listeners and 1 client initializer`. The fixture tested one converter recipe and one stationary kinetic-to-redstone path, not the sliding bearing, ship movement, other speeds or performance. Both JARs declare All Rights Reserved while the hosted catalogs list Apache-2.0; resolve before publication.
- **78 / 37 — replay correction:** Run 22 (`candidate-78-uzmwynzx`) passed both Linear Bearing phases but stopped when an unequipped client in `candidate-37-gwzoy69x` earned Create's stressometer advancement. Pinned Cyber Goggles 8.8.5 can report that goggles are worn without equipment. Runs 23 (`candidate-37-icj0ohop`, diagnostic only) and 24 retained that JAR and set `goggles.gameMode.enableGoggles = false` in the scratch client’s `config/create_cyber_goggles-client.toml`. At the same aim, the client stayed unawarded for eight seconds without a Curio, earned the advancement after Curios equip, and earned it again at a fresh gauge after dedicated restart and revocation. No canonical setting changed.
- **372 — tested setup:** The [exact Let Me Despawn JAR](https://modrinth.com/mod/lmd/version/83U4ROV4) and [Almanac](https://modrinth.com/mod/almanac/version/hvOxynOa) were staged only on the server; the client was unchanged. The JAR requires NeoForge 21.1.262 or later ([#76](https://github.com/frikinjay/let-me-despawn/issues/76)); pinned Almanac supplies Dungeon Config 1.26.11.1 as a nested JAR ([#77](https://github.com/frikinjay/let-me-despawn/issues/77)). Commands spawned the loose inputs, not the equipped or recovered items. The test covered ordinary zombies and unenchanted swords, not natural populations, spawners, curses, Endermen, or migration of worlds with preexisting gear.
- **372 — upstream and performance:** [#22](https://github.com/frikinjay/let-me-despawn/issues/22) is an open Forge 1.18.2 report of lost gear across reload. [#45](https://github.com/frikinjay/let-me-despawn/issues/45) is an unconfirmed Fabric 1.20.1 lost-gear report; [#53](https://github.com/frikinjay/let-me-despawn/issues/53) reported duplication on Paper 1.21.4. The exact local NeoForge trial recovered one sword in each overlay phase. [#80](https://github.com/frikinjay/let-me-despawn/issues/80) was fixed upstream in this pin; the exact `letmedespawn$preventSpawnerPersistence` checks spawn markers before querying the name. Easy NPC was not installed or tested. [#64](https://github.com/frikinjay/let-me-despawn/issues/64) concerned older Almanac and Create Frogports; user feedback on test builds is not a performance result for this pin. Tier B, unmeasured: compare matched entity and spawner workloads with Spark/JFR, and check Frogport cost separately.
- **24 — tested setup:** The [exact All Rights Reserved JAR](https://modrinth.com/mod/create-copyfoxes/version/3p7AS7dV) requires Create and Copycats+; both scratch sides used frozen Create 6.0.10, Copycats+ 3.0.11 and Sable 2.0.6. Commands set block states and materials but did not set collision results or mass. The JAR’s `data/copyfoxies/physics_block_properties/copyfox_dual_half_layer.json` assigns 0.1 and 0.4 to the assembled one- and four-layer states. No direct issue matching this fixture was found in the publisher listing or GitHub issue search. Manual placement/material application, crafting, other shapes, moving-body collisions and performance remain untested.
- **24 — startup warnings:** Both client and server boots logged `Reference map 'copyfoxies.refmap.json' for copyfoxies.mixins.json could not be read`. The exact JAR names that refmap but does not contain it; the configured mixins target fox behavior/rendering, which the trial did not exercise. Both client boots also logged ModernFix’s `Mod 'copyfoxies' is calling replaceAll on the model registry` warning. No matching issue for either warning was found. The trial’s layers rendered; broader mixin/model compatibility and resource reload cost were not established.
- **37 — tested setup:** The [exact All Rights Reserved release](https://modrinth.com/mod/create-aeronautics-x-curios-api-compat/version/mFcxlsvt) declares version 2.0 despite the `-2.2.jar` filename. The private pair already included Curios 9.6.1, Create 6.0.10, and Aeronautics/Simulated 1.3.3. Commands assigned the gauge owner and equipped the item but never granted the advancement. Run 18 (`candidate-37-oab582s2`) stopped before equip: the saved fixture had a 16 RPM motor and a 0 RPM gauge with no source after an owner NBT edit. Create rereads kinetic state on that edit. In run 19, assigning the owner before placing the motor gave a working gauge without setting its speed directly.
- **37 — upstream and limits:** The publisher’s 2.0 notes report an initialization fix ([#1](https://github.com/titammods/aeronautics-curios/issues/1)) and a remote-typewriter Escape fix ([#2](https://github.com/titammods/aeronautics-curios/issues/2)). Both boots passed locally, but remote typewriter use and its Escape path were not tested. The open [third-person alignment report](https://github.com/titammods/aeronautics-curios/issues/4) concerns Fresh Animations Player Extension with EMF/ETF, not this fixture. Manual slot interaction, third-person rendering, other wearables, and performance remain unverified.
- **96 — tested setup:** The [exact MIT JAR](https://modrinth.com/mod/create-docking-connectors-plus/version/DakIvSv7) requires Create, Simulated and Sable on both sides; the frozen pair has Create 6.0.10, Simulated 1.3.3 and Sable 2.0.6. The JAR excludes TFMG through 1.2.2; the frozen `1.3.3a-community` stayed installed. The publisher did not link a source repository or tracker, and neighboring Simulated reports about [rotation](https://github.com/Creators-of-Aeronautics/Simulated-Project/issues/984), [restart](https://github.com/Creators-of-Aeronautics/Simulated-Project/issues/1010) and [fluid flow](https://github.com/Creators-of-Aeronautics/Simulated-Project/issues/1209) concerned other setups; this test does not clear them. No pairing or speed NBT was injected. The same-world fixture did not test ship-to-dock transfer, docking constraints, unpairing, fluids, crafting, or rotational load.
- **96 — performance follow-up:** The exact `DockingConnectorCore.searchForPairs` can allocate a `Vector3d`, project movement context and iterate `MagnetMap.findNearby` results when an extended unpaired connector searches beyond the same-world placement check. Tier B, unmeasured: use matched extended connector counts and vary nearby partner density, then compare Spark tick time and JFR allocations separately from moving-ship load.
- **65 — tested setup:** The [exact Simulated Gauges JAR](https://modrinth.com/mod/simulated-gauges/version/LWK7hUmm) declares Deployer mandatory on both sides even though the hosted list omits it ([open #3](https://github.com/TechTastic/Simulated-Gauges/issues/3)). Both sides used the exact [Deployer 1.1.0](https://modrinth.com/mod/deployer/version/Ft787w8j) JAR, frozen Create 6.0.10 and bundled Simulated 1.3.3. No Extra Gauges was installed. The older [Deployer #13](https://github.com/Liukrast/Deployer/issues/13) protocol report involved Extra Gauges; its proposed fix was not tested here. Commands configured the gauge and link, not the output. The test covered the placed altitude mode and redstone-triggered refresh, not crafting, manual linking, moving ships, pressure, velocity, or passive refresh latency.
- **65 — rendering and refresh follow-ups:** The 923×923 texture reported in [open #5](https://github.com/TechTastic/Simulated-Gauges/issues/5) is present in the exact JAR. Both overlay boots and the unchanged control already logged `Texture create_abyss:block/volcanic_vent with size 21x32 limits mip level from 4 to 0`; these logs do not isolate the gauge texture's effect. Reports of slow gauge updates ([#6](https://github.com/TechTastic/Simulated-Gauges/issues/6), [#7](https://github.com/TechTastic/Simulated-Gauges/issues/7)) remain open. This trial did not time updates or measure performance.
- **74 — tested setup:** The [exact MIT JAR](https://modrinth.com/mod/create-aeronautics-burner-fuel/version/e0B0nsFU) requires Create and Aeronautics on both sides; frozen Create 6.0.10 and bundled Aeronautics 1.3.3 satisfied them. [Upstream #2](https://github.com/Chelovechic/Create-aero-burner-fuel/issues/2) was closed after the owner explained the bucket can be retrieved by clicking. The local probe verified that the empty bucket stays in the burner's inventory, not that hand extraction works. [#3](https://github.com/Chelovechic/Create-aero-burner-fuel/issues/3) requests liquid fuel support and [#4](https://github.com/Chelovechic/Create-aero-burner-fuel/issues/4) requests a remaining-time tooltip; both are open. This tested a placed burner, not balloon lift on an assembled body, crafting, full depletion, liquid piping or wrench drops.
- **74 — performance follow-up:** The exact `HotAirBurnerBlockEntityMixin.createburnerfuel$consumeFuel` calls `setChanged()` on each tick that burns fuel. The pinned NeoForge server's `BlockEntity.setChanged` marks the block entity's chunk dirty and calls `Level.updateNeighbourForOutputSignal` for non-air blocks. Tier B, unmeasured: compare matched counts of active burners with and without the add-on using Spark or JFR, and check save timing and comparator workload separately.
- **514 — tested setup:** The exact JAR declares GPLv3 and requires Chunky `[1.4.10,)` on both sides even though the hosted dependency list is empty. Both scratch sides used exact Chunky 1.4.23 (`LuFhm4eU`); `ops.json` stayed empty. In run 13 (`candidate-514-npkh3_ci`), teleport interception worked but the harness timed out because the successful bypass command logged `literal{TrialPilot}`, not `TrialPilot`. Run 14 matched that acknowledgement. The rejoined client showed the platform and terrain, not a border wall: the default `visualizerEnabled` was `false`. The periodic test used a stationary outside player, with both sides of the border already loaded. It did not test ordinary walking, vehicles, cold destinations, other shapes, wall rendering, or performance.
- **514 — upstream:** [#108](https://github.com/pop4959/ChunkyBorder/issues/108) was closed as expected behavior for operators and singleplayer. In [#110](https://github.com/pop4959/ChunkyBorder/issues/110), a same-pin report observed visualization without enforcement; the maintainer suggested bypass or a mod conflict, but neither was confirmed. Local non-op enforcement passed on the frozen pair. [#91](https://github.com/pop4959/ChunkyBorder/issues/91) includes a NeoForge 1.21.1 report of wrap landing at Y=-63; [#111](https://github.com/pop4959/ChunkyBorder/issues/111) was closed as a duplicate. The maintainer's [fix](https://github.com/pop4959/ChunkyBorder/commit/ff96bd5a74b1a16770ae69f33369c1b0a9dbbd51) explicitly loads the destination chunk before looking up its elevation. The pinned 1.2.18 wrap path does not make that explicit load, and the loaded-pad test does not clear the cold-destination report.
- **260 — replacement only:** The exact NeoForge JAR declares GPLv3 and no extra mod dependencies. The frozen Chunksmith 4.9.0 archive was hash-checked before removal from both sides. C2ME `0.4.0-alpha.0.124`, Tectonic `3.0.28`, and Generator Accelerator 2 stayed installed; GA2 logged a Chunky request limit of 96, versus Chunky's default 50. The rejoin screenshot shows the in-world HUD at the target but not terrain geometry, so remote terrain rendering and flight remain unverified. Neither the logged two-second completion nor the save-time `Can't keep up!` warnings establish comparative performance; the unchanged control also logged that warning at save. Test matched larger regions and player routes before preferring either pregenerator. Pause/resume remains unverified; the separate border scenario is row 514.
- **260 — upstream:** [#360](https://github.com/pop4959/Chunky/issues/360) reported false completion with Chunky 1.4.16 and Moonrise; [#379](https://github.com/pop4959/Chunky/issues/379) records release of the compatible 1.4.23 build. The frozen pair has C2ME, not Moonrise. [#378](https://github.com/pop4959/Chunky/issues/378) was closed after the maintainer verified that partial chunks outside the selection were expected under Paper. The local Anvil check likewise limits itself to the selected coordinates, not every record in the region file. [#436](https://github.com/pop4959/Chunky/issues/436) is a closed version mismatch with 1.4.27 on Minecraft 1.21.1, not the exact pin here.
- **254 — tested setup:** [Born in Chaos 1.7.6](https://modrinth.com/mod/borninchaos/version/ttcWWp3r) used frozen GeckoLib 4.9.4 on both sides and the existing client EMI/TMRV stack. No additional JEI or Better Combat dependency was needed. The exact JAR is All Rights Reserved. Commands isolated the damage callback and evaluated the mob's loot table directly; the test did not exercise player combat, a death drop, natural spawns, feeding or the publisher's breeding fix.
- **254 — client asset defects:** Each overlay client boot had four `Unable to parse animation` errors (absent in the unchanged control). The exact archive has bare `"-"` expressions in the `idle` animations of `babyskeleton`, `babyskeletondeamon` and `boneimp`, and the `attack` animation of `scarletpersecutor`. [GeckoLib #551](https://github.com/bernie-g/geckolib/issues/551) is closed as not planned: the maintainer identified invalid animation JSON on older Forge 1.20.1 pins. The local archive and logs establish the same type of defect on NeoForge 1.21.1, not a GeckoLib fix. [AzureLib #67](https://github.com/AzureDoom/AzureLib/issues/67) describes a different Forge 1.20.1 setup and does not clear these errors. Each overlay boot also logged six invalid `dimanim` indices (the source image is 16×16 but requests frames 0–6) and 30 unresolved model references, e.g. `minecraft:grudbone` from an unnamespaced parent in `models/custom/grudbone.json`. The crab rendered; visual impact on the affected assets remains untested.
- **254 — spawn and performance follow-up:** The exact archive has 45 spawn modifiers of which 41 use `neoforge:any`, matching the static finding in [Vanilla++ #5](https://github.com/Guno327/vanillaplusplus/issues/5). That pack's completed issue used its own datapack to retarget them and left live spawn coverage unverified; no such change was applied here. Tier B, unmeasured: `ThornshellCrabEntity.baseTick` calls `refreshDimensions` and a tick procedure that constructs a helper to read the `eat` scoreboard. Profile allocation and tick times with matched crab and control mob counts, then separately check spawn density on a fixed route.

- **86 — upstream and local scope:** [#1](https://github.com/Fusion-Flux/Aeronautics-Dyeable-Components/issues/1) reported missing base tire recipes on 1.0.2 and was closed as fixed. The normal tire path works on 1.0.4 with the frozen Offroad 1.3.3; other sizes and colors, wheel physics and ingredient acquisition were not tested. The frozen Aeronautics 1.3.3 archive contains the exact sparkle-particle class referenced by 1.0.4, and neither trial boot hit the older [#9](https://github.com/Fusion-Flux/Aeronautics-Dyeable-Components/issues/9) linkage error. [#6](https://github.com/Fusion-Flux/Aeronautics-Dyeable-Components/issues/6) (levitite hardness) remains open and untested; [#5](https://github.com/Fusion-Flux/Aeronautics-Dyeable-Components/issues/5) concerns Dye Depot, which is not installed on the frozen pair.

- **20 — observed:** Both overlay boots logged `Failed to apply tag physics properties. Unknown block:` seven times per selector for `copycats:copycat_step`, `framedblocks:framed_collapsible_copycat_block`, and `copycats:copycat_dence`. The paired control logged none of these. In the exact JAR, `copycat_fence.json` selects `copycats:copycat_dence` instead of the installed `copycats:copycat_fence`; the other selectors did not resolve in this pack. The tested full block still passed. Fence mass, other shapes, local single-player parity, and ship balance remain unverified.
- **20 — upstream:** The [publisher](https://modrinth.com/mod/weightworks/version/CFwGl4Gr) describes broad mass overrides and adds FramedBlocks compatibility in 1.0.1. The [publisher tracker](https://github.com/GWStudios-YT/Create-Aeronautics-Weightworks/issues) had no issues, and exact-selector searches found no matching report. The similar open [Copycats+ #437](https://github.com/copycats-plus/copycats/issues/437) concerns a different Catwalk selector and older pins, not these errors. Weightworks' archive retains Great Western Studios' all-rights-reserved notice.
- **133:** [Upstream #20](https://github.com/ZLT9/create-vibrant-vaults/issues/20) is open. It reports a player-placement crash on Create 6.0.6 with NeoForge 21.1.187, and a follow-up on 6.0.10 with NeoForge 21.1.231 and Vaults 0.3.2. The 21.1.266 command placement check does not clear the player-placement report. Survival crafting, player placement, multiblock transfer, and Tier B comparator load remain open.
- **76:** Friction, disassembly and survival crafting were not tested. The exact JAR declares All Rights Reserved while the Modrinth project lists GPL-3.0-or-later; resolve that discrepancy before publication.
- **Harness:** Run 2 (`candidate-133-mb2spdnc`) placed both blocks but lost the test client with `Flying is not enabled on this server`. The harness had omitted `allow-flight=true` from the frozen ZIP's defaults. Runs 3 and 4 restored that setting and built the probe floor before teleporting. Run 2 is not a candidate failure or a counted pass.

<a id="aeroworks-row-36-servo-output-and-restart"></a>
### Aeroworks (row 36): servo output and restart

- **Native attempt 37 passed in 3m50s** with the same [Aeroworks 1.5.0 `6kk7ruR3`](https://modrinth.com/mod/create-aeroworks/version/6kk7ruR3) pins and staged sides as attempts 35–36 below. Chunksmith and the rest of frozen 0.1.2 stayed installed. The scratch datapack `intake_servo_probe` logged 48 consecutive normal server ticks per trigger. It did not set kinetic state or alter tick rate, recipes or mod config.
- With no motor, redstone set the target to 90° without motion or shaft output. Placing the motor drove the shaft at −16 RPM for 18 sampled moving ticks before settling at 90° and 0 RPM. That angle survived the restart. Removing redstone drove the shaft at +16 RPM for 18 sampled moving ticks and settled at 0°; restoring redstone drove it at −16 RPM for 18 sampled moving ticks and settled at 90°. Both rendered dedicated phases exercised Sable UDP, saved and exited cleanly. Evidence: `run/candidate-intake/candidate-36-sh9axr1u/`.
- The failure from attempt 35 did not recur with normal-tick sampling; this does not establish why that attempt missed the repeat sweep. Only the stationary servo with a short shaft at 16 RPM was tested. Flight, controls, crafting and Tier B graph-rebuild cost remain open.

<a id="create-food-row-148-pin-update-and-milling"></a>
### Create: Food (row 148): pin update and milling

- Updated the unfrozen intake candidate from [3.1.0 `ceXg6dlq`](https://modrinth.com/mod/create-food/version/ceXg6dlq) to [3.2.0 `EiBkEYIv`](https://modrinth.com/mod/create-food/version/EiBkEYIv). The newer release notes fix non-food block transformations ([#65](https://github.com/AverageAnime/create-food-multiloader/issues/65)) and bowl/bottle placement ([#69](https://github.com/AverageAnime/create-food-multiloader/issues/69)), both confirmed by the maintainer for 3.1.0. The loader dependency ranges, config schema/default/values/registration classes, and the two tested milling recipes are byte-identical across the pins. The 3.2.0 archive adds the empty opt-in block tag `createfood:display_interaction_blocks`. Packaged recipe JSON diff: 157 added, 4 removed, 104 changed; tag JSON diff: 105 added, none removed, 4 changed. This compares packaged inputs, not every recipe condition with the frozen pack.
- **Native attempt 38 passed in 4m12s.** Exact [GPL-3.0-only JAR](https://cdn.modrinth.com/data/4HnO3el1/versions/EiBkEYIv/createfood-neoforge-1.21.1-3.2.0.jar), 12,645,700 bytes; SHA-512 `bd9696ec5c00d76567134b4bcce09052571223d68a0a86a280a8a5dfb49a88b6c1073e3ea671301b170e2a3db2cb0b2e1d50ec28a745c977f6c38ae6f17bbb24`. Installed on both sides over frozen private 0.1.2 with Chunksmith, no added dependencies or overlays. The 64 RPM millstone took one dropped beef and one dropped porkchop in separate runs and produced two of each corresponding ground meat. Both stacks survived restart; another beef raised only the beef stack to four. Both phases exercised a rendered loopback Sable UDP join, saved, and exited cleanly. This directly tests two recipes related to the older missing-duration report ([#62](https://github.com/AverageAnime/create-food-multiloader/issues/62)). Evidence: `run/candidate-intake/candidate-148-ftc4b0v_/`.
- Tier B: exact `RecipePrepareAdaptMixin#aalib$adaptRecipes` calls `RecipeAdapter#adapt`, which scans the recipe map and deep-copies eligible entries when adaptation rules apply. Both boots reported zero adapted recipes; compare preparation time and allocations against frozen 0.1.2 with matched datapacks. Missing `createfood.refmap.json` warnings did not prevent the tested recipe path. Non-food block placement, container interactions, other production chains, progression, and performance remain untested. Revisit placement and shared recipes in a food integration checkpoint.

<a id="aero-cables-row-63-stationary-link-and-disconnect"></a>
### Aero Cables (row 63): stationary link and disconnect

- **Native attempt 42 passed in 4m05s** with the same [Aero Cables 0.4.0 `Wn81ihHo`](https://modrinth.com/mod/create-aero-cables/version/Wn81ihHo) pin and both staged sides as attempts 39–41 below. Frozen 0.1.2 and Chunksmith were unchanged. No config or recipe overlay. The probe verified X11 focus and waited for the server to acknowledge each first endpoint. All four physical clicks worked without retries: the rope coupling selected `[-2, 203, 0]`, the spool selected `[-2, 203, 1]` via `integrateddynamics:selected_connector`, and each item was consumed on the second click.
- The FE connectors at `(-2, 203, 1)` and `(2, 203, 1)` pointed to each other and each held a relative rope anchor of `(0, 0, -1)`. Both links survived a clean save and dedicated restart. Breaking the anchor at `(2, 203, 0)` reverted both ends to plain connectors. Both rendered phases exercised Sable UDP, saved and exited cleanly. Evidence: `run/candidate-intake/candidate-63-6l3tdn5v/`.
- This verifies stationary link creation, persistence and removal, not FE energy transfer, moving sublevels, optional AE2/Refined Storage integrations, or the Tier B render-cost question. The earlier missed input did not recur; its cause remains unconfirmed.

<a id="create-odometer-row-56-ship-mileage-and-restart"></a>
### Create Odometer (row 56): ship mileage and restart

- **Native attempt 43 passed in 4m03s.** [Create Odometer 1.2.0, CF 9140856](https://www.curseforge.com/minecraft/mc-mods/create-odometer/files/9140856), [121,952-byte JAR](https://edge.forgecdn.net/files/9140/856/create-odometer-neoforge-1.21.1-1.2.0.jar), SHA-512 `5df36464abd0da54c9d0ad87354a50cd6bda50f8b539348ad024f24b082789237a4d68ec996d8a2df6aa38e7a79ba8e51af628143c3a718afc23b04a9220f863`. Both sides used the same JAR over unchanged private 0.1.2 with Chunksmith, Create 6.0.10, Aeronautics and bundled Simulated, Sable 2.0.6, and optional CC:Tweaked 1.122.0; no new dependency or overlay. The JAR declares MIT, while the publisher page lists All Rights Reserved. Resolve that discrepancy before redistribution.
- The parked Sable body showed zero mileage. A gravity-driven drop of 10.003 blocks increased overall mileage to 10.702 m and vertical mileage to 10.701 m. Resetting Trip A left the lifetime and Trip B counters unchanged. The same ship UUID and all counters survived a clean save and dedicated restart. A second 9-block drop increased overall lifetime, Trip A and Trip B to 20.289, 9.587 and 20.289 m, respectively. Both phases exercised rendered loopback Sable UDP, saved and exited cleanly. Evidence: `run/candidate-intake/candidate-56-xketc6w1/`, including `odometer-samples.json`.
- Tier B: `MileageTracker#beforeStep` iterates active sublevels per physics step and allocates an `IdentityHashMap`, `Sample` and JOML vectors; `#afterStep` visits those samples. Profile matched physics workloads at increasing moving and parked sublevel counts. Horizontal travel, the gauge GUI, CC:Tweaked integration and performance remain untested.

<a id="create-propeller-row-103-stationary-airflow-and-restart"></a>
### Create Propeller (row 103): stationary airflow and restart

- **Native attempt 44 passed in 4m02s.** [Create Propeller 0.4.0, CF 9312964](https://www.curseforge.com/minecraft/mc-mods/create-propeller/files/9312964), [620,382-byte MIT JAR](https://edge.forgecdn.net/files/9312/964/createpropellers-0.4.0.jar), SHA-512 `c4960c5101cd80681f7e8095309a2f7e58075dbe9f61a57a71d37dc44ac676348e03faaf897210a889ee0a66805de3a3243916112de44c1b95f6426430408a8c`. The [project catalog](https://api.cfwidget.com/1729364) lists two NeoForge 1.21.1 builds, both beta; 0.4.0 is the newer pin. The publisher issue page returned HTTP 403 from this machine; no matching Modrinth project was found. The exact JAR was staged on both sides with frozen NeoForge 21.1.266, Create 6.0.10, Sable 2.0.6, Aeronautics and bundled Simulated 1.3.3, with Chunksmith unchanged. No added dependencies or overlays. The startup log confirms optional Drive-By-Wire channels were off.
- The stationary copper propeller drove the east item entity along its axis at 256 RPM, with no movement on the west side. East displacement was 24.65 blocks before restart and 22.90 blocks after restart in separate two-second observations. Both items stayed still when unpowered, before the first run and after motor removal in the reloaded world. The probe seeded tagged, gravity-free cobblestone items at rest; it did not change their velocity after spawning. The wall-clock observations establish movement and direction, not precise airflow speed. Both dedicated phases exercised rendered loopback Sable UDP, saved and exited cleanly. Evidence: `run/candidate-intake/candidate-103-o4nucl_f/`, including `propeller-airflow.json`.
- Tier B: `CPPropellerBlockEntity#sable$physicsTick` allocates a new `Vec3` on each active physics callback before applying thrust. The exact JAR also calls frozen Aeronautics' `PropellerActorBehaviour#pushEntities`, which queries an AABB and processes matching entities. Profile matched propeller counts and nearby entity densities against frozen small propellers. Moving-body thrust, other propellers, first acquisition, Drive-By-Wire and performance remain untested.

<a id="sable-trees-row-104-sapling-felling-and-restart"></a>
### Sable Trees (row 104): sapling felling and restart

- **Native attempt 46 passed in 4m19s** using the same unmodified [Sable Trees 1.3.0, CF 10027901](https://www.curseforge.com/minecraft/mc-mods/sable-trees-aeronautics-falling-trees/files/10027901) on both sides, with Chunksmith and no overlay. Explicit yaw/pitch corrected the fixture. The server confirmed consumption of three bonemeal on the first sapling and two on the second, then reported both as recorded saplings eligible to fell. Physical axe input cleared the base and immediately overlying log of the first tree; cutting the base of an artificial trunk left its upper log in place.
- After clean dedicated restart, the artificial upper log remained, the first sapling’s upper log stayed absent, and the uncut second sapling retained its inspection result (10 wood and 170 foliage above the cut). A fresh axe cut cleared its base and overlying log. Both phases included a rendered loopback Sable UDP join, a verified save and a clean exit. Evidence: `run/candidate-intake/candidate-104-2xysn0dj/`, including phase assertions and target screenshots. This tests sapling provenance and felling behavior, not full fall trajectory, shatter/drop counts, naturally generated trees, Create saw integration, or performance. The exact JAR pin and Tier B profiling follow-up are recorded below.

<a id="climbable-ropes-row-85-ascent-and-dismount"></a>
### Climbable Ropes (row 85): ascent and dismount

- **Native attempt 50 passed in 8m18s** with unchanged [Climbable Ropes 2.2.3 `MQNJGin9`](https://modrinth.com/mod/create-aeronautics-climbable-rope/version/MQNJGin9) on both sides. Both arms used the default right-click binding and the same two-anchor geometry. Real clicks selected the lower anchor and completed the rope on both the frozen pair and candidate pair. The server confirmed matching attachment IDs at the two endpoints within each world and those IDs persisted across dedicated restart.
- On frozen 0.1.2, Use + Forward left the player at Y=202.0 before and after restart. With the candidate, Forward alone also left Y=202.0, but empty-hand Use + Forward raised the player to Y=206.32 before restart and Y=206.50 after it. Left Shift dismounted the player, who settled at Y=203.375 in both candidate phases. All four phases had rendered Sable UDP joins, verified saves, and clean exits; Chunksmith was retained. Evidence: `run/candidate-intake/candidate-85-_923mq55/` and paired `run/candidate-intake/control-85-zja15fpr/`, including `rope-motion.json` in each. This verifies a stationary single-strand climb and dismount, not moving sublevels, rope networks, or performance. The successful retry does not establish the cause of each earlier missed input.

<a id="modular-propellers-row-105-blade-installation-and-restart"></a>
### Modular Propellers (row 105): blade installation and restart

- **Native attempt 52 passed in 4m09s** on the same [0.3.2.beta pin, CF 10041922](https://www.curseforge.com/minecraft/mc-mods/create-modular-propellers/files/10041922) on both sides, with no overlay and Chunksmith retained. Actual survival use reduced the wooden blade stack 4→3→2 while the server confirmed the matching hub count 0→1→2. Two earlier use pulses left both counts unchanged; the trial does not establish why attempt 51 observed a two-item change.
- Copper use left all four copper blades in hand and both wooden blades installed; `copper-on-wooden-hub-2.png` shows the candidate's explicit mixed-material rejection. After dedicated restart the server still saw two wooden blades; another physical use reduced a fresh stack 4→3 and brought the hub to three. Both phases completed a rendered Sable UDP join, a verified save, and a clean exit. Evidence: `run/candidate-intake/candidate-105-1sv7zvpt/`, including `native-attempt.log` and screenshots. Thrust, flight progression, GUI customization, and performance were not tested.

<a id="autonavigation-row-94-peripheral-and-lamp-reversal"></a>
### Autonavigation (row 94): peripheral and lamp reversal

- **Native attempt 54 passed in 3m43s** using the unchanged [Create: Autonavigation 0.2.1 `oEMey2JJ`](https://modrinth.com/mod/create-autonavigation/version/oEMey2JJ) on both sides, with frozen CC:Tweaked 1.122.0 and Chunksmith. The scratch computer called the candidate's peripheral API to set target `(32, 203, 0)`. It read signed east/west outputs `−14/+15`; the west lamp was off and the east lamp was on. The server independently confirmed `TargetX: 32` and both lamp states.
- A clean dedicated restart preserved the target, signed values, and lamp states. A fresh redstone trigger asked the computer to set `(-32, 203, 0)`; outputs swapped to `+15/−14`, the west lamp lit, and the east lamp turned off. Both phases completed rendered Sable UDP joins, verified saves, and clean exits. Evidence: `run/candidate-intake/candidate-94-0arcrky0/`, including the three `navigation-*.txt` samples, screenshots, and `native-attempt.log`. This tests a stationary table and its Lua peripheral, not piloting, moving sublevels, Radar, or performance. The prior parser failure remains documented below.

<a id="mecanum-wheels-row-119-mirroring-and-mount-recovery"></a>
### Mecanum Wheels (row 119): mirroring and mount recovery

- **Native attempt 55 passed in 3m42s** with [Mecanum Wheels 1.0.1, CF 9098957](https://www.curseforge.com/minecraft/mc-mods/aeronautics-mecanumwheels/files/9098957) on both sides, SHA-512 `9135c080c4735db2269d464f8067b2909343f4d03f7c0c8dcc90ffd7f3eb560198d75e28fbe16478d098d1f8c42f50abe0d3926793636f3aca56516ac64723ad`, 3,195,468 bytes, MIT per JAR. This is the newest stable NeoForge 1.21.1 release; CF 9373137 is a newer beta. No matching Modrinth project or public source was found, and the CurseForge issue route returned 403. Frozen NeoForge 21.1.266 and Aeronautics 1.3.3 satisfy the JAR; its Offroad module is already frozen. Chunksmith was retained; no added dependency or overlay.
- A powered crafter made one clockwise wheel from four Create shafts and an Offroad tire; a second powered crafter mirrored that actual output. The probe placed the mirrored result into a frozen Offroad wheel mount as a fixture. The mount held one mirrored wheel after a clean dedicated restart and dropped one on destruction. Both phases completed a rendered Sable UDP join, verified save, and clean exit. Evidence: `run/candidate-intake/candidate-119-2og5_t0a/`, including `native-attempt.log`. This verifies recipe execution and the wheel stack's persistence and recovery, not player insertion, omni-directional drive, or performance. Tier B: `WheelMountBlockEntityMixin#MecanumWheels$addForces` allocates vectors on grounded Mecanum physics updates; compare matched driven rigs as wheel count grows.

<a id="aeronautical-explorations-row-106-natural-lost-cargo"></a>
### Aeronautical Explorations (row 106): natural Lost Cargo

- **Native attempt 56 passed in 4m29s.** [Aeronautical Explorations 1.0.3, CF 8251276](https://www.curseforge.com/minecraft/mc-mods/aeronautical-explorations/files/8251276), 53,421 bytes, SHA-512 `130e4337c72216a78be9808fcf9e0aba05cf640cc10560475fa13b19edf49ff83c3ab2127f9790ca665720c2503a976b07866dbaf1d5d44385c7369839906156`, server only, unchanged frozen client and no overlay. Publisher release 1.0.3 advertises server side; the loader reports internal version 1.0.0. Frozen NeoForge 21.1.266 meets the JAR minimum 21.1.190; templates refer to existing Create, Aeronautics, Simulated, and Offroad content. No new dependency. Latest of four official matching releases, no linked source or matching Modrinth project found; CurseForge issues page returned 403. Publisher ARR, manifest license `Not specified`; no release clearance.
- With frozen Chunksmith, Tectonic and Sparse Structures, the server naturally generated a Lost Cargo start in full Anvil chunk `(36, 57)`, origin `(576, 213, 912)`, rotation `COUNTERCLOCKWISE_90`. The rendered client visited the site; live checks found the rotated item vault, iron handle, white nameplate and sticker. After a clean restart the same saved start and markers matched byte for byte in the derived evidence. Both phases completed rendered loopback Sable UDP joins, verified saves and clean exits. Evidence: `run/candidate-intake/candidate-106-pls4qp0t/`, including both `*-structure.json` files and `native-attempt.log`.
- The pin adds five worldgen sets and six templates. Static inspection found empty vault inventories in the Lost Cargo template, but other templates contain preplaced parts, including a physics assembler and propeller bearing. First acquisition and dismantling of those sites, terrain fit across seeds, viable flight routes and paired generation cost remain untested. Tier C on generation performance: no demonstrated regression.

<a id="cooking-for-blockheads-row-145-oven-cooking-and-restart"></a>
### Cooking for Blockheads (row 145): oven cooking and restart

- **Native attempt 58 passed in 4m19s** with unchanged [Cooking for Blockheads 21.1.26 `kwme0Brg`](https://modrinth.com/mod/cooking-for-blockheads/version/kwme0Brg) on both sides, frozen Balm 21.0.67 and Chunksmith. No mod or config overlay was used. The fixture used redstone blocks to lock the lower hoppers. Top hoppers loaded two raw beef and two porkchops into separate ovens. The server verified cold inventories, zero burn time and empty output chests. Side-fed coal cooked both beef; the oven held exactly two cooked beef before unlocking released them into the lower chest.
- After a clean dedicated restart, both cooked beef remained in the chest and both raw porkchops remained in the unfueled oven. A fresh side-fed coal input cooked the porkchops; unlocking released exactly two cooked porkchops into the second chest. Both phases completed rendered loopback Sable UDP joins, verified saves and clean exits. Evidence: `run/candidate-intake/candidate-145-dcmqr7na/`, including `native-attempt.log`. This verifies staged hopper automation, not safe extraction with the hopper always open, the cause of attempt 57's raw transfer, kitchen integration, or performance.

<a id="farmers-delight-extended-row-150-powered-milling-and-restart"></a>
### Farmer's Delight Extended (row 150): powered milling and restart

- **Native attempt 61 passed in 3m49s** with unchanged [Farmer's Delight: Extended 1.21.1-0.2.2 `3zUEyjxn`](https://modrinth.com/mod/farmers-delight-extended/version/3zUEyjxn) on both sides, 142,253 bytes, SHA-512 `6cfe7093c1e1ee9ee798087658e5f43005dff7e3c8fd91f86f56ba2010c309ee923ff6cd1842737a6f882ef97881ef8260f396f36cf3b222d2e67bee5d84803c`, MIT. Frozen Create 6.0.10 (range `[6.0.6,7.0.0)`), Farmer's Delight 1.3.4 (range `1.21-1.2.8`) and NeoForge 21.1.266 (minimum 21.1.173) satisfy the manifest, so no extra dependency or overlay was staged. The JAR declares no mixins; only a cosmetic starter `Config` and item/property classes plus recipes are present. Modrinth exposes no issue tracker and the repository is GitHub-only; its six issues and one PR cover tooltips, a legacy crash fix, and the Sturdy Track advancement, none matching this workload.
  - A 64 RPM Create millstone received a real Farmer's Delight rice item and produced 2 `farmersdelight_extended:rice_flour`. A vanilla potato produced 3 `farmersdelight_extended:shredded_potatoes`: the recipe's two guaranteed units plus its 25% bonus roll. Both dropped inputs were consumed, so the millstone did not return them.
  - After a clean dedicated restart the saved 2 flour and 3 shredded potatoes were intact. A second rice batch raised flour from 2 to 4 and left the potato output at 3, so the earlier batch was not re-rolled. Both phases completed rendered loopback Sable UDP joins, verified saves, and clean exits; Chunksmith was retained. Evidence: `run/candidate-intake/candidate-150-palud3n1/`, including `milling-batches.json`, `native-attempt.log`, screenshots and `pin.json`.
  - This verifies two milling recipes, their exact guaranteed-plus-chance yields, and restart persistence. It does not cover cooking-pot, cutting, filling or mixing recipes, first-acquisition progression cost, or performance. Tier C note: the release ships only data recipes and item classes, so no hot-path finding applies; no benchmark TODO is needed for this candidate.

<a id="create-fantasizing-again-row-153-paired-crates-and-restart"></a>
### Create: Fantasizing Again (row 153): paired crates and restart

- Pin upgraded from 1.2.1 `K7O1CgV2` to [1.2.1-hotfix-1.21.1 `lJEqLIYS`](https://modrinth.com/mod/create-fantasizing-again/version/lJEqLIYS), the newest stable NeoForge 1.21.1 release. The hotfix resolves the Create: More Girder conflict and a Sturdy Track advancement mis-trigger; the three added classes are `SturdyGirderPavement`, `PlacementInfoAccessor` and `TrackPlacementMixin`, eight classes changed and none were removed. Loader ranges (NeoForge `[21.1.0,)`, MC `[1.21.1,1.22)`, Create `[6.0,)`) and every crate class are identical between the two pins, so the earlier combined-overlay `cfa$acceptSturdyGirder` redirect failure is neither reproduced nor cleared by this evidence.
- **Native attempt 74 passed in 4m57s** with the exact [691,248-byte MIT JAR](https://cdn.modrinth.com/data/UvrmqS41/versions/lJEqLIYS/create_fantasizing-1.21.1-1.2.1-hotfix.jar), SHA-512 `f6bc7570c9995048477fdc7e014fbb63d61666a6e04f9c8780fa26f443def263c73507209a132fb80a1cf98cdb410954c1e14e6f728e2d4e8122df6ef174f4b5`, staged on both sides over frozen private 0.1.2 with Chunksmith. No added dependency, config change or overlay.
  - Real crafting only: a powered crafter built a vanilla chest from an eight-plank ring, then the actual `create_fantasizing:andesite_crate` recipe (`APA/PCP/APA` with `create:andesite_alloy`, `#minecraft:planks`, `#c:chests`) produced four crates. A vanilla stone placement on identical geometry was required first, so the use input is proven live before any crate claim.
  - Two ordinary player placements produced one single crate, then a `main` at `(0, 202, 2)` facing `east` and a `second` at `(1, 202, 2)` facing `west`, i.e. the mod's own pairing rule, with the held stack going 4→3→2. A hopper above the second half filled the shared main inventory to exactly six redstone while the second half kept no private copy, confirming the combined handler.
  - After a clean dedicated restart the same pair, facings and six saved redstone were unchanged. Both phases completed rendered loopback Sable UDP joins, verified saves and clean exits. Evidence: `run/candidate-intake/candidate-153-9qm5iap4/`, including `crate-pair.json`, `pin.json`, target frames and both Java logs.
  - Twelve earlier attempts on this row were fixture defects, not candidate failures: a full 3x3 plank grid cannot craft a chest, `data modify … Items[0]` carried `Slot: 0b` and overwrote crafter slot 0, `tp … facing` left the rendered camera at the horizon so every use click hit sky, `SelectedItem.count` replies are entity data, `crate_type`/`facing` are blockstate properties that `data get block` cannot report, and an emptied hopper keeps `Items: []`. Their evidence stays in `run/candidate-intake/candidate-153-*/`.
  - Not covered: single-crate `AllowedAmount` capacity limits, brass/iron/sturdy crate tiers, piped insertion versus the combined handler, crates on moving Sable contraptions, other machinery in the JAR (engines, barrels, casings), and performance. No hot-path finding: the crate classes are ordinary `AbstractContainerBlockEntity` subclasses whose only extra work is the pairing update.

<a id="current-trial-failures"></a>
### Current trial failures

- **Row 124, native attempt 59 failed in 2m05s:** [Create: Parallel Tracks 1.0 `AKVCHOkH`](https://modrinth.com/mod/create-parallel-tracks/version/AKVCHOkH), 42,778 bytes, SHA-512 `27b5f95dff071c2dfa06b1ce7edb80e76f5877727a7f856cc0365ce67281d7e7887800be6437b2f4801d420fb8d2480b3f667d42b49c9a5ad64558d5fe09027c`, both sides. This is the verified NeoForge 1.21.1 release; frozen Create 6.0.10 meets `[6.0.10,6.1)`. The publisher lists ARR and no source or issue tracker. The scratch client opted into the feature with two tracks, right-side placement and three-block spacing; the package defaults to client opt-out and two-block spacing. Chunksmith stayed installed.
  - The server reached `Done (9.399s)`, the rendered client joined over Sable UDP, and the first click selected `(0,202,-5)`. The second endpoint screenshot showed both previews. After the second click, repeated live checks found no straight center block. The post-failure screenshot and retained Anvil chunk show all eleven straight tracks at X=−3, only the two seeded endpoints at X=0, and no tracks at X=+3. The offset lane worked in this fixture, but the main connection did not. There was no qualifying save or reload. Evidence: `run/candidate-intake/candidate-124-ib4d6ls7/`, including `native-attempt.log` and `failure-track-blocks.json`.
  - **Native attempt 60 failed in 4m09s** on the same pin, with matched endpoint geometry and the feature off and on in separate sections of the same dedicated world. Opt-out placed all 11 straight blocks at X=16 and no offsets. The held count went from 64 to 55 and the selection cleared; the server saved and stopped cleanly before changing the client setting. With opt-in, the original selection was `(0,202,-5)` and the post-click selection was `(0,202,5)` with 54 tracks left. The middle block existed at X=−3 but not at X=0 or X=+3, reproducing the missing main connection. Both sessions had rendered Sable UDP joins. The opt-in session had no qualifying save or reload, so no credit. Evidence: `run/candidate-intake/candidate-124-_t5r07_k/`, including `native-attempt.log`, `opt-out-phase.json`, Java logs, and click screenshots.
  - Keep `ADD / trial failed`. Next, trace ordinary Create endpoint selection and placement relative to the add-on's offset action, then look for a supported fix or a corrected pin. Do not count a manual repair of the missing main lane as a single-action pass. Tier B: `ParallelTrackPreview#onClientTick` calls Create's `TrackPlacement.tryConnect` and renders per-track previews; profile matched straight and curved preview scenes with increasing track counts on a weak client before claiming a performance impact.

- **Row 145, native attempt 57 failed in 2m20s:** [Cooking for Blockheads 21.1.26 `kwme0Brg`](https://modrinth.com/mod/cooking-for-blockheads/version/kwme0Brg), 1,270,630 bytes, SHA-512 `3ed1c9dc3da0a00b2cbed671f8935f18fe8ecee53fa0d7f1e47665ca65d991d4f6dda1a6bffed375d2d7ebdc7f0982e3f6bac5d56c243a62428964086ffc6548`, both sides, frozen Balm 21.0.67 (minimum 21.0.39), no overlay. Publisher ARR terms apply. Compared with the previous intake pin 21.1.25 `ZjiYlt4A`, recipe/tag data and config classes matched; the release notes describe fluid-unit, Milk Jar and Sink fixes. Upstream [#795](https://github.com/TwelveIterations/CookingForBlockheads/issues/795) and [#767](https://github.com/TwelveIterations/CookingForBlockheads/issues/767) concern Farmer's Delight cooking-pot integration, not this standalone oven; [#744](https://github.com/TwelveIterations/CookingForBlockheads/issues/744) describes an older Fabric conflict with Eternal Starlight, absent here.
  - The server reached `Done (9.873s)` and the rendered client joined via Sable UDP. With `disallowOvenAutomation = false`, two beef were fed into the top hopper before adding fuel. The probe timed out expecting the beef in the oven. The retained Anvil chunk shows both hoppers empty, oven `ItemHandler.Items=[]` and `BurnTime=0`, and exactly two **raw** beef in the lower chest. That establishes raw transfer in this layout, not the capability path that allowed it. No cooking, verified save phase or reload was completed. Evidence: `run/candidate-intake/candidate-145-pqso6en_/native-attempt.log` and `failure-oven-inventories.json`.
  - Keep `ADD / trial failed`. Next, lock the lower hopper while loading raw input, capture both oven and output inventories, then compare unlocking before and after cooking. Confirm cooking and persistence independently even if the bottom-hopper issue remains. Tier B: the exact `OvenBlockEntity#serverTick` completion path queries `RecipeManager#getRecipeFor` and assembles the output; profile matched oven/furnace populations at equal recipe loads before claiming a regression.

- **Row 94, native attempt 53 failed in 2m00s:** [Create: Autonavigation 0.2.1 `oEMey2JJ`](https://modrinth.com/mod/create-autonavigation/version/oEMey2JJ), MIT, 136,734 bytes, SHA-512 `93f4abdcdee42f3282c6646c4e54194429d50d9216138bde5068d680cc70392dd337ea8773367bb2a985ec42a5f35db1f8eb7d7a925cca3ff46d4911099a6ad4`. Both sides, no candidate overlay, frozen NeoForge 21.1.266, Create 6.0.10, Aeronautics 1.3.3 and optional CC:Tweaked 1.122.0. Optional Create: Radars absent. The exact published JAR declares internal version `0.1.0`; preserve the publisher ID and hash. Modrinth lists no linked source or tracker.
  - Dedicated startup and rendered Sable UDP join succeeded. The adjacent in-world computer wrote `32 203 0 -14 15` after setting the target through the peripheral (X/Y/Z, east, west). The probe's unsigned parser ignored that valid file, then raised `RuntimeError: Navigation computer did not report placement`. The exact `NavigationWorkbenchBlockEntity#getRedstoneStrength` computes signed directional values; the negative report does not demonstrate how vanilla consumers handle them. No lamp assertion, verified save, or reload ran. Evidence: `run/candidate-intake/candidate-94-43p48lqw/`, including `native-attempt.log` and `server/world/computercraft/computer/94/placement.txt`. Keep `ADD / trial failed`. Next parse signed outputs, independently verify both lamps, then require exact output persistence and reversal. Tier B: `NavigationWorkbenchBlockEntity#tickServer` refreshes radar state and evaluates all six directions per tick; active targets can resolve positions through Sable reflection. Compare matched idle/targeted tables across increasing static and moving counts; no profiler result yet.

- **Row 105, native attempt 51 failed in 1m59s:** [Create: Modular Propellers 0.3.2.beta, CF 10041922](https://www.curseforge.com/minecraft/mc-mods/create-modular-propellers/files/10041922), 1,565,033 bytes, SHA-512 `5c637d1623dd7b6e1a303db2b8424ce84a5540b5bebc1c36ac2a12101b20839a218377bfc153477e74da0a46f211f26516360bba670e70fd99174007b0f928e5`, both sides, no overlay. Frozen NeoForge 21.1.266, Aeronautics 1.3.3, Create 6.0.10 and Copycats 3.0.11 satisfy the JAR; optional client `prop_blur` was not added. All matching CurseForge files are beta; no matching Modrinth project or linked source was found, and the CurseForge issues page returned 403. Publisher says ARR; JAR declares private modpack customization and retains Aeronautics asset/code notices. Redistribution is not cleared.
  - Versus the previous intake pin 0.3.1.beta (CF 9719223), dependencies, recipes and tags were byte-identical; the latest beta adds `PropellerForceConfig` (thrust multiplier 1.0, airflow multiplier 2.0 and per-material multipliers 1.0) and `ModularClientConfig`. Compared with frozen Aeronautics, the addon replaces the hub recipe's Create propeller with andesite alloy, disables the complete wooden style conversion, and requires separate blades. First usable thrust, recipe cost, and flight progression still need a direct comparison.
  - The fresh server reached `Done (9.539s)`, the rendered client joined via Sable UDP, and the server verified an empty hub. The held stack remained at four through two use pulses, then dropped to two after the third. The probe stopped at `RuntimeError: One blade click used 2 blades` before sampling the new hub state. Exact `ModularPropellers#interact` calls `ItemStack.shrink(1)` per successful noncreative insertion, but held-input repeat or delayed acknowledgement was not distinguished from a mod issue. No material rejection, verified save, or reload ran. Keep `ADD / trial failed`; next capture hub and hand counts after each discrete input and require 1:1 conservation, then verify rejection and persistence. Tier B: `PropellerEntityMixin#updateBlades` runs at the head of the block-entity tick and clears/rebuilds the propeller layers when its cached state changes; profile matched idle and reconfigured hub populations before concluding impact. Evidence: `run/candidate-intake/candidate-105-0k5jsyjv/`, including `native-attempt.log`.

- **Native attempt 21 — row 120, Create Deco `qrcMVoBD`:** The dedicated server reached `Done (14.292s)`, but the client exited before joining with `glfwInit failed.` and `Error: Can't open display: :0`. Xvfb logged `Cannot write display number to fd 6`; the failure screenshot also could not connect to X. No in-world probe ran. This is a display failure, not evidence of a Create Deco compatibility gate. A new lane passed three 980×640 X11 captures. Native attempt 22 then passed the exact pin without changes, including rendered joins and the coin-stack probe; see the current index below. Evidence: `run/candidate-intake/candidate-120-dt6gs0u_/` (`pin.json`, `native-attempt.log`, `placement-display.log`, and both Java logs).

- **Native attempt 33 — row 147, [Central Kitchen 2.6.2b `qZxkZR8W`](https://modrinth.com/mod/create-central-kitchen/version/qZxkZR8W):** In 2m07s, the fresh dedicated world started and the rendered client joined over Sable UDP. The saw reached 32 RPM with `convertCuttingBoardRecipesToSawingRecipes = true`, but the output hopper collected one original `minecraft:beef`, not two `farmersdelight:minced_beef`. The saw inventory was empty at the end; no in-flight inventory or recipe-selection sample was taken. Cabbage and reload did not run; no isolated credit or hard gate. Both sides used the 511,818-byte LGPL-3.0-or-later JAR (`d4d0a383b5288a7272392ae475d67bc947cd019bc627612bd01992f5ecd702bda078fe75302b83c9619eb26a754195e9ef5f2212cb200eef802bb7d49c255358`) with frozen Create 6.0.10, Dragons Plus 1.11.9 and Farmer’s Delight 1.3.4. No config or recipe edits. [Upstream #195](https://github.com/DragonsPlusMinecraft/CreateCentralKitchen/issues/195) describes older saw pass-through attributed to missing duration; this pin sets 50 ticks, so the cause is unconfirmed. Next, observe the live input and recipe match alongside native saw and cutting-board controls. Tier B: `SawBlockEntityMixin#addCuttingBoardRecipe` runs a Farmer’s Delight recipe lookup and stream filtering per saw recipe search; converted recipes are cached. Profile matched saw counts and recipe sets at equal throughput before drawing a severity conclusion. Logs, screenshot, config and pin: `run/candidate-intake/candidate-147-sje3k1bo/`.

- **Native attempt 34 — row 147, same pin and no overlays:** Failed in 2m05s. Dedicated startup and rendered Sable UDP join passed. Both Farmer’s Delight recipe IDs resolved and the iron knife matched `#c:tools/knife`; actual knife-on-board crafting was not exercised. At 32 RPM, the native saw turned one andesite alloy into four `create:andesite_bars`, a valid frozen Create stonecutting recipe. The probe incorrectly required six shafts from the same input, so the native control was functional even though that assertion failed. Both food inputs entered the saw and were recovered unchanged, one raw beef and one cabbage, with no mince or leaves. Both samples showed `RecipeTime: 20.0f, AppliedRecipe: 1b`; frozen `SawBlockEntity#tick` sets that duration after the application attempt, so the samples do not distinguish absent recipe selection from failed application. The world was flushed for evidence; no qualifying clean exit or reload and no credit. Next: use a stock input with one known output (bamboo planks → bamboo mosaic), sample while `AppliedRecipe: 0b`, then directly compare knife-on-board and inspect the live conversion hook before attempting a fix. Remains `ADD / trial failed`; no hard gate. Evidence: `run/candidate-intake/candidate-147-9pvd88lx/` (`placement-native.log`, Java logs, failed-screen capture, saved world, and exact pin).

- **Native attempt 35 — row 36, [Aeroworks 1.5.0 `6kk7ruR3`](https://modrinth.com/mod/create-aeroworks/version/6kk7ruR3):** Failed in 3m49s. Both sides used the unmodified 790,152-byte JAR (SHA-512 `d79435aaf9c8d8697d1cb5a95b2189ab00ac1387dcbcdc0fbd701a25a22678eba2107e55b8da47bf0089282280ee2b3ff36418d9d7bda744b210d5fa5f4ca697`) with frozen NeoForge 21.1.266, Create 6.0.10, Sable 2.0.6 and bundled Simulated 1.3.3. No added dependency or config/datapack override. Installed code is MIT and assets are all rights reserved per the embedded notice. With no motor, redstone changed the servo target to 90° but the servo and shaft stayed at zero. With the motor, the shaft reached −16 RPM during the 0°→90° sweep, then stopped. The 90° state survived a clean save and dedicated restart. Removing the signal produced the reverse sweep at +16 RPM and stopped at 0°. On restoring the signal, the servo reported `Moving: 1b` but all subsequent shaft samples were 0 RPM; the final servo angle was not sampled. Both phases joined over rendered loopback with Sable UDP; the reload phase did not complete its assertions and save. No credit or hard gate. Next: capture servo angle, motor state, and shaft rotation on the same ticks across repeated toggles to distinguish a missed transient from a kinetic propagation problem. No matching issue surfaced in the official version notes; Modrinth lists no public source or issue tracker. Tier B: `AbstractServoBlockEntity#refreshKineticGraph` calls Create's `RotationPropagator.handleRemoved` and schedules a re-add when the modifier changes; compare matched servo/stock sequenced-gearshift workloads over network size and sweep frequency. In-flight motion, console controls, crafting and performance remain untested. Evidence: `run/candidate-intake/candidate-36-yect38bb/`.

- **Native attempt 36 — row 36, Aeroworks 1.5.0 `6kk7ruR3`:** Failed in 2m06s with the exact same pin and no config or recipe override. Fresh dedicated boot and rendered Sable UDP join succeeded. With the simulation frozen and stepped in ten three-tick bursts, game time advanced from 1216 to 1246 and the servo read 16 RPM input, but it stayed at 0° with `Moving: 0b`, a 90° target and 0 RPM shaft output. The first sweep had worked in the unpaused attempt 35, so this probe did not establish whether the reload failure reproduces under normal ticking. No completed save/reload, credit or hard gate. Next: capture angle, motor and shaft in the same server tick without freezing, e.g. with a read-only tick function in the scratch datapack, and repeat both directions after reload. Evidence: `run/candidate-intake/candidate-36-ths5k18x/native-attempt.log` and adjacent pin manifest, phase logs, and screenshot.

- **Native attempt 39 — row 63, [Aero Cables 0.4.0 `Wn81ihHo`](https://modrinth.com/mod/create-aero-cables/version/Wn81ihHo):** Failed in 2m29s. Both sides used the unmodified [203,873-byte MIT JAR](https://cdn.modrinth.com/data/AHTfty0S/versions/Wn81ihHo/aerocables-0.4.0.jar), SHA-512 `3c4fc5ef77ca99c34b97a9249b4e5def572d9d9314c75b9a4105950486900582c2f2e1919f829e13de6231b5a8f2d885f6425de61aa93c892c9212addb2c2310`. This is the latest official NeoForge 1.21.1 build found; all four matching files are betas. Frozen Create, Aeronautics/Simulated and optional CC:Tweaked supplied dependencies; no new dependency or overlay. Dedicated `Done (9.181s)` and Sable UDP authentication succeeded. The first use-item click was sent while the client still showed “Loading terrain…”, and the held rope coupling never recorded its first endpoint. A later screenshot confirms the crosshair on the rope connector after loading. No rope or cable link, verified save, reload, or credit; this attempt does not establish a candidate incompatibility. Next: gate clicks on the rendered in-world HUD/target, then require the same held-item, reciprocal-link, restart, and disconnect witnesses. The exact JAR also logs missing `aerocables:ae_cable` and `aerocables:rs_cable` output items for optional integrations absent from the baseline; AE2/Refined Storage and FE transfer were not exercised. Upstream [#1](https://github.com/tom5454/AeroCables/issues/1) concerns an older Sable tag; [#3](https://github.com/tom5454/AeroCables/issues/3) concerns use on a sublevel in 0.2.0, not this stationary probe. Tier B: `CableRenderer#renderSplineToConnector` calls `#generateSpline`, which allocates a list and spline points; compare weak-client frame time and allocations at matched link counts and lengths. Evidence: `run/candidate-intake/candidate-63-3gglvozz/` (`native-attempt.log`, `pin.json`, Java logs, and target/failed-screen captures).

- **Native attempt 40 — row 63, unchanged `Wn81ihHo`:** Failed in 2m37s. The fresh dedicated world reached `Done (9.105s)` and the rendered client authenticated Sable UDP. Waiting for the survival HUD let the first physical click record `simulated:rope_first_connection` as `[I; -2, 203, 0]`; the second consumed the coupling and the next screenshot shows a rope between the anchors. The probe then queried `SelectedItem.components."aerocables:selected_connector"` after clicking a rendered Cable Connector with the Energy Cable Spool. The server returned `Found no elements matching SelectedItem.components."aerocables:selected_connector"`. Exact-JAR disassembly of `CommonRegistration` shows `createDataComponents(..., "integrateddynamics")` followed by registration of `selected_connector`. The probe addressed the wrong namespace; the red preview in the failure frame is not a completed FE link. Next: query `integrateddynamics:selected_connector` and retain the second-click, reciprocal NBT, restart, and anchor-removal assertions. No FE link completion, verified save, reload, credit or hard gate. Evidence: `run/candidate-intake/candidate-63-z6_glf5v/` (`native-attempt.log`, `pin.json`, Java logs, target and failure screenshots).

- **Native attempt 41 — row 63, unchanged `Wn81ihHo`:** Failed in 2m36s. Dedicated `Done (9.855s)` and rendered Sable UDP authentication succeeded. The first-click capture shows the survival HUD, coupling in hand and crosshair on the rope connector, but the server returned `Found no elements matching SelectedItem.components`; the same rope selection had worked in attempt 40. The corrected spool query was never reached. A visible HUD alone did not make the input reliable; the cause of the missed interaction is unconfirmed. Next: log window focus and poll the server for each first-endpoint acknowledgement, with a bounded repeat only if selection is still absent. Keep the physical second click, reciprocal FE links, restart, and anchor-removal assertions. No verified link, save, reload, credit or hard gate. Evidence: `run/candidate-intake/candidate-63-8_ii640_/` (`native-attempt.log`, exact pin, Java logs and both captures).

- **Native attempt 45 — row 104, [Sable Trees 1.3.0, CF 10027901](https://www.curseforge.com/minecraft/mc-mods/sable-trees-aeronautics-falling-trees/files/10027901):** Failed in 2m03s. Both sides used the unmodified [320,960-byte All Rights Reserved JAR](https://edge.forgecdn.net/files/10027/901/sable-trees-neoforge-1.21.1-1.3.0.jar), SHA-512 `2a2bfb9899ea9d2334cea901602720371acebfb78f37e7f37475d943625432551e0d92de2ceb43636ce2517da647f1bce869c53a5beb4543aa37e49b50a38b39`. Frozen NeoForge 21.1.266 and Sable 2.0.6 satisfy the declared ranges, Dynamic Trees is optional and absent, and Chunksmith was retained. No added dependencies or overlays. The [publisher catalog](https://api.cfwidget.com/1756903) lists 1.3.0 as the newer NeoForge release; compared with historical pin 1.2.2 (CF 9654152), `TreeConfig` is byte-identical, neither JAR ships recipe/datapack changes, and 1.3.0 adds Create saw/cutter hooks. The publisher issues page returned HTTP 403; no matching issue was confirmed.
  - Fresh dedicated `Done (8.685s)` and rendered loopback Sable UDP passed. The failure frame shows the sapling below the crosshair and all 32 bonemeal still held. The probe stopped with `RuntimeError: Rendered bonemeal use did not grow the sapling at x=0`. This shows a fixture aiming failure, not a growth or felling regression. No cut, verified save, reload, score, or hard gate. Next: use explicit yaw/pitch with a target frame and a server-side held-item decrement before interpreting growth; retain the artificial-trunk control and post-restart cut. Evidence: `run/candidate-intake/candidate-104-w70sgovo/` (exact pin, native and Java logs, screenshot, configs and retained world).
  - Tier B: `TreeManager#tick` allocates a `TreeContacts$LeafQuery` and visits active jobs in each ticking server dimension. Compare matched idle groves and concurrent felling workloads against frozen 0.1.2 with Spark/JFR; natural worldgen, powered cutting, progression and performance remain unverified.

- **Native attempt 47 — row 93, [Ship Manager 1.1, CF 8281390](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-ship-manager/files/8281390):** Failed in 6m44s. Both sides used the same unmodified [77,766-byte All Rights Reserved JAR](https://edge.forgecdn.net/files/8281/390/shipmanager-1.1.jar), SHA-512 `d05fc45b5f11da38743545bb95dcfb854076931a04e0f6d1c504e2e3b58f9d328f6a52961aac2bc0e299746ccca76e76259fdeb491d055164a22a63bbee77f24`. No added dependencies or overlay; frozen NeoForge 21.1.266, Sable 2.0.6, Aeronautics and Chunksmith retained. Dedicated startup reached `Done (9.515s)`, but the client reported `shipregistry:open_ship_registry` was required on the client and missing on the server. The run ended at the join timeout. No in-world join, teleport-policy probe, verified save/reload, or credit.
  - Exact-JAR inspection: `ShipRegistryClient#registerPayloads` registers the screen payload only on the client; `ShipRegistryPayloads#registerCommonPayloads` registers only the serverbound action payload. This matches the rejection. The JAR points to the [Sable tracker](https://github.com/ryanhcode/sable/issues); no matching report was found there, and the CurseForge issues page was inaccessible. Keep `ADD / trial failed` pending fix-before-reject: find a corrected official pin or a source-based fix that keeps normal NeoForge negotiation, then retest a rendered dedicated join, screen roundtrip, and saved teleport policy. Evidence: `run/candidate-intake/candidate-93-nfwxovcl/`, including `placement-client.log` and `native-attempt.log`.
  - Tier B (separate from the join blocker): `ShipRegistryObserver#tick` calls `ShipRegistrySavedData#processPendingOwnerCapAudits` in the overworld. An empty queue returns immediately; pending owners are scanned every tick until due. Profile matched ship/owner counts and pending audit bursts after resolving the join; no performance conclusion yet.

- **Native attempt 48 — row 85, [Climbable Ropes 2.2.3 `MQNJGin9`](https://modrinth.com/mod/create-aeronautics-climbable-rope/version/MQNJGin9):** Failed in 2m33s. Both sides used the [104,389-byte MIT JAR](https://cdn.modrinth.com/data/jImqv1M5/versions/MQNJGin9/climbable_ropes-2.2.3.jar), SHA-512 `00c5b40f7fe2f8fe6ddfdb20b93f9ba4c21adc14e3be3f0ba10982c0613862874b2ac00ac4eb421aa2a11e51b99e57db9552ac23f79976954b09efaf30f8a02a`, with [source tag v2.2.3](https://github.com/matejhozlar/Create-Aeronautics-Climbable-Ropes/tree/9f06b4888915943015a56e6815d6e7d81bd49ea6). Compared with prior intake pin 2.2.2: config class unchanged, neither has a datapack, and the NeoForge minimum moved from 21.1.228 to 21.1.247. Frozen NeoForge 21.1.266, Simulated 1.3.3, Sable 2.0.6 and Create 6.0.10 satisfy the exact requirements. Optional EMF absent; no added dependency or gameplay overlay; the private client bound Use to F8 for the input probe.
  - Dedicated startup reached `Done (9.633s)` and the rendered client authenticated Sable UDP. Physical use selected the lower anchor at `[I; 0, 203, 0]`. Although the upper connector was under the crosshair, the coupling was not consumed after the second use. The probe timed out on the server’s held-item assertion. No confirmed rope, climb, save or reload; no credit or hard gate. Next: compare the same two-anchor geometry on the frozen pair without Climbable Ropes, sample the held selection and both anchor tags after the second use, and then rerun the empty-hand climb/dismount and reload assertions. Evidence: `run/candidate-intake/candidate-85-7m52oc1x/`, including both target frames, Java logs, and `native-attempt.log`.
  - Tier B: `RopeRideDispatcher#onClientTick` calls `StrandClimbController#raycastAnyRope`, which iterates client rope strands and segments and constructs vectors for hover queries. Compare weak-client tick time and allocations at matched strand and segment counts; no measured regression.

- **Native attempt 49 — row 85, frozen control:** Failed in 2m30s before staging `MQNJGin9`. The unmodified frozen pair retained Chunksmith, reached `Done (9.843s)`, and completed a rendered loopback Sable UDP join. The server returned `Found no elements matching SelectedItem.components` after the first focused F8 use at the lower connector, then the probe timed out waiting for `[I; 0, 203, 0]`. The control never exercised the second connector, so it does not establish whether attempt 48’s second-anchor failure reproduces without the candidate. No climb, save/reload, credit, or hard gate. Evidence: `run/candidate-intake/control-85-fq4dr8h8/`, including `native-attempt.log`, target frame and Java logs. Next: use a bounded, server-acknowledged first click as in the Aero Cables probe, with identical inputs in both arms; then require both rope endpoint tags and the same rope ID after reload before comparing climbing.

<a id="current-intake-index"></a>
### Current intake index

**Current 0.1.2 isolated index:** 473 validated additions across 728 native attempts (272 failures; 2974.6 min machine time).

| Row | Pin | Native attempts | Current receipt under `run/candidate-intake/` |
| --- | --- | --- | --- |
| 2 | `dEi5A4wM` | 1 | `candidate-2-r820j1yd` |
| 4 | `Zdhm9p2k` | 2 | `candidate-4-or089ani` |
| 10 | `KhqgoxtV` | 2 | `candidate-10-w88svsd5` |
| 12 | `g9Lmjjc5` | 2 | `candidate-12-r13t_y3g` |
| 19 | `UcvDwdvO` | 1 | `candidate-19-9k3vx_60` |
| 20 | `CFwGl4Gr` | 1 | `candidate-20-044raw0m` |
| 22 | `CF 9096755` | 1 | `candidate-22-8beobnvk` |
| 23 | `CF 9511957` | 1 | `candidate-23-_3hd22ae` |
| 24 | `3p7AS7dV` | 1 | `candidate-24-_59oj5vj` |
| 25 | `mCrajMfp` | 1 | `candidate-25-ogqqyg6r` |
| 26 | `p1qiZ6zk` | 1 | `candidate-26-wwzlzzrb` |
| 27 | `NYw719l6` | 1 | `candidate-27-hcy2iqzy` |
| 29 | `CF 9634238` | 1 | `candidate-29-mq_tepw5` |
| 31 | `NOeDEseI` | 4 | `candidate-31-nmektge7` |
| 34 | `HQOOL6Do` | 1 | `candidate-34-6t7wlqwg` |
| 35 | `pzBMM4ER` | 1 | `candidate-35-3wegtbq8` |
| 36 | `6kk7ruR3` | 3 | `candidate-36-sh9axr1u` |
| 37 | `mFcxlsvt` | 1 | `candidate-37-n3sev8zp` |
| 38 | `GBQG9g6R` | 0 | `candidate-38-sbx8brss` |
| 39 | `P1rXi95l` | 1 | `candidate-39-vqyajqlt` |
| 40 | `CF 8265245` | 1 | `candidate-40-0dz99oe1` |
| 41 | `u76G5vP1` | 2 | `candidate-41-x7unlbh1` |
| 42 | `CF 8427886` | 1 | `candidate-42-h1h2k83x` |
| 43 | `bOiDu0LS` | 2 | `candidate-43-xj4xa_0_` |
| 44 | `6QNmBE48` | 1 | `candidate-44-uvi4fkhi` |
| 45 | `9p7pjRKb` | 1 | `candidate-45-0de968j3` |
| 46 | `CF 8746555` | 2 | `candidate-46-15py8xg_` |
| 47 | `CF 8511680` | 1 | `candidate-47-d3bzobcq` |
| 48 | `b5GqYXEI` | 1 | `candidate-48-bcd7ngh9` |
| 49 | `CF 8787426` | 1 | `candidate-49-zfy3a09u` |
| 51 | `HuCMavv8` | 2 | `candidate-51-zxc11m3s` |
| 52 | `peQmIZcG` | 6 | `candidate-52-6k4xmwd8` |
| 56 | `CF 9140856` | 1 | `candidate-56-xketc6w1` |
| 57 | `AmBZCjMo` | 1 | `candidate-57-5dtjmscm` |
| 58 | `CF 9410969` | 1 | `candidate-58-6mlv5mga` |
| 60 | `CF 8714199` | 1 | `candidate-60-ihs4gnu4` |
| 61 | `moqz93W3` | 4 | `candidate-61-gczq6kz_` |
| 63 | `Wn81ihHo` | 4 | `candidate-63-6l3tdn5v` |
| 64 | `27nROiTP` | 1 | `candidate-64-3gw103ef` |
| 65 | `LWK7hUmm` | 1 | `candidate-65-bem7d_fd` |
| 66 | `CF 9023407` | 1 | `candidate-66-ftu2f5ac` |
| 67 | `bhDula1K` | 1 | `candidate-67-ygrabrpn` |
| 68 | `HaZ4GxKd` | 1 | `candidate-68-o6k_9nu6` |
| 69 | `deDogNwF` | 1 | `candidate-69-ns2whtzz` |
| 71 | `f066mXZv` | 1 | `candidate-71-6jzz9ob8` |
| 73 | `oArFA0XU` | 1 | `candidate-73-1t6sjgym` |
| 74 | `e0B0nsFU` | 1 | `candidate-74-gjfh6vbo` |
| 75 | `o6WSuJTg` | 1 | `candidate-75-tusd9qfr` |
| 76 | `6zbD44Qe` | 1 | `candidate-76-f3njamvs` |
| 78 | `8SJdnoXS` | 1 | `candidate-78-8qmkpyz7` |
| 79 | `zqu3Dyza` | 1 | `candidate-79-3iqeksp8` |
| 80 | `CF 9736687` | 1 | `candidate-80-lh2jys1o` |
| 84 | `R35biaZf` | 1 | `candidate-84-sb9w3g9w` |
| 85 | `MQNJGin9` | 3 | `candidate-85-_923mq55` |
| 86 | `kOW3VwPl` | 1 | `candidate-86-0_izw9ta` |
| 87 | `HOEJ7on8` | 1 | `candidate-87-0zx7jfgi` |
| 88 | `opyfkMHl` | 1 | `candidate-88-ian4420u` |
| 89 | `WrVhiqkc` | 1 | `candidate-89-_fr912w5` |
| 90 | `K2JKOkgi` | 1 | `candidate-90-zo5d8wp_` |
| 92 | `NmJER9Ru` | 1 | `candidate-92-oxipsi_d` |
| 93 | `CF 8281390` | 2 | `candidate-93-ufau6fvg` |
| 94 | `oEMey2JJ` | 2 | `candidate-94-0arcrky0` |
| 95 | `QVPVH42p` | 1 | `candidate-95-rpyouhia` |
| 96 | `DakIvSv7` | 1 | `candidate-96-50ms27g6` |
| 97 | `CF 9567494` | 1 | `candidate-97-1_x4qohr` |
| 99 | `ES5qa3pY` | 8 | `candidate-99-f68p3d49` |
| 100 | `nm5hV39x` | 1 | `candidate-100-tpdbwomu` |
| 101 | `gJpN7C6L` | 2 | `candidate-101-m487emra` |
| 102 | `rQxUEc1D` | 2 | `candidate-102-rma2wesy` |
| 103 | `CF 9312964` | 1 | `candidate-103-o4nucl_f` |
| 104 | `CF 10027901` | 2 | `candidate-104-2xysn0dj` |
| 105 | `CF 10041922` | 2 | `candidate-105-1sv7zvpt` |
| 106 | `CF 8251276` | 1 | `candidate-106-pls4qp0t` |
| 107 | `SqTuycRX` | 1 | `candidate-107-wesyja0r` |
| 108 | `CF 9208985` | 1 | `candidate-108-d18fni91` |
| 109 | `CF 9655614` | 1 | `candidate-109-2l2msij5` |
| 110 | `CF 9452543` | 2 | `candidate-110-1slv6k91` |
| 111 | `CF 9611882` | 1 | `candidate-111-ypbbobj4` |
| 112 | `CF 9617906` | 1 | `candidate-112-g4ry5bpx` |
| 113 | `CF 9664354` | 1 | `candidate-113-r_krg4lf` |
| 114 | `CF 9586082` | 1 | `candidate-114-l4ou73nc` |
| 115 | `v1.2.2-NeoForge-1.21.1` | 2 | `candidate-115-rv35cepj` |
| 116 | `CF 9682633` | 1 | `candidate-116-ijkkk7cn` |
| 117 | `CF 9741195` | 1 | `candidate-117-7k9mnxfq` |
| 118 | `wtdlxJmx` | 1 | `candidate-118-7rq1x8dl` |
| 119 | `CF 9098957` | 1 | `candidate-119-2og5_t0a` |
| 120 | `qrcMVoBD` | 2 | `candidate-120-z8mpw4ry` |
| 121 | `jZYqOybZ` | 1 | `candidate-121-betx5cn_` |
| 122 | `rlsRwxq3` | 2 | `candidate-122-cn0apb6n` |
| 123 | `CF 9516609` | 2 | `candidate-123-3ivhypju` |
| 124 | `AKVCHOkH` | 6 | `candidate-124-nbcx6jae` |
| 125 | `uQsIRky8` | 1 | `candidate-125-o73n5x3k` |
| 131 | `VtGEohEU` | 1 | `candidate-131-c9wen937` |
| 132 | `CF 9540966` | 1 | `candidate-132-hjl80caa` |
| 133 | `t17qYXjn` | 1 | `candidate-133-z7i_724q` |
| 134 | `ds01YFge` | 1 | `candidate-134-ta036b02` |
| 135 | `JmlakQNo` | 1 | `candidate-135-58e2vjls` |
| 136 | `vF1S4Mfu` | 1 | `candidate-136-4w6jhteg` |
| 137 | `CbRqaEft` | 2 | `candidate-137-t9nxatt0` |
| 138 | `VnOezhJR` | 2 | `candidate-138-85p_l117` |
| 139 | `bgR1e0O5` | 1 | `candidate-139-svqewn7v` |
| 141 | `WODSoRtT` | 10 | `candidate-141-zum2q9sr` |
| 143 | `csCe2v7f` | 0 | `candidate-143-cj58er31` |
| 144 | `qLUonIb7` | 3 | `candidate-144-myde1b6g` |
| 145 | `kwme0Brg` | 2 | `candidate-145-dcmqr7na` |
| 146 | `D6mQaFRW` | 1 | `candidate-146-bh8114fh` |
| 148 | `EiBkEYIv` | 1 | `candidate-148-ftc4b0v_` |
| 149 | `xde79BbO` | 1 | `candidate-149-_0ou6ebj` |
| 150 | `3zUEyjxn` | 1 | `candidate-150-palud3n1` |
| 151 | `24zvpwoC` | 1 | `candidate-151-erjp7h_u` |
| 153 | `lJEqLIYS` | 13 | `candidate-153-9qm5iap4` |
| 154 | `l2cuppxH` | 9 | `candidate-154-dncj6wys` |
| 155 | `CF 8870309` | 1 | `candidate-155-s51_g3b4` |
| 156 | `CF 8055151` | 1 | `candidate-156-j538h0b4` |
| 160 | `tT7Jlien` | 1 | `candidate-160-vtq806_z` |
| 161 | `cfEBcwJi` | 1 | `candidate-161-fgjd7335` |
| 163 | `CF 9350960` | 1 | `candidate-163-j3hhwlz3` |
| 165 | `TbzPls06` | 1 | `candidate-165-46pqytt2` |
| 166 | `ZMlTiBhG` | 4 | `candidate-166-ycanw459` |
| 167 | `gA1uuNv3` | 3 | `candidate-167-7fv3ubpo` |
| 168 | `CF 8392795` | 2 | `candidate-168-45sw_y1k` |
| 169 | `CF 8142579` | 2 | `candidate-169-pwd_dl3z` |
| 170 | `B6xXrx6O` | 3 | `candidate-170-9orq88jx` |
| 171 | `CF 9549996` | 1 | `candidate-171-vxn29h3e` |
| 172 | `CF 8158731` | 4 | `candidate-172-h8m30kyx` |
| 173 | `Q9aNXMIX` | 1 | `candidate-173-ltxijbwi` |
| 181 | `bxgGyUjY` | 1 | `candidate-181-_h9y_94w` |
| 182 | `czVeSmZo` | 1 | `candidate-182-jsycim9q` |
| 183 | `Y91G3nhq` | 2 | `candidate-183-dlrsuyvs` |
| 184 | `SSm9iQek` | 1 | `candidate-184-grtp4_oz` |
| 188 | `O3F6Dkle` | 1 | `candidate-188-g3yo73q1` |
| 190 | `OuQ58dx8` | 1 | `candidate-190-c5qge5nx` |
| 192 | `AD7UZON8` | 1 | `candidate-192-xbgvocrn` |
| 193 | `CF 9039351` | 1 | `candidate-193-s_48evau` |
| 194 | `rY17Eh56` | 1 | `candidate-194-2hndogsu` |
| 198 | `yPFwnhDo` | 2 | `candidate-198-no014yx_` |
| 200 | `VPRhN8yf` | 1 | `candidate-200-5ii3upqk` |
| 211 | `ALmdjtiq` | 1 | `candidate-211-upbm72bk` |
| 213 | `CF 9058757` | 1 | `candidate-213-ys32pc0w` |
| 215 | `dGNP90t0` | 1 | `candidate-215-j2fumfiu` |
| 216 | `Awq3tnNj` | 1 | `candidate-216-t9r7d_1x` |
| 217 | `CF 9350198` | 1 | `candidate-217-oxbayp0i` |
| 218 | `pC1MYhqR` | 1 | `candidate-218-nmrxno4t` |
| 219 | `KSgki4uc` | 1 | `candidate-219-bp5xar3k` |
| 220 | `1wR7GVQk` | 1 | `candidate-220-43v0kaec` |
| 221 | `hvOxynOa` | 3 | `candidate-221-xr1143ac` |
| 223 | `QIQ83SXq` | 1 | `candidate-223-bp9r689u` |
| 224 | `WGalCQAo` | 1 | `candidate-224-_x_p0kg0` |
| 225 | `w19mjFoT` | 1 | `candidate-225-3fbjk9ax` |
| 226 | `R7lHZHzN` | 5 | `candidate-226-9l1ew7zd` |
| 227 | `veL1ccTb` | 1 | `candidate-227-09cyz91p` |
| 228 | `64fZbLnj` | 3 | `candidate-228-4pgrmeel` |
| 229 | `JAQJkLJ1` | 1 | `candidate-229-wkipgk_z` |
| 230 | `pWfxcfO2` | 5 | `candidate-230-8w1zx24u` |
| 234 | `XIvPRE4O` | 1 | `candidate-234-gnwqti8u` |
| 235 | `TyNITLDY` | 1 | `candidate-235-t2fwasu1` |
| 238 | `OMgD6Y0C` | 2 | `candidate-238-jq34jdly` |
| 241 | `zTMR6t3J` | 6 | `candidate-241-y3779yfb` |
| 244 | `fefc3zcZ` | 2 | `candidate-244-nm6x89yv` |
| 245 | `L2K41Cw5` | 1 | `candidate-245-42s5teov` |
| 249 | `JjW0y3WF` | 4 | `candidate-249-94ym8knn` |
| 250 | `FHOjk8Ez` | 1 | `candidate-250-_2d3qy25` |
| 251 | `6EYLZUOH` | 1 | `candidate-251-5gey_5rc` |
| 252 | `CF 8495512` | 1 | `candidate-252-0st94bcx` |
| 254 | `ttcWWp3r` | 1 | `candidate-254-6o28jy27` |
| 259 | `o5lwJaRU` | 1 | `candidate-259-775phi16` |
| 265 | `MvfIbC5P` | 1 | `candidate-265-ml9ukbph` |
| 269 | `CF 7276577` | 1 | `candidate-269-ksifwzyh` |
| 272 | `e68NhQJm` | 1 | `candidate-272-axcg1go9` |
| 273 | `Za7PInLk` | 1 | `candidate-273-i1dd24_k` |
| 274 | `CF 5610814` | 1 | `candidate-274-_nz__p6s` |
| 276 | `qDVmBLqp` | 1 | `candidate-276-czkmeijy` |
| 278 | `18SR4EJw` | 2 | `candidate-278-o_vxr1u3` |
| 282 | `9maBydxx` | 1 | `candidate-282-u4r1qefe` |
| 284 | `v8QrwctR` | 1 | `candidate-284-49yngsgy` |
| 285 | `HNrAYCLH` | 1 | `candidate-285-tq1as6h0` |
| 286 | `Sduz0AWP` | 1 | `candidate-286-48hxb65v` |
| 288 | `CF 8889050` | 1 | `candidate-288-78w1tw5e` |
| 290 | `WwTx4TaQ` | 1 | `candidate-290-kymqyb2a` |
| 291 | `vuLdhPUq` | 1 | `candidate-291-0m7jlb1q` |
| 292 | `9w34y8ai` | 1 | `candidate-292-k7jaayt_` |
| 294 | `CF 8405504` | 1 | `candidate-294-o_1o84ev` |
| 295 | `nX4Yl6BD` | 2 | `candidate-295-nj1wvio5` |
| 296 | `bJq6DOLA` | 2 | `candidate-296-cscgdhan` |
| 297 | `CF 8646414` | 1 | `candidate-297-8rr3p5nh` |
| 298 | `lVrBx0o4` | 1 | `candidate-298-kke_b97i` |
| 299 | `zNd5ltFs` | 1 | `candidate-299-g4v14d9q` |
| 301 | `fSQSKhdF` | 1 | `candidate-301-0lg0ftu1` |
| 302 | `OBp8ltOS` | 1 | `candidate-302-5ggfn0hq` |
| 304 | `d2JaQ362` | 1 | `candidate-304-9hv3sqat` |
| 307 | `TH9YXp9r` | 1 | `candidate-307-47vi6ndp` |
| 308 | `b5tyRnjL` | 2 | `candidate-308-agnq75s9` |
| 309 | `oqNjcnKK` | 1 | `candidate-309-bb2al77m` |
| 310 | `YySsQkKF` | 1 | `candidate-310-s_cg0_h2` |
| 312 | `NdDV1AM8` | 1 | `candidate-312-n27_myhv` |
| 313 | `efoMHHTh` | 1 | `candidate-313-387ok6ly` |
| 315 | `BCNgVdRE` | 1 | `candidate-315-toem_jap` |
| 316 | `hIJ2Ev1Q` | 1 | `candidate-316-0mkzzot0` |
| 319 | `CF 8130121` | 0 | `candidate-319-ztp4mdf9` |
| 320 | `9vSFkDAr` | 1 | `candidate-320-govcvnla` |
| 321 | `OQZRQcDM` | 1 | `candidate-321-qt5lmv4x` |
| 322 | `IwciHwPN` | 1 | `candidate-322-9qe14_pu` |
| 323 | `pqj92Yco` | 3 | `candidate-323-8fd88rbp` |
| 324 | `N3onEiRR` | 1 | `candidate-324-17h3ytbm` |
| 326 | `fNjxgZPH` | 1 | `candidate-326-_d0hd3az` |
| 328 | `kCXNhuIV` | 1 | `candidate-328-82retuuj` |
| 329 | `CF 7530361` | 1 | `candidate-329-vd276qlm` |
| 330 | `SHNibBGE` | 1 | `candidate-330-6bgkrj4v` |
| 331 | `VYYj4iL1` | 1 | `candidate-331-k9txcd3p` |
| 332 | `Gk9qp1ts` | 1 | `candidate-332-u7uvv6g0` |
| 333 | `jRuOkBAG` | 1 | `candidate-333-o14qw7q4` |
| 334 | `IgULrnXA` | 1 | `candidate-334-3frmiafh` |
| 335 | `FNtkt80G` | 2 | `candidate-335-8gfo227q` |
| 340 | `CF 6427515` | 0 | `candidate-340-y0xp9rki` |
| 342 | `AhmYRg22` | 1 | `candidate-342-62_8cuzz` |
| 345 | `4iwA7bGH` | 1 | `candidate-345-g6j2xcwb` |
| 346 | `W2kSUAja` | 1 | `candidate-346-v06b002r` |
| 347 | `j4MR65ap` | 2 | `candidate-347-sbog1ufv` |
| 348 | `bpMwZSKf` | 1 | `candidate-348-v9egea58` |
| 349 | `IFnJrqmy` | 1 | `candidate-349-tyf5exji` |
| 350 | `rkThfF1I` | 1 | `candidate-350-54z2j8eu` |
| 351 | `GkHH2Wqj` | 2 | `candidate-351-6cgf_rcb` |
| 352 | `B5BcNY1z` | 1 | `candidate-352-v9836rjc` |
| 355 | `WRb9FKC0` | 1 | `candidate-355-gdv209cm` |
| 356 | `m8qvxZIS` | 1 | `candidate-356-0lgtn4ns` |
| 359 | `NactTrv2` | 1 | `candidate-359-yeb2d0r2` |
| 360 | `n6UM6TcS` | 1 | `candidate-360-vyl3_93o` |
| 361 | `tnIqG3cu` | 1 | `candidate-361-7fi_ycn7` |
| 363 | `Avs9oGLn` | 1 | `candidate-363-8h3r7k2f` |
| 364 | `A2G7NFcD` | 1 | `candidate-364-9a7hcbt1` |
| 365 | `SobtrAG5` | 0 | `candidate-365-5pr15fu1` |
| 366 | `Ha3713r0` | 1 | `candidate-366-drr13g4_` |
| 368 | `p2xTwdDd` | 3 | `candidate-368-o0oblorm` |
| 369 | `stJDU839` | 1 | `candidate-369-v8kc6oka` |
| 372 | `83U4ROV4` | 1 | `candidate-372-kvchwzqw` |
| 373 | `Hxbesn2Z` | 1 | `candidate-373-ms1l4o32` |
| 376 | `poGMd0AE` | 1 | `candidate-376-bpj7i_gz` |
| 377 | `CohX6yP1` | 1 | `candidate-377-l9p07fpp` |
| 378 | `OkGl4Kh9` | 1 | `candidate-378-8_yy147s` |
| 379 | `V6oWFnxW` | 2 | `candidate-379-ph01281f` |
| 380 | `vcVnfiCM` | 1 | `candidate-380-irylymmi` |
| 381 | `DldwQTMc` | 6 | `candidate-381-1up1tjm9` |
| 382 | `X2U8ceG9` | 1 | `candidate-382-2ou3pvnc` |
| 387 | `nFniEtJV` | 1 | `candidate-387-0rapy53l` |
| 388 | `hX9wpgmO` | 1 | `candidate-388-vohefxhq` |
| 389 | `EQReaqUo` | 1 | `candidate-389-ll_jg3zs` |
| 390 | `O09BGtgh` | 1 | `candidate-390-jyyy8msi` |
| 391 | `CF 7401669` | 0 | `candidate-391-e45521iw` |
| 394 | `yWmXD7GW` | 1 | `candidate-394-hklr3flb` |
| 396 | `CF 5537850` | 1 | `candidate-396-p72t63wb` |
| 397 | `2QF4NhZD` | 1 | `candidate-397-g4adf_iu` |
| 399 | `jYXz3Oj1` | 2 | `candidate-399-er9o4x9z` |
| 400 | `B5zbSVlT` | 2 | `candidate-400-evso9aov` |
| 401 | `rh4p4ixM` | 1 | `candidate-401-mw4powix` |
| 407 | `qfHqiJmQ` | 1 | `candidate-407-nuzmjeu7` |
| 410 | `pMjjsBGF` | 1 | `candidate-410-8ypxix1b` |
| 411 | `nRS0RBpc` | 1 | `candidate-411-5g2ceabr` |
| 412 | `M9SMxdTX` | 1 | `candidate-412-xkldx6vv` |
| 413 | `vbHeJsI4` | 1 | `candidate-413-8yuly7gs` |
| 416 | `HyE2GtVg` | 2 | `candidate-416-79rs5tw2` |
| 419 | `llXWb3Oq` | 1 | `candidate-419-u6z85_ri` |
| 426 | `xePmjcI1` | 1 | `candidate-426-nqfnjmji` |
| 427 | `rI1VsVeC` | 1 | `candidate-427-cn21qzvt` |
| 428 | `85fA7L1W` | 1 | `candidate-428-vsd07cs3` |
| 430 | `CF 7374098` | 0 | `candidate-430-yzlq0ca2` |
| 431 | `9Phpmmh2` | 1 | `candidate-431-ko6o5ihn` |
| 432 | `TUbwu7eG` | 1 | `candidate-432-znvr9ewh` |
| 433 | `CF 9278578` | 1 | `candidate-433-3birfeop` |
| 434 | `V2peAKW5` | 1 | `candidate-434-brkz62i5` |
| 435 | `qKL9jM75` | 1 | `candidate-435-k10jv4t7` |
| 437 | `mro8KOYg` | 1 | `candidate-437-27dbkc1f` |
| 438 | `kRGU4K6D` | 1 | `candidate-438-0382ey7c` |
| 440 | `IY93YaEe` | 1 | `candidate-440-j582jfgr` |
| 441 | `bdiZl5tW` | 1 | `candidate-441-uy_hg902` |
| 442 | `ahvrY85Y` | 1 | `candidate-442-uv_4vn6p` |
| 443 | `dFBz1Le7` | 1 | `candidate-443-76ntorb5` |
| 444 | `jXHDAUrd` | 1 | `candidate-444-qa8snw6q` |
| 445 | `DZxwgj6V` | 3 | `candidate-445-72kf5iu3` |
| 448 | `cttRekq9` | 1 | `candidate-448-s7jjlty_` |
| 452 | `XIRJSFQ0` | 1 | `candidate-452-tj10o9wj` |
| 453 | `erk04BGa` | 1 | `candidate-453-1b0w39bk` |
| 454 | `XbM2TRNR` | 1 | `candidate-454-mfpqcr5d` |
| 455 | `ztyRhxJm` | 1 | `candidate-455-lq14uuf5` |
| 456 | `OMcJPqz0` | 1 | `candidate-456-n8rjasgi` |
| 457 | `ULyMKurb` | 0 | `candidate-457-x1azt1yx` |
| 458 | `IYlI91dy` | 0 | `candidate-458-39h3xopc` |
| 461 | `Pp0TjcvD` | 1 | `candidate-461-wfnfa1cj` |
| 462 | `7TVdVtxF` | 1 | `candidate-462-6atbojmi` |
| 463 | `9GjNW2Gf` | 1 | `candidate-463-fz5i2trq` |
| 464 | `CF 9051336` | 1 | `candidate-464-c4cvfawt` |
| 465 | `CF 7920161` | 1 | `candidate-465-puuh6xtu` |
| 467 | `CF 6935204` | 1 | `candidate-467-z1fsnkwx` |
| 468 | `CF 8463998` | 1 | `candidate-468-1s49642j` |
| 469 | `rAl46NpA` | 1 | `candidate-469-0r2ep6du` |
| 471 | `CLZfFbCx` | 1 | `candidate-471-vebadxgm` |
| 472 | `XrUKaWrw` | 1 | `candidate-472-l0a83ihi` |
| 474 | `2y01mBUy` | 1 | `candidate-474-lkvypjnb` |
| 475 | `2prKITKh` | 1 | `candidate-475-dw2_n7r5` |
| 476 | `Feo6YOjN` | 1 | `candidate-476-9sx3jkc7` |
| 477 | `GQ9iNWkI` | 1 | `candidate-477-rr7cqf0y` |
| 478 | `D6aZn0Em` | 1 | `candidate-478-up9x_726` |
| 479 | `I52NZ1qK` | 4 | `candidate-479-fohikv7p` |
| 480 | `P00i2hJn` | 1 | `candidate-480-rv7juaou` |
| 481 | `Go3nbneL` | 2 | `candidate-481-rfe_t9mb` |
| 482 | `iopJiJQp` | 1 | `candidate-482-jhlpuy7w` |
| 483 | `yFjEcj2g` | 1 | `candidate-483-2hqy09dg` |
| 484 | `8U0dIfSM` | 1 | `candidate-484-8oyaq2dv` |
| 485 | `AvedwcIe` | 1 | `candidate-485-6smrz7hq` |
| 486 | `urkCzBf6` | 1 | `candidate-486-ihlfe3gk` |
| 487 | `HYGqXWqQ` | 1 | `candidate-487-19ghppcl` |
| 488 | `N2EpMhR7` | 2 | `candidate-488-f3fh2qqn` |
| 489 | `OB9hQTpQ` | 1 | `candidate-489-mm34krsz` |
| 490 | `8duZuWci` | 1 | `candidate-490-uuxun19s` |
| 492 | `CF 9682933` | 1 | `candidate-492-225z5vbq` |
| 493 | `TqHb6wO4` | 1 | `candidate-493-pztagngw` |
| 494 | `qHMtEGz4` | 1 | `candidate-494-tiq_p4lo` |
| 495 | `j305BcJG` | 1 | `candidate-495-8dezh8xb` |
| 496 | `BIUbXz9g` | 1 | `candidate-496-4fzd8ta5` |
| 497 | `agiByWs3` | 1 | `candidate-497-4umkegbr` |
| 498 | `4Wz2Dikf` | 1 | `candidate-498-fv6zkbuy` |
| 499 | `ENpbCFK1` | 1 | `candidate-499-pq_9jp4f` |
| 500 | `dxtZVosY` | 1 | `candidate-500-cts8zqn1` |
| 501 | `HZlLCOct` | 1 | `candidate-501-9oliu32w` |
| 502 | `qmc1SklW` | 1 | `candidate-502-69phy9si` |
| 503 | `VhIOvcXP` | 1 | `candidate-503-otwiatkl` |
| 504 | `jZNalXSi` | 1 | `candidate-504-tavbl78t` |
| 505 | `F92BjGXG` | 1 | `candidate-505-_gws1pxx` |
| 506 | `nC19ZMKK` | 1 | `candidate-506-h0d4or1c` |
| 507 | `snhDYBxP` | 1 | `candidate-507-amk352n_` |
| 508 | `w8uM2PS4` | 1 | `candidate-508-_o0ai8r6` |
| 509 | `MbcR48Ou` | 1 | `candidate-509-2gl5oaof` |
| 510 | `w5F5wdko` | 1 | `candidate-510-h8c690wy` |
| 511 | `z7xbAdje` | 1 | `candidate-511-d5f0h8uw` |
| 512 | `N8hZwT7r` | 0 | `candidate-512-eqjlqpaf` |
| 513 | `eqVowbGc` | 1 | `candidate-513-iy6qgqzf` |
| 515 | `2c4hM8Ut` | 1 | `candidate-515-tpceu52l` |
| 516 | `FT7t1n1a` | 1 | `candidate-516-85_bzu5s` |
| 517 | `8x7j76JV` | 0 | `candidate-517-y9xumh4l` |
| 518 | `sTW1HNzB` | 1 | `candidate-518-9itmg40_` |
| 519 | `X0pTOp4r` | 1 | `candidate-519-9ucr_wek` |
| 520 | `6SvDFvET` | 1 | `candidate-520-14iekjzd` |
| 521 | `EJPTNOry` | 1 | `candidate-521-5j4sx5t0` |
| 522 | `rW8MeyAL` | 0 | `candidate-522-a0mwhz_i` |
| 523 | `gBvq8zOa` | 1 | `candidate-523-qcuzbdsi` |
| 524 | `1Z1LCW5Z` | 5 | `candidate-524-fq6eatk2` |
| 525 | `bG6IJw6J` | 1 | `candidate-525-r_2mf7m2` |
| 526 | `yioQUGiO` | 1 | `candidate-526-1cfha9xq` |
| 527 | `EKUHxs6i` | 1 | `candidate-527-_d9ca5ou` |
| 528 | `cxiA1g35` | 1 | `candidate-528-zb82g4rs` |
| 529 | `BQPhIZA4` | 1 | `candidate-529-jv_rz8ak` |
| 530 | `IwtuwMZy` | 1 | `candidate-530-o6fnq24r` |
| 531 | `CXkzFrZ9` | 1 | `candidate-531-flmn4h8i` |
| 532 | `6LuJGX9g` | 0 | `candidate-532-rog7ylst` |
| 533 | `ry1hvo4l` | 1 | `candidate-533-64tk5fhh` |
| 534 | `dnQAZL4P` | 1 | `candidate-534-xd6dg5qu` |
| 536 | `JFgW1zav` | 1 | `candidate-536-kugqkkif` |
| 537 | `MeF3ulWd` | 1 | `candidate-537-ifvwaopb` |
| 538 | `K1xkNKKf` | 1 | `candidate-538-6ugxaf9j` |
| 539 | `x8eDZf7t` | 1 | `candidate-539-z7pmy0ds` |
| 540 | `z8PFRVBs` | 10 | `candidate-540-8qncgy2v` |
| 541 | `RFQJoh8W` | 1 | `candidate-541-e2l1nvla` |
| 543 | `zJRFfQvM` | 1 | `candidate-543-bti73_1v` |
| 544 | `RvZYsas0` | 1 | `candidate-544-2yyakmc5` |
| 545 | `VivvjN5p` | 1 | `candidate-545-nv6f9bh2` |
| 546 | `MtNCLMOX` | 1 | `candidate-546-gn0jfgk3` |
| 547 | `MxbfrOEv` | 1 | `candidate-547-uyq6n2zt` |
| 548 | `qkJeD0T9` | 1 | `candidate-548-3cxyetp_` |
| 549 | `ILCiLArI` | 2 | `candidate-549-rjdmbu2v` |
| 550 | `fu6N0NgM` | 1 | `candidate-550-etstr8_e` |
| 551 | `iDxzdaLT` | 1 | `candidate-551-cfu2vcdg` |
| 553 | `8HHhJt6i` | 1 | `candidate-553-356p620i` |
| 554 | `K5RYytzB` | 1 | `candidate-554-0topq_02` |
| 555 | `QQ4o8Xu6` | 1 | `candidate-555-gua79a91` |
| 556 | `7jMnOIzn` | 1 | `candidate-556-7s6ph52p` |
| 557 | `gBsjDqcT` | 0 | `candidate-557-yefi0x__` |
| 558 | `gAkkWcSn` | 1 | `candidate-558-uwtcwev2` |
| 559 | `rmMrheaC` | 1 | `candidate-559-9qxf38m_` |
| 561 | `eacsLDPg` | 3 | `candidate-561-6wzjuz8w` |
| 562 | `fyug07lZ` | 1 | `candidate-562-oiuy40k0` |
| 563 | `T0bGa7Hg` | 1 | `candidate-563-z2o1yiuz` |
| 564 | `tJWeR9F1` | 2 | `candidate-564-u4x55tca` |
| 565 | `B2YtQYCh` | 1 | `candidate-565-dcqb5bl5` |
| 566 | `i2LLrcFh` | 1 | `candidate-566-n6x1ahyn` |
| 567 | `Amnk4kDG` | 1 | `candidate-567-t9qow6ay` |
| 568 | `CZzeonys` | 1 | `candidate-568-xd786p86` |
| 569 | `P00uc9cs` | 1 | `candidate-569-fh2o5b_j` |
| 570 | `hygv0Cx2` | 1 | `candidate-570-fb8j2jg1` |
| 571 | `HPxTZpb5` | 1 | `candidate-571-4_bo95_d` |
| 572 | `CtFE7hwT` | 1 | `candidate-572-g94afg6o` |
| 573 | `PsPYpoCC` | 1 | `candidate-573-ji1r8uiy` |
| 574 | `kAbmpvF3` | 1 | `candidate-574-4q2wohaj` |
| 575 | `EKgADGat` | 3 | `candidate-575-xp8y7t80` |
| 576 | `GdYcZwHn` | 1 | `candidate-576-75p85di3` |
| 577 | `2eW1JdC8` | 1 | `candidate-577-l17xhkjr` |
| 578 | `kGYbyn9P` | 1 | `candidate-578-8z52fm2r` |
| 579 | `BGe4KMlE` | 1 | `candidate-579-tz40kh18` |
| 580 | `TXpahHMr` | 2 | `candidate-580-n156chid` |
| 581 | `aQ7rY7ng` | 1 | `candidate-581-j52g5ux4` |
| 582 | `jVdb0r4W` | 1 | `candidate-582-jpchyrfu` |
| 583 | `jiXRXiSt` | 1 | `candidate-583-r3jokj4e` |
| 584 | `rQUE4LCz` | 1 | `candidate-584-pn60kd1d` |
| 585 | `t8Km6ejk` | 9 | `candidate-585-_zg2owzr` |
| 586 | `ecuMnNO4` | 13 | `candidate-586-156mpl7v` |
| 587 | `B0Pncoub` | 1 | `candidate-587-vwmaf7z7` |
| 588 | `YsuxMxVa` | 3 | `candidate-588-stnk0vxb` |
| 589 | `i3UZqTTK` | 1 | `candidate-589-5r3wjk05` |
| 590 | `L2pgt4wb` | 1 | `candidate-590-coms9dlu` |
| 591 | `fv9NdYZJ` | 1 | `candidate-591-ss89f075` |
| 592 | `5iDYC0gf` | 3 | `candidate-592-cvki5nc5` |
| 593 | `Q7LwNzmY` | 2 | `candidate-593-kbhfxlfp` |
| 594 | `xgAXTl17` | 1 | `candidate-594-t4mbbpip` |
| 595 | `VBEYC2jr` | 1 | `candidate-595-c6u8i914` |
| 596 | `Foc0173y` | 1 | `candidate-596-sf7l0l1v` |
| 597 | `jfiXrYaK` | 1 | `candidate-597-vsscmxb8` |
| 598 | `U3gpLtpO` | 1 | `candidate-598-ei0w2_gw` |
| 599 | `3fv8O3xX` | 1 | `candidate-599-96yywqfo` |
| 600 | `W0jhVSEw` | 1 | `candidate-600-ne7i_3aj` |
| 601 | `bMa9R0SG` | 1 | `candidate-601-dujwqkga` |
| 602 | `BqhDf7W8` | 3 | `candidate-602-4bvtj4vv` |
| 603 | `Fuex2ZXs` | 1 | `candidate-603-o9y7ahmd` |
| 604 | `guWxFvi4` | 1 | `candidate-604-6jyr4nsd` |
| 605 | `5n7HtT4g` | 1 | `candidate-605-11o0o8z6` |
| 606 | `B9DLRbbX` | 1 | `candidate-606-qcwju7qd` |
| 607 | `dZHwwuLT` | 1 | `candidate-607-3hf2mg2n` |
| 609 | `BWQxgVOj` | 1 | `candidate-609-9n9530bk` |
| 610 | `Ucq7afTi` | 1 | `candidate-610-sb1uimn3` |
| 611 | `V5lIEjKs` | 1 | `candidate-611-nx27269k` |
| 613 | `uD3jUj5S` | 1 | `candidate-613-qk3khoru` |
| 614 | `iR08ksVF` | 2 | `candidate-614-i8nqthsa` |
| 616 | `7oGWifbP` | 1 | `candidate-616-v5o7zuv4` |
| 617 | `D9N5WqWP` | 3 | `candidate-617-21lrusoh` |
| 618 | `NBVaQWhY` | 1 | `candidate-618-7hu1h54m` |
| 619 | `gmT31oC7` | 2 | `candidate-619-0t1irccz` |
| 621 | `IYoY9AHA` | 1 | `candidate-621-y3j_xqhb` |
| 622 | `RFCD8Aio` | 1 | `candidate-622-xpui0efb` |
| 624 | `wXXqyskO` | 1 | `candidate-624-v9uwq3fs` |
| 625 | `A9ac6DN7` | 1 | `candidate-625-zbi941cs` |
| 626 | `3kRZPPGM` | 1 | `candidate-626-anz5grpl` |
| 627 | `7I2UUB9l` | 1 | `candidate-627-caf3nip9` |
| 629 | `px0CCB06` | 1 | `candidate-629-6rzyy4gt` |
| 630 | `KDqZzIc2` | 1 | `candidate-630-cgy3ibe2` |
| 632 | `JkFbz8lE` | 4 | `candidate-632-20p7_wd_` |
| 633 | `rx9dpWVN` | 1 | `candidate-633-4izgwg8t` |
| 634 | `x941Bok3` | 1 | `candidate-634-wxw_74rg` |
| 635 | `cA7hmRfp` | 3 | `candidate-635-thofkigt` |
| 636 | `IwljwFUh` | 1 | `candidate-636-ufuyex_p` |
| 637 | `8UWz9exc` | 1 | `candidate-637-8js02fqw` |
| 638 | `JbhahSQp` | 1 | `candidate-638-jxpx74xo` |
| 639 | `lFzzW1Ux` | 1 | `candidate-639-8g4y08_h` |
| 640 | `WQAMoIMC` | 1 | `candidate-640-i_gcdwn_` |
| 641 | `HUL3JKm5` | 1 | `candidate-641-mv9v__h1` |
| 642 | `8vN1cVJh` | 1 | `candidate-642-kv4vtskj` |
| 643 | `KLiRy3iX` | 1 | `candidate-643-wb7r521r` |
| 644 | `oQH8Om8c` | 1 | `candidate-644-y3vg7gm1` |
| 645 | `mgDpAA4x` | 1 | `candidate-645-8ki5d5mo` |
| 646 | `6AlNHOWo` | 1 | `candidate-646-_hlmb2lr` |
| 647 | `e8iYxxI3` | 1 | `candidate-647-gqd5h68u` |
| 648 | `trH2kDWS` | 3 | `candidate-648-kq25fkew` |
| 649 | `GDXCpKlp` | 1 | `candidate-649-8u2usur7` |
| 651 | `d5XvnvRF` | 2 | `candidate-651-hmhqntl3` |
| 652 | `DmfAn1fJ` | 1 | `candidate-652-r3kez_5v` |
| 653 | `TBKpK48U` | 1 | `candidate-653-33vre3uf` |
| 654 | `xiS3GrrW` | 1 | `candidate-654-lvzjrj58` |
| 655 | `QLTl0B0f` | 1 | `candidate-655-6dn2svqg` |
| 656 | `RHNCVivh` | 1 | `candidate-656-xyy8tjvg` |
| 659 | `GH v2.2.0-NeoForge-1.21.1` | 1 | `candidate-659-bj501c67` |
| 661 | `hiHu7gRH` | 1 | `candidate-661-ryszisjw` |
| 664 | `CF 9281073` | 1 | `candidate-664-wt1raatx` |
| 665 | `GH v1.0.3` | 1 | `candidate-665-ty0logg1` |
| 666 | `GH v2101.1.1-build.10` | 2 | `candidate-666-0w6uo7zo` |
| 667 | `NaJhZ1PQ` | 1 | `candidate-667-425gg49m` |
| 668 | `4wFzeVeV` | 1 | `candidate-668-4cjt9l7a` |
| 669 | `CF 10244063` | 0 | `candidate-669-kj95_zf1` |

<a id="current-checkpoint-evidence"></a>
### Current checkpoint evidence

<a id="10-verified-additions-offroad-and-sable-sail"></a>
#### 10 verified additions — Offroad and Sable sail

`./.auto/checks.sh --groups` passed in 19m 12s. Both groups used fresh worlds on frozen private `0.1.2` with Chunksmith retained. Each case had a dedicated-server start, a rendered loopback client join over Sable UDP, a clean save and stop, and a second join and save after reload. Evidence paths below are relative to `run/candidate-intake/`; the combined transcript is `checkpoint-10-KIi7P302.log`.

| Row | Exact Modrinth file | Staged sides | JAR SHA-512 |
| --- | --- | --- | --- |
| 69 | [Sticky Wheels `deDogNwF`](https://modrinth.com/mod/create-aeronautics-offroad-addon-stickywheels/version/deDogNwF) | Client and server | `efbf2f4c6ea67be0a8f7ad14783df96b2f96726ab164cb1f42f836b0f0b5469ae6f263c755b70cdbe6344f0dd1709d89ef14e16377622dd671e9b2e69eb6f9c7` |
| 73 | [Narrow Roads `oArFA0XU`](https://modrinth.com/mod/create-offroad-narrow-roads/version/oArFA0XU) | Client and server | `2cdaa2bf00bb8ce157aecd6d2be9d33b3e178333c09fae9ce0eeb628898726fdfeb70b1903ce242f2da2238f4e6488c1acfaaa72ccbf47c716354777f3c6a242` |
| 90 | [Big Tires `K2JKOkgi`](https://modrinth.com/mod/big-tires/version/K2JKOkgi) | Client and server | `f1b7db6dc9a602d6bdcc2480e85238d92e99bb220181fa009a0c1eba009069f819563b04b8ff3346678a3933a4b2f820a8688301beb89bebc22b8c7a8e75c81c` |
| 20 | [Weightworks `CFwGl4Gr`](https://modrinth.com/mod/weightworks/version/CFwGl4Gr) | Server only | `e6b9850bdda20f447b32030f378e46a2dcb04fa708fa1960b376c63a85e32a5cb9663838af6fcb3eed991792e00f5cc148b51d7c9d19e547c580ba704c9e77bd` |
| 48 | [Lift Patch `b5GqYXEI`](https://modrinth.com/mod/create-aeronautics-lift-patch/version/b5GqYXEI) | Client and server | `149484359f8fef802cb9e7796167d1e0e8a328cbed1d66f0fe3b5fedae420f2dbbbe0430675d192bd23adf2fbc613be5a590e1d2c6c223589403d63e32fe5524` |
| 664 | `CF 9281073` | 1 | `candidate-664-wt1raatx` |
| 666 | `GH v2101.1.1-build.10` | 2 | `candidate-666-0w6uo7zo` |
| 667 | `NaJhZ1PQ` | 1 | `candidate-667-425gg49m` |
| 668 | `4wFzeVeV` | 1 | `candidate-668-4cjt9l7a` |

**Offroad — passed** (`batch-offroad-lkt1uvzh/`): rows 69, 73 and 90 ran together. A crafter made compact mounts and used an actual compact output to craft a lateral mount. Commands copied the actual crafted sticky tire and wooden wheel into lateral mounts. Each shaft went from 0 to −16 RPM under power. Both wheels persisted after reload, and newly replaced shafts reached −16 RPM again. This did not test manual fitting or driving.

**Sable sail — passed** (`batch-sable-sail-r7jn2vb9/`): four fresh worlds tested a single horizontal sail in a controlled drop. Each case reproduced the same mass and vertical velocity on placement and after reload (`samples.json`).

| Case | Rows | Mass | Vertical velocity after 20 ticks |
| --- | --- | ---: | ---: |
| Frozen control | None | 1.25 | −8.0635824 |
| Weightworks | 20 | 0.26 | −3.6526458 |
| Lift Patch | 48 | 1.25 | −7.1596136 |
| Combined | 20, 48 | 0.26 | −3.7930608 |

Lift Patch slowed descent relative to the frozen control, but increased descent speed relative to Weightworks alone. This fixture does not establish improved lift in general, vehicle handling or performance. Neither group found a promotion blocker in the tested interactions. The checkpoint adds zero isolated credit and is not a full-pack replay.

<a id="20-verified-additions-offroad-with-dyeable-components-and-sable-sail"></a>
#### 20 verified additions — Offroad with Dyeable Components and Sable sail

`MINEA_INTAKE_LANE=1 MINEA_GROUP_OFFROAD_DYEABLE=1 ./.auto/checks.sh --groups` passed in 19m 00s (exit 0). The five fresh worlds on frozen private `0.1.2` retained Chunksmith; each ran a dedicated server with rendered Sable UDP joins and clean saves and stops on both placement and reload. Transcript: `run/candidate-intake/checkpoint-20-yoBMsQFK.log`.

**Offroad — passed** (`run/candidate-intake/batch-offroad-z1wkacka/`): Sticky Wheels (69, `deDogNwF`), Narrow Roads (73, `oArFA0XU`) and Big Tires (90, `K2JKOkgi`) reused the exact client/server hashes above. Added Dyeable Components (86, [`kOW3VwPl`](https://modrinth.com/mod/aeronautics-dyeable-components/version/kOW3VwPl)) on both sides with SHA-512 `7bb37126abffd0c3f7291d4b292a67ef38517df2a766a94070e2f568696b4a4227650d44f2d1adc295c0f89e4c81644a1d06bd1f1583b2ca642a2009f34eda5f`; `batch-pins.json` lists all four. The compact-to-lateral mount, sticky-tire and wooden-wheel crafts still worked. A powered crafter dyed a standard Offroad tire red, and commands copied all three actual wheel outputs into separate lateral mounts. Their shafts went from 0 to −16 RPM. All three mounts kept their wheel stacks across reload and drove replacement shafts at −16 RPM. No manual fitting, driving, or grip check.

**Sable sail — passed** (`run/candidate-intake/batch-sable-sail-vb6vahzo/`): replayed the same four cases (frozen, Weightworks 20 `CFwGl4Gr` server-only, Lift Patch 48 `b5GqYXEI` client/server, and combined). Each case's `batch-pins.json` and the full `samples.json` matched the 10-pass checkpoint byte for byte. Lift Patch again slowed descent alone and sped it up relative to Weightworks alone.

No blocker emerged in these tested combinations. No isolated credit was awarded, and neither the other new candidates nor full-pack compatibility were tested here.

<a id="30-verified-additions-offroad-with-dyeable-components-and-sable-sail"></a>
#### 30 verified additions — Offroad with Dyeable Components and Sable sail

`MINEA_INTAKE_LANE=1 MINEA_GROUP_OFFROAD_DYEABLE=1 ./.auto/checks.sh --groups` passed in 19m 02s (exit 0). Each of the five fresh worlds used frozen private `0.1.2` with Chunksmith, and completed dedicated startup, rendered loopback Sable UDP join, clean save and stop, and the same sequence on reload. Transcript: `run/candidate-intake/checkpoint-30-gkPJT8AX.log`.

**Offroad — passed** (`run/candidate-intake/batch-offroad-gm318cvi/`): rows 69 `deDogNwF`, 73 `oArFA0XU`, 90 `K2JKOkgi`, and 86 `kOW3VwPl`, all on client and server. `batch-pins.json` matched checkpoint 20 byte for byte (exact URLs and SHA-512 values above). The powered crafter made compact mounts and consumed one to make a lateral mount; it also made a sticky tire and a wooden wheel, and dyed a standard tire red. The probe copied those actual outputs into three lateral mounts. Shafts changed from 0 to −16 RPM under power; after restart, all three mounts kept the expected wheel stacks and drove replacement shafts at −16 RPM. No driving or grip test.

**Sable sail — passed** (`run/candidate-intake/batch-sable-sail-hmuyo_tj/`): frozen control, row 20 Weightworks `CFwGl4Gr` on the server, row 48 Lift Patch `b5GqYXEI` on both sides, and both combined. All four `batch-pins.json` files and `samples.json` matched checkpoint 20 byte for byte. Weightworks changed mass from 1.25 to 0.26 with or without Lift Patch. The patch changed the 20-tick vertical velocity from −8.0635824 to −7.1596136 without Weightworks, and from −3.6526458 to −3.7930608 with it. Placement and reload matched in all four cases. This does not establish a general lift or performance improvement.

No blocker was found in these interactions. The checkpoint covers only these groups, not other new additions or full-pack compatibility. It adds no isolated credit; the index remains at 30.

<a id="40-verified-additions-offroad-with-mecanum-wheels-and-sable-sail"></a>
#### 40 verified additions — Offroad with Mecanum Wheels and Sable sail

`MINEA_INTAKE_LANE=1 MINEA_GROUP_OFFROAD_DYEABLE=1 MINEA_GROUP_OFFROAD_MECANUM=1 ./.auto/checks.sh --groups` passed in 19m 28s (exit 0). All five fresh worlds ran on frozen private `0.1.2` with Chunksmith. Each completed dedicated startup, a rendered loopback Sable UDP join, a verified save and a clean stop, then repeated that sequence after restart. Transcript: `run/candidate-intake/checkpoint-40-3tdwle3G.log`.

**Offroad — passed** (`run/candidate-intake/batch-offroad-nswtmhtx/`): rows 69 Sticky Wheels `deDogNwF`, 73 Narrow Roads `oArFA0XU`, 90 Big Tires `K2JKOkgi`, 86 Dyeable Components `kOW3VwPl`, and 119 Mecanum Wheels [1.0.1, CF 9098957](https://www.curseforge.com/minecraft/mc-mods/aeronautics-mecanumwheels/files/9098957), all on both sides. The first four manifest entries match checkpoint 30, including URLs and hashes. Row 119 SHA-512: `9135c080c4735db2269d464f8067b2909343f4d03f7c0c8dcc90ffd7f3eb560198d75e28fbe16478d098d1f8c42f50abe0d3926793636f3aca56516ac64723ad`. The full five-pin list is in `batch-pins.json`.

- The compact-to-lateral recipe and sticky, wooden, and red wheel crafts still worked together. Their actual outputs persisted in three lateral mounts. Shafts went from 0 to −16 RPM and replacement shafts reached −16 RPM after reload.
- In the same world, a powered crafter made one clockwise Mecanum wheel and a second crafter mirrored that output. A separate standard Offroad mount held the mirrored wheel through restart and dropped exactly one on destruction. This verifies coexistence of the recipes and mounts, not fitting a Mecanum wheel on a Narrow Roads lateral mount, driving, steering, grip, or performance.

**Sable sail — passed** (`run/candidate-intake/batch-sable-sail-k1ontims/`): frozen control, Weightworks (20, `CFwGl4Gr`, server only), Lift Patch (48, `b5GqYXEI`, both sides), and the combined case. All four pin manifests and `samples.json` matched checkpoint 30 byte for byte. Mass and 20-tick vertical velocity on placement and reload were `(1.25, −8.0635824)`, `(0.26, −3.6526458)`, `(1.25, −7.1596136)`, and `(0.26, −3.7930608)` respectively. Weightworks lowered mass; Lift Patch slowed the fall without Weightworks and slightly sped it up with Weightworks in this fixture.

No blocker was found in these combinations. The checkpoint adds no isolated credit and does not establish full-pack compatibility; the verified index remains at 40.

<a id="compatibility-checkpoint-at-50-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 50 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90: sticky wheels, step-up, big tires, with the
lateral wheel mount and the dyeable tire) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting on one ship). This is a group pass only: it earns no isolated
credit and does not establish full-pack compatibility.

<a id="compatibility-checkpoint-at-60-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 60 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting, evidence under batch-sable-sail-*). Group pass only: no isolated
credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-70-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 70 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-80-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 80 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-90-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 90 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-100-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 100 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-110-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 110 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-120-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 120 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-130-verified-additions-2026-12-06"></a>
### Compatibility checkpoint at 130 verified additions (2026-12-06)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-140-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 140 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-150-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 150 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-160-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 160 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-170-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 170 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-180-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 180 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-190-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 190 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-200-verified-additions-2026-12-07"></a>
### Compatibility checkpoint at 200 verified additions (2026-12-07)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-210-verified-additions-2026-12-09"></a>
### Compatibility checkpoint at 210 verified additions (2026-12-09)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-220-verified-additions-2026-12-09"></a>
### Compatibility checkpoint at 220 verified additions (2026-12-09)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-230-verified-additions-2026-12-09"></a>
### Compatibility checkpoint at 230 verified additions (2026-12-09)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-240-verified-additions-2026-12-09"></a>
### Compatibility checkpoint at 240 verified additions (2026-12-09)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-250-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 250 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-260-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 260 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-270-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 270 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-280-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 280 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-290-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 290 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-300-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 300 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-310-verified-additions-2026-12-10"></a>
### Compatibility checkpoint at 310 verified additions (2026-12-10)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-320-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 320 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-330-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 330 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-340-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 340 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-350-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 350 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-380-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 380 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-390-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 390 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-400-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 400 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-410-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 410 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-420-verified-additions-2026-12-11"></a>
### Compatibility checkpoint at 420 verified additions (2026-12-11)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-430-verified-additions-2026-12-12"></a>
### Compatibility checkpoint at 430 verified additions (2026-12-12)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-440-verified-additions-2026-12-12"></a>
### Compatibility checkpoint at 440 verified additions (2026-12-12)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-450-verified-additions-2026-12-12"></a>
### Compatibility checkpoint at 450 verified additions (2026-12-12)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-460-verified-additions-2026-12-12"></a>
### Compatibility checkpoint at 460 verified additions (2026-12-12)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Group pass only: no isolated credit, and not full-pack compatibility.

<a id="compatibility-checkpoint-at-473-verified-additions-2026-12-12"></a>
### Compatibility checkpoint at 473 verified additions (2026-12-12)

`./.auto/checks.sh --groups` passed both batches in fresh worlds on the frozen 0.1.2 pair:
the combined Offroad world (rows 69, 73, 90) and the Sable/sail batch (Weightworks mass and
Lift Patch descent coexisting). Taken at 473 (the 470 step, after the server-side-TMRV JEI
rows and manual passes outside the experiment log). Group pass only: no isolated credit,
and not full-pack compatibility.
