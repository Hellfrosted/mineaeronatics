# W9 Tailcraft NeoForge 1.21.1 port

## Status

The Fabric-to-NeoForge port is implemented in `ports/tailcraft/`, and the reproducible
native/Gradle build and isolated runtime checks passed. A controlled full-pack A/B
reproduced the pre-menu Accessories renderer crash without Tailcraft and with the exact
built Tailcraft JAR. Pinning a standalone Accessories release clears it: beta49 let the
full pack reach its menu, generate a world, and host a Tailcraft LAN session, and the
current release (beta54, now pinned) also reaches the menu and loads a full-pack world.
This does not approve adding Tailcraft to the pack or distribution. Details and exact
hashes are in `research/w9-accessories-control.md`; isolated validation data remains
under `run/w9-accessories-control/` and `run/acc54-client/`.

The ModDevGradle development server generated `online-mode=false` in its isolated
`server.properties`. Tailcat and vanilla direct joins below therefore validate routing,
forwarding, lifecycle, and Minecraft protocol paths with the development `Dev` profile;
they do not validate authenticated player login. No real account credentials were used.

## Upstream revisions and issue review

- Preferred source: `RefinedChicken/tailcraft`, commit
  `31328bf18bc54f8b42b27efbeb6e23624eea9c80` (2026-11-13).
- Original reference: `tailscale/tailcat-for-minecraft`, commit
  `c561a896f3e48c98bde36b0a810b29f560b074a5` (2026-08-26).
- The Tailcraft history shares the original source lineage at commit
  `caf799075a8a03448ea67eedd568733210f1aa22`. Tailcraft adds a dedicated-server mode,
  stable server identity/configuration, `/tailcraft` and `/tc` commands, integrated LAN
  sharing, client tunneling in the multiplayer resolver, stricter platform extraction,
  and helper retry/cleanup behavior.
- The helper pins `github.com/tailscale/tailcat` to pseudo-version
  `v0.7.1-0.20261105151022-e00cdde6ff78` (commit `e00cdde6ff78`) and `tailscale.com` to
  `v1.105.0-pre.0.20261013225543-fb79793d99f5` (commit `fb79793d99f5`); both have module
  and content hashes in `ports/tailcraft/helper/go.sum`.
- GitHub's issues API returned no issue reports for Tailcraft. The original Minecraft
  repository has one closed issue about its demo video and no open issue reports. No
  upstream maintainer discussion was found that changes the requested port's scope.
- The upstream Minecraft README describes Tailcat for Minecraft as a prototype and
  unsupported by Tailscale. Tailcraft retains that relationship in its README and
  preserves the BSD-3-Clause license notice for Tailscale contributors and Josiah
  Raymond. Its source license is retained and the NeoForge JAR build is configured to
  include a copy in `META-INF/`.
- Full-pack startup originally exposed a failure in existing mod setup. Aether 1.5.10 bundles
  Accessories `1.1.0-beta.48+1.21.1`; the nested JAR SHA-256 is
  `a66d62a241c53478a1dfc68381f8476cfb8a6107c2c190b7710f0cdadd839405`. Its matching
  upstream tag is `1.1.0-beta.48+1.21.1-neoforge`, commit
  `97d63df25da3220de52769fdab4f819bcc20cddd`. That source wraps renderer creation in
  [`EntityRenderersMixin`](https://github.com/wisp-forest/accessories/blob/97d63df25da3220de52769fdab4f819bcc20cddd/common/src/main/java/io/wispforest/accessories/mixin/client/model/EntityRenderersMixin.java)
  in `method_32174` and `method_32175`; the local crash says its `attemptToSaveRoot1`
  wrapper cannot find the remapped `lambda$createEntityRenderers$26` target. The crash
  occurs in Accessories before the menu and does not name a Tailcraft mixin. The controlled
  A/B confirmed it reproduces both without and with Tailcraft. GitHub issue
  searches for the exact target and mixin returned no matching report. Accessories
  [issue #387](https://github.com/wisp-forest/accessories/issues/387) is open but concerns
  `FabricLoader` on the common side in beta.53, not this beta.48 client injection; its
  maintainer replies provide no disposition for this crash.
- A clean first server launch logged the vanilla `server.properties` missing-file error
  before generating the properties file and then reached `Done`. Exact-text searches of
  Mojang's public issue tracker returned no matching report. Headless client boot logged
  missing Flite/OpenAL errors; it still reached the main menu and a generated world. The
  client ran under Xvfb with software rendering and no audio device; these were not
  classified as Tailcraft failures.

## Pinned runtime and exact API inspection

The pack pins Minecraft 1.21.1 and NeoForge 21.1.266 (`pack/pack.toml`). I inspected the
installed exact artifacts before porting client hooks:

| Artifact | SHA-256 | Inspection |
| --- | --- | --- |
| NeoForge 21.1.266 universal JAR | `5bea2a49d1d661159ad966c983543c21531a94760dd3db13544752a25e54dd14` | `META-INF/neoforge.mods.toml` declares `loaderVersion="[3,]"`; this informed the port's compatible loader range. |
| NeoForge 21.1.266 server JAR | `1e2d1236b58e4a975382a365fc6b91e2f2583a18fb3c4119700e17724b5f6331` | Exact server artifact used by the pack's installed runtime. |
| NeoForm 1.21.1 `20240808.144430` merged mappings | `8d9ab3435fb12104d3cc9cb303c085acef80db8fa5127285a204e99cf24b25ab` | Exact NeoForge mapping bundle for this Minecraft patch. |
| Installed client 1.21.1 `20240808.144430` SRG JAR | `a649bd3ce77f122d0f83ae1b37b4b303e662470f928b9bee5fbc76580805ffd4` | Inspected exact class and method signatures with a class-file parser; no game code was modified. |

Relevant client class signatures read from that installed JAR:

- `net.minecraft.client.multiplayer.resolver.ServerAddress` has `getHost()`,
  `isValidAddress(String)`, and `hostAndPort`.
- `ServerNameResolver.resolveAddress(ServerAddress)` is the resolver used by list pings
  and connection setup. The Tailcraft hook diverts only validated `tc...` addresses.
- `ResolvedServerAddress.from(InetSocketAddress)` makes Minecraft connect to the
  helper's loopback listener.
- `net.minecraft.client.server.IntegratedServer.publishServer(GameType, boolean, int)`
  is the pinned 1.21.1 LAN-open hook. The UI target is `ShareToLanScreen`; the edit and
  direct-connect screens are `EditServerScreen` and `DirectJoinServerScreen`.

For the source-side selector crosswalk, the pinned Yarn 1.21.1 build 3 Javadocs map
`ServerAddress` to official `gax`, `AllowedAddressResolver` to `gaz`,
`Address` to `gaw`, and `IntegratedServer.openToLan(GameMode, boolean, int)` to
`MinecraftServer.a(Ldct;ZI)Z`. The NeoForge installed artifact's named signatures above
were used for the implementation rather than carrying Fabric names into the port.
The crosswalk is available in the [pinned ServerAddress Javadoc](https://maven.fabricmc.net/docs/yarn-1.21.1%2Bbuild.3/net/minecraft/client/network/ServerAddress.html), [AllowedAddressResolver Javadoc](https://maven.fabricmc.net/docs/yarn-1.21.1%2Bbuild.3/net/minecraft/client/network/AllowedAddressResolver.html), and [IntegratedServer Javadoc](https://maven.fabricmc.net/docs/yarn-1.21.1%2Bbuild.3/net/minecraft/server/integrated/IntegratedServer.html).

Current official documentation consulted through Context7:

- [NeoForge mod files and entrypoints](https://docs.neoforged.net/docs/gettingstarted/modfiles/)
- [NeoForge physical-side separation](https://docs.neoforged.net/docs/concepts/sides/)
- [NeoForge event buses](https://docs.neoforged.net/docs/concepts/events/)
- [NeoForge command registration](https://docs.neoforged.net/docs/misc/commands/)
- [NeoForge ModDevGradle](https://github.com/neoforged/ModDevGradle)
- [Gradle reproducible archives and Java toolchains](https://docs.gradle.org/current/userguide/best_practices_security.html)

## Port changes

- Replaced Fabric Loom and Fabric metadata/entrypoints with ModDevGradle and
  `neoforge.mods.toml`, pinned to NeoForge 21.1.266 and Minecraft 1.21.1.
- Split common, physical-client, and dedicated-server `@Mod` entrypoints. The persistent
  host is registered only on a physical dedicated server; an integrated server is shared
  only when the player arms the Tailcraft toggle in the vanilla Share to LAN screen.
- Ported lifecycle and command registration to NeoForge events. Server admins retain the
  `/tailcraft address`, `/tailcraft regenerate confirm`, and `/tc` commands.
- Ported the multiplayer address field and resolver hooks to the pinned client classes.
  Regular DNS/IP addresses continue through vanilla's resolver. Minecraft online-mode,
  whitelist, bans, and permission behavior are left unchanged; the Fabric-only development
  offline-auth switch was removed.
- Kept native helper extraction checksum-verified and process cleanup explicit. Idle client
  tunnels are closed after 60 seconds, LAN-host helpers stop when the integrated server
  ends or the client shuts down, and dedicated-server helpers stop on server shutdown.
- Moved Gradle/Go outputs, caches, run directories, and temporary files to
  `run/w9-tailcraft/`; source and notices remain under `ports/tailcraft/`.

## Reproducible commands

Run from the project root. The tested Temurin JDK 21 and pinned Go toolchain, dependency
caches, temporary data, compiled output, game directories, and logs are on the project
disk:

```sh
mkdir -p run/w9-tailcraft/tmp
export JAVA_HOME="$PWD/run/w9-tailcraft/toolchains/temurin-21.0.13+9"
export PATH="$JAVA_HOME/bin:$PWD/run/w9-tailcraft/toolchains/go1.27.4/bin:$PATH"
export GRADLE_USER_HOME="$PWD/run/w9-tailcraft/gradle-home"
export TMPDIR="$PWD/run/w9-tailcraft/tmp"
export GOCACHE="$PWD/run/w9-tailcraft/go-cache"
export GOMODCACHE="$PWD/run/w9-tailcraft/go-mod-cache"
ports/tailcraft/scripts/build-natives.sh
(cd ports/tailcraft/helper && CGO_ENABLED=0 go test ./...)
ports/tailcraft/gradlew -p ports/tailcraft --no-daemon :mod:build
```

The build script pins Go 1.27.4 and verifies the official Go archive checksum. The current
official Go download index contains the requested Linux x86-64 archive and reports SHA-256
`7226736c2339719cda28fbf3a54d71aa63bcefe376e98cef00034268dab24840`.
The tested Temurin 21.0.13+9 Linux x64 JDK archive SHA-256 is
`d7f5d5cf865a2902b70ff549b97586a7d3f234e016f041ab447ea740c7d66d1c`. The system's
`/usr/lib/jvm/java-21-openjdk-amd64` had a Java runtime but no `javac`; using it first
failed NeoForm's Java 21 recompile. The verified JDK archive above supplied the compiler.

Built JAR location: `run/w9-tailcraft/gradle-build/mod/libs/`.
Helper binaries and checksums: `run/w9-tailcraft/native-bin/` and
`run/w9-tailcraft/native-resources/`.

Artifact SHA-256:

| Artifact | SHA-256 |
| --- | --- |
| `tailcraft-0.1.0-neoforge.1.21.1.jar` | `f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2` |
| `tailcraft-0.1.0-neoforge.1.21.1-sources.jar` | `940777997180a345de80c0d35c4431d5c3db0cc12d2f4c2be37b66b36877cbed` |
| Native `checksums.json` | `ca9a1aa9e9b4f379acf87bcd5a8fc3cd94c74a81e3fe70e8dd626c32e13892cf` |
| Full-pack crash report (Accessories startup mixin) | `e0e39b40df69a8f6a4a4e176f82672a25ffa16b36566d5ca2733937d10ba1b4b` |

Native helper SHA-256:

| Target | SHA-256 |
| --- | --- |
| `darwin-amd64/tailcraft-helper` | `c4e2c5229e40a8b816ecf7370f1c56eb30fe6c692f4eace8a96edc5dcc62bfcf` |
| `darwin-arm64/tailcraft-helper` | `0a43586fffa7cfae756f2a1b02768d31314d6465688f61b2135ea3bc08fe4293` |
| `linux-amd64/tailcraft-helper` | `8cc656ace7e2fad2301ff30e00ad6b5dafafb094cf6704c5e40aa6272af75a27` |
| `linux-arm64/tailcraft-helper` | `f4acd49696d59fafb3ce4af5977f9869044de94ad2ad0f674c1727c3da165fad` |
| `windows-amd64/tailcraft-helper.exe` | `a3a53031202040ede8746ae3658e2f47a742823b373cc527deb63ffc37868abd` |
| `windows-arm64/tailcraft-helper.exe` | `b80f27e2a1f83b643a9e57b5906626dc2d1ca7ae1a022c87d8d0a2b933d9932b` |

## Validation record

Build, server, client, integrated hosting, and local multiplayer checks are recorded
separately. A dev-profile join does not establish online authentication or cross-machine
transport behavior.

| Check | Result | Evidence |
| --- | --- | --- |
| Shell syntax, JSON syntax, and whitespace checks | Passed after the final edits | `bash -n ports/tailcraft/scripts/build-natives.sh`; Python parsed mixin/lang JSON and verified all six packaged helper hashes against `checksums.json`; `git diff --check` on W9 paths. |
| Go helper tests | Passed | `CGO_ENABLED=0 go test ./...`; `helper/internal/identity` passed. |
| Six native platform builds | Passed | All listed targets built from Go 1.27.4; binaries are under `run/w9-tailcraft/native-bin/` and resources under `run/w9-tailcraft/native-resources/`. |
| NeoForge source/JAR build and Java tests | Passed | `:mod:build` succeeded with Gradle 9.2.1 and Temurin JDK 21.0.13+9; Java test task passed (13 tests). JAR and sources JAR hashes are above. |
| Dedicated-server boot and host lifecycle | Passed in the isolated ModDevGradle server | `run/w9-tailcraft/server-console.log` reached `Done`, Tailcraft loaded and host helper reported ready. RCON verified `/tailcraft`, `/tc`, and `/tailcraft address`; RCON also verified the connected-player count. RCON was local-only and its random test password was removed after shutdown. |
| Stable identity across restart | Passed | The SHA-256 of the persisted address was unchanged across a clean server restart: `bc122e545b4a3bd3623023cdf8f8825ba2116e59bd847b76b0a3c650633e777e`. No address value is recorded. |
| Regeneration | Passed | `/tailcraft regenerate confirm` was acknowledged; the persisted address hash changed to `9fcccd23490e7db6ddcd5dd6673e6afe9433d00ceb61e8a6a97ee6fc6fc95321`; the new address then joined successfully. |
| Clean development client boot and world load | Passed | Client reached the welcome screen, main menu, and a newly generated world under Xvfb. It logged headless Flite/OpenAL initialization errors because this host has no audio device. |
| Integrated LAN UI and host helper cleanup | Passed | The Share to LAN screen showed the Tailcraft OFF/ON toggle and tooltip; the enabled host helper ran. Leaving the world reduced W9 integrated helper process count to zero. Screenshot/log data stays private in the ignored run directory. |
| Tailcat address status ping, join, disconnect, and rejoin | Passed with the dev profile | Multiplayer list showed `0/20` and green status bars for the Tailcat address; the helper used join mode; RCON confirmed the dev player online, offline after disconnect, and online after rejoin. After regeneration, the new Tailcat address also rejoined successfully. |
| Normal direct connection | Passed with the dev profile | Edited the isolated client server entry to `127.0.0.1:25565`; the server status and player-count checks succeeded over the unchanged vanilla path. |
| Minecraft online authentication / whitelist | Not verified end-to-end | No real account was used. ModDevGradle generated `online-mode=false` for this isolated development server. The port adds no auth override and leaves vanilla online-mode, whitelist, bans, and permissions in place; production authentication must be tested with an authenticated client before acceptance. |
| Direct peer vs. DERP relay classification | Not verified | Host and client helpers successfully exchanged traffic on one agent machine, but no separate peer or forced relay-only test was available. A DERP region/connection in helper startup logs is not treated as proof that game traffic used DERP. |
| Full-pack Accessories control A/B | Failed identically before menu in both arms | The control cloned the 112 JAR full-pack client inputs without Tailcraft; the paired arm differed only by the exact built Tailcraft JAR. Both failed in Aether's nested beta48 `EntityRenderersMixin` targeting `lambda$createEntityRenderers$26`. See `research/w9-accessories-control.md` for crash hashes and logs. |
| Standalone Accessories beta49 full-pack client | Passed to main menu | On the unchanged pinned Aether jar with the exact Tailcraft build present, NeoForge selected standalone beta49 over embedded beta48; the former injection error disappeared and the client reached the title screen. Beta49 is no longer the manifest pin; beta54 supersedes it. |
| Accessories beta54 full-pack client | Passed to main menu and world entry | Repinned to the current Accessories release. Isolated full-pack client (no Tailcraft JAR) loaded beta54, reached the title screen with no injection error, and quick-play loaded an existing full-pack world to `PackTest joined the game`. See `research/w9-accessories-control.md`. |
| Full-pack world generation and Tailcraft host | Passed | Created a new world and logged integrated-server startup, spawn preparation, and `Dev joined the game`; enabled Tailcraft Share to LAN and observed host startup/address announcement. World closed cleanly with all dimensions saved and no Tailcraft helper left. No second full-pack client joined. |
| Representative full-pack gameplay/performance | Not run | World generation and a short local world entry were verified; no progression, vehicle/logistics, extended play, or performance claims are made. The shared host's unrelated services were left untouched. |
| Runtime cleanup | Passed | Integrated host stopped cleanly, world dimensions saved, Tailcraft helper exited, the full-pack client was closed, and no test Minecraft process remained. User data, keys, and network addresses remain in ignored run logs and are not copied into reports. Existing unrelated Gradle daemons were left untouched. |

Signing, redistribution, publication, and pack inclusion remain separate release decisions
under W6. Authenticated join, a second full-pack client join, forced DERP fallback, and
representative full-pack gameplay remain open validation work with W1/W3/W5.

<a id="full-pack-localhost"></a>

## W9 current full-pack Tailcraft localhost smoke test

Date: 2026-11-17. Run on the agent machine in isolated directories under
`run/w9-fullpack-join/`. The user's workstation was not used.

### Inputs and artifact verification

- `pack/index.toml` SHA-256: `cd6bc5291e333a1cb6780740326993ad68d0db28b60cbfb1f1df5b9901c065b6`.
- `pack/pack.toml` SHA-256: `b015cd9cc196f174a5c5a46010c1ee5af6dcf47b4571ad6d4d002593e2b7701f`.
- Independently compared the manifest's current client and server JAR sets to each
  `.pw.toml` filename and SHA-512 pin: all **113 client** and **92 server** JARs
  matched, with no missing, mismatched, or extra files.
- Copied the current verified installations into independent client and server
  directories. Added the same built Tailcraft JAR to both sides; each copy matched
  SHA-256 `f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2`.
- The dedicated server used a fresh world, loopback bind, isolated port, offline
  development profile, and a private local RCON password. The test client profile
  did not use an online account.

### Results

| Check | Result | Evidence |
| --- | --- | --- |
| Full-feature dedicated server startup | Passed | NeoForge 21.1.266 reached `Done`; the fresh world loaded 6,080 recipes and Tailcraft announced ready. |
| Tailcraft status ping | Passed | The client's Multiplayer screen showed the server at `0/5` with green signal bars. |
| First Tailcraft join | Passed initially | The client joined through the `tc` address; the server logged `PackTest joined the game` at 14:53:55 local time. |
| Sustained connection | Failed / unresolved | At 14:58:22 the Tailcraft helper logged an invalid WireGuard response; the player timed out and left. The cause of this transport loss is undetermined. |
| Dedicated server after timeout | Failed | At 14:58:23 the watchdog stopped the server with a reported 64,873,864-second tick. The watchdog stack included Accessories beta54 `AccessoriesCapabilityImpl.isEntitySlotsValid` / `getHolder` during an entity tick. The full private crash report is in the ignored run directory. |
| Disconnect and rejoin | Not completed | The connection timed out and the server crashed before a controlled disconnect/rejoin could be performed. |

The local status ping and initial join establish that this Tailcraft route worked
briefly on the agent machine. They do not establish sustained connectivity. No claim
is made about online authentication, another peer, direct peer transport, or DERP
transport. The helper's network logs are not enough to classify the game traffic path.

### Upstream review and limits

Searched the exact watchdog wording and the relevant Accessories and Sable reports.
No upstream report matched this exact full stack and version combination. Sable
[#1288](https://github.com/ryanhcode/sable/issues/1288) is open and discusses a
similar unusually large watchdog duration on Sable 1.2.2 with a broken sub-level;
that trigger and stack do not match this fresh-world test. Sable
[#1603](https://github.com/ryanhcode/sable/issues/1603) is open and includes a later
2.0.6 report, but its confirmed stack is a re-entrant Rapier call during sub-level
collision, unlike this Accessories entity-tick stack. Accessories
[#410](https://github.com/wisp-forest/accessories/issues/410) is open and reports a
similar cache/validation stack on beta53 during client packet handling; this run used
beta54 on a dedicated server. These are context only, not a confirmed cause or fix.

No source change was made: the runtime failure does not identify a Tailcraft code
defect or a version-matched upstream fix. The dedicated-server test approach follows
the [NeoForge server-testing guidance](https://docs.neoforged.net/docs/gettingstarted/),
and the client was launched through
[`minecraft-launcher-lib`'s documented command API](https://minecraft-launcher-lib.readthedocs.io/en/stable/modules/command.html).

The SOFA session was started, its attention feed was empty, and two searches were
performed. The available Tailcat note concerned systemd credential leakage and did
not apply to this local Minecraft test; no SOFA post was voted on or contributed.

### Cleanup and remaining checks

The dedicated server stopped on its watchdog and the client/Xvfb run ended; no W9
Minecraft or Tailcraft helper runtime remains. Existing unrelated Gradle and Valheim
processes were not stopped. Test address, server identity, RCON password, logs, and
world data remain only under ignored `run/w9-fullpack-join/` and are omitted here.
The pre-existing `run/current-join-check/` inputs were used as read-only sources.

The failed sustained localhost route and watchdog crash need diagnosis before this
smoke can pass. Controlled rejoin remains open. Gameplay, multiplayer load,
authenticated joins, whitelist/denied-profile checks, host restart persistence,
forced DERP, separate-peer tests, and performance are outside this completed scope.
