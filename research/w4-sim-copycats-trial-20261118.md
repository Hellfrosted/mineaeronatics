# W4: Simulated Copycats 1.3.2 trial

Independent trial of [Simulated Copycats 1.3.2 / 6zbD44Qe](https://modrinth.com/mod/simulated-copycats/version/6zbD44Qe), run on the frozen pack at `5d26a5229a64aa7f97fbe9cf0851feb87b161f8d`. No other add-on, no Create Deco, no combined trial, no promotion. The W5 server archive still matches the pack manifest (`git diff 7aae49f..5d26a52 -- pack/` is empty), and the candidate was added only to a disposable overlay under `run/w4-sim-copycats-20261118/`.

## Artifact and dependencies

Official file `sim_copycats-1.3.2.jar` is 388 184 bytes, SHA-512 `ee11cfd6f3616effd4dc2ec5c5cb3532e4f5155eb0684c07976ca11bfc673e7844b3834360d389db74e225cff4934f5ab0bb550f09adcfb39726e98ce889689c`, SHA-1 `5191a4741acb58199f7bdb6f162c5fab6abb287f`, matching the Modrinth API. Changelog is one line: "updated to latest aeronautics and sable versions"; the GitHub repo has no releases, only commit `c0adc766ff` with the same message.

Jar-declared dependencies are all `BOTH` sides and fit the frozen pack: NeoForge `[21.1.228,)` vs 21.1.266, Create `[6.0.10,6.1.0)` vs 6.0.10, Sable and Aeronautics `[1.1.0,3.0.0)` vs 2.0.6 / 1.3.2, Copycats+ any vs 3.0.11. The JAR declares `ordering="AFTER"` for Sable, Aeronautics, and Copycats+. The jar has no mixins and its license field says "All Rights Reserved" while Modrinth says GPL-3.0-or-later — a release-rights question, not a technical one.

Proposed pin (staged in the overlay, **not** added to `pack/`):

```toml
name = "Simulated Copycats"
filename = "sim_copycats-1.3.2.jar"
side = "both"

[download]
url = "https://cdn.modrinth.com/data/NYBH9vVY/versions/6zbD44Qe/sim_copycats-1.3.2.jar"
hash-format = "sha512"
hash = "ee11cfd6f3616effd4dc2ec5c5cb3532e4f5155eb0684c07976ca11bfc673e7844b3834360d389db74e225cff4934f5ab0bb550f09adcfb39726e98ce889689c"

[update]
[update.modrinth]
mod-id = "NYBH9vVY"
version = "6zbD44Qe"
```

## Upstream discussion

Nine issues; all were listed, and the crash/compat-relevant ones were read in full. [#1](https://github.com/multyfora/sim-copycats/issues/1) (closed, fixed 1.1.5) documented a symptom checked again on 1.3.2: a dedicated server logging `Unknown registry key ... sim_copycats:sticky_copycat_slab` and failing slab/stairs recipes. [#5](https://github.com/multyfora/sim-copycats/issues/5) (closed) was a module export clash with Create Envelope Bridge, fixed by the 1.3.1 package rename to `net.multyfora.simcopycats`. [#6](https://github.com/multyfora/sim-copycats/issues/6) and [#7](https://github.com/multyfora/sim-copycats/issues/7) are design/feature outcomes; [#3](https://github.com/multyfora/sim-copycats/issues/3) (heavy/levitite hardness) is open balance feedback. [#2/#4/#8/#9](https://github.com/multyfora/sim-copycats/issues) are feature requests or closed questions; their bodies were not fetched because the GitHub quota ran out, but none are crash reports.

## Pack, inventory and runtime

`tools/check-pack.py` passes on the frozen worktree: `Pack index OK: 172 files`. Inventory re-validation against `pack/mods/*.pw.toml` by SHA-512: client 139 present / 138 pinned, server 110 / 109, with exactly one extra file on each side (the candidate) and zero missing or mismatched. The client copy was made with `cp -a --reflink=auto` from the verified W5 instance, not hardlinks; no saves or logs were carried over.

Both smoke tests ran under the shared runtime lock on this machine, loopback only, fresh world, no join. Server PID 227502 reached `Done (8.866s)`, stopped with exit code 0, and left port 25640 free. Client PID 228235 under Xvfb `:0` reached `Sound engine started`, built the 4096×4096 block atlas, listed `mod/sim_copycats` in the resource reload, and ModernFix reported `Game took 48.619 seconds to start`; 13 Sodium lines show `BCCopycatBlockColor` installed for every base family.

Registry probes were server-side only: `setblock`/`execute if block` at fixed coordinates returned `Changed the block at …` and `Test passed` for `sticky_copycat`, `sticky_copycat_slab`, `sticky_copycat_stairs`, `envelope_copycat` and `levitite_copycat`; `give` and `recipe give` for the sticky family and envelope resolved to `No player was found` rather than unknown-id errors. The #1 symptom did not reproduce: zero `Unknown registry key` lines and zero recipe parse failures. All four server ERROR lines (C2ME `RuntimeDistCleaner`, AllTheLeaks, `fabric:overlays`) and the eight client ERROR lines also appear in the W5 baseline logs, so these diagnostics were not new to the candidate overlay.

## Disposition

Technical pass for candidate scope: exact artifact, sides and dependency ordering, pack validation, both inventories, clean server boot with registry proof, and asset-loaded client with block registration. This qualifies the candidate as combined-trial input, per `docs/pack-catalog-and-work-orders.md`.

Defer from the private playtest baseline. Console placement is not a player interaction or assembly test. Sable mass and handling, gameplay balance (#3), multiplayer, and authenticated joins were not tested. If the candidate is reconsidered, verify combined startup before integrating the pin. Review the license discrepancy separately before release.

Evidence, commands, hashes, probe transcripts and logs: `run/w4-sim-copycats-20261118/` (`EVIDENCE.md`, `results.json`, `server-console.log`, `client/logs/latest.log`). Runtime lock released; no residual Java or Xvfb processes, ports free.
