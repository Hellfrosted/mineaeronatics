# Aether-chain removal and EMI / recipe-viewer options audit

Date: 2027-01-02. Pack base: pre.13 plus removal of the Aether chain.

## Aether-chain removal

Removed 5 Modrinth references from `pakku.json` / `pakku-lock.json`:

- `aether` (The Aether 1.5.10)
- `deep-aether` (Deep Aether 1.1.5.1)
- `aether-basic-ores` (Aether Basic Ores 1.0.0)
- `aether-emissivity` (Aether Emissivity 1.0.2)
- `owo-lib` (oωo-lib 0.12.15.6-beta.1; previously kept only because Aether embeds
  Accessories 1.1.0-beta.48)

Removed the copied recipe fixes that referenced the removed mods
(`data/aether_ores/recipe/crushing/*.json`, 8 files, and
`data/dungeonsdelight/recipe/integration/aether/smoker/ae_cooked_marbled_meat_from_smoking.json`),
their `minea-recipe-fixes` `pack.mcmeta` overlay entries, their `overrides.sha256` entries,
and the Aether / `aether_ores` credit and notice mentions. Ref counts after removal:
**589 client / 542 server** (from 594 / 547).

The removed pack boots, joins a prebuilt world, reloads EMI, and loads recipes without
missing-dependency or registry errors (integrated server, see below).

## EMI / recipe-viewer options (A/B matrix)

All arms ran the same prebuilt w90 world with a headless Xvfb software-GL client,
Java 21, 8 GB Aikar G1 + `-XX:G1HeapRegionSize=4M`, same options and a fresh copy of the
world per arm. Measurements: `jcmd GC.class_histogram` total live bytes/instances,
`GC.heap_info` after the histogram, process RSS/HWM, and GC log. Software-GL load times and
GC pause/evacuation counts are not comparable to a GPU client; live-heap and class
histogram comparisons are the relevant result.

| Arm | Mods | Description | Histogram live | Post-hist heap | RSS | ItemEmiStack | ItemStack | PatchedDataComponentMap | BlockState |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P | 593 | Pre-Aether (EMI + TMRV + EMI add-ons + REMI, Aether present) | 4.681 GiB | 5129 MiB | 15.09 GB | 125.8 MiB | 125.8 MiB | 129.8 MiB | 436.5 MiB |
| A | 589 | Aether removed, EMI + TMRV + EMI add-ons + REMI | 4.413 GiB | n/a | 14.85 GB | 114.9 MiB | 110.4 MiB | 52.3 MiB | 413.3 MiB |
| E | 584 | Aether removed, EMI + TMRV, EMI add-ons/REMI removed | 4.416 GiB | 4799 MiB | 14.72 GB | 114.9 MiB | 112.8 MiB | 52.3 MiB | 413.3 MiB |
| B | 585 | Aether removed, EMI only (TMRV + JEI-dependent add-ons removed) | 4.446 GiB | 4865 MiB | 14.84 GB | 130.6 MiB | 110.4 MiB | 51.3 MiB | 413.3 MiB |
| D | 578 | Aether removed, no recipe viewer (EMI/TMRV/JEI add-ons/EMI integration removed) | 4.292 GiB | 4700 MiB | 15.13 GB | 0 | 132.2 MiB | 61.0 MiB | 413.3 MiB |
| C | 578 | Aether removed, JEI swap (JEI 19.76.1.484; EMI/TMRV/EMI add-ons/EMI integration removed) | 4.294 GiB | 4620 MiB | 15.21 GB | 0 | 132.2 MiB | 61.0 MiB | 413.3 MiB |

### Findings

- **Aether-chain removal saves ~0.27 GiB live histogram** (P 4.681 -> A 4.413 GiB):
  BlockState 436.5 -> 413.3 MiB, PatchedDataComponentMap 129.8 -> 52.3 MiB,
  ItemStack 125.8 -> 110.4 MiB, FastMapEntryMap 62.4 -> 59.1 MiB, plus small class savings.
- **Removing TMRV alone does not boot**: four JEI-dependent mods (`as_jei_fix`,
  `sophisticated_jei_index`, `justenoughprofessions`, `jeresources`) hard-require the `jei`
  mod id, which TMRV provides. Arm B therefore also removes those four; there is no
  memory saving from removing TMRV (A 4.413 vs B 4.446 GiB; within noise, B slightly higher).
- **Removing the EMI add-ons and REMI saves nothing measurable** (A 4.413 vs E 4.416 GiB;
  RSS 14.85 vs 14.72 GB is within software-GL noise).
- **Removing the recipe viewer entirely saves only ~0.12 GiB** (A 4.413 vs D 4.292 GiB;
  post-hist heap E 4799 vs D 4700 MiB). ItemEmiStack (115 MiB) is offset by higher
  ItemStack/PatchedDataComponentMap counts, leaving a small net saving.
- **JEI is memory-neutral versus no viewer** (C 4.294 vs D 4.292 GiB; post-hist 4620 vs
  4700 MiB; RSS 15.21 vs 15.13 GB). JEI loads (1.17 min on software GL) and keeps the
  JEI add-ons, but needs `extra-mod-integrations` removed (it hard-requires EMI) and loses
  EMI-only integrations. Switching viewers is not a memory win.
- **No dedicated EMI memory-optimization mod exists**; EMI config has no cache/memory cap
  (`general.index-source` defaults to `creative`). A custom `mineaero_core` EMI stack
  dedupe/lazy-recipe prototype cannot beat the no-viewer upper bound (~0.12 GiB), so it is
  not a route to an 8 GB heap target that still needs ~0.8–1 GiB of live-heap cuts.

### Recommendation

Keep the EMI + TMRV viewer stack and its add-ons (baseline arm A), and keep the Aether
chain removed. Do not switch to JEI or remove the viewer: the maximum viewer saving is
~0.12 GiB and costs EMI-only recipe integrations. Further memory work must come from
content/classes/models or JVM/layout changes, not from the recipe viewer.

## Verification

- `luajit tools/packtools.lua check --self-test && luajit tools/packtools.lua check` (16 tests).
- `luajit tools/packtools.lua validate-pack`.
- Pair build: client 589 refs / server 542 refs; integrated-server quickPlay world join,
  recipe load, and EMI reload pass on the Aether-removed pack.
