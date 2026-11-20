# W10 Pakku cutover — 2026-11-19

Pakku cutover commits: local `main` `1cc59e5d35aad3a888eb7fb73067cff48781016f`; W10-only private `main` `2b113ecfc712909ae5b4f376cc897615b0e6be49`. Last verified Packwiz snapshot: `2356d775061a152ea7520cc59524715ef024550f` (equivalent build inputs on private history at `38e4a6f`); it contains the current Create: Geology 6.0.1 pin (`zCYakOlg`) on both sides. This is not the delivered W5 snapshot. See [active build instructions](../docs/building.md) and the [earlier migration investigation](w10-pakku-migration.md).

## Gates

- Two independent Pakku builds matched frozen Packwiz in the full unfiltered manifest and override comparison. Each runnable ZIP came from the projected server MRPACK and matched the Packwiz ZIP byte-for-byte. No native ServerPack output was used. Toolchain: Pakku 1.5.0 JAR SHA-256 `4fdbd8423698b59d19d71195dcde1b65da6432b6d67ea38fc74aefd9062aa201`, Python 3.13.5, OpenJDK 25.0.5.1 (Pakku) and 21.0.13.1 (server ZIP). Agent receipt: `run/w10-migration.B7Sy5V/parity.log`.
- The exact projected client (139 references and 39 overrides verified) joined a fresh dedicated server ZIP at agent loopback TCP 25590. The client rendered terrain and HUD, the server still listed the player after 94 seconds and saved all dimensions, and the server exited 0. JVMs and Xvfb were stopped, the test port was clear, and the runtime lock was released. Receipt: `run/w10-migration.B7Sy5V/runtime/{harness.log,server.log,client.log,world-90.png}`. The 43 known Geology recipe parse errors reproduced (17 `create_geology`/`tfmg` IDs); this is not progression, multiplayer load, or workstation evidence.
- [GitHub-hosted CI run 44634683198](https://github.com/Hellfrosted/mineaeronatics/actions/runs/44634683198) passed on `2b113ecfc712909ae5b4f376cc897615b0e6be49` with the same validation workflow, tools, tests and Pakku inputs as the cutover commit. Offline inventory, Ruff, and 84 tests passed; no private paths, archives or witnesses were uploaded to CI. The dedicated runner is no longer a gate.
- With owner approval, fresh Prism 11.1.1 fetched the exact client MRPACK via a five-minute signed GET from the agent’s private MinIO service. Unsigned GET returned 403. The cached archive digest, all 178 installed files and Minecraft 1.21.1 / NeoForge 21.1.266 matched. The disposable profile and temporary bucket were removed, authenticated HeadBucket returned 404, and no Prism/Xvfb process remained. Receipt: `run/w10-migration.B7Sy5V/prism-local/{private-first-install-confirmed.log,private-first-install-inventory.json}`. Prism update and save-preserving rollback were made optional and not run; the offline prototype is not evidence for them. No public release or W5 replacement.

| Archive | Packwiz SHA-256 | Pakku SHA-256 |
| --- | --- | --- |
| Client MRPACK | `785cf177d17d135e1eb29e88c7901d677446ae45daa79c6da32f86aa447c5e36` | `05e97233172288b888dd90d476c641d8755d1002ce207ccaa988f5efbb02cb0d` |
| Server MRPACK | `d2058241ccd31e1a343f89ae97f16fdf4526430a20de9a4154ae075397c2bba3` | `379b0549c912690fd047c88fddcc0af6994ddb2b5fd411f5f59489261b685fe7` |
| Runnable server ZIP | `2e783e2f53ccd97657c90c3575b8c4c5d3447fc30560545794e9d78894e9bd1d` | same |

## Active main verification

A fresh build from local `main` at `36dc5863e5c328678cd26b3adae277a1d6f6e4b2` reproduced both Pakku MRPACK digests and the runnable server ZIP digest above. The offline inventory, workflow lint, Ruff and 84 tests passed. The byte-identical client remains covered by the Prism acquisition and in-world receipts; no repeat install or launch was required. Agent receipt: `run/w10-migration.B7Sy5V/active-main.tq3lUt/verification.log`. With owner approval, private `origin/main` fast-forwarded to `94f7acbe74c2581a739ce91076485dcff0982522` (W10-only Pakku cutover commit `2b113ecfc712909ae5b4f376cc897615b0e6be49`). [Main CI run 44664142499](https://github.com/Hellfrosted/mineaeronatics/actions/runs/44664142499) passed. The private branch preserves identical verified build inputs; its Packwiz baseline `38e4a6f913190d6d280fa84cd74d4505969390e4` can substitute for `2356d775061a152ea7520cc59524715ef024550f` in the rollback command below. No pack archives, unrelated local commits or agent-state directories were pushed.

### Agent-only receipt reconciliation (2026-11-20 UTC)

`run/followup-20261120.zxcUz3/reconcile.log` rechecked the retained two-build parity outputs, the active-main rebuild, and all three Packwiz rollback archives. Both projected MRPACKs still match the frozen Packwiz pair semantically, and the runnable server ZIP still matches byte-for-byte. There is no build-input or tool diff between cutover `1cc59e5`, verified `36dc586`, current local `fabdb63`, and `origin/main` at `94f7acb`. The exact localhost runtime receipt therefore applies to the current build; no duplicate build or launch was needed. No hosted CI, delivery, or Prism checks were run in this follow-up.

## Exact build-path rollback

Run from the repository on the agent machine. This restores the last verified Packwiz build path **in scratch**, without resetting `main`, switching a player instance, or touching saves. Go 1.24+ can build Packwiz at `v0.0.0-20261014010756-170b22d78595`; for the exact verified build use the retained Linux amd64 binary, SHA-256 below. Use Python 3.13.5 and OpenJDK 21.0.13.1 for the tested server ZIP. Keep approved local binary inputs available on the agent; do not bypass existing publisher pin verification.

```sh
set -eu
repo=$(git rev-parse --show-toplevel)
scratch=$(mktemp -d)
packwiz=/absolute/path/to/verified/packwiz
java21=/absolute/path/to/java21/bin/java
mkdir "$scratch/src"
# Use 2356d775061a152ea7520cc59524715ef024550f in the original agent checkout.
git -C "$repo" archive 38e4a6f | tar -x -C "$scratch/src"
cd "$scratch/src"
python3 tools/check-pack.py
python3 tools/build-pack.py --packwiz "$packwiz" \
  --packwiz-sha256 468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3 \
  --output "$scratch/out"
python3 tools/build-server-zip.py --source "$scratch/out/server.mrpack" \
  --output "$scratch/out/server.zip" --java "$java21"
(cd "$scratch/out"; sha256sum --check --strict \
  "$repo/research/w10-pakku-slice/frozen.sha256")
```

The rollback rehearsal rebuilt all three archives from an isolated copy of that ref and verified all three Packwiz digests. Agent receipts: `run/w10-migration.B7Sy5V/rollback-proof.Pb1sy3/{build.log,verified-sha256.log}`. The build log ends with a checksum invocation using the wrong path prefix; the separate verification log records the corrected command's three passing results. To make Packwiz authoritative again, make and review a new commit restoring the Packwiz build/validation/CI/docs from the verified baseline; do not reset shared history or silently downgrade an existing instance.
