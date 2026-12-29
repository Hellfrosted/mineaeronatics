# Install a Mineaeronatics dedicated server

This is the manual, reference-based install guide for running a Mineaeronatics dedicated server.
You install NeoForge 21.1.269 with the official NeoForge installer, download the exact mod files
that the release's `server.mrpack` references from their publisher links, verify their hashes, and
apply the pack's `overrides/`. No bundled server archive is used or published.

## Status and scope

The project's distribution gate is still blocked
([distribution gate](AGENTS.md#distribution-gate)): no public release is approved yet and no server
`.mrpack` is published. This guide is the planned manual install path for when the pack is
published, and for maintainers who already have a `server.mrpack` built from a reviewed checkout.
If you do not have an official release `server.mrpack` or one produced by the pack's build
pipeline, stop here and wait for publication. The guide explains how to get a `server.mrpack`
below; it never asks you to obtain or share a prebuilt server directory or ZIP.

## What you need

* **Java 21 or Java 25.** Both are supported. Check with `java -version`; if your default `java`
  is another version, use the full path to your Java 21/25 `java` binary in the commands below.
* **A fresh, empty server directory** on a machine with a stable connection to the internet
  during setup, and about 2–3 GB of free disk space (about 1.3 GB of mods, 180 MB of NeoForge
  libraries, then the world).
* **Enough memory for the JVM.** The server is configured for an 8 GB heap (`-Xms8G -Xmx8G`);
  a server this size with roughly 580 mods needs about 8 GB of heap. 6 GB is not viable for long
  play (it runs out of memory during datapack load). Leave additional RAM for the operating
  system and non-heap memory; do not try to run it in an 8 GB total machine.
* **The matching client pack** from the same release/channel for players to connect with.
* Linux/macOS commands are shown in `sh` form. On Windows, use `run.bat` instead of `run.sh`,
  and WSL or a comparable shell for the download snippet.

<a id="step-1-install-neoforge-211266"></a>
## Step 1 — Install NeoForge 21.1.269

The pack targets Minecraft 1.21.1 and NeoForge **21.1.269** (the `dependencies` in
`server.mrpack`). Use the official NeoForge installer from the NeoForge Maven repository.

Download the installer and check its SHA-256:

```sh
curl -fL -o neoforge-21.1.269-installer.jar \
  https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.269/neoforge-21.1.269-installer.jar
sha256sum neoforge-21.1.269-installer.jar
```

The SHA-256 must be:

```text
055acc0e97ab089923f47359a3d1395e11a5e571fe152ace0af1f27745d3696c
```

If it differs, delete the download and get it from the URL above again; do not run an installer
whose hash does not match.

Create and enter an empty directory for the server, then run the installer with
`--installServer` pointing at that directory:

```sh
mkdir -p /path/to/mineaeronatics-server
java -jar neoforge-21.1.269-installer.jar --installServer /path/to/mineaeronatics-server
```

The installer downloads the Minecraft/NeoForge libraries it needs and ends with
`The server installed successfully`. Your server directory now contains:

```text
libraries/          NeoForge and Minecraft libraries (do not redistribute this folder)
run.sh              start script for Linux/macOS (created by the installer)
run.bat             start script for Windows (created by the installer)
user_jvm_args.txt   JVM options; you will edit this in Step 5
```

The installer does not create `server.properties`, does not create `eula.txt`, and does not
accept the Minecraft EULA for you. If you use a hosting panel that offers a NeoForge installer,
verify it installs exactly NeoForge 21.1.269, then continue with the next step; this project does
not provide a prebuilt server archive or one-click server package.

## Step 2 — Get the pack's server MRPACK

Put the release's `server.mrpack` in a folder of your choice (the examples below assume it is in
your server directory). When the pack is published, get it from the same release/channel as the
client pack; do not use third-party rehosts or a copy bundled inside someone else's server
archive. Until publication, the only legitimate source is a build of a reviewed checkout — see
[For maintainers building the pack locally](#for-maintainers-building-the-pack-locally).

`server.mrpack` is a normal ZIP with two things you use:

* `modrinth.index.json` — the list of mod files (`files` with `path`, `downloads`, `hashes`,
  `fileSize` and `env`), the Minecraft/NeoForge versions (`dependencies`), and
* `overrides/` — the pack's configuration files, notices and a few bundled/patched mods.

Check the pack version before continuing:

```sh
unzip -p server.mrpack modrinth.index.json | jq '.dependencies'
```

It must print `"neoforge": "21.1.269"` and `"minecraft": "1.21.1"`. If it does not, this guide
does not match that release; stop and use the release's own instructions.

## Step 3 — Fetch and verify the referenced server mods

In the server directory, with `server.mrpack` present, run this copy-paste snippet (Linux/macOS
or WSL). It reads `modrinth.index.json` from the pack, skips entries whose `env.server` is
`unsupported`, downloads each remaining file from its `downloads[0]` publisher URL into `mods/`,
and checks both the SHA-512 and the exact file size from the pack before keeping the file; it
also refuses any entry whose `path` is not `mods/*.jar`. It needs `unzip`, `jq`, `curl`, `bash`
and `sha512sum` and is written for Linux/WSL (GNU `xargs` and `stat`); on macOS or Windows use
WSL or adapt those two tools. The `bash <<'SH'` wrapper keeps the script's `set -euo pipefail`
out of your interactive shell:

```sh
bash <<'SH'
set -euo pipefail
mkdir -p mods
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
unzip -p server.mrpack modrinth.index.json > "$work/index.json"
jq -r '.files[] | select(.env.server != "unsupported")
       | [.path, .downloads[0], .hashes.sha512, (.fileSize | tostring)] | @tsv' \
  "$work/index.json" > "$work/files.tsv"
echo "Fetching $(wc -l < "$work/files.tsv") server files..."
export FETCH_WORK="$work"
xargs -d '\n' -P 8 -I{} bash -c '
  IFS=$'"'"'\t'"'"' read -r path url sha512 size <<< "$1"
  case "$path" in mods/*.jar) ;; *) echo "unexpected path: $path" >&2; exit 1 ;; esac
  tmp=$(mktemp "$FETCH_WORK/dl.XXXXXX")
  curl -fsSL --retry 3 -A "Mineaeronatics server install" -o "$tmp" "$url"
  actual=$(sha512sum "$tmp" | cut -d" " -f1)
  if [ "$actual" != "$sha512" ]; then echo "CHECKSUM MISMATCH: $path" >&2; exit 1; fi
  actual_size=$(stat -c %s "$tmp")
  if [ "$actual_size" != "$size" ]; then echo "SIZE MISMATCH: $path" >&2; exit 1; fi
  mv -f "$tmp" "$path"
  echo "OK $path"
' _ {} < "$work/files.tsv"
echo "All server files verified."
SH
```

The snippet prints one `OK mods/...` line per verified file and must end with
`All server files verified.`. It downloads in parallel (8 at a time); in validation, 576 files
(about 1.3 GB) took about 1 minute 45 seconds. If any line reports `CHECKSUM MISMATCH`,
`SIZE MISMATCH`, an unexpected path or a failed download, stop: do not start the server with a
partial `mods/` folder. Delete the `mods/` folder and run the step again from a clean directory.

Every download URL comes from `server.mrpack`. Do not substitute other mirrors or newer mod
versions, and do not "fix" a hash mismatch by editing the pack file: a mismatch means the file
is not the pinned file.

## Step 4 — Apply the pack's overrides

`overrides/` in the pack contains the pack's config files, default configs, license/notice
texts, and four bundled/patched mods under `overrides/mods/`. Copy its contents into the server
directory, preserving paths. First check that the overrides do not try to replace files the
installer created (this should print nothing):

```sh
unzip -l server.mrpack 'overrides/*' | grep -E 'overrides/(server\.properties|user_jvm_args\.txt|run\.sh|run\.bat|eula\.txt)$' || true
```

Then extract and copy:

```sh
tmp=$(mktemp -d)
unzip -q server.mrpack 'overrides/*' -d "$tmp"
cp -a "$tmp/overrides/." .
rm -rf "$tmp"
```

After this, the server directory has `config/`, `defaultconfigs/`, `kubejs/` and
`mineaeronatics-licenses/`, and `mods/` has four extra JARs from the pack
(`MagicLib-...jar`, `alternate_current-...jar`, `mineaero_core-...jar`, `tailcraft-...jar`).
Those four are the pack's bundled/patched mods, which are covered by the pack and its notices.
Keep `mineaeronatics-licenses/` in place: it carries third-party license texts, credits and
notices that the pack must preserve ([OVERRIDE-NOTICES](licenses/OVERRIDE-NOTICES.md)).

## Step 5 — Configure the server

### JVM settings and CVE-2026-114938 check

Replace the contents of `user_jvm_args.txt` (created by the installer) with:

```text
-Xms8G
-Xmx8G
-XX:-UseBASE64Intrinsics
-Dspark.useOsTmpDir=true
```

`-Xms` and `-Xmx` are kept equal to avoid resize stalls; a server this size with ~650 mods
needs roughly 8 GB of heap (6 GB runs out of memory during datapack load, verified
2026-12-13) and targets 10–15 players on a small Create base. `-Dspark.useOsTmpDir=true` keeps
spark's temporary files in the OS temp directory because spark reads that switch only from the
JVM system property, not from `config/spark/config.json`.

`-XX:-UseBASE64Intrinsics` is the interim mitigation for CVE-2026-114938 on OpenJDK HotSpot
(Java 21 and Java 25); if you use a vendor-fixed Java build it is not required, but keeping it
is harmless. Verify the setting from the server directory:

```sh
java @user_jvm_args.txt -XX:+PrintFlagsFinal -version | grep UseBASE64Intrinsics
```

The output must contain `UseBASE64Intrinsics = false` (for example
`bool UseBASE64Intrinsics = false {product} {command line}`). If it says `true`, fix
`user_jvm_args.txt` and check again before starting the server; check again after any Java
upgrade.

### server.properties

The installer does not create `server.properties`; create it in the server directory with these
pack starting values:

```properties
allow-flight=true
enforce-secure-profile=true
enable-command-block=false
difficulty=normal
gamemode=survival
level-name=world
level-type=minecraft\:normal
max-players=15
max-tick-time=180000
motd=Mineaeronatics
online-mode=true
player-idle-timeout=0
prevent-proxy-connections=false
pvp=true
server-ip=
server-port=25565
simulation-distance=6
spawn-protection=16
sync-chunk-writes=true
view-distance=8
white-list=true
```

This file is a starting point, not a pinned artifact: edit it freely. Lines starting with `#`
are comments, and the first start rewrites the file with its own header and all default keys.

Points to keep in mind:

* `allow-flight=true` is required by the pack's flight content; leave it on.
* On a fresh public server keep `online-mode=true` and `white-list=true` (add allowed players
  with `whitelist add <name>` in the server console, or edit `whitelist.json` while stopped).
  Do not disable online mode to let unauthenticated players in.
* Change `server-port` only if you need a different port; if you do, use the same port number
  in the firewall guidance below. `level-type=minecraft\:normal` is the default world; see
  [Backups](#step-8-backups-and-updates) for the SRTG world preset note.
* The first start rewrites `server.properties` to add all default keys (the file grows); your
  values are kept. Edit it while the server is stopped.

### Accept the Minecraft EULA

Read the Minecraft EULA at <https://aka.ms/MinecraftEULA> yourself. If you agree to it, create
`eula.txt` in the server directory containing exactly:

```text
eula=true
```

If you do not create `eula.txt`, the server creates it with `eula=false` and stops instead of
starting. This guide and the pack never accept the EULA for you.

### Simple Voice Chat port (optional)

The pack includes Simple Voice Chat, which uses UDP port **24454** by default. That is fine on a
dedicated host with the port free. If another program on the machine already uses UDP 24454 (for
example another game server), choose a free UDP port and create
`config/voicechat/voicechat-server.properties` **before the first start** with just:

```properties
port=24454
```

Replace `24454` with your chosen port (for example `24455`). The mod fills in its other default
settings on first start and keeps your `port`. After the first start you can also edit `port=` in
the generated `config/voicechat/voicechat-server.properties` while the server is stopped. Do not
set `port=-1` (use the game port): the pack's Sable already uses UDP on the game port and the
voice chat config warns that sharing it can crash the server.

## Step 6 — First start, whitelist and clean stop

From the server directory, start the server with the installer's start script:

```sh
cd /path/to/mineaeronatics-server
./run.sh nogui
```

On Windows, run `run.bat` from a Command Prompt in the server directory instead. Both scripts
run `java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.269/unix_args.txt` (or
`win_args.txt` on Windows), so `java` on your `PATH` must be Java 21 or 25. If you need a
different Java, pass its full path in the equivalent direct command:

```sh
/path/to/java-21/bin/java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.269/unix_args.txt nogui
```

What to expect on the first start:

* Loading takes several minutes: on the validation machine the first start reached `Done` in
  about 4 minutes 20 seconds (about 3 minutes on the next start). Do not stop the server before
  it finishes loading.
* A startup this size prints many warnings and some stack traces (for example optional
  compatibility mixins looking for client-only classes). The signal that startup succeeded is
  the line `Done (<seconds>s)! For help, type "help"` in the console. If the process exits
  before that line, read `logs/latest.log` and fix the first error; never start deleting mods at
  random.
* The pack's Mods Optimizer disables client-only mods on a dedicated server by renaming them
  from `*.jar` to `*.jar.client` (in the validated build it logged `Disabled 13 client side
  mods`). This is expected: `mods/` ends up with about 580 files (about 567 active `*.jar` plus
  13 `*.jar.client`). Leave the `.jar.client` files alone, and do not re-run the download step
  after this unless you are redoing a clean install.
* The first start creates `world/`, generates default config files, expands `server.properties`
  and creates empty `whitelist.json` / `ops.json` / `banned-*.json`. Keep the server running
  while you add players in its console:

```text
whitelist add <playerName>
op <playerName>
```

Stop the server cleanly from the console when you are done; do not kill the process:

```text
save-all flush
stop
```

Wait for `All chunks are saved` and for the process to exit (exit code 0). Then start it once
more with `./run.sh nogui` and wait for `Done` again to confirm the existing world loads, and
stop cleanly a second time. A restart on the validation machine reached `Done` in about
1 minute 25 seconds (about 3 minutes total wall time).

## Step 7 — Network and firewall

Open these ports on the server machine (and in any hosting panel firewall):

| Port | Protocol | When |
|---|---|---|
| `25565` (or your `server-port`) | **TCP and UDP** | Always. Minecraft uses TCP; the pack's Sable airship networking uses **UDP on the same port**. A TCP-only firewall makes Sable time out after login. |
| `24454` (or your voice chat port) | UDP | Only if players use Simple Voice Chat (included). Change `port=` in the voice chat config if this conflicts with another service. |
| `25566` (or your `server-port` + 1) | TCP | Only if you enable the optional Chunksmith LOD downloads for intended clients. The pack ships `lodEnabled` as `false` in `config/chunksmith/config.json`; if you enable it, restrict this port to intended players. |

Do not expose RCON or query ports unless you have configured and need them; both are disabled by
default. Player machines need the matching client pack from the same release/channel and connect
to `<server-ip>:25565` (or your `server-port`). When a client joins, the server log shows a
Sable `UDP authentication complete` line for that client; if a player can join but Sable/airship
behaviour times out, check that UDP on the game port is open before looking at mods.

## Step 8 — Backups and updates

* **Back up only after a clean stop, and copy the world off the server machine.** After
  `save-all flush` + `stop` and process exit, the whole world is the `world/` folder (all
  dimensions are inside it), together with `server.properties`, `user_jvm_args.txt`,
  `whitelist.json`, `ops.json` and any custom files in `config/`. Copy the complete `world/`
  folder off-instance, and test a restore in a fresh same-build server before relying on it.
  Keep the old server directory and an untouched save together for rollback.
* **SRTG world preset:** if your world was created with the SRTG world preset
  (`terraintool:continents`, from Sprez's Realistic Terrain Generator), the SRTG world settings
  are stored in `world/terraintool/world.json` inside the save. Copying all of `world/` includes
  it; never delete that file from a world that uses SRTG.
* Back up before every update, and keep the old server directory and world together.
* Verify your backup schedule before admitting untrusted players and restrict backup/retention
  commands to ops.
* Updating to a new pack release follows the same steps with the new `server.mrpack`: keep a
  backup, replace the pack references/overrides as described above, and do not hand-edit or
  substitute pinned mod files. In-place updates of an existing world are not validated by the
  boot checks; test the update on a copy first.

## What not to do

* **Do not publish, upload or share a bundled server archive.** This project does not publish a
  server ZIP. The private `server.zip` built by maintainers for boot tests
  ([`build-server-zip.py`](AGENTS.md#build-server-zip.py)) contains downloaded third-party mods
  and NeoForge/Mojang libraries; it is private-only under the blocked distribution gate and must
  never be published publicly or used as a public server deliverable.
* **Do not package `libraries/` or your installed `mods/` folder for other people.** `libraries/`
  contains the Minecraft server jar and NeoForge libraries (Mojang/NeoForge terms); each admin
  must run the official NeoForge installer and download referenced mods from their publisher
  links. Never put Mojang/NeoForge libraries or bundled third-party mod files into a public
  archive, MRPACK or download.
* **Do not use the client `.mrpack` as the server pack, and do not use third-party rehosts.**
  Use the release's `server.mrpack`, fetch only its `downloads[0]` URLs, and never skip the
  SHA-512/size checks.
* **Do not kill the server process**, and do not copy `world/` while it is running; always stop
  with `save-all flush` then `stop`.
* **Do not set Simple Voice Chat `port=-1`** (sharing the game port conflicts with Sable's UDP).
* **Do not disable online mode or the whitelist on a public server.**

## Validation and limits

This guide was followed in a clean directory on 2026-12-21 using a build of the current checkout
(`server.mrpack` SHA-256
`40fd37e5df16100c802783fd6123421187030de6287dad1008ab68a3a2398bf5`, 576 server references and
914 override files): the official NeoForge 21.1.266 installer (SHA-256 verified) installed with
Java 21 and Java 25, all 576 referenced files were downloaded live from their publisher URLs and
passed the SHA-512/size checks, all 914 overrides were applied and verified, the first start
reached `Done (154.813s)` on Java 21 with a clean `save-all flush`/`stop`, and the restart
reached `Done (82.840s)` on Java 25 with the world preserved. The current Modrinth-channel
projection from this checkout has 555 of those mod entries (it omits the 21 split-out
references) and 918 override files (base 914 less the removed `thaumaturge-common.toml` plus
the channel-only `minea-modrinth-fixes` pack and projected `tmrv_plugins.json5`); the steps are
identical. Receipt and dated evidence are in
[issue #25](https://github.com/Hellfrosted/mineaeronatics/issues/25).

After the 2026-12-29 NeoForge 21.1.269 and mod update build (`server.mrpack` SHA-256
`7be5ebb92bbb6e6ebe065ae130ce2f0917e42333786533a1325991f56f57d746`, 554 server references and
616 override files) the dedicated-server path was verified again with the official NeoForge
21.1.269 installer (SHA-256 verified): a fresh Java 21 boot reached `Done (151.356s)` and a clean
`stop` (rc=0); the matching client build reached resource reload and `blocks.png-atlas`.
Receipts are in [issue #71](https://github.com/Hellfrosted/mineaeronatics/issues/71). A clean
boot proves the install path starts and stops cleanly; it does not prove gameplay, terrain, client
joins or performance.

## For maintainers building the pack locally

The release `server.mrpack` comes from the pack build pipeline
([snapshots and the pipeline](AGENTS.md#snapshots-and-the-pipeline)). The
[`build-pakku.sh`](AGENTS.md#build-pakku.sh) script writes `client.mrpack` and `server.mrpack`;
with `--modrinth-target` it produces the Modrinth-channel projection (it omits the 21 split-out
pins, so the server MRPACK references 555 instead of 576 mods, and applies channel-only
overrides: 918 server / 922 client override files instead of 914 / 918). The script only writes
the archives: this manual guide is the supported server
install path, and the private `server.zip` built by
[`build-server-zip.py`](AGENTS.md#build-server-zip.py) remains a private boot-test artifact
under the [distribution gate](AGENTS.md#distribution-gate).
