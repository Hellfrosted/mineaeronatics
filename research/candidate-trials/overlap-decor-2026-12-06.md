# Decor/block-cluster overlap audit (2026-12-06)

Method: item/block name inventories extracted from each jar's `en_us`
lang file (counts below are distinct item/block English entries),
compared across verified decor candidates and against frozen decor
(Handcrafted 285 entries, Another Furniture 186, Supplementaries 317).
Reproduce/extend with
`python3 research/candidate-trials/overlap_audit.py --rows 125,120,581,582,583,584,513,526,136,626,544,627`.

## Scale

| Row | Mod | Item/block entries |
|---|---|---:|
| 513 | Chipped | 6,973 |
| 125 | Create Design n Decor | 904 |
| 583 | Macaw's Roofs | 607 |
| 526 | Create Framed | 569 |
| 120 | Create Deco | 402 |
| 584 | Macaw's Windows | 315 |
| 582 | Macaw's Fences and Walls | 180 |
| 627 | Storage Delight (cabinets) | 168 |
| 581 | Macaw's Bridges | 152 |
| 136 | Connected Glass | 119 |
| 626 | Stacked Blocks | 57 |
| 544 | Display Case | 2 |
| — | **total new** | **~10,400** |
| frozen | Handcrafted + Another Furniture + Supplementaries | 788 |

## Functional overlaps (same job, multiple mods)

- **Windows/glass:** Macaw's Windows (blinds, shutters, pane/four-pane
  windows per wood) vs Create Framed framed windows/glass vs Create Deco
  metal windows vs Connected Glass borderless-clear panes. Four systems
  for "glass in a frame", plus vanilla.
- **Doors/trapdoors:** Create Deco (per-metal doors/trapdoors), Create
  Framed (framed glass doors/trapdoors), Thaumon greatwood/silverwood/
  ancient-stone doors (magic cluster), frozen Handcrafted doors.
- **Fences/walls/gates:** Macaw's Fences and Walls (hedges, stockades,
  pickets, gates per wood/stone) vs Create Deco mesh fences vs
  Chipped barrier variants vs vanilla fences.
- **Industrial metal blocks/panels:** Create Design n Decor (904:
  cogwheels, plating, containers, display boards per metal) vs Create
  Deco (402: sheet metal, catwalks, supports, placards per metal) —
  the most direct duplicate pair.
- **Cabinets/counters/cupboards:** Storage Delight (168 cabinet/drawer/
  bookshelf-with-countertop variants) vs frozen Handcrafted
  cupboards/counters/drawers vs frozen Another Furniture — three
  kitchen-furniture sets.
- **Variant explosion:** Chipped (6,973) re-skins vanilla blocks into
  mosaics/panels/shavings/trapdoors per material. It overlaps the
  *approach* of every other decor mod and floods JEI/creative tabs.
- **Slopes/steps:** Create Framed framed slopes/cubes and Create Deco
  wedges/stairs both add custom-slope building; Macaw's Roofs also ships
  steep/base/top roof slopes per wood.

## Unique (complementary) functions

- **Macaw's Roofs (607)** — pitched-roof shapes; no frozen equivalent.
- **Macaw's Bridges (152)** — bridge + pier blocks; unique.
- **Connected Glass (136)** — borderless connected panes; unique, small.
- **Display Case (544)** — 2 items, item-display block; unique, tiny.
- **Stacked Blocks (626)** — 57 "stack of X" storage-display blocks;
  small, but stylistically next to Storage Delight drawers/cabinets.
- **Create Framed (526)** — framed slope/cube system (turn any block
  into framed variants) is a *mechanism* the others don't have, even
  though its window/door variants overlap.

## Flags for user decision
1. **Chipped (513)** — 6,973 entries is the single biggest overwhelm
   source; hold/keep?
2. **Windows:** keep one primary system (Macaw's Windows vs Create
   Framed vs Connected Glass) and hold the others?
3. **Design n Decor (125) vs Create Deco (120)** — keep one industrial
   metal set?
4. **Storage Delight cabinets (627)** vs frozen Handcrafted cupboards —
   keep both kitchen sets?
5. Macaw's Fences/Walls (582) vs Deco mesh fences — keep both?
