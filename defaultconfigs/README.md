# Pack server defaults

These are partial NeoForge defaults containing only changed keys, applied on both sides. Stage
matching private Pakku inputs, add their hashes to `pakku/full-source/overrides.sha256`, and run
[validate-pack.py](../AGENTS.md#validate-pack.py). Use side-specific overrides only for intentional
differences. [Build pipeline](../AGENTS.md#snapshots-and-the-pipeline)

- [Create](create-server.toml): the lower contraption limit nudges large builds toward Aeronautics.
  Pistons, bearings and gantries use this limit; Aeronautics uses the separate Simulated physics limit.
- [Deep Seas](create_submarine-server.toml): above `shapeMaxBlocks`, HYBRID skips shape analysis
  and uses CLASSIC depths. This caps analysis cost at the expense of shape bonuses. Reassess
  alongside `realisticMaxBlocks` if switching pressure models.

These limits were chosen by reasoning, not player-load measurements. Boot verification does not
establish balance or performance.
