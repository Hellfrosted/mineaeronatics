# Deep analysis — decoded CA bins × own recipe graph × loot probabilities

Generated 2026-12-14 (light work, no server boots). Companion to SUMMARY.md + source-audit.md.
All numbers from primary artifacts; methods and limits stated per lane.

## Lane 1 — CA cache bins decoded from upstream source

Source: `dertex909/Complexity-Analyzer` branch `neoforge-1.21.1` (cloned shallow to
`/var/opencode-tmp/ca-src`); formats in `cache/RecipeGraphCache.java`, `cache/ResourceCache.java`,
`cache/MachineRegistryCache.java`, `resource/sources/{MobDrop,Farming,UniversalLoot}Source.java`.
The shipped 0.9.6-alpha jar writes **v1** resource caches (HEAD is v2: single-UTF
ResourceLocations, mob entries carry a KillCondition enum varint, loot attachment is
`[utf "chance"][utf percent]` in v1). Decoder: `/var/opencode-tmp/ca_decode.py`;
ItemStack codec order verified against pack bytecode (`ItemStack.class` $1 encode:
count VarInt (0=empty) → item registry-id VarInt → DataComponentPatch; patch counts-first per
`DataComponentPatch$1` bytecode; component-type order from `DataComponents` clinit, 57 vanilla types).

Validation (decoded counts vs independent log lines — exact matches):

| Bin | Decoded | Cross-check |
|---|---|---|
| mob_drop | 669 items / **1,765 entries** | log: “669 unique items”, “Loaded 1765 drop entries” ✓ |
| farming | 1,027 items / **1,393 entries** | log: “Found 1393 products” ✓ |
| universal_loot | 2,025 items / 2,489 entries | percents match `details` strings (e.g. observer 1.4%) ✓ |
| machine_registry | 102 types / 490 items | log: 483 machines (7 null/air skipped on load) ✓ |
| recipe_graph | **blocked at node 32/54,312** | first modded component type (registry id 153) in node-32 outputs — no external skipper exists without that mod's codec; ingredient stacks are registry ints (unrecoverable order) regardless, so lane 2 supersedes graph decode |

Decoded JSONs live in `/var/opencode-tmp/ca-decoded/` (mob_drops, farming, universal_loot,
machines). Headline decoded facts: CA simulated mob yields (e.g. leather ≈8/kill-unit across
cow/horse/donkey), loot percents can exceed 100% (expected count per activation ×100, multi-roll
tables), farming outputs/growth per product. `avgYield` units are simulation-relative — ranking
only, not per-kill expectations.

## Lane 2 — own complexity graph from jar recipes

Method: primary-result recipes only (45,667 of 51,711 files; rest are byproduct-only or
unparseable as primary), tag expansion from jar tag files (8,475 tags), iterative cost
`cost = min_recipe(Σ slot costs) + 1`, base items (no recipe) cost 1, fluid-only recipes excluded,
converged round 7. Resolved 19,495 items; 11,104 unresolved (cycles / fluid-only / tag-only paths
— mostly decorative/cosmetic chains). Full ranking: `own-complexity-top100.csv`.

Top of own-cost ranking (TFMG industrial machines dominate):

| Item | Cost | Recipes |
|---|---:|---:|
| `tfmg:large_switch` | 93 | 1 |
| `tfmg:large_engine` | 92 | 1 |
| `tfmg:steel_distillation_controller` | 85 | 1 |
| `thaumaturge:centrifuge` | 83 | 1 |
| `tfmg:industrial_mixer` | 82 | 1 |
| `tfmg:winding_machine` | 77 | 1 |
| `ars_nouveau:novice_spell_book` | 75 | 3 |
| `fxntstorage:backpack_flight_upgrade` | 72 | 1 |
| `tfmg:surface_scanner` | 72 | 1 |
| `synaxis:camera` | 68 | 1 |

## Lane 3 — loot/mob probabilities for audit top-50

Full table: `loot-probabilities-top50.csv` (CA-simulated best mob yield + best loot percent,
jar-analytic expected count from the first evidence table, own-cost). Cross-checks:
frozen_bone CA 415.8% vs analytic 2.25/activation (same order ✓); rare_ink CA 101.6% vs analytic
0.04 (first-hit table is not CA's best table — analytic column is a floor, not a contradiction);
wraithing_flesh CA 1266.6% vs analytic 0.1075 (100× gap — CA archeology-table simulation
semantics suspect; flagged, not acted on).

Key cross-check vs audit: **22 of the audit top-50 have own-cost ≤ 3** — their crafting paths are
already cheap (mostly Iron's Spellbooks inks via Create emptying/mixing), so presence in drop/loot
bins is not a bypass for them; the audit's premise (gated crafting undermined by drops) fails for
nearly half its own top-50. 14 of 50 are unresolved in the own graph (fluid/tag/cycle paths) —
CA resolved them via its fuller harvest, a genuine model gap.

## Candidates for a future gating grill (not enacted)

1. **Iron's Spellbooks ink economy** — common/uncommon/rare/epic ink: own-cost 2–3, mob yields
   from pyromancer/priest/apothecarist, loot percents 100–190%. If inks are meant to gate
   spellbook tiers, the cheap emptying/mixing recipes (not the drops) are the lever. Needs
   per-recipe ingredient inspection first.
2. **CA-simulation artifacts** — wraithing_flesh 1266% archeology percent; treat CA percents
   >200% as suspect until semantics clarified upstream.
3. **TFMG high-cost machines** (own-cost 66–93, single recipes) — candidates for the existing
   power-framework sweeps if their *outputs* (power/processing) are out-of-band; cost alone is
   not a balance verdict.

## Limits

- Recipe-graph bin not decoded past node 32 (modded component types); ingredient identities in
  that bin are registry ints in any case.
- Own-graph costs are structural (ingredient counts), not time/energy-aware; fluid recipes excluded.
- CA yields/percents are simulation-relative; jar-analytic column uses first evidence table only.
