# HOLD resolution — 2026-11-23

Rechecked all 107 prior HOLD rows. The [decision ledger](candidate-reconsideration-ledger-2026-11-22.csv) records exact versions, file identifiers, hashes and remaining gates. Six stayed HOLD: Aeronautics Covers and Born in Chaos require JEI; Alexs Delight, Lightspeed and `data` have ambiguous identity; Better Nether has no matched 1.21.1 NeoForge artifact. Seven 1.21.1 Fabric-only candidates were rejected. Per-row resolution snapshots are in this file's Git history.

- Accepted only version-specific NeoForge 1.21.1 metadata. CurseForge file listings supplied versions and IDs, not publisher SHA-512; verify downloaded bytes before staging.
- Author release assets required JAR metadata inspection. Configured declared Fabric; Thaumaturge Additions 1.2.2 declared NeoForge and its SHA-256 matched. Tags alone do not prove source-to-JAR correspondence.
- Rejected false Modrinth matches for YUNG's Better End Island, Better Nether Fortresses, Configured Defaults, Surveyor Map Framework and Data Anchor; restored the real RightClickHarvest match.
