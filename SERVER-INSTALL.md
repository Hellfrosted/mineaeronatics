# Install a Mineaeronatics dedicated server

This guide installs a Mineaeronatics dedicated server from the GitHub pre-release. You install
NeoForge with the official installer, download the mods listed in the release's `server.mrpack`
from their publisher links, verify their hashes, and apply the pack's `overrides/`. No bundled
server archive or ZIP is published.

## Status and scope

Mineaeronatics is in pre-release playtesting on GitHub; it is not an official CurseForge or
Modrinth release yet. The GitHub pre-release ships `mineaeronatics-<version>-client.mrpack`,
`mineaeronatics-<version>-server.mrpack` and `SHA256SUMS`. Save the server asset as
`server.mrpack`; the commands below use that name.

`server.mrpack` is a reference list (mod downloads, hashes and the pack's `overrides/`), not a
bundle of mod JARs. This guide never asks you to obtain or share a prebuilt server directory or
ZIP.

## What you need

* **Java 21 or Java 25.** Both are supported. Check with `java -version`; if your default `java`
  is another version, use the full path to your Java 21/25 `java` binary in the commands below.
* **A fresh, empty server directory** on a machine with a stable internet connection during
  setup, and about 2–3 GB of free disk space (about 1.3 GB of mods, 180 MB of NeoForge libraries,
  then the world).
* **Enough memory for the JVM.** The server is configured for an 8 GB heap (`-Xms8G -Xmx8G`) and
  runs on the default G1 collector of Java 21 or Java 25. On Java 25, add
  `-XX:+UseCompactObjectHeaders` to `user_jvm_args.txt` (JEP 519; it shrinks object headers and
  lowered measured live heap by 7.6% / RSS by ~175 MB in the validated A/B; remove it on Java
  21, which has no compact headers). With this many mods the Java process itself uses about
  9.5–10.6 GB of resident memory (measured on the validated build; about 12.0 GB with the
  optional 10 GB Java 25 profile below), so the host needs at least 12 GB of RAM and 16 GB is
  recommended; leave RAM for the operating system and non-heap memory. 6 GB of heap is not
  viable for long play (no headroom, repeated stalls with a real client, and out-of-memory
  during datapack load). On a host with at least 16 GB RAM, Java 25 servers can instead use the
  validated higher-headroom profile `-Xms10G -Xmx10G -XX:G1HeapRegionSize=4M
  -XX:+UseCompactObjectHeaders` (lower idle heap pressure and fewer young pauses, at the cost
  of about 12 GB RSS). Do not try to run it on an 8 GB total machine.
* **The matching client pack** from the same pre-release for players to connect with.
* Linux/macOS commands are shown in `sh` form. On Windows, use `run.bat` instead of `run.sh`,
  and WSL or a comparable shell for the download snippet.

## Step 1 — Install NeoForge

The pack targets Minecraft 1.21.1 and the NeoForge version recorded in the release's
`server.mrpack` (`dependencies.neoforge`). For the current GitHub pre-release that is
**NeoForge 21.1.269**. Use the official NeoForge installer from the NeoForge Maven repository.
Check the version and SHA-256 below against your release before running it; a new pre-release
can move to a newer NeoForge build.

```sh
NEOFORGE_VERSION=21.1.269
NEOFORGE_SHA256=055acc0e97ab089923f47359a3d1395e11a5e571fe152ace0af1f27745d3696c
curl -fL -o "neoforge-${NEOFORGE_VERSION}-installer.jar" \
  "https://maven.neoforged.net/releases/net/neoforged/neoforge/${NEOFORGE_VERSION}/neoforge-${NEOFORGE_VERSION}-installer.jar"
sha256sum "neoforge-${NEOFORGE_VERSION}-installer.jar"
```

The SHA-256 must equal `NEOFORGE_SHA256` above (`055acc0e…d3696c` for 21.1.269). If it differs,
delete the download and get it from the URL above again. Do not run an installer whose hash does
not match.

Create an empty directory for the server and run the installer with `--installServer` pointing
at it:

```sh
mkdir -p /path/to/mineaeronatics-server
java -jar "neoforge-${NEOFORGE_VERSION}-installer.jar" --installServer /path/to/mineaeronatics-server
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
check that it installs the exact NeoForge version from `server.mrpack`, then continue with the
next step.

## Step 2 — Get the pack's server MRPACK

Download `mineaeronatics-<version>-server.mrpack` and `SHA256SUMS` from the same GitHub
pre-release as the client pack. Verify the download with `sha256sum -c SHA256SUMS` from the
download folder, then put the server MRPACK in your server directory as `server.mrpack` (the
examples below assume it is there). Do not use third-party rehosts or a copy bundled inside
someone else's server archive.

`server.mrpack` is a normal ZIP with two things you use:

* `modrinth.index.json` — the list of mod files (`files` with `path`, `downloads`, `hashes`,
  `fileSize` and `env`), the Minecraft/NeoForge versions (`dependencies`), and
* `overrides/` — the pack's configuration files, notices and a few bundled/patched mods.

Check the pack version before continuing:

```sh
unzip -p server.mrpack modrinth.index.json | jq '.dependencies'
```

It must print `"minecraft": "1.21.1"` and the same `"neoforge"` version you installed in
Step 1. If not, this guide does not match that release's NeoForge version; stop and use the
release's own instructions or install the NeoForge version printed here.

## Step 3 — Fetch and verify the referenced server mods

In the server directory, with `server.mrpack` present, run this copy-paste snippet (Linux/macOS
or WSL). It reads `modrinth.index.json` from the pack, skips entries whose `env.server` is
`unsupported`, downloads each remaining file from its `downloads[0]` publisher URL into `mods/`,
and checks both the SHA-512 and the exact file size from the pack before keeping the file. It
also refuses any entry whose `path` is not `mods/*.jar`. The snippet needs `unzip`, `jq`, `curl`,
`bash` and `sha512sum` and is written for Linux/WSL (GNU `xargs` and `stat`); on macOS or Windows
use WSL or adapt those two tools. The `bash <<'SH'` wrapper keeps the script's
`set -euo pipefail` out of your interactive shell:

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
`All server files verified.`. It downloads 8 files at a time; in validation, 576 files (about
1.3 GB) took about 1 minute 45 seconds. If any line reports `CHECKSUM MISMATCH`,
`SIZE MISMATCH`, an unexpected path or a failed download, stop. Do not start the server with a
partial `mods/` folder: delete `mods/` and run the step again from a clean directory.

Every download URL comes from `server.mrpack`. Do not substitute other mirrors or newer mod
versions, and do not "fix" a hash mismatch by editing the pack file; a mismatch means the file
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
Those four are the pack's bundled/patched mods, covered by the pack and its notices. Keep
`mineaeronatics-licenses/` in place: it carries third-party license texts, credits and notices
that the pack must preserve ([OVERRIDE-NOTICES](licenses/OVERRIDE-NOTICES.md)).

## Step 5 — Configure the server

### JVM settings and CVE-2026-114938 check

Replace the contents of `user_jvm_args.txt` (created by the installer) with:

```text
-Xms8G
-Xmx8G
-XX:+UseCompactObjectHeaders
-XX:-UseBASE64Intrinsics
-Dspark.useOsTmpDir=true
```

`-XX:+UseCompactObjectHeaders` requires **Java 25**; remove that line if the server runs Java 21.
Keep `-Xms` and `-Xmx` equal to avoid resize stalls; this server needs roughly 8 GB of heap.
6 GB of heap is not viable for long play: in a 25-minute single-client run the 6 GB heap stayed
at 56–94% used and the server stalled repeatedly, and 6 GB has run out of memory during
datapack load. Java 21 and Java 25 both default to the G1 collector with compressed oops, which
is the validated server configuration; do not add `-XX:+UseZGC` here because ZGC disables
compressed oops on both versions and raises memory use at the same heap size.
`-Dspark.useOsTmpDir=true` keeps spark's temporary files in the OS temp directory because
spark reads that switch only from the JVM system property, not from
`config/spark/config.json`.

`-XX:-UseBASE64Intrinsics` is the interim mitigation for CVE-2026-114938 on OpenJDK HotSpot
(Java 21 and Java 25). A vendor-fixed Java build does not need it, but keeping it is harmless.
Verify the setting from the server directory:

```sh
java @user_jvm_args.txt -XX:+PrintFlagsFinal -version | grep UseBASE64Intrinsics
```

The output must contain `UseBASE64Intrinsics = false` (for example
`bool UseBASE64Intrinsics = false {product} {command line}`). If it says `true`, fix
`user_jvm_args.txt` and check again before starting the server; check again after any Java
upgrade.

To diagnose pauses or memory growth, add
`-Xlog:gc:file=logs/gc.log:time,uptime,level,tags` to `user_jvm_args.txt` (low overhead; remove
it again if you do not want GC log files), run `jcmd <pid> GC.heap_info` as the same OS user as
the server process, or run `spark health --memory` in the server console when spark is
installed.

### server.properties

The installer does not create `server.properties`. Create it in the server directory with these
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
simulation-distance=8
spawn-protection=16
sync-chunk-writes=true
view-distance=12
white-list=true
```

This file is a starting point, not a pinned artifact: edit it freely. Lines starting with `#`
are comments. The first start rewrites the file with its own header and all default keys (the
file grows) while keeping your values; edit it while the server is stopped.

Points to keep in mind:

* `allow-flight=true` is required by the pack's flight content; leave it on.
* On a fresh public server keep `online-mode=true` and `white-list=true` (add allowed players
  with `whitelist add <name>` in the server console, or edit `whitelist.json` while stopped).
  Do not disable online mode to let unauthenticated players in.
* Change `server-port` only if you need a different port; if you do, use the same port number
  in the firewall guidance below. `level-type=minecraft\:normal` is the default world; see
  [Backups](#step-8-backups-and-updates) for the SRTG world preset note.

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
`config/voicechat/voicechat-server.properties` **before the first start** containing:

```properties
port=24454
```

Replace `24454` with your chosen port (for example `24455`). The mod fills in its other default
settings on first start and keeps your `port`. After the first start you can also edit `port=` in
the generated `config/voicechat/voicechat-server.properties` while the server is stopped. Do not
set `port=-1` (use the game port): the pack's Sable already uses UDP on the game port, and the
voice chat config warns that sharing it can crash the server.

## Step 6 — First start, whitelist and clean stop

From the server directory, start the server with the installer's start script:

```sh
cd /path/to/mineaeronatics-server
./run.sh nogui
```

On Windows, run `run.bat` from a Command Prompt in the server directory instead. Both scripts
run `java @user_jvm_args.txt @libraries/net/neoforged/neoforge/<version>/unix_args.txt` (or
`win_args.txt` on Windows), where `<version>` is the NeoForge version you installed, so `java` on
your `PATH` must be Java 21 or 25. If you need a different Java, pass its full path in the
equivalent direct command:

```sh
/path/to/java-21/bin/java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.269/unix_args.txt nogui
```

What to expect on the first start:

* Loading takes several minutes. On the validation machine the first start reached `Done` in
  about 4 minutes 20 seconds (about 3 minutes on the next start). Do not stop the server before
  it finishes loading.
* A startup this size prints many warnings and some stack traces (for example optional
  compatibility mixins looking for client-only classes). Startup succeeded when the console
  shows `Done (<seconds>s)! For help, type "help"`. If the process exits before that line, read
  `logs/latest.log` and fix the first error; do not start deleting mods at random.
* The pack's Mods Optimizer disables client-only mods on a dedicated server by renaming them
  from `*.jar` to `*.jar.client`. The validated build logged `Disabled 13 client side mods`;
  expect one `.jar.client` file per disabled mod. Leave the `.jar.client` files alone, and do
  not re-run the download step after this unless you are redoing a clean install.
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
more with `./run.sh nogui`, wait for `Done` again to confirm the existing world loads, and stop
cleanly a second time. A restart on the validation machine reached `Done` in about 1 minute
25 seconds (about 3 minutes total wall time).

## Step 7 — Network and firewall

Open these ports on the server machine (and in any hosting panel firewall):

| Port | Protocol | When |
|---|---|---|
| `25565` (or your `server-port`) | **TCP and UDP** | Always. Minecraft uses TCP; the pack's Sable airship networking uses **UDP on the same port**. A TCP-only firewall makes Sable time out after login. |
| `24454` (or your voice chat port) | UDP | Only if players use Simple Voice Chat (included). Change `port=` in the voice chat config if this conflicts with another service. |
| `25566` (or your `server-port` + 1) | TCP | Only if you enable the optional Chunksmith LOD downloads for intended clients. The pack ships `lodEnabled` as `false` in `config/chunksmith/config.json`; if you enable it, restrict this port to intended players. |

Do not expose RCON or query ports unless you have configured and need them; both are disabled by
default. Player machines need the matching client pack from the same pre-release and connect to
`<server-ip>:25565` (or your `server-port`). When a client joins, the server log shows a Sable
`UDP authentication complete` line for that client. If a player can join but Sable or airship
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
* Verify your backup schedule before admitting untrusted players, and restrict backup or
  retention commands to ops.
* To update to a new pre-release, follow the same steps with the new server MRPACK: keep a
  backup, replace the pack references and overrides as described above, and do not hand-edit or
  substitute pinned mod files. Boot checks do not validate in-place updates of an existing
  world; test the update on a copy first.

## What not to do

* **Do not publish, upload or share a bundled server archive.** This project does not publish a
  server ZIP. A self-built server directory or ZIP contains downloaded third-party mods and
  NeoForge/Mojang libraries; keep it private and never use it as a public server deliverable.
* **Do not package `libraries/` or your installed `mods/` folder for other people.**
  `libraries/` contains the Minecraft server jar and NeoForge libraries (Mojang/NeoForge terms).
  Each admin must run the official NeoForge installer and download referenced mods from their
  publisher links. Never put Mojang/NeoForge libraries or bundled third-party mod files into a
  public archive, MRPACK or download.
* **Do not use the client `.mrpack` as the server pack, and do not use third-party rehosts.**
  Use the release server MRPACK, fetch only its `downloads[0]` URLs, and never skip the
  SHA-512/size checks.
* **Do not kill the server process**, and do not copy `world/` while it is running. Stop with
  `save-all flush` then `stop`.
* **Do not set Simple Voice Chat `port=-1`** (sharing the game port conflicts with Sable's UDP).
* **Do not disable online mode or the whitelist on a public server.**

## Validation and limits

This install path was followed in clean directories on 2026-12-21 and again on 2026-12-29 with
the NeoForge 21.1.269 and mod-update build. The official NeoForge installer (SHA-256 verified)
installed with Java 21 and Java 25, every referenced server file was downloaded live from its
publisher URL and passed the SHA-512/size checks, all overrides were applied and verified, the
first start reached `Done` with a clean `save-all flush`/`stop`, and the restart reached `Done`
with the world preserved. On 2026-12-29 a fresh Java 21 boot reached `Done (151.356s)` with a
clean `stop`, and the matching client build reached resource reload. The exact reference and
override counts change between pre-releases; always trust the hashes in the release server MRPACK
and `SHA256SUMS`. A clean boot proves the install path starts and stops cleanly; it does not
prove gameplay, terrain, client joins or performance.

## For maintainers building the pack locally

The release pair (`mineaeronatics-<version>-client.mrpack`,
`mineaeronatics-<version>-server.mrpack`) comes from clean-clone builds of this repository. See
[BUILDING.md](BUILDING.md) for the staging and build steps
(`python3 pakku/stage-public-inputs.py NEW_WITNESS`, then
`bash tools/build-pakku.sh NEW_WITNESS /path/to/pakku-1.5.0.jar NEW_OUTPUT`). The build writes
the archives only; this manual guide is the supported server install path. `--modrinth-target`
also applies the Modrinth-channel projection defined in `pakku/full-source/export-pins.json`.
[`tools/build-server-zip.py`](tools/build-server-zip.py) builds a bootable dedicated-server ZIP
for local boot tests only; it is not a release asset.
