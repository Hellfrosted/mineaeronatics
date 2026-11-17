# Building experimental packs

Builds are for private development and testing. Review the [distribution release gate](distribution-release-gate.md) when preparing a public release.

The builder snapshots and validates the Packwiz index and every indexed file; it never refreshes or edits `pack/`. Use Python 3.11+ and the tested Packwiz revision (Go 1.24+ is needed to install it):

```sh
go install github.com/packwiz/packwiz@v0.0.0-20261014010756-170b22d78595
python3 tools/build-pack.py --packwiz "$(go env GOPATH)/bin/packwiz" --output /path/to/build-output
```

Any build whose archives are recorded as evidence must also pin the tool bytes with `--packwiz-sha256`, which refuses to run on a mismatch; see [the Packwiz pin](packwiz-pin.md) for the recorded digest and why a pseudo-version is not sufficient.

The output directory must be outside `pack/`. The command overwrites `client.mrpack` and `server.mrpack` there. Packwiz needs network access or a populated cache: it downloads mod files to obtain sizes and SHA-1 hashes. The builder verifies every exported reference against the indexed SHA-512 and URL, fails on missing or unexpected files, and refuses JAR overrides instead of redistributing mods. It also refuses two delivery shapes that produced unguarded duplicate copies in the TerraFirmaGreg archives: two references sharing an artifact basename, and any side override whose basename matches a reference. `tools/check-pack.py` reports both before a build is attempted. The result has stable ZIP order, metadata and JSON for identical inputs and resolved artifact metadata. Store a source revision and both archive hashes with any build; a changing working tree can produce a different valid snapshot. Network availability, Packwiz behavior and third-party file availability remain external dependencies.

The client archive includes client and both-side mods; the server archive includes server and both-side mods. Each includes shared indexed files under `pack/` and its own files from `side-overrides/client/` or `side-overrides/server/` at game-relative paths. Each archive also includes the repository license texts and generated-configuration notices under `mineaeronatics-licenses/`. Conflicting destinations fail. Side overrides are independently maintained source files, so review their history, licenses and intended side. Neither archive includes the other side's overrides. The builder supports SHA-512-pinned Modrinth CDN files and the exact pinned TMRV Updated 0.9.4 CurseForge CDN artifact. It verifies that file's size and SHA-512, references it only in the client archive, and does not bundle the JAR. This exception is for private development: Modrinth's upload validator does not accept that CDN, and other launchers may enforce host restrictions. Optional mods, other unsupported formats and embedded JARs are rejected.

For the Prism-specific auto-update distribution, build a separate preconfigured Prism instance for each supported desktop platform. Download the matching unmodified `packwiz-install` release binary and use the bundled MIT No Attribution notice:

```sh
python3 tools/build-prism-instance.py \
  --pack-url https://example.invalid/mineaeronatics/pack.toml \
  --platform linux \
  --binary /path/to/packwiz-install_linux_x64 \
  --output /path/to/build-output/mineaeronatics-prism-linux.zip
```

Use `windows` with the Windows executable and `macos` with the macOS binary. The resulting ZIP contains `instance.cfg`, `mmc-pack.json`, the platform-specific updater and its license. Import it into Prism Launcher; its pre-launch command runs the updater against the instance's Minecraft directory before each launch. This bundle is intentionally separate from `client.mrpack` and `server.mrpack`; each distribution channel needs its own supported, reviewed artifact. The current client archive is private-development only because Modrinth rejects the pinned TMRV CurseForge CDN URL. The builder does not download or silently replace the updater binary; record its upstream release URL and SHA-256 alongside each bundle.

### Pack-controlled server defaults

`defaultconfigs/` holds partial `*-server.toml` files that the NeoForge loader copies over the
values each mod generates, so a fresh dedicated server starts from the pack's defaults rather
than the mods' own. The builder ships this directory in **both** archives because the loader
shares it across sides. Only keys the pack deliberately changes belong there; anything omitted
keeps the mod default. Rationale for each entry is in
[defaultconfigs/README.md](../defaultconfigs/README.md), and the mechanism was verified against
the pinned loader rather than assumed — see
[the server ZIP evidence](../server-baseline/evidence/server-zip-validation.md).

### Bootable server archive

`server.mrpack` is a reference list, not a bootable server. To produce the archive an operator
can actually extract and start:

```sh
python3 tools/build-server-zip.py --source /path/to/build-output/server.mrpack \
  --output /path/to/build-output/server.zip
```

The builder verifies the pinned NeoForge installer SHA-256, runs `--installServer`, downloads
each server-side mod at its indexed SHA-512 and file size, applies the pack's overrides and
`defaultconfigs/`, and writes `server.properties`, `user_jvm_args.txt` and
`start.sh`/`start.bat`. It does not accept the EULA; the operator must review and set
`eula.txt` themselves. `libraries/` is included so the archive boots without a second install
step, which is why it is several hundred MB.

This ZIP contains resolved third-party mod JARs, so it is a distribution artifact and the
[release gate](distribution-release-gate.md) applies to it even though the reference
`.mrpack` does not embed mods. Rebuild hashes are not stable across runs: installer-generated
library bytes vary, so record the mod set and override bytes rather than the whole-archive
digest when the file is used as evidence.

Import the client `.mrpack` into a compatible launcher. The server `.mrpack` is a side-filtered Modrinth pack, **not** a bootable server or a NeoForge installer: use a server-capable mrpack installer that verifies hashes and handles NeoForge, then follow its setup instructions and independently accept the Minecraft EULA if appropriate. A specific server archive was installed with mrpack-install and booted in a fresh world; [the evidence](../server-baseline/evidence/mrpack-server-validation.md) records the archive hash, existing data errors and limits of that test. A separate [client installation and headless startup check](../research/client-mrpack-check.md) reached the main menu, and the [frozen-archive gate](release-snapshot.md) installed the pre-promotion server archive fresh, booted it, accepted a headless client join and stopped cleanly. The corrected-path server archive passed an isolated install and boot on 2026-11-17. The current client archive was separately installed and reached the first-run welcome screen, but was not world-tested; see the [snapshot record](../research/current-expanded-server-test.md) and [TMRV archive install](../research/tmrv-fork-archive-install.md). This does not verify gameplay or performance, and the client has not received a human playtest. Real-GPU play, signed-in accounts, flight, shaders and 10–15-player load remain unverified. Inspect archives and test both environments before any release. This process references mods rather than bundling their JARs, but does not itself grant permission to distribute included overrides or establish platform-specific terms; see the [distribution review](../research/distribution-review.md).

For the normal development loop, run the checks locally before pushing:

```sh
python3 tools/check-pack.py
python3 -m unittest discover -s tests -v
```

CI runs the same commands as a remote backstop on pushes and pull requests. It does not provide a check unavailable locally, and it does not publish packs or download third-party mods. Use the local commands for fast iteration; CI catches missed checks and verifies the repository in a clean runner.
