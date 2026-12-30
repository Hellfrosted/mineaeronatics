# Side-specific configuration references

Tracked configuration references that apply to one side only (for example `client/`). To change
one:

1. Update the file at its game-relative path under `side-overrides/client/` or
   `side-overrides/server/`.
2. Mirror it to the matching `.pakku/` build input.
3. Update its line in [pakku/full-source/overrides.sha256](../pakku/full-source/overrides.sha256).
4. Verify with [validate-pack.py](../tools/validate-pack.py).

Shared defaults live in [defaultconfigs](../defaultconfigs/README.md).
