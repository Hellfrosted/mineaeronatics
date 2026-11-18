# Generator Accelerator 2 trial

Added at the pack owner's explicit request on 2026-11-17 after a review advised against adding it. This is **not** validation that it improves the current pack or preserves its worlds. Keep tested copies of every world before installing; the project describes its code as alpha. The first comparison belongs in a fresh throwaway world, not a production save.

## Exact artifact and rights

- Version: NeoForge 1.21.1 `2.0.21`, build `259`, release tag [v2.0.21.1](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/releases/tag/v2.0.21.1), published 2026-11-10. Do not substitute the moving `dev/1.21.1/2.0` branch.
- Packwiz reference: `pack/mods/generatoraccelerator2.pw.toml`, publisher GitHub release URL, side `both`. No JAR is committed.
- SHA-256: `b007fd6bad28580b0f9958909997166abb336c995102f77ba3c416863fb1e638`.
- SHA-512: `4c120b0af5f2f3d138075166b0dbe180563b0ded00c8149f3400df9a91b10e4472673e5cfad01a40f6dcd60eed263b519b69af726d209bc3e849a27d051e6c10`, size 4,020,858 bytes.
- Declared requirements: Minecraft `[1.21.1,1.21.2)`, NeoForge `[21.1,)`, Java `[21,)`; client and server. Pack pins are Minecraft 1.21.1, NeoForge 21.1.266 and Java 21. The artifact declares NeoForge 21.1.262 in its build metadata; compatibility with the pack's loader was covered by the unmodified-server smoke test below; the client has not been runtime-tested.
- GPLv3? No: **PolyForm Shield 1.0.0**, `LICENSE.txt` in the release repository. Read its non-compete terms before offered-to-the-public or competing distribution. This reference-only private development change does not assert permission to mirror the mod. No Modrinth pin was found, and the checked CurseForge page returned 403; those were not evidence of third-party CurseForge redistribution permission.
- Builder support is an allowlist for this one release and its two verified file hashes/size, not permission for arbitrary GitHub URLs. `tools/build-pack.py` downloads publisher bytes during a build, follows only HTTPS redirects to `github.com` or `release-assets.githubusercontent.com`, reconstructs the reference, and embeds no JAR. A public Modrinth upload still needs its own platform/host acceptance and distribution review.

## What the release source actually does

Tag `v2.0.21.1` contains 731 common/NeoForge source files (including test sources); this was a targeted review, not a formal proof that the full terrain system is identical to vanilla. It contains mixins, noise/density compilation, aquifer and surface processing, carver/feature paths, structure template loading, parallel lighting and chunk-I/O changes, plus optional OpenCL terrain/biome generation.

`common/src/main/java/dev/denismasterherobrine/generatoraccelerator2/compat/Takeover.java` cancels selected foreign mixins through MixinSquared when `takeOver = true` (its default). Named C2ME paths include DFC, native noise math, aquifer, structure-weight sampling, surface rules, ore/predicate optimizations and rewritten chunk I/O. ModernFix surface-rule and several worldgen/cache paths and Lithium's `chunk.serialization.PalettedContainerMixin` overlap. Their other mods/chunk schedulers are intended to remain.

This is **not** evidence that an entire optimizer is removed, that C2ME/Lithium/ModernFix should all be removed when GA2 is added, or that an additive speedup is automatic. Likewise, Aether/Deep Aether/Aeronautics structures are not proven incompatible: no specific adapters for them were confirmed, which means they need testing, not an invented crash conclusion.

## Trial settings

Partial, source-checked configuration is indexed under `pack/config/generatoraccelerator2/`:

- `compat.toml`: `takeOver = false`, retaining the established performance mods' paths while GA2 stands down where they overlap. This sacrifices overlap performance to isolate the first comparison. Flipping to true is a separate experiment, not an automatic upgrade.
- `compat.toml`: `worldgenWarnings = "all"` preserves the generation diagnostics rather than the release default `hidden`. The code says `takeOver` is read from the file before configs load, so restart after changing it.
- `gpu.toml`: `[gpu] enabled = false`, `biomes = false`; compare CPU first and impose no OpenCL-device requirement on a headless server. This enables no claimed GPU gain.

These files are ordinary global config overrides shipped in both archives; they are not NeoForge `defaultconfigs/*-server.toml`. Existing worlds and already-generated configuration files must be independently backed up and reconciled. The unmodified merged archive's server loaded these partial settings without an error. During a disposable fresh-world boot, `takeOver = false` remained in `config/generatoraccelerator2/compat.toml` and `enabled = false`/`biomes = false` remained in `gpu.toml`; GA2 reported overlapping features disabled rather than taking over C2ME/Lithium/ModernFix. No complete existing-world or every-default-partial-configuration proof is implied. Preserve backups and reconcile configuration on existing worlds.

Open choices for later measured trials: whether `takeOver = true` is beneficial without breaking Tectonic 3.0.28/C2ME 0.4.0-alpha.0.124/ModernFix 5.27.27/Lithium 0.15.4; and whether an available GPU's `precision = auto`, despite the error-bound/fallback explanation in `GpuConfig.java`, is effective and stable for this pack.

## First smoke test — merged 2026-11-17 snapshot (6e9d8ca + GA2)

An isolated fresh server installed from the originally merged `server.mrpack` (99 references, SHA-256 `4b3d6835b053c20827b7d61ef1da2c379b03fb5cc070f8d8b51dd374613f483a`) successfully generated a disposable world, loaded dimensions including the Aether, and reached `Done (14.878s)!`. It had the intended 99 mods including the exact pinned GA2 JAR, CPU settings and `takeOver = false`. GA2 reported partially overlapping hooks disabled and kept compatibility with Tectonic/other present transform authors. This boots the server combination; it does **not** establish meaningful generation performance, save equivalence, multiplayer, client startup, or absence of regressions.

## Remaining evidence before keeping the trial

Client boot/join, multiplayer and performance have not been tested. Startup cannot establish terrain or behavior equivalence.

1. Install the merged client and server separately; that first server is complete, but confirm client configuration, `/ga2 compat report`, GPU status and errors. Inspect the GA2-free comparison set separately because unrelated AllTheLeaks/other logs were present in this merged trial.
2. Compare a fresh same-seed set, with and without GA2, holding loaders, configs and seeds fixed. Check terrain, caves/aquifers, structures, the Aether and Deep Aether, biome output and saved chunks. Record any expected vanilla-equivalence differences separately from regressions.
3. Exercise actual Aeronautics vehicles/contraptions, chunk load/unload/revisit, dimension travel and world restart. Test sparse-structure behavior and representative structure loot/interaction.
4. Benchmark CPU pregen and chunk streaming, memory and Spark sampling in controlled fresh and saved worlds. Include ordinary client generation/flight and a server with representative players; no measured speedup is claimed yet.
5. Test 10–15 players, a real GPU, shaders and visual playable-area/render reach separately. No observable shader improvement is implied.
6. If adding takeover or GPU, repeat comparisons for those individual switches; do not attribute or blame GA2 for a simultaneous unrelated pack change.

Passing packwiz build and unit tests means the reference and configs are deliverable, not that GA2 is safe for an existing world. If fresh-world differences, modpack-specific regressions, or no measurable worthwhile benefit appear, **remove the trial rather than silently accepting the overlap**.

## Source and issue links

- [Source at the exact release tag](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/tree/v2.0.21.1)
- [#76 Lithium/ModernFix report](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/76) was open at the time checked and concerned older 2.0.20.255; tagged takeover does contain Lithium/ModernFix rules, so this is not a verified current crash confirmation.
- [#93 ByePregen](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/93) and [#100 Chunky on Forge 1.20.1](https://github.com/DenisMasterHerobrine/GeneratorAccelerator/issues/100) do not match this pack. They are not counted as this NeoForge pack's blockers.

No other mod's implementation was reviewed as part of this change; previous broad statements of code-level approval for the existing mod set are unsupported by this record.
