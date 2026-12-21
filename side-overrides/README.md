# Side-specific configuration references

For export, stage reviewed files at their game-relative paths in the private Pakku inputs for the
intended side, add their hashes to `pakku/full-source/overrides.sha256`, and verify with
[validate-pack.py](../AGENTS.md#validate-pack.py). [Build pipeline](../AGENTS.md#snapshots-and-the-pipeline)
· [Distribution gate](../AGENTS.md#distribution-gate)
