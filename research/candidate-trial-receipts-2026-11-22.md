# Staged candidate overlay — 2026-11-22

Separate NeoForge 21.1.266 instances and disposable worlds under `runs/2026-11-22-05-32-49-04f9c8/`; `evidence/` there contains exact inventory, hashes, install and runtime logs. No canonical pins changed. See the [decision ledger](candidate-reconsideration-ledger-2026-11-22.csv) for dispositions.

- **Unfiltered server failed despite exit 0:** `ready false`, `ModLoadingException: Loading errors encountered`. Chunky 1.4.23 (`LuFhm4eU`) conflicts with its fork Chunksmith; keep Chunksmith alone. Create Fantasizing Again 1.2.1 (`K7O1CgV2`) failed `Redirector cfa$acceptSturdyGirder` in `create_fantasizing.mixins.json:TrackBlockItemMixin`: `(0/1) succeeded. Scanned 0 target(s). No refMap loaded.` Navigator, Rechiseled Create and Aeronautics errors cascaded from that failure.
- **Filtered server passed:** `Done (8.416s)`, ready at 37.06s, exit 0, peak RSS ~2.79 GiB. The log counted 150 ignored Geology recipe paths. Spark [sample 1](https://spark.lucko.me/1DpuMTn28K) and [sample 2](https://spark.lucko.me/nYzNx7K9yq) are post-load snapshots, not generation or A/B evidence.
- **Client unresolved:** timeout messages, loading screen screenshot and no `joined the game` line. No rendered join, terrain, behavior or multiplayer proof.
- Plain-JSON lint misread matching Lithostitched/Tectonic JSON5 and shader preprocessor inputs; YAML parse checks passed. No config rewrite warranted.
