# SEAM=client — deliberate-config audit notes

Scope (owned tracked files at HEAD `3fac329`, baseline in `/tmp/config-audit/baseline-head.txt`):

- `side-overrides/client/options.txt`
- `side-overrides/client/config/epicfight-client.toml`
- `side-overrides/client/config/immediatelyfast.json`
- `side-overrides/client/config/rocketnautics-client.toml`

Read-only work only: no tracked file edited, no JVM/Minecraft launch. Outputs written:
`/tmp/config-audit/parts/client.json` (validated with `python3 -m json.tool`) and this file.

Result: 4 files, 5 `tweaks` rows — 4 deliberate pack decisions and 1 `no-op` row
(Epic Fight `ingame.camera.zoom`, a generated-default range clamp). Key counts:
options.txt 1, epicfight-client.toml 48, immediatelyfast.json 20, rocketnautics-client.toml 11.
No stale or dead keys in any of the four files at HEAD.

## Exact pins used (confirmed against `pakku/full-source/pakku-lock.json`)

| file | mod (modId) | lock project / Modrinth id | pinned file | sha512 (prefix) |
|---|---|---|---|---|
| `options.txt` | Minecraft 1.21.1 + NeoForge 21.1.266 | — | vanilla client 1.21.1 (options `version:3955`) | — |
| `config/epicfight-client.toml` | Epic Fight (`epicfight`) | `epic-fight` / `vu3NZ5Ma` version `8HHhJt6i` | `epic-fight-21.17.3.1-mc1.21.1-neoforge.jar` | `d39c1d4a2198e7f2080cdc98…` |
| `config/immediatelyfast.json` | ImmediatelyFast (`immediatelyfast`) | `immediatelyfast` / `5ZwdcRci` version `EJzmEPZV` | `ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar` | `c115cad7b060373fc597aae0…` |
| `config/rocketnautics-client.toml` | Create: Cosmonautics (`rocketnautics`) | `create-cosmonatics` / `micg1iTH` version `ra9FEsE4` | `cosmonautics-26.12.310.jar` | `e35013f491e7ebd32ae4cb0f…` |

Commands:

```
cd /home/debian/.t3/projects/mineaeronatics
python3 - <<'PY'   # enumerate lock pins
import json
lock=json.load(open('pakku/full-source/pakku-lock.json'))
for p in lock['projects']:
    s=json.dumps(p).lower()
    if any(t in s for t in ['epicfight','immediatelyfast','cosmonaut','rocketnautic']):
        print(p['slug'],p['name'],p['id'],p['side'],[ (f['file_name'],f['hashes']['sha512'][:20]) for f in p['files']])
PY
SHA=$(sha512sum <jar> | cut -c1-129)   # compared with the lock value above
```

`run/candidate-intake/artifacts/` holds only `cosmonautics-26.08.307.jar` (stale vs pin)
and `epic-fight-21.17.3.1-mc1.21.1-neoforge.jar` (matches lock); there is **no**
ImmediatelyFast jar there. Defaults were therefore read from the exact pinned JARs
located elsewhere on the machine and verified by SHA-512 against the lock:

```
/var/opencode-tmp/ntgl-fix-baseline-20261218/srv/mods/cosmonautics-26.12.310.jar   # e35013f491e7ebd32ae4cb0f…
/var/opencode-tmp/ntgl-fix-baseline-20261218/srv/mods/epic-fight-21.17.3.1-mc1.21.1-neoforge.jar  # d39c1d4a2198e7f2080cdc98…
/home/debian/.mmt/packs/client/caae0881/mods/ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar            # c115cad7b060373fc597aae0…
```

## 1. `side-overrides/client/options.txt` — 1 key, 1 tweak

Shipped file: `guiScale:3` (11 bytes), sha256
`21afc39675c7aa19a59547e7752e77c102a5f1307643376d1f4404e7ded1cdab`, matching
`pakku/full-source/overrides.sha256:1` (`.pakku/client-overrides/options.txt`) and
`overrides/options.txt` inside the latest built client MRPACK:

```
python3 - <<'PY'
import zipfile,hashlib
z=zipfile.ZipFile('/var/opencode-tmp/smartbounds-20261218/pair2/client.mrpack')
for n in z.namelist():
    if 'options' in n: print(n, len(z.read(n)), hashlib.sha256(z.read(n)).hexdigest()[:16])
PY
# overrides/options.txt 11 21afc39675c7aa19
```

Default (vanilla 1.21.1) = `guiScale:0`, i.e. "Auto":

- bytecode: `javap -p -c net/minecraft/client/Options.class` from
  `/var/opencode-tmp/perf-bench-20261216/baseline-fresh/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar`
  → `options.guiScale` `OptionInstance` built with `ClampingLazyMaxIntRange(0, …, 2147483646)` and default `iconst_0`.
- boot-generated: `/var/opencode-tmp/client-test-029/options.txt:20` and
  `/var/opencode-tmp/perf-bench-20261216/baseline-fresh/options.txt:20` both `guiScale:0`
  (`version:3955`).

Why (recorded): commits `31e1359` ("feat(config): ship client defaults - GUI scale 3,
BBE shade=sodium scheduler=smart") and `1b28abc` (PR #12, "config audit fixes … client
defaults"); correction note in
`research/archive/audits-2026-12.md#correction-2026-12-14-post-audit-client-defaults`
("A shipped `side-overrides/client/options.txt` (`guiScale:3`) was added at the same
time; it is not a mod config and does not affect mod counts"). Recorded side effect:
`research/archive/dec-2026-audits.md` (W-37, "Pack state and verification") — "Shader is
disabled by default: `side-overrides/client/options.txt` contains only `guiScale:3` (no
`shaderPack` selection)". **No record explains why 3 specifically.**

Open questions / risks:

- Whole-file replacement of the vanilla options file, not a key merge. On a fresh install
  every other client option falls back to the game default, and a player's existing
  options.txt is replaced if the installer copies `overrides/` (in-place Prism updates are
  recorded as unverified in AGENTS.md).
- No repo evidence of a client launch with `guiScale:3` applied. `client-test-029/options.txt`
  (2026-12-14 20:19) and `perf-bench-20261216/baseline-fresh|baseline-client/options.txt`
  (2026-12-16) are game-generated with `guiScale:0`, even though `baseline-fresh` has the
  pack's `config/immediatelyfast.json` applied byte-identically. Confirm the shipped scale
  actually takes effect in W-07 client smoke.

## 2. `side-overrides/client/config/epicfight-client.toml` — 48 keys, 1 deliberate tweak (+1 no-op row)

Default extraction (`javap` of the pinned jar):

```
unzip -o -q epic-fight-21.17.3.1-mc1.21.1-neoforge.jar 'yesman/epicfight/config/ClientConfig.class'
javap -p -c yesman/epicfight/config/ClientConfig.class        # static{} = ModConfigSpec builder
javap -v yesman/epicfight/config/ClientConfig.class | awk '/^BootstrapMethods:/,0'   # map InvokeDynamic #95..#107 -> lambda$static$0..#12
javap -p -c yesman/epicfight/config/ClientConfig.class | sed -n '2110,2185p'        # lambda bodies: $0..$3 = true, $4,$5 = false, $6..$11 = true, $12 = false
```

Key-by-key result: every one of the 48 keys equals the spec default except
`ingame.enable_cosmetics` (spec
`BUILDER.define("ingame.enable_cosmetics", lambda$static$9)` → `Boolean.TRUE`; pack `false`).
Enums match (`health_bar_show_option=HURT`, `mine_block_guide_option=CROSSHAIR`,
`key_conflict_resolve_scope=INTERACTION`, `preference_work=ADAPTIVE`,
`camera_perspective_toggle_mode=VANILLA`, `camera.camera_mode=ON_AIMING`), ints/doubles
match their `defineInRange` defaults, the two `*_preferred_items` lists are empty lists
(default `Lists.newArrayList()`), and the three login fields are `""`/`""`/`NULL`
(defaults).

Cross-check with the game-generated file of the same pinned jar (written before the
override existed):

```
diff -u /var/opencode-tmp/client-test-029/config/epicfight-client.toml side-overrides/client/config/epicfight-client.toml
-	enable_cosmetics = true
+	enable_cosmetics = false
```

No other line differs → 95 lines, sha256
`3083e89d8dced302adf86181fb457a034cf1e96018515c82a049cb3f578a2afc`, `validate-pack.py` OK.

Two rows:

1. `ingame.enable_cosmetics` `true → false` — W-71 owner decision 2026-12-18
   (repo `research/archive/dec-2026-audits.md#epic-fight-client-config-2026-12-18`,
   `docs/work-order.md` W-71, commit `a65d4a5`, notice bullet "Epic Fight client config").
   `EpicSkins.initEpicSkins` skips the `https://epic-fight.com` request (60,000 ms connect
   timeout, logs `ERROR Failed at connecting Epic Fight web server`); cost is patron
   cosmetics only.
2. `ingame.camera.zoom` `3 → 6` — **no-op**, not a pack decision. The spec declares
   `defineInRange("ingame.camera.zoom", 3, 6, 10)`; the in-file comment says
   `# Default: 3` / `# Range: 6 ~ 10`, and NeoForge writes the range-clamped 6 into the
   generated file. Listed so the audit shows every shipped value that differs from the
   declared default; `change_type: no-op`, verification `boot-verified`.

Unverified: the skipped request itself (W-71 stays open — "client smoke still pending").

## 3. `side-overrides/client/config/immediatelyfast.json` — 20 keys, 1 tweak

Default extraction from the pinned jar:

```
unzip -o -q ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar 'net/raphimc/immediatelyfast/feature/core/*' 'net/raphimc/immediatelyfast/ImmediatelyFast.class'
javap -p -c net/raphimc/immediatelyfast/feature/core/ImmediatelyFastConfig.class   # constructor defaults
```

Constructor defaults: `font_atlas_resizing/map_atlas_generation/hud_batching/fast_text_lookup/fast_buffer_upload = true`,
`dont_add_info_into_debug_hud = false`, all four `experimental_* = false`
(`iconst_0`), all six `debug_only_* = false`, plus the four `*_INFO` header strings.
The shipped 20 keys match all of that except `experimental_screen_batching = true`.
Generated copy in `client-test-029/config/immediatelyfast.json` is identical apart from a
trailing newline (the mod rewrites the file with Gson pretty printing).

Why: enabled in `963ecdc` ("Apply optimization candidates and verify GA2", the commit that
first added the file); the 2026-12-14 audit
(`research/archive/audits-2026-12.md`, client-overrides table) recorded the value as
"matches PTFE guide's suggestion; default not extracted" — that default gap is now closed
by the `javap` above. `Earlier warning row` in
`research/archive/snapshots-2026-12.md:340` records `map_atlas_generation: true` as
ImmediatelyFast's own key, harmless without Map Atlases.

Implementation note: `ImmediatelyFast.earlyInit()` logs "Screen Batching is enabled but HUD
Batching is disabled. Disabling Screen Batching." and sets the flag false when
`hud_batching` is false. The shipped file keeps `hud_batching = true`, so the enabled value
is consistent. The mod loads `config/immediatelyfast.json` with Gson into
`ImmediatelyFastConfig` (falling back to a fresh instance with constructor defaults on
failure).

## 4. `side-overrides/client/config/rocketnautics-client.toml` — 11 keys, 1 tweak

```
unzip -o -q cosmonautics-26.12.310.jar 'dev/devce/rocketnautics/RocketConfig*' 'META-INF/neoforge.mods.toml'
javap -p -c 'dev/devce/rocketnautics/RocketConfig$Client.class'     # all define()/defineInRange() defaults
javap -v dev/devce/rocketnautics/RocketConfig.class | awk '/^BootstrapMethods:/,0'
```

File name: modId is `rocketnautics` (`META-INF/neoforge.mods.toml`), and
`RocketConfig.CLIENT_SPEC` is registered through `ModContainer.registerConfig` without an
explicit file name, so NeoForge's `<modid>-client.toml` convention produces
`rocketnautics-client.toml` — the staged name is correct.

Spec defaults in the pinned 26.12.310: `hasShownWorldBorderWarning` **false**,
`shakeIntensity 0.5`, `shakeRadius 8.0`, `enableDynamicRenderDistance true`,
`enableCustomSky false`, `enablePlumeMerging true`, `plumeMergeRadius 4.0`,
`showDebugOverlay false`, `planetRenderMaximumScale 100`,
`orbitPredictionAngularThreshold 4.0`, `orbitPredictionSteps 1000`. Every shipped value
matches except `hasShownWorldBorderWarning = true`. Same cross-check:

```
diff -u /var/opencode-tmp/client-test-029/config/rocketnautics-client.toml side-overrides/client/config/rocketnautics-client.toml
-hasShownWorldBorderWarning = false
+hasShownWorldBorderWarning = true
```

The mod gates the prompt in `RocketNauticsClientEvents.onClientTick` →
`showWorldBorderWarning` (`RocketConfig.CLIENT.hasShownWorldBorderWarning.get()` false →
send chat prompt, set flag true and `save()`); `[Yes]` calls `/rn limit_world_border`
(`setSize(40000.0)`, owner/permission ≥2 only).

Why: W-72 owner decision 2026-12-18 — commit `e6b6006`,
`research/archive/dec-2026-audits.md#cosmonautics-border-prompt-2026-12-18` and
`#w34-w35-static-log-dispositions-2026-12-17`, `docs/work-order.md` W-72, notice bullet
"Cosmonautics client config". Trade-off: the one-time prompt (both `[Yes]` and `[No]`) no
longer appears; no world border change is made. Client prompt-absence smoke is still open.

Also checked: `cosmonautics-26.08.307.jar` in `run/candidate-intake/artifacts/` has an
identical `RocketConfig$Client` field list, so no renames exist between that stale artifact
and the pinned 26.12.310; `Visuals.enableCustomSky` is **false by default** in both, i.e.
the pack does not disable Cosmonautics' custom sky.

## Notices / provenance

- `licenses/OVERRIDE-NOTICES.md` (HEAD):
  - bullet **"Cosmonautics client config (`side-overrides/client/config/rocketnautics-client.toml`)"** —
    generated-default schema from `cosmonautics-26.12.310.jar`, `GNU GPL v3`, embedded
    `META-INF/LICENSE.txt`/`NOTICE.txt`, rights review under W-74;
  - bullet **"Epic Fight client config (`side-overrides/client/config/epicfight-client.toml`)"** —
    generated-default 95-line schema from `epic-fight-21.17.3.1-mc1.21.1-neoforge.jar`,
    "Code: GPL-3.0; Assets: All Rights Reserved", W-74;
  - bullet **"Generated configuration and defaults"** — lists
    `side-overrides/client/options.txt` and `config/immediatelyfast.json` among client-side
    references absent from the server ZIP; "Confirm any comment/schema copying obligations
    before distribution."
- Both W-71/W-72 commits updated the "shipped client-side references" count in that file
  (2 → 3 → 4) and `pakku/full-source/overrides.sha256` (456 → 457 → 458 entries).
- `research/distribution.md:352` records ImmediatelyFast under `side-overrides/client/`
  with `LGPL-3.0-or-later`, matched+listed; `:509` still states "3 shipped client
  references … `options.txt` and `config/immediatelyfast.json`" — that sentence predates
  the W-71/W-72 additions and is **stale** (it also never mentions `BBEConfig.json`, which
  was later removed in `4e10f46`). Flagging it for the distribution seam rather than
  editing it.

## Verification fence (read-only)

```
cd /home/debian/.t3/projects/mineaeronatics
python3 tools/validate-pack.py      # -> "export pins and override checksums valid" (exit 0)
sha256sum side-overrides/client/options.txt side-overrides/client/config/*.toml side-overrides/client/config/immediatelyfast.json
# 21afc396… options.txt | 3083e89d… epicfight-client.toml | f91e4c3b… rocketnautics-client.toml | e9ed0d2d… immediatelyfast.json
```

## Open questions for the coordinator

1. Should the audit table show `guiScale:3`'s missing rationale as `no recorded rationale
   for the value`? Nothing in `research/`, `docs/` or commit bodies explains the choice of 3;
   only the commit subject records the intent to ship GUI scale 3.
2. `options.txt` as a whole-file replacement: decide whether the coordinator wants a
   distribution/UX note that fresh installs discard a player's existing client options and
   that root-level override delivery was not observed in the Linux bench instances
   (`guiScale:0` after applying `config/immediatelyfast.json`).
3. `research/distribution.md:509` reference count (3 → 4 shipped client references, plus the
   removed `BBEConfig.json`) is stale — outside this seam's write scope.
4. W-07/W-71/W-72 client smokes (skipped epic-fight.com request, absent Cosmonautics prompt,
   GUI scale 3 visible) remain the only unverified client-side effects of these four files.
