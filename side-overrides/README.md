# Side-specific configuration references

Tracked configuration references that apply to one side only (for example `client/`). To change
one, update the file at its game-relative path under `side-overrides/client/` or
`side-overrides/server/`, mirror it to the matching `.pakku/` build input, update its line in
[pakku/full-source/overrides.sha256](../pakku/full-source/overrides.sha256), and verify with
[validate-pack.py](../tools/validate-pack.py). Shared defaults live in
[defaultconfigs](../defaultconfigs/README.md).
