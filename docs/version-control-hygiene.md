# Version-control hygiene: ignore and attribute layout

This file is the reference for what Git tracks, ignores, and normalizes in this
repository. It records the audit behind the current `.gitignore` and
`.gitattributes`; update it when a toolchain or output directory changes.

## Ignore sources

| File | Scope | Notes |
| --- | --- | --- |
| `.gitignore` | repository-wide | Sectioned by producing toolchain; shared rules live only here |
| `ports/tailcraft/.gitignore` | Tailcraft port | Only rules that cannot apply outside that subproject |
| `.git/info/exclude` | this machine only | Not versioned; now only `pi-lens-seed-*`. Its old `AGENTS.md`/`/AGENT.md`/editor entries were removed because the root file carries them portably |
| `.openwikiignore` | OpenWiki index only | Fail-closed allowlist for the generated wiki; unrelated to Git |
| `.ruff_cache/.gitignore` | generated | Written by Ruff itself (`*`), not maintained by hand |

## Artifact producers and their output

Run everything on the agent machine; these paths are why the rules exist.

| Producer | Command | Output that must stay untracked |
| --- | --- | --- |
| Pakku pack build | `tools/build-pakku.sh PRIVATE_OVERRIDES PAKKU_JAR NEW_OUTPUT` | `.pakku-build.*/` scratch dirs, `*.mrpack`; the builder deliberately writes to a caller-chosen new directory |
| Server ZIP build | `tools/build-server-zip.py --source … --output …` | `*.zip` output at a caller-chosen path (`server.zip` by convention) |
| Compatibility datapack | `tools/compat-generate.py --mods … --output …` | A new `.zip`; refuses to overwrite |
| Tailcraft Gradle build | `ports/tailcraft/gradlew -p ports/tailcraft :mod:build` | `.gradle/`, `build/` (CI redirects Gradle home into `run/`) |
| Tailcraft Go helper | `ports/tailcraft/scripts/build-natives.sh`, `go test ./...` | `helper/tailcraft-helper`, `helper/bin/` |
| NeoForge dev runs | Gradle `runClient`/`runServer` in `ports/tailcraft/mod` | `mod/run/`, `mod/run-*/` |
| Packaged server/client instances | `server-baseline/install.py DIR`, `run/` instances | `run/` (78 GB locally), `server-baseline/runtime/`, `world*/`, `crash-reports/`, `logs`, `*.pid` |
| First server boot | a running server writes its own configs | `server-baseline/generated-config/` (canonical copies live in `defaultconfigs/` and `overrides/`) |
| Python tooling | `python3 tools/*.py`, `python3 -m unittest discover -s tests` | `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.venv/` |
| Local agents | `pi`, Codex | `.pi/`, `.codex/`, `AGENTS.md` (machine-local by decision, now via the root file instead of `.git/info/exclude`) |

No Node toolchain exists (no `package.json`), so the root file only reserves a
commented section for one.

## Decisions

- **`AGENTS.md` stays machine-local.** The exclusion moved from
  `.git/info/exclude` into the root `.gitignore` so a fresh clone behaves the
  same way instead of committing local agent instructions.
- **Evidence stays tracked.** `*.log` is ignored generally, with
  `!server-baseline/evidence/*.log` re-including the reviewed boot/validation
  logs (41 tracked, plus 3 tracked `.md` validation reports in the same
  directory, which are not caught by `*.log` at all). `*.log.gz` has no tracked
  exception, so that negation is documented but currently matches nothing; it
  stays so a new archived evidence log does not silently become untracked.
- **`/server-baseline/generated-config/` is ignored and untracked.** The six
  files added in the initial commit are byte-for-byte different from the
  canonical `overrides/config/` copies and nothing references them; a running
  server recreates them. No CI job, test, or doc reads that path.
- **`vendor/alternate-current/` stays tracked.** The patched JAR is a deliberate
  private-development artifact with recorded hashes in that directory's
  README; it is not build output.
- **`*.zip` is ignored.** No `.zip` is tracked anywhere; `build-server-zip.py`
  writes `server.zip`, and the datapack generator writes a datapack `.zip`.
  Both are build output, so the extension rule is safe.
- **Anchoring.** Unanchored `build/`, `world/`, `.gradle/`, `.idea/`,
  `.vscode/`, `.eclipse/` are intentional: Gradle and NeoForge place them at any
  depth, and the Tailcraft port keeps IDE state under `ports/tailcraft/`.
  Anchored rules are `/run/`, `/dist/`, `/.pi/`, `/.codex/`, `/.stfolder/`,
  `/server-baseline/runtime/`, `/server-baseline/compatibility-trial/`,
  `/server-baseline/generated-config/`, `/.pakku-build.*/`, `/.gitignore`
  targets like `/AGENTS.md`, `/.env*` — all top-level by design. A subproject
  that needs its own `run/` gets an unanchored rule in its own file.

## Text normalization (`.gitattributes`)

- `* text=auto eol=lf`: index is LF; checkouts are LF everywhere, so a Windows
  clone does not produce whole-file diffs.
- `*.sh`, `gradlew` → LF; `*.bat` → CRLF. `ports/tailcraft/gradlew.bat` was the
  only file stored as LF while needing CRLF; its blob is unchanged
  (`git add --renormalize` produced no diff) and the working copy is now CRLF.
- `research/pastebin-kp0rVbiX.txt` and `research/w11-candidate-shard-1.csv` are
  CRLF captures of external data: marked `-text` so their bytes are preserved
  while they stay diffable.
- `server-baseline/evidence/*.log` and `*.log.gz` are marked `binary` (they
  contain raw console output, including CR bytes); they were already stored
  unchanged.
- Binary types (`.jar`, `.mrpack`, `.zip`, `.gz`, images, media, `.hprof`,
  `.class`, fonts) are marked `binary`. No Git LFS: the tracked binaries are two
  small, deliberate files.

## Tracked files removed from the index

| Path | Why | Recovered by |
| --- | --- | --- |
| `server-baseline/generated-config/create_connected-common.toml` | First-boot config, differs from canonical `overrides/config/create_connected-common.toml` | Starting a server with that mod |
| `server-baseline/generated-config/create_connected-server.toml` | Same | Same |
| `server-baseline/generated-config/servercore/config.yml` | Same | Same |
| `server-baseline/generated-config/servercore/optimizations.yml` | Same | Same |
| `server-baseline/generated-config/sparsestructures.json5` | Same | Same |
| `server-baseline/generated-config/tectonic.json` | Same | Same |

The files remain on disk; only the index entries were removed.

## Verification performed

Ignore matrix, produced with `git check-ignore -q` (exit 0 = ignored, 1 = kept)
plus `git check-ignore -v` for the source rule. Note: `-v` alone is not a
reliable test — it prints the matching line and exits 0 even when that line is a
negation (`!`), so an earlier draft of this table mislabeled the `.env.example`
and `evidence/*.log.gz` rows. `-q`, `git ls-files -o --exclude-standard`, and
`git status --ignored=matching` are authoritative and agree with the table
below.

| Path | Result | Rule |
| --- | --- | --- |
| `run/x` | ignored | `.gitignore` `/run/` |
| `dist/x` | ignored | `.gitignore` `/dist/` |
| `tools/__pycache__/a.pyc` | ignored | `.gitignore` `__pycache__/` |
| `.venv/x` | ignored | `.gitignore` `.venv/` |
| `.gradle/x` | ignored | `.gitignore` `.gradle/` |
| `ports/tailcraft/build/x` | ignored | `.gitignore` `build/` |
| `x.log` | ignored | `.gitignore` `*.log` |
| `x.log.gz` | ignored | `.gitignore` `*.log.gz` |
| `server-baseline/evidence/core-boot.log` | kept | `.gitignore` `!server-baseline/evidence/*.log` |
| `server-baseline/evidence/x.log.gz` | kept | `.gitignore` `!server-baseline/evidence/*.log.gz` |
| `research/evidence/client.log` | ignored | `.gitignore` `*.log` (see open items) |
| `AGENTS.md` | ignored | `.gitignore` `/AGENTS.md` |
| `.pi/x`, `.codex/x` | ignored | `.gitignore` `/.pi/`, `/.codex/` |
| `.ruff_cache/x` | ignored | `.gitignore` `.ruff_cache/` |
| `hs_err_pid1.log` | ignored | `.gitignore` `*.log` |
| `.idea/x`, `.vscode/x`, `.stfolder/x`, `src.iml` | ignored | unanchored editor rules |
| `ports/tailcraft/.idea/x`, `ports/tailcraft/mod/.vscode/x` | ignored | same unanchored rules (regression found and fixed during re-audit) |
| `ports/tailcraft/run/x` | ignored | `ports/tailcraft/.gitignore` `run/` |
| `ports/tailcraft/mod/run/x` | ignored | `ports/tailcraft/.gitignore` `mod/run/` |
| `ports/tailcraft/helper/tailcraft-helper` | ignored | `ports/tailcraft/.gitignore` |
| `ports/tailcraft/tailcatmcdemo.mp4` | ignored | `ports/tailcraft/.gitignore` |
| `world/x`, `crash-reports/x`, `out.mrpack`, `server.zip` | ignored | `.gitignore` runtime/artifact rules |
| `server-baseline/generated-config/tectonic.json` | ignored | `.gitignore` `/server-baseline/generated-config/` |

The `.env*` (with `!.env.example`/`!.env.sample`/`!.env.template`),
`*.pem`/`*.jks`/`*.p12`/`*.pfx`, `id_rsa*`, and
`**/config/tailcraft/server.key` rules were confirmed the same way earlier in
the session. A later attempt to re-print that block was refused by the shell
safety net for containing credential-shaped paths; the rules were not changed
afterwards.

Other checks:

- `git ls-files -ci --exclude-standard` → empty (no tracked file is ignored),
  re-run after the editor-metadata fix.
- `git ls-files -o --ignored --exclude-standard` and
  `git status --ignored=matching`: the ignored set matches the matrix above;
  the only non-ignored untracked files are this audit's own new files plus the
  other session's staged `overrides/openloader/...` additions.
- `git ls-files --eol`: the only index/checkout difference is
  `ports/tailcraft/gradlew.bat` under `eol=crlf`, which is correct; no text file
  is stored as CRLF except the two intentional `-text` captures.
- `git status --porcelain` shows only this work plus a separate, already-running
  session's staged Pakku cutover (`pack/` → `overrides/`). Nothing was committed
  here, so that work is untouched.
- `python3 -m ruff check tools tests` → clean (Ruff 0.17.5, matching CI).
- `python3 -m unittest discover -s tests` → 36 tests, OK.
- `python3 tools/audit-pakku.py --inventory` → exit 0.

## Open items

- `research/evidence/client-multiplayer-session.log` is cited by
  `research/multiplayer-smoke.md` but was never tracked and stays ignored by
  `*.log` (pre-existing, unchanged by this audit). Either track it with a
  negation for `research/evidence/*.log`, or change the citation. Left as-is
  because the previous intent was clearly to keep raw client logs out of Git.
- `research/w2-*.md` cite scripts and results under `../run/w2-benchmark/`,
  which `/run/` ignores by design. Those citations only resolve on a machine
  that still has that directory.
