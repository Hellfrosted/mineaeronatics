# Mod additions — 2026-12-16 (user request)

Status: pair built and fresh dedicated-server boot verified. Client join/GUI/gameplay untested. No publication approval; distribution gate remains blocked. Local artifacts are under `/var/opencode-tmp/mods-add-20261216/`, outside Git.

## Decision and pins

User requested adding these Modrinth mods (all 1.21.1 NeoForge, `BOTH` sides, `update_strategy: NONE`; exact version, URL, sha512 and sha1 in `pakku/full-source/pakku-lock.json`):

| Mod | Project ID | Version | File | License | Notes |
| --- | --- | --- | --- | --- | --- |
| Exposure: Polaroid | `WEWiqYkW` | `1.1.6` (`WfVyzdJL`) | `exposure_polaroid-neoforge-1.21.1-1.1.6.jar` | MIT | Requires Exposure (`hB899VmG`), already pinned at 1.9.21 |
| Scholar | `fX4dIQCo` | `1.2.11` (`HyAU2rtB`) | `scholar-neoforge-1.21.1-1.2.11.jar` | GPL-3.0-only | |
| Horseman | `qIv5FhAA` | `1.5.15` (`DIRZhymX`) | `horseman-neoforge-1.21.1-1.5.15.jar` | MIT | |
| Chalk | `YWGP4Y1d` | `2.0.6` (`PQDWhBtq`) | `chalk-neoforge-1.21.1-2.0.6.jar` | MIT | |
| Chalk: Chars | `YnpOJT0H` | `1.0.1` (`xDozkIFm`) | `chalk-chars-1.0.1.jar` | MIT | Body requires Chalk 2.0+ (installed 2.0.6); Modrinth 1.0.1 metadata has no required dependency entry |
| Sooty Chimneys | `b3w1XM9H` | `1.3.5` (`prx2oU0O`) | `sootychimneys-neoforge-1.3.5.jar` | MIT | |
| Thief | `dGtSkt4t` | `1.2.7` (`ktolTeGZ`) | `thief-neoforge-1.21.1-1.2.7.jar` | GPL-3.0-only | |

Not added: Exposure Catalog (user: "no catalog"), Monobank (user: "skip Monobank also"), Envelope (deferred for a separate logistics/balance trial). Existing Exposure (`hB899VmG`, 1.9.21) was already in the pack.

Inputs changed: `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, `research/candidate-trials/build_mod_registry.py` (direct-add provenance and parent overrides), and the regenerated `research/mod-registry.csv` / `research/pack-mods.csv`. No override or config change.

## Verification

- `python3 tools/validate-pack.py`: `export pins and override checksums valid`.
- Fence with Ruff 0.17.5 (`/home/debian/.local/share/mineaeronatics-venv/bin/python tools/check.py --self-test && ... tools/check.py`): self-test passed, Ruff passed, export pins/checksums valid, CSV schemas valid (5 files), 56 unit tests passed.
- Pair build (`tools/receipt.py --label "seven mod additions pair build"`):
  `bash tools/build-pakku.sh /var/opencode-tmp/diorama-20261215/private /home/debian/.t3/projects/mineaeronatics/run/gm/2026-12-04-promote-trials/pakku-1.5.0.jar /var/opencode-tmp/mods-add-20261216/pair`
  - `client.mrpack`: 660 mod files, 48,469,916 bytes, sha256 `10d5b06cb4d29db055e3f1251ca72c75b2da5ddc43197ef570a4942c4adb901e`
  - `server.mrpack`: 614 mod files, 48,447,207 bytes, sha256 `7ae4625fbec7b4b7f634b35f174131ce0a3b5dd875155f1626ec51c01d693e65`
  - Both archives contain all seven new JARs with matching sha512 prefixes and no catalog/monobank/envelope files.
- Server ZIP (`python3 tools/build-server-zip.py --source pair/server.mrpack --output server.zip --java /usr/lib/jvm/java-21-openjdk-amd64/bin/java`): 618 server mods, 1027 entries, 1794.7 MB, sha256 `a29b5e512c0f014831e8e774b635008f9d4695fc8c1286a28ed06c31b9d0255c`.
- Fresh dedicated boot (`tools/receipt.py --label "seven mod additions fresh dedicated boot" -- bash /var/opencode-tmp/mods-add-20261216/boot.sh`): gate `MemAvailable` 12,625,652 kB; `Done (73.366s)` at `04:32:46`; Tailcraft ready at `04:32:57`; `save-all flush` saved all dimensions; clean stop `SERVER_EXIT=0` at `04:33:08`; exit code 0. All seven mods appeared in the loaded mod list (`chalk`, `chalk_chars`, `exposure_polaroid`, `horseman`, `scholar`, `sootychimneys`, `thief`). `Mods Optimizer` printed a non-fatal "Unable to read manifest" warning for `chalk-chars-1.0.1.jar`; it still loaded and reported its mod id. Existing log noise (Integrations/API, Curios, KleeSlabs, Trying/Out etc.) appeared as before; no boot failure from the new mods.

## Untested / limits

- Client join, menu/creative-tab rendering, recipe/book UI, Chalk/Chars glyph rendering, Thief witness/reputation behavior, and dedicated multiplayer gameplay were not run.
- Publication/distribution gate remains blocked; these are private candidate inputs only.
