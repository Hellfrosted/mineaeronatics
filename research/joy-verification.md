# Joy of Creation 1.2.1 — server probes (2026-11-16)

[Release `Z7bLLekT`](https://modrinth.com/mod/aeronautics-joy-of-creation/version/Z7bLLekT), SHA-512 `c001fa514007988b3f986f33436da7193798a8691be0b8f34b054c1b91d33bb8e4c78b77f568495083dd23ae53cec56fe4e6eb25af0bbacd4ebac20c690b7eee`. NeoForge 21.1.266, Java 21, disposable dedicated world with a private trial datapack.

- [Registrations and recipe](../server-baseline/evidence/joc-gameplay-proof.log): 36 registered blocks placed (16 balloons, 16 cross sails, four machines/seats), nine items verified in a chest. The asset names `player_direction` and `symmetric_cross_sail` were not registered blocks. A powered crafter consumed gray seat + gyroscopic mechanism and produced one gyroscopic seat without a player. 3,723 recipes and 3,179 advancements loaded.
- [Disabled feature control](../server-baseline/evidence/joc-feature-disabled-clean.log): `gyroscopicSeat = false` removed one recipe and one advancement. Identical pulse left both inputs and produced nothing. Recipe-book criteria are not a hard crafting progression gate.
- [Idle machines](../server-baseline/evidence/joc-machine-ticks.log): seeker, seeker table, shatter assembler and gyroscopic seat retained their block entities after ten seconds. No active machine operation.
- Create: Thrusters compatibility plugin selects mixins only if `createthrusters` loads; absent in this test. Main rope/shears mixins are required at priority 2000. Neither path was behavior-tested.

[Separate offline join](multiplayer-smoke.md) rendered two Joy assets and unlocked `joc:root` after an operator-given seeker. Neither test proves earned progression, flight, shaders or multiplayer load.
