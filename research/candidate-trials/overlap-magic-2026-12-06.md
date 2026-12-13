# Magic-cluster overlap audit (2026-12-06)

Method: item/block inventories extracted from each candidate jar's
`en_us` lang file, compared against the frozen 0.1.2 inventory (146 jars,
6,293 item/block names, incl. Iron's Spells 'n Spellbooks 340 names) and
against each other; Modrinth project descriptions checked for stated
dependencies/features. Reproduce with
`python3 research/candidate-trials/overlap_audit.py --rows 538,496,546,569,591,633,548 --recipes`.

Isolated trial passes stay on record for all rows below; this audit only
flags redundancy for a hold/keep decision. Nothing here was held without
a user decision except where noted in candidate-decisions.md.

## Hard collisions (same English item name, different mod)

| Item name | Mods |
|---|---|
| Wind Rune | 591 `morerunes:wind_rune` vs 496 `aero_additions:wind_rune` |
| Blood Rune | 591 `morerunes:blood_rune` vs **frozen** `irons_spellbooks:blood_rune` |
| Nature Rune | 591 `morerunes:nature_rune` vs **frozen** `irons_spellbooks:nature_rune` |

## Per-mod findings

### 591 More Runes — FLAG (hard)
- Duplicates two frozen Iron's rune names (above) with different items/effects.
- Wiki/Modrinth: **Required: Runes** (external altar mod). That mod is not
  in the frozen pack and not staged; most of 591's recipes are
  `runes:crafting` type and are dead without it. Only the hand-crafting
  shapeless path works in isolation.
- Its runes grant casting of elements that Iron's already covers
  (blood/nature/water/wind vs Iron's 13 runes).
- Recommendation: **HOLD** unless the user wants the external Runes-mod
  ecosystem added as its own candidate first.

### 548 Elemental Metals — FLAG (hard-ish)
- Wiki/Modrinth: **Required: Runes**. Ingot recipes consume
  `runes:arcane_stone`, `runes:fire_stone`, … — absent here, so the
  forward recipes are dead; only block↔ingot conversion recipes work
  (which is what the isolated trial used).
- Parallel elemental-material ladder (arcane/fire/frost/healing/
  lightning/soul ingots) on top of Iron's elemental rune/school system.
- Recommendation: **HOLD pending the Runes decision** (same gate as 591).

### 496 Aeromancy Additions — FLAG (moderate, resolves if 591 held)
- Adds a Wind school for Iron's (Air Staff, Windmaker robes, breeze-rod
  focus, Trial-Chamber tome). Complementary to Iron's by design.
- Only collision is the `Wind Rune` name vs 591's. If 591 is held, 496 is
  clean. Requires ExpandAbility (staged from CurseForge 5428824).

### 633 Thaumon — FLAG (biggest)
- 138 items: a full parallel Thaumcraft-style progression (amber,
  greatwood/silverwood, essentia/alchemy/infusion, golems, research
  notes) independent of Iron's schools/mana.
- Also a decor block set inside a magic mod: 12 bookshelves, greatwood/
  silverwood/ancient-stone doors, trapdoors, fences, stairs, slabs,
  walls, windows — overlaps the decor cluster (see overlap-decor report).
- Hard name collision found vs a *held* candidate only
  (`thaumon:amber` "Amber Block" vs BetterEnd 242, already HOLD) — not a
  frozen-pack conflict.
- Recommendation: **user decision** — keep as a second, separate magic
  system, or hold to protect Iron's as the pack's one magic progression.

### 538 Create Wizardry — complementary, no flag
- By its own description: automation for Iron's (inks, essences, armors,
  spellbooks; extraction of mana/blood/liquid lightning; blaze-caster
  spellcasting). Its mana buckets/siphon transport Iron's mana /
  Create fluids rather than adding a rival resource.
- Recommendation: keep.

### 546 Easy Arcane — complementary with a progression caveat
- Bottled enchanted ink converts directly into Iron's `common_ink`
  (intended compat). Arcane Ore mining gives consistent arcane essence
  without mob farming — a real progression-cost change vs Iron's
  drop-based essence.
- Recommendation: keep, or flag the ore as a deliberate economy change.

### 569 Unstable Spellbooks — no overlap
- Two novelty items (Fishing Rod TNT, Unstable Core). No shared system.
- Recommendation: keep.

## Decisions needed from the user
1. Hold 591 + 548 until/unless the external **Runes** mod is itself a
   candidate? (both are functionally incomplete without it)
2. Keep **Thaumon (633)** as a second magic progression, or hold?
3. Accept **Easy Arcane's** mined essence (546) as-is?

## Resolution (2026-12-06, user)

All flagged magic mods accepted as-is: "iron spell books and thaum is
2 separated and intentional additions." 591/548 stay ADD with the
Runes-mod caveat recorded (forward recipes need the external Runes
mod; left for a future Runes candidate decision). 633 Thaumon kept as
a deliberate second progression. No holds from this audit.
