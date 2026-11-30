# Modrinth pin audit — 2026-11-16

The 33 original mod pins, the two staged [flight candidates](candidate-promotion-audit.md) and Complementary r5.9.3 were the newest files returned by the [Modrinth API](https://docs.modrinth.com/api/operations/getprojectversions/) for Minecraft 1.21.1 / NeoForge (Iris for the shader). This was listing recency, not runtime approval. The per-file table remains in Git history; use `python3 tools/audit-pakku.py` for the live pack.

- Automated Logistics 0.7.0 (`ESwTkggq`) names Aeronautics 1.2.1 in its API dependency, but its changelog names 1.3.0 and the frozen pack loaded with 1.3.2. That does not verify route playback, docking or cargo.
- OpenLoader `Szobbnyh` lists Prickle and Bookshelf in the API, but the JAR requires Prickle only and booted without Bookshelf. Iron's Spells `slKLosTb` lists no API dependencies, but its JAR requires GeckoLib, playerAnimator, Curios and Iron's Lib.
- Use the API channel, not the filename: Iris `KduFYu4t` was marked release despite `beta.1` in its name. Test the Complementary/Euphoria pair together.
