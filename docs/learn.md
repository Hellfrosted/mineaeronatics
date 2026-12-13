# Learn the pack

Read top to bottom the first time. Each concept builds on the ones before it. To install or change the pack today, start at the [quick start](building.md) and come back here for the why.

## Pack direction

**Problem:** flight technology can skip the progression, danger and logistics that make survival worth playing.

**Concept:** Create and Aeronautics anchor engineering, exploration and logistics. Keep basic flight accessible without programming. Avoid redundant storage and loot that skips progression. Target 10–15 players on the server and a five-year-old gaming laptop on the client. Shaders stay optional and off by default. The [gasbag maker](https://jagnat.github.io/aeronautics-gasbag-maker/) plans airships before building them.

**Unlocks:** every work order and known issue in the [pack catalog](pack-catalog-and-work-orders.md) is judged against this direction.

## Private snapshot

**Problem:** “the pack” drifts. A test result means nothing unless it names the exact files that were tested.

**Concept:** a *snapshot* is a frozen set of build inputs plus the archives built from them, identified by SHA-256. A *receipt* applies only to its exact archives. [Archive receipts](release-snapshot.md) are the evidence home; versions are named in the [Pakku manifest](../research/w10-pakku-slice/full-source/pakku.json), and every mod ever evaluated — with its in-pack mark — is listed in the [mod registry](../research/mod-registry.csv) (current pack only: [pack mods](../research/pack-mods.csv)).

**Unlocks:** the Pakku pipeline produces snapshots. The distribution gate judges them.

## Sides and overrides

**Problem:** a client-only mod on the server, or a server mod missing from single-player, breaks boot or silently changes the game.

**Concept:** every file has a *side* — client, server, or both. Stage reviewed files at their game-relative paths in the private Pakku inputs for that side, then refresh checksums with [`validate-pack.py`](reference.md#validate-pack.py). Tracked files under `overrides/`, [`side-overrides/`](../side-overrides/README.md) and [`defaultconfigs/`](../defaultconfigs/README.md) are references, not build inputs. Server-environment mods needed in single-player ship on both sides.

**Unlocks:** the Pakku pipeline; staging changes in [Contributing](../CONTRIBUTING.md).

## Pakku pipeline

**Problem:** Pakku's native exports are a reference list, not a runnable pair. Installing them directly gives the wrong pack.

**Concept:** Pakku [source](../research/w10-pakku-slice/full-source/) exports a projected pair, `client.mrpack` and `server.mrpack`. The server ZIP is built from that `server.mrpack` by [`build-server-zip.py`](reference.md#build-server-zip.py), never from Pakku's native server pack. Private `.pakku/` inputs are verified against [`overrides.sha256`](../research/w10-pakku-slice/full-source/overrides.sha256), and tracked Geology recipe fixes ship on both sides — not the experimental lowercase aliases.

**Unlocks:** [building](building.md) runs this pipeline. The gate below controls what may leave it.

## Verification and evidence

**Problem:** a clean boot proves almost nothing. Gameplay, terrain, multiplayer and performance can all be broken anyway.

**Concept:** the *fence* is [`tools/check.py`](reference.md#check.py): one check definition shared by contributors and CI, stopping at the first failure. A *receipt* from [`receipt.py`](reference.md#receipt.py) captures the command, exit code, output, versions, artifact hashes and environment. Dated records in [`research/`](../research/README.md) are evidence for their named inputs only. Local rendered joins and command-driven motion are not human flight tests.

<details>
<summary>Aside: reading dated evidence</summary>

A research record describes the inputs and conditions it names. Superseded builds and retired Packwiz commands stay readable as history; current claims link to current receipts.
</details>

**Unlocks:** work-order checks in the [pack catalog](pack-catalog-and-work-orders.md), and clearance of the gate below.

## Distribution gate

**Problem:** archives embed other people's work. A snapshot that boots is not automatically one that may be published.

**Concept:** publication is blocked until the owner designates an exact snapshot and channel, and rights, notices and platform rules are confirmed for every shipped reference and nested asset. Private development may continue. The [gate page](distribution-release-gate.md) is the checklist; this section is why it exists.

**Unlocks:** nothing ships until it clears. [Building](building.md) twice and comparing bytes is part of clearing it.

## Operating a private server

**Problem:** vendor defaults assume a public server. This pack is private, and its mods use the network and disk in ways defaults do not describe.

### Java runtimes

Java 25 on `PATH` runs [Pakku 1.5.0](https://github.com/juraj-hrivnak/Pakku/releases/tag/v1.5.0). Java 21 runs Minecraft. For [CVE-2026-114938](https://calif.io/java4shell/#recommendations), use a vendor build fixed for it, or set `-XX:-UseBASE64Intrinsics` for the client and in the HotSpot server's `user_jvm_args.txt`. Verify with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version` after a restart.

### Network exposure

Accept the EULA yourself in a fresh server directory. For remote playtest, enable online mode and an allowlist. Sable uses UDP on the Minecraft TCP port; verify a separate `UDP authentication complete` per client. Chunksmith's optional LOD downloads use TCP on game port + 1; restrict it to intended clients. Record network conditions.

### Worlds and rollback

Back up the complete world off-instance after a clean stop. Test a restore in a fresh instance of the same build. Keep the old server and its untouched save together for rollback. Fast Async Backups does not schedule backups and exposes backup and retention commands to non-ops; restrict or replace them before admitting untrusted players.

**Unlocks:** [installing a snapshot](building.md) safely. That is the whole journey: direction → snapshot → sides → pipeline → verification → gate → operation.
