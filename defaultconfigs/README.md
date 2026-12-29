# Pack server defaults

These are partial NeoForge defaults containing only changed keys, applied on both sides. To
change one, update the tracked reference here, mirror it to the matching
`.pakku/overrides/defaultconfigs/` build input, update its line in
[pakku/full-source/overrides.sha256](../pakku/full-source/overrides.sha256), and run
[validate-pack.py](../tools/validate-pack.py). Use side-specific overrides only for intentional
differences: see [side-overrides](../side-overrides/README.md) and the
[repository checks](../README.md#repository-and-checks).

- [Create](create-server.toml): the lower contraption limit nudges large builds toward Aeronautics.
  Pistons, bearings and gantries use this limit; Aeronautics uses the separate Simulated physics limit.
- [Deep Seas](create_submarine-server.toml): above `shapeMaxBlocks`, HYBRID skips shape analysis
  and uses CLASSIC depths. This caps analysis cost at the expense of shape bonuses. Reassess
  alongside `realisticMaxBlocks` if switching pressure models.

These limits were chosen by reasoning, not player-load measurements. Boot verification does not
establish balance or performance.
