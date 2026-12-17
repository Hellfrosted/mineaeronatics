# MMT pack-check on current pack (2026-12-16, Debian only)

## Tool build (source, never release binaries)
- Source: `/home/debian/dev/minecraft-modding-tools` aligned to `origin/main`
  at `f3a5b169` ("app: bump Rune to b7b1a11b37 ...").
- Built with Java 25: `./mmt package` → passed (6.00 s).
- `build/distributions/mmt.jar`: 5,774,444 bytes, SHA-256
  `630f895086792742a47675210e6e42d22dfdb09d8ad75152759a87ae9b0ce596`.

## Input pack
Fresh pair built from HEAD `2fed6d9` with the documented private-input flow
(`stage-private-inputs.sh` → Pakku 1.5.0 export → `project-exports.py`):
- `/var/opencode-tmp/build-cur/client.mrpack` `1813cadc857cdf5e443ed8d8bbb8fb6d164d52aaae1ea8d5d365318cec268135`
- `/var/opencode-tmp/build-cur/server.mrpack` `b414032455872c8b5b0a6ca386b3e4b724f07b6af9aee4b6ede31bfd4ed91627`
  (byte-identical to the previously verified pair, so HEAD content == that pair)
- Before staging, the private input root was re-synced from tracked counterparts
  (47 files were stale/missing, including `Tailcraft-BSD-3-Clause.txt` and the
  Tailcraft mod JAR `c6695c70…c466` copied from the tailcraft workspace build).

## Command
```
systemd-run --user --unit=mmt-packcheck --collect --wait -- bash -c \
  'python3 tools/heavy-jvm.py -- java -jar .../mmt.jar pack-check \
     --pack /var/opencode-tmp/build-cur/server.mrpack --memory 8G'
```
(run under the 11 GiB gate; unit `mmt-packcheck.service`, 10min 39s,
CPU 44min 12s, memory peak 13.8G, exit 0. Log:
`/var/opencode-tmp/mmt-packcheck.log`; MMT receipt
`/home/debian/.mmt/packs/.runs/portable/2026-12-17T07-03-50.627009753Z-1f1776c4/result.json`.)

## Result: PASSED
- `pack-check: passed (637 seconds)` — W10 full candidate 0.1.0
  (modrinth-mrpack, Minecraft 1.21.1, neoforge 21.1.266, 602 files).
- `New world: opened` → `Same world, second start: opened` (world saved and
  reopened; no crash, no conflict error, no missing dependency).
- No error or warning lines; 28 note lines only:
  - 13 JARs declare narrower Minecraft/loader ranges (e.g.
    `DungeonsArise [1.21,1.21.1)`, `ballastmod neoforge <21.1.227`) but all
    were refuted by the loader actually loading them.
  - 10 pairs of JARs ship the same block/item look/drop files (only one copy
    used): Quark/FastItemFrames, create/create_mixed_casing (45 files), etc.
  - 430 block names are shared by blocks from two or more mods (e.g.
    "acacia drawer" another_furniture vs storagedelight; "accumulator"
    electroenergetics/sta/tfmg) — player-facing confusion, not a fault.
  - 21,600 block items "threw an error when a fake player placed them"
    (real player may differ); 1 block item is in no creative tab.

## Limits
- pack-check is a fresh throwaway world on its own server, not our runtime
  config and not gameplay proof; notes above are advisory, not failures.
- Fake-player placement is not a real player; the 21,600 count needs a real
  in-world repro before it means anything.
- MMT is a supplementary diagnostic; `tools/check.py` and fresh boots still
  own the pack's verification.

## start-check (2026-12-17, server side, current pair)

`start-check --pack .../server.mrpack --side server`: **failed (796 s)**,
597 passed, 4 failed, 1 clash of 602 jars. Triaged:

- `CarryOnAeroCompat-1.21.1-1.1.1.jar` FAILED: Redirector for
  `Vec3.distanceTo(Vec3)` in `PickupHandlerMixin` found 0 targets. Verified in
  the pinned jars: Carry On 2.2.6.13's `PickupHandler` uses
  `ServerPlayer.distanceToSqr(DDD)` instead. CarryOnAeroCompat 1.1.1 is the
  newest upstream release, so no fixed version exists. Public crash reports
  show the same InjectionError crashing on block interaction -> **removed from
  the pack (user approved)**.
- `VanillaBackport-neoforge-1.21.1-1.2.2.jar` CLASH (applies with only its
  required jars): `compat.jer.BiomeHelperMixin` invokes
  `Minecraft.getInstance()`, a client class absent on the dedicated side.
  Real server boots do not reproduce any vanillabackport mixin error (checked
  today's 033/035 logs), so this is a forced-target-load artifact of
  start-check, not a fault. `Delightful-Backport`, `GeophilicBackported` and
  `VanillaBackportXNET` failed only because they require VanillaBackport.
- No `carryonaerocompat`/`jeresources` mixin errors appear in real boots - the
  Carry On one only shows when `PickupHandler` loads (first pickup).

## mixin-check (Tailcraft, 2026-12-17)

`mixin-check --root /home/debian/.t3/projects/tailcraft`: **passed (28.28 s)**
- 6 mixins, all applied by Mixin to 6 target classes.
- Receipt: `/home/debian/.t3/projects/tailcraft/.runs/portable/2026-12-17T08-30-13.909870103Z-6475cc67/result.json`.

## ModPackToolKit static scan (2026-12-17)

- Source `/home/debian/dev/modpack-toolkit` at origin/main `3be114c`; CLI-only
  build (`CGO_ENABLED=0 go build -tags cli_only`): `build/modpacktoolkit`
  12,968,450 B, SHA-256
  `2d1c5aee5e8f697c4ee7b4f51b97ff246744b097dc99dd2d16b12fe4685026c6`,
  version 0.1.0.
- `scan /var/opencode-tmp/build-cur/client.mrpack`: exit 0, **651 mods
  scanned, 0 errors, 1 warning, 4 notes**:
  - WARN duplicate-file (magiclib_core): same file name listed twice with
    identical content claim; the archive holds exactly one
    `overrides/mods/MagicLib-…stable.jar` entry (sha1 34f89852…), so this is
    a tool-side quirk, not a shipped duplicate.
  - INFO unreferenced: alternate_current, magiclib_minecraft_api,
    mineaero_core, tailcraft — standalone/embedded by design.
- Full report: `/var/opencode-tmp/mpk-scan.md` (+ `.json`).

## data-check (mineaero-core, 2026-12-17)

Unsupported on this loader in MMT `f3a5b169`: "data-check reads the game's
data on Fabric only for now; this is a neoforge build. mixin-check and
ui-check work here." Exit 1 is the tool's limitation, not a mod finding.
mineaero-core receipt:
`/home/debian/.t3/projects/mineaeronatics/mineaero-core/.runs/portable/2026-12-17T08-38-55.660919810Z-b16c4b31/result.json`.
