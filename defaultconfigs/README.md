# Pack-controlled server defaults

Files here are the pack's defaults for NeoForge server-type configs (`*-server.toml`). The
loader copies them over generated values on startup, so a fresh dedicated server starts from
these instead of each mod's own defaults. Verified against the pinned loader on 2026-11-17:
`ConfigTracker` logged `Loading default config file from path .../defaultconfigs/create-server.toml`
and the value appeared in `config/create-server.toml` (`maxBlocksMoved = 1024`).

Files may be partial. Only keys the pack actually changes belong here; anything omitted keeps
the mod's own default, so a mod update that adds a setting is not silently pinned to an old
value. Do not copy a whole generated `*-server.toml` in here.

`defaultconfigs/` is shared by both sides in the loader, so `tools/build-pack.py` ships it in
both archives. A value that must differ between single-player and dedicated needs a
`side-overrides/` copy instead, which is the same split the TerraFirmaGreg pack performs for
`tfc-server.toml` (see [the study](../research/terrafirmagreg-modern.md)).

## Two structures, two limits

An earlier draft of this file described these as one system. They are not, and the distinction
is the whole point of the first entry:

| Structure | Assembled by | Config | Key | Mod default |
| --- | --- | --- | --- | --- |
| Create contraption | Pistons, Bearings, Gantries, Chassis | `create-server.toml` | `kinetics.contraptions.maxBlocksMoved` | 2,048 |
| Physics / Aeronautics craft | Physics Assembler, Swivel Bearing | `simulated-server.toml` | `maxBlocksMoved` | 128,000 |

Aeronautics ships go through the physics path, so the Create limit never applies to them.

## What is here and why

| File | Key | Mod default | Pack default | Reason |
| --- | --- | --- | --- | --- |
| `create-server.toml` | `kinetics.contraptions.maxBlocksMoved` | 2048 | 1024 | **Deliberate incentive, not a performance cap.** Lowering the ceiling on cheap Create contraptions pushes large builds toward the physics system, which models them properly and charges real cost for the mass. A player who wants a 1,500-block moving structure gets a better one, not a cheaper one. The Create limit stays well above any normal gantry rig, so ordinary contraptions are unaffected in practice. |
| `create_submarine-server.toml` | `hullStrength.shapeMaxBlocks` | 200000 | 40000 | **HYBRID-mode accuracy/performance tradeoff.** Ships above this block count skip hull shape analysis and fall back to CLASSIC per-block depths: cheaper, but the shape bonus (ribs, thick walls, rounded hulls holding more depth) no longer applies. Lowering it caps how much memory and time the analysis can consume. |

Read the exact comment strings before changing either value; both are quoted from the pinned
JARs and both differ from what an intuitive reading of the key name suggests.

- Create `maxBlocksMoved` is enforced by `AssemblyException.structureTooLarge` in
  `com/simibubi/create/content/contraptions/Contraption`. Comment: "Maximum amount of blocks in
  a structure movable by Pistons, Bearings or other means."
- Deep Seas `shapeMaxBlocks` is commented "HYBRID only: ships with more solid blocks than this
  skip the shape analysis and use CLASSIC depths," with "WARNING: the analysis of very large
  ships takes more memory and time."

## Deliberately left at mod defaults

Create `maxBeltLength`, `linkRange`, `maxRotationSpeed`, `hosePulleyBlockThreshold`; all
`aeronautics-server.toml` propeller and burner values; `simulated-server.toml`'s own
`maxBlocksMoved` (leaving the physics ceiling generous is the point of the Create change);
ServerCore `dynamic.enabled` (off, set deliberately in `pack/config/servercore/config.yml`);
`neoforge-server.toml` `removeErroringEntities` / `removeErroringBlockEntities` (false, so a
broken entity is visible rather than silently deleted).

### Considered and rejected

`towed-server.toml` `server.max_ropes_per_entity` was briefly set to 1 and removed. Despite the
`[server]` table name it is not a physics limit: the comment reads "Maximum number of tow-ropes
that can be attached to a single entity (animal/mob) at once." It caps mob rope trains, has no
bearing on craft load, and lowering it had no measured justification.

## Open before release

Both values are reasoned, not measured, and neither has been exercised past one boot with zero
players. The Deep Seas entry sits in a real relationship with `realisticMaxBlocks = 30000` in
the same file, which caps the REALISTIC solver; the two were not reconciled, and anyone
switching `pressureModel` should re-derive both. Record player-count and tick-time evidence
before treating either value as final.
