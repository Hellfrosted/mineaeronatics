# Optional macOS client mods — 2026-12-16 (user request)

Status: pins, candidate pair, server ZIP, archive checks, fence, and fresh + restart dedicated boots complete on top of `6c9f7b3` (train consolidation plus client perf cuts). macOS client behavior not testable on this Linux host. No publication approval; distribution gate remains blocked. Local artifacts are under `/var/opencode-tmp/macos-optional-20261216/`, outside Git.

## Decision and pins

User requested adding two Modrinth mods as optional for macOS players: GLA and Slipstream. Both are pinned on the `CLIENT` side only with `update_strategy: NONE` and no required dependencies. The Pakku/Modrinth pack format has no per-file `optional` flag: each file's `env` is `required` or `unsupported` per side. They therefore ship in the client archive (the only way to deliver them through this pack) and are self-gating off macOS; users may delete either JAR if desired. Windows/Linux behavior is inert by code inspection:

- **GLA** is a NeoForge early-window/OpenGL bootstrapper for Apple Silicon macOS 15.4+. `GlaLoader.load()` returns immediately when `os.name` is not Mac or `os.arch` is not `aarch64`, before touching `libgla.dylib`.
- **Slipstream** replaces frame presentation with the macOS compositor. `GlPresentation`/`GlPresenter` fail closed off macOS; the window/render mixins fall through to vanilla swap/present behavior. It still loads its mixin config on all client platforms.

| Mod | Project ID | Version (version ID) | File | License | Notes |
| --- | --- | --- | --- | --- | --- |
| GLA | `I8Eiesvj` | `1.2.0` (`3y0lo8dU`) | `gla-1.2.0.jar` | LicenseRef-All-Rights-Reserved (JAR `fabric.mod.json` also says All Rights Reserved) | Apple Silicon macOS 15.4+; early window/OpenGL layer |
| Slipstream | `XDGYMuZ6` | `0.2.0` (`cWsuowVF`) | `slipstream-1.21.1-neoforge-0.2.0.jar` | MIT | macOS compositor frame presentation; optional `MTL_HUD_ENABLED` env var; no config |

Exact URLs, SHA-512 and SHA-1 values are in `pakku/full-source/pakku-lock.json`:

- GLA: `https://cdn.modrinth.com/data/I8Eiesvj/versions/3y0lo8dU/gla-1.2.0.jar`, 4,203,582 bytes, sha512 `d13573c33a5aad2d1c8d6bf81cd70c4ecbe1be0e3d7488a284dcd49ec745850c1164e9220550115748b844ff9ce3c2f982d95e564383087de06112f0127e7e75`.
- Slipstream: `https://cdn.modrinth.com/data/XDGYMuZ6/versions/cWsuowVF/slipstream-1.21.1-neoforge-0.2.0.jar`, 198,846 bytes, sha512 `fccf1d715168c8311b16d4110114ce7f957a22f3a6afa77ab743e7b0735619df423b0f47968003485de766c23f78009b569e73066043c3edd00071331006c215`.

Inputs changed on base `6c9f7b3`: `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, `research/candidate-trials/build_mod_registry.py` (direct-add provenance in `DIRECT_FILES`), and the regenerated `research/mod-registry.csv` / `research/pack-mods.csv`. No override or config change.

## Verification

- `python3 tools/validate-pack.py`: `export pins and override checksums valid`.
- Fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py --self-test && /home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py`): exit 0; self-test passed, Ruff passed, export pins/checksums valid, CSV schemas valid (5 files), Pakku metadata, 61 unit tests OK. Receipt: `fence.receipt`.
- Pair build (`JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 bash tools/build-pakku.sh /var/opencode-tmp/macos-optional-20261216/private-clean3 /home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/macos-optional-20261216/pair3`): exit 0. Private inputs were reconstructed from HEAD `6c9f7b3` `overrides.sha256` (280 paths) in `private-clean3` because the shared private directory was concurrently updated by the perf-cuts side chat. `client.mrpack` 644 mods, 48,461,915 bytes, sha256 `a9c76be67611aae27edccc98b482167702d2edcc18325fd5a5d6b4582bf5acb0`; `server.mrpack` 600 mods, 48,438,353 bytes, sha256 `2f0cb9364ed39b57e967fdbda0d1140c5c914e6878e2a2437247acf66f2bf4de`. Pair contains Train Parts 0.7.0, none of the seven train-consolidation removals, and none of the four perf-cut removals (Rechiseled, Handcrafted, Create Food, ExtraDelight).
- Server ZIP (`python3 tools/build-server-zip.py --source pair3/server.mrpack --output /var/opencode-tmp/macos-optional-20261216/server3.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`): 604 server mods, 1011 entries, 1737.1 MB, sha256 `63b1e341c9eb185a0e7de0b5c1f432277a24f740da5e316394ada712278016e5`. Byte-identical to the perf-cuts server ZIP already booted on the base snapshot. ZIP contains neither GLA nor Slipstream.
- Archive inspection: GLA and Slipstream appear only in `client.mrpack` with `env.client=required`, `env.server=unsupported` and matching sha512 values; `server.mrpack` contains neither JAR.
- Fresh dedicated boot (launched under `tools/heavy-jvm.py` in a detached `systemd-run --user` unit because earlier attempts were cut short by T3 server restarts; 11,780,056 kB available at launch): `Done (90.138s)` at 21:18:01Z; Tailcraft ready 21:18:13Z; TCP+UDP 25565 listening; `save-all flush` then `stop` exit 0 at 21:18:25Z with all dimensions saved. State check confirmed neither GLA nor Slipstream in server mods, all train/perf removals absent, and Create Train Parts 0.7.0 + Steam 'n' Rails + Loconautics present. Receipt: `fresh3-boot.receipt`.
- Restart dedicated boot (same `server3-run`, existing world persisted; `tools/heavy-jvm.py` in detached `systemd-run --user` unit; 12,634,392 kB available at launch): `Done (33.516s)` at 21:22:23Z; Tailcraft ready 21:22:33Z; TCP+UDP 25565 listening; world persisted with `world/level.dat`; `save-all flush` then `stop` exit 0 at 21:22:41Z; neither GLA nor Slipstream present. Receipt: `restart3-boot.receipt`.

## Untested / limits

- No macOS client launch or rendering test was possible on this Linux host; GLA/Slipstream macOS behavior and performance are unverified.
- The byte-identical perf-cuts server ZIP also passed fresh and restart boots on `6c9f7b3`.
- Publication/distribution gate remains blocked; GLA's All Rights Reserved notice and Slipstream's MIT notice must be included in any future distribution review.
