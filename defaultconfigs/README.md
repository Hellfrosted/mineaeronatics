# Pack server defaults

Keep only changed keys in these partial NeoForge defaults. They apply on both sides; stage matching private Pakku inputs and refresh checksums. Use side-specific overrides only for intentional differences. [Build guide](../AGENTS.md#snapshots-and-the-pipeline)

- [Create](create-server.toml): the lower contraption limit nudges large builds toward Aeronautics. Pistons, bearings and gantries use this limit; Aeronautics uses the separate Simulated physics limit.
- [Deep Seas](create_submarine-server.toml): above `shapeMaxBlocks`, HYBRID skips shape analysis and uses CLASSIC depths. This caps analysis cost at the expense of shape bonuses. Reassess alongside `realisticMaxBlocks` if switching pressure models.

These limits were chosen by reasoning, not player-load measurements. Boot verification does not establish balance or performance.
