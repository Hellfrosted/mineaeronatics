# Mob spawning & difficulty audit — 2026-12-14 (Phase 1, no boot)

Branch: `research/mob-spawn-audit`. Phase 2 (tuning) is a **proposal only** in §8;
nothing in this audit changes any config. Implementation waits for user approval
relayed by the coordinator.

## 0. Sources, and one substitution the coordinator should know

| Source | Path used | Note |
|---|---|---|
| Pack inventory | `pakku/full-source/pakku-lock.json` (613 projects) | as tasked |
| Shipped overrides | `overrides/config/servercore/config.yml`, `overrides/config/thaumaturge-common.toml` | the only shipped spawn-relevant overrides found (grep `mobcap\|spawn\|difficulty` over `overrides/`) |
| Generated instance config | `/var/opencode-tmp/server-test-030/config/` + `server.properties` | **the tasked `/var/opencode-tmp/server-test-027/` does not exist on this box** (`ls` → No such file). `server-test-030` is the newest generated server instance found (Dec 14), its ServerCore config is byte-identical in the spawn-relevant keys to the shipped override, so values below are the shipped values unless noted |
| Mod JAR datapacks | `/var/opencode-tmp/server-test-030/mods/*.jar` (634 jars) | `data/<ns>/neoforge/biome_modifier/*.json` extracted with python `zipfile`; reproducible from the jar names in §3 |

No JVM was booted for this audit. All numbers below are config-derived; §9 lists
what a boot must measure to confirm them.

## 1. TL;DR verdicts

1. **The breeding figures are real and shipped.** Villagers 24 / animals 32 are
   ServerCore `breeding-cap` limits, per *same type* within 64 blocks:
   `overrides/config/servercore/config.yml:99-101` (villagers `limit: 24, range: 64`)
   and `:107-109` (animals `limit: 32, range: 64`), `enabled: true` at `:92-93`.
   Verdict in §6: keep for launch; they block >24-villager trading halls and
   >32-per-type mega-pens *by breeding only* (animals moved in are unaffected).
2. **ServerCore category caps are the binding ceiling overworld-night:**
   MONSTER 70/player-area, CREATURE 10, AMBIENT 15, AXOLOTLS 5,
   UNDERGROUND_WATER_CREATURE 5, WATER_CREATURE 5, WATER_AMBIENT 20
   (`overrides/config/servercore/config.yml:144-176`), dynamically scaled to
   50% then 30% under load (`:31-84`, target 35 MSPT). So the *count* is capped;
   what was never measured is *composition and refill speed* — and those are
   dominated by Born in Chaos (§4.1).
3. **Born in Chaos roughly doubles the monster pool and supplies ~half of all
   monster entities spawned on a plains night** (505 any-biome weight vs ~410
   vanilla, weighted group size 1.43). It has **no config file at all** in the
   generated instance — every rule is a hardcoded jar datapack entry with
   `"biomes": {"type": "neoforge:any"}`. There is no knob shipped today.
4. **Cataclysm's natural-spawn pressure is negligible** (8 taxa, effective
   weights 0.014–3.5 except koboleton 15/1); it is a structure/boss mod.
   **Deep Aether adds 2 overworld-irrelevant, Aether-only entries.** The user's
   worry list is therefore really: Born in Chaos + Graveyard (newly found,
   §4.5) + Alex's Mobs/Alex's Caves (passive/cave composition) + two custom
   event systems (Enhanced Celestials blood moons, Hostile Skies raids).
5. **A second, overlapping limiter exists and is not shipped as an override:**
   Adaptive Performance Tweaks (APT) `spawn.cfg` (`enabled=auto`) with
   per-player/per-world/per-server limits in *jar datapack presets*, per-entity-
   type, plus a natural-spawn pass rate (0.8 at normal load). It does **not** cap
   total monsters at 40/player (its global fallback is per-type); its per-world
   per-type ceilings (e.g. zombie 40/world) are the part that binds first on a
   15-player server. Two systems tuning the same thing is the main operability risk.
6. **Difficulty is `normal`** (`/var/opencode-tmp/server-test-030/server.properties:9`,
   sim-distance 6 `:54`, view-distance 8 `:62`, max-players 15 `:32`). No mod
   config raises difficulty level; Cataclysm/Mowzie's combat multipliers are all
   1.0 in generated configs. Difficulty-driven scaling that does exist:
   vanilla local difficulty (time/position → equipment, reinforcements), and
   Enhanced Celestials (§4.8).

## 2. Inventory: every spawn-affecting mod in the 613-project lockfile

Categorised by mechanism. "Pool" = entries in a biome's MobCategory spawner
list (share the category cap). "Bypass" = code-driven spawning that does not go
through the biome pool (category cap may still be enforced by ServerCore only
for its four named subsystems).

**A. Biome-pool contributors (overworld/nether/end)**
Born in Chaos · Alex's Mobs (+ Alex's Mobs Tweaks Omni — mixins only, no spawn
config in jar) · Alex's Caves (own cave biomes) · Graveyard (config-driven) ·
L_Ender's Cataclysm (tiny pool, mostly structures) · Creeper Overhaul (replaces
vanilla creeper) · Mowzie's Mobs (custom rates, §4.7) · Friends & Foes,
Quark, etc. (small fauna entries inside pools; no separate configs found) ·
vanilla itself.

**B. Dimension-gated pools** — The Aether (own spawner categories in biome
JSONs, §4.4) · Deep Aether (2 entries) · vanilla Nether/End + Born in Chaos
scoped entries (bone_imp/firelight in nether biomes).

**C. Structure spawners** (monster-spawner blocks / boss respawners; ServerCore
`monster-spawners enforce-mobcap: true, additional-capacity: 32`,
`overrides/config/servercore/config.yml:128-130`): Cataclysm boss respawners ·
Apothic Spawners (spawner stats/modifiers; `apothic_spawners.cfg` only silk-touch
rules) · Integrated Dungeons Arise, When Dungeons Arise (+Seven Seas), IDAS,
Dungeons and Taverns, YUNG's suite, Repurposed Structures, Sparse Structures,
Structory, Towns and Towers, Villages&Pillages, Integrated Villages,
Alex's Caves cabins, Mowzie's boss structures, Graveyard structures,
Bosses of Mass Destruction (structure bosses; Lich soul-star counter = 50 kills,
`bosses_of_mass_destruction.json5:34`) · trial chambers (Not Enough Trials,
Reckless Trial Spawners change density/cooldowns of *vanilla* trial spawners —
burst spawns, category MONSTER).

**D. Custom timed/event spawns (pool bypass)**
Enhanced Celestials 2 (blood moons) · Hostile Skies (airship raids) · Create
Aeronautics: AMBUSH (ship invasions) · Thaumaturge crimson patrols ·
Graveyard hordes · Born in Chaos seasonal event procedures (Halloween,
Chaotic Spring, Krampus… classes in jar: `*EventSpawnProcedure`, `KrampusSpawnProProcedure`) ·
Goblin Traders (timer spawner) · pillager caravans (`caravans-…jar`, code config,
no generated toml in inst-030) · Guard Villagers (6 guards per village piece,
`guardvillagers-common.toml:58-61`) · Dark Doppelganger (altar-summoned only,
`altar_end_only = true`, `:104-106`).

**E. Population-control layers**
ServerCore (categories, dynamic %, breeding caps, spawner/reinforcement/portal/
infested +32 capacity) · Adaptive Performance Tweaks spawn feature ·
LetMeDespawn (`enableStandardSpawnerDespawn/enableTrialSpawnerDespawn: true`,
`config/letmedespawn/letmedespawn.json5:13-16` — *reduces* accumulation) ·
Easy Mob Farm (artificial farming, progresses without a player:
`farmProgressingTime=6000`, `config/easy_mob_farm/mob_farm.cfg:88`).

**F. No spawn-rate effect (checked, ruled out)**
Lithium (`lithium.properties` is empty → defaults; spawn-chunk iteration
optimisation only) · AI Improvements (goal removal only,
`aiimprovements-common.toml`) · Enderman Overhaul (model) · AmbientSounds/
Dynamic Surroundings (client audio) · Alex's Mobs Tweaks Omni (flight/target
mixins in jar manifest, no weight config) · MoreTraffic (generated config is the
template `magicNumber = 42` sample — inert).

## 3. Model (formulae used in §4–§5)

Vanilla/NeoForge natural spawning, per category per player:

```
live_cap_effective  = ServerCore_category_cap × DynamicMOBCAP% × vanilla_chunk_scaling
share_of_picks_i    = weight_i / Σ weights in (category × biome)        [pool only]
entity_flow_share_i = weight_i × avg_group_i / Σ(weight_j × avg_group_j)
cap_fill_rate       ≈ attempts_per_tick × pass_rate × P(spot valid) × E[group]
time_to_cap_½       ∝ cap / cap_fill_rate        (below cap; at cap, spawns stop)
```

- `DynamicMOBCAP%` ∈ {100, 50, 30} stepped every 15 s when MSPT > 35 target
  (`overrides/config/servercore/config.yml:55-84`); also drags simulation
  distance 10→6→2 and chunk-tick distance down, which shrinks the eligible
  chunk ring and therefore `vanilla_chunk_scaling` further.
- `pass_rate` from APT: 0.8 at normal load, 0.85 low, 0.65 high, 0.55 very high
  (`spawn.cfg:21-26`), night-monster bonus +0.15 / passive penalty 0.1 (`:19-20`)
  — exact composition of bonus+pass-rate is APT-internal; treated as ≈0.8–0.95
  at night, flagged for boot calibration.
- **Chunk scaling is not re-derived here**: vanilla scales the category cap by
  eligible spawnable chunks around each player, so the *world* total with
  overlapping players is < players × cap. ServerCore's own comment defines its
  value as "maximum amount … near a player" (`:140`). `/mobcaps` at boot (§9)
  is the calibration instrument; the *shares* in §4 are exact from weights
  regardless of scaling.
- Weights below are jar-datapack `neoforge:add_spawns` entries unless a config
  file is cited. "Rolls" semantics (Alex's Mobs, Cataclysm): config comment
  "Random roll chance to enable mob spawning. Higher number = lower chance"
  (`cataclysm-common.toml:1184-1187`); treated as P(entry present) = 1/rolls for
  rolls ≥ 1, and rolls = 0 ≡ always present (63 of 88 Alex entries). Effective
  weight quoted as `weight/rolls` for rolls ≥ 1.

## 4. Per-mod spawn rules

### 4.1 Born in Chaos — the dominant monster-pool adder (no config exists)

Jar `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 45 `add_spawns` modifiers:
**505 total weight on `neoforge:any`** (every biome) + 53 scoped weight
(bone_imp 25 basalt/nether_wastes, firelight 15 crimson/nether_wastes,
seared_spirit 5 plains, thornshell_crab 8 six water biomes). Examples of
any-biome entries (`data/born_in_chaos_v1/neoforge/biome_modifier/<mob>_biome_modifier.json`):
decaying_zombie w30 1–1, zombie_fisherman w30 1–1, baby_skeleton w25 1–2,
barrel_zombie w25 1–1, zombie_lumberjack w25 1–1, decrepit_skeleton w20,
restless_spirit w20, baby_spider w16 **3–5**, dread_hound w15 **3–5**,
corpse_fish w7 **3–5**, pumpkin_dunce w16 **3–3**, supreme_bonescaller w1.
Weighted mean group = **1.43** (vs vanilla monster groups mostly 1).

Generated-instance search: **no `born*`/`chaos*` config file exists** — there is
nothing to tune in `config/` today; the only levers are a datapack override of
the biome modifiers or removing entries (§8).

### 4.2 Alex's Mobs — passive/cave composition, small monster share

`config/alexsmobs-common.toml:153-601` `[spawning]`: 88 species weight+rolls.
Rolls distribution: 0×63, 1×16, 2×3, 3×1, 5×1, 6×2, 40×1 (bone_serpent 8/40),
1000×1 (warped_mosco 1/1000 — effectively transformation-only). Per-species
biome rules in `config/alexsmobs/*_spawns.json` (86 files: biome-tag conditions).
Hostile fauna weights are small (grizzly_bear 8/0, crocodile 20/1, komodo 16/1,
raccoon 10/0 is CREATURE-category…) — a few % of a plains monster pool, but a
large share of the CREATURE pool (cap only 10, §5). Spawn eggs/recipes only if
weight 0 (void_worm 0/0).

### 4.3 Alex's Caves — underground replacement pools

Cave biomes carry their own spawner lists (jar `worldgen/biome/*.json`):
abyssal_chasm monster 521, candy_cavity monster 320 + creature 200,
forlorn_hollows monster 250, magnetic_caves **monster 1385**, toxic_caves
monster 815 — i.e. underground composition is ~100% Alex's Caves taxa, cap-bound
at the same 70. `cave_creature_spawn_count_modifier = 1.75`
(`alexscaves-general.toml:21-29`) multiplies spawn count in cave biomes.

### 4.4 Aether / Deep Aether — dimension-gated, one uncovered category set

Aether biomes (jar `worldgen/biome/skyroot_forest.json` etc.): `creature`
weights sum 53 (phyg 10 ×3–4, sheepuff 12 ×3–4, flying_cow 12 ×2–5, aerbunny 11,
moa 8) + custom categories `aether_aerwhale` 10, `aether_darkness_monster` 8,
`aether_sky_monster` 20, `aether_surface_monster` 23. **ServerCore's shipped
category list contains only the 7 vanilla categories** — whether Aether's custom
categories inherit defaults or are unmanaged is not determinable from config;
boot must run `/mobcaps` in the Aether (§9). Deep Aether adds exactly two pool
entries, both Aether-biome-tagged: quail w15 group 2–5 (`add_quail_spawn.json`),
aerglow_fish w3 group 1–3 (`add_aerglow_fish_spawn.json`); no overworld entries.
Overworld pressure from both: **zero**.

### 4.5 Graveyard — the second monster adder nobody listed (config-driven)

`config/graveyard/graveyard.json5` (generated defaults, not shipped override):
natural spawns ON for crow w10 g4–9 (`:211`), ghoul w10 g1–4 (`:225`), magpie
w8 g2–3 (`:239`), nightmare w10 (`:257`), raven w8 g2–4 (`:271`), **revenant
w25 g5–8 (`:296-299`)**, **skeleton_creeper w25 g1–4 (`:310-313`)**; w0 (structure-only):
acolyte, corrupted evoker/pillager/vindicator, tormented_villager, wraith;
reaper `enabled:false` despite w5. Plus **hordes** (`:352-362`): every
24000 ticks, 20% chance, night-only, 24–48 blocks from player, 40 spawn attempts
— a burst system outside the pool share math. This is the one config file where
a shipped override can directly trim group sizes (§8).

### 4.6 Cataclysm — negligible natural pool, structure bosses

`config/cataclysm-common.toml:1179-1251` `[spawning]`, only 8 taxa:
koboleton 15/1 (=15 eff.), ignited_berserker 7/2 (=3.5), deepling 2/30 (0.07),
deepling_angler 2/30, amethyst_crab 1/20, deepling_brute 1/50, deepling_priest
1/70, deepling_warlock 1/70, coral_golem 1/70. Everything else is
`cataclysm_mob_spawns` structure-modifier / boss-respawner content. Monster
pool share overworld: <1% except koboleton (soul-sand-type biomes).

### 4.7 Mowzie's Mobs — custom spawn rates + worldgen bosses

`config/mowziesmobs-common.toml`: custom (non-pool) `spawn_config`s —
foliaath rate70 g1–4 (`:739-747`), naga rate20 g1–2 (`:674-682`), bluff rate10
g2–3 (`:804-812`), lantern rate5 g2–4 (`:541-549`), grottol rate2 (`:476`),
umvuthana rate5, Elokosa rate5. Bosses (frostmaw/umvuthi/wroughtnaut/sculptor)
are worldgen placement `generation_distance/separation` 25/8 etc. (`:229-235`),
not mobcap spawns. Rates here are per-attempt chances inside the mod's own
handler, additional to the category caps.

### 4.8 Event/timed systems (the "difficulty spike" sources)

- **Enhanced Celestials 2** (jar datapack event modifiers): Blood Moon
  `spawn_category_multiplier monster 2.25`, spawn distance 64, force-surface,
  siege probability 0.5, blocks sleeping; Super Blood Moon **4.5×**, siege 1.0,
  min 20 nights between, full-moon phase only (`blood_moon_spawn_category_multiplier.json`,
  `super_blood_moon_*.json`, probabilities `min_nights_between` 4 / 20, dimension
  `min_days_between_all_events: 3`). Episodic, maybe a few % of nights — but if
  the multiplier applies to the *cap* not the attempt rate, 70 → 157/315 is the
  single largest pressure spike in the pack. **Unknown from config; boot item #1.**
- **Hostile Skies**: raid attempts every `patrolTimeMinutes=14`
  (`hostile_skies-common.toml:12`), `spawnAttemptInterval=15` s, chance grows
  10%→50% (`:39-56`), `maxActiveRaids=3`, personal cooldown 10 min (`:64-68`).
  Ships+crew bypass the biome pool entirely.
- **AMBUSH** (Create Aeronautics: AMBUSH): `invasionMaxLiveEntities=200`,
  `invasionMaxSimultaneousShips=50`, `maxNaturalActiveShipsPerPlayer=64`
  (`ambush-common.toml:27-43`) — ceilings are high; actual frequency is
  datapack-driven, not in this config.
- **Thaumaturge** (shipped override!): crimson ranger patrol 10% per daytime
  attempt ≈ every 10 min from day 5 (`overrides/config/thaumaturge-common.toml:57-60`),
  champion mobs allowed (`:103-104`).
- **Goblin Traders**: `traderSpawnChance=25`, `spawnInterval=12000` ticks,
  despawn 24000 (`goblintraders-entities.toml:8-17`) — ambient NPC pressure only.
- **Creeper Overhaul**: removes vanilla creeper where creepers spawn, adds
  biome variant w75 **group 2** (mushroom w10 g1–2, ocean w1) — creeper entity
  flow roughly doubles per pick where a variant applies.

### 4.9 The two limiter systems side by side

| | ServerCore (shipped override) | Adaptive Performance Tweaks (generated defaults only) |
|---|---|---|
| Category caps | MONSTER 70, CREATURE 10, AMBIENT 15, AXOLOTLS 5, UWC 5, WC 5, WATER_AMBIENT 20 (`config.yml:144-176`) | — (jar presets are per-entity-type) |
| Per-player | in category caps above | global fallback 40/type (`spawn.cfg:33`); per-type presets e.g. vanilla hostile 10, Alex hostile/passive 4, Born-in-Chaos listed types 16 (`aptweaks/spawn_presets/mods/born_in_chaos.json`, jar) |
| Per-world / server | — | fallback 300/type/world, 1024 server (`spawn.cfg:34-35`); presets: vanilla hostile 40/world/type, Born listed 32/world/type |
| Rate gate | spawn-interval: monster 1t, creature **400t**, others 1t | natural pass rate 0.8 normal load (`spawn.cfg:24`), night bonus +0.15 |
| Dynamic under load | MOBCAP % →50→30; sim/chunk-tick distances down | load_factor per preset ×0.9 normal … ×0.1 very-high |
| Special spawns | spawner/reinforcement/portal/infested `enforce +32` | `specialSpawnBonus*` +4/chunk, +16/world for generation/event/patrol/reinforcement/structure (`spawn.cfg:37-42`) |
| Gaps | Aether custom categories unlisted (§4.4); structure/event code spawns not in its 4 named subsystems | Born preset allow-list covers only ~24 of 45 Born types (some stale names, e.g. `supreme_bonecaller`) → rest fall to 40/type fallback |

Both `enabled=auto` in APT means load-triggered behaviour is not provable from
config alone — the boot must log which level APT reports (§9).

## 5. Combined pressure model (worked examples)

### 5.1 Plains, night, surface, 1 player (the headline case)

Monster pool, weights by source (vanilla plains ≈ zombie95+skeleton100+creeper100+
spider100+enderman10+witch5 = 410; creeper slot replaced by variant w75):

| Source | pick weight | × avg group | entity-flow share |
|---|---|---|---|
| Vanilla (410 − creeper100) | 310 | 310 | 21% |
| Creeper Overhaul variant | 75 | ×2 = 150 | 10% |
| Born in Chaos (any-biome) | 505 | ×1.43 = 722 | **50%** |
| Graveyard monster (ghoul10+nightmare10+revenant25+skel-creeper25) | 70 | 25+10+162+63 = 260 | 18% |
| Cataclysm (plains) | ~0 | ~0 | ~0% |
| Alex hostile fauna (biome-dependent) | ~10–40 | ~30 | ~2% |

Live count is then bounded by `min(70 × dyn% × chunk-scaling, APT per-type ceilings)`,
**but composition at cap ≈ the flow shares**: ~half the monsters around a player
at night are Born in Chaos mobs, ~1 in 9 spawns is a 5–8-revenant pack. Refill:
interval 1t attempts × APT pass ~0.8 × valid-spot probability; group sizes above
mean the cap refills roughly 1.4–2× faster (in entities) than a vanilla pool
would after a kill sweep. On a Blood Moon multiply attempt/cap pressure by
2.25 (super: 4.5) until §9 resolves which quantity the multiplier hits.

### 5.2 Plains, day (passives)

CREATURE cap 10/player, interval 400t (20 s). Pool: vanilla ≈52–57 weight
(sheep10 cow8 chicken10 pig10 horse5 donkey5 rabbit4…) + Alex's Mobs plains
species (weights 8–40 each) + Mowzie lantern/bluff in their biomes. Cap fills
during chunk generation (APT `friendlyChunkSpawnRate=9`, `:16`) and then
attempts are rare (400t) — pressure is a *chunk-load burst*, not a steady rate.
Diversity effect: with Alex weights in the pool, vanilla farm animals become a
minority of the 10-cap; naturally spawned cows/pigs get rarer. AMBIENT 15 and
water categories (5/5/20) follow the same pattern with Alex water fauna and
Deep-Aether-free overworld rivers.

### 5.3 Underground / caves

Same 70-cap, but Alex's Caves biomes replace the pool (§4.3, up to 1385 weight
in magnetic caves) with a 1.75× count modifier; vanilla deepslate biomes get
Born in Chaos any-biome entries (§4.1) + Mowzie grottol. Night-on-surface
forced-surface spawning (blood moon) does not apply underground.

### 5.4 Nether / End / Aether

Nether: vanilla pool + Born scoped (bone_imp/firelight 40 weight) + Cataclysm
netherite-minion structures; portal-piglin random-tick spawns capped at
cap+32 (`config.yml:124-130`). End: vanilla + Alex endergrade/enderiophage
(10/2eff). Aether: §4.4 — custom categories outside the shipped ServerCore list.

### 5.5 Structures

Bounded locally by spawner-block logic + ServerCore `monster-spawners cap+32`,
**not** by the 70 category cap alone; dozens of structure mods (§2C) each place
spawners, and Apothic Spawners can raise spawner stats (delay/max-nearby/authors'
defaults in jar datapacks, not pack-tuned). Trial spawners (Not Enough Trials /
Reckless) add cooldown-scaled burst waves. This is per-structure pressure,
independent of biome tuning — measure in a structure, not on plains (§9).

## 6. Breeding caps — verification and verdict

Verified against shipped config (also identical in inst-030):

- `overrides/config/servercore/config.yml:92-93` `breeding-cap.enabled: true`
- `:99-102` villagers: `limit: 24, range: 64, unlimited-height: false`
- `:107-110` animals: `limit: 32, range: 64, unlimited-height: false`
- `:104-106` comment: cap counts **same type only** ("32 cows and 32 pigs next
  to each other" both allowed).

Semantics that matter for playtest: cap = same-type entities within 64 blocks
(3D, height counts). It gates *breeding births* only — curing, transporting, or
spawn-egg stock bypasses it, so a player can exceed 24/32 by logistics, just not
by an automatic breeder. It also interacts with §2E: Guard Villagers add 6
guards/village piece (not villagers, not affected), and natural villager
breeding in a generated village will stall at 24 within 64 blocks of each other.

**Verdict (proposal, §8): keep 24/32 for launch.** 24 villagers is a full
trading hall; 32/type is generous for food farms. The failure mode this prevents
(100-villager breeder → MSPT death) is worse than the failure mode it causes
(needs a second hall >64 blocks away). This is the one item where a 5-minute
boot A/B (§9) can replace opinion with data cheaply.

## 7. Difficulty scaling summary

- Level: `difficulty=normal` (inst-030 `server.properties:9`); no shipped
  override changes it (repo `server-baseline/` contains no difficulty override;
  grep found none in `overrides/`).
- Vanilla local difficulty scales monster equipment/attributes/reinforcement
  chance with play time and position — untouched by any mod config found.
- Mod multipliers: Cataclysm and Mowzie's `health/attack_multiplier = 1.0`
  throughout generated configs; Graveyard health/damage factors 1.0;
  Bosses of Mass Destruction fixed stats (lich 300hp etc.). **No hidden
  difficulty knob is turned up in config.** The pack's effective difficulty is
  compositional (§5: more varied, pack-spawning monsters) and episodic
  (§4.8 blood moons/raids), not scalar.
- Phantom/insomnia and warden/patrol/trader gamerule automation exists in APT
  `gamerules.cfg` (`insomniaEnabled, patrolSpawningEnabled, wardenSpawningEnabled,
  traderSpawningEnabled = true`, load-dependent) — another boot observable.

## 8. Phase 2 proposal (NO implementation without approval)

Ordered by (predicted effect) / (risk). Each is independently revertible.

| # | Change (where) | Predicted effect | Risk |
|---|---|---|---|
| P1 | **Measure first, change nothing yet** (§9 boot), then: if night monster cap saturates >80% of sampled minutes with MSPT>35, set ServerCore MONSTER 70→**50** and creature interval stays 400t | −29% steady monster count; composition unchanged; PK refill CPU unchanged (attempts continue at cap) | Night feels emptier; mob-farm yields drop ~29% at cap |
| P2 | **Raise monster spawn-interval 1→2** (ServerCore categories) only if P1's data shows attempt-CPU, not count, is the cost | ~−50% spawn-attempt CPU below cap; cap unchanged; refill after a kill sweep ~2× slower | Pack-horde moments (Graveyard/Born groups) still burst — interval gates attempts, not group size |
| P3 | **Born in Chaos weight trim via datapack override**: ship `data/born_in_chaos_v1/neoforge/biome_modifier/*.json` overrides with weights ×0.5 (keep `any`) | Born monster entity-flow share night-plains ~50% → ~33%; vanilla/Graveyard share rises; total count at cap unchanged (cap-bound) | Tuning *feel*, not MSPT; maintenance on mod update (jar path names) |
| P4 | **Graveyard revenant group 5–8 → 3–5** via shipped `overrides/config/graveyard/graveyard.json5`; skeleton_creeper stays | Revenant entity-flow 162→~100 (−10% of all night monster flow); fewer instant cap-floods | Horde nights slightly thinner; structures untouched |
| P5 | **De-duplicate limiters**: set APT `spawn.cfg enabled=disabled` in a shipped override *or* keep APT and document ServerCore-only tuning — pick one system of record after §9 shows which is actually acting at normal load | Removes the largest unknown in this audit; whichever remains becomes measurable via its own command (`/mobcaps` / APT report) | If APT was silently doing the per-world ceiling work on 15-player servers, disabling it raises world entity counts (per-type world caps gone) |
| P6 | **Keep breeding caps 24/32** (§6) pending the §9 pen test; if playtest wants bigger halls, villagers 24→32 (animals unchanged) | fewer manual second halls; breeder MSPT risk scales with count² in gossip/pathing — 32 is the ceiling I would not exceed without data | — |
| P7 | Leave Cataclysm/Aether/Deep Aether/Alex weights alone | §4 shows they are not the pressure drivers | — |

Explicitly **not** proposed: raising difficulty to hard (no user request; §7
shows effective difficulty already comes from composition), and touching
structure-spawner mods (§5.5 is per-structure, needs structure-specific playtest).

## 9. Boot measurement plan — RAM slot requested

**Request to coordinator: one server slot, Xmx6G** (proven size for this pack),
flock-held per the heavy-JVM rules (`/tmp/opencode/mineaeronatics/heavy-jvm.lock`,
holder file, ≥9 GiB available required). No boot will be started without the
slot reply. Sequence (single boot, ~90 min):

1. **Instance**: fresh copy of `/var/opencode-tmp/server-test-030` (already
   pack-exported + generated configs match shipped ServerCore) at
   `/var/opencode-tmp/mob-spawn-boot/`, `Xmx6G`, difficulty normal, sim 6/view 8
   as in inst-030 `server.properties`. One player (bot/human) stationary.
2. **Observables every 60 s** (log scrape): `/servercore status`, `/mobcaps`
   (resolves §4.4 Aether categories + dynamic %), spark MSPT/TPS summary,
   APT `entity_tracking_report.json` + load-level log lines (resolves §4.9
   `enabled=auto` behaviour), entity count by category.
3. **Scenes** (10 min each, `time set` between): plains surface day → night →;
   deep cave (Alex's Caves biome); nether; Aether (custom-category caps);
   one structure with spawners; one trial chamber if reachable.
4. **Blood-moon probe**: force night, wait/seed for a blood moon or use
   Enhanced Celestials commands if present; record `/mobcaps` monster count
   vs the 70 baseline — **answers whether 2.25×/4.5× multiplies cap or attempts**.
5. **Breeding A/B**: pre-built pens in the copied world — 30 villagers with
   beds/workstations, 40 cows + 40 pigs; breed to refusal and record the exact
   count at which births stop (expect 24/32 within 64 blocks, §6).
6. **Abort criteria**: MSPT >50 sustained 5 min or OOM → stop, kill JVM, report.
   Raw logs saved under the boot dir; summary table appended to this file.

Success = every §5 share/cap claim either confirmed or replaced by a measured
number, and P1/P2/P5 (§8) decidable without a second boot.

## 10. Unknowns this audit could not resolve from config

1. Vanilla chunk-scaling of ServerCore caps (§3) — needs `/mobcaps`.
2. Whether Enhanced Celestials multiplies cap or attempt rate (§4.8).
3. APT `enabled=auto` actual activation at normal load, and exact
   night-bonus/pass-rate composition (§4.9).
4. Aether custom MobCategories under ServerCore (§4.4).
5. Born in Chaos seasonal-event spawn procedures (Halloween/Krampus): frequency
   and whether they respect category caps — classes exist in jar, config does not.
6. Alex's Mobs Tweaks Omni and caravans: no spawn-weight config found in jar or
   generated config; treated as AI/immersion, flagged not proven.
7. `server-test-027` (tasked path) absent on this box; inst-030 used instead (§0).
   If 027 differs, its ServerCore keys were verified identical in the shipped
   override, which is what players run.

*Skipped: any JVM boot (by design — Phase 1), decompiling mod classes beyond
datapack/config extraction, and playtest judgement on P1–P7 (needs the §9 boot
and the user's taste). Risk: rolls-semantics (§3) and APT activation (§4.9) are
inferred from config comments/preset notes, not bytecode — both are listed as
boot observables rather than asserted.*

## Appendix A — Boot run 1 (2026-12-14, coordinator-approved slot, Xmx6G): FAILED, partial evidence

Run: flock held, fresh copy at `/var/opencode-tmp/mob-spawn-boot/`, `./run.sh nogui`,
mineflayer bot `MobBot`. Server reached `Done (43.715s)` at 17:10:25 with no
datapack OOM. The run then failed for harness reasons, not pack reasons:

1. **Bot never joined**: copied `server.properties` has `white-list=true`, so every
   login was kicked (`You are not white-listed on this server!`,
   `console.log` 17:10:40+). My bot's reconnect handler then multiplied login
   attempts (new timers per `start()`), flooding the server log (~100k lines in
   ~3 min) and driving APT load NORMAL→VERY_HIGH (avg 326.2ms, 17:11:11).
2. **JVM killed**: log ends `Killed` (SIGKILL, no `OutOfMemoryError`) at ~17:13:58.
   At 17:11:09 with **zero players** ServerCore status reported
   `RAM: 5554M/6144M` — 90% heap idle. Xmx6G is therefore not "proven" headroom for
   this instance under any additional load; a retry needs Xmx8G (13G was available;
   8+3 ≤ 13) or explicit acceptance of OOM-kill risk at 6G.
3. **Orchestrator flaw**: scene loops kept "running" against a dead stdin for ~35 min
   instead of aborting on `proc.poll()`. Slot was released cleanly (holder removed,
   no java/node leftovers verified).

Salvaged measured evidence (answers two §10 unknowns):

- **APT spawn feature activates unconditionally ~20s after start**
  (`Spawn manager: server started, waiting 20s before applying limits.` 17:11:02 →
  `Spawn limits are now active.` 17:11:29), despite `enabled=auto`. APT also warns
  its `spawn`/`items`/view/sim features remain enabled despite ServerCore overlap.
- **ServerCore dynamic raises distances when idle**: sim 6→10, view 8→9,
  chunk-tick 10, mobcap 100% by 17:13:41 (`/servercore status` in log).
- **`/mobcaps` requires a player** (`A player is required to run this command here`).

Retry requirements (requested from coordinator, not self-authorized):
`white-list=false` in the measurement copy; bot single-instance reconnect guard
(30s backoff, timers cleared on `end`); orchestrator aborts scenes within 30s of
server death; **Xmx8G requested** given 5554M/6144M idle-heap evidence above.

## Appendix B — Boot run 2 (2026-12-14, Xmx8G retry): server stable, bot impossible

Server at Xmx8G ran the full window stably (slot 17:56–18:48, `Done` 18:03:38,
clean `stop`, holder removed, no leftover JVM). The bot still never joined.
Whitelist fixes verified in the copy (`white-list=false`, `online-mode=false`),
and the kick reason this time is definitive:

> `neoforge.network.negotiation.failure.vanilla.client.not_supported` —
> "You are trying to connect to a server that is running NeoForge, but you are
> not. Please install NeoForge Version: 21.1.266" (bot-chat.log, 88 kicks at
> 30s backoff; console.log ServerConfigurationPacketListenerImpl).

NeoForge 21.1.266 jar strings confirm vanilla-client rejection paths
(`CheckExtensibleEnums`: "This server does not support vanilla clients as it has
extended enums…", `CheckFeatureFlags`: "…has custom FeatureFlags"), and no
allow-vanilla config key exists in `neoforge-server.toml`. A vanilla-protocol
bot (mineflayer) therefore **cannot** be the standing player against this pack.
No fake-player mod jar exists in any local instance (checked client-test-029,
server-test-ca mods; in-pack FakePlayer classes are Create deployer/Collective
internals, not player-list ServerPlayers). A real client concurrent with the
server breaches the RAM gate (server Xmx ≥6G + client ≈8G > 13G available).

### Per-scene verdicts (run 2)

| Scene | Verdict |
|---|---|
| S1 surface day | **NOT MEASURED** (no player). Server-only: ServerCore dynamic raised sim 6→10, view 8→10 by 18:13; mobcap 100% throughout idle |
| S2 surface night | **NOT MEASURED** (`time set night` ran; no player ⇒ no spawn pressure). Only 1× `Can't keep up` in the whole run (6118ms behind at 18:04:14, startup) |
| S3 cave y=-40 | **SKIPPED** by orchestrator (no bot position) |
| S4 nether | **NOT MEASURED** (tp to nonexistent MobBot = no-op; `/mobcaps` console = "A player is required") |
| S5 aether | **NOT MEASURED** (same) — Aether custom-category question (§4.4) remains open |
| Blood-moon probe | **INCONCLUSIVE**: ~24 night/day cycles executed server-side, no lunar event logged without a player; Enhanced Celestials probabilities registered at startup (console.log 18:04:15). Cap-vs-rate question (§4.8) remains open |
| Breeding pen | **SKIPPED** (no bot position). §6 verdict remains config-based; needs workstation playtest or a fake-player measurement copy |

### Heap evidence (new finding beyond P1–P6)

Xmx8G idle (no player) heap sawtooth sampled by `/servercore status`:
7711M (18:04) → 5035M (18:13) → 7578M (18:21) → 6490M (18:28) → 5360M (18:35) →
7592M (18:48) of 8192M. The shipped `user_jvm_args.txt` sets `-Xms6G -Xmx6G` while
its own comment says "6 GB OOMs during datapack load (verified 2026-12-13)" —
run 1 (SIGKILL at 5554M/6144M under login flood) is consistent with that warning.
Flagged for the coordinator; changing shipped heap is outside this item.

### P1–P6 evidence status after runs 1–2

- **P1** (monster 70→50 if saturated): NOT MEASURED — no saturation data without a player.
- **P2** (spawn-interval 1→2): NOT MEASURED.
- **P3** (Born weight ×0.5 datapack): config-only model stands (§5.1 shares unchanged).
- **P4** (Graveyard revenant group trim): config-only proposal stands.
- **P5** (choose one limiter): **PARTIALLY ANSWERED by measurement** — APT spawn
  limits activate ~20s post-start (run 1 log) and APT itself warns `spawn` remains
  enabled overlapping ServerCore; both systems are demonstrably active at once.
  Recommendation to pick one system of record stands, now on boot evidence.
- **P6** (keep breeding 24/32): NOT MEASURED by pen test (bot impossible, above).

### Remaining options (coordinator decision, no third boot self-authorized)

- **Option B (recommended):** close Phase 1/2 on the config model + run-1/run-2
  server evidence above; player-dependent verdicts (P1/P2/P6, blood-moon
  cap-vs-rate, Aether categories) move to workstation playtest per AGENTS.md
  (agent machine first, workstation playtest last).
- **Option C:** approve a third slot for a measurement copy with a dedicated
  fake-player mod added *to the copy only*, with a 5-minute sanity abort
  (fake player must appear in the player list and answer `/mobcaps`, else stop).
  Requires sourcing/vetting that jar first.

**User decision (2026-12-15, relayed by coordinator): Option B.** Phase 1/2
closes on the config model + server-boot evidence above. No third boot, no
fake-player copy. Player-present verdicts move to the workstation playtest
checklist below. P1–P6 remain **proposals**; no tuning is implemented until
playtest evidence + explicit user approval.

## Appendix C — Final summary & workstation playtest checklist

### Final summary

- Config model (§3–§6): ServerCore category caps bound counts (MONSTER 70
  dynamic 100→50→30%); composition at cap is dominated by Born in Chaos
  (~50% of night-plains monster flow, no config knob exists) and Graveyard
  (~18%, revenant packs); Cataclysm/Deep Aether natural pressure negligible;
  Alex's Mobs/Alex's Caves mainly reshape passive/cave composition under the
  same caps. Breeding caps verified shipped: villagers 24 / animals 32 per
  same type within 64 blocks (`overrides/config/servercore/config.yml:99-110`).
- Boot evidence (runs 1–2): APT spawn limiter activates ~20s post-start and
  overlaps ServerCore (P5 partially answered by measurement); Xmx6G idle heap
  reaches 5554M/6144M and was SIGKILLed under load in run 1, Xmx8G idle
  sawtooth 5.0–7.7G/8G was stable in run 2 — shipped heap args flagged, not
  changed by this item. Vanilla-protocol bots cannot join this NeoForge
  server (`vanilla.client.not_supported`), so all player-present scenes are
  deferred to the checklist below.
- P1–P6 (§8) unchanged as proposals. Nothing in `overrides/` was modified by
  this item.

### Workstation playtest checklist (real client, shipped pack settings)

Record per scene: date/time, `/mobcaps` output verbatim, `/servercore status`
(mobcap %, sim/view distance), MSPT/TPS from F3 or TabTPS, biome + light level,
and a screenshot of the surrounding area. Stay in one spot per scene; do not
fly between sampling points.

1. **Plains day (10 min, saturation baseline for P1/P6-context):**
   stand in open plains in daylight. Every 2 min run `/mobcaps` and
   `/servercore status`. Note CREATURE/AMBIENT counts vs caps (10 / 15) and
   which species fill them (vanilla vs Alex's Mobs). Verdict needed:
   does CREATURE pin at 10 within minutes of chunk load?
2. **Plains night (15 min, P1 evidence):** `/time set night` (or wait), stand
   in the dark in the open. `/mobcaps` every 2 min. Note MONSTER count vs the
   70 cap (and vs dynamic % if it drops), Born in Chaos vs vanilla vs
   Graveyard share by eye, and spawn refill speed after you clear a patch.
   Verdict needed: is MONSTER saturated >80% of sampled minutes (→ P1:
   70→50) and/or is MSPT >35 sustained (→ consider P2 spawn-interval)?
3. **Blood moon night (P-cap-vs-rate):** on a night the chat announces a
   Blood Moon (sleep is blocked), repeat `/mobcaps` every 2 min for 15 min.
   Decision rule: MONSTER count **above 70** (beyond dynamic %) ⇒ the 2.25×/
   4.5× multiplier raises the cap — treat blood moons as the top spike risk
   and re-open §8; count stays ≤70 but refill is visibly faster ⇒ attempt-rate
   multiplier only, no cap change needed. Repeat once on a Super Blood Moon
   if one occurs naturally.
4. **Cave / underground (10 min):** go below y=-40 away from torches, stand
   still in the dark. `/mobcaps` + note whether the pool is Alex's Caves taxa
   (expected §4.3) and any pack-size bursts from the 1.75× count modifier.
5. **Nether (5 min, sanity):** `/mobcaps` in the nether; confirm portal-piglin
   and Born scoped entries behave (no counts wildly above cap+32).
6. **Aether (10 min, §4.4 open question):** enter the Aether, stand on a skyroot
   island in daylight then dark. Run `/mobcaps` and record the **exact category
   names listed** — specifically whether aether custom categories
   (`aether_surface_monster` etc.) appear with counts/caps, or are absent
   (unmanaged). This decides whether a ServerCore category entry for Aether
   belongs in the tuning proposal.
7. **Breeding pens (P6 evidence, ~20 min):** 
   - Villagers: pen with ≥6 beds + workstations, food (bread/potatoes/carrots)
     available, carrot/bread-feed two farmer villagers repeatedly. Summon or
     transport in **30 villagers** total. Record the resident count at which
     new births stop within a 64-block radius (expect plateau at 24, §6) and
     whether refusals happen earlier for other reasons (beds/gossip).
   - Animals: separate pens, feed wheat to **40 cows** and (separately)
     carrots to **40 pigs** until births stop. Record plateau per type
     (expect 32 cows / 32 pigs, §6) and confirm the other species keeps
     breeding after the first plateaus (per-type semantics).
   - Verdict needed: confirm or refute 24/32 as shipped; only then revisit P6.
8. **Structure spot-check (optional, 10 min):** enter any spawner-bearing
   structure (dungeon, trial chamber). Note spawner burst rates vs the
   ServerCore `monster-spawners cap+32` expectation; trial chambers are the
   interesting case. Skip if time is short — this scene never had a headless
   equivalent either.

Feed results back per scene (scene number + `/mobcaps` numbers are enough).
P1/P2 decisions need scenes 1–2 (+3); P6 needs scene 7; the Aether category
entry decision needs scene 6 only.
