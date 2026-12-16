# Tailcraft test plan — SUPERSEDED / COMPLETED (2026-12-15)

Status: **superseded by results and integration.** The test matrix below ran as
far as the Debian-only environment allowed; results and receipts are in
`research/tailcraft-test-2026-12-15.md`, live tests in commit `2831814`, and
the user approved integration after review. Tailcraft is now embedded in the
pack candidate (both sides) from source build
`/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar`
(sha256 `c6695c70…c466`, source HEAD `c00a0c7`, upstream RefinedChicken commit
`31328bf1…`); see the integration record. Remaining untested items are listed
in the test record (full client GUI join, lower-permission live denial,
client-without-JAR, LAN-open temporary address; Sable UDP auth is known not to
traverse Tailcraft's TCP-only tunnel).

## Setup
- Fresh isolated pair: new dedicated-server directory (from current
  server lineage, fresh world) + Tailcraft JAR; fresh client instance on
  the workstation with the same JAR. Test artifacts stay out of Git.
- Sample processes over time (helper cmdline/cwd/liveness, listening
  sockets, log mtimes, RAM), not just the mod's own messages.
- Record everything with `tools/receipt.py` into a dated research record.

## Matrix
1. **Dedicated server:** Done; helper ready; address in console;
   `config/tailcraft.json` `address` + `config/tailcraft/server.key`
   created; stable across restart; normal port still reachable.
2. **Operator discovery:** `/tailcraft address` + `/tc address` as
   level-4 op and console; denial at lower permission;
   `/tailcraft regenerate` + `confirm` (old address invalidated);
   `"enabled": false` behavior; missing/malformed config handling.
3. **Client GUI:** join via pasted `tc...` address (list ping + real
   connection); tunnel helper lifecycle/idle close; failure toast;
   single-player "Open to LAN" Tailcraft toggle, temporary address +
   chat [Copy]; address dies on world close; client without the JAR
   cannot use the address.
4. **End-to-end:** second client actually connects through the
   Tailcraft address (not just localhost); Sable UDP authentication
   result via tunnel; player appears from 127.0.0.1 (IP-ban caveat);
   online-mode=true + whitelist interaction; reconnect; leaked-address
   behavior.
5. **Resources:** helper memory over time; server/client startup and
   RAM deltas vs the 11 GiB host gate; interaction with Chunksmith LOD
   and Sable paths.
6. **Experimentally sourced decisions:** client JAR mandatory?;
   UDP through tunnel?; address persistence after key copy/move.
   Preference/product choices stay with the user.

## Known constraints to record honestly
- Two simultaneous clients on the 34 GB workstation at 14 GB heap each
  may not fit; sequential second-client connect is the fallback proof.
- Online-mode test needs a real account session; offline delegate
  logins cannot prove it — mark untested if blocked.
- Server boots need the runtime flock + MemAvailable gate (>=11 GiB);
  client joins run on the workstation via delegate.
