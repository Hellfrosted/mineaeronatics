# Economy & loot audit — 2026-12-13 (baseline, audit-only)

Status: **audit complete, no balancing edits applied.** This is the evidence
gate from the 2026-12-13 grilling (Rounds 1–4, confirmed "start audit").
Settled principles are re-expressed in the *actual* denominations in §1;
three settled answers need re-confirmation against the real mod (§1.1).
No files under power (`research/power-generation.*`, `research/balance-runs.md`)
were touched by this audit.

Method: pinned JARs downloaded from the exact Modrinth CDN URLs in
`research/w10-pakku-slice/full-source/pakku-lock.json` and inspected directly
(data JSONs, `javap` constant pools). Goblin Traders’ CurseForge CDN blocks
direct download, so its trades were audited from the upstream source repo
(MrCrayfish/GoblinTraders, 1.21.1 line) — its trades are code-registered
datapack resources, identical in structure to the shipped JAR.
Structure-loot expectations computed with a small custom evaluator over
636 chest tables (conditions ignored — see §7 caveats).

## 0. JAR inventory used (reusable by other audits)

| JAR | Version | Source URL |
|---|---|---|
| CreateNumismatics-1.1.0+neoforge-mc1.21.1.jar | 1.1.0 | https://cdn.modrinth.com/data/Jdbbtt0i/versions/kVi3TESX/CreateNumismatics-1.1.0+neoforge-mc1.21.1.jar |
| villagertradingplus-neoforge-mc1.21.1-1.1.1.jar | 1.1.1 | https://cdn.modrinth.com/data/DhOXUfnP/versions/6KPiLeG9/villagertradingplus-neoforge-mc1.21.1-1.1.1.jar |
| bountiful-neoforge-8.0.0-beta.2.jar | 8.0.0-beta.2 | https://cdn.modrinth.com/data/BpwWFOVM/versions/swTb6NU9/bountiful-neoforge-8.0.0-beta.2.jar |
| bountifulfares-neoforge-1.21.1-3.0.13.jar | 3.0.13 | https://cdn.modrinth.com/data/YgrSDjlb/versions/w8uM2PS4/bountifulfares-neoforge-1.21.1-3.0.13.jar |
| lootr-neoforge-1.21.1-1.11.38.127.jar | 1.11.38.127 | https://cdn.modrinth.com/data/EltpO5cN/versions/SPOrIzX8/lootr-neoforge-1.21.1-1.11.38.127.jar |
| sparsestructures-neoforge-1.21.1-3.0.jar | 3.0 | https://cdn.modrinth.com/data/qwvI41y9/versions/MoJZpi20/sparsestructures-neoforge-1.21.1-3.0.jar |
| goblintraders-neoforge-1.21.1-1.11.2.jar | 1.11.2 | CurseForge file 6427515 (CDN blocked; audited via https://github.com/MrCrayfish/GoblinTraders) |

Structure-loot sample (same lockfile method): `YungsBetterDungeons-1.21.1-NeoForge-5.1.4`,
`YungsBetterDesertTemples-1.21.1-NeoForge-4.1.5`, `YungsBetterJungleTemples-1.21.1-NeoForge-3.1.2`,
`YungsBetterStrongholds-1.21.1-NeoForge-5.1.3`, `DungeonsArise-1.21.1-2.1.68-release`,
`t_and_t-fabric-neoforge-1.13.11` (Towns and Towers), `alexscaves-2.0.10`,
`dungeons-and-taverns-v4.4.3`, `idas-1.13.7+1.21.1-neoforge`, `Structory_26.2_v1.3.7`,
`repurposed_structures-7.5.22+1.21.1-neoforge`. Full URLs in `pakku-lock.json`
(project IDs: o1C1Dkj5, XNlO7sBv, z9Ve58Ih, kidLKymU, 8DfbfASn, DjLobEOy, kSsLSjEt,
tpehi7ww, Z8OZShAU, aKCwCJlY, QDNS5oAT). This pinned-JAR-from-lockfile method is
the same probe the Tech Tier audit needs for its steel/reactor entries.

## 1. Denomination correction — settled principles re-expressed

The grilling assumed spoof denominations **spur / argentum / aurum**. The
shipped mod (Create: Numismatics 1.1.0) actually has **six** denominations,
values in spurs verified from `Coin` enum constants:

| Denomination | spur | bevel | sprocket | cog | crown | sun |
|---|---|---|---|---|---|---|
| Value (spurs) | 1 | 8 | 16 | 64 | 512 | 4096 |
| Step ratio | — | ×8 | ×2 | ×4 | ×8 | ×8 |

There is **no argentum and no aurum**. Mapping used silently in the grilling
would have been wrong; the settled principles translate as follows.

### 1.1 Answers needing re-confirmation (do not silently map)

1. **Tier-by-category brackets — RE-CONFIRM.** Settled: "spur = materials/
   consumables, argentum = gear/books, aurum = jackpot/tier". In actual
   denominations this needs a fresh bracket decision across six tiers, e.g.
   spur/bevel = raw & consumable trades, sprocket/cog = gear & books,
   crown/sun = jackpot & tier items — but the exact category→denomination
   assignment (and price points inside each) is a new choice, not a rename.
2. **Legacy-emerald rate "1 emerald = 1 argentum" — RE-CONFIRM.** Argentum
   does not exist. Candidates in real denominations: 1 cog (64 spurs,
   full-honour mid-tier), 1 sprocket (16 spurs), or 1 bevel (8 spurs,
   haircut). See §8.
3. **"Punitive mint ≥3×" — PREMISE VOID, reframe and RE-CONFIRM.** There is
   no mint at all: no coin recipes exist in the JAR or upstream source, and
   server starter currency defaults to **0 in every denomination**. Coins
   enter circulation only via (a) starter seeding config, (b) admin pay
   commands, (c) physical coin items paid out by trades/loot we design,
   circulating thereafter through player Vendors/Salepoints/bank accounts.
   The ≥3× buffer therefore cannot be a mint recipe; reframed, it becomes:
   *coin payout rates from trades/loot/quests must be set so coin income per
   hour stays ≤ the 2–5h basket rates (i.e. the denomination choice per
   payout IS the buffer).* Re-confirmation needed on that reframing.

### 1.2 Re-confirmations (2026-12-13, post-audit)

1. **Tier brackets: six-tier category map.** spur/bevel price raw materials
   & consumables; sprocket/cog price gear, books & tools; crown/sun price
   jackpot enchantments & tier/Aeronautics components.
2. **Legacy emerald rate: 1 emerald = 1 sprocket (16 spurs).** Partial
   haircut against mid-tier value (cog = 64 spurs was the full-honour
   candidate; rejected). Governs the finite legacy stock and any remaining
   emerald loot converted via the mint-exchange path.
3. **Mint: create it by datapack at ≥3× punitive buffer.** Rejected the
   payout-discipline-only reframe. Implication for the (later, sequenced)
   edit phase: datapack coin recipes whose resource+time cost is ≥3× the
   basket value of the coin produced, plus the legacy emerald→sprocket
   conversion recipe at the fixed rate in (2) — conversion is a fixed-rate
   exchange, not general minting, and must still pass the no-profitable-
   cycle rule against trade payout rates.

Everything else settled survives translation unchanged (measuring in
spur-equivalents): 3× outlier gate vs next-best manual source per phase,
net-amortized automation, 2–5h equipment basket, 50% cure floor, per-player
phase, keep Lootr per-player, abundance with outlier trims, density 1.25
with per-mod trims, FTB-milestones + median-capped Bountiful, supply-stable
with >10% escalation tripwire, audit-first, scripted + live-soak acceptance,
EMI-only transparency, goblin = black-market valve under supreme
no-profitable-cycle rule.

## 2. Numismatics as shipped (defaults; no pack config exists)

- **No coin acquisition in survival by default.** No crafting/pressing/minting
  recipes for any coin. Server config `starter_spurs/bevels/sprockets/cogs/
  crowns/suns` all default **0** ("money each player receives in their bank
  account on first join"). Admin commands: `/numismatics pay|payall|deduct|view`.
- Economy machinery is **player-to-player**: Vendors (buy/sell mode, prices set
  in coins by owning player; "money laundering" advancement = trade through a
  builtin vendor), Salepoints (bulk Create-interface transactions priced per
  unit in coins), bank accounts/terminals/cards, depositors (coin sinks that
  pulse redstone), Blaze Bankers, ComputerCraft compat. Vendor trades **move**
  coins between players — they do not create or destroy bank money.
- UI reference coin defaults to COG; a client config picks default display.
- Consequence for this pack: as shipped, coins are effectively **unobtainable**
  in survival and buy nothing official. Any coin replacement of emeralds must
  *create* the faucet (coin-denominated trade payouts, coin loot, starter
  seeding) — which is precisely the datapack work the grilling anticipated,
  but the "mint" mental model was wrong.

## 3. VillagersTradingPlus 1.1.1 — baseline trades

VTP **replaces** vanilla trades with data-driven per-profession JSONs shipped
in the JAR (`data/villagertradingplus/vanilla_trades/<profession>.json`),
all emerald-denominated and close to vanilla. A datapack can override these
files wholesale — this is the rewrite surface for coin replacement.

Config defaults (verified from constructor): `trade_offers_per_level=2`,
`trade_price_multiplier_scale=1.0`, `trade_cost_scale=1.0` (global cost
multiplier knob — useful, but first-input-slot only),
conditional trades on, time-of-day pricing off (variance 0.15), trade
reroll / set-level / view-all-trades **all off** (good for a public server).

Trade census (buy-for-emerald faucets; a villager holds 2 trades/level, max 10):

| Profession | Trades | Buy→emerald trades | Theoretical cap if ALL held (×2 restocks/day) |
|---|---|---|---|
| Farmer | 19 | 6 (wheat 20→1, potato 26→1, carrot 22→1…) | 176 em/day |
| Butcher | 11 | 8 | 240 em/day |
| Shepherd | 86 | 20 (wools 18→1…) | 640 em/day (catalogue size, still 10 held max) |
| Librarian | 14 | 4 (paper 24→1, book 4→1…) | 104 em/day |
| Mason | 46 | 6 | 184 em/day |
| Others (8 profs) | 11–25 ea. | 3–6 ea. | 88–176 em/day each |

Realistic manual faucet: one master farmer with ~4 buy-trades held caps near
**~100 em/day**, restock-bound, not labour-bound once farming is automated.
Manual gathering rate is far below the cap (wheat 20→1em). Enchanted-book
prices (`sell_enchanted_book`) are formula-priced per enchant, not fixed
counts in JSON — cure-discount floor must be implemented against that formula.

## 4. Goblin Traders 1.11.2 — black-market baseline (source audit)

132 datapack-registered trades (VillagerTrade resources), emerald-denominated,
rarity tiers common→vein-goblin-legendary. Datapack-overridable in principle.
Highlights (buy → sell, uses):

- Common faucet-adjacent: cobblestone 22–32 → 2 em (32 uses); apples 8 → 1 em.
  Conversion trades (raw→ingot ×2–3) are **positive-spread smelting
  equivalents** — first cycle-audit targets under coin replacement.
- Uncommon: turtle egg → 6 em (12 uses), pufferfish bucket → 8 em (4 uses),
  emeralds→sponge 8 em, damaged/chipped anvil + iron → anvil (repair loop).
- Rare sinks: name tag 16 em (2 uses), music discs 16 em (1 use), 8 armor
  trims, 21 pottery sherds (emeralds + brick).
- Epic: goblin-tuned chainmail/copper sets, 14 potion types (bottle + emeralds).
- Legendary: mystery map, moon boots, goblin-tuned elytra, nether star +
  dragon head → goblin-tuned tools (barter, no emeralds).
- Vein goblin (nether): netherrack → emerald (faucet), golden carrot →
  wither skeleton skull, diamonds → netherite upgrade template, netherite
  ingot → totem of undying.

Spawn: underground, rare, first-come — on a public server the singer-player
capture problem is real but amounts are small vs villager lockout caps.

## 5. Bountiful 8.0.0-beta.2 — defaults

Data-driven: per-profession **decrees** link objective pools to reward pools
(`bounty_decrees/`, `bounty_pools/`), rewards carry `unitWorth` values and
amounts scale to objective worth. Example farmer rewards: bread 2–16
(worth 165), suspicious stew/cake/honey bottle (1000, RARE), golden apple
(7000, LEGENDARY). A `"currency": true` pool type exists (shipped example
pays ingots) — coin-paying rewards would be a custom pool definition.

Config defaults (extracted from config data classes): board
`updateFrequencySecs=45`, `villageGenFrequency=2`, boards breakable;
bounties **expire** (`shouldHaveTimersAndExpire=true`), decree mixing on,
initial/filler objective counts ~1–2 entries. No coin pools shipped.
FTB Quests (2101.1.41) is in the pack but repo/private inventory contains
**no chapters** — milestone payouts are design-for-new-content until a built
instance proves otherwise (see §9).

## 6. Lootr + SparseStructures semantics

- **Lootr 1.11.38.127**: converts chests/barrels/etc. to per-player loot
  (default on; mineshaft/elytra/item-frame conversions have separate
  toggles), decay/refresh dimension & table lists ship **empty** (no timed
  refresh by default), `MAXIMUM_AGE` present (default −1 sentinel seen in
  bytecode). Per-player balance unit stands as settled.
- **SparseStructures**: pack sets `spreadFactor 1.25`. Semantics from the
  shipped default config: **1.0 = vanilla spacing**, mod default 2.0 =
  twice vanilla spacing. Pack’s 1.25 is therefore *sparser than vanilla,
  denser than mod default* — "denser world" claims in prior docs should be
  read relative to the mod default, not vanilla. `customSpreadFactors=[]`
  currently; per-mod trim mechanism exists and is unused.

## 7. Structure-loot sample (11 mods, 636 chest tables)

Custom evaluator: expected counts from weighted rolls × set_count averages,
nested tables recursed; conditions ignored (gated pools overestimated),
tag/alternative entries skipped. Emerald is the currency-equivalent metric;
gear-heavy mods (When Dungeons Arise) score ~0 here by design — their value
is items, not coin-equivalents, and needs EMI-price weighting in live trials.

Top expected-emerald tables (per chest opening, per player under Lootr):

| Table | Exp. emeralds | Notes |
|---|---|---|
| YUNG Better Jungle Temples `chests/treasure` | **24.50** | verified by hand: 6–8 rolls × emerald count 2–5, guaranteed pool |
| Dungeons and Taverns `desert_ruin_main_temple` | 6.90 | +0.14 dia, 1.86 gold |
| Repurposed Structures `shipwrecks/end/treasure` | 6.47 | +1.54 dia, 19.56 iron(!) |
| D&T mansion `secret_room` (vanilla override) | 6.00 | +1.60 dia |
| Repurposed `villages/mushroom_house` | 5.73 | |
| IDAS `tudor_pub_treasure` | 4.00 | |

Per-JAR: 178/636 tables yield any emeralds. Mean expected emeralds per chest
table: D&T 0.48 (136 tables), Repurposed 0.29, IDAS 0.30, YUNG Desert 0.61,
YUNG Strongholds 0.13, YUNG Dungeons 0.06, Alex’s Caves 0.00 (no emeralds in
sampled tables), WDA 0.01. The jungle-temple treasure table is a **>3×
outlier against every other faucet measured** and the first table a trim
would touch. Structory / Towns-and-Towers contributed almost no
chest-filtered tables (their loot is mostly entity/archeology/barrel) —
flagged as sampling gap, not evidence of zero yield.

## 8. Faucet baseline summary (analytical; live trials still required)

| Faucet | Baseline rate (as shipped) | Binding constraint |
|---|---|---|
| Villager buy-trades (per master villager) | ≤ ~100–176 em/day theoretical; manual labour ≪ cap | trade lockouts (2 restocks/day) |
| Goblin Trader | small; best common 2 em/use ×32 = 64 em per goblin lifetime | spawn rarity, first-come |
| Structure chest (typical) | ~0.3–0.6 exp. emeralds/table mean; multi-chest structures ~2–7 | travel/encounter rate at spread 1.25 |
| Jungle temple treasure chest | 24.5 exp. emeralds | guaranteed pool — outlier |
| Bountiful board | item rewards worth-matched; board refreshes 45 s | objective gathering labour |
| Numismatics starter/bank | **0** | nothing circulates until seeded |
| Coin minting | **does not exist** | — |

No earn/hour figure can be finalized from the repo alone: encounter rates,
board completion rates and villager roll outcomes need a built instance.
That instance does not exist on this machine (no `.pakku` tree, no cache) —
building one is the next audit step, before any edit.

## 9. Unknowns and residuals

- Private `.pakku` runtime inputs are **not present on this machine**
  (no tree, no instance, no JAR cache found); tracked `overrides/` hash
  inventory contains no economy configs. A built instance could carry
  hand-edited runtime configs invisible here.
- FTB Quests chapter content, Easy Mob Farm defaults: unconfigured in-repo;
  runtime values unknown until instance build.
- Bountiful board slot count and exact reward-scaling formula: config-class
  defaults partially extracted; runtime config on first launch confirms.
- VTP enchanted-book price formula (per-enchant base prices): code-priced,
  needs decompile or live sampling for exact basket costing.
- Structory / Towns-and-Towers chest yields, and all non-chest loot
  (barrels, archeology, mob drops): outside this sample.
- Goblin JAR itself not directly inspected (CDN blocked); source-audited.
  Trade *counts/prices* should be spot-checked against the JAR in-instance.

## 10. What happens next (no edits made)

1. Re-confirm the three §1.1 items (tier brackets in six denominations,
   legacy-emerald rate in spurs, punitive-mint reframed as payout-rate
   buffer) — these are the only settled answers the denomination facts void.
2. Build a test instance from the private inputs; confirm runtime configs,
   FTB content, starter seeding; run scripted per-player-phase trials for
   the §8 faucets (encounter rates at spread 1.25, board completion,
   villager rolls).
3. Only then design datapack overrides (VTP trade files, goblin trades,
   coin loot injection, Bountiful coin pool, emerald→coin conversion,
   jungle-temple trim) under the confirmed rules.

Skipped: live earn/hour trials (needs built instance — flagged, next step);
decompiling VTP book-price formula and Bountiful reward scaling (noted §9).
Risk: private-tree runtime configs, if any exist, could differ from JAR
defaults audited here — verify in-instance before quoting rates as intent.
