# W4 — Four-candidate trial (2026-11-17)

GA2-free snapshot based on `6e9d8caffa7962c50fa4f174af320a43a9c0765b`. Archive SHA-256: client `c0e5320ad7adbb14ee291cc2c47856dee1ce4bf6006c2c75e0179d5d531e7c4f`, server `b3921127c33bc833f63792a2a789b93fa8a078fdea247c94e30cb5c9b03ec0ba`. Both installed into fresh side directories with archive digest checks. ImmediatelyFast/ModernFix only reformatted their config; JARs did not change.

- **Both sides:** Copycats+ 3.0.11 `zLlVJXf0`, Sound of Steam 0.9.2.1 `mv1qcsse`, Another Furniture 4.0.3 `cugGiMKt`, Train Lights 1.2.0 `nZ2FO2DF`.
- **OpenLoader fixes:** Sound of Steam texture alias removes the missing haunted-whistle particle warning. Catwalk uses `copycats:copycat_board` to avoid `Unknown block: copycats:copycat_catwalk`; the shared backing block also gives the board `sable:mass` and `sable:volume` of `0.25`. No physics parity claim.
- **Runtime:** NeoForge 21.1.266 / Temurin 21.0.13+9. Server `Done (12.326s)`, clean stop; Xvfb client started in 45.553 s. Same archives later passed one offline loopback join and save. First Quick Play attempt stalled on a loader warning with an extra runtime symlink in staging; the archives were unchanged.
- **Still open:** AllTheLeaks `1.1.16+1.21.1-neoforge` skipped the Citadel `CitadelServerData.dataMap` patch (`RuntimeException: VarHandler is null`); no matching maintainer disposition. Sound of Steam schematic/audio and train-light behavior, furniture placement, Sable physics, authenticated play and load untested.

Local inputs, installed-file digests, logs and join receipt at `run/w4-current-combined/evidence/`.
