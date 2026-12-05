# Isolated 1.21.1 NeoForge trials

The [candidate ledger](../candidate-decisions.md) and `queue.jsonl` are an intake queue, not an install-all manifest. Each entry names one exact primary artifact. Required dependencies must be resolved to their own exact pins, compared with the frozen control, and put on the sides required by the JAR before its overlay can run. The publisher's side label is a lead, not proof; check dedicated and local single-player parity. A historical dependency string is not an install instruction.

## First runs

The control is the private 0.1.2 client/server artifact pair, Minecraft 1.21.1 and NeoForge 21.1.266, on the agent machine. From the repository root, run `./.auto/measure.sh --row ROW` for a configured single-row diagnostic or `./.auto/measure.sh --validate-receipt ROW DIRECTORY` to check an eligible existing receipt. Neither command emits a metric. Plain `./.auto/measure.sh` refuses routine native scoring until there is a verified receipt index. For an authorized baseline-change or release replay, use `./.auto/measure.sh --full-replay` through the native runner after verifying the frozen inputs. It uses `.auto/selection.json` as the replay inventory, not as evidence of a pass. See the [intake policy](../candidate-intake-prompt.md) and [frozen-pair receipts](receipts.md).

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

## Storage and lanes

A lane refuses to stage at 48 GiB allocated in `run/candidate-intake/` or below 32 GiB filesystem free space; these are staging limits, not a peak-usage guarantee. Lane 1 is the default and `MINEA_INTAKE_LANE=2` is only for an explicit throughput comparison. A lane journals its one staged pair and removes restageable copies on exit, including failures, while preserving worlds, configs, logs, screenshots, `pin.json` and probe outputs. After an unjournalled interruption, confirm no trial process is live and then run `python3 .auto/receipt_cleanup.py ../candidate-intake --closed`; the sweep refuses to run while a managed lane is active and must not touch unrelated `run/` data. The launcher environment for `measure.sh` and `checks.sh` is `run/w5-20261117/venv-uv`.

`completed.json` receipts record schema 1 input identities and schema 2 adds per-file launcher fingerprints; `--validate-receipt` re-checks a schema 2 non-paired receipt against the current assets, libraries and versions. Fingerprints are whole-file and conservative, and launcher cache identity is not independent publisher provenance. A rebuilt or upgraded launcher tree changes them, so an older receipt that no longer matches is stale identity rather than a broken cache. Legacy receipts remain historical evidence; never treat the selection list or the ledger as a validated reuse index.

## Regenerate and check

`python3 research/candidate-trials/build_ledger.py /path/to/run/candidate-intake` uses the agent's captured publisher metadata: only exact-version catalogs, project metadata and CurseForge file records. It neither downloads nor runs anything. Inspect the queue for `performance: "B"` and `static_review_sha512` to find paired benchmark TODOs and the inspected artifact hashes. Unresolved notices still need artifact inspection before release.

Run `./.auto/checks.sh` for the storage tests. Run `python -m unittest discover -s .auto -p 'test_*.py'` with the launcher Python and `MINEA_ARTIFACT_ROOT` set to the main checkout to include receipt validation and overlay dispatch tests.

## Fix and keep

Put candidate-only default fixes in `defaultconfigs/` or `overrides/config/` within the overlay; use a small recipe/tag/loot patch where config is insufficient. Record the before/after and rerun the same probe. Keep EMI/TMRV as the viewer stack, shaders installed and off, ordinary keybinds intact, and the published lock untouched. New pins introduced to correct a mistaken project or missing old file ID are recorded in the ledger; frozen, correctly identified pins are not updated. Publication rights are checked separately at release. No testing on the user's workstation.
