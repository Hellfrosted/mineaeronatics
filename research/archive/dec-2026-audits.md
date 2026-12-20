# December 2026 audits and investigations (consolidated 2026-12-17)

Consolidated dated audits and investigations; each section preserves its original source path and heading anchors. Applies only to the inputs and conditions named in that section.

<!-- consolidated from research/server-lag-apt-2026-12-15.md -->

<a id="server-only-view-distance-flapping-apt-vs-ssrd-2026-12-15"></a>
## Server-only view-distance flapping: APT vs SSRD (2026-12-15)

> Follow-up: the candidate `adaptive_view_distance` disable was applied in commit `1208ad6`; see the later record for the applied config and boot verification. This record covers only the pre-change A/B measurement.

### Question

DD1 observed `ChunkMap: Changing watch distance` flapping throughout server sessions; earlier hypothesis blamed Sable/SSRD (Sable physics range). We isolated server-only boot behavior with **no players connected** on the current pack (Diorama-era server copy, Java 21, `-Xms8G -Xmx8G`, runtime flock held per boot) to separate Adaptive Performance Tweaks (APT) from SSRD.

### Method

- Instance `/var/opencode-tmp/server-lagtest2` copied from the current `diorama-20261215/server-run` (Diorama server, no removed Xaero mods); fresh `world` copy per variant from `/var/opencode-tmp/lagtest2-world-base`.
- Fixed SSRD config for both variants: `config/ssrd-common.toml` `physicsRenderDistance = 128`, `minPhysicsRenderDistance = 16`, `maxPhysicsRenderDistance = 4096`.
- Baseline APT config: `config/adaptive_performance_tweaks/view_distance.cfg` `enabled=auto` (and `core.cfg` unchanged).
- `apt_off` variant: same files, only `view_distance.cfg` `enabled=false`.
- Each variant: boot to `Done`, then sample 120 s with no players, 10 s RSS/MemAvailable samples, `spark health --memory` at ~20 s and at end, then `save-all flush` and `stop`; logs `/var/opencode-tmp/lagtest-<variant>.out`, results `/var/opencode-tmp/lagtest-<variant>.json`. Scripts `/var/opencode-tmp/lagtest-run.py`, `/var/opencode-tmp/lagtest-all.sh`.
- An earlier attempt against an older server copy failed at mixin init (`crash_assistant.mixins.json`, old Xaero/CrashAssistant mix); discarded and re-created the instance from the current server-run above.
- `ssrd_cap` variant was not run: `apt_off` alone removed the post-`Done` flapping, so SSRD range was not the cause under this test.

### Results (120 s after `Done`, zero players)

| variant | APT view_distance | boot to Done | watch changes post-Done | values post-Done | APT load changes | Java RSS mean / max | exit |
|---|---|---:|---:|---|---:|---:|---:|
| baseline | `enabled=auto` (log: `Adaptive view distance enabled (range 4-32)`) | 345.1 s | 200 | 8,7,6,5,4 cycling | 2 | 9903 / 9961 MB | 0 |
| apt_off | `enabled=false` (feature not enabled in log) | 335.1 s | 2 | 8 only | 2 | 10105 / 10139 MB | 0 |

Both logs had 1 `Can't keep up` and 2 APT load-change lines; baseline total watch changes 222 (200 post-Done), apt_off total 24 (2 post-Done). Memory comparison is not a treatment effect: both use ~10 GB RSS; MemAvailable stayed >5.9 GiB after boot on this 19 GiB host.

### Finding

**Adaptive Performance Tweaks' `adaptive_view_distance` is the cause of the continuous 4↔10 watch-distance flapping**, not SSRD or Sable: turning only `adaptive_view_distance` off eliminated the cycling (`watch_changes_post_done` 200 → 2, all remaining changes fixed `to 8` at startup). APT also logs an independent conflict on `adaptive_simulation_distance` (`expected simulation distance to be 6 but found 7 ... Another mod or plugin changes the same setting ... consider feature.adaptive_simulation_distance=false`) and warns that `servercore` overlaps `adaptive_view_distance` and `adaptive_simulation_distance`.

Candidate config change (not applied to the pack in this record): ship `config/adaptive_performance_tweaks/view_distance.cfg` with `enabled=false` (or `feature.adaptive_view_distance=false` equivalent in the same feature config), and consider resolving the simulation-distance overlap with ServerCore. Needs pack decision and a built boot before shipping.

### Untested

- Player-present sessions and client chunk load/frame pacing (DD1/#553) under `apt_off`.
- Longer than 120 s; repeat runs; `ssrd_cap` interaction; ServerCore/APT overlap resolution; actual in-game view distance behavior when APT is disabled and ServerCore is active.
- The initial failed attempt's mixin error is unrelated old-instance noise; current server boots normally.

#### Receipt - APT adaptive view distance vs server-only lagtest

- Exit: 0

Command:

```sh
bash -c 'python3 - <<"PY"
import json
for v in ["baseline","apt_off"]:
    d=json.load(open(f"/var/opencode-tmp/lagtest-{v}.json"))
    print(v, {k:d.get(k) for k in ["done","boot_seconds","exit","total_seconds","watch_changes_total","watch_changes_post_done","watch_values","apt_load_changes","cant_keep_up","rss_done_mb","rss_max_mb","rss_mean_mb","memavail_min_mb"]})
PY
echo "== configs =="; grep -nE "^enabled" /var/opencode-tmp/server-lagtest2/.lagtest-base-config/view_distance.cfg; grep -nE "physicsRenderDistance|minPhysics|maxPhysics" /var/opencode-tmp/server-lagtest2/.lagtest-base-config/ssrd-common.toml; echo "== apt enable lines =="; grep -aE "Adaptive view distance enabled|adaptive_view_distance" /var/opencode-tmp/lagtest-baseline.out | head -3; grep -aE "Adaptive view distance enabled|adaptive_view_distance" /var/opencode-tmp/lagtest-apt_off.out | head -3; echo "== apt fight warning =="; grep -aE "expected .* distance to be" /var/opencode-tmp/lagtest-apt_off.out | tail -2'
```

Output:

```text
baseline {'done': True, 'boot_seconds': 345.1, 'exit': 0, 'total_seconds': 474.8, 'watch_changes_total': 222, 'watch_changes_post_done': 200, 'watch_values': {'8': 68, '7': 44, '6': 44, '5': 44, '4': 22}, 'apt_load_changes': 2, 'cant_keep_up': 1, 'rss_done_mb': 9814.52734375, 'rss_max_mb': 9961.2, 'rss_mean_mb': 9903.4, 'memavail_min_mb': 6264.2}
apt_off {'done': True, 'boot_seconds': 335.1, 'exit': 0, 'total_seconds': 464.8, 'watch_changes_total': 24, 'watch_changes_post_done': 2, 'watch_values': {'8': 24}, 'apt_load_changes': 2, 'cant_keep_up': 1, 'rss_done_mb': 10028.76953125, 'rss_max_mb': 10139.0, 'rss_mean_mb': 10104.6, 'memavail_min_mb': 5990.2}
== configs ==
27:enabled=auto
4:physicsRenderDistance = 128
8:minPhysicsRenderDistance = 16
12:maxPhysicsRenderDistance = 4096
== apt enable lines ==
[21:33:47] [modloading-worker-0/WARN] [APTweaks/]: Feature 'adaptive_view_distance' remains enabled, but mod 'servercore' may overlap with this functionality.
[21:38:30] [Server thread/INFO] [Ad.distance/]: Adaptive view distance enabled (range 4-32)
== apt fight warning ==
[21:47:17] [Server thread/WARN] [APTweaks/]: Feature 'adaptive_simulation_distance' expected simulation distance to be 6 but found 7. Another mod or plugin changes the same setting and both will fight over it. Consider setting 'feature.adaptive_simulation_distance=false' to let the other one handle it.
```


<!-- consolidated from research/tailcraft-test-plan-2026-12-15.md -->

<a id="tailcraft-test-plan-superseded-completed-2026-12-15"></a>
## Tailcraft test plan — SUPERSEDED / COMPLETED (2026-12-15)

Status: **superseded by results and integration.** The test matrix below ran as
far as the Debian-only environment allowed; results and receipts are in
`research/tailcraft-test-2026-12-15.md`, live tests in commit `2831814`, and
the user approved integration after review. Tailcraft is now embedded in the
pack candidate (both sides) from source build
`/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar`
(sha256 `c6695c70…c466`, source HEAD `c00a0c7`, upstream RefinedChicken commit
`31328bf1…`); see the integration record. Remaining untested items are listed
in the test record (full client GUI join, lower-permission live denial,
client-without-JAR, LAN-open temporary address; Sable UDP auth is known not to
traverse Tailcraft's TCP-only tunnel).

### Setup
- Fresh isolated pair: new dedicated-server directory (from current
  server lineage, fresh world) + Tailcraft JAR; fresh client instance on
  the workstation with the same JAR. Test artifacts stay out of Git.
- Sample processes over time (helper cmdline/cwd/liveness, listening
  sockets, log mtimes, RAM), not just the mod's own messages.
- Record everything with `tools/receipt.py` into a dated research record.

### Matrix
1. **Dedicated server:** Done; helper ready; address in console;
   `config/tailcraft.json` `address` + `config/tailcraft/server.key`
   created; stable across restart; normal port still reachable.
2. **Operator discovery:** `/tailcraft address` + `/tc address` as
   level-4 op and console; denial at lower permission;
   `/tailcraft regenerate` + `confirm` (old address invalidated);
   `"enabled": false` behavior; missing/malformed config handling.
3. **Client GUI:** join via pasted `tc...` address (list ping + real
   connection); tunnel helper lifecycle/idle close; failure toast;
   single-player "Open to LAN" Tailcraft toggle, temporary address +
   chat [Copy]; address dies on world close; client without the JAR
   cannot use the address.
4. **End-to-end:** second client actually connects through the
   Tailcraft address (not just localhost); Sable UDP authentication
   result via tunnel; player appears from 127.0.0.1 (IP-ban caveat);
   online-mode=true + whitelist interaction; reconnect; leaked-address
   behavior.
5. **Resources:** helper memory over time; server/client startup and
   RAM deltas vs the 11 GiB host gate; interaction with Chunksmith LOD
   and Sable paths.
6. **Experimentally sourced decisions:** client JAR mandatory?;
   UDP through tunnel?; address persistence after key copy/move.
   Preference/product choices stay with the user.

### Known constraints to record honestly
- Two simultaneous clients on the 34 GB workstation at 14 GB heap each
  may not fit; sequential second-client connect is the fallback proof.
- Online-mode test needs a real account session; offline delegate
  logins cannot prove it — mark untested if blocked.
- Server boots need the runtime flock + MemAvailable gate (>=11 GiB);
  client joins run on the workstation via delegate.


<!-- consolidated from research/tailcraft-test-2026-12-15.md -->

<a id="tailcraft-isolated-test-2026-12-1516"></a>
## Tailcraft isolated test — 2026-12-15/16

Status: server/operator/helper-tunnel phase COMPLETE on Debian; client GUI phase COMPLETE on Debian with dev client + minimal Sable/Tailcraft pack client (single-player LAN sharing, server-list ping, TCP tunnel join). Full-pack client join, failure toast, idle-close, and full Sable UDP authentication through the tunnel remain UNTESTED. No pack integration at test time; the user approved integration after reviewing these results (integration record: `research/pack-integration-2026-12-15.md`). Test artifacts live under `/var/opencode-tmp/`.

Plan: `research/tailcraft-test-plan-2026-12-15.md`.

Test environment: Debian VM, Java 21 Debian build 21.0.13.1+2-1-deb13u1, isolated server `/var/opencode-tmp/server-tailcraft` copied from build-035 server lineage (no world copied; world generated fresh), tracked defaults restored for `config/chunksmith/config.json` and `config/ssrd-common.toml`, plus candidate JAR `tailcraft-0.1.0-neoforge.1.21.1-w9-f33624e3.jar` (sha256 `f33624e3…55b2`, 45,846,118 bytes; source repo HEAD `c00a0c7`, upstream RefinedChicken/tailcraft `31328bf1…`). No workstation was used.

### Results

#### 1. Dedicated server
- Boot: `Done` reached on every boot (internal times 46–82s; wall ~5.5–6.7 min with the pack's mod loading). First boot created `config/tailcraft.json` (enabled true, address) and `config/tailcraft/server.key` (421 bytes, mode 600, dir 700). Address printed in console and matches `config/tailcraft.json`. Helper `tailcraft-helper host --target 127.0.0.1:25565 --key-file …/config/tailcraft/server.key` started as child of the Java server, cwd `/var/opencode-tmp/server-tailcraft`, RSS ~27–30 MB, UDP ephemeral sockets (e.g. 0.0.0.0:45052, [::]:50686) for DERP, WireGuard/DERP transport in logs (`derp-302`, `udp=true v6=true`).
- Helper ready delay after `Done`: 19–23 s across boots (e.g. Done 20:02:39 → ready 20:03:00). Java server RSS ~9.18–9.30 GB (Xmx8G).
- Persistence: after clean stop/restart, address and `server.key` (sha256 `7d2d798d…`) identical; helper restarted; normal port 25565 TCP connect OK while Tailcraft active; server UDP 25565 and TCP 25566/25575 unchanged.
- Config edge cases: missing config (first boot) created default enabled file + key. `enabled:false` logged `Tailcraft is disabled in config/tailcraft.json` at mod loading, started no helper, did not register `/tailcraft`/`/tc`, left config untouched, server booted normally. Malformed JSON logged `Tailcraft is disabled: Could not parse … MalformedJsonException`, started no helper, server booted normally, malformed file untouched. Clean stops exited 0 except one `enabled:false` stop logged exit code 127 (anomaly, no crash; shutdown completed).
- Unrelated existing pack defect seen in logs: TryItOut `SableCompat` attempts to load `net/minecraft/client/multiplayer/ClientLevel` on `DEDICATED_SERVER` in `tickChildren` (RuntimeDistCleaner RuntimeException, tryitout@0.2.1-beta) — not Tailcraft.

#### 2. Operator discovery
- Console (permission level 4): `/tailcraft address` and `/tc address` both print current address; `/tc` prints full usage; `/tailcraft bogus` gives Brigadier `Incorrect argument for command` with here-marker. `/tailcraft regenerate` alone prints the replacement warning and changes nothing; `/tailcraft regenerate confirm` prints `Creating a new Tailcraft address...`, stops old helper, creates new helper, rotates address and `server.key` (`33f2fb2f…` → `7d2d798d…`).
- Old address invalidation: helper-level join using new address returns Minecraft status in 0.64 s; join using pre-regenerate address fails after 10.36 s (`dial remote Minecraft port: context deadline exceeded`; local connection reset).
- Permission: bytecode `TailcraftServer.lambda$register$13` requires `CommandSourceStack.hasPermission(4)` on both root literals (`tailcraft`, `tc`). Live lower-permission denial was not exercised (no player).
- Disabled/malformed/missing config as above.

#### 3. Client GUI (NOT TESTED)
- No Minecraft client GUI run on Debian (workstation released; client RAM/render constraints). Pasted `tc...` join, server-list ping from GUI, tunnel helper lifecycle/idle close, failure toast, and single-player Open-to-LAN Tailcraft toggle/temporary address/[Copy]/world-close invalidation remain UNTESTED live.
- Source-level: mod mixins (`ServerAddressMixin`, `AllowedAddressResolverMixin`, `AddressFieldLengthMixin`) extend address handling for the long `tc…` format; a stock vanilla client cannot resolve that string as a hostname (not live-tested). Helper `join` exposes only a local 127.0.0.1 TCP listener; any local process that can run the helper could use it, but a client without the mod cannot use the address directly.

#### 4. End-to-end network (helper-level TCP tunnel verified; Sable UDP incompatibility found)
- Two-helper tunnel (host on server, join with `--address <tc…>`): TCP Minecraft status ping through the Tailcraft address succeeded (`{{"isModded":true,"description":"Mineaeronatics","players":{"max":15,"online":0},"version":{"name":"1.21.1","protocol":767}}`, 124 bytes, 0.64 s), confirming real Tailcraft tunnel → server TCP 25565 path. Old address timed out/reset as above.
- UDP/Sable: helper source (`helper/cmd/tailcraft-helper/main.go`) advertises only `ServedTCPPorts` 25565, only `OnTCP` proxy, join only `DialTCPPort`; join listener is TCP-only (UDP bind on join port succeeds, i.e. nothing UDP listening there). Therefore Sable's separate UDP authentication on port 25565 cannot traverse the Tailcraft tunnel; since the pack's Sable join requires separate UDP auth (previous LAN evidence: `UDP authentication complete`), real client join through Tailcraft is expected to fail at Sable activation even though TCP status/login path works. Not yet confirmed with a full client join (untested).
- `online-mode=true` + whitelist: current test server is offline-mode; not exercised live. Architecture note: helper proxies raw TCP to `127.0.0.1:25565`, so Minecraft login/whitelist still sees the local proxy (`127.0.0.1`); per-player IP bans would not distinguish players, not live-tested. Reconnect/leak/shared-address behavior: anyone holding the address (plus matching helper/client) can connect by design; not tested with a remote client.

#### 5. Resource/load
- Helper adds one process ~27–30 MB RSS; ~19–23 s ready delay after server Done; helper cgroup observed under its systemd user unit; server Java ~9.2–9.3 GB RSS. Negligible against the 11 GiB host gate by itself (~0.3%), but no client-side RAM/startup delta measured (client not run) and no no-Tailcraft baseline boot was run in this phase for a precise delta. Interaction with Chunksmith/Sable: helper only binds ephemeral UDP for DERP and does not bind/alter 25565; Sable UDP tunnel gap is the blocking integration issue above.

#### 6. Other decisions experimentally checked
- Address persists across restart with same `config/tailcraft/server.key`; behavior after copying/moving key file was not tested separately.
- Regenerate invalidates old address (helper dial timeout) and old config key.
- Client mod requirement and UDP non-support as above.

### Untested / deferred
- Full GUI client join via pasted `tc…` address; spawn/F3 settle; server-list GUI ping; failure toast; helper idle close.
- Single-player "Open to LAN" Tailcraft toggle, temporary address/chat [Copy], address death on world close.
- Second real client connection through address (remote network path, not just same-host helpers), Sable UDP activation through tunnel with a real client, online-mode + whitelist live behavior, IP-ban behavior, reconnect, shared/leaked address with a remote client.
- Live lower-permission operator denial (e.g. level 3 player), client without JAR live test, key copy/move persistence, client startup/RAM impact and 11 GiB host-gate interaction with client running.
- Product decisions (whether to integrate Tailcraft, whether Sable compatibility is acceptable/blocker) left to owner; no pack changes made.

### Artifacts (local, outside Git)
- `/var/opencode-tmp/server-tailcraft/` (test server, config, logs, worlds)
- `/var/opencode-tmp/tailcraft-server.boot1.out`, `boot3-restart.out`, `boot4-disabled.out`, `boot5-malformed.out`, `boot6-e2e.out`; earlier killed attempts `attempt1-killed.out`, `boot2-killed.out`
- `/var/opencode-tmp/tc-join-*.err`, `/var/opencode-tmp/tailcraft-e2e-test.py`, `/var/opencode-tmp/tc-extract/` (extracted JAR classes/helpers)
- Test server final state stopped cleanly (exit 0), no Tailcraft helper/server processes running.

### Receipts

#### Receipt - Tailcraft candidate JAR identity and provenance

- Exit: 0

Command:

```sh
bash -c 'sha256sum /home/debian/.t3/projects/tailcraft/run/tailcraft-0.1.0-neoforge.1.21.1-w9-f33624e3.jar; stat -c "%s bytes" /home/debian/.t3/projects/tailcraft/run/tailcraft-0.1.0-neoforge.1.21.1-w9-f33624e3.jar; git -C /home/debian/.t3/projects/tailcraft rev-parse HEAD; git -C /home/debian/.t3/projects/tailcraft log -1 --format="%h %s"; git -C /home/debian/.t3/projects/tailcraft remote -v; grep -o "RefinedChicken[^)]*\|commit/[0-9a-f]*" /home/debian/.t3/projects/tailcraft/UPSTREAM.md'
```

Output:

```text
f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2  /home/debian/.t3/projects/tailcraft/run/tailcraft-0.1.0-neoforge.1.21.1-w9-f33624e3.jar
45846118 bytes
c00a0c7354ba0f444f3b4a73eb6d45381babfb52
c00a0c7 Publish Tailcraft for NeoForge as a standalone mod
origin	https://github.com/Hellfrosted/tailcraft.git (fetch)
origin	https://github.com/Hellfrosted/tailcraft.git (push)
RefinedChicken's Tailcraft](https://github.com/RefinedChicken/tailcraft
RefinedChicken/tailcraft/commit/31328bf18bc54f8b42b27efbeb6e23624eea9c80
commit/c561a896f3e48c98bde36b0a810b29f560b074a5
```

#### Receipt - Tailcraft bundled helper checksums vs checksums.json

- Exit: 0

Command:

```sh
bash -c 'cd /var/opencode-tmp/tc-extract && sha256sum assets/tailcraft/native/*/tailcraft-helper* && cat assets/tailcraft/native/checksums.json'
```

Output:

```text
c4e2c5229e40a8b816ecf7370f1c56eb30fe6c692f4eace8a96edc5dcc62bfcf  assets/tailcraft/native/darwin-amd64/tailcraft-helper
0a43586fffa7cfae756f2a1b02768d31314d6465688f61b2135ea3bc08fe4293  assets/tailcraft/native/darwin-arm64/tailcraft-helper
8cc656ace7e2fad2301ff30e00ad6b5dafafb094cf6704c5e40aa6272af75a27  assets/tailcraft/native/linux-amd64/tailcraft-helper
f4acd49696d59fafb3ce4af5977f9869044de94ad2ad0f674c1727c3da165fad  assets/tailcraft/native/linux-arm64/tailcraft-helper
a3a53031202040ede8746ae3658e2f47a742823b373cc527deb63ffc37868abd  assets/tailcraft/native/windows-amd64/tailcraft-helper.exe
b80f27e2a1f83b643a9e57b5906626dc2d1ca7ae1a022c87d8d0a2b933d9932b  assets/tailcraft/native/windows-arm64/tailcraft-helper.exe
{
  "darwin-amd64/tailcraft-helper": "c4e2c5229e40a8b816ecf7370f1c56eb30fe6c692f4eace8a96edc5dcc62bfcf",
  "darwin-arm64/tailcraft-helper": "0a43586fffa7cfae756f2a1b02768d31314d6465688f61b2135ea3bc08fe4293",
  "linux-amd64/tailcraft-helper": "8cc656ace7e2fad2301ff30e00ad6b5dafafb094cf6704c5e40aa6272af75a27",
  "linux-arm64/tailcraft-helper": "f4acd49696d59fafb3ce4af5977f9869044de94ad2ad0f674c1727c3da165fad",
  "windows-amd64/tailcraft-helper.exe": "a3a53031202040ede8746ae3658e2f47a742823b373cc527deb63ffc37868abd",
  "windows-arm64/tailcraft-helper.exe": "b80f27e2a1f83b643a9e57b5906626dc2d1ca7ae1a022c87d8d0a2b933d9932b"
}
```

#### Receipt - Tailcraft helper-level end-to-end TCP tunnel: current address vs old pre-regenerate address, and UDP listener absence

- Exit: 0

Command:

```sh
python3 /var/opencode-tmp/tailcraft-e2e-test.py
```

Output:

```text
[current] join helper ready: 127.0.0.1:43695
[current] UDP bind on join port: SUCCEEDED (no UDP listener on join port)
[current] Minecraft status ping: OK bytes=124 body={{"isModded":true,"description":"Mineaeronatics","players":{"max":15,"online":0},"version":{"name":"1.21.1","protocol":767}}
[current] elapsed=0.64s helper_exit=0
[old-pregenerate] join helper ready: 127.0.0.1:40681
[old-pregenerate] UDP bind on join port: SUCCEEDED (no UDP listener on join port)
[old-pregenerate] Minecraft status ping: FAIL ConnectionResetError: [Errno 104] Connection reset by peer
[old-pregenerate] elapsed=10.36s helper_exit=0
```

#### Receipt - Tailcraft server boot1 artifacts, console ready output, and helper process/runtime (sampled on reboot boot6)

- Exit: 0

Command:

```sh
bash -c 'echo "== config/key =="; stat -c "%a %s %n" /var/opencode-tmp/server-tailcraft/config/tailcraft.json /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key; python3 -c "import json;print(json.load(open(\"/var/opencode-tmp/server-tailcraft/config/tailcraft.json\")))"; sha256sum /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key; echo "== boot1 console ready (19:23:44) =="; grep -aE "Tailcraft is ready|tcpGFwWCCLe1nprGcpcte4y9I69|Anyone with this address" /var/opencode-tmp/tailcraft-server.boot1.out | head -5; echo "== helper process sampled on boot6 =="; H=$(pgrep -f "tailcraft-helper host" | head -1); ps -o pid,ppid,etime,rss,args -p $H; echo "helper cwd: $(readlink /proc/$H/cwd)"; echo "helper cgroup: $(cat /proc/$H/cgroup)"; echo "== server java RSS =="; J=$(pgrep -f "^/usr/lib/jvm/java-21-openjdk-amd64/bin/java" | head -1); ps -o pid,etime,rss,args -p $J | cut -c1-130; echo "== helper host sockets =="; ss -tulpn 2>/dev/null | grep tailcraft-helper; echo "== boot6 ready delay =="; grep -aE "Done \(|Tailcraft is ready" /var/opencode-tmp/tailcraft-server.out | tail -2'
```

Output:

```text
== config/key ==
600 193 /var/opencode-tmp/server-tailcraft/config/tailcraft.json
600 421 /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key
{'enabled': True, 'address': 'tcpGFwWCAw_-K8ddoLhWniNU6MD8UDVJ1NcxKoKZ_FCtpJGdqRL2FrWCAGRsiH7NrGOPf-nXdtD0cofe4rsJiCb9sLuNeRQDHkdmFxWCAeHwr7-heeq-pEZyjOkM5x9CmQeQD-ykEfQe8mPzVdgmFpGQEu'}
7d2d798d9484e255cf34318dbe12d73ce357e5f6eebf327d8662930d162781d1  /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key
== boot1 console ready (19:23:44) ==
[19:23:44] [tailcraft-helper-stdout/INFO] [tailcraft/]: Tailcraft is ready. Players with the Tailcraft mod can join by pasting this
[19:23:44] [tailcraft-helper-stdout/INFO] [tailcraft/]: tcpGFwWCCLe1nprGcpcte4y9I69-Tu0LwrG1bVTG6qfhHJImGzMmFrWCBziiwWe3jveyCc3jiay6lmuXvu4eoqF8SVGhbhR2zjM2FxWCDGsbnwesc631WUiSRLEPAzRtVkffOMBH6DCFgZTnu-bWFpGQEu
[19:23:44] [tailcraft-helper-stdout/INFO] [tailcraft/]: Anyone with this address can reach the server; whitelist and online-mode still
[19:24:00] [Server thread/INFO] [minecraft/MinecraftServer]: tcpGFwWCCLe1nprGcpcte4y9I69-Tu0LwrG1bVTG6qfhHJImGzMmFrWCBziiwWe3jveyCc3jiay6lmuXvu4eoqF8SVGhbhR2zjM2FxWCDGsbnwesc631WUiSRLEPAzRtVkffOMBH6DCFgZTnu-bWFpGQEu
[19:24:03] [Server thread/INFO] [minecraft/MinecraftServer]: tcpGFwWCCLe1nprGcpcte4y9I69-Tu0LwrG1bVTG6qfhHJImGzMmFrWCBziiwWe3jveyCc3jiay6lmuXvu4eoqF8SVGhbhR2zjM2FxWCDGsbnwesc631WUiSRLEPAzRtVkffOMBH6DCFgZTnu-bWFpGQEu
== helper process sampled on boot6 ==
    PID    PPID     ELAPSED   RSS COMMAND
  18706   15187       02:05 29908 /var/opencode-tmp/server-tailcraft/.tailcraft/0.1.0-neoforge.1.21.1/linux-amd64/tailcraft-helper host --target 127.0.0.1:25565 --key-file /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key
helper cwd: /var/opencode-tmp/server-tailcraft
helper cgroup: 0::/user.slice/user-1001.slice/user@1001.service/app.slice/tailcraft-server.service
== server java RSS ==
    PID     ELAPSED   RSS COMMAND
  15187       08:20 9296036 /usr/lib/jvm/java-21-openjdk-amd64/bin/java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.
== helper host sockets ==
== boot6 ready delay ==
[20:02:39] [Server thread/INFO] [minecraft/DedicatedServer]: Done (47.972s)! For help, type "help"
[20:03:00] [tailcraft-helper-stdout/INFO] [tailcraft/]: Tailcraft is ready. Players with the Tailcraft mod can join by pasting this
```

#### Receipt - Operator commands: address/tc alias/usage/bogus/regenerate confirmation and address+key rotation (boot1)

- Exit: 0

Command:

```sh
bash -c 'grep -aE "MinecraftServer\]: (tcp|Tailcraft commands|Incorrect argument|tailcraft bogus|This replaces|Creating a new Tailcraft address)|Tailcraft is ready|Tailcraft is disabled" /var/opencode-tmp/tailcraft-server.boot1.out | cut -c1-230; echo "== key/address rotation observed =="; echo "initial address: tcpGFwWCCLe1nprGcpcte4y9I69...; after regenerate confirm: tcpGFwWCAw_-K8ddoLhWniNU6MD8...; server.key sha256 prefix changed 33f2fb2f06203454 -> 7d2d798d9484e255; second helper pid 2006285 replaced 2005728"'
```

Output:

```text
[19:23:44] [tailcraft-helper-stdout/INFO] [tailcraft/]: Tailcraft is ready. Players with the Tailcraft mod can join by pasting this
[19:24:00] [Server thread/INFO] [minecraft/MinecraftServer]: tcpGFwWCCLe1nprGcpcte4y9I69-Tu0LwrG1bVTG6qfhHJImGzMmFrWCBziiwWe3jveyCc3jiay6lmuXvu4eoqF8SVGhbhR2zjM2FxWCDGsbnwesc631WUiSRLEPAzRtVkffOMBH6DCFgZTnu-bWFpGQEu
[19:24:03] [Server thread/INFO] [minecraft/MinecraftServer]: tcpGFwWCCLe1nprGcpcte4y9I69-Tu0LwrG1bVTG6qfhHJImGzMmFrWCBziiwWe3jveyCc3jiay6lmuXvu4eoqF8SVGhbhR2zjM2FxWCDGsbnwesc631WUiSRLEPAzRtVkffOMBH6DCFgZTnu-bWFpGQEu
[19:24:14] [Server thread/INFO] [minecraft/MinecraftServer]: This replaces the server's Tailcraft address. The current address stops working and every player has to update their saved server. Run /tailcraft regenerate confirm to c
[19:24:18] [Server thread/INFO] [minecraft/MinecraftServer]: Creating a new Tailcraft address...
[19:24:18] [tailcraft-helper-stdout/INFO] [tailcraft/]: Tailcraft is ready. Players with the Tailcraft mod can join by pasting this
[19:24:43] [Server thread/INFO] [minecraft/MinecraftServer]: Tailcraft commands (/tc works as a short form):
[19:24:45] [Server thread/INFO] [minecraft/MinecraftServer]: tcpGFwWCAw_-K8ddoLhWniNU6MD8UDVJ1NcxKoKZ_FCtpJGdqRL2FrWCAGRsiH7NrGOPf-nXdtD0cofe4rsJiCb9sLuNeRQDHkdmFxWCAeHwr7-heeq-pEZyjOkM5x9CmQeQD-ykEfQe8mPzVdgmFpGQEu
[19:24:47] [Server thread/INFO] [minecraft/MinecraftServer]: Incorrect argument for command
[19:24:47] [Server thread/INFO] [minecraft/MinecraftServer]: tailcraft bogus<--[HERE]
== key/address rotation observed ==
initial address: tcpGFwWCCLe1nprGcpcte4y9I69...; after regenerate confirm: tcpGFwWCAw_-K8ddoLhWniNU6MD8...; server.key sha256 prefix changed 33f2fb2f06203454 -> 7d2d798d9484e255; second helper pid 2006285 replaced 2005728
```

#### Receipt - Restart persistence, disabled config, malformed config, and clean stop behavior

- Exit: 0

Command:

```sh
bash -c 'echo "== boot3 restart stability =="; grep -aE "Tailcraft is ready" /var/opencode-tmp/tailcraft-server.boot3-restart.out | head -1; grep -aE "MinecraftServer\]: tcpGFwWCAw" /var/opencode-tmp/tailcraft-server.boot3-restart.out | tail -1; sha256sum /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key; echo "== boot4 disabled =="; grep -a "Tailcraft is disabled" /var/opencode-tmp/tailcraft-server.boot4-disabled.out; grep -aE "Done \(|Unknown or incomplete command" /var/opencode-tmp/tailcraft-server.boot4-disabled.out | tail -4; echo "helper count boot4: $(grep -ac "tailcraft-helper-stdout" /var/opencode-tmp/tailcraft-server.boot4-disabled.out)"; echo "== boot5 malformed =="; grep -a "Tailcraft is disabled" /var/opencode-tmp/tailcraft-server.boot5-malformed.out; grep -aE "Done \(" /var/opencode-tmp/tailcraft-server.boot5-malformed.out | tail -1; echo "helper count boot5: $(grep -ac "tailcraft-helper-stdout" /var/opencode-tmp/tailcraft-server.boot5-malformed.out)"; echo "== exit codes =="; grep -ah "TAILCRAFT_SERVER_EXIT" /var/opencode-tmp/tailcraft-server.boot*.out'
```

Output:

```text
== boot3 restart stability ==
[19:42:00] [tailcraft-helper-stdout/INFO] [tailcraft/]: Tailcraft is ready. Players with the Tailcraft mod can join by pasting this
[19:42:09] [Server thread/INFO] [minecraft/MinecraftServer]: tcpGFwWCAw_-K8ddoLhWniNU6MD8UDVJ1NcxKoKZ_FCtpJGdqRL2FrWCAGRsiH7NrGOPf-nXdtD0cofe4rsJiCb9sLuNeRQDHkdmFxWCAeHwr7-heeq-pEZyjOkM5x9CmQeQD-ykEfQe8mPzVdgmFpGQEu
7d2d798d9484e255cf34318dbe12d73ce357e5f6eebf327d8662930d162781d1  /var/opencode-tmp/server-tailcraft/config/tailcraft/server.key
== boot4 disabled ==
[19:43:10] [modloading-worker-0/INFO] [tailcraft/]: Tailcraft is disabled in config/tailcraft.json
[19:48:05] [Server thread/INFO] [minecraft/DedicatedServer]: Done (48.913s)! For help, type "help"
[19:48:35] [Server thread/INFO] [minecraft/MinecraftServer]: Unknown or incomplete command, see below for error
[19:48:35] [Server thread/INFO] [minecraft/MinecraftServer]: Unknown or incomplete command, see below for error
[19:48:35] [Server thread/INFO] [minecraft/MinecraftServer]: Unknown or incomplete command, see below for error
helper count boot4: 8
== boot5 malformed ==
[19:50:02] [modloading-worker-0/ERROR] [tailcraft/]: Tailcraft is disabled: Could not parse /var/opencode-tmp/server-tailcraft/config/tailcraft.json: com.google.gson.stream.MalformedJsonException: Unterminated string at line 1 column 41 path $.address
[19:54:57] [Server thread/INFO] [minecraft/DedicatedServer]: Done (46.640s)! For help, type "help"
helper count boot5: 0
== exit codes ==
TAILCRAFT_SERVER_EXIT=0 at 2026-12-15T19:24:54-08:00
TAILCRAFT_SERVER_EXIT=0 at 2026-12-15T19:24:54-08:00
TAILCRAFT_SERVER_EXIT=0 at 2026-12-15T19:42:19-08:00
TAILCRAFT_SERVER_EXIT=0 at 2026-12-15T19:42:19-08:00
TAILCRAFT_SERVER_EXIT=127 at 2026-12-15T19:48:38-08:00
TAILCRAFT_SERVER_EXIT=0 at 2026-12-15T19:55:31-08:00
```

#### Receipt - Permission requirement, helper TCP-only forwarding, and live host sockets

- Exit: 0

Command:

```sh
bash -c 'javap -p -c /var/opencode-tmp/tc-extract/cls/io/github/refinedchicken/tailcraft/server/TailcraftServer.class | sed -n "/lambda\\$register\\$13/,/ireturn/p"; echo "== helper source forwarding lines =="; grep -nE "virtualPort|ServedTCPPorts|OnTCP|DialTCPPort|net.Listen\(\"tcp\"" /home/debian/.t3/projects/tailcraft/helper/cmd/tailcraft-helper/main.go; echo "== live helper sockets (process name truncated) =="; ss -tulpn 2>/dev/null | grep -E "tailcraft-helpe|java.*25565"; echo "== java/helper RSS =="; ps -eo pid,rss,comm | grep -E "java|tailcraft-helpe"'
```

Output:

```text
== helper source forwarding lines ==
27:	virtualPort    = 25565
109:		ServedTCPPorts: []filter.PortRange{{First: virtualPort, Last: virtualPort}},
114:	server.OnTCP = func(port uint16) func(net.Conn) {
115:		if port != virtualPort {
156:	listener, err := net.Listen("tcp", "127.0.0.1:0")
199:			tunnel, err := client.DialTCPPort(dialCtx, virtualPort)
== live helper sockets (process name truncated) ==
udp   UNCONN 0      0                                     0.0.0.0:45052      0.0.0.0:*    users:(("tailcraft-helpe",pid=18706,fd=9))
udp   UNCONN 0      0                                        [::]:50686         [::]:*    users:(("tailcraft-helpe",pid=18706,fd=8))
== java/helper RSS ==
  15187 9297436 java
  18706 30120 tailcraft-helpe
```

#### Receipt - Tailcraft command root requires permission level 4 (bytecode check)

- Exit: 0

Command:

```sh
bash -c 'javap -p -c /var/opencode-tmp/tc-extract/cls/io/github/refinedchicken/tailcraft/server/TailcraftServer.class | grep -B3 -A2 "hasPermission"'
```

Output:

```text
    Code:
         0: aload_0
         1: iconst_4
         2: invokevirtual #258                // Method net/minecraft/commands/CommandSourceStack.hasPermission:(I)Z
         5: ireturn

--
    Code:
         0: aload_0
         1: iconst_4
         2: invokevirtual #258                // Method net/minecraft/commands/CommandSourceStack.hasPermission:(I)Z
         5: ireturn
```



### Additional live client GUI, server-list ping and Sable tests (2026-12-16, agent)

#### Environment and builds
- Current Tailcraft source HEAD `c00a0c7354ba0f444f3b4a73eb6d45381babfb52`; rebuilt JAR `/home/debian/.t3/projects/tailcraft/run/gradle-build/mod/libs/tailcraft-0.1.0-neoforge.1.21.1.jar` SHA-256 `c6695c70817eea09f21e7c8667e03d3c31e19b445d6d92c70ce91adc7eb8c466`. Its `TailcraftServer.class` is byte-identical to the w9 server test JAR (`7a67d73c…`).
- Dedicated full-pack server copy `/var/opencode-tmp/server-tailcraft-c00a0c7` with the current Tailcraft JAR: `Done (47.167s)`, Tailcraft ready, helper started (`--target 127.0.0.1:25565 --key-file .../config/tailcraft/server.key`); address in `config/tailcraft.json` matched console/log; server Java RSS ~9.2 GB; stopped with SIGTERM after tests (log `/var/opencode-tmp/server-tailcraft-c00a0c7/server-console-tunnel.log`).
- Minimal pack client built with `mmt pack-check --pack /var/opencode-tmp/tailcraft-sable-client.mrpack --side client --timeout 180 --json`: 2 mods (Sable 2.0.6 + Tailcraft 0.1.0), NeoForge 21.1.266, Minecraft 21.1.1; passed title screen, world, inventory, creative tabs: 14. Result receipt `/home/debian/.mmt/packs/.runs/portable/2026-12-16T05-14-18.591283633Z-c7ade081/result.json`; reusable instance `/home/debian/.mmt/packs/client/d52282d2` (documented local test artifact, not pack content).
- Dev client driven through mmt agent at `/home/debian/.t3/projects/tailcraft` under `Xvfb :99`; screenshots/GUI assertions via mmt eval; full logs `/tmp/tail-sable-client.log`, `/tmp/tail-client-args.txt`, `/tmp/tail-sable-client` run.

#### Live client GUI results (passed)
- Fresh single-player world -> Open to LAN screen: `Tailcraft: OFF` toggle present at the mixin position; toggling shows `Tailcraft: ON`; Cancel after toggling reopens with `Tailcraft: OFF` (disarmed); Start LAN World with ON started `tailcraft-helper host --target 127.0.0.1:43959`.
- Chat announcement contains translated `Tailcraft address:` with green `[Copy]` click/hover component (`COPY_TO_CLIPBOARD`, value equals helper address); helper join from a second helper using that address produced local TCP listener and persisted >3 s; Save and Quit to Title stopped the host helper immediately.
- Server list: opened Multiplayer -> Add Server; server-address `EditBox` has `maxLength=1024` (patched from vanilla 128) and accepted the 154-character `tcp…` address. Pressing Done created the `OnlineServerEntry`; server-list ping started a `tailcraft-helper join --address tcp…` on the client and reached the server through the Tailcraft TCP tunnel. Entry showed status icon `minecraft:server_list/ping_5`, tooltip `multiplayer.status.ping` args `[4]` (4 ms), and helper logs showed `Accept: TCP ... > ...:25565` / `tcp ok`.
- Pressing Join Server entered `ConnectScreen`, spawned/reused the client join helper, reached the dedicated server's `ServerConfigurationPacketListenerImpl` (server log showed player `Dev`), then landed on `ModMismatchDisconnectedScreen` because the minimal 2-mod client intentionally lacks the full pack's required mods/channels. This proves pasted Tailcraft address -> TCP tunnel -> dedicated server login path works; the mismatch itself is expected test-client composition, not a Tailcraft failure.

#### Sable / TCP-only gap (partial live evidence; not a full Sable activation test)
- Same live Sable client connection logs during both ping and Join attempt: `[Server Pinger/Connector ... Sable]: Starting remote client UDP channel future`, `Client UDP channel active`, `Client UDP channel inactive`, `Closed UDP channel!`. Tailcraft helper logs only TCP accepts on virtual port 25565; `tailcraft-helper` still forwards only TCP.
- Server Sable logs show no `UDP authentication complete` for `Dev`; the Join attempt stopped earlier at `ModMismatchDisconnectedScreen`, so full Sable UDP auth failure through the tunnel is strongly indicated (client UDP channel closes immediately; helper has no UDP forwarding) but not yet isolated on a matching full pack / minimal matching server.

#### Remaining untested
- Failure toast (`tailcraft.connect.failed`) for malformed/unreachable Tailcraft address in live client GUI.
- Helper idle-close after 60 s with client remaining on server list; client helper shutdown on game close/long session.
- Full-pack client join via Tailcraft address (RAM-bound on this 19 GiB host; minimal client hit mod-mismatch before full Sable activation).
- Matching Sable client + matching Sable server through Tailcraft (to capture exact Sable disconnect text/UI), two real remote players, online-mode + whitelist, IP-ban semantics behind 127.0.0.1 helper, lower-permission `/tailcraft` denial.
- Product decision on whether TCP-only Tailcraft is acceptable given Sable UDP requirement; no pack changes made.

#### Final dedicated full-pack boot verification (current Tailcraft JAR, 2026-12-15 21:04–21:11)

Dedicated server `/var/opencode-tmp/server-tailcraft-c00a0c7` with current Tailcraft JAR, Java 21, Xmx8G, under the runtime flock: `Done (51.753s)` at 21:10:32 (wall 369 s from start), helper started and logged `Tailcraft is ready.` at 21:10:53 with the address matching `config/tailcraft.json`, `server.key` sha256 `7d2d798d9484e255cf34318dbe12d73ce357e5f6eebf327d8662930d162781d1`, TCP 25565 listening, clean stop with all dimensions saving and `TAILCRAFT_SERVER_EXIT=0`. `tailcraft-finalboot.json` flags (`address_console_match:false`, `helper_gone:false`, `tunnel_tcp_status_ok:false`, bogus helper RSS 3.2 MB) are parser bugs in the collection script (regex did not match wrapped console address line; `pgrep -f` matched the outer bash command string), not server behavior; the log lines and config above are authoritative. Log: `/var/opencode-tmp/tailcraft-server.finalboot.out`.

Note on earlier receipt: `boot4-disabled.out` retained earlier boot3 lines from 19:42:00 (its `helper count boot4: 8` counts those pre-disabled lines); the disabled boot itself started no helper (live process check and no helper lines after the `Tailcraft is disabled` line at 19:43:10).

#### Receipt - Tailcraft final dedicated boot

- Exit: 0

Command:

```sh
bash -c 'echo "== Done/helper/address/stop =="; grep -aE "Done \(|Tailcraft is ready|Tailcraft is disabled" /var/opencode-tmp/tailcraft-server.finalboot.out; grep -aE "MinecraftServer\]: tcpGFwW" /var/opencode-tmp/tailcraft-server.finalboot.out | tail -1; grep -aE "Stopping server|All chunks are saved|TAILCRAFT_SERVER_EXIT" /var/opencode-tmp/tailcraft-server.finalboot.out | tail -5; echo "== config =="; cat /var/opencode-tmp/server-tailcraft-c00a0c7/config/tailcraft.json; echo; sha256sum /var/opencode-tmp/server-tailcraft-c00a0c7/config/tailcraft/server.key; echo "== json flags =="; cat /var/opencode-tmp/tailcraft-finalboot.json'
```

Output:

```text
== Done/helper/address/stop ==
[21:10:32] [Server thread/INFO] [minecraft/DedicatedServer]: Done (51.753s)! For help, type "help"
[21:10:53] [tailcraft-helper-stdout/INFO] [tailcraft/]: Tailcraft is ready. Players with the Tailcraft mod can join by pasting this
[21:11:05] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (corruptedlands): All chunks are saved
[21:11:05] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (fulgor): All chunks are saved
[21:11:05] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (thalassa): All chunks are saved
[21:11:05] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (cornfield): All chunks are saved
[21:11:05] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (outer_lands): All chunks are saved
== config ==
{
  "enabled": true,
  "address": "tcpGFwWCAw_-K8ddoLhWniNU6MD8UDVJ1NcxKoKZ_FCtpJGdqRL2FrWCAGRsiH7NrGOPf-nXdtD0cofe4rsJiCb9sLuNeRQDHkdmFxWCAeHwr7-heeq-pEZyjOkM5x9CmQeQD-ykEfQe8mPzVdgmFpGQEu"
}

7d2d798d9484e255cf34318dbe12d73ce357e5f6eebf327d8662930d162781d1  /var/opencode-tmp/server-tailcraft-c00a0c7/config/tailcraft/server.key
== json flags ==
{
  "done_at": 369.0,
  "address_console_match": false,
  "address": null,
  "config_address": "tcpGFwWCAw_-K8ddoLhWniNU6MD8UDVJ1NcxKoKZ_FCtpJGdqRL2FrWCAGRsiH7NrGOPf-nXdtD0cofe4rsJiCb9sLuNeRQDHkdmFxWCAeHwr7-heeq-pEZyjOkM5x9CmQeQD-ykEfQe8mPzVdgmFpGQEu",
  "key_sha256": "7d2d798d9484e255cf34318dbe12d73ce357e5f6eebf327d8662930d162781d1",
  "helper_pid": 66063,
  "helper_rss_mb": 3.2,
  "tunnel_tcp_status_ok": false,
  "tunnel_err": null,
  "exit": 0,
  "total_s": 406.4,
  "helper_gone": false,
  "stopping": true,
  "saved": false,
  "tailcraft_ready": null
}
```


<!-- consolidated from research/boot-time-investigation-2026-12-15.md -->

<a id="boot-time-investigation-startup-profile-decode-and-levers-2026-12-16-17"></a>
## Boot-time investigation addendum — startup profile decode and levers (2026-12-16/17)


### Profile decode (2026-12-16, Debian only): spark-boot033.pb = Xtf7dzplar

Decoded locally with a small Java program against the pinned spark JAR's own
shaded protobuf classes (no viewer needed): 14 sample windows, 87 threads,
launch-to-load-complete 13m19s (build-033, 14336 MB).

Summed per-window CPU by thread (not wall time; blocked threads excluded
from the ranking below):
- Render thread ~449 s busy; next real workers: KubeJS ~491 s (includes
  its own work), modloading-worker pool ~289 s, modloading-sync-worker 73 s.

Render-thread self-time top offenders (ms):
| ms | frame |
| ---: | --- |
| 31,696 | `BlockStateModelLoader#lambda$predicate$12` (model load) |
| 20,008 | `org.lwjgl.system.JNI#invokePV` (GL calls) |
| 16,968 | `LithiumDoublePairList#forMergedIndexes` |
| 13,120 | `DiscreteCubeMerger#forMergedIndexes` |
| 11,556 | `VoxelShape#get` |
| 11,304 | `GL32C#glFenceSync` |
| 9,664 | `ThreadLocal$ThreadLocalMap#getEntryAfterMiss` |
| 8,656 | `Object2ObjectLinkedOpenHashMap#getAndMoveToLast` |
| 8,316 | `WindowsNativeDispatcher#CreateFile0` |
| 7,548 | `LithiumDoublePairList#getArray` |
| 7,044 | `IdenticalMerger#forMergedIndexes` |
| 5,952 | `Shapes#createIndexMerger` |

Reading: collision-shape construction (VoxelShape mergers + Lithium
pair list + Shapes#get) is the single biggest cluster on the render
thread, roughly 62 s+ summed, on top of ~32 s model loading and ~31 s
GL/fence work. modloading-sync-worker shows another ~25 s in the same
Lithium shape path.

Candidate levers for the workstation A/B window (after 05:00 Dec 17;
client A/B cannot run on Debian):
1. Lithium shape/collision mixin toggles (check `lithium.properties` keys
   for the pair-list/merger optimizations) - direct test of the top cluster.
2. Model-load reduction (BlockStateModelLoader) - overlaps with the
   earlier top-6 removal experiments.
3. Render pipeline: fewer distinct block models / BEs (OBE is now sole
   BE mesher after BBE removal).

Not yet tested: any lever applied. This is a ranked hypothesis list from
one decoded profile.

### Startup-lever attribution and verdicts (2026-12-17, Debian only)

Deeper decode of the same `spark-boot033.pb` (`Xtf7dzplar`, build-033,
14336 MB heap; predates the 2026-12-16/17 removals and STA 0.7.1 upgrade)
with a pure-Python protobuf parser (no JVM; scripts under
`/var/opencode-tmp/spark_*.py`). "Inclusive" below is summed sampled time
inside the method's subtree across all 14 windows on that thread; it is
not wall time, and the render thread was 448.9 s busy during the 13m19s
launch.

#### What actually drives the shape cluster

- Render thread: `Minecraft.runTick` 426.4 s inclusive; resource-reload
  pipeline (`SimpleReloadInstance.lambda$new$3`) 363.5 s inclusive.
- **MoreCulling 1.0.11 startup culling-shape pass**: reload listener
  `Minecraft.md083e64$moreculling$lambda$moreculling$onBlockRenderManagerInitialized$1$a`
  is **190.0 s inclusive** (52% of the reload pipeline), concentrated in
  windows 9-12 (46.6 + 60.0 + 60.0 + 23.4 s).
  - Inside it: `BlockStateModelLoader` 70.0 s (essentially all of the
    70.5 s model-load total), `net.minecraft.world.phys.shapes` 41.1 s,
    `BlockStateBase.initCache` / `mfix$generateCache` 39.4 s (ModernFix
    lazy blockstate cache generation).
  - Pinned bytecode (`moreculling-neoforge-1.21.1-1.0.11.jar`):
    `Minecraft_managersMixin.moreculling$onBlockRenderManagerInitialized`
    *unconditionally* registers a reload listener calling
    `moreculling$initShapeCache()` on every `Block.BLOCK_STATE_REGISTRY`
    state; the mixin class carries no conditional-mixin restriction.
    `BlockStateBase_cullShapeMixin.moreculling$initShapeCache()` has no
    config read: for `canOcclude == false` states it calls
    `BlockRenderDispatcher.getBlockModel(state)` (forcing ModernFix
    dynamic model loads), and for occluding states it walks all six
    `getFaceOcclusionShape` directions (forcing blockstate cache gen).
    `useBlockStateCulling` (`config/moreculling.toml`, currently true)
    only gates runtime culling in `Block_drawSideMixin`, so setting it
    false would lose the runtime culling without skipping the startup
    pass. Upstream `1.21.1-multiloader` still registers the same
    unconditional listener; 1.0.11 (2026-11-01) is the latest NeoForge
    1.21.1 release on Modrinth. No other current JAR's `mods.toml`
    references `moreculling` (641-JAR scan).
  - Verdict: removing the client-only MoreCulling jar is the only way to
    eliminate this cost; it trades away MoreCulling's in-world culling
    (FPS) benefit, so it is a user/product decision and needs a
    workstation A/B.
- **SplittheAtom 0.7.0 `refreshFluidCaches` init storm**: the
  `commonSetup` DeferredWorkQueue task running on the render thread
  (`SplittheAtom$$Lambda...run` -> `SplittheAtom.lambda$commonSetup$139`
  -> `Brinelogging.refreshFluidCaches`) is 87.2 s inclusive on the render
  thread (shapes path 61.3 s) plus 26.9 s on modloading-sync-worker;
  total ~114 s busy in build-033.
  - 0.7.0 bytecode: `Brinelogging.refreshFluidCaches()` calls
    `BlockState.initCache()` on every `isLogged` state.
  - Current pinned **sta-0.7.1** bytecode replaces that call with
    `BrineFluidHolder.sta$useBrineFluid()` (only assigns the shadowed
    `fluidState` field), verified by comparing
    `/var/opencode-tmp/client-test-029/mods/sta-0.7.0.jar` with
    `mods/sta-0.7.1.jar` (pin in `export-pins.json`, row 669).
  - Verdict: already fixed in the current pack; the build-033 profile
    does not reflect STA 0.7.1. No change needed.

#### Lithium shape/collision toggle lever

Pinned `lithium-neoforge-0.15.4+mc1.21.1.jar` keys live in
`assets/lithium/lithium-mixin-config-default.properties` (placeholder in
`config/lithium.properties`). Relevant keys are all default true:
`mixin.shapes`, `mixin.shapes.shape_merging`,
`mixin.shapes.specialized_shapes`, `mixin.shapes.precompute_shape_arrays`,
`mixin.shapes.optimized_matching`, `mixin.shapes.blockstate_cache`,
`mixin.shapes.lazy_shape_context`, plus `mixin.block.moving_block_shapes`.

- `shapes.shape_merging.ShapesMixin` only injects before
  `new IndirectMerger` in `Shapes.createIndexMerger(...)` and returns
  `new LithiumDoublePairList(...)`. Disabling `mixin.shapes.shape_merging`
  reverts those merges to vanilla `IndirectMerger` (not expected to be
  faster; still does the same merging), while the other hot frames
  (`DiscreteCubeMerger`, `IdenticalMerger`, `BitSetDiscreteVoxelShape.join`
  recursion) are vanilla paths unaffected by the toggle.
- The other shape keys are themselves optimizations; disabling them does
  not remove shape construction, it only removes cache/precompute speedups.
- Verdict: **no Lithium config toggle is a startup-speed lever**; do not
  disable shape mixins. The way to cut the shape work is to remove its
  callers (MoreCulling pass first) or block states.

#### Model-load and render-pipeline levers

- Model loading in the profile is mostly a **downstream effect** of the
  MoreCulling pass (70.0 of 70.5 s `BlockStateModelLoader` time sits inside
  the MoreCulling listener, because ModernFix dynamic resources lazy-loads
  models and MoreCulling forces `getBlockModel` for every non-occluding
  blockstate). Removing mods would still reduce world-join/bake work, but
  at main-menu launch the MoreCulling lever captures most of this number.
- Current 641-JAR static asset scan (hash-verified audit set): 19,549
  blockstates, 94,252 models, 54,852 PNG. Top remaining by
  blockstates+models: `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar`
  (1,440 bs / 11,175 models), `trafficcraft-neoforge-1.21.1-beta-1.2.0+4.jar`
  (1,342 / 5,419), `Design-n-Decor-1.21.1-2.2b.jar` (846 / 3,123),
  `Quark-4.1-490.jar` (809 / 2,542), `create-1.21.1-6.0.10.jar` (643 /
  2,684), `garnished-2.1.9.2+1.21.1-neoforged.jar` (707 / 2,606),
  `mcw-roofs-2.3.2-mc1.21.1neoforge.jar` (605 / 2,683),
  `dawnoftimebuilder-neoforge-1.21.1-1.6.8.jar` (638 / 2,501),
  `tfmg-1.21.1-1.3.3a-community.jar` (466 / 2,307),
  `srtg-1.0.2+1.21.1-neoforge.jar` (162 / 2,453),
  `createframed-1.21.1-1.8.2.jar` (569 / 2,025),
  `mcw-mcwwindows-2.4.2-mc1.21.1neoforge.jar` (328 / 1,887),
  `supplementaries-1.21.1-4.1.6-neoforge.jar` (291 / 1,851),
  `mythicupgrades-neoforge-1.21.1-5.1.1.jar` (232 / 1,880),
  `another_furniture-neoforge-4.0.3.jar` (177 / 1,629).
  Removals are product decisions (TrafficCraft is an intentional keep;
  the previous five-mod cut already removed 39,294 models).
- Render pipeline / block entities: the launch profile shows almost no
  BE/mesher cost at main menu (`Minecraft.tick` 19.3 s,
  `Window.updateDisplay` 14.2 s, Sodium `postRender` 11.3 s, dsurround
  `timeFrame` 5.6 s); no startup lever evidenced in this profile. World
  join/meshing is not in this launch capture.
- Extra unmeasured candidate surfaced by the same profile: Worker-Main
  path validation is ~50 s+ self across workers (regex
  `Pattern$BmpCharPropertyGreedy.match` 47 s, `Pattern.lambda$union$0`
  26.9 s, `ResourceLocation.isValidPath` 19.6 s,
  `FileUtil.isValidStrictPathSegment` 15.2 s), with stems including
  `PathPackResources.handler$fnd001$randomoptimization$listResources`.
  Pinned `randomoptimization-1.8.0-all-1.21.1.jar` has ModConfig option
  `optimize_pack_lookup` (default true, `randomoptimization-common.toml`)
  gating its Path/File/SharedZip/Vanilla pack mixins (and automatically
  toggling overlapping ModernFix/Quick Pack optimizations). Whether
  `optimize_pack_lookup=false` is faster is untested; needs a workstation
  A/B before shipping.

#### Workstation A/B plan (after 05:00 PST Dec 17; not run)

Client testing stays on the Windows workstation; no client launch on
Debian (and heavy JVMs need MemAvailable >= 14 GiB while the AMP server
holds ~16 GiB RSS). Keep shipped pack unchanged until a measured win.

1. Baseline: current client pair (contains STA 0.7.1 + MoreCulling 1.0.11),
   fresh instance; record wall time launch-to-title and log markers
   (Reloading ResourceManager, atlas created, Sound engine started).
   Optionally enable ModernFix `mixin.feature.spark_profile_launch=true`
   in the test copy only to re-profile this candidate.
2. Arm A (MoreCulling removal, client-only test): delete
   `mods/moreculling-neoforge-1.21.1-1.0.11.jar` from a copy of the
   instance (no pack/lock change needed to test); same launch measure;
   verify no MoreCulling in loaded-mod list; separately record in-world
   FPS change (human playtest) before deciding to ship the removal.
3. Optional arm B: `randomoptimization-common.toml` with
   `optimize_pack_lookup=false`; same launch measure (and spark profile
   if comparing Worker-Main path validation).
4. Any winning change ships separately with fence green; MoreCulling
   removal requires the user's FPS-vs-startup call.

Limits: all numbers are from build-033 (pre current removals/STA 0.7.1);
inclusive sums on one thread's sampled time are not wall time; no lever
above has been applied or A/B-tested yet.

### Mod codebase review for startup costs (2026-12-17, Debian only)

Bytecode/asset inspection of the pinned JARs in the 641-JAR hash-verified
audit set plus the build-033 profile and the 2026-12-16 partial client log
(`/var/opencode-tmp/perf-bench-20261216/baseline-client/logs/latest.log`,
646 mods, before the five-mod perf cut). No client launch was run here and
no pack/config change was applied; all client A/B remains on the Windows
workstation. Build-033 profile numbers predate current removals and
STA 0.7.1, so the mechanism evidence matters more than the exact totals.

#### Keep, with no change

- **Split the Atom 0.7.1** (`sta-0.7.1.jar`) - keep. Beyond fixing
  `Brinelogging.refreshFluidCaches` (0.7.0 called `BlockState.initCache()`
  per logged state; 0.7.1 calls `sta$useBrineFluid()`), 0.7.1 also replaced
  0.7.0's CPU `NukeNoise.generate()` (parallel `worleyFbm` stream; 19.4 s
  inclusive on ForkJoinPool workers in build-033) with GPU shader layer
  generation (`NukeNoise.build`; prewarms 16 layers in
  `NukeRenderer.render`). `SplittheAtom.onModelBake` is only 0.8 s
  (wraps tank/pipe models per state). Nuclear/engineering content fits
  the pack direction.
- **Lithium 0.15.4** - keep defaults. Mixins are tick/chunk/entity/AI/shape
  optimizations; `mixin.shapes.shape_merging` only swaps
  `IndirectMerger` -> `LithiumDoublePairList`. No startup toggle to add.
- **ModernFix 5.28.0** - keep. `dynamic_resources` + lazy blockstate cache
  work are deferred by design; MoreCulling's startup pass is what forces
  those model loads/cache builds at launch. Keep `mixin.perf.dynamic_resources=true`
  in the tracked properties.
- **RandomOptimization 1.8.0** - keep defaults. Its `optimize_pack_lookup`
  builds per-pack indexes and still validates the query path with
  `FileUtil.decomposePath` (the validation cost in the profile is the
  per-`listResources` path check, not an extra scan). It cancels overlapping
  ModernFix/QuickPack/FancyMenu pack-lookup mixins when enabled. Other
  switches are gameplay/startup helpers: `lazy_dfu` skips
  `DataFixers.optimize` in client main; `structure_locate_speedup` early-
  rejects impossible structure chunks; `predictable_item_drops=true`
  removes drop-scatter randomness; `fix_boat_fall_damage=true` replaces
  vanilla boat fall handling (Boat Break Fix is not in the pack). Review
  the two gameplay toggles on preference grounds, not startup.
- **FerriteCore 7.0.3** - keep. Its blockstate/model map compaction shows
  4.0-5.8 s in the model path, but it is a major heap saver for the 8 GB
  client target.
- **VanillaBackport 1.2.2** - keep. `EmissiveModelHandler.onModelBake`
  costs 5.5 s self in build-033 (2.4 s in the Dec 16 log); it wraps
  emissive models, but the backport content is wanted.
- **KubeJS 2101.7.2-build.381** - keep. The KubeJS thread totals 490.6 s
  only because it waits on parallel children; self time is 4.4 s.
  Script/recipe content is pack-core.
- **Sodium 0.8.15** - keep. Core renderer; the declared Veil <4.5.3
  incompatibility with Sable's nested Veil 4.3.2 remains unenforced and
  already documented in the per-mod audit.
- Minor startup items not worth action now: CRN `ModExtras.init` (4.1 s
  class init in build-033, not in the current set), spell registry class
  init (~1 s each), loconautics `ColorVariantPack.listResources` 2.1 s,
  Moonlight in-memory pack listing 1.1 s. Mixin classloading/transform
  (`MixinLaunchPluginLegacy.handlesClass` 94.2 s + `processClass` 28.6 s on
  modloading-worker) is the cost of loading 641 heavily-mixined JARs.

#### Decision / fix candidates (worth keeping only if cost accepted or fixed)

- **MoreCulling 1.0.11 (client-only)** - biggest startup cost (190.0 s
  inclusive render-thread listener in build-033; forces model loads and
  cache builds for every blockstate). No config can skip the pass:
  `useBlockStateCulling` only gates runtime `Block_drawSideMixin` culling
  and `initShapeCache`/its reload listener are unconditional (pinned
  bytecode and upstream `1.21.1-multiloader`). Its runtime features
  (aggressive blockstate culling on vanilla + modded blocks, leaves depth
  culling, cloud/rain/sign/painting/beacon/item-frame culling) still help
  low-end FPS, so this is a trade: remove the client-only JAR (no
  dependents) for launch speed, or keep it and accept the startup pass /
  seek a lazy-init upstream fix. Workstation A/B + user call; do not set
  `useBlockStateCulling=false` (loses runtime culling, still pays init).
- **SRTG / terraintool 1.0.2** (`srtg-1.0.2+1.21.1-neoforge.jar`) - 30.43 s
  in the Dec 16 `ModifyBakingResult` breakdown. `NeoGroundModel.wrapAll`
  iterates every block and every possible state, and per state calls
  `GroundQuads.stands`, which does
  `BuiltInRegistries.BLOCK.getKey(block).getPath()` plus a Stream over 16
  suffix strings (`_log`, `_wood`, `_planks`, `_stairs`, `_wall`, ...)
  for each state. That per-state allocation/string scan across all mods'
  blockstates is a clear code bug/optimization target (move block-id test
  outside the state loop or use an O(1) registry lookup); SRTG itself is a
  worldgen preset referenced by the preset boot test, so keep/unpin is a
  user/worldgen decision and an upstream bug report is warranted.
- **PuzzlesLib 21.1.66 + EasyAnvils / EasyMagic / VisualWorkbench** -
  QoL trio registers `ModelEvents.MODIFY_UNBAKED_MODEL` through PuzzlesLib;
  `NeoForgeClientEventInvokers.lambda$registerLoadingHandlers$11` rebuilds
  `getTopLevelModelLocations()` (all blockstate model locations +
  `MISSING_MODEL_VARIANT` + spyglass model) on every `ModifyBakingResult`
  post and invokes callbacks for every location. Under ModernFix dynamic
  baking the Dec 16 log shows four 7.2-7.8 s "Modifying unbaked models
  took" passes (~29.9 s attributed to visualworkbench); build-033 profile
  shows 58.1 s inclusive for `getTopLevelModelLocations`. PuzzlesLib is
  still required by four other QoL mods (DiagonalFences, EasyShulkerBoxes,
  FastItemFrames, LeavesBeGone). Upstream fix: cache/scope model locations
  or push targeted hooks; otherwise removing the three ModelEvents QoL
  mods is a startup win if their utility is not essential.
- **LDLib2 2.2.51** (dependents: Photon Editor 2.1.4, Sable Photomancy
  1.0.1, Synaxis 1.6.3) - keep only with its dependents. Its
  `SpriteSourceListMixin` calls `IRendererResource.onPrepareTextureAtlas`
  at atlas prep, which initializes `ResourceInstance` and calls
  `PackAssets.walkJars()` - a recursive scan of every mod file's
  `assets/<namespace>` tree collecting suffixes (logs "Listed the assets
  of ... namespaces in the mods' jars in ... ms"). Profile: 19.9 s self in
  `Resource.getResourceInstance` on Worker-ResourceReload (LDLib2 package
  21.1 s total). That editor-resource scan runs at startup even if the
  editor UI is never opened; lazy/cached initialization upstream would
  remove it. If the three dependents stay, keep; if not, LDLib2 removal is
  clean.

### Source-verified correction (2026-12-17; branch corrected 2026-12-18): SRTG hot path

The initial check used the repository `main` branch (`d935979`, which targets
MC 26.3) and wrongly claimed `wrapAll` did not exist. The pinned 1.21.1 JAR is
built from branch `mc/1.21.1` (commit `3bc8ca77`); that source and bytecode
use `NeoGroundModel.wrapAll(e.getModels())`, not `replaceAll(NeoGroundModel::wrap)`.

- Entry point: `ModelEvent.ModifyBakingResult` →
  `NeoGroundModel.wrapAll(e.getModels())` in `TerrainToolNeoForgeClient`
  (branch `mc/1.21.1`), looping `BuiltInRegistries.BLOCK` and every possible
  state.
- Per state: `GroundQuads.kind(state)` → `stands(state)` →
  `BuiltInRegistries.BLOCK.getKey(block).getPath()` +
  `BUILT.stream().anyMatch(name::endsWith)` with 16 suffixes
  (`_log, _wood, _stem, _hyphae, _planks, _stairs, _slab, _fence,
  _fence_gate, _wall, _door, bricks, _wool, _concrete, _tiles,
  cobblestone`) - the per-state path+16-suffix cost is confirmed exactly.
- Secondary join observation: `TerrainToolClient` registers an `END_TICK`
  listener calling `RenderLayers.assign` on the first in-world tick, which calls
  `mc.levelRenderer.allChanged()` and forces a chunk-renderer rebuild.
- The 30.43s measurement and profile are unchanged. Issue #62 has a correction
  comment (2026-12-18) recording the branch/API fix and the join observation.

Current-candidate (2026-12-18) server launch profile decode and the shipped
NTGL datapack listing-cache fix are recorded in the
[snapshots archive](snapshots-2026-12.md#ntgl-listing-cache-w16-2026-12-18):
NTGL 3.2.0 `ConfigUtils` rescanned every resource pack once per registered
item/entity type, costing ~33.1 s + 27.4 s in the two reload windows; the
mineaero-core 0.1.2 cache cut controlled fresh/restart launch-to-Done by
~48-50 s to 164 s / 153 s (final snapshot 176 s / 153 s).


<!-- consolidated from research/chunk-generation-comparison-2026-12-16.md -->

<a id="chunk-generation-mod-comparison-superchunk-vs-c2me-vs-generator-accelerator-2-2026-12-16"></a>
## Chunk-generation mod comparison: SuperChunk vs C2ME vs Generator Accelerator 2 (2026-12-16)

Scope: side-chat request to compare [SuperChunk](https://www.curseforge.com/minecraft/mc-mods/superchunk-extreme-chunk-generation), [C2ME](https://www.curseforge.com/minecraft/mc-mods/c2me) and [Generator Accelerator (GA2)](https://www.curseforge.com/minecraft/mc-mods/generator-accelerator), and adjust pack inputs/configs around the mods accordingly. Read-only against shared pack files while the main Coordinator thread holds uncommitted VMP/CRN/Chipped work. A later controlled fresh-world trial was completed on 2026-12-16; see [controlled chunk-generation trial](research/archive/dec-2026-audits.md#controlled-chunk-generation-trial-c2me-vs-superchunk-vs-ga2-2026-12-16).

### Decision summary

**Keep C2ME `0.4.0-alpha.0.124`; keep GA2 removed; do not add SuperChunk 0.7.0.** Controlled fresh-world trial (`chunkgen-trial-2026-12-16.md`): C2ME boot 296.38 s / generation 29.94 s; SuperChunk 0.7.0 318.65 s / 48.18 s (1.61x slower generation); GA2 2.0.21.259 293.15 s / 45.99 s (1.54x slower); both 316.03 s / 56.82 s (1.90x slower); all four reached `Done`, generated, saved and exited 0.

- **C2ME** is already the pack's chunk-system engine. Its generated defaults are working with the pack: the runtime log proves C2ME auto-disables `vanillaWorldGenOptimizations.useEndBiomeCache` for Biolith 3.0.14 and compiles density functions with Tectonic/Biolith; known warnings are benign/client-only. Prior controlled pack test: 256 fresh chunks in 9.30 s with C2ME vs 14.06 s without (~1.51x); post-load ticks equal, terrain payload parity not established. MIT-in-JAR / MIT-on-GitHub vs Modrinth API LGPL-3.0-only mismatch is a distribution-review item (recorded, not silently reconciled).
- **GA2** was removed by commit `135362e` (2026-12-15, user directive): external GitHub pin `2.0.21.259`, configs deleted (`overrides/config/generatoraccelerator2/` absent), C2ME unaffected; GPU features are off/not useful on target laptop; PolyForm Shield limits redistribution. It is a worldgen-stage optimizer that coexists with or stands down under C2ME (`takeOver=false`), not a chunk-engine replacement. The two stale in-pack CSV rows were cleaned by main thread on 2026-12-16 (`pack-mods.csv` row dropped; `mod-registry.csv` marked `in_pack=no,status=removed`).
- **SuperChunk 0.7.0** is a single-mod merge/fork of C2ME + ScalableLux + Lithium + NoisiumForked + VMP + OpenCL GPU kernels. It is a hard replacement, not a stackable accelerator: it refuses to start with standalone C2ME, ScalableLux, Noisium, Moonrise, BetterChunkLoading (and VMP in the tested set), bundles ScalableLux lighting without the `scalablelux` mod id (bypassing Sable's declared incompatibility; pack direction prohibits adding ScalableLux), and contains C2ME/VMP code that the pack's current compatibility/removal work is trying not to re-import. Its GPU path needs OpenCL fp64 (off by default; CPU fallback), and its chunk-saver optimization is forcibly disabled because it would drop NeoForge per-chunk mod data. The controlled fresh-world trial measured it 1.61x slower at generation than C2ME (48.18 s vs 29.94 s; also handled ModernFix/Sable compatibility warnings); adopting it would also require swapping out C2ME, revalidating Sable/Chunksmith/Tectonic/Biolith/Lithium/ModernFix, client/server join, world-save parity, and distributing LGPL source/notice obligations. It is not a drop-in change.

### Comparison

| Dimension | C2ME 0.4.0-alpha.0.124 (installed) | SuperChunk 0.7.0 (not installed) | GA2 2.0.21.259 (removed) |
| --- | --- | --- | --- |
| Role | Multithreaded chunk engine/worldgen optimizations | Forked bundle: C2ME + ScalableLux + Lithium + NoisiumForked + VMP + optional OpenCL | Worldgen-stage optimizer (DFC/aquifer/features/surface/light/storage/parallelism); no chunk-engine replacement |
| Compatibility | Works with pack's Tectonic/Biolith/StreamsReflowing; auto-disables Biolith-incompatible End cache; warns on Java 21 native math + client-only mixins on dedicated | Hard incompatibility declarations against C2ME, ScalableLux, Noisium, Moonrise, BetterChunkLoading; standalone Lithium allowed with stand-down; Sable interaction untested; bundles VMP/ScalableLux code internally | `takeOver=false` keeps foreign mixins; previously logged stand-down under C2ME; removed for low proven value/per scope |
| Evidence | Controlled fresh-world trial (2026-12-16) 29.94 s generation / 296.38 s boot; prior 9.30 vs 14.06 s fresh 256 chunks (~1.51x); matches current boot log + generated defaults | Controlled fresh-world trial 48.18 s generation / 318.65 s boot (1.61x slower than C2ME), ModernFix/Sable compat warnings; vendor CF/GitHub claims 1362 vs 600.5 separate-mods cps (author benchmark, 0.7.0 claims +10% CPU etc) | Controlled fresh-world trial 45.99 s generation / 293.15 s boot (1.54x slower than C2ME), 44-76 hooks disabled; trials and boot logs in archive; no measured pack performance win recorded; removed by user direction |
| License | JAR `MIT` + `LICENSE-MIT.txt`; GitHub API MIT; Modrinth API says LGPL-3.0-only (**discrepancy open**) | LGPL-3.0-only declared in mods.toml; no LICENSE/NOTICE found in core JAR; CF says modpack use allowed | PolyForm Shield 1.0.0; private reference, not redistributable |
| Target hardware | CPU; works on 5-year-old laptop; Java 21 | CPU or optional OpenCL fp64 GPU; GPU off by default; doesn't help non-OpenCL or weak GPUs | CPU; OpenCL/GPU off, biomes off |

### Pack adjustments

1. **C2ME: no config override change.** Keep its generated defaults (`c2me.toml` is generated, not tracked). The runtime logs confirm the pack-specific unsafe integration is automatically disabled (`useEndBiomeCache` due `biolith@3.0.14`) and DFC works with the full current worldgen mod set. Do not add ScalableLux. Keep the C2ME client-module warnings on dedicated as known informational noise; the optional `opts.natives_math` warning is expected on Java 21. Registry metadata follow-up (main thread, 2026-12-16): C2ME CSV rows keep `side=SERVER` because `pakku-lock.json` and both exported mrpack env blocks are server-only; `pakku.json` manifest says `BOTH` (manifest drift, noted). License column records Modrinth API's `LGPL-3.0-only`; `licensing_notes` now records that the deployed JAR declares MIT with `LICENSE-MIT.txt` and GitHub API reports MIT — discrepancy remains open for distribution review.
2. **GA2: stay absent.** No tracked GA2 config/override remains. Main thread will mark the two research CSV rows `in_pack=no,status=removed` in its removal commit; old archived receipts remain historical records only.
3. **SuperChunk: do not add.** If the owner later wants to trial it, it must be a fresh isolated pair with C2ME and VMP removed, ScalableLux/Sable lighting explicitly checked, LGPL notice/source mapped, and fresh-world/join/pregen measurements; it cannot ship alongside current C2ME.

### What remains untested

- Fresh-world boot/generation comparison completed in the [controlled chunk-generation trial](research/archive/dec-2026-audits.md#controlled-chunk-generation-trial-c2me-vs-superchunk-vs-ga2-2026-12-16) (one run per arm, 256 chunks, same seed, 616-mod removal-test server copy); still untested there: Sable interaction/multiplayer join, GPU/OpenCL off vs on for SuperChunk, terrain/save equivalence, and long-run/multiplayer TPS. The 2026-12-16 trial is with APT/config changes applied; no post-trial fresh-world benchmark of the final combined removal pair was run by this side chat.
- No SuperChunk GPU test; no client-join or world-save equivalence test.

### Receipts
#### Receipt - SuperChunk 0.7.0 exact artifact identity

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar; sha512sum /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar; stat -c '"'"'%s %n'"'"' /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar'
```

Output:

```text
675d34658602226a5763c9405f27f6a66b8f3105f6cc15bd677d2005f7dbcc00  /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar
7f9e1715cf87f86c9e78a5657f62c63277cd421a24371de7319e104feb774718fd89c895e0fcf72d8f92fe2ae0cdf414a4955945e7ec743278d5cd1ead24ceb6  /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar
7377193 /var/opencode-tmp/superchunk-sidechat/superchunk-0.7.0.jar
```

#### Receipt - SuperChunk core metadata and incompatibilities

- Exit: 0

Command:

```sh
bash -c 'C=/var/opencode-tmp/superchunk-sidechat/core/META-INF/jarjar/superchunk-core.jar; unzip -p $C META-INF/neoforge.mods.toml | grep -E '"'"'^(modId|version|license|authors|issueTrackerURL)|incompatible|after:|before:|\[\[dependencies'"'"' -A2 | head -60; echo '"'"'--- license/notice files in core:'"'"'; unzip -l $C | grep -iE '"'"'license|notice'"'"' || echo NONE'
```

Output:

```text
license = "LGPL-3.0-only"
# The upstream project's public issue tracker.
issueTrackerURL = "https://github.com/TheProKnightGamer/SuperChunk/issues"

[[mods]]
modId = "superchunk"
version = "0.7.0"
displayName = "SuperChunk"
authors = "TheProKnightGamer (merge of C2ME, ScalableLux, NoisiumForked, Lithium)"
description = '''
Unified worldgen + chunk-performance super-mod. A from-source merge of:
--
[[dependencies.superchunk]]
modId = "lithium"
type = "optional"
ordering = "BEFORE"
--
[[dependencies.superchunk]]
modId = "radium"
type = "optional"
ordering = "BEFORE"
--
# "incompatible" stops mod loading with an error screen naming both mods and the reason below.
# That is the right trade here, because the alternative is not "it works a bit worse" — it is a
# confusing NPE mid-worldgen whose stack names SuperChunk classes.
--
# once it is shown to clash, or declares the bundled mods incompatible itself, instead of being
# worked around in our code.
# ---------------------------------------------------------------------------------------------
--
[[dependencies.superchunk]]
modId = "betterchunkloading"
type = "incompatible"
versionRange = "*"
reason = "betterchunkloading breaks superchunks optimized chunk loading."
ordering = "NONE"
--
[[dependencies.superchunk]]
modId = "scalablelux"
type = "incompatible"
versionRange = "*"
reason = "ScalableLux is already built into SuperChunk; remove the separate ScalableLux jar."
ordering = "NONE"
--
[[dependencies.superchunk]]
modId = "c2me"
type = "incompatible"
versionRange = "*"
reason = "C2ME is already built into SuperChunk; remove the separate C2ME jar."
ordering = "NONE"
--
[[dependencies.superchunk]]
modId = "noisium"
type = "incompatible"
versionRange = "*"
reason = "Noisium is already built into SuperChunk; remove the separate Noisium jar."
ordering = "NONE"
--
# declares "c2me" and "starlight" incompatible for that reason, and that check cannot see the copies
# in here (they load under SuperChunk's mod id). Listed on Moonrise's own declaration: both mods
--- license/notice files in core:
NONE
```

#### Receipt - C2ME installed artifact identity and metadata

- Exit: 0

Command:

```sh
bash -c 'C=/var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar; sha256sum $C; sha512sum $C; stat -c '"'"'%s %n'"'"' $C; unzip -p $C META-INF/neoforge.mods.toml | grep -E '"'"'^(modId|version|license|authors|issueTrackerURL)|\[\[dependencies|modId|discouraged'"'"' | head -30; echo '"'"'--- license files:'"'"'; unzip -l $C | grep -iE '"'"'license|notice'"'"''
```

Output:

```text
a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd  /var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
ad5675893a856663659b4d73285d154615e6c1924fef0f52513e3f07895ba474e3629778087aa8ec0edcfd802c21ee773f6483397bde858ff30a2b62887b208b  /var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
3717706 /var/opencode-tmp/server-multi033/mods/c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
license="MIT"
issueTrackerURL="https://github.com/RelativityMC/C2ME-neoforge/issues"
modId="c2me"
version="0.4.0-alpha.0.124+1.21.1"
authors="RelativityMC, ishland"
[[dependencies.c2me]]
modId = "minecraft"
versionRange = "[1.21.1,1.21.2)"
[[dependencies.c2me]]
modId = "dynview"
type = "discouraged"
[[dependencies.c2me]]
modId = "betterchunkloading"
type = "discouraged"
--- license files:
     1079  1980-01-01 00:00   LICENSE-MIT.txt
```

#### Receipt - C2ME generated config worker limits and Biolith auto-compat note

- Exit: 0

Command:

```sh
bash -c 'C=/var/opencode-tmp/server-tailcraft/config/c2me.toml; test -f $C && { head -5 $C; grep -nE '"'"'globalExecutorParallelism|useDensityFunctionCompiler|useEndBiomeCache|lowMemoryMode|biolith|^version'"'"' $C | head -20; } || echo '"'"'no config file'"'"''
```

Output:

```text
version = 3
# ================================================================
# (Default: 
#    max(
#        1,
1:version = 3
53:globalExecutorParallelism = "default"
127:	useDensityFunctionCompiler = "default"
131:	# Depends on vanillaWorldGenOptimizations.useDensityFunctionCompiler
144:	# Incompatible with biolith@3.0.14 (*) (defined in c2me) 
145:	useEndBiomeCache = "default"
221:	lowMemoryMode = "default"
```

#### Receipt - C2ME runtime compatibility lines in current pack server boot log

- Exit: 0

Command:

```sh
bash -c 'L=/var/opencode-tmp/removal-20261216/server.out; grep -nE '"'"'useEndBiomeCache|biolith@3.0.14|c2me.*natives_math|C2ME.*overrid|Compiling density|Compiled density|incompatible Java version'"'"' $L | head -30'
```

Output:

```text
1732:		Concurrent Chunk Management Engine (Optimizations/Natives Math) 0.4.0-alpha.0.124+1.21.1 (c2me_opts_natives_math)
2550:[m[32m[01:51:53.395] [main/INFO] [C2ME Modules Manager/]: Initializing com.ishland.c2me.opts.natives_math.mixin 
2551:[m[33m[01:51:53.395] [main/WARN] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin due to incompatible Java version, see debug logs for details 
2552:[m[32m[01:51:53.395] [main/INFO] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin 
2652:[m[32m[01:51:54.548] [main/INFO] [C2ME Config System/]: Disabling config vanillaWorldGenOptimizations.useEndBiomeCache: Incompatible with biolith@3.0.14 (*) (defined in c2me) 
```

#### Receipt - GA2 removal commit and absent tracked configs

- Exit: 0

Command:

```sh
bash -c 'git show --stat --oneline 135362e | head -30; echo '"'"'--- tracked GA2 config files:'"'"'; find overrides defaultconfigs -iname '"'"'*generatoraccelerator*'"'"' -print || true; echo '"'"'--- manifest GA2 projects:'"'"'; grep -in '"'"'generatoraccelerator'"'"' pakku/full-source/pakku.json pakku/full-source/pakku-lock.json pakku/full-source/export-pins.json || echo NONE; echo '"'"'--- stale CSV rows:'"'"'; python3 - <<'"'"'PY'"'"'
import csv
for fn in ['"'"'research/pack-mods.csv'"'"','"'"'research/mod-registry.csv'"'"']:
    for r in csv.DictReader(open(fn,newline='"'"''"'"')):
        if '"'"'generatoraccelerator'"'"' in r.get('"'"'slug'"'"','"'"''"'"').lower():
            print(fn, r['"'"'slug'"'"'], r['"'"'side'"'"'], r['"'"'in_pack'"'"'], r['"'"'status'"'"'], r['"'"'detail'"'"'])
PY'
```

Output:

```text
135362e feat(pakku): remove Generator Accelerator 2 (GPU worldgen)
 overrides/config/generatoraccelerator2/compat.toml |  3 ---
 overrides/config/generatoraccelerator2/gpu.toml    |  4 ----
 pakku/full-source/export-pins.json                 | 12 ------------
 pakku/full-source/overrides.sha256                 |  2 --
 4 files changed, 21 deletions(-)
--- tracked GA2 config files:
--- manifest GA2 projects:
NONE
--- stale CSV rows:
research/mod-registry.csv generatoraccelerator2-neoforge BOTH no removed user directive 2026-12-15: removed GA2 external pin (commit 135362e); C2ME remains chunk generator
```

#### Receipt - C2ME prior controlled fresh-region benchmark excerpt

- Exit: 0

Command:

```sh
bash -c 'sed -n '"'"'201,216p'"'"' research/archive/nov-2026-receipts.md'
```

Output:

```text
## W2 — C2ME throughput and Create probe (2026-11-17)

_Source: `research/w2-throughput-followup-20261117.md` (pre-consolidation path)._

The [fixed-window A/B](#w2-fixed-window-c2me-benchmark-2026-11-17) measured post-load ticks. This follow-up measures a synthetic fresh region, not player exploration, a pack-wide speedup or a reason to change pins.

## Fresh-region completion

Same hashed strict inputs (731 entries verified before/after); only C2ME differs. Independent copies, seed `2026111702`, empty world each run. Forceload chunk X/Z 128–143, poll all center blocks once per second with `/execute if loaded`, time command flush to `W2_COMPLETE count=256`. Audit requires 256/256 saved `minecraft:full` chunks, sentinel, clean exit and one local Spark profile.

| Treatment | Runs and elapsed seconds | Median | Chunks/s |
| --- | --- | ---: | ---: |
| C2ME on | 33: 9.544; 36: 9.300; 37: 8.789 | 9.300 s | 27.53 |
| C2ME off | 34: 14.559; 35: 14.058; 38: 13.558 | 14.058 s | 18.21 |

About 1.51× for this workload; timing includes scheduling and up to one second of poll granularity. The primary wrapper sampled the wrong PID, invalidating all six CPU readings. Corrected ABBA runs 39–42 measured mean Java CPU 91.325 vs 102.940 s (two noisy samples per side). Same-treatment same-seed block payloads differed in 96/256 and 75/256 chunks with C2ME, 34/256 and 36/256 without it. No terrain parity or causal attribution.
```

#### Receipt - MMT source pin and jar verified for supplementary diagnostics

- Exit: 0

Command:

```sh
bash -c 'git -C /home/debian/dev/minecraft-modding-tools rev-parse HEAD; sha256sum /home/debian/dev/minecraft-modding-tools/build/distributions/mmt.jar; java -jar /home/debian/dev/minecraft-modding-tools/build/distributions/mmt.jar why /var/opencode-tmp/removal-20261216/server.out; echo why_exit=$?'
```

Output:

```text
168770352795b6fd7a08e3a4dd4f43537b5961e0
783ae2705ec544d3d1b9ccbb6cb467a454b9d9f6981ffc9590ba898195a94a35  /home/debian/dev/minecraft-modding-tools/build/distributions/mmt.jar
server.out: java.lang.NoClassDefFoundError: net/minecraft/client/ParticleStatus
  java at Native Method (java.lang.Class.getDeclaredMethods0), log line 3920
  | [01:52:12] [modloading-worker-0/WARN] [fzzy_config/]:   Critical Deserialization Error: Exception encountered while deserializing TOML
  | java.lang.NoClassDefFoundError: net/minecraft/client/ParticleStatus
  | at Native Method (java.lang.Class.getDeclaredMethods0)
  also: [01:52:19] [modloading-worker-0/INFO] [STDERR/]: [dev.latvian.mods.rhino.CachedClassInfo:getDeclaredMethods:194]: [Rhino] Failed to get declared methods for com.lowdragmc.lowdraglib2.editor.resource.IRendererResource: java.lang.RuntimeException: Attempted to load class net/minecraft/client/Minecr...
  also: [01:52:19] [modloading-worker-0/INFO] [STDERR/]: [dev.latvian.mods.rhino.CachedClassInfo:getDeclaredMethods:194]: [Rhino] Failed to get declared methods for yesman.epicfight.world.capabilities.EpicFightCapabilities: java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/L...
  also: [01:52:19] [modloading-worker-0/INFO] [STDERR/]: [dev.latvian.mods.rhino.CachedClassInfo:getDeclaredMethods:204]: [Rhino] Failed to get declared methods for yesman.epicfight.world.capabilities.EpicFightCapabilities again: java.lang.RuntimeException: Attempted to load class net/minecraft/client/pl...
why_exit=0
```


<!-- consolidated from research/chunkgen-trial-2026-12-16.md -->

<a id="controlled-chunk-generation-trial-c2me-vs-superchunk-vs-ga2-2026-12-16"></a>
## Controlled chunk-generation trial: C2ME vs SuperChunk vs GA2 (2026-12-16)

Scope: side-chat exploratory test requested after the written comparison (`research/chunk-generation-comparison-2026-12-16.md`). Test whether replacing C2ME `0.4.0-alpha.0.124` with SuperChunk `0.7.0`, Generator Accelerator 2 `2.0.21.259`, or both actually improves boot time and fresh-world chunk generation on the current pack. Read-only against shared pack inputs; all runs were in isolated copies under `/var/opencode-tmp/chunkgen-trial-20261216/` and no pack files were changed.

### Method

- Four fresh-world dedicated servers on Java 21, NeoForge 21.1.266, same 616-mod base pack (copy from `/var/opencode-tmp/removal-20261216/server-run` used by the main-thread removal test), seed `2026121601`, level `world`, peaceful, no mob spawning, view-distance 8, simulation-distance 6, Tailcraft disabled. Only the chunk-engine mod set differed:
  - `a-c2me`: C2ME `c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar` (control; C2ME present)
  - `b-superchunk`: `superchunk-0.7.0.jar` replacing C2ME
  - `c-ga2`: `generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar` replacing C2ME (pack-era GA2 config, takeOver=false, GPU off)
  - `d-superchunk-ga2`: both replacing C2ME
- Each run: wait for `Done`, wait until console answers `/spark tps`, settle 60 s, set gamerules, send `/forceload add 2048 2048 2303 2303` (chunks 128..143, 256 chunks), measure time until server logs `Marked 256 chunks` (command blocks while the 256 chunks are generated) and until an `if loaded` probe reports `CHUNKGEN_ALL_LOADED`; sample Java RSS; stop cleanly with `/stop`.
- Host runtime gate respected (`MemAvailable >= 11 GiB`, `run/candidate-intake/.runtime.lock` held). Runs were serial in one systemd unit (`chunkgen-trial.service`).

### Results (single run per arm)

| Arm | Boot wall (s) | Done internal (s) | Send→Marked (s) | Marked→all loaded (s) | Generation total (s) | Peak RSS (MB) | Exit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| a-c2me (control) | 296.38 | 68.174 | 29.54 | 0.40 | 29.94 | 10610.8 | 0 |
| b-superchunk | 318.65 | 83.270 | 46.16 | 2.01 | 48.18 | 10453.3 | 0 |
| c-ga2 | 293.15 | 61.000 | 34.96 | 11.03 | 45.99 | 10492.5 | 0 |
| d-superchunk-ga2 | 316.03 | 79.548 | 54.00 | 2.82 | 56.82 | 10517.0 | 0 |

Relative to the C2ME control: SuperChunk generation was **1.61x slower** (+18.24 s), GA2 was **1.54x slower** (+16.05 s), and both together were **1.90x slower** (+26.88 s). Boot wall time was +7..8% for SuperChunk and both, and -1% for GA2; internal Done time was fastest for GA2 (-7.17 s) and slowest for SuperChunk (+15.10 s), but wall boot differences are within ~22 s and host-load noise. Peak RSS differed by <160 MB.

### Findings and interpretation

- **Keep the C2ME stack.** No tested replacement improved either boot or 256-chunk generation in this pack; all replacements were slower at generation, with SuperChunk slower individually and much slower combined with GA2. This contradicts the vendor/desk comparison's performance promise on the real pack.
- **GA2 was partly standing down under the pack's mod mix:** log `GA2/Compat/: takeover off -> foreign worldgen mixins kept, GA2 hooks may stand down`; 44 (GA2-only) to 76 (with SuperChunk) hook-disabled lines against Tectonic, Lithium, ModernFix, StreamsReflowing, Sable, LeavesBegone, Lootr and others. Removing C2ME did not make GA2 take over because its config has `takeOver=false` and conflicts remain.
- **SuperChunk booted and generated**, confirming it is not blocked on startup with the C2ME swap, but it logged `SuperChunk-Compat` warnings (ModernFix and Sable `ChunkMapMixin` WrapOperation; noise-fill shortcuts off due ModernFix). No Chunksmith `worldgen overreach` lines appeared in B/D (A had 3, C had 2), but that is a log-side observation, not proof of identical terrain; terrain/save parity is untested.
- **Stability/TPS:** all four reached Done, generated all 256 chunks, saved and stopped with exit 0. Pre-generation idle TPS were 20; the post-generation 1-minute average TPS dipped to 12.91 (A), 10.97 (B), 11.69 (C), 9.92 (D) as expected from the generation burst; 5-second samples recovered to ~19-20. One run cannot separate steady-state TPS differences from host noise.
- **No pack input/config change follows from this trial.** C2ME remains the recommendation; GA2 stays absent; SuperChunk is not adopted (performance plus known distribution/ScalableLux/VMP-code concerns from the comparison doc).

### What remains untested

- Repeated runs / statistical variance; this is one run per arm on a shared host.
- Client join, player-present simulation, Sable/Chunksmith/Tectonic interaction under load, terrain/save parity, multiplayer.
- SuperChunk GPU/OpenCL path, lighting/ScalableLux parity, and licensing/source-notice closure.
- Long-running generation throughput beyond a single 256-chunk burst.

### Artifacts

- Trial directory: `/var/opencode-tmp/chunkgen-trial-20261216/` (per-arm `results/<arm>/server.out`, `summary.json`, `commands.log`; `trial.py`, `trial.log`).
- Holds all four arm server logs and summary JSON. Not committed (local test artifacts).

### Receipts
#### Receipt - Chunkgen trial arm results, hashes and TPS samples

- Exit: 0

Command:

```sh
python3 /var/opencode-tmp/chunkgen-trial-20261216/summarize.py
```

Output:

```text
ARM SUMMARY
a-c2me             boot_wall=296.38s done_internal=68.174s gen_send_to_marked=29.54s gen_marked_to_all= 0.40s total_gen=29.94s peak_rss=10610.8MB after_done=10275.6MB after_gen=10522.2MB exit=0 err=None
b-superchunk       boot_wall=318.65s done_internal=83.270s gen_send_to_marked=46.16s gen_marked_to_all= 2.01s total_gen=48.18s peak_rss=10453.3MB after_done= 9981.9MB after_gen=10305.7MB exit=0 err=None
c-ga2              boot_wall=293.15s done_internal=61.000s gen_send_to_marked=34.96s gen_marked_to_all=11.03s total_gen=45.99s peak_rss=10492.5MB after_done=10048.2MB after_gen=10378.3MB exit=0 err=None
d-superchunk-ga2   boot_wall=316.03s done_internal=79.548s gen_send_to_marked=54.00s gen_marked_to_all= 2.82s total_gen=56.82s peak_rss=10517.0MB after_done=10081.4MB after_gen=10405.2MB exit=0 err=None

DELTAS vs a-c2me:
b-superchunk       boot_wall +22.27s (1.08x) done_internal +15.096s gen_total +18.24s (1.61x) peak_rss_delta -157.5MB
c-ga2              boot_wall -3.23s (0.99x) done_internal -7.174s gen_total +16.05s (1.54x) peak_rss_delta -118.3MB
d-superchunk-ga2   boot_wall +19.65s (1.07x) done_internal +11.374s gen_total +26.88s (1.90x) peak_rss_delta -93.8MB

MOD JARS
a04533b015e8e4d411d571c081c3ff7b28fb42ab6dea0046a3cde3e54166befd     3717706  c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
675d34658602226a5763c9405f27f6a66b8f3105f6cc15bd677d2005f7dbcc00     7377193  superchunk-0.7.0.jar
b007fd6bad28580b0f9958909997166abb336c995102f77ba3c416863fb1e638     4020858  generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar

SPARK TPS BLOCKS (unique timestamps in log order)
-- a-c2me (3 unique blocks) --
  02:45:56 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  02:46:56 TPS=10.38, 13.64, 17.88, 19.54, 19.84 tick=4.0/8.7/148.2/4526.0;  4.0/11.0/108.7/4526.0
  02:48:00 TPS=19.9, 19.97, 12.91, 17.99, 19.28 tick=5.6/9.0/136.5/2929.9;  4.0/9.9/155.9/29411.7
-- b-superchunk (3 unique blocks) --
  02:53:53 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  02:54:53 TPS=19.88, 19.94, 19.84, 19.97, 19.99 tick=4.1/7.2/82.1/139.3;  4.0/10.8/65.7/346.2
  02:56:14 TPS=19.22, *20.0, 10.97, 17.15, 18.95 tick=5.7/10.2/101.9/226.4;  4.0/10.0/159.1/46585.4
-- c-ga2 (3 unique blocks) --
  03:01:42 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  03:02:42 TPS=19.96, 19.98, 19.2, 19.83, 19.94 tick=4.1/8.4/127.1/177.9;  4.1/11.8/113.5/557.3
  03:04:01 TPS=20.0, *20.0, 11.69, 17.47, 19.08 tick=5.5/9.8/60.1/134.6;  3.8/10.6/175.3/35041.0
-- d-superchunk-ga2 (3 unique blocks) --
  03:09:49 TPS=20.0, 20.0, 20.0, 20.0, 20.0 tick=None
  03:10:49 TPS=9.23, 12.63, 17.57, 19.46, 19.82 tick=4.1/9.6/174.1/5158.0;  4.1/12.5/164.0/5158.0
  03:12:19 TPS=19.67, 19.83, 9.92, 16.48, 18.67 tick=4.7/8.7/136.9/413.5;  4.1/11.5/162.3/53957.9
```

#### Receipt - Chunkgen trial log diagnostics (warnings/conflicts/errors)

- Exit: 0

Command:

```sh
python3 /var/opencode-tmp/chunkgen-trial-20261216/logs_summary.py
```

Output:

```text
=== a-c2me ===
lines 10300
Can't keep up: 5
worldgen overreach lines: 3
GA2 hooks disabled: 0
GA2 stand down: 0
SuperChunk compat warn: 0
C2ME disables: 3
error/exception lines: 225
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
  4x com.google.gson.JsonParseException: com.google.gson.stream.MalformedJsonException: Unterminated array at line 22 column 
=== b-superchunk ===
lines 11926
Can't keep up: 3
worldgen overreach lines: 0
GA2 hooks disabled: 0
GA2 stand down: 0
SuperChunk compat warn: 4
C2ME disables: 0
error/exception lines: 227
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
  4x com.google.gson.JsonParseException: com.google.gson.stream.MalformedJsonException: Unterminated array at line 22 column 
=== c-ga2 ===
lines 12600
Can't keep up: 4
worldgen overreach lines: 2
GA2 hooks disabled: 44
GA2 stand down: 1
SuperChunk compat warn: 0
C2ME disables: 0
error/exception lines: 236
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  13x java.lang.NullPointerException: Cannot invoke "java.util.List.size()" because "this.stats.locations" is null
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
=== d-superchunk-ga2 ===
lines 12004
Can't keep up: 4
worldgen overreach lines: 0
GA2 hooks disabled: 76
GA2 stand down: 1
SuperChunk compat warn: 4
C2ME disables: 0
error/exception lines: 223
  119x java.util.NoSuchElementException: No value present
  28x java.lang.IllegalStateException: Missing key in ResourceKey[minecraft:root / minecraft:map_decoration_type]: ResourceKey
  6x com.google.gson.JsonParseException: java.io.EOFException: End of input at line 1 column 1 path $
  6x java.io.EOFException: End of input at line 1 column 1 path $
  4x java.lang.RuntimeException: Attempted to load class net/minecraft/client/player/LocalPlayer for invalid dist DEDICATED_S
  4x com.google.gson.JsonParseException: com.google.gson.stream.MalformedJsonException: Unterminated array at line 22 column 
```

#### Receipt - Chunkgen trial arm mix, script hash and live mod/stand-down evidence

- Exit: 0

Command:

```sh
bash -c 'T=/var/opencode-tmp/chunkgen-trial-20261216; sha256sum $T/trial.py; for arm in a-c2me b-superchunk c-ga2 d-superchunk-ga2; do echo "-- $arm mods:"; ls $T/arms/$arm/mods | grep -iE "^(c2me-|superchunk-|generatoraccelerator2-)" || echo "  (none)"; done; echo "-- GA2 stand-down:"; grep -m2 "GA2/Compat.*stand down" $T/results/c-ga2/server.out | cut -c1-220; echo "-- SuperChunk compat:"; grep -m2 "SuperChunk-Compat" $T/results/b-superchunk/server.out | cut -c1-220; echo "-- C2ME active:"; grep -m3 "C2ME Modules Manager.*Disabling" $T/results/a-c2me/server.out | cut -c1-220'
```

Output:

```text
946d9be85736f32ac80c6c54502aaa3fcdc2b1f76ab5e068e58d01b0043b2f50  /var/opencode-tmp/chunkgen-trial-20261216/trial.py
-- a-c2me mods:
c2me-neoforge-mc1.21.1-0.4.0-alpha.0.124.jar
-- b-superchunk mods:
superchunk-0.7.0.jar
-- c-ga2 mods:
generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar
-- d-superchunk-ga2 mods:
generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar
superchunk-0.7.0.jar
-- GA2 stand-down:
[m[33m[02:56:47.561] [main/WARN] [GA2/Compat/]: takeover off -> foreign worldgen mixins kept, GA2 hooks may stand down 
-- SuperChunk compat:
[02:49:36] [modloading-sync-worker/WARN] [SuperChunk-Compat/]: [SuperChunk] dev.ryanhcode.sable.mixin.entity.server_entities_tick.ChunkMapMixin has @WrapOperation in getPlayers in net.minecraft.server.level.ChunkMap, cod
[02:49:36] [modloading-sync-worker/WARN] [SuperChunk-Compat/]: [SuperChunk] dev.ryanhcode.sable.mixin.entity.server_entities_tick.ChunkMapMixin has @WrapOperation in getVisibleChunkIfPresent in net.minecraft.server.level
-- C2ME active:
[m[33m[02:40:59.138] [main/WARN] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin due to incompatible Java version, see debug logs for details 
[m[32m[02:40:59.138] [main/INFO] [C2ME Modules Manager/]: Disabling com.ishland.c2me.opts.natives_math.mixin 
```


<!-- consolidated from research/client-log-followups-2026-12-16.md -->

<a id="client-log-follow-up-backlog-2026-12-16"></a>
## Client log follow-up backlog — 2026-12-16

Status: **unofficial backlog, not investigated**. Log observations from the previous
`mineaeronatics-final-smoke` workstation client run (source log on the workstation,
not copied into Git). Tracked for follow-up; none of these were changed by the train
consolidation or the current performance-cut work.

### Reported log flags

- **Sable**: `Could not parse sable physics block properties ... Not a JSON object`;
  TagLoader ERROR `sable:bouncy unreadable`.
- **KubeJS**: 23 missing tag references for `create:wrench_pickup`.
- **LootDataType**: 532 unregistered `dndecor:slate_dark_metal_plating` + 527 error lines;
  `idas` chests referencing Ice and Fire items.
- **ReloadableServerRegistries**: 339 unknown loot tables in `miscnetcompat/*` and
  `quarkxnet/*`.
- **PathPackResources**: 238 invalid `*.json_condition.json` filenames in
  `create_geology` and `railways`.
- **TooManyRecipeViewers**: 47 WARN / 9 ERROR duplicate EMI categories, broken recipe,
  plugin exceptions.
- **EMI**: 37 WARN / 6 ERROR, plus repeated `ClassNotFoundException:
  com.blackgear.vanillabackport.common.registries.ModItems`.
- **RecipeManager**: `bountifulfares:rice_from_rice_panicle_milling` missing `"primary"`.
- **Curios**: `clipboardslot` unregistered.
- **IntegratedAPI**: missing banners/spawner, 15 occurrences.
- **Every Compat**: 16 occurrences.
- **GeckoLib**: parse errors.
- **Spelunkery**: 111 occurrences.
- **CBCGoingBallistic**: 188 unregistered mappings.
- **Epic Fight**: web-server `ConnectException`.
- **Advancements**: 7 advancements failed to load.

### Previously discussed causes (still to verify against current inputs)

- **C2ME**: `natives_math` compiled for Java 25 while the runtime is Java 21.
- **Vista / Iris**: hard incompatibility; Sable's Vista mixin target missing.

Verification for any fix should use a fresh client run and a receipt-backed record; this
file is only the queue entry.

### Train-candidate smoke run — 2026-12-16 (exact client `a3d01608…e6b4`)

Source: workstation `mineaeronatics-train-smoke` creative world run; full log retained on
the workstation (`train-smoke\latest-smoke-world.log`), not in Git. Client exited cleanly
at 13:03:36; no crash/FATAL/OOM. New observations, still uninvestigated:

- **Tick stalls / YAMO**: ModernFix watchdog ERRORs for 42.3s and 40.0s single server
  ticks; multiple "Can't keep up!" spans (612s/12247 ticks behind, 147s, 35s, 158s, 30s).
  YAMO started synchronous background structure scan of 15,305 structures; progress was
  151 (0% updated) at 12:56:41 and 452 (72 updated, 2%) at 13:00:18 — linear projection
  ~4.8h. Decide whether to keep/reduce YAMO structure scanning.
- **EMI**: in-world reload 582,807ms (~9m43s), recipe bake 63,304ms; 18 NullPointerException
  search errors while `EmiSearch.names` unready; `extra_mod_integrations_rechiseled`
  plugin load failure and vanillabackport `ModItems` NoClassDefFoundError repair-recipe
  errors.
- **Memory**: AllTheLeaks 90% heap warning ~2.5 min after world visible; 14,336 MB heap
  was 87% at splash and hit 90% quickly. `BlockTestLevel` (supplementaries) leak entry.
- **Cosmonautics/Sable**: first-join prompt recommends limiting world size because Sable
  is unstable at large coordinates; answer/click target not tested and default left as-is.
- **Worldgen**: Chunksmith overreach WARNs (create_geology rutile/wolframite veins,
  tfmg:oil_deposit; up to 48 chunks/60,131 blocks refused in one run); StreamsReflowing
  5 chunks fell back after 180s preload wait (`generating on`).
- **Config corrections**: FML rewrote 7 configs as "not correct" on the instance:
  quark-common.toml, mineaero_core-common.toml, create_connected-common.toml,
  thaumaturge-common.toml, electroenergetics-server.toml, aeronautics-server.toml,
  create_fantasizing-server.toml.
- **Other**: fabric:overlays metadata errors x2; MC3-Zouzs-Edition missing metadata WARN
  x35; C2ME static binding violation (c2me-opts-worldgen-vanilla `getBuryContribution`
  PRIVATE @Overwrite); EMI/Sodium `StackBatcher$UnlitFacade$Consumer` unsupported vertex
  path WARN; LMFT "some tags are a bit cooked"; Epic Fight web-server ConnectException;
  Simple Voice Chat timeout during 42s watchdog stall; Diorama tile bake averages
  22.7s/tile at first (later 2.5s/1.5s); 4 advancements failed; EMI/Sable/Vista warnings
  as above.

### Chunksmith pin 5.1.1 validation (2026-12-16, Debian only)

Request relayed from the RW server thread: bump Chunksmith to 5.1.1 + validate.
- Pin: already `chunksmith-5.1.1+1.21.1-neoforge.jar` (sha1
  f1b5757f6cb9af775fa51c94971f5a473fd25fd6) in HEAD (carried by 6fe76ed).
- Config schema: `javap` of `GsonConfig$ConfigModel` in the pinned
  5.1.1 JAR has 41 fields; all 40 keys in our tuned
  `config/chunksmith/config.json` exist; only jar-side `tasks` is absent
  from ours and default-fills. No dead or guessed keys.
- Boot: 5.1.1 boots were run today at Xmx8G and Xmx6G (fresh+restart,
  Done, clean FIFO stop) in the Sable-fix verification (e3b7361), which
  ships this pin.
Untested: live-load behavior of the tuned throttle values at 6G (empty
world only so far).


<!-- consolidated from research/config-key-audit-2026-12-16.md -->

<a id="config-key-audit-vs-pinned-jars-2026-12-16-debian-only"></a>
## Config-key audit vs pinned JARs (2026-12-16, Debian only)

Method (per AGENTS.md Configuration rule: check tracked config keys against the
pinned mod JAR before shipping):

- Read-only script (kept outside Git at `/var/opencode-tmp/config-key-audit.py`):
  for every tracked file under `overrides/config/` and
  `side-overrides/client/config/` with suffix `.toml/.json/.properties`, map it
  to the owning JAR by **exact declared modId** (first `modId` in each JAR's
  `neoforge.mods.toml`; config stem with `-client/-server/-common` stripped,
  normalized), then check each extracted key is present as a string in that
  JAR's `.class/.json/.toml/.properties` entries.
- Scope: 44 tracked config files; 37 mapped to a JAR (the rest belong to
  datapack/config-only content). 75 keys flagged across 3 files.

### Flagged files and dispositions

- `createpropellers-server.toml` (createpropellers 0.4.0): keys such as
  `airPropellerAirEfficiency`, `coaxialRotor11x11Thrust`. **Not dead**:
  `javap` of `CPPhysics` shows per-propeller `thrust`/`airflow` maps keyed by
  the `PropellerType` enum (`COAXIAL_ROTOR_11X11`, ...) and
  `PropellerMedium` efficiency maps, so keys are composed at runtime and can
  never appear as literals. Naming matches enum members.
- `quark-common.toml` (Quark 4.1-490): `Aliases`, `Customs`, `Foods`,
  `Leniency`. Jar contains lowercase `aliases`/`leniency` only; the TOML
  capitalised names sit inside nested tables and are produced by Quark's
  config serialization of map-backed values. **Inconclusive**, not proven dead.
- `thaumaturge-common.toml` (thaumaturge 1.1.1; originally mislabeled 1.1.0): `generateMagicalForest`,
  `generateMagicalForestCaves`, `generateTaintedLands`. Jar has the biome ids
  (`thaumaturge:magical_forest`, `thaumaturge:tainted_lands`) but not the
  literal `generate…` key; likely composed from a biome list.
  **Inconclusive**, not proven dead.

### Limits

- String presence in a JAR proves a key exists somewhere in code; absence does
  not prove a key is dead when names are runtime-composed. Values/types are
  not validated at all by this method.
- A conclusive check per mod needs upstream source or a runtime config load
  (server boot with the config and a logged config dump). The 3 files above
  are the only ones worth that effort; no file was changed on this evidence.


<!-- consolidated from research/mmt-packcheck-2026-12-16.md -->

<a id="mmt-pack-check-on-current-pack-2026-12-16-debian-only"></a>
## MMT pack-check on current pack (2026-12-16, Debian only)

### Tool build (source, never release binaries)
- Source: `/home/debian/dev/minecraft-modding-tools` aligned to `origin/main`
  at `f3a5b169` ("app: bump Rune to b7b1a11b37 ...").
- Built with Java 25: `./mmt package` → passed (6.00 s).
- `build/distributions/mmt.jar`: 5,774,444 bytes, SHA-256
  `630f895086792742a47675210e6e42d22dfdb09d8ad75152759a87ae9b0ce596`.

### Input pack
Fresh pair built from HEAD `2fed6d9` with the documented private-input flow
(`stage-private-inputs.sh` → Pakku 1.5.0 export → `project-exports.py`):
- `/var/opencode-tmp/build-cur/client.mrpack` `1813cadc857cdf5e443ed8d8bbb8fb6d164d52aaae1ea8d5d365318cec268135`
- `/var/opencode-tmp/build-cur/server.mrpack` `b414032455872c8b5b0a6ca386b3e4b724f07b6af9aee4b6ede31bfd4ed91627`
  (byte-identical to the previously verified pair, so HEAD content == that pair)
- Before staging, the private input root was re-synced from tracked counterparts
  (47 files were stale/missing, including `Tailcraft-BSD-3-Clause.txt` and the
  Tailcraft mod JAR `c6695c70…c466` copied from the tailcraft workspace build).

### Command
```
systemd-run --user --unit=mmt-packcheck --collect --wait -- bash -c \
  'python3 tools/heavy-jvm.py -- java -jar .../mmt.jar pack-check \
     --pack /var/opencode-tmp/build-cur/server.mrpack --memory 8G'
```
(run under the 11 GiB gate; unit `mmt-packcheck.service`, 10min 39s,
CPU 44min 12s, memory peak 13.8G, exit 0. Log:
`/var/opencode-tmp/mmt-packcheck.log`; MMT receipt
`/home/debian/.mmt/packs/.runs/portable/2026-12-17T07-03-50.627009753Z-1f1776c4/result.json`.)

### Result: PASSED
- `pack-check: passed (637 seconds)` — W10 full candidate 0.1.0
  (modrinth-mrpack, Minecraft 1.21.1, neoforge 21.1.266, 602 files).
- `New world: opened` → `Same world, second start: opened` (world saved and
  reopened; no crash, no conflict error, no missing dependency).
- No error or warning lines; 28 note lines only:
  - 13 JARs declare narrower Minecraft/loader ranges (e.g.
    `DungeonsArise [1.21,1.21.1)`, `ballastmod neoforge <21.1.227`) but all
    were refuted by the loader actually loading them.
  - 10 pairs of JARs ship the same block/item look/drop files (only one copy
    used): Quark/FastItemFrames, create/create_mixed_casing (45 files), etc.
  - 430 block names are shared by blocks from two or more mods (e.g.
    "acacia drawer" another_furniture vs storagedelight; "accumulator"
    electroenergetics/sta/tfmg) — player-facing confusion, not a fault.
  - 21,600 block items "threw an error when a fake player placed them"
    (real player may differ); 1 block item is in no creative tab.

### Limits
- pack-check is a fresh throwaway world on its own server, not our runtime
  config and not gameplay proof; notes above are advisory, not failures.
- Fake-player placement is not a real player; the 21,600 count needs a real
  in-world repro before it means anything.
- MMT is a supplementary diagnostic; `tools/check.py` and fresh boots still
  own the pack's verification.

### start-check (2026-12-17, server side, current pair)

`start-check --pack .../server.mrpack --side server`: **failed (796 s)**,
597 passed, 4 failed, 1 clash of 602 jars. Triaged:

- `CarryOnAeroCompat-1.21.1-1.1.1.jar` FAILED: Redirector for
  `Vec3.distanceTo(Vec3)` in `PickupHandlerMixin` found 0 targets. Verified in
  the pinned jars: Carry On 2.2.6.13's `PickupHandler` uses
  `ServerPlayer.distanceToSqr(DDD)` instead. CarryOnAeroCompat 1.1.1 is the
  newest upstream release, so no fixed version exists. Public crash reports
  show the same InjectionError crashing on block interaction -> **removed from
  the pack (user approved)**.
- `VanillaBackport-neoforge-1.21.1-1.2.2.jar` CLASH (applies with only its
  required jars): `compat.jer.BiomeHelperMixin` invokes
  `Minecraft.getInstance()`, a client class absent on the dedicated side.
  Real server boots do not reproduce any vanillabackport mixin error (checked
  today's 033/035 logs), so this is a forced-target-load artifact of
  start-check, not a fault. `Delightful-Backport`, `GeophilicBackported` and
  `VanillaBackportXNET` failed only because they require VanillaBackport.
- No `carryonaerocompat`/`jeresources` mixin errors appear in real boots - the
  Carry On one only shows when `PickupHandler` loads (first pickup).

### mixin-check (Tailcraft, 2026-12-17)

`mixin-check --root /home/debian/.t3/projects/tailcraft`: **passed (28.28 s)**
- 6 mixins, all applied by Mixin to 6 target classes.
- Receipt: `/home/debian/.t3/projects/tailcraft/.runs/portable/2026-12-17T08-30-13.909870103Z-6475cc67/result.json`.

### ModPackToolKit static scan (2026-12-17)

- Source `/home/debian/dev/modpack-toolkit` at origin/main `3be114c`; CLI-only
  build (`CGO_ENABLED=0 go build -tags cli_only`): `build/modpacktoolkit`
  12,968,450 B, SHA-256
  `2d1c5aee5e8f697c4ee7b4f51b97ff246744b097dc99dd2d16b12fe4685026c6`,
  version 0.1.0.
- `scan /var/opencode-tmp/build-cur/client.mrpack`: exit 0, **651 mods
  scanned, 0 errors, 1 warning, 4 notes**:
  - WARN duplicate-file (magiclib_core): same file name listed twice with
    identical content claim; the archive holds exactly one
    `overrides/mods/MagicLib-…stable.jar` entry (sha1 34f89852…), so this is
    a tool-side quirk, not a shipped duplicate.
  - INFO unreferenced: alternate_current, magiclib_minecraft_api,
    mineaero_core, tailcraft — standalone/embedded by design.
- Full report: `/var/opencode-tmp/mpk-scan.md` (+ `.json`).

### data-check (mineaero-core, 2026-12-17)

Unsupported on this loader in MMT `f3a5b169`: "data-check reads the game's
data on Fabric only for now; this is a neoforge build. mixin-check and
ui-check work here." Exit 1 is the tool's limitation, not a mod finding.
mineaero-core receipt:
`/home/debian/.t3/projects/mineaeronatics/mineaero-core/.runs/portable/2026-12-17T08-38-55.660919810Z-b16c4b31/result.json`.


<!-- consolidated from research/mod-issue-audit-2026-12-17.md -->

<a id="per-mod-issue-audit-2026-12-17-debian-only"></a>
## Per-mod issue audit (2026-12-17, Debian only)

Every one of the 641 mods in the current client pack went through a static
per-mod scan; findings were verified in four parallel subagent reviews
against the actual JAR bytes. No JVM was launched for this audit.

### Inputs and artifacts (exact)
- Mod set: `/var/opencode-tmp/audit-cur/mods` - all 641 JARs of the current
  client pack, hash-verified (592 matched from the MMT cache + 49 downloaded
  from their pinned URLs, sha1-checked; 0 failed).
- Pack pair at time of audit: `/var/opencode-tmp/build-hd/`
  client `1a31400a…`, server `279b83c6…` (HEAD `84eeba5` lineage).
- Class index (pack + MC server jar + nested jarjar, one level):
  `/var/opencode-tmp/audit-cur/class-index.tsv` (169,245 entries).
- Scanner: `/var/opencode-tmp/audit-cur/scan.py` → `findings-all.jsonl`
  (270 raw findings; fixed 3 scanner bugs during the run: first-modId-only
  pack set, missing nested-jar modIds, `[[mods]] #comment` header parsing).
- Subagent reports: `/var/opencode-tmp/audit-cur/reports/A..D-*.md`.

### What the scan checks
mods.toml declared MC/loader ranges, required deps absent from the pack,
declared incompatible/discouraged deps that are present, mixin target
classes missing from the pack+MC+nested class index, nested jarjar libs,
duplicate classes across JARs.

### Verified findings

#### Declared incompatibilities (A): 20 → 1 applies
- 19 are version-scoped out (range excludes the shipped version).
- 1 applies statically: **Sodium 0.8.15 declares Veil <4.5.3 incompatible**;
  Sable 2.0.6 nests **Veil 4.3.2** (confirmed loaded at runtime in server log).
  NeoForge does NOT enforce it (client boots and plays), Sable 2.0.6 is the
  latest release (no upstream fix to bump to). Watch for rendering bugs;
  no pin change.

#### Dependencies and mixin targets (B): all non-issues
- 2 "missing required" deps are provided by nested jarjar libraries.
- ballastmod declares an old NeoForge range; it boots fine in real runs.
- All 6 missing mixin targets are from unregistered leftover/dev/example
  configs (`devenvironment`, `examplemod`, modmenu compat…) whose classes
  never load. (The one real case earlier was CarryOnAeroCompat, removed in
  `fdd49dc`.)

#### Nested jarjar libraries (C): 13 libraries at >1 version
Top risks: MixinSquared (6 versions / 8 JARs, mixin-critical), Mezz config
(top-level 0.7.4 vs 0.5.12 in TMRV), Sable Companion (17 copies, 3
versions). One reported case was a false positive (same version, different
filename). Which copy JarJar selects is loader logic, not static.

#### Duplicate classes across JARs (D): 3,917 paths
- 2,635 identical content (harmless), 1,282 differ, **zero strict
  mod-class collisions** - every duplicate is a shared/shaded library or a
  bundled copy of another mod.
- Version-skew candidates: TerraBlender 4.1.0.3/4.1.0.8, MixinExtras
  0.5.0/0.5.5, Mezz config 0.5.12/0.7.4, YACL 3.6.6/3.8.2, Accessories
  beta.48/54, Fusion 1.2.12/1.3.17, Kotlin 2.1.20/2.4.21, MixinSquared,
  MixinConstraints, Apollib, Cobalt.
- Runtime winners read from the real server mod table: **TerraBlender
  4.1.0-8, Accessories beta.54, Fusion 1.3.17, Apollib 1.2.0** - i.e. the
  loader resolves skew to the newest copy, which lowers the practical risk.

### Limits
- Static only: classpath order at runtime, nested depth beyond one level
  (the 3,917 is a floor), and client-only mixin paths were not re-booted.
- Notes/warnings here are leads, not gameplay proof.

### Follow-ups worth a work order (not done)
- MixinExtras / MixinSquared multi-version skew: confirm resolved version in
  a client log when the next client session runs.
- Veil/Sodium declared incompat: watch rendering anomalies; revisit when
  Sable updates Veil.

<!-- added 2026-12-17: work order follow-up dispositions and client-log triage -->

<a id="follow-up-dispositions-and-client-log-triage-2026-12-17"></a>
## Follow-up dispositions and client-log static triage — 2026-12-17

Static review of the reported audit follow-ups against pinned JARs, captured
dedicated/client logs, and upstream records (no JVM launched). Local working
reports: `/var/opencode-tmp/wo-investigations-a.md` and
`/var/opencode-tmp/wo-investigations-b.md`.

### Config-key inconclusives (W-26)

- `createpropellers-server.toml`: keys valid. `CPPhysics` builds per-enum maps:
  `toCamel(PropellerType.id()) + "Thrust"` gives `coaxialRotor11x11Thrust`;
  `PropellerMedium.id() + "PropellerAirEfficiency"` gives
  `airPropellerAirEfficiency` (pinned `createpropellers-0.4.0.jar`).
- `quark-common.toml`: keys valid. `PathfinderMapsModule.customs`,
  `ReacharoundPlacingModule.leniency`, `ToretoiseModule.foods`, and
  `VariantsConfig.aliases` are serialized capitalized by Zeta's
  `ConfigObjectMapper` (Quark 4.1-490 + Zeta 1.1-41).
- `thaumaturge-common.toml`: keys valid in pinned **1.1.1** (audit section above
  mislabeled it 1.1.0): `ThaumaturgeCommonConfig` defines
  `generateMagicalForest`, `generateMagicalForestCaves`, `generateTaintedLands`
  under `[world]`, and `BiomeGenerationCondition` reads them. No config change.

### Known warning dispositions

- **C2ME client-module warning on dedicated (W-22):** harmless expected noise.
  The nested `c2me_client_uncapvd` module declares `clientSideOnly = true`, a key
  ignored by NeoForge 21.1.266 (zero `clientSideOnly` references in loader/server
  jars), and its mixin JSON places client targets in the common `"mixins"` list
  rather than `"client"`. Dedicated logs missing `OptionInstance`/`Options`/
  `LevelRenderer` targets, then reaches `Done` and clean stop. Upstream
  C2ME-neoforge #57 closed not-planned as working-as-intended. No change.
- **Lithium × ModernFix `getTemperature` (W-23):** harmless. ModernFix 5.28.0,
  Lithium 0.15.4 and Saturn 0.1.5 all `@Overwrite getTemperature` with the same
  `getHeightAdjustedTemperature(pos)` implementation; ModernFix applies first and
  the other identical overwrites are skipped (ModernFix #11/#290, Lithium #698
  all state harmless). No config change.
- **OpenLoader Connected catalyst guards (W-24):** 16/16 guarded tables match
  Create Connected 1.3.4 after removing `neoforge:conditions`; 16 errors without
  the guard drop to 0 with it. The true-branch item drop still needs Dye Depot or
  a synthetic registry test and remains open.
- **Tectonic overlay warning (W-25):** `fabric:overlays` in Tectonic 3.0.28 uses
  the NeoForge `tectonic:config` condition that Forgified Fabric API cannot parse.
  Tectonic #377 calls the warning harmless; #482 is an open NeoForge report. Local
  dedicated boots are clean; no change.
- **MixinExtras / MixinSquared skew (W-28):** resolved versions confirmed in
  real logs as MixinExtras **0.5.5** and MixinSquared **0.3.9**; older nested
  copies are not loaded. No change.
- **Veil/Sodium incompatibility (W-29):** Sodium 0.8.15 declares Veil
  `<4.5.3` incompatible and FML does enforce this; the pack passes because
  `veil_bonk-0.3.4` adds an FML dependency override (`Allowing Sodium load with
  this Veil version`) plus patches for the old Veil fluid renderer. Sable 2.0.6
  nests Veil 4.3.2; Sable PR #1724 proposes Veil 4.6.0 (open). Revisit on a
  Sable release; human rendering check stays in playtest.

### Client-log follow-up triage (W-27)

- **Already resolved:** Sable physics/bouncy override verified in HEAD/private
  mirror and boots; Backported Spellbooks removal eliminated the VanillaBackport
  `ModItems` NoClassDefFoundError (0 old-package references in 641 JARs).
- **Pack-side fixes applied:** Bountiful Fares rice milling, IDA map icons, and
  invalid advancement parents — see
  [snapshots record](snapshots-2026-12.md#data-pack-fixes-and-current-head-verification-2026-12-17).
- **Actionable upstream / optional overrides (not applied):**
  - `create_delete_and_repeat` 1.3.0 `wrench_pickup` tag typo
    `copper_coghweel`→`copper_cogwheel` (single missing ref, drops the tag).
  - Create: Engineering `createengenieering` empty `clipboardslot.json` plus
    `createengineering` namespace typo in `curios/tags/item/suit.json`.
  - IDAS Ice-and-Fire chest tables (5) and `dread_citadel` spawner list;
    Design n' Decor 256 Dye-Depot-coloured loot tables without Dye Depot;
    Railways 267 optional-mod track loot tables; NotEnoughTrials 339 guarded
    provider refs (validation-only, runtime skipped); Every Compat 8 missing
    Dawn of Time recipes; Spelunkery 111 missing `spelunkery:overrides/*`
    templates (real resource gap); GeckoLib 8 malformed animation JSONs in Born
    in Chaos/Theurgy/Mowzie's; CBC Going Ballistic optional/stale mappings;
    Geology 75 uppercase recipe paths (already W-02) and Railways two uppercase
    dead assets.
- **Known-deferred / non-reproducible:** TMRV/EMI duplicate-category/plugin
  noise needs next workstation client log; Epic Fight offline web-server noise
  has no config toggle; `MC3-Zouzs-Edition` is absent from current inputs (stale
  workstation resource pack).

<!-- added 2026-12-18: W-58 hotspot mod source-code review -->

<a id="hotspot-mod-source-review-2026-12-17"></a>
## Hotspot mod source review — 2026-12-17

Read-only source/bytecode review of every mod named in the client-launch,
server/join and player-present hotspot profiles. Pinned JARs were checked
against upstream tags/commits where available; closed/unpublished sources were
reviewed from pinned bytecode and marked. Local working reports:
`/var/opencode-tmp/wo-hotspot-{a,b,c,d,e}.md`. Profile numbers are sampled CPU
from build-033 or the fresh-world boot, not wall time; build-033 predates the
MoreCulling/QoL-trio removals and STA 0.7.1.

### Highest-value actionable findings

- **Sable 2.0.6 (`ryanhcode/sable` tag `mc1.21.1-2.0.6-neoforge` = `ad8b4d3`):**
  `PhysicsBlockPropertiesDefinitionLoader.INSTANCE.applyAll()` runs from
  `defaultSubLevelContainerInitializer` for **every `ServerLevel` construction**
  (25 levels in the fresh boot), re-applying all 36 definitions and resolving
  state properties/overrides per state each time. Profile exclusive self:
  **~42.3 s on the server thread** (37.5 s in one aggregate node + three smaller
  nodes; 14.8 s `ImmutableMap.entrySet`, 8.5 s `sable$applyPropertySet`,
  10.8 s `getProperty` binary search in override matching). No config toggle;
  upstream fix: apply once per resource reload with a generation guard (or fix
  `/reload` handling), pre-resolve property IDs and override conditions; client
  `ClientboundPhysicsPropertyPacket` repeats per-state work on join too. PolyForm
  Shield license: upstream issue/PR, no redistributed patch.
- **C2ME 0.4.0-alpha.0.124 (source chain `C2ME-neoforge` `backports/1.21.1`
  `88b41272` + `C2ME-fabric` `12896cb2`/@`0126574c`):** worldgen noise time
  (74.3 s `ImprovedNoise`+`PerlinNoise` self) is compiled Tectonic/Geology/vanilla
  multi-noise density work, not C2ME's own code (C2ME package self 3.1 s total).
  Avoidable C2ME cost: `BytecodeGen.finalizeCompilation` unconditionally calls
  `GenDumper.dumpClass`/`dumpDot` on every DFC compilation (`cache/c2me-dfc`;
  26 compiles/6.2 MB/78 files in fresh boot; ~2.65 s self under `dumpDot`).
  Resolved locally 2026-12-18 via `mineaero-core` 0.1.1 `C2meGenDumperMixin`
  (HEAD-cancels `dumpClass`/`dumpDot`; DFC stays enabled; see
  [snapshot evidence](snapshots-2026-12.md#c2me-dfc-dump-suppression-2026-12-18)).
  Optional upstream follow-up remains gating dumps behind a debug option and
  caching identical compiled routers.
- **Moonlight Lib 1.21.1-3.9.6 (source `MehVahdJukaar/Moonlight` `1.21` HEAD
  `76f51a83`; no 3.9.6 public tag/commit; hot classes match bytecode):**
  `ResourceLocationMixin` calls `ResourceLocationSanityCheck.validateNamespace`
  on every `ResourceLocation` construction (2.676 s self, runtime-wide; no
  config). In-memory/listing trie costs: `InMemoryPackResources.listResources`
  1.212 s self / 4.432 s incl; `PathSearchTrie.splitPath` regex `String.split`
  2.664 s incl; `FastSearchPathPackResources.getResource` 3.796 s incl +
  `listResources` 1.0 s incl. Adjacent EveryCompat dynamic pack
  (`REGEN_ON_EVERY_RELOAD`) is 1.398 s per reload vs CACHED_FOLDER providers.
  Upstream: dev/config-gate or cache namespace validation, replace regex split
  with manual scan/O(1) exact lookup, index merged provider; suggest EveryCompat
  use `CACHED_FOLDER`. Keep Moonlight defaults; no local patch.
- **Create: Loconautics 0.1.4BETA (`e6ad5a7`):**
  `ColorVariantPack.listResources` scans all 1,890 asset entries per
  namespace/prefix query and concatenates `prefix + "/"` inside the loop
  (2.224 s self/2.244 s incl; also empty-prefix matching bug and rebuild per
  supplier). Upstream fix: namespace/prefix index, hoist prefix, cache per
  PackType, handle empty prefix. Keep.
- **Spell Engine 1.10.9 (`1.10.9+1.21.1-neoforge` tag `42dc4721`):**
  `CustomModelDiscovery.discoverScrollModels` scans every `models` resource and
  allocates substrings (1.156 s incl) -> four targeted queries;
  `LootHelper.configureFallback` repeats regex match per entry/table (~0.7 s
  incl) -> pre-group/cache applicable entries; runtime
  `PatternMatching.regexMatches` recompiles `Pattern` on every call -> cache.
  Spell Power 1.6.0 startup negligible; minor `getVulnerability` allocations.
  Iron's Spells 1.21.1-3.16.4 (`v1.21.1-3.16.4` = `3d6165c7`): `SpellRegistry`
  class init 1.212 s incl is cold classloading of 114 spells, not an avoidable
  loop; optional cache of serialized spell-config bytes on player join; 7
  nonstandard GeckoLib animation filenames + duplicate `spectral_hammer.json`,
  no parse errors. Spells Gone Wrong (1.568 s incl) and Dark Doppelganger
  (1.056 s incl) are cold `<clinit>` classloading too.
- **Chunksmith 5.1.1 (`39f61a74`):** `lodEnabled="auto"` auto-enables the LOD
  store on dedicated servers even with no renderer, and
  `lodFromExploredChunks=true` synchronously extracts LODs on every explored
  chunk save/unload; pregen LOD store roughly halves pregen throughput (~5 KB
  per chunk) per upstream. Throttle keys match 5.1.1 defaults; overreach
  warnings are diagnostic-only aggregation of vanilla far-chunk write refusals
  (Geology features). No LOD renderer is in the current pack. Candidate config:
  `lodEnabled:"false"` (or `lodFromExploredChunks:false` if optional-LOD store
  is desired) plus existing `worldEnterPregen:false`; verify log and a live
  6 GB pregen A/B (W-20/W-61).
- **YUNG's Better Caves 3.1.7 (`YUNG-GANG/YUNGs-Mods` `b1851344`):** no useful
  TOML config; startup cost small. Worldgen hotspots: per-column
  `HashMap<Integer,Float>` thresholds (~2 MB/chunk short-lived), `CavernLayer`/
  `CaveLayer` noise cubes generated to terrain surface instead of `top_y`
  (~70% wasted cavern noise work), `NoiseGen` nested array allocations per
  subchunk, `AquiferMixin.computeSubstance` `BlockPos`/`ChunkPos` + hash lookup
  before the `y > liquidAltitude` early exit, unbounded `LiquidRegions.cache`
  and `carvedChunkCache`. Upstream fixes for 1–4 preserve output; datapack
  overrides (`cavern_layers: []`, `override_surface_detection`, liquidregions)
  are gameplay-changing fallbacks only. Keep.
- **SRTG/terraintool 1.0.2+1.21.1 (correct source branch `mc/1.21.1` commit
  `3bc8ca77`):** pinned JAR uses `NeoGroundModel.wrapAll(e.getModels())` over
  all block states and `GroundQuads.stands` per-state 16-suffix stream; issue
  #62 corrected with a comment 2026-12-18. Secondary join cost: `END_TICK`
  `RenderLayers.assign` calls `mc.levelRenderer.allChanged()` on first in-world
  tick. Keep; upstream issue #62.
- **Create: Geology 6.0.2 (no public source; CFR decompile of pinned JAR):**
  `ShiftedNoiseMixin` wraps vanilla shifted noise with `GeologyDensity`; custom
  sampler/boundary ≈13.5 s self plus ~11 s wrapped vanilla noise under Geology
  (24 taps per corner, repeated boundary computation, two `terrain()` calls per
  compute; `GeologyChunkPass` per-chunk work also). No config/source repo;
  upstream performance report via publisher form; keep. 75/678 uppercase recipe
  paths confirmed (W-02).
- **Tectonic 3.0.28 (`e4310af1`):** Java classes <0.5 s; real cost is
  data-pack density functions compiled by C2ME DFC (largest root
  `multiNoiseSampler_depth` 31.26 s self = `tectonic:depth` spline path, plus
  biome parameter splines). No safe perf config lever; keep.
- **Split the Atom 0.7.1 (`83a112d`):** fixes confirmed
  (`refreshFluidCaches` -> `sta$useBrineFluid()`, GPU `NukeNoise`); model bake
  loop bounded (~0.8 s). Runtime items for profiling/upstream: every mob every
  40 ticks calls full `RadiationExposure.measure` (before exposure/tracked
  checks), and `BlockStateBaseBrineMixin` wraps `asState()` on global shape/cache
  methods. Optional config mitigation (`affectMobs=false` / longer interval)
  only if server profile confirms; no startup fix.
- **Remaining keep/default verdicts:** RandomOptimization 1.8.0 closed source
  bytecode (extra `ResourceLocation.tryBuild` per query; `optimize_pack_lookup`
  stays W-05 A/B; review `predictable_item_drops`/`fix_boat_fall_damage`);
  ModernFix 5.28.0 (`fe4d0fd6`; dynamic_resources deliberate; `faster_item_rendering`
  is GUI visual-only and needs visual smoke); Lithium 0.15.4
  (`mc1.21.1-0.15.4` = `4fe34360`; shape cost caller-driven, no toggle);
  FerriteCore 7.0.3 (`build-7.0.3` = `fa7e105e`; dedup heap tradeoff);
  VanillaBackport 1.2.2 (`fc8d41e6`; three model-registry scans in
  `EmissiveModelHandler.onModelBake` + per-call wrapper allocations — optional
  upstream issue); LDLib2 2.2.51 (`1.21` HEAD `668dca91`, v2.2.51; atlas-prep
  `PackAssets.walkJars` 1058 ms for 682 namespaces + second unlogged `list()`
  walk; no toggle, required by Photon/Synaxis/Sable Photomancy — upstream issue
  warranted); PuzzlesLib 21.1.66 (`89c548f`; remaining four dependents do not
  register `ModelEvents`, so heavy bake loops are dead; keep); KubeJS
  2101.7.2-build.381 (`2461c98c`; startup ~3 s client is engine/context, script
  0.168 s; local web server defaults enabled — optional config disable; update
  check background-only with no opt-out); Sodium 0.8.15 (`mc1.21.1-0.8.15` =
  `8cd84c26`; keep defaults; optional config-rewrite nit, Veil Bonk mitigation
  confirmed, stale bettergrass/betterbiomeblend mixin-target warnings).

### Corrections to earlier notes

- **SRTG source branch:** the prior "Source-verified correction" below cited
  `main` `d935979` (MC 26.3) and claimed no `wrapAll`; the shipped 1.21.1 JAR
  matches branch `mc/1.21.1` (`3bc8ca77`) where `wrapAll` exists. Issue #62 has
  a correction comment; the 30.43 s/per-state finding stands.
- **Sable cost:** earlier summary "~9 s" counted only mixed-in method self time;
  the full `applyAll` call subtree is ~42.3 s exclusive self on the Server thread
  in the same boot, repeated across 25 `ServerLevel` constructions.
- **C2ME attribution:** the 74.3 s noise time is compiled terrain density
  functions; C2ME's avoidable cost is the 6.2 s DFC compilation/debug dump, not
  noise math.
- **PuzzlesLib:** after QoL-trio removal, no current dependent registers
  `ModelEvents`; the previously measured 58 s `getTopLevelModelLocations` path
  should no longer run.
- **Geology:** the earlier "~21 s Geology/Tectonic" combines ~13.5 s Geology
  custom sampler self + ~11 s wrapped vanilla noise under Geology; Tectonic's
  Java cost is <0.5 s, with its density data costing via C2ME DFC.

## W-51 mod-registry reconciliation — 2026-12-17

Reconciled the 16 pack files the generator reported as `pack_files - have_files`
after the 39-mod 2026-12-15 update and embedded-pin changes. All sixteen now map
to a single current pack row with no phantom pack rows.

Generator changes in `research/candidate-trials/build_mod_registry.py`:

- External overlay derives current `source`/`version_pin` from each
  `export-pins.json` download URL (`CF <folder><3-digit file>` for
  edge.forgecdn.net, `GH <tag>` for GitHub releases, version id for Modrinth
  CDN), and updates the matched row's `file` and pin instead of keeping the
  old queue/manifest file and pin.
- Embedded overlay iterates `export-pins.json` `embedded` directly (removing
  the stale hardcoded `EMBEDDED` set), updates the matched `file`, adds
  `mineaero-core` (World Generation, local embedded source build), and moves
  the dropped `mineaero-shipregistry-shim` to removed history in
  `REMOVED_EXTRA`.
- `by_stem` deduplicates row objects, and the Modrinth metadata fetch includes
  `REMOVED_EXTRA` project ids so historical removal rows keep their categories.
- Regeneration now asserts both `pack files not represented` and
  `pack rows not in pack files` are empty.

The sixteen reconciled files and their current pins:

| Pack file | Registry row | Pin |
| --- | --- | --- |
| `aerowarptics-1.4.0.jar` | create-aerowarptics (row 49) | CF 9953657 |
| `alternate_current-mc1.21.1-1.9.0-mineaeronatics.jar` | Alternate Current (row 222) | embedded (row pin PCNyL6v4) |
| `boids-1.21.1-NeoForge-2.0.0.jar` | Boids (row 252) | CF 9966272 |
| `casters_gauntlet-1.21.1-1.3.0.jar` | thaumaturge-casters-gauntlet (row 112) | CF 9817629 |
| `cbcaeronauticsmissiles-0.2.1.jar` | create-simulated-missiles-create-aeronautics (row 46) | CF 10098316 |
| `ExtremeSoundMuffler-4.07_NeoForge-1.21.1.jar` | Extreme Sound Muffler (row 193) | CF 10188149 |
| `MecanumWheels-1.21.1-1.0.2.jar` | aeronautics-mecanumwheels (row 119) | CF 9373137 |
| `mineaero_core-0.1.1.jar` | mineaero-core (new) | embedded local build |
| `SkyLands-Reimagined-NeoForge-1.21.1-v0.9.6.1.jar` | skylands-neoforge-port (row 80) | CF 10218974 |
| `sta-0.7.1.jar` | Create: Split the Atom (row 669) | CF 10309927 |
| `thaumaturge-1.21.1-NeoForge-1.1.1.jar` | thaumaturge (row 110) | CF 9815157 |
| `thaumaturgeadditions-1.2.5-NeoForge-1.21.1.jar` | thaumaturge-additions (row 115) | GH v1.2.5-NeoForge-1.21.1 |
| `ThaumaturgeOptimization-1.21.1-NeoForge-1.6.1.jar` | thaumaturge-optimization (row 116) | CF 10342544 |
| `thaumic_aeronautics-1.21.1-1.1.0.jar` | thaumic-aeronautics (row 109) | CF 10156669 |
| `toomanyrecipeviewers-0.9.4-mc.21.1.jar` | TooManyRecipeViewers (row 179) | CF 9600357 |
| `VanillaBackportXNET-1.21-v2.0.jar` | vanilla-backport-x-not-enough-trials (row 169) | CF 9930873 |

Regeneration from repo root with the venv Python printed:
`pack files not represented: []`, `pack rows not in pack files: []`,
`registry rows: 792  pack rows: 645  expected pack: 645` (statuses include 64
removed; pack categories 284 Content / 123 QoL / 71 World Generation / 64
Cosmetics & Visuals / 55 Libraries & Core / 42 Performance / 4 Compatibility &
Patches / 2 Server & Admin). Existing external pins whose rows had blank or
older pins (for example `thaumaturge_tinkerer`, `thaumic-bases-unofficial`,
`Thaumaturge Tweaks`, `create_engines`, `srtg`) also gain their current
`export-pins.json` pin/source in the same regeneration.

Verification: regeneration succeeds with both assertions; `ruff`,
`tools/validate-csvs.py`, `tools/audit-pakku.py --inventory`, and the 69-test
unit suite pass. The full `tools/check.py` stops at `export pins and checksums`
on a pre-existing CRLF-vs-LF checksum mismatch for two unrelated
`minea-recipe-fixes` advancement files (`give_quest_trader_trade.json`,
`wander_add_map.json`) from commit `444597f`; those were not changed here.

<a id="w34-w35-static-log-dispositions-2026-12-17"></a>
## W-34/W-35 static log and source dispositions — 2026-12-17

Static review (no JVM launched) of the train-smoke flags and remaining W-35
noise against the pinned JARs in `/var/opencode-tmp/audit-cur/mods`, captured
local client/server configs and logs, and the existing trial records. The
13:06 train-smoke log itself is retained only on the workstation; local
captures cover the same pinned mod versions and later trials. No pack config or
data change was made by this investigation.

- **EMI/TMRV initial in-world reload (582,807 ms) and recipe bake (63,304 ms):**
  stale pre-cleanup measurement, not a current 582 s baseline. The train-smoke
  client (`a3d01608…e6b4`, 14,336 MB heap) also ran the synchronous YAMO
  15,305-structure scan and Diorama GPU bakes, with ModernFix watchdog
  42.3 s/40.0 s ticks, and heap was 87% at splash. Later trials without Diorama
  (and with YAMO auto-scan off, Rechiseled and Backported Spellbooks removed)
  completed EMI in-world reload with `Baked 208,964 recipes in 30,809 ms`; at
  16 GB LAN join the post-join EMI/TMRV reload took ~2m02s (TMRV plugins
  21,049 ms), heap was transiently 100% then settled 62–64%, no 102 s block and
  seven 2.2–3.6 s stalls during plugin load. At 14 GB the same indexing hit a
  102 s stall while heap was 100% (ZGC pressure). Pinned EMI 1.1.24
  `EmiReloadManager` runs a daemon reload worker (`Starting EMI reload...`,
  `Baked ... recipes in ...`, `Reloaded EMI in ...`); `EmiSearch.bake` publishes
  `names/tooltips/mods/aliases` only at the end, and `NameQuery`/`ModQuery`
  dereference `EmiSearch.names`, explaining the 18 search NPEs if the player
  searches before bake completes. TMRV 0.9.4 `JEIPluginManager` loads JEI
  plugins via `ForkJoinPool`/main/`singleThreadedDispatch` and logs per-phase
  `[TMRV] Dispatching '%s' took %dms`, per-plugin `Loaded in {}ms`, and
  `[{}] {} threw exception after {}ms`; per-plugin attribution needs the next
  workstation client log. ExMI Rechiseled plugin failure and VanillaBackport
  `ModItems` repair errors are resolved by the removals (0 in later logs).
  Disposition: old numbers were amplified by 14 GB heap pressure plus YAMO and
  Diorama stalls; keep the 16 GB client floor (W-03/W-06); capture current-HEAD
  timing/plugin attribution in W-70; no EMI/TMRV change until a specific slow
  or failing plugin is identified via `config/tmrv_plugins.json5`
  (`typeOverrides`, `defaultPhaseOverrides`, `pluginPhaseOverrides`,
  `blockedEMIPluginModIDs`).
- **AllTheLeaks 90% heap warning:** threshold symptom, not proof of a leak.
  `ATLProperties` defaults `memoryUsageWarningPercentage=90` (generated
  `config/alltheleaks.json`, not tracked). `MemoryMonitor.tooMuchMemoryUsage`
  compares `Statistics.getCurrentMinMemoryInMb()/getMaxMemoryInMb()` to that
  threshold, sends the `too_much_memory_usage` chat message, prints the
  `checkLeaking(false)` summary, and stops the report. The 14,336 MB run was
  already 87% at splash and hit 90% quickly; 16 GB settled 62–64%.
  `BlockTestLevel` is Supplementaries' fake cauldron `ServerLevel`
  (`FaucetBehaviorsManager.onLevelLoad` -> `BlockTestLevel.get` -> Moonlight
  `FakeLevelManager`, invalidated at the end of `onLevelLoad`); AllTheLeaks
  `LevelMixin` tracks `Level` instances by weak reference and
  `checkLeaking(false)` skips explicit GC before summarizing, so that entry is
  not evidence of persistent retention. Disposition: keep the 90% threshold;
  keep the 16 GB heap floor and re-check only if the warning appears at 16 GB
  after settle (W-07).
- **RightClickHarvest hello-packet timeout:** cosmetic client warning. The
  server sends `HelloPacket` S2C on `PlayerEvent.PLAYER_JOIN`;
  `RightClickHarvestClient` counts `delay=100` client-level ticks, then if
  `showServerWarning` is true and `serverHasSaidHello` is false logs
  `WARN Server has RightClickHarvest installed, but the hello packet was not
  received before timeout` at most once per session. Harvest behavior is
  server-side and does not depend on this packet. `config/rightclickharvest.json5`
  has `showServerWarning: true`; setting `false` suppresses the line.
  Disposition: no pack change; optional suppression if noise matters (W-71);
  no harvest failure was observed (W-07).
- **Epic Fight offline web-server `ConnectException`:** source confirms an
  existing client toggle. `ClientConfig` registers `[ingame] enable_cosmetics`
  (default `true` in `config/epicfight-client.toml`); `EpicSkins.initEpicSkins`
  checks `EpicFightServerConnectionHelper.supported()` and `enableCosmetics`,
  then calls native `getPlayerSkinInfo()` to `https://epic-fight.com` (helper
  `HttpClient` connect timeout 60,000 ms); its callback logs
  `ERROR Failed at connecting Epic Fight web server: <message>` on exception.
  `RemoteAssets.getRemoteMesh/getRemoteTexture` serve cosmetics. Setting
  `enable_cosmetics = false` skips the HTTP request and uses the default cape;
  no gameplay effect, only patron cosmetics disabled. Disposition: corrects the
  earlier "no toggle found" note; optional client override decision and
  verification in W-71; nonfatal.
- **Simple Voice Chat timeout during watchdog stall:** expected keep-alive
  timeout under a 42 s stall. Server sends keep-alives from dedicated UDP
  `Server$ProcessThread` every `keep_alive=1000 ms` (config default) and drops
  connections after `keep_alive*10` = 10 s (`Player {} timed out`, then
  `initializePlayerConnection` reconnects); client
  `ClientVoicechatConnection.checkTimeout` logs `Connection timeout` and
  disconnects after the same 10 s without a server keep-alive. A 42 s
  JVM/server-tick stall starves keep-alive exchange; it is downstream of the
  stall work (W-11/W-07), not a voice-config defect. Disposition: no config
  change; retest voice UDP 24454/LAN under W-08/W-07.
- **Cosmonautics/Sable world-border prompt:** client-only one-time chat prompt.
  `RocketNauticsClientEvents.onClientTick` on the first in-world tick with
  `config/rocketnautics-client.toml` `hasShownWorldBorderWarning=false`
  (default) calls `showWorldBorderWarning`: it sets and saves the flag true
  immediately, then sends the prompt. `[Yes]` runs client command
  `/rn limit_world_border`, sending `LimitWorldBorderPayload` to the server;
  `NetworkHandler.handleLimitWorldBorder` allows the singleplayer owner or
  permission level >=2 to call `setSize(40000.0)` and show
  `chat.rocketnautics.world_border_warning.success`, otherwise sends
  `no_permission`. `[No]` has no click event (keeps the current border). No
  crash and no server config; multiplayer non-ops get `no_permission` if they
  click Yes. Disposition: no pack change; live click/no-permission check in
  W-72/W-07; ops can run `/worldborder set 40000`.


<!-- added 2026-12-18: W-24 Connected catalyst guard true-branch test -->

<a id="connected-catalyst-true-branch-w24-2026-12-18"></a>
## Connected catalyst guard true-branch test (W-24) — 2026-12-18

Status: true branch verified in an isolated dedicated-server test copy with
test-only Dye Depot 2.1.3; clears W-24. No pack input, config or override
changed; Dye Depot remains outside the pack.

### Setup and static check

- Base: extracted `/var/opencode-tmp/w39-20261218/server.zip` (SHA-256
  `4abff681a7d3bf016c08bd0aff09ca0a4e19c2fa0069a56b4846f6e3fa103985`) into
  `/var/opencode-tmp/w24-20261218/srv`; added test-only
  `dye-depot-1.21.1-neoforge-2.1.3.jar` from Modrinth version `CLaWmYU6`
  (1,624,537 bytes; SHA-256
  `77825c5e8f9fe4d23fa9b63076c8fe8f259be19f9b01d2b6344371a2f7b09377`,
  SHA-512
  `94e04613e5b46fd57cc977d2ed646a834d6f69b137ab5ea6ae301c1b55956f5c430d207ba11857fae32fda09e605eec477f32ad7b86759dbd64c6080f2b25c5f`)
  to `mods/` only. Voicechat remained on test-only port 24455. Dye Depot's
  metadata says `CC0-1.0` while its embedded `LICENSE_Dye Depot` says
  `The ARR License (ARR)`; it is test-only and is not a pack candidate here.
- With Dye Depot present, Create Connected 1.3.4 conditionally registers the
  16 extra DyeColor fan dyeing catalyst blocks, making the guarded
  `neoforge:item_exists` conditions true.
- Static check confirmed 16/16 local
  `overrides/config/openloader/packs/minea-connected/data/create_connected/loot_table/blocks/dye_depot_*.json`
  files match upstream Create Connected 1.3.4 tables exactly after removing
  `neoforge:conditions`; each condition is `neoforge:item_exists` for
  `create_connected:<file stem>`.

### Verification

- Fresh boot with test-only Dye Depot: launch `2026-12-18T06:08:51Z` ->
  `Done (70.543s)` at `06:11:57Z`; clean stop (`exit=0`, `stopping=yes`,
  `chunks_saved=yes`); **0** `dye_depot` catalyst loot parse errors (guarded
  tables loaded through the true branch). The first probe script had a shell
  quoting bug (`${color}` literal in single quotes) so its commands failed
  without changing the world; results below come from the corrected restart
  probe.
- Restart same world with corrected probe script: launch
  `2026-12-18T06:13:04Z` -> `Done (31.559s)` at `06:15:35Z`; clean stop
  `exit=0`, `stopping=yes`, `chunks_saved=yes`; **0** catalyst parse errors.
- Probe for all 16 colors (amber, aqua, beige, coral, forest, ginger, indigo,
  maroon, mint, navy, olive, rose, slate, tan, teal, verdant): after
  `forceload add 0 0`, each iteration ran
  `setblock 0 100 0 create_connected:dye_depot_<color>_fan_dyeing_catalyst`,
  `loot spawn 0 102 0 mine 0 100 0`, then
  `execute if entity @e[type=item,nbt={Item:{id:"create_connected:dye_depot_<color>_fan_dyeing_catalyst"}}] run say W24_DROP_<color>_OK`,
  followed by `kill @e[type=item]`. The server log recorded
  `Dropped 1 [<Color> Fan Dyeing Catalyst] from loot table create_connected:blocks/dye_depot_<color>_fan_dyeing_catalyst`
  and the matching `W24_DROP_<color>_OK` marker for **16/16** colors.
- False branch without Dye Depot remains clean: the final snapshot's fresh
  boot `/var/opencode-tmp/w39-20261218/run/server-fresh.out` has **0**
  `dye_depot` catalyst parse errors; the earlier guard comparison showed 16
  parse errors without guards and 0 with guards.
- Receipt: `/var/opencode-tmp/receipt-w24.md`.

### Limits

- This is a dedicated-server command simulation (`setblock` + `loot ... mine`
  block-loot path), not a human block-break/tool test or client render check;
  tool-based drops use the same loot table path. No pack rebuild or config
  change was needed. If Dye Depot is ever considered as a pack addition, review
  its conflicting metadata/license text and gameplay/balance independently.


<!-- added 2026-12-18: W-30 MMT pack-check notes triage -->

<a id="mmt-packcheck-placement-triage-w30-2026-12-18"></a>
## MMT pack-check notes triage (W-30) — 2026-12-18

Status: triaged from the saved MMT receipts and current-snapshot logs; no pack
change needed. Clears W-30.

### 21,600 fake-player placement errors were one removed mod

- Old MMT pack-check `2026-12-17T07-03-50.627009753Z-1f1776c4` ran the
  pre-removal 602-file "W10 full candidate" and included
  `CarryOnAeroCompat-1.21.1-1.1.1.jar` plus Carry On 2.2.6.13. Its
  `probe-place.json` shows 21,600 block items attempted, 1 hidden, 0 placed,
  21,600 failed, 0 landed; every failed entry has the identical first error
  line:
  `org.spongepowered.asm.mixin.transformer.throwables.MixinTransformerError: An unexpected critical error was encountered`.
- The matching `8-server-place.log` contains **21,600** `MixinTransformerError`
  entries and **21,600** occurrences of the root cause:
  `Critical injection failure: Redirector CarryOnAeroCompat$distanceTo(Lnet/minecraft/world/phys/Vec3;Lnet/minecraft/world/phys/Vec3;Lnet/minecraft/server/level/ServerPlayer;)D in carryonaerocompat.mixins.json:PickupHandlerMixin from mod carryonaerocompat failed injection check, (0/1) succeeded. Scanned 0 target(s). No refMap loaded.`
- Trigger path: MMT's `Placement.place` invokes
  `ServerPlayerGameMode.useItemOn` -> `CommonHooks.onRightClickBlock` ->
  Carry On `CommonEvents.onBlockClick` line 82, which loads `PickupHandler`;
  CarryOnAeroCompat 1.1.1's broken redirector fails injection there before any
  block placement can happen. This is the same defect already diagnosed by MMT
  `start-check` and removed in commit `fdd49dc`
  (`CarryOnAeroCompat-1.21.1-1.1.1.jar` is absent from `pakku.json`,
  `pakku-lock.json` and export pins).
- Current snapshot `/var/opencode-tmp/w39-20261218/server.zip` (598 mod JARs;
  SHA-256 `4abff681a7d3bf016c08bd0aff09ca0a4e19c2fa0069a56b4846f6e3fa103985`)
  contains Carry On 2.2.6.13 and no `CarryOnAeroCompat`; both current
  fresh/restart logs have **0** `MixinTransformerError`, **0**
  `InjectionError`, **0** `CarryOnAeroCompat` and **0** VanillaBackport mixin
  errors. No real-player block placement defect is implied; the 21,600 count
  was stale pre-removal MMT output, not 21,600 faulty block items. A future
  full MMT pack-check rerun on the current snapshot would only refresh the
  probe notes.
- MMT source checkout `/home/debian/dev/minecraft-modding-tools` is at
  `d2beb41d` (latest `origin/main`; source-built `mmt.jar` 5,774,444 bytes,
  SHA-256 `363d61fadf05840cf2ccb068e4a0cb0b8126822ccdd9d4bbd261bc9696c217dd`).

### 430 shared block names (advisory)

The old MMT note lists 430 display names shared by blocks with different
registry IDs across mods: examples `acacia drawer` (`another_furniture` vs
`storagedelight`), `acacia shelf` (`another_furniture` vs `minecraft`),
`acacia shutter` (`another_furniture` vs `mcwwindows`), `accumulator`
(`electroenergetics` vs `sta` vs `tfmg`), `air intake` (`create_engines` vs
`tfmg`) and `altar` (`aether` vs `graveyard`). These are player-facing naming
confusions, not duplicate registry IDs, load failures or missing dependencies;
no pack change. The separate 1-block `not-checked` note (no creative tab or
debug block) is likewise advisory.

### VanillaBackport start-check clash (forced-target-load artifact)

Old MMT `start-check` `2026-12-17T08-14-54.203207336Z-bcc400cb` failed
VanillaBackport 1.2.2 only when started with its required jars alone:
`vanillabackport.mixins.json:compat.jer.BiomeHelperMixin` calls
`Minecraft.getInstance()` (client class absent on dedicated), and
Delightful-Backport / GeophilicBackported / VanillaBackportXNET failed only
as dependents of that isolated run. Real dedicated boots load VanillaBackport
1.2.2 alongside its dependents without mixin errors (current logs: 0
`VanillaBackport` mixin/exception lines), confirming the artifact. Its
model-registry startup cost remains separately tracked in W-67; no change.

Receipt: `/var/opencode-tmp/receipt-w30.md`.


<!-- added 2026-12-18: W-56 optional loot overrides and remaining upstream notes -->

<a id="optional-loot-overrides-w56-2026-12-18"></a>
## Optional loot-table overrides and W-56 triage (2026-12-18)

Status: applied OpenLoader filter overrides for the two loudest W-56 data-noise
sources (Design n' Decor 256 Dye-Depot-colored tables; Railways 267
optional-mod track tables); fresh/restart dedicated boots now report 0 errors
for both. Remaining W-56 items are triaged as upstream-report candidates or
advisory notes and split to W-75; no pack change applied for them. Receipt:
`/var/opencode-tmp/receipt-w56.md`.

### What changed and verification

- `overrides/openloader/minea-recipe-fixes/pack.mcmeta`: 87 → 89 filter
  entries (SHA-256 `133f6ae56645e302ecde69ba86a59e6e6795d1de80e438391d407fae83178bb2`),
  mirrored to the private witness and `overrides.sha256`. Added exact regex
  filters (validated against the pinned JAR loot-table lists: matches exactly
  256/846 dndecor and 267/1438 railways tables, zero valid tables matched):
  - dndecor: `^loot_table/blocks/(?:(?:solid_)?(?:amber|aqua|beige|coral|forest|ginger|indigo|maroon|mint|navy|olive|rose|slate|tan|teal|verdant)_.*)\\.json$`
    — these reference `dndecor` Dye-Depot-colored items that are not
    registered without Dye Depot.
  - railways: `^loot_table/blocks/track_(?:byg|tfc|natures_spirit|biomesoplenty|twilightforest|blue_skies|create_dd|hexcasting)_.*\\.json$`
    — 267 optional-mod track tables (84 byg, 60 tfc, 36 natures_spirit, 30
    biomesoplenty, 24 twilightforest, 18 blue_skies, 12 create_dd, 3
    hexcasting) whose tracks are not registered when those optional mods are
    absent.
- No replacement files were needed because the corresponding blocks/items are
  absent in the current pack; if Dye Depot or any listed optional wood mod is
  added, remove/adjust the corresponding filter entries and revisit the
  loot-table compatibility.
- Rebuilt artifact set `/var/opencode-tmp/w56-20261218/`:
  - `pair/client.mrpack` 48,684,222 bytes SHA-256
    `e4b959fe63f5c2bbe1bc4f6f8d11352e9fca8ebfe0030927342fc8dd936bf4b1`
  - `pair/server.mrpack` 48,661,793 bytes SHA-256
    `8f4bcae314f1c18af061a2e7917f7084e6e668017d7b793ec6184ce979eb4f8a`
  - `server.zip` 1,734,678,541 bytes (598 mods, 1032 entries) SHA-256
    `c8dde94a66257d2883e8325f33aaddc3d72e448d773980f0eb7c52a330c161f3`
- Fresh extracted test copy: launch `2026-12-18T06:27:31Z` -> `Done (47.749s)`
  at `06:30:18Z`; restart: `06:30:40Z` -> `Done (31.772s)` at `06:33:12Z`;
  both clean stop exit 0, `stopping=yes`, `chunks_saved=yes`, 25 DFC compiles
  each, no `cache/c2me-dfc`.
- Loot parse errors per fresh log: before filter **1054**
  (`dndecor` 512, `railways` 534, plus 4 other tables ×2 reloads); after
  filter **8** (`dndecor` 0, `railways` 0; restart also 8), consisting only
  of the four unrelated tables below.

### Remaining W-56 triage (split to W-75)

- **NotEnoughTrials 339 guarded provider refs:** 0 runtime ERROR/WARN lines in
  both current fresh/restart logs; validation-only guarded references skipped
  at runtime. No pack action.
- **Every Compat 8 missing Dawn of Time recipe templates:** 8 ERROR lines per
  boot (`oak_beam`, `oak_lattice`, `oak_pergola`, `oak_planks_edge`,
  `oak_planks_plate`, `oak_support_beam`, `oak_support_slab`, `oak_wall`;
  `NoSuchElementException: No value present`). The pinned Dawn of Time 1.6.8
  JAR contains none of those recipe files; upstream report candidate, no safe
  local override.
- **Spelunkery 111 `spelunkery:overrides/*` failures:** 111 WARN lines per
  boot (`Failure adding generated resources ... NoSuchElementException`). The
  pinned Spelunkery 0.4.5 JAR contains zero entries matching `overrides`, so
  this is a real resource/code gap in the mod (Moonlight dynamic provider);
  upstream report candidate.
- **GeckoLib malformed animations:** client-side assets; static scan of Born
  in Chaos 1.7.6 animations found `"-"` vector values in `babyskeleton`,
  `babyskeletondeamon`, `boneimp` and `scarletpersecutor`; Theurgy/Mowzie's
  simple scan found no `"-"`. Prior client-trial evidence recorded 8 total; no
  dedicated-server log impact and no local override without editing assets;
  upstream report candidate.
- **CBC Going Ballistic optional/stale mappings:** 395 log lines per boot
  (188 item mapping missing item, 178 mapping missing entity, 10 propellant
  missing item, 4+4 parse errors, plus loaded-count lines; no config toggle in
  `cbc_going_ballistic-common.toml`). Advisory/upstream report candidate.
- **Railways two uppercase dead assets:** exact pinned-JAR paths
  `assets/railways/models/block/bogey/wide/scotch_yoke/Broad_Gauge_L_0-2-0.bbmodel`
  and `assets/byg/textures/block/track/TODO.txt`; no runtime error; upstream
  cleanup candidate.
- **Four stray broken loot tables remaining (`8` error lines per boot, 2 per
  table across reloads):** `createtreadmill:blocks/treadmill` (unknown
  `createtreadmill:treadmill_item`), `arcon:blocks/rangefinder` (unknown
  `arcon:rangefinder`), `create_continuum:blocks/pale_oak_window_pane`
  (unknown `create_continuum:deleted_mod_element`) and
  `beyonddimensions:blocks/mana_pool_pathway` (unknown item). Tracked for
  upstream/optional override follow-up in W-75.


<!-- added 2026-12-18: W-75 stray mod-data overrides and remaining upstream notes -->

<a id="w75-stray-mod-data-fixes-2026-12-18"></a>
## Stray mod-data overrides and remaining W-75 notes (2026-12-18)

Status: resolved the four stray broken loot tables and two malformed Create:
Continuum recipe JSONs left after W-56; fresh/restart dedicated boots now have
**0** loot parse errors and **0** Create: Continuum recipe parse errors.
Remaining W-75 items are upstream/advisory candidates (Every Compat,
Spelunkery, GeckoLib animations, CBC Going Ballistic, Railways dead assets);
NotEnoughTrials remains runtime-safe. Receipt:
`/var/opencode-tmp/receipt-w75.md`.

### What changed

- Extended `overrides/openloader/minea-recipe-fixes/pack.mcmeta` (89 → 95
  filters; SHA-256
  `13c8d585f6b32c59fe5fa7d871cfdcc64da99ed784daffb4a3d3753a9e491965`),
  synced to the private witness and `overrides.sha256`:
  - `arcon`: filter `^loot_table/blocks/rangefinder\.json$` with no
    replacement. Pinned Arcon 1.0.0 static init sets `RANGEFINDER`,
    `RANGEFINDER_ITEM`, `RANGEFINDER_BE` to `null` and registers neither
    block nor item; no rangefinder item exists in the current pack.
  - `beyonddimensions`: filter `^loot_table/blocks/mana_pool_pathway\.json$`
    with no replacement. The Botania integration module
    (`BotaniaModuleBlocks`) registers `mana_pool_pathway` only when the
    `botania` module is loaded; Botania is absent. Revisit if Botania is ever
    added.
  - `create_continuum`: filter `^loot_table/blocks/pale_oak_window_pane\.json$`
    with no replacement. The pinned 55-entry JAR registers no blocks/items
    (only a networking `@Mod` and an unregistered `PaleOakWindowPaneBlock`
    class); a corrected recipe replacement also fixes its two bad data files.
  - `createtreadmill`: filter `^loot_table/blocks/treadmill\.json$` and
    replace it with `data/createtreadmill/loot_table/blocks/treadmill.json`
    (SHA-256 `60bea2095d79f5b6ec56b1b7de954c70a0a3c4482e6dfdd04733a836faf722b8`),
    changing the unknown `createtreadmill:treadmill_item` to the registered
    `CreateRegistrate.item("treadmill")` id `createtreadmill:treadmill`.
  - `create_continuum`: filter and replace two malformed recipe JSONs with
    missing commas fixed, preserving all entries:
    `data/create_continuum/recipe/creaking_heart_crushing_recipe.json`
    (SHA-256 `87c203fbecb6accac2792864a899b24d9afd709d189726191e96d306e02c63d5`)
    and `ghast_tear_splashing_recipe.json` (SHA-256
    `dfceb153856ee97d017d84d6058a2da4cfcd34eb4f22f590a0e1776133b4eec6`).
- Rebuilt artifact set `/var/opencode-tmp/w75-20261218/`:
  - `pair/client.mrpack` 48,687,007 bytes SHA-256
    `91d736b91095823badf946088f5c22bb0f1100959552b76cb94d58e7f2ef4a43`
  - `pair/server.mrpack` 48,664,578 bytes SHA-256
    `2eba20b958bc1220e219e1fdba5328ec374c165f548c8a3019569f933f9d84c8`
  - `server.zip` 1,734,681,266 bytes (598 mods, 1035 entries) SHA-256
    `2975aafe3d5f5213ebe1c9f2e501d8e6d09136a747157662b3f34a906501b9fe`

### Verification

- Fresh extracted test copy: launch `2026-12-18T06:44:01Z` -> `Done
  (71.051s)` at `06:47:09Z`; restart: `06:47:38Z` -> `Done (31.816s)` at
  `06:50:11Z`; both clean stop exit 0 (`stopping=yes`, `chunks_saved=yes`),
  25 DFC compiles each, no `cache/c2me-dfc`.
- Fresh and restart logs: `loot_errors=0` (was 8 before this change; pre-W-56
  was 1054) and `create_continuum_recipe_errors=0` (was 8); no new errors from
  the replacement recipes.
- Remaining W-75 counts on the fresh boot: NotEnoughTrials ERROR/WARN lines 0;
  Every Compat template errors 8; Spelunkery override failures 111; CBC Going
  Ballistic lines 395. These remain open upstream/advisory items; no further
  pack change applied.


<!-- added 2026-12-18: W-75 Spelunkery override-source restoration -->

<a id="w75-spelunkery-overrides-2026-12-18"></a>
## Spelunkery override-source restoration (W-75, 2026-12-18)

Status: resolved Spelunkery 0.4.5's 111 `spelunkery:overrides/*` warnings by
restoring the missing override-source files from the mod's own pinned JAR data
resources into `minea-recipe-fixes`; fresh/restart dedicated boots now log
**0** Spelunkery override failures and Moonlight reports successful
`spelunkery:generated_pack` generation. Upstream issues
[#419](https://github.com/Silversmith-Mods/Spelunkery/issues/419) (open;
still reproduced on 0.4.5) and
[#423](https://github.com/Silversmith-Mods/Spelunkery/issues/423) (open,
Create recipe compatibility) remain upstream; this local data restoration
avoids both on the pinned jar. Receipt: `/var/opencode-tmp/receipt-w75b.md`.

### Root cause and local fix

- Pinned `spelunkery-1.21.1-0.4.5-neoforge.jar` has zero entries matching
  `data/spelunkery/overrides/`, while `ModLootOverrides` in the same JAR reads
  `spelunkery:overrides/...` sources and copies them to target namespaces via
  Moonlight (`ResourceSink.addJson`). Every lookup therefore threw
  `NoSuchElementException: No value present`, producing 111 WARN lines per
  boot in the current pack (127 in the fuller upstream report with more
  optional mods installed). The JAR's own direct data resources (43 loot
  tables, 42 Create recipes, 26 worldgen feature files) contain the intended
  JSON payloads.
- Added 111 byte-identical copies under
  `overrides/openloader/minea-recipe-fixes/data/spelunkery/overrides/` at the
  exact source paths `ModLootOverrides` requests, mapped from the pinned JAR:
  - `overrides/recipe/{crushing,splashing}/*.json` copied from
    `data/create/recipes/{crushing,splashing}/*.json` in the 0.4.5 JAR
    (plural `recipes`); Moonlight's `ResType.RECIPES` emits `recipe/%s.json`
    (singular), so the dynamic pack supplies Create recipes at the correct
    1.21.1 path.
  - `overrides/loot_table/*.json` and `overrides/loot_table/create/*.json`
    copied from the matching `data/<namespace>/loot_table/blocks/*.json`.
  - `overrides/worldgen/{configured_feature,placed_feature}/*.json` (and
    `configured_feature/create/zinc_ore.json`) copied from the matching
    `data/<namespace>/worldgen/...` resources.
  - No JSON content was edited; total copied payload 151,043 bytes
    (43 loot, 42 recipe, 26 worldgen files). The private witness mirror and
    `pakku/full-source/overrides.sha256` (332 → 446 entries) were synced.
- Updated `licenses/OVERRIDE-NOTICES.md` (now 21,671 bytes, SHA-256
  `5dec44b468c978421463036cebd01c09718c89dc5c39127a8acfbc0e90694574`) and its
  private `mineaeronatics-licenses` mirror: current tracked override count
  310 → 424 (342 in `minea-recipe-fixes`), and added a Spelunkery notice
  (JAR metadata `LGPLv3`, Modrinth `LGPL-3.0-only`, upstream LICENSE at
  `3e7ad9f` links to preserved [LGPL-3.0.txt](../../licenses/LGPL-3.0.txt)).
  Private inclusion only; reuse/distribution review remains under W-74 and
  the distribution gate stays blocked.
- Rebuilt artifact set `/var/opencode-tmp/w75b-20261218/`:
  - `pair/client.mrpack` 48,873,765 bytes SHA-256
    `4359bff6fce643e60596f6ab645104dac5c2ff8d8fa6105b7a8c77d45feb09a6`
  - `pair/server.mrpack` 48,851,336 bytes SHA-256
    `0828602034cdace20c2b08285ffc74c9c264ec566e2ef0bf74623a8eda3080b2`
  - `server.zip` 1,734,865,804 bytes (598 server mods, 1,146 entries,
    including all 111 `data/spelunkery/overrides/*.json` files) SHA-256
    `aa5a8706f706882c383ef1339a66419846c10f09406504f86631b46a30789e03`

### Verification

- Fresh extracted test copy: launch `2026-12-18T07:06:04Z` -> `Done
  (73.753s)` at `07:09:11Z`; restart: `07:09:28Z` -> `Done (30.967s)` at
  `07:11:56Z`; both clean stop exit 0 (`stopping=yes`, `chunks_saved=yes`),
  Tailcraft ready, 25 DFC compiles each, no `cache/c2me-dfc`.
- Fresh log metrics before → after this change: Spelunkery override failures
  **111 → 0**, Spelunkery ERROR/WARN lines **111 → 0**; loot parse errors 0;
  Create: Continuum recipe errors 0. Restart also has 0 Spelunkery failures
  and 0 Spelunkery ERROR/WARN lines.
- Both fresh and restart logs contain `Regenerating Dynamic SERVER_DATA
  Resources Provider [spelunkery:generated_pack]` followed by `Generated
  runtime SERVER_DATA for pack spelunkery:generated_pack` (8.553 ms fresh,
  8.926 ms restart), confirming the 111 restored sources were processed without
  warnings.
- Remaining W-75 counts on fresh boot: NotEnoughTrials ERROR/WARN 0; Every
  Compat Dawn of Time recipe-template errors 8; CBC Going Ballistic lines 395;
  GeckoLib client-animation and Railways uppercase dead-asset notes unchanged
  (advisory/upstream candidates).


<!-- added 2026-12-18: W-75 Dawn of Time / EveryCompat recipe templates -->

<a id="w75-dawn-of-time-recipes-2026-12-18"></a>
## Dawn of Time recipe templates for EveryCompat (W-75, 2026-12-18)

Status: resolved the 8 Every Compat `[recipe template]` errors by adding the
8 missing `dawnoftimebuilder:recipe/oak_*.json` base templates that the
Dawn of Time 1.6.8 module reads; fresh/restart boots now log 0 Every Compat
recipe-template errors and no server dynamic-resource failure summary. Upstream
[EveryCompat #1288](https://github.com/MehVahdJukaar/WoodGood/issues/1288)
documents the same missing-oak-recipe cause (Dawn of Time registers plain oak
blocks but ships no oak recipes; Every Compat's collaborator recommends a
datapack recipe for `oak_beam`). Receipt:
`/var/opencode-tmp/receipt-w75c.md`.

### What changed

- Added 8 locally authored shaped-crafting recipes under
  `overrides/openloader/minea-recipe-fixes/data/dawnoftimebuilder/recipe/`,
  shaped after the pinned Dawn of Time 1.6.8 JAR's `waxed_oak_*` recipes with
  vanilla oak ingredients:
  - `oak_planks_plate.json` (3 vertical `minecraft:oak_planks` -> 6)
  - `oak_planks_edge.json` (2 `minecraft:oak_slab` -> 6)
  - `oak_pergola.json`, `oak_lattice.json` (`minecraft:oak_planks` -> 6)
  - `oak_beam.json` (`minecraft:stripped_oak_log` + `minecraft:stone_bricks` -> 4)
  - `oak_wall.json` (`minecraft:oak_planks` + `minecraft:stripped_oak_log` -> 9)
  - `oak_support_beam.json` (`dawnoftimebuilder:oak_support_slab` + `minecraft:stripped_oak_log` -> 8)
  - `oak_support_slab.json` (`minecraft:oak_slab` -> 6)
  All 8 result ids are `dawnoftimebuilder:oak_*`; JSON parse validation and
  per-file SHA-256 are in the receipt.
- Synced the 8 files to the private witness and `overrides.sha256`
  (446 → 455 entries after the new license file), and updated
  `licenses/OVERRIDE-NOTICES.md` (now 22,917 bytes, SHA-256
  `a8faca4aa1e7ee56da4e73c5ed0bfea9205918ac08545012136437e7bb7fef46`) plus its
  private mirror: current tracked override tree 424 → 432 files (342 → 350 in
  `minea-recipe-fixes`), with a Dawn of Time notice. Pinned JAR metadata
  declares MIT; upstream [LICENSE.md at 9ce5ac0](https://github.com/Dawn-of-Time-Project/dawnoftime/blob/9ce5ac0920cf9b4eac7d7e683171c9e621f007a1/LICENSE.md)
  states MIT (`Copyright (c) 2023 Pierre C`), preserved as
  [Dawn-of-Time-MIT.txt](../../licenses/Dawn-of-Time-MIT.txt)
  (1,065 bytes, SHA-256
  `92d4bdc5004d8587dcab3ccc4986b41b87331ee13832f07c2e0801297d117f60`).
  Private inclusion only; rights review remains under W-74 and distribution
  gate stays blocked.
- Rebuilt artifact set `/var/opencode-tmp/w75c-20261218/`:
  - `pair/client.mrpack` 48,880,526 bytes SHA-256
    `2739122a0539d0ee5894da879b33bbf7a48cbcc3627ade65617475aa83f7af8b`
  - `pair/server.mrpack` 48,858,097 bytes SHA-256
    `50ea955993bcfa143bfb0a7a1cf2b0ded7a078d170920f6c52e4948a1ed37c4e`
  - `server.zip` 1,734,872,385 bytes (598 server mods, 1,155 entries,
    including all 8 template recipes) SHA-256
    `b6904d282c9718c8aed1c887a7c18f00e1f29583512e1b60eb169b239833fdf2`

### Verification

- Fresh extracted test copy: launch `2026-12-18T07:24:57Z` -> `Done
  (51.432s)` at `07:27:51Z`; restart: `07:28:07Z` -> `Done (30.747s)` at
  `07:30:36Z`; both clean stop exit 0 (`stopping=yes`, `chunks_saved=yes`),
  Tailcraft ready, 25 DFC compiles each, no `cache/c2me-dfc`.
- Fresh log metrics before → after this change: Every Compat recipe-template
  errors **8 → 0**, Every Compat dynamic-resource failure summary lines
  **1 → 0**; Spelunkery override failures 0; loot parse errors 0; Create:
  Continuum recipe errors 0. Restart also has 0 Every Compat errors/failures.
- Both boots contain `Generated runtime SERVER_DATA for pack
  everycomp:dynamic_resources` (286.7 ms fresh, 366.8 ms restart).
- Remaining W-75 items: GeckoLib malformed client animations (Born in
  Chaos/Theurgy/Mowzie's), CBC Going Ballistic 395 log lines/boot, Railways
  two uppercase dead assets; NotEnoughTrials 0 errors.


<!-- added 2026-12-18: owner decisions from interrogation -->
<a id="owner-decisions-2026-12-18"></a>
## Owner decisions from interrogation (2026-12-18)

Scope: owner decisions collected through the interrogation question set. These
are decision records; pack/config/removal execution is tracked in the linked
work-order items. No external upstream reports were authorized.

- **W-05 RandomOptimization:** keep both gameplay defaults
  (`predictable_item_drops=true`, `fix_boat_fall_damage=true`); include the
  `optimize_pack_lookup=false` A/B in the next workstation smoke.
- **W-12 Pantographs & Wires:** remove `1.21.1-beta-0.2.3-C6` from the pack.
- **W-18 Fast Async Backups:** remove WorldBackup 3.0.0 for now and rely on
  off-instance backups until a gated/scheduled replacement is chosen.
- **W-32 SRTG:** keep the SRTG preset and monitor upstream issue #62.
- **W-33 LDLib2:** plan removal of LDLib2 together with Photon, Synaxis and
  Sable Photomancy; verify dependency closure.
- **W-36 Chunkgen:** confirm current stance — keep C2ME, keep GA2 out, do not
  adopt SuperChunk.
- **W-37 Complementary shader ZIP:** target CurseForge/Modrinth reference-only
  hosting with visible credit and shader disabled by default; do not upload the
  ZIP or offer off-platform sharing without clarification.
- **W-38 TMRV Updated 0.9.4:** keep pinned private while resolving exact source
  mapping and component rights before publication.
- **W-41 release channel:** target **Modrinth first** once the gate is
  unblocked.
- **W-74 rights:** copied ARR/custom/unspecified overrides stay private-only
  until permissions; change `mineaero-core` metadata to LGPL-3.0 to match the
  repository root; publish via platform modpack references only (not a bundled
  public server ZIP); remove both GLA and Slipstream client-only references.
- **W-45 ledger:** review all failed/hold/update rows now.
- **W-46 power/progression:** run optional probes now (report findings without
  changing knobs).
- **W-47 Tailcraft UDP:** add UDP support to the helper/upstream path for Sable
  traffic; TCP-only tunnel not accepted.
- **W-48 client CVE:** add `-XX:-UseBASE64Intrinsics` to client launch/setup and
  verify with `-XX:+PrintFlagsFinal -version`.
- **W-71 client noise:** ship Epic Fight `ingame.enable_cosmetics=false`; keep
  RightClickHarvest default server warning.
- **W-72 Cosmonautics border prompt:** investigate pre-limit/suppress in the
  pack rather than only testing the prompt.
- **W-69 small source decisions:** verify ModernFix current
  `faster_item_rendering` setting in visual smoke; disable KubeJS local web
  server; investigate Sodium config rewrite; leave stale
  bettergrass/betterbiomeblend mixin warnings noted only.
- **Upstream reports:** none authorized now; upstream items remain watch-only.
- **W-75 remaining advisory items:** leave GeckoLib/CBC/Railways items
  advisory only; no further local changes unless an upstream fix changes them.


<!-- added 2026-12-18: owner-approved removals batch -->
<a id="w76-owner-removals-2026-12-18"></a>
## Owner-approved removals: Pantographs, Fast Async Backups, GLA, Slipstream (2026-12-18)

Status: applied the owner decisions for W-12, W-18 and the GLA/Slipstream
portion of W-74. Four projects removed from the Pakku manifest/lock with zero
reverse required dependencies; registry and rebuilt artifacts updated. Receipt:
`/var/opencode-tmp/receipt-w76.md`.

### Changes

- Removed from `pakku/full-source/pakku.json` and
  `pakku/full-source/pakku-lock.json` (579 → 575 projects; targets absent):
  - `create-pantographs-and-wires` (W-12; overlaps Train Parts 0.7.0 catenary)
  - `fastasyncbackups` (W-18; WorldBackup 3.0.0 ungated commands/no scheduler)
  - `gla` and `slipstream` (client-only external references; W-74 decision to
    remove both for rights simplicity)
- Reverse-required-dependency scan found no project requiring any of the four
  removed project ids.
- Updated `research/candidate-trials/build_mod_registry.py`: added removed
  entries for `pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar` and
  `worldbackup-3.0.0.jar`, added `REMOVED_EXTRA` rows for GLA/Slipstream, added
  `fastasyncbackups` to `REMOVED_SLUG`, and removed GLA/Slipstream from
  `DIRECT_FILES`; regenerated CSVs (registry 792 rows; pack rows 645 → 641;
  `removed` rows 64 → 68; no missing/extra pack files).
- Rebuilt artifact set `/var/opencode-tmp/w76-20261218/`:
  - `pair/client.mrpack` 48,878,771 bytes SHA-256
    `fe281b57c61ad3125eacffc373c12e9ed6414126380a3b36f301e2623009ec8f`
  - `pair/server.mrpack` 48,857,195 bytes SHA-256
    `78f66c97f9e6a5395449a3a7cb6dff3c9753639b0d3d68c0298a8baa7043ef27`
  - `server.zip` 1,732,825,066 bytes (596 server mods, 1,153 entries) SHA-256
    `d4997118c73eee5e784c94157e8b82ae49bab3099160ad03e06be7afce179c0d`

### Verification

- Fresh/restart extracted test copy: launch `2026-12-18T08:24:28Z` -> Done
  `08:27:17Z` (`Done (53.734s)`); restart `08:27:34Z` -> Done `08:30:03Z`
  (`Done (30.962s)`); both clean stop exit 0 (`stopping=yes`,
  `chunks_saved=yes`), Tailcraft ready, 25 DFC compiles each, no
  `cache/c2me-dfc`.
- Target JAR/log references: 0 in fresh/restart logs; no target paths in
  client/server mrpack indexes; no target JARs in server ZIP (596 mods).
- Regression metrics unchanged: Every Compat recipe-template errors 0,
  Spelunkery override failures 0, loot errors 0, Continuum recipe errors 0.
- Private override inputs and `overrides.sha256` were unchanged by this
  mod-removal batch.


<!-- added 2026-12-18: KubeJS web server disabled via override -->
<a id="kubejs-web-server-override-2026-12-18"></a>
## KubeJS local web server disabled (W-69, 2026-12-18)

Status: applied the owner decision to disable the KubeJS local editor web
server via a tracked shared override; all pair/ZIP archives carry
`kubejs/config/web_server.json` with `enabled: false`, and both fresh/restart
dedicated boots preserve the disabled file. Client-side verification of the
web-server startup check remains for the next client smoke. Receipt:
`/var/opencode-tmp/receipt-w77.md`.

### What changed and verification

- Added `overrides/kubejs/config/web_server.json` (SHA-256
  `bafa949b91f6db0d3cf3c4ed986f61bbc9d682bfb949926971396c07b47a8cd2`):
  KubeJS `WebServerProperties` schema keys (`enabled`, `port`,
  `public_address`, `auth`) with `enabled` set to `false`; pinned KubeJS
  2101.7.2-build.381 JAR metadata declares GNU LGPLv3. Synced the exact file to
  the private witness `.pakku/overrides/kubejs/config/web_server.json`.
- Updated `pakku/full-source/overrides.sha256` (455 → 456 entries) and
  `licenses/OVERRIDE-NOTICES.md` (22,917 bytes, SHA-256
  `64aa243896f3c87a763d0bca40330a53581108b140921cda2960bf3936d2ba14`;
  tracked override count 432 → 433), synced to the private
  `mineaeronatics-licenses` mirror.
- Rebuilt artifact set `/var/opencode-tmp/w77-20261218/`:
  - `pair/client.mrpack` 48,879,464 bytes SHA-256
    `8d5629cc10629f2efe72ce879f6efe71b75f4af8e38b26472475c840f66e76e5`
  - `pair/server.mrpack` 48,857,888 bytes SHA-256
    `46463834f31aef7aa46469b438395b2d345b526053b799f0839db041988313b4`
  - `server.zip` 1,732,825,739 bytes (596 server mods, 1,154 entries) SHA-256
    `a41ce3597104be381f3c9d804ae938e84ba0d10e0ea06195be958b44ba364fc9`

### Verification

- Fresh/restart extracted test copy: launch `2026-12-18T08:43:21Z` -> Done
  `08:46:04Z` (`Done (47.807s)`); restart `08:46:21Z` -> Done `08:48:51Z`
  (`Done (32.767s)`); both clean stop exit 0, Tailcraft ready, 25 DFC compiles
  each, no `cache/c2me-dfc`.
- The override file is present and identical in both mrpack archives and the
  server ZIP; `srv/kubejs/config/web_server.json` remains byte-identical after
  fresh/restart boots (`post_boot_unchanged=yes`).
- Fresh/restart logs: `Started the local web server` lines 0, KubeJS Server
  script errors 0, Every Compat recipe errors 0, Spelunkery failures 0, loot
  errors 0; dedicated `serverBeforeStart` only starts the KubeJS web server when
  `enabled` and a non-empty `public_address` are set, so client-side startup
  remains the definitive smoke check.


<!-- added 2026-12-18: Epic Fight client config for W-71 -->
<a id="epic-fight-client-config-2026-12-18"></a>
## Epic Fight client config: disable offline cosmetics request (W-71, 2026-12-18)

Status: applied the owner decision to ship Epic Fight's client config with
`ingame.enable_cosmetics = false`, using the exact generated 95-line schema
from the pinned Epic Fight 21.17.3.1 client (the only diff from the generated
default file is that one boolean). Rebuilt pair/ZIP and fresh/restart dedicated
boots passed; the actual skipped `https://epic-fight.com` request still needs
the next client smoke (W-07/W-71). Receipt:
`/var/opencode-tmp/receipt-w78b.md`.

### What changed and verification

- Added `side-overrides/client/config/epicfight-client.toml` (SHA-256
  `3083e89d8dced302adf86181fb457a034cf1e96018515c82a049cb3f578a2afc`,
  95 lines) copied from the generated pinned
  `epic-fight-21.17.3.1-mc1.21.1-neoforge.jar` client config with
  `enable_cosmetics = true` → `false`; the generated client file was identical
  in two earlier isolated client runs (`perf-bench-20261216/baseline-client`
  and `client-test-029`) and keys match the pinned `ClientConfig` bytecode
  (`ingame.enable_cosmetics`). Synced to the private witness
  `.pakku/client-overrides/config/epicfight-client.toml`.
- Updated `pakku/full-source/overrides.sha256` (456 → 457 entries) and
  `licenses/OVERRIDE-NOTICES.md` (23,914 bytes, SHA-256
  `1e371d3dbca025cad427ff3c97d2e69be665fcb3d5eb797577d4f4b1a0fd7b97`;
  tracked override tree still 433 files plus 3 shipped client-side references),
  synced to the private `mineaeronatics-licenses` mirror. JAR metadata:
  `Code: GPL-3.0; Assets: All Rights Reserved`; W-74 rights review remains open.
- Rebuilt artifact set `/var/opencode-tmp/w78b-20261218/`:
  - `pair/client.mrpack` 48,882,892 bytes SHA-256
    `0367ec16fe38a3e12917a2480376196ec2bd1ac208c8a6951ef17d3ac3d3c605`
  - `pair/server.mrpack` 48,858,424 bytes SHA-256
    `037fdf06088562a26a8cf24ffdeb4fb57c9eac7cf8ccea6adad863e3ce5dda23`
  - `server.zip` 1,732,826,275 bytes (596 server mods, 1,154 entries) SHA-256
    `70eadcbb7cd6b0c3a7d456a7382dd96ed720b97beffa3ad2fe4f4a120dc48db4`
- Fresh/restart extracted test copy: launch `2026-12-18T09:37:19Z` -> Done
  `09:40:05Z` (`Done (44.564s)`); restart `09:40:23Z` -> Done `09:42:51Z`
  (`Done (31.153s)`); both clean stop exit 0, Tailcraft ready, 25 DFC compiles
  each, no `cache/c2me-dfc`.
- Archived client MRPACK includes
  `overrides/config/epicfight-client.toml` with the `enable_cosmetics = false`
  line; server logs have `Started the local web server` 0, Every Compat recipe
  errors 0, Spelunkery failures 0, loot errors 0 (KubeJS disabled config also
  remains in the same snapshot). Client construction/visual smoke still pending
  because this config is client-only.


<!-- added 2026-12-18: Cosmonautics world-border prompt suppressed -->
<a id="cosmonautics-border-prompt-2026-12-18"></a>
## Cosmonautics world-border prompt suppressed (W-72, 2026-12-18)

Status: applied the owner decision to suppress the one-time Cosmonautics
first-join world-border prompt via the pinned client config flag
`hasShownWorldBorderWarning = true`; all other generated defaults unchanged.
No server-side world-border change is made. Rebuilt pair/ZIP and fresh/restart
dedicated boots passed; client smoke still needs to confirm the prompt is absent.
Receipt: `/var/opencode-tmp/receipt-w79b.md`.

### What changed and verification

- Added `side-overrides/client/config/rocketnautics-client.toml` (SHA-256
  `f91e4c3bd5bddd202be7fdd86218b94df8748106105956ecdfeed956557a4262`,
  39 lines) copied from the generated pinned
  `cosmonautics-26.12.310.jar` (`RocketConfig$Client`) config, identical in two
  earlier isolated client runs, with only
  `hasShownWorldBorderWarning = false` → `true` (suppresses
  `RocketNauticsClientEvents.showWorldBorderWarning` on first join). Synced to
  the private witness `.pakku/client-overrides/config/rocketnautics-client.toml`.
- Updated `pakku/full-source/overrides.sha256` (457 → 458 entries) and
  `licenses/OVERRIDE-NOTICES.md` (24,449 bytes, SHA-256
  `2ad1b4da2bdddef2420611fdde576d81deb68c3aec0c8754849b8a2f45d01ada`;
  tracked override tree 433 files plus 4 shipped client-side references),
  synced to the private `mineaeronatics-licenses` mirror. Pinned JAR metadata
  declares `GNU GPL v3` and embeds `META-INF/LICENSE.txt`/`META-INF/NOTICE.txt`;
  W-74 rights review remains open.
- Rebuilt artifact set `/var/opencode-tmp/w79b-20261218/`:
  - `pair/client.mrpack` 48,885,232 bytes SHA-256
    `a7a0344f2ff5d9ec97e14968c0bd1698faa8ea4bb9ab695ea68ebd3f86145fb5`
  - `pair/server.mrpack` 48,858,959 bytes SHA-256
    `5e634fcc04587eca8fadf993738026bbc8f168f47c9cf49531af105085839537`
  - `server.zip` 1,732,826,810 bytes (596 server mods, 1,154 entries) SHA-256
    `87e03b5509fb52d73499726cd17d9706503f0a66eb1d977ed101d4ee86804f69`
- Fresh/restart extracted test copy: launch `2026-12-18T10:35:20Z` -> Done
  `10:38:02Z` (`Done (47.227s)`); restart `10:38:19Z` -> Done `10:40:51Z`
  (`Done (30.660s)`); both clean stop exit 0, Tailcraft ready, 25 DFC compiles
  each, no `cache/c2me-dfc`.
- Client MRPACK contains `overrides/config/rocketnautics-client.toml` with
  `hasShownWorldBorderWarning = true` alongside the W-71 Epic Fight override;
  server logs have local web-server starts 0, Every Compat errors 0, Spelunkery
  failures 0, loot errors 0. Client prompt-absence smoke remains W-07/W-72.


<!-- added 2026-12-18: W-45 candidate-ledger review -->
<a id="w45-candidate-ledger-review-2026-12-18"></a>
## Candidate-ledger failed/hold/update review (W-45, 2026-12-18)

Status: reviewed all 65 unique rows relevant to W-45 (31 HOLD, 3 trial-failed
including one HOLD/trial-failed row, and 32 update-validation rows; duplicate
rows counted once). Latest 1.21.1 NeoForge releases were queried from Modrinth
and CurseForge metadata, and current pack pins were read from
`pakku/full-source/pakku-lock.json`. Evidence cache:
`/var/opencode-tmp/w45-20261218/rows.json` and `modrinth.json`; downloaded hold
JARs in `/var/opencode-tmp/w45-20261218/jars/`. No pack pins changed; findings
are dispositions only unless an open item below says otherwise.

### Update-validation rows (32): all current as of 2026-12-18

The 2026-12-09 "newer release" notes for inherited pins are now superseded:
the current lock already carries the latest 1.21.1 NeoForge/Modrinth release
for every row below (including the duplicate rows). No update action needed.

| Rows | Slugs / current pin result |
| --- | --- |

- 5 chunksmith (`chunksmith-5.1.1+1.21.1-neoforge.jar`; latest 5.1.1+1.21.1-neoforge)
- 70 create-cyber-goggles (`create_cyber_goggles-neoforge-1.21.1-8.11.1.jar`; latest neoforge-1.21.1-8.11.1)
- 72 euphoria-patches (`EuphoriaPatcher-1.11.7-r5.10.1-neoforge.jar`; latest 1.11.7-r5.10.1-neoforge)
- 82 create-walking-steel (`create_walking_steel-2.0.1.jar`; latest 2.0.1)
- 98 create-connected (`create_connected-1.3.4-mc1.21.1.jar`; latest 1.3.4-mc1.21.1)
- 126 sophisticated-storage (`sophisticatedstorage-1.21.1-1.6.28.2278.jar`; latest 1.21.1-1.6.28.2278)
- 129 titanium (`titanium-1.21-4.0.57.jar`; latest 1.21-4.0.57)
- 152 create-sound-of-steam (`pipeorgans-0.9.2.2+1.21.1.jar`; latest 0.9.2.2-1.21.1)
- 157 resourcify (`Resourcify (1.21.1-neoforge)-1.8.8.jar`; latest 1.8.8)
- 174 create-better-fps (`createbetterfps-1.21.1-1.1.6.jar`; latest 1.1.6)
- 175 flerovium (`flerovium-neoforge-1.21.1-1.2.1-all.jar`; latest 1.2.1)
- 177 colorwheel (`colorwheel-neoforge-1.3.3+mc1.21.1.jar`; latest 1.3.3+mc1.21.1)
- 178 notenoughrecipebook (`nerb-neoforge-0.6.2.1+1.21.1.jar`; latest 0.6.2.1+1.21.1)
- 185 Complementary Shaders (`ComplementaryReimagined_r5.10.1.zip`; latest ?)
- 195 Balm (`balm-neoforge-1.21.1-21.0.68.jar`; latest 21.0.68+neoforge-1.21.1)
- 214 3d-Skin-Layers (`skinlayers3d-neoforge-1.12.0-mc1.21.1.jar`; latest 1.12.0)
- 239 Balm (`balm-neoforge-1.21.1-21.0.68.jar`; latest 21.0.68+neoforge-1.21.1)
- 266 Colorwheel (`colorwheel-neoforge-1.3.3+mc1.21.1.jar`; latest 1.3.3+mc1.21.1)
- 271 Controlling (`Controlling-neoforge-1.21.1-19.0.7.jar`; latest 19.0.7)
- 283 CreateBetterFps (`createbetterfps-1.21.1-1.1.6.jar`; latest 1.1.6)
- 311 EntityCulling (`entityculling-neoforge-1.12.3-mc1.21.1.jar`; latest 1.12.3)
- 336 GeckoLib 4 (`geckolib-neoforge-1.21.1-4.9.6.jar`; latest 4.9.6)
- 341 Guard Villagers (`guardvillagers-2.4.14-1.21.1.jar`; latest 2.4.14)
- 343 Iceberg (`Iceberg-1.21.1-neoforge-1.3.3.jar`; latest 1.3.3)
- 357 Ixeris (`Ixeris-4.7.1+1.21.1-neoforge.jar`; latest 4.7.1+1.21.1-neoforge)
- 383 ModernFix (`modernfix-neoforge-5.28.0+mc1.21.1.jar`; latest 5.28.0+mc1.21.1)
- 384 Moonlight Lib (`moonlight-1.21.1-3.9.6-neoforge.jar`; latest 1.21.1-3.9.6)
- 392 Not Enough Recipe Book (`nerb-neoforge-0.6.2.1+1.21.1.jar`; latest 0.6.2.1+1.21.1)
- 421 Sodium (`sodium-neoforge-0.8.15+mc1.21.1.jar`; latest mc1.21.1-0.8.15-neoforge)
- 423 Sophisticated Backpacks (`sophisticatedbackpacks-1.21.1-3.26.27.2292.jar`; latest 1.21.1-3.26.27.2292)
- 424 Sophisticated Core (`sophisticatedcore-1.21.1-1.5.49.2524.jar`; latest 1.21.1-1.5.49.2524)
- 425 Sophisticated Storage (`sophisticatedstorage-1.21.1-1.6.28.2278.jar`; latest 1.21.1-1.6.28.2278)


### Trial-failed rows (3)

| Row | Disposition |
| --- | --- |
| 1 automodpack | Retained failure logs (`run/candidate-intake/candidate-1-*`) show the dedicated server reached `Done` and AutoModpack fetched the pack; the client left the connecting screen for the first-time-install/review screen and the harness could not accept the review (amp-review risk-box retries). This is not a mod runtime crash. Latest `5.0.0-rc.9` (2026-12-14; rc.8 adds TOML config migration and review/trust UI) exists. Re-trial candidate only if AutoModpack is wanted, with review-screen acceptance; no hard gate. |
| 147 create-central-kitchen | Latest Modrinth 1.21.1 NeoForge file is still `2.6.2b` (2026-10-09). Retained failures show saw output losing beef / no minced output with converted cutting-board recipes; upstream #195 is related but older. No newer file to fix it; remains ADD/trial-failed pending upstream fix. |
| 628 storage-drawers-create-compat | Latest is still `1.0.1+mod`; recipe overrides remain shadowed by Storage Drawers' own recipes. Remains HOLD/trial-failed (and see W-76 lock/ledger discrepancy for Storage Drawers). |

### HOLD rows (31)

| Row | Disposition after review |
| --- | --- |
| 59 create-gunsmithing-aero-compat | **Technical hold lifted — re-trial candidate.** CurseForge `1.0.1` (file 10079282, 2026-12-06) declares `cgs 1.4.9`, `ntgl 3.2.0`, `sable 2.0.6`, `aeronautics 1.3.3`; all match current pack pins. Not adopted automatically. |
| 83 vista-aeronautics-fix | **Hold stands.** Latest remains 1.0.0; pinned Vista 6.1.0 mods.toml still declares `vistafix` incompatible with `(,1.0.1]`. |
| 127 functional-storage-create-aero | **Hold stands.** Latest remains 1.0.0; current pack `functional-storage` is 1.5.7, below required `[1.21.1-1.5.8,1.21.2)`. |
| 186 Sodium Extra | **Hold stands; newer file 0.9.7 (2026-12-08) exists.** Still client-side Sodium Extra packages; dedicated-server crash not re-tested; re-trial candidate only. |
| 189 Cubes Without Borders | **Hold stands; newer file 5.0.1 (2026-12-18) exists.** Dedicated/server class-load behavior not re-tested; re-trial candidate only. |
| 211 Ars Nouveau | **Hold per user direction (no Ars Nouveau); latest 5.14.0 is in current lock despite ledger hold — tracked in W-76.** |
| 212 JEI | **Hold per user direction (EMI/TMRV stack; no JEI).** Latest 19.76.1.484 does not change directive. |
| 236 Axiom | **Hold stands.** Modrinth project still has zero NeoForge 1.21.1 versions. |
| 237 BBE | **Technical hold lifted, but keep excluded.** Vanillin is absent from current lock so the declared incompatibility is moot; latest 1.21.1 file is still 1.3.4 (CF 8888765), and BBE was removed by the 2026-12-16 user directive (keep OBE). Re-add only if owner reverses. |
| 242 Better End | **Hold stands; newer 21.0.44 (2026-12-14) exists.** Prior Tier A client stall unresolved; current pack lacks BCLib/WorldWeaver context; re-trial only after dependency/regression plan. |
| 287 CullLeaves | **Hold stands.** No newer verified 1.21.1 CF file found; dedicated client-class crash unresolved. |
| 303 Effective | **Hold stands.** Modrinth project still has zero NeoForge 1.21.1 versions. |
| 326 Forbidden Arcanus | **Hold per user rejection; latest remains 2.6.1, but it is in current lock despite rejection — tracked in W-76.** |
| 395 Outline N' Stuff - Enchantments | **Hold stands.** Latest remains 3.6.0; client particle dedicated crash unresolved. |
| 404 Presence Footsteps | **Hold stands.** Latest remains beta.1; client toast dedicated crash unresolved. |
| 408 Punchy | **Hold stands; newer 3.2c (2026-12-08) exists.** Metadata/dependencies still client-side; dedicated crash unverified; re-trial candidate only. |
| 450 Vein Mining | **Hold per user direction (no vein mining; progression bypass).** No change. |
| 473 The First City | **Hold stands.** Modrinth project still has zero NeoForge 1.21.1 versions. |
| 535 create-train-perspective | **Hold stands.** Latest remains 1.1.1; client Screen dedicated crash unresolved. |
| 542 cull-particles-multiloader | **Hold stands.** Latest remains 1.0.0; client startup mixin failure unresolved. |
| 551 ender-storage | **Hold per user direction (no Ender Storage); current lock still includes 2.13.0.191 — tracked in W-76.** |
| 552 enderchests | **Hold per user direction (same ender-storage role).** No change. |
| 560 firmalife | **Hold stands.** Latest remains 3.0.16; TFC recursion/StackOverflow unresolved. |
| 608 rsls | **Hold stands.** Latest remains 1.1.18; dedicated LWJGL/FunctionProvider crash unresolved. |
| 612 simple-backups | **Technical hold lifted — re-trial candidate if backup mod wanted.** WorldBackup was removed 2026-12-18 (W-18), eliminating the `/backup` command collision; latest remains 4.0.30. W-18 owner choice remains off-instance backups for now. |
| 615 smart-particles | **Hold stands.** Latest remains 21.8.10; client Screen dedicated crash unresolved. |
| 620 sound-culling | **Hold stands.** Latest remains 2.1.0; client Screen dedicated crash unresolved. |
| 623 spellbooks-of-twilight | **Hold stands.** Latest remains 0.1; still depends on excluded/rejected Twilight Forest. |
| 628 storage-drawers-create-compat | **Hold/trial-failed stands.** Latest remains 1.0.1+mod; recipe overrides shadowed by Storage Drawers; see W-76 for lock/ledger discrepancy. |
| 629 storagedrawers | **Hold per user direction (redundant with Sophisticated Storage); current lock still includes 13.11.4 — tracked in W-76.** |
| 631 superresolution | **Hold stands; newer 0.9.3-alpha.2+opengl (2026-12-13) exists.** Still BOTH/GL packaging; dedicated module error unverified; re-trial candidate only. |

### Follow-up opened

- **W-76** was added to the work order for the ledger/pack mismatch found
  during this review: `ars-nouveau`, `forbidden-arcanus`, `ender-storage` and
  `storagedrawers` are present in the current lock while their candidate rows
  are HOLD/rejected by user direction.
- No other pack changes or pins changed in this review.


<!-- added 2026-12-18: Reggadium client-only external pin -->
<a id="reggadium-client-add-2026-12-18"></a>
## Reggadium 1.3-beta client performance trial added (W-77, 2026-12-18)

Status: owner requested adding Reggadium after the Sodium-swap investigation.
Reggadium is **not** a Sodium replacement: its `net.caffeinemc.mods.sodium.api`
integration is an optional settings-page hook and its JAR contains no chunk
renderer; it runs alongside Sodium/Embeddium. Added as a CLIENT-only external
pin and verified at the archive/dedicated-server level; client co-existence
smoke remains open.

### Investigation summary

- Pinned publisher artifact: `reggadium-neoforge-1.21.1-1.3-beta.jar` from
  CurseForge file `9401116` (`edge.forgecdn.net/files/9401/116/...`),
  1,221,335 bytes, SHA-1 `138b15b5ec9ed84b87a6520d5470c018b1397dfa`,
  SHA-512 `745cf3fc8aa51d93bef82ed4c7fffa6628f8c8b012c8002d601fe2a587fb826daa1435c16c4824b8582830d931ebf6b3c5639ab37bdaa2aab65529353bcbd3b7`,
  SHA-256 `cf9fe8c1d9d72269b35d4693df20166c39bfa37774aafdee150beaae4417fd3c`.
  Exact bytes staged at
  `run/candidate-intake/artifacts/reggadium-neoforge-1.21.1-1.3-beta.jar`.
- Metadata: `modId = reggadium`, `version = 1.3-beta`, `license = LGPL-3.0`,
  optional dependencies `sodium`/`embeddium` (CLIENT, ordering AFTER),
  `create`/`flywheel` optional; CurseForge project ID `1772884`; no Modrinth
  listing found on 2026-12-18; GitHub repo `Reggarfgod/Reggadium` license
  LGPL-3.0. Source inspection found Create renderer optimizations, culling,
  memory-leak patches, kinetic tick throttling, and a HUD; no chunk renderer.
- Overlap notes retained for W-07: `CreateBetterFps` 1.21.1-1.1.6 already
  mixins the same `ShadedBlockSbbBuilder.end` and `SuperBufferFactory.create`
  targets; pack also has `EntityCulling`, `Optimized Block Entities [OBE]`,
  `ImmediatelyFast`, `AsyncParticles`, `ModernFix` and `AllTheLeaks`. All
  Reggadium mixins are listed under the common `mixins` array with
  `required: true` and no client-only `@Mod` declaration, so it must stay
  CLIENT-side/Pakku-filtered off dedicated servers (verified absent below).
  Server-side Create `KineticBlockEntity.tick` cancellation is present in the
  JAR; client smoke should watch Create/Aeronautics behavior.

### Pack changes and artifacts

- Added external pin `mods/reggadium-neoforge-1.21.1-1.3-beta.jar` with
  `side: CLIENT` to `pakku/full-source/export-pins.json` (62 → 63 external
  refs; 575 lock projects unchanged).
- Updated `research/candidate-trials/build_mod_registry.py` (`CAT_OVERRIDE`,
  `EXTERNAL_IDENTITY`, `DIRECT_FILES`) and regenerated CSVs: registry rows
  792 → 793, pack rows 641 → 642, `Performance` pack rows 40 → 41; no missing
  or extra pack files; removed rows unchanged at 68.
- Rebuilt artifact set `/var/opencode-tmp/reggadium-20261218/` (Pakku 1.5.0,
  Java 25; server ZIP builder with Java 21):
  - `pair/client.mrpack` 48,885,670 bytes SHA-256
    `fb6a4b55d30f6c474f8ffc1cb21954c934ef665d18b31e8b649ca96d6f7476f0`
    (638 files; contains Reggadium with `client: required`,
    `server: unsupported`, hash/size verified against staged JAR).
  - `pair/server.mrpack` 48,858,959 bytes SHA-256
    `5e634fcc04587eca8fadf993738026bbc8f168f47c9cf49531af105085839537`
    (592 files; byte-identical to the W-72/W-79b snapshot; no Reggadium).
  - `server.zip` 1,732,826,810 bytes (596 server mods, 1,154 entries) SHA-256
    `87e03b5509fb52d73499726cd17d9706503f0a66eb1d977ed101d4ee86804f69`
    (byte-identical to the W-72/W-79b snapshot; no Reggadium paths).

### Verification

- Fresh extracted `server.zip` under shared heavy-JVM lock (Java 25, `-Xmx8G`,
  test-copy voicechat port 24455): launch `2026-12-18T11:16:40Z` -> Done
  `11:19:12Z` (`Done (46.760s)`), Tailcraft ready, save+stop clean exit 0
  (`stopping=yes`, `chunks_saved=yes`).
- Restart same copy: launch `2026-12-18T11:19:31Z` -> Done `11:22:11Z`
  (`Done (32.318s)`), Tailcraft ready, save+stop clean exit 0.
- Both boots: no Reggadium mod file loaded (`reggadium-neoforge` / mod-file
  scan 0); density-function compilation ran with 0 `cache/c2me-dfc` and 0 DFC
  dump lines; Every Compat/Spelunkery/loot/Continuum/mineaero-mixin error
  checks all 0.
- Fence: `tools/check.py --self-test` and `tools/check.py` passed
  (later run). Receipts:
  `/var/opencode-tmp/receipt-reggadium-build.md` and
  `/var/opencode-tmp/receipt-reggadium-boot.md`; combined claim receipt at
  `/var/opencode-tmp/receipt-reggadium.md`.

### Unresolved

- Client join/smoke not run: co-existence of Reggadium with Sodium,
  CreateBetterFps, culling/memory-leak mods and Iris shaders, plus Create
  kinetic/Aeronautics behavior, remain W-07 client work. No server-side
  behavior or gameplay verdict is claimed.

<!-- added 2026-12-18: Create: Smart Bounds client-only lock project -->
<a id="smart-bounds-client-add-2026-12-18"></a>
## Create: Smart Bounds 1.1.0 added client-side (W-78, 2026-12-18)

Status: owner requested adding Create: Smart Bounds client-side to the pack.
Added as a CLIENT-only Modrinth lock project and verified at the archive and
dedicated-server level; client rendering smoke remains open.

### Pin and compatibility

- Pinned publisher artifact: `smart_bounds-1.1.0.jar` from Modrinth project
  `kSok4DxT` (`create-smart-bounds`), version `7hxjQATG`, 132,904 bytes,
  SHA-1 `315a85b3996c9bff38ae974ff79164b3f60d0881`, SHA-512
  `1376bb34aa16ec703b9dbc0f8e819387696bc91703522a176b8bd0f2e40f9ac4aec4d0937ace5144db338075f3c7734428972aae4e26295195c269d05a2af485`,
  SHA-256 `506ef97305ceda8d82d65621d72096ac9a20decfc58cabafe55fa3a771cd646b`.
  Exact bytes staged at
  `run/candidate-intake/artifacts/smart_bounds-1.1.0.jar`.
- Metadata: `modId = smart_bounds`, `version = 1.1.0`, `license = MIT`, source
  `https://github.com/LIUKRAST/SmartBounds` (commit `1cf071f` inspected);
  required dependencies `neoforge [21.1.265,)`, `minecraft [1.21.1]`,
  `create [6.0.10,)`, all CLIENT. Modrinth reports `client_side: required`,
  `server_side: unsupported`; upstream source has `@Mod(value = "smart_bounds",
  dist = Dist.CLIENT)`, all 11 mixins under the `client` list, a client config
  (`config/smart_bounds-client.toml`), and no server/network code. Pack runtime
  is NeoForge 21.1.266 with Create 6.0.10, satisfying both floors.
- It is a render-bounds optimization for Create block entities (mechanical
  arms, belts, chain conveyors, factory panels, PSI/deployers, rollers, frog
  ports, weighted ejectors, curved tracks, schematicannons), with per-block
  client config toggles.

### Pack changes and artifacts

- Added `create-smart-bounds` to `pakku/full-source/pakku.json` with
  `side: CLIENT`, `update_strategy: NONE`; added the exact lock entry to
  `pakku/full-source/pakku-lock.json` (`pakku_id XYnDK8E3Hycq2P9w`, version
  URL `https://cdn.modrinth.com/data/kSok4DxT/versions/7hxjQATG/smart_bounds-1.1.0.jar`,
  `required_dependencies: ["LNytGWDc"]`); lock projects 575 → 576.
- Updated `research/candidate-trials/build_mod_registry.py` (`DIRECT_FILES`
  entry `smart_bounds-1.1.0.jar`) and regenerated CSVs: registry rows
  793 → 794, pack rows 642 → 643, `Performance` pack rows 41 → 42; no missing
  or extra pack files; removed rows unchanged at 68. The `DIRECT_FILES` line
  was already committed in `5c96b91` during the concurrent Reggadium commit.
- Final pair rebuilt from HEAD `5c96b91` + this change under
  `/var/opencode-tmp/smartbounds-20261218/` (Pakku 1.5.0, Java 25; server ZIP
  builder with Java 21):
  - `pair2/client.mrpack` 48,886,091 bytes, SHA-256
    `398cf612fb9e6980d28ca513fb29718c92e7f05198e3ebb46c7676a5f4f80a09`
    (639 files; includes `mods/smart_bounds-1.1.0.jar` with `client: required`,
    `server: unsupported`, SHA-512/size matching the staged JAR, plus
    `mods/reggadium-neoforge-1.21.1-1.3-beta.jar`).
  - `pair2/server.mrpack` 48,858,959 bytes, SHA-256
    `5e634fcc04587eca8fadf993738026bbc8f168f47c9cf49531af105085839537`
    (592 files; byte-identical to the W-72/W-77 server MRPACK; no Smart
    Bounds).
  - `server.zip` 1,732,826,810 bytes (596 server mods, 1,154 entries), SHA-256
    `87e03b5509fb52d73499726cd17d9706503f0a66eb1d977ed101d4ee86804f69`
    (built from the identical server.mrpack; no `smart_bounds` paths).

### Verification

- Fresh extracted `server.zip` under shared heavy-JVM lock (Java 21, `-Xmx8G`,
  test-copy voicechat port 24455): launch `2026-12-18T11:24:25Z` -> Done
  `11:27:24Z` (`Done (60.667s)`); Tailcraft ready `11:27:32Z`; save-all flush +
  stop clean exit 0 at `11:27:40Z` (`stopping=yes`, `chunks_saved=yes`).
- Restart same copy: launch `2026-12-18T11:27:54Z` -> Done `11:30:33Z`
  (`Done (31.237s)`); Tailcraft ready `11:30:41Z`; clean stop exit 0 at
  `11:30:51Z` (`stopping=yes`, `chunks_saved=yes`).
- Both server logs: 0 `smart_bounds` mentions (client-only mod not loaded
  server-side), 25 density-function compiles, `cache/c2me-dfc` absent, 0 Every
  Compat recipe-template errors, 0 Spelunkery override failures, 0 loot-table
  parse errors.
- Fence: `tools/check.py --self-test` and `tools/check.py` passed. Receipt:
  `/var/opencode-tmp/receipt-smartbounds.md`.

### Unresolved

- Client join/resource reload and rendering behavior (Create contraptions and
  per-block config toggles) were not tested; remains W-07 client work. No
  gameplay or performance verdict is claimed.
- Distribution gate remains blocked; Modrinth first and rights review (W-74)
  still apply, though this JAR metadata is MIT with public source.

<a id="w33-ldlib2-dependency-closure-2026-12-18"></a>
## LDLib2 dependency-closure review (W-33, 2026-12-18)

Status: static closure verification completed; review-only, no pack or config
files changed and no projects removed yet. Evidence receipts:
`/var/opencode-tmp/receipt-w33b.md` and `/var/opencode-tmp/receipt-w33c.md`. The check ran against the locked pins in
`pakku/full-source/pakku-lock.json` and their exact JAR bytes in
`/var/opencode-tmp/w79b-20261218/srv/mods/` (582 top-level JARs + 250 nested
JARs, 696 mod ids); all seven inspected JAR SHA-512 hashes match the current HEAD lock; these
closure pins are unchanged by the client-only W-77/W-78 additions.

### Authoritative dependency closure

NeoForge enforces each JAR's `META-INF/neoforge.mods.toml`; the lock's
`required_dependencies` field and the live Modrinth version API are stale or
incomplete for several of these projects (see below), so closure was computed
from JAR metadata across top-level and nested JARs.

| Project | Pin file | Required target deps in JAR | Named dependents |
| --- | --- | --- | --- |
| LDLib2 `ldlib` (`B1CBVXHX`) | `ldlib2-neoforge-1.21.1-2.2.51-all.jar` | — | `photon`, `sable_schematic_api`, `synaxis` |
| Photon Editor `photon-editor` (`gzevkJbM`) | `photon-neoforge-1.21.1-2.1.4.jar` | `ldlib2` | `vsie` (AeroIE) |
| Sable Photomancy `sable-schematic-tool` (`hNGBYvQN`) | `sable-photomancy-1.0.1.jar` | `ldlib2`, `sable` | `synaxis` |
| Synaxis `synaxis` (`aJewFWOb`) | `synaxis-1.6.3.jar` | `ldlib2`, `sable_schematic_api`, `create`, `flywheel`, `sable` | none |
| Aeronautics: Interstellar Expansion `aeroie` (`5A304hpb`) | `AeroIE-1.1.0.jar` | `photon`, `aeronautics`, `create`, `sable` | none |

Required closure of `ldlib2` = **five projects**:
`ldlib2`, `photon`, `sable_schematic_api`, `synaxis`, and `vsie` (AeroIE).
Removing LDLib2 together with the three named dependents therefore also
requires removing **AeroIE**, because AeroIE hard-requires Photon (Photon
hard-requires LDLib2). No mod requires Synaxis or AeroIE, so the closure stops
there.

### Additional reverse-dependency checks

- **KubeJS is not a dependent.** The pinned KubeJS JAR requires only
  `neoforge` and `rhino`; its optional deps are Better Advanced Tooltips, EMI,
  JEI and REI, and Better Advanced Tooltips is nested inside KubeJS (its own
  metadata requires only `neoforge`). A full scan of KubeJS classes/resources
  found zero `lowdraglib`/`ldlib`/`lowdragmc` bytes. The lock entry additionally
  lists `iHLDc0eo` (Better Advanced Tooltips, Modrinth project lookup receipt
  `receipt-w33c.md`) and `ldlib`; the live Modrinth version metadata lists
  `rhino` and `iHLDc0eo`, not `ldlib`. Those entries do
  not reflect a runtime dependency on LDLib2, so KubeJS stays.
- **Create Big Cannons is not a dependent.** The pinned CBC JAR requires only
  `create` and `ritchiesprojectilelib`; optional deps are `aeronautics`,
  `copycats`, `curios`, `framedblocks`, `offroad`, `sable`, `simulated`; zero
  class/data references to any target package/namespace were found. The lock's
  CBC `required_dependencies` list mixes in CBC addons/optional integrations
  (`create-radars`, `aeroie`, `photon`, `ldlib`, `ambush`,
  `manned-cannons`, going-ballistic, advanced-technologies, armored-constructs);
  the live Modrinth API lists only `rpl` and `create` (matching the JAR
  required set). CBC and its addons stay; CBC does not require AeroIE.
- **AeroIE is a dependent via Photon.** Its JAR hard-requires `photon`,
  `create`, `sable` and `aeronautics` (plus NeoForge/Minecraft); `createbigcannons`,
  `deepspace` and `patchouli` are optional. It has no direct `ldlib2`
  requirement (only transitive through Photon). The lock lists direct `ldlib`
  and CBC/RPL while omitting Sable/Aeronautics; the live API lists none. Thus
  AeroIE must be removed with Photon under the owner's LDLib2 removal decision.
- **Lock/API discrepancies for the named dependents:** Synaxis lock lists only
  `sable-schematic-tool` + `ldlib` (JAR also requires Create/Flywheel/Sable);
  Sable Photomancy lock is empty (JAR requires `ldlib2` + Sable); Photon lock
  is empty (JAR requires `ldlib2`). Regenerate or refresh the lock rather than
  trusting the stored `required_dependencies` when executing removal.

### Other references and impact

- **ModernFix only reference:** all non-target mod JAR classes were scanned;
  the sole hit is ModernFix
  `perf.dynamic_resources.ldlib.ClientProxyImplMixin`, which targets the older
  `com/lowdragmc/lowdraglib/client/ClientProxy` class (absent from LDLib2, whose
  classes are all `com/lowdragmc/lowdraglib2`) and is annotated
  `@RequiresMod("ldlib")` (not `ldlib2`). No runtime dependency exists; its
  `mixin.perf.dynamic_resources.ldlib` option is only a default comment in
  `overrides/config/modernfix-mixins.properties` (not set explicitly). Verify
  no ModernFix/mixin warning in the removal client smoke.
- **No data/config/script references:** no other mod's data or resource files
  reference `ldlib2`, `photon`, `vsie`, `aeroie`, `synaxis`, or
  `sable_schematic_api`; tracked overrides/side-overrides/defaultconfigs contain
  none. The only private config reference is
  `.pakku/overrides/config/mods_optimizer/mods-database-override.json`, which
  lists `"photon"` with rationale "photon is hard-required by vsie (AeroIE)".
  Once both are removed, that entry becomes dead and must be dropped.
- **Registry rows:** each of `research/pack-mods.csv` and
  `research/mod-registry.csv` has five in-pack rows for these projects:
  LDLib (`ldlib`, `B1CBVXHX`), AeroIE (`aeroie`, `5A304hpb`, row 52), Sable
  Photomancy (`sable-schematic-tool`, `hNGBYvQN`), Photon Editor
  (`photon-editor`, `gzevkJbM`), and Synaxis (`synaxis`, `aJewFWOb`, row 100).

### Removal plan (not executed)

No technical blocker; the next work step is to execute this plan:

1. Remove `ldlib`, `photon-editor`, `synaxis`, `sable-schematic-tool`, and
   `aeroie` from `pakku/full-source/pakku.json`; remove the same five project
   entries from `pakku/full-source/pakku-lock.json` (or regenerate the lock
   from the trimmed manifest, refreshing the invalid dependency metadata
   noted above). Confirm no remaining manifest/lock project depends on them.
2. Update `research/candidate-trials/build_mod_registry.py` to mark those five
   rows removed (row 52 AeroIE, row 100 Synaxis, plus the three pack dependency
   pins) and regenerate both CSVs; expect five fewer in-pack rows in each file.
   Update `CHANGELOG.md` and tick W-33 with the removal receipt.
3. Edit the private
   `.pakku/overrides/config/mods_optimizer/mods-database-override.json` to
   remove `"photon"` from `both` and update its description, update line 189
   (its SHA-256) in `pakku/full-source/overrides.sha256`, and mirror the
   private file in the witness `.pakku` tree. Run the fence.
4. Rebuild the client/server pair and dedicated server ZIP, then run fresh +
   restart dedicated boot through `tools/heavy-jvm.py`, checking 0 dependency
   resolution errors and no references to removed mod ids. Run the client smoke
   (W-07) to confirm no ModernFix/LDLib atlas-prep mixin warnings or missing
   renderer errors and confirm the expected loss of the five mods' content/UI.

<a id="w33-ldlib2-removal-2026-12-18"></a>
## LDLib2 dependency-closure removal executed (W-33, 2026-12-18)

Status: executed the owner-approved W-33 removal after the closure review
above. Removed the five-project required closure, cleaned stale lock dependency
references, refreshed the private Mods Optimizer override/checksum, rebuilt the
pair and server ZIP, and passed fresh + restart dedicated boots. Client smoke
remains under W-07 (workstation-only). Receipt:
`/var/opencode-tmp/receipt-w33r.md`; artifacts under
`/var/opencode-tmp/w33r-20261218/`.

### Pack, registry and config changes

- Removed from `pakku/full-source/pakku.json` and
  `pakku/full-source/pakku-lock.json` (576 → 571 projects; targets absent):
  - `ldlib` — LDLib2 2.2.51 (`ldlib2-neoforge-1.21.1-2.2.51-all.jar`)
  - `photon-editor` — Photon Editor 2.1.4 (`photon-neoforge-1.21.1-2.1.4.jar`)
  - `sable-schematic-tool` — Sable Photomancy 1.0.1 (`sable-photomancy-1.0.1.jar`)
  - `synaxis` — Synaxis 1.6.3 (`synaxis-1.6.3.jar`)
  - `aeroie` — Aeronautics: Interstellar Expansion 1.1.0 (`AeroIE-1.1.0.jar`)
- Cleaned stale `required_dependencies` entries referencing removed project IDs
  from remaining lock projects: `kubejs` 3 → 2 and `create-big-cannons`
  11 → 8; no remaining lock project references any removed ID.
- Updated `research/candidate-trials/build_mod_registry.py` with `REMOVED`
  entries for `AeroIE-1.1.0.jar` and `synaxis-1.6.3.jar` and `REMOVED_EXTRA`
  entries for `ldlib`, `photon-editor`, and `sable-schematic-tool`; regenerated
  both CSVs: `research/mod-registry.csv` 794 rows (`in-pack` 636, `removed`
  increased 68 → 73; all five target rows `in_pack=no`, `status=removed`) and
  `research/pack-mods.csv` 638 rows (643 → 638; no target rows).
- Edited the private Mods Optimizer override
  `/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/mods_optimizer/mods-database-override.json`
  to remove the dead `photon` entry and its AeroIE rationale from the
  description (new SHA-256
  `913d1738026165b9f6d1267620dba91633ab4b377f354e7b0d8fc988ee88b7eb`);
  updated line 189 of `pakku/full-source/overrides.sha256` to match.
  `validate-pack.py` passed; the rebuilt client MRPACK and server ZIP carry the
  updated override and the file remains unchanged after both boots.

### Rebuilt artifacts

- `/var/opencode-tmp/w33r-20261218/pair/client.mrpack` — 48,883,903 bytes,
  SHA-256 `342a5d19bb9da353804481a2ddde9173ee5c08426fa1d16c8f2b870625d33703`,
  634 files; no removed mod paths.
- `/var/opencode-tmp/w33r-20261218/pair/server.mrpack` — 48,856,771 bytes,
  SHA-256 `35cbce10558bc3a8219a519cf9a9b895c7bff6aee45e29d029295cd28ea03bef`,
  587 files; no removed mod paths.
- `/var/opencode-tmp/w33r-20261218/server.zip` — 1,709,733,763 bytes, SHA-256
  `290aadcefe34a44b2614e3eeb39c9ff068550abe7e29e3692c8dc704bc8ed8a9`,
  591 mods (596 → 591), 1,149 entries; no removed mod paths.

### Verification

- Fresh extracted server ZIP under the shared heavy-JVM lock (Java 25, `-Xmx8G`,
  test-copy voicechat port 24455): launch `2026-12-18T12:00:15Z` → Done
  `12:02:37Z` (`Done (41.885s)`, ModernFix dedicated load 152.628s);
  Tailcraft ready `12:02:45Z`; save-all flush + stop clean exit 0 at
  `12:02:53Z` (`stopping=yes`, `chunks_saved=yes`).
- Restart same copy: launch `12:03:17Z` → Done `12:05:23Z` (`Done (26.951s)`,
  ModernFix 135.732s); Tailcraft ready `12:05:31Z`; clean stop exit 0 at
  `12:05:48Z` (`stopping=yes`, `chunks_saved=yes`).
- Both logs: 0 mentions of `ldlib`/`photon`/`synaxis`/`sable_schematic`/
  `sable-photomancy`/`aeroie`/`vsie`; 0 mandatory dependency resolution errors
  (`Missing or unsupported mandatory dependencies`, `Mod file ... needs`,
  `failed to load mod`, `ModLoadingException`, `Mod resolution failed`); the
  130 `ClassNotFoundException` mixin warnings are unchanged from the W-72/W-78
  baseline. Regression metrics unchanged: Every Compat recipe-template errors
  0, Spelunkery override failures 0, loot-table parse errors 0, Continuum recipe
  errors 0, 25 density-function compiles each, `cache/c2me-dfc` absent,
  Tailcraft ready 1 each.
- Fence: `tools/check.py --self-test` and `tools/check.py` passed (70 tests,
  Ruff OK); `git diff --check` clean.

### Open follow-up

- Client smoke (mod construction/resource reload, ModernFix legacy LDLib mixin
  check, atlas-prep `walkJars` improvement observation) was **not** run on the
  agent machine due to host RAM/OOM limits and the workstation-only client test
  boundary; it remains under W-07 on the user's workstation. No client-side
  claim is made from the dedicated boot alone.

<a id="w48-client-jvm-flag-2026-12-18"></a>
## Client CVE-2026-114938 JVM flag instructions (W-48, 2026-12-18)

Status: applied the owner decision to add `-XX:-UseBASE64Intrinsics` to the
client launch/setup instructions and verified the flag state on the supported
Java runtimes. No pack archive or Prism JVM args file changed (the pack does
not ship Prism configuration). Receipt: `/var/opencode-tmp/receipt-w48.md`.

### Setup instructions and docs

- `AGENTS.md` **Build and install** / **Runtime and server safety** now tell
  Prism users to add `-XX:-UseBASE64Intrinsics` to the instance's
  **Settings → Java → JVM arguments** before first launch (or use a vendor
  build fixed for CVE-2026-114938), restart the instance, and verify the same
  Java executable Prism uses (Java 21 or 25) with:
  `<java> -XX:-UseBASE64Intrinsics -XX:+PrintFlagsFinal -version`, expecting
  `bool UseBASE64Intrinsics = false {product} {command line}`.
- `README.md` quick starts links to the setup/runtime notes and repeats the
  client flag requirement.
- No new anchors were added; `tests/test_docs.py` pinned anchors remain valid.

### Runtime verification

Receipt `receipt-w48.md` ran the client verification command on both installed
supported runtimes:

- `java-21-openjdk-amd64`: `openjdk version "21.0.13.1" 2026-11-17` —
  `bool UseBASE64Intrinsics = false {product} {command line}`.
- `java-25-openjdk-amd64`: `openjdk version "25.0.5.1" 2026-11-17` —
  `bool UseBASE64Intrinsics = false {product} {command line}`.

The flag is honored on both runtimes; a CVE-2026-114938-fixed vendor build
remains an alternative, but users must still verify their actual Prism
runtime rather than assume the launcher-selected Java. Client gameplay/join
testing remains W-07 on the workstation.

<a id="w47-tailcraft-udp-forwarding-2026-12-18"></a>
## Tailcraft UDP forwarding for Sable (W-47, 2026-12-18)

Status: helper/upstream implementation and helper-level TCP+UDP tunnel
verification are complete in Tailcraft repo commit
`be68094` (`feat(helper): forward Sable UDP traffic over Tailcat tunnels`).
The mineaeronatics pack still embeds the older `c00a0c7` Tailcraft JAR, so
rebuilding/replacing the embedded JAR and re-running pack boot plus a live
Sable client test remains open before W-47 is closed.

### Implementation (Tailcraft repo `be68094`)

- `helper/cmd/tailcraft-helper/main.go`: host helper now declares
  `ServedUDPPorts` for virtual port 25565 and an `OnUDP` handler that dials the
  configured `--target` UDP address and proxies each Tailcat UDP flow with a
  64-flow semaphore; TCP forwarding is unchanged.
- Join helper now reserves loopback TCP and UDP on the same port
  (`listenLoopbackPair`) because Sable's client derives its UDP destination
  from Minecraft's `Connection.getRemoteAddress()` (`InetSocketAddress`).
  `localUDPProxy` maps each local UDP source address to a separate
  `Client.DialUDPPort(..., 25565)` flow and writes replies back to that source.
- `helper/cmd/tailcraft-helper/udpproxy.go`: datagram framing/reassembly over
  Tailcat's 1232-byte UDP MTU (12-byte `TCU1` header, 1220-byte payload chunks,
  bounded pending reassembly with expiry), allowing Sable datagrams up to
  65535 bytes to cross the tunnel with datagram boundaries preserved.
- `helper/cmd/tailcraft-helper/udpproxy_test.go`: offline Go tests for framing,
  invalid/expired fragments, bidirectional proxy fragmentation, local UDP flow
  mapping/two clients, and matching loopback TCP/UDP port reservation.
- Tailcraft `main` also carried pending commits `2f2a4bb` and `b63e8fe` before
  this change; all three are now pushed to `origin/main` (`be68094`).

### Verification

- Tailcraft helper: `go test ./...` passed (`cmd/tailcraft-helper` 0.006s and
  `internal/identity` cached), `go vet ./...` clean; linux-amd64 helper binary
  built for the e2e run (SHA-256
  `9f6beb6d64975acebd9b239d475a2b60c0441ada991b9315594b1532611ae0b7`).
- Helper-level e2e receipt `/var/opencode-tmp/receipt-w47.md` (script
  `/var/opencode-tmp/w47-20261218/e2e_udp_test.py`; local TCP+UDP echo backend
  on loopback, fresh host/join helpers over real DERP):
  - `JOIN_UDP_LISTENER present OSError` — join port now has a UDP listener.
  - `TCP_TUNNEL ok bytes 27` — TCP path unchanged.
  - `UDP_TUNNEL small ok bytes=22`, `single-chunk-limit ok bytes=1220`,
    `two-chunks ok bytes=1221`, `four-chunks ok bytes=4096`.
  - `UDP_DUAL_FLOWS ok` — two local UDP source ports receive their own replies.
  - `HELPERS_ALIVE yes`, `EXIT_CODES 0 0`, backend saw `[22, 1220, 1221, 4096,
    500, 10]` (the dual-flow send order varied; replies mapped correctly).

### Open follow-ups

- Rebuild the Tailcraft mod JAR from `be68094` with all native helpers, update
  the pack embedded pin (`pakku/full-source/export-pins.json`), private witness
  JAR, `overrides.sha256` and `OVERRIDE-NOTICES.md`, then rebuild pair/ZIP and
  run fresh/restart dedicated boots.
- Live Minecraft Sable UDP authentication and snapshot traffic through the
  tunnel remain subject to the W-42/W-07 workstation client test; the helper
  e2e verifies the tunnel datagram path only, not in-game Sable behavior.

<a id="w47-tailcraft-pack-embed-2026-12-18"></a>
## Tailcraft UDP-capable build embedded in the pack (W-47, 2026-12-18)

Status: rebuilt Tailcraft from commit `be680945b9a825c5acdefc5869bfa8228302623a`
with all native helpers and replaced the pack's embedded Tailcraft JAR; pair and
server ZIP rebuilt and fresh/restart dedicated boots passed. Live Sable UDP
activation in a Minecraft client remains W-42/W-07 workstation work. Receipt:
`/var/opencode-tmp/receipt-w47p.md`; artifacts under
`/var/opencode-tmp/w47p-20261218/`.

### Build and embedded pin changes

- Built native helpers with `scripts/build-natives.sh` (Go 1.27.4 toolchain;
  all six OS/arch targets; linux-amd64 helper SHA-256
  `645f1b8766f54fbc76ac571cc4215e399b38b59386deb03b8341a68c1e0cb868`,
  15,925,372 bytes) and ran `./gradlew :mod:build` with Java 21. New
  `tailcraft-0.1.0-neoforge.1.21.1.jar` is 35,753,193 bytes, SHA-256
  `a31f399f136c56ae4512e17983b8dedea5db829829a63f782ce52e46d2ff6f4c`,
  SHA-512 `c6bbd8cced42d335244e2237fab81bbc3fad0d3fabbc3f0b97df52472fc28205afe22537745686eea82427a2d36b247b67df4436934e3ef55f101502a45e9e28`;
  JAR contains `TCU1` framing and UDP helper strings plus updated notices.
- Replaced the private witness
  `.pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar` (old JAR backup
  at `/var/opencode-tmp/w47-20261218/old-tailcraft-c6695c70.jar`) and updated:
  - `pakku/full-source/export-pins.json` embedded SHA-512 for
    `mods/tailcraft-0.1.0-neoforge.1.21.1.jar`;
  - `pakku/full-source/overrides.sha256` Tailcraft JAR line (SHA-256
    `a31f399f…`);
  - `licenses/OVERRIDE-NOTICES.md` Tailcraft section (commit `be680945…`, new
    SHA-256/SHA-512 and UDP-helper note; file SHA-256
    `697c11a7fab7c1ed6a31c7fb47ab38c8e3b0fe700674bf0c6bf0d5a005d71812`),
    synced to the private witness and refreshed its `overrides.sha256` line.
  - `validate-pack.py` passed.

### Rebuilt artifacts

- `pair/client.mrpack` — 38,776,363 bytes, SHA-256
  `fcd264113e76df1230aa11946c9a15a4fffc767f32718b74b95d26b672755cce`,
  634 files; override JAR SHA-256 `a31f399f…`.
- `pair/server.mrpack` — 38,749,231 bytes, SHA-256
  `31362efd11c2fa3b345f48ece6519978f8aba760da0d404610b5fa4fe1328963`,
  587 files; override JAR SHA-256 `a31f399f…`.
- `server.zip` — 1,699,626,223 bytes, SHA-256
  `26fa4c607062a69d2f2fcdafeed7dde9d5575e6c127e58fc98437d8b06125851`,
  591 mods (1,149 entries); `mods/tailcraft-0.1.0-neoforge.1.21.1.jar` SHA-256
  `a31f399f…` and `mineaeronatics-licenses/OVERRIDE-NOTICES.md` SHA-256
  `697c11a7…`.

### Dedicated boot and helper verification

- Fresh extracted server ZIP under the shared heavy-JVM lock (Java 25, `-Xmx8G`,
  test-copy voicechat port 24455): launch `13:05:02Z` → Done `13:07:36Z`
  (`Done (56.711s)`, ModernFix 164.71s); Tailcraft ready `13:07:44Z`; clean
  stop exit 0 at `13:07:52Z` (`stopping=yes`, `chunks_saved=yes`).
- Restart same copy: launch `13:08:19Z` → Done `13:10:26Z` (`Done (28.712s)`,
  ModernFix 136.311s); Tailcraft ready `13:10:33Z`; clean stop exit 0 at
  `13:10:48Z` (`stopping=yes`, `chunks_saved=yes`).
- Both logs: Tailcraft ready 1 each, mandatory dependency errors 0, Every
  Compat recipe-template errors 0, Spelunkery override failures 0, loot parse
  errors 0, Continuum recipe errors 0, 25 DFC compiles each, `cache/c2me-dfc`
  absent.
- Extracted server helper
  `srv/.tailcraft/0.1.0-neoforge.1.21.1/linux-amd64/tailcraft-helper` SHA-256
  `645f1b8766f54fbc76ac571cc4215e399b38b59386deb03b8341a68c1e0cb868`,
  matching the newly built helper in the embedded JAR.
- Extracted-helper e2e rerun against a local TCP+UDP echo backend over real
  DERP: `JOIN_UDP_LISTENER present OSError`, `TCP_TUNNEL ok bytes 27`,
  `UDP_TUNNEL` small/1220/1221/4096 bytes passed, `UDP_DUAL_FLOWS ok`,
  `HELPERS_ALIVE yes`, `EXIT_CODES 0 0`.

### Remaining

- Live Minecraft client Sable UDP authentication, keepalive and snapshot
  traffic through the tunnel still require the W-42/W-07 workstation client
  test; helper-level verification does not establish in-game Sable behavior.

<a id="w74-mineaero-core-license-2026-12-18"></a>
## mineaero-core metadata changed to LGPL-3.0 (W-74, 2026-12-18)

Status: applied the owner-approved W-74 decision to change the embedded
`mineaero-core` module license metadata to match the repository root license.
Only `META-INF/neoforge.mods.toml` changed in the rebuilt JAR; embedded pin,
private/vendor copies, notices and pack archives were updated and fresh/restart
dedicated boots passed. W-74 remains open for the other rights items; the
distribution gate stays blocked. Receipt: `/var/opencode-tmp/receipt-w74core.md`;
artifacts under `/var/opencode-tmp/w74core-20261218/`.

### Metadata and pin changes

- Changed `mineaero-core/src/main/resources/META-INF/neoforge.mods.toml` from
  `license = "MIT"` to `license = "LGPL-3.0-or-later"` (matching the repository
  root README's `LGPL-3.0-or-later` / `LICENSE` text). Rebuilt with
  `./gradlew build` (Java 21, ModDevGradle; tests passed): new
  `mineaero_core-0.1.2.jar` is 12,918 bytes, SHA-256
  `1fce18350ca62894e3a0137f6bc902f1a3e4b7d7a9dbf17888e51af5dbfb4e11`,
  SHA-512 `88f0d6ffbb3911383c20376b79665a90f9749d9e3257c544cbc2ac7b0709e3bfaaf3293b9e7fc1c2a7c7dde54856ae2340b8dae5979fd31e31f682dce5218d27`.
  Comparing all JAR entries against the previous `cbb6bc53…` JAR found only
  `META-INF/neoforge.mods.toml` differing.
- Replaced `vendor/mineaero-core/mineaero_core-0.1.2.jar` and the private
  witness `.pakku/overrides/mods/mineaero_core-0.1.2.jar` with the rebuilt JAR;
  updated `pakku/full-source/export-pins.json` embedded SHA-512 and
  `pakku/full-source/overrides.sha256` line 292.
- Updated `licenses/OVERRIDE-NOTICES.md` mineaero-core entry (new hashes,
  `LGPL-3.0-or-later` reconciliation, note that the JAR has no separate
  license-named entry and the repository root license is preserved as
  `LGPL-3.0.txt`); file SHA-256
  `751983f028bb903ee6c80dbaeefb1cd1659c48af50ef17583994b52594aa80f7`
  (24,496 bytes), synced to the private witness and its `overrides.sha256`
  line. Updated `mineaero-core/README.md` license status and v0.1.2 pin.
- `validate-pack.py` passed.

### Rebuilt artifacts

- `pair/client.mrpack` — 38,776,369 bytes, SHA-256
  `98468f19165479028ef03961da6601eb7840739d05bf6fb46a977cf283f6b944`,
  634 files; override core JAR SHA-256 `1fce1835…`.
- `pair/server.mrpack` — 38,749,237 bytes, SHA-256
  `fee4004fd7adce3679e167bd28b7647182a18d21662b642ff7eb348d1982f1c8`,
  587 files; override core JAR SHA-256 `1fce1835…`.
- `server.zip` — 1,699,626,229 bytes, SHA-256
  `eb627328659dcfc57f89290e1a1534e06884367863c7ff43a098176fad1f2230`,
  591 mods (1,149 entries); `mods/mineaero_core-0.1.2.jar` SHA-256
  `1fce1835…` and `mineaeronatics-licenses/OVERRIDE-NOTICES.md` SHA-256
  `751983f0…`.

### Boot verification

- Fresh extracted server ZIP under shared heavy-JVM lock (Java 25, `-Xmx8G`,
  test-copy voicechat port 24455): launch `13:33:04Z` → Done `13:35:33Z`
  (`Done (48.572s)`, ModernFix 159.706s); Tailcraft ready `13:35:41Z`; clean
  stop exit 0 at `13:35:49Z` (`stopping=yes`, `chunks_saved=yes`).
- Restart same copy: launch `13:36:31Z` → Done `13:38:42Z` (`Done (27.784s)`,
  ModernFix 141.16s); Tailcraft ready `13:38:51Z`; clean stop exit 0 at
  `13:39:06Z` (`stopping=yes`, `chunks_saved=yes`).
- Extracted `srv/mods/mineaero_core-0.1.2.jar` SHA-256 `1fce1835…` and
  metadata `license = "LGPL-3.0-or-later"`. Both logs: Mineaero Core loaded 4
  mentions, mandatory dependency errors 0, Every Compat recipe-template errors
  0, Spelunkery override failures 0, loot-table parse errors 0, Continuum recipe
  errors 0, 25 DFC compiles each, `cache/c2me-dfc` absent.
- Fence: `tools/check.py --self-test` and `tools/check.py` passed (70 tests,
  Ruff OK); `git diff --check` clean.

<a id="w76-ledger-lock-reconciliation-2026-12-18"></a>
## Candidate-ledger holds reconciled with shipped lock (W-76, 2026-12-18)

Status: removed the four HOLD/rejected mods from the pack and cleaned their
exclusive dependency/data fallout; rebuilt pair/ZIP and fresh/restart dedicated
boots passed. Receipt: `/var/opencode-tmp/receipt-w76r.md`; verified artifacts
under `/var/opencode-tmp/w76r2-20261218/` (first-boot logs with unfiltered data
under `/var/opencode-tmp/w76r-20261218/`).

### Why the four mods remained and decision

- Both `pakku/full-source/pakku.json` and `pakku-lock.json` still pinned all four
  at the start of W-76; no previous removal had been applied after the ledger
  dispositions were recorded. `research/candidate-decisions.md` rows:
  - 211 Ars Nouveau — HOLD: user direction "no Ars Nouveau in pack" (also
    AGENTS.md "do not add ... Ars Nouveau").
  - 326 Forbidden Arcanus — HOLD: rejected by user 2026-12-07.
  - 551 Ender Storage — HOLD: excluded by user 2026-12-06 (logistics bypass),
    reconfirmed later.
  - 629 Storage Drawers — HOLD: excluded/reconfirmed 2026-12-06 (redundant
    with frozen Sophisticated Storage).
- `research/candidate-trials/build_mod_registry.py` overlays every lock project
  as `in-pack`, which masked the HOLD/rejected rows in the CSVs and prevented
  the ledger mismatch from showing earlier; W-45 surfaced it.
- Actual JAR metadata scan across the current mod set found **no mod requiring
  any of the four removed mods** (reverse required/optional dependency lists
  empty). Lock metadata was inconsistent: `forbidden-arcanus` required
  `valhelsia-core` (actual JAR match) while `valhelsia-core` also wrongly
  listed `forbidden-arcanus` (its JAR requires only NeoForge/Minecraft), and
  `ender-storage` required `codechicken-lib`. `valhelsia-core` is kept because
  row 448 is an accepted ADD/trial-passed candidate; `codechicken-lib` has no
  candidate row and only Ender Storage required it, so it was removed as an
  exclusive dependency. No other mod/class/data/config references to
  CodeChickenLib were found; `aeronauticscompat` reported
  `storagedrawers=false` at boot and optional integrations stayed inert.

### Pack, ledger and data-pack changes

- Removed from `pakku.json` and `pakku-lock.json` (571 → 566 projects):
  `ars-nouveau` 5.14.0, `forbidden-arcanus` 2.6.1, `ender-storage`
  2.13.0.191, `storagedrawers` 13.11.4, and `codechicken-lib` 4.6.1.529.
  Removed stale removed-project IDs from lock `required_dependencies`
  (`valhelsia-core` `["MdlnLS7Q"]` → `[]`); no removed ID remains in the lock.
- Updated `build_mod_registry.py`: `REMOVED` filename entries and
  `REMOVED_SLUG` entries for the four ledger rows, plus `REMOVED_EXTRA` for
  `codechicken-lib`; regenerated `mod-registry.csv` (794 rows; `removed`
  73 → 78) and `pack-mods.csv` (pack rows 638 → 633; no removed targets;
  `valhelsia-core` remains in-pack).
- Removing Ars Nouveau exposed unconditionally shipped Ars-dependent data on the
  first boot (`w76r`): 12 loot-table parse errors (5 IDAS Ars chest tables and
  Beyond Dimensions `beyonddimensions:blocks/ars_source_pathway`, loaded in two
  worker passes) and 2 Integrated API errors parsing spawner
  `idas:archmages_tower` (`ars_nouveau:wilden_hunter is not a valid entity
  ID!`). Added 7 filters to `overrides/openloader/minea-recipe-fixes/pack.mcmeta`
  (95 → 102 filters; SHA-256
  `9d836d40c00dbb9e3c1a92d44f2865376962485899f86dd04a3041d4babb1244`):
  IDAS `integrated_structure_spawners/archmages_tower`, IDAS archmages-tower
  chest tables ×3, IDAS enchanting-tower `*_ars` tables ×2, and Beyond
  Dimensions `loot_table/blocks/ars_source_pathway`. Synced the private witness
  `pack.mcmeta` and its `overrides.sha256` line; updated
  `licenses/OVERRIDE-NOTICES.md` filter count/W-76 note (SHA-256
  `39012f1af9b32053694361db186ccfcc29c466f477a7d091fca4fe8d1b46de85`,
  24,689 bytes), synced private copy and checksum. `validate-pack.py` passed.

### Rebuilt artifacts

- `pair/client.mrpack` — 38,775,229 bytes, SHA-256
  `7f2a0b937741aa12f04e9e06dd2b316b2fcf6331133c4e7be334ed9469812a13`,
  629 files (634 → 629 after five mods removed); no removed targets.
- `pair/server.mrpack` — 38,748,097 bytes, SHA-256
  `16b0538dba9205328296c7305c2bcc8171352cdc3abc953c743dfac00dd2a367`,
  582 files; no removed targets.
- `server.zip` — 1,673,325,866 bytes, SHA-256
  `ff023749a093a31d1da9adbfe808664ee74b893a8a2a6dd7d5c12e3da18740aa`,
  586 mods (1,144 entries); removed targets absent; only Valhelsia Core remains
  among the examined slugs.

### Verification

- Fresh extracted server ZIP under shared heavy-JVM lock (Java 25, `-Xmx8G`,
  test-copy voicechat port 24455): launch `14:20:14Z` → Done `14:22:39Z`
  (`Done (50.422s)`, ModernFix 154.888s); Tailcraft ready `14:22:47Z`; clean
  stop exit 0 at `14:22:55Z` (`stopping=yes`, `chunks_saved=yes`).
- Restart same copy: launch `14:23:29Z` → Done `14:25:29Z` (`Done (26.792s)`,
  ModernFix 130.336s); Tailcraft ready `14:25:37Z`; clean stop exit 0 at
  `14:25:54Z` (`stopping=yes`, `chunks_saved=yes`).
- Both post-filter logs: removed-mod names absent (0 lines for
  ars/forbidden/ender/drawers/codechicken); the 4 remaining target-regex lines
  are kept Valhelsia Core load lines (3) and the `AeronauticsCompat` detection
  line `storagedrawers=false` (1). Mandatory dependency errors 0, loot-table
  parse errors 0, Integrated API errors 0,
  Every Compat recipe-template errors 0, Spelunkery override failures 0,
  Continuum recipe errors 0, 25 DFC compiles each, `cache/c2me-dfc` absent.
  Total ERROR/FATAL line count 965 in both boots (vs 973 in the W-74 baseline;
  no removed-target or loot/Integrated API entries).
- Fence: `tools/check.py --self-test` and `tools/check.py` passed (70 tests,
  Ruff OK); `git diff --check` clean.

<a id="w14-candidate-release-review-2026-12-18"></a>
## Candidate release review: Create Aviate, SeedGen Vulkanite, Caves Reflowing (W-14, 2026-12-18)

Status: read-only official-source review completed (subagent-backed, checked
against Modrinth/CurseForge/GitHub); none of the three is released or
pin-eligible for Minecraft 1.21.1 NeoForge. Keep all three out; recheck on
release.

- **Create Aviate:** no official Modrinth/CurseForge/GitHub release. Only a
  `create_aviate-0.1.0-beta.jar` circulated via Discord; no official URL/hash
  exists (an unofficial GitHub decompile has no license grant). Its metadata
  is All Rights Reserved, MC 1.21.1 / NeoForge `[21.1.235,)`, and requires
  `createdieselgenerators`, `dashpanels`, and `copycats` (all absent from the
  lock). A 2026-12-18 crash report (`userenxv/create-aeronautics-toolgun#22`)
  reports a `WingSublevelColliderMixin` failure against Sable Rapier 2.0.6.
- **SeedGen Vulkanite:** not released; no Modrinth/CurseForge/GitHub project or
  file found. Author sneak peek 2026-12-08; third-party video lists it as not
  released (claimed Dec 24) and no official 1.21.1 NeoForge declaration exists.
  Published SeedGen siblings are ARR betas requiring Distant Horizons or Voxy;
  the pack has neither (DH removed), so the no-DH LOD path is unverified.
- **Caves Reflowing:** no public official project/file found on Modrinth,
  CurseForge, GitHub, or author pages; only referenced as a supported addon in
  Streams Reflowing changelogs (2.17.5 is in-pack).


<a id="upstream-watch-sweep-2026-12-18"></a>
## Upstream watch sweep (2026-12-18)

Status: read-only live sweep of Modrinth API, GitHub issues/PRs/commits and
CurseForge metadata for the open upstream-watch items; no reports filed and no
pack changes. No new released fix changes local dispositions:

- **W-32 SRTG:** issue #62 still open (only our correction comment); latest
  release/`mc/1.21.1` commit unchanged. Watch only; keep SRTG.
- **W-43 Manned Cannons:** 2.0.1 still latest; no newer file or upstream fix,
  no public mod issue tracker. Keep 0.1.5 rollback.
- **W-57 Sable/Veil:** standalone Veil 4.5.3/4.6.0 released, but Sable 2.0.6
  still nests Veil 4.3.2 and Sable PR #1724 (Veil 4.6.0) is open/unmerged; wait
  for merge + release before re-evaluating Veil Bonk.
- **W-59 Sable `applyAll`:** no matching upstream issue/PR; filing one remains
  possible (not authorized/filed) or watch only.
- **W-62 Moonlight/EveryCompat:** both still latest; EveryCompat still
  `REGEN_ON_EVERY_RELOAD`; no perf fix released.
- **W-63 LocoNautics:** Modrinth still 0.1.4BETA; indev 0.1.5BETA has partial
  `ColorVariantPack` changes but still full-scans `listResources`; watch for
  0.1.5 publication.
- **W-64 Spell Engine:** 1.10.9 still latest 1.21.1 release; no perf fix.
- **W-65 YUNG's Better Caves:** 3.1.7 still latest; no perf commits.
- **W-66 Split the Atom:** CF 10309927 / 0.7.1 still latest; issue #38 is
  adjacent, not the W-66 hotspots; local profiling remains next step.
- **W-67 VanillaBackport:** 1.2.2 still latest; no EmissiveModelHandler issue or
  fix.
- **W-68 Create Geology:** 6.0.2 still latest; no public source/tracker.


<a id="w74-embedded-rights-audit-2026-12-18"></a>
## Embedded-JAR rights audit and MagicLib notice correction (W-74, 2026-12-18)

Status: read-only embedded-JAR audit completed and the one factual notice
mismatch it found was corrected; pair/ZIP rebuilt and fresh/restart boots
passed. W-74 remains open for publication decisions. Receipt:
`/var/opencode-tmp/receipt-w74n.md`; artifacts under
`/var/opencode-tmp/w74n-20261218/`.

### Audit dispositions

- **MagicLib:** local JAR 1,730,664 bytes / SHA-256 `c5412ed7…` / SHA-512
  `a6fba0e6…` is **not** the publisher Modrinth `t8Km6ejk` file (1,752,639
  bytes / SHA-256 `c8f68db9…` / SHA-512 `ef38b9a6…`). It is a metadata-only
  repack from Hendrix-Shen/MagicLib tag `0.8-patch.17` / commit
  `e3415015670294479745f7ae9cc319ba4ddefe2a`: 3 `malilib-extra` entries
  removed (`magiclib-malilib-extra.mixins.json`,
  `top/hendrixshen/magiclib/entrypoint/malilib/`, `MagicLibNeoForge.class`),
  `MANIFEST.MF`/`mods.toml`/`neoforge.mods.toml` updated, all other 1,291
  common entries byte-identical. Embedded `LICENSE`/`LICENSE_MixinExtras` match
  `licenses/MagicLib-LGPL-3.0.txt` and `MixinExtras-MIT.txt`. No tracked local
  repack recipe/source bundle; exact LGPL grant/corresponding-source obligation
  remains an owner/release decision.
- **Alternate Current:** 50,554 bytes / `dce99f55…`; differs from upstream
  50,425-byte `PCNyL6v4` file only in `META-INF/neoforge.mods.toml` (upper
  bound `[1.21,1.21.1)` → `[1.21,1.21.2)` plus 3 comment lines); 46 other
  entries identical; MIT text accompanies in `licenses/Alternate-Current-MIT.txt`
  but is not inside the JAR. Private-dev acceptable; notice packaging decision
  before publication.
- **mineaero-core:** 12,918 bytes / `1fce1835…`; metadata
  `LGPL-3.0-or-later` matches root README/LICENSE; no license entry in JAR;
  source and root `LICENSE` are local. Metadata/notice reconciled; pre-release
  license packaging/notice remains a release decision.
- **Tailcraft:** 35,753,193 bytes / `a31f399f…`; BSD-3-Clause with embedded
  `META-INF/LICENSE-tailcraft.txt` and 137,401-byte
  `META-INF/TAILCRAFT-NOTICES.txt` covering Go 1.27.4 + all 30 linked modules
  across all six native helpers; notices complete (minor author metadata omits
  Josiah Raymond while LICENSE retains both copyright lines). Private-dev
  acceptable; standard channel review applies.
- All four JAR hashes match `export-pins.json`, `overrides.sha256`, the runnable
  archives and both MRPACK override copies; all 14 `licenses/` files match
  shipped copies.

### Applied correction and refreshed snapshot

- Corrected the MagicLib paragraph in `licenses/OVERRIDE-NOTICES.md` (now
  records local repack vs publisher Modrinth mismatch, upstream commit,
  sha256/sha512 pairs, exact delta and remaining LGPL obligations); file
  SHA-256 `1c2ec489550cfa1a8f317447ad7eafcd93726de7fdc3815bd40f90dedd27bbd3`,
  25,356 bytes; synced private witness and `overrides.sha256` line 33;
  `validate-pack.py` passed.
- Refreshed the current embedded-JAR table in `research/distribution.md` for
  Alternate Current, mineaero-core, MagicLib and Tailcraft (new hashes/metadata
  and status).
- Rebuilt artifacts: `pair/client.mrpack` 38,775,896 bytes SHA-256
  `e2d47cec93d50606922bfbca482f25a124bdc2d10ad8fd3d9590d1a034401530`;
  `pair/server.mrpack` 38,748,764 bytes SHA-256
  `68748c66de6a006aa377a1636955d0d41fd5e5aab21ffb24f08f1694782656b8`;
  `server.zip` 1,673,326,533 bytes SHA-256
  `23b08a8b45f7ea1360ae173f3d583cf244149a8dcd394421b3a11d0c1f193766`
  (586 mods, 1,144 entries).
- Fresh boot: `Done (65.900s)` (ModernFix 168.945s), Tailcraft ready, clean
  stop exit 0. Restart: `Done (26.715s)` (ModernFix 133.881s), Tailcraft ready,
  clean stop exit 0. 0 loot/Integrated API errors, 25 DFC compiles each, no
  `cache/c2me-dfc`.

<a id="w37-complementary-shader-review-2026-12-18"></a>
## Complementary shader reference review (W-37, 2026-12-18)

Status: local verification and credit/default-off work completed for the
optionally referenced Complementary Shaders resource. No shader ZIP is bundled
or uploaded; publication gate remains blocked separately (W-41/W-74). Receipt:
`/var/opencode-tmp/receipt-w37.md`; downloaded inspection copy under
`/var/opencode-tmp/w37-20261218/`.

### Exact file and license terms

- Locked client reference: Modrinth `HVnmMxH1` (`complementary-reimagined`),
  version `fokAwHpM` / `ComplementaryReimagined_r5.10.1.zip`, 567,666 bytes,
  SHA-1 `7fc947d1e7032616e39d6adf8a7c5e6fc171b807`, SHA-512
  `0dd864b05e7682b7321111ffce667b7599bf61f8e99a53790a5fd6911cd16809e4b8f381b5d6b316e930e14eafafe1eb8b6e69a99c51459f931078edb224321e`
  (URL `https://cdn.modrinth.com/data/HVnmMxH1/versions/fokAwHpM/ComplementaryReimagined_r5.10.1.zip`).
  Downloaded bytes match SHA-512/SHA-1/size (SHA-256
  `f40440916515ce17ce51f86a974b3fcbf40b29a776138ab2d31d3a2a6cc5a928`).
- Embedded `License.txt` is **Complementary License Agreement 1.8**, matching
  the upstream [License.txt](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt)
  after line-ending normalization. Clause 1.2 allows adding the unmodified pack
  to a modpack via **Modrinth or CurseForge's existing systems**, with no direct
  file upload; visible credit is required if enabled by default, and the pack
  author acknowledges responsibility for problems (both now in README).
  Clause 3.3 limits this license to the exact version carrying it. Anything not
  granted is All Rights Reserved (clause 2.2).

### Pack state and verification

- Client MRPACK references `shaderpacks/ComplementaryReimagined_r5.10.1.zip`
  as an external download with `client: required`, `server: unsupported` and
  the same hashes/size; no shader ZIP or `shaderPacks` override is included in
  either MRPACK or the server ZIP. Server ZIP contains no Complementary paths.
- Shader is disabled by default: `side-overrides/client/options.txt` contains
  only `guiScale:3` (no `shaderPack` selection), no `config/iris.properties` is
  shipped, and the pinned Iris 1.8.14-beta.1 generated default in the baseline
  client is `enableShaders=true` with `shaderPack=` empty (no pack selected).
- Added visible credit and responsibility acknowledgement to `README.md`
  (Complementary Development / EminGT, r5.10.1, license 1.8 link, reference-only
  Modrinth system, disabled by default, CurseForge must use its own existing
  system, no direct ZIP upload/off-platform sharing).
- Owner decision 2026-12-18 met: target Modrinth/CurseForge reference-only
  hosting, visible credit, shader disabled by default, no off-platform sharing
  or upload without clarification. A shader-free variant is not required unless
  channel terms change.

<a id="w74-owner-decision-packet-2026-12-18"></a>
## Owner decision packet — W-74 publication rights (2026-12-18)

Status: consolidated from the embedded-JAR audit and current provenance
inventory for owner decisions; no new permissions or upstream contacts were
made. Distribution gate remains blocked.

1. **MagicLib repack:** local `c5412ed7…` metadata-only repack from upstream
   `e3415015…` (license metadata `LGPL-3`; Modrinth project `LGPL-3.0-only`).
   Options: (a) keep private-only; or (b) publish with a tracked repack
   recipe + corresponding-source bundle and resolved LGPL grant/notice
   obligations. Current state is private-only.
2. **Alternate Current / mineaero-core notice packaging:** both are
   private-development source/patch builds whose license texts ship in
   `mineaeronatics-licenses/` but not inside their JARs. Confirm that the
   selected channel preserves that directory with the pack, or require
   embedding the license texts in the JARs before publication.
3. **Copied override namespaces:** IDAS, delightfulcreators,
   create_compressed, netherexp, cbc_at, sable, create_geology and other
   restrictive/unspecified copies remain private-only per owner decision.
   Either obtain permissions/acceptable arrangements before publication, or
   remove/replace those namespace copies; no upstream report/request is
   authorized yet.
4. **Channel/listings:** owner target remains Modrinth first (W-41) with
   platform modpack references only, not a bundled public server ZIP. Confirm
   the exact listing description/credit text (including the W-37 Complementary
   shader credit and disabled-by-default statement) for the chosen channel;
   Tailcraft notices are complete (optional author metadata alignment only).
5. **Shader/platform boundary:** Complementary r5.10.1 is reference-only via
   Modrinth, unmodified, disabled by default and credited in README; a future
   CurseForge listing must use CurseForge's existing system, and no
   off-platform ZIP sharing occurs without clarification.

<a id="w38-tmrv-source-component-audit-2026-12-18"></a>
## TMRV Updated 0.9.4 source mapping and component-rights audit (W-38, 2026-12-18)

Status: static source/artifact audit completed locally; no pack change made.
Pinned TMRV 0.9.4 remains private-only per owner decision while the channel/host
choice is unresolved. Receipt: `/var/opencode-tmp/receipt-w38.md`; audit files
under `/var/opencode-tmp/w38-20261218/` (source clone at `tmrv-src/`, JEI
artifacts at `jei/`, maintainer release asset at `tmrv-forge-release.jar`).

### Pinned artifact and host block

- Pack pin: external `mods/toomanyrecipeviewers-0.9.4-mc.21.1.jar`, side BOTH,
  1,843,232 bytes, SHA-256
  `3f21c92821e80c4a27ede1d33dba8d655b240cf7d981448a7c2d8173b61f2e02`, SHA-512
  `09995f9397e03020ab8dcff47a907c6841af336f9889a851d2d15d72f901715e1eefe67b5b26f6c18100e09fa82940e3fb665ba378d0e4f9efb36386d4aeb2ab`,
  URL `https://edge.forgecdn.net/files/9600/357/toomanyrecipeviewers-0.9.4-mc.21.1.jar`.
  The maintainer Forgejo asset
  `https://git.tysontheember.dev/TysonTheEmber/TMRV/releases/download/release%2F0.9.4/toomanyrecipeviewers-0.9.4+mc.21.1.jar`
  is byte-identical (downloaded and `cmp`-matched).
- Modrinth project `yFypjcfd` (`tmrv`) latest release is still **0.9.0+mc.21.1**
  (`pEhG9g9P`, 2026-06-28); 0.9.4 is not published there. GitHub mirror
  `Nolij/TooManyRecipeViewers` (last push 2026-08-20) has tags only through
  `release/0.9.1-dev.4`, no 0.9.4. Modrinth mrpack upload validation permits
  `cdn.modrinth.com`, GitHub and GitLab hosts, not `edge.forgecdn.net` or
  `git.tysontheember.dev`; therefore the pinned external URL still blocks
  Modrinth publication.

### Exact source and component mapping

- **TMRV fork (`TysonTheEmber/TMRV`):** cloned tag `release/0.9.4` =
  commit `9b5610c960d47fb465cc26c158553e1c99da8821` (`chore(release): 0.9.4`,
  2026-11-13); `stonecutter_version = 0.9.4`. README states it is a modified
  version of original TMRV by Nolij/Craftoria, "not made or endorsed by the
  original authors", with changes in git history; license is OSL-3.0
  (`LICENSE` SHA-256 `be4741d8…` matches JAR `LICENSE_toomanyrecipeviewers`).
  Repo has 88 Java sources (84 `src/main/java` TMRV/mixin/plugin + 4
  `jei-api` stubs); 132 of 133 TMRV class entries map to those sources; the
  remaining `TooManyRecipeViewersConstants` is build-generated.
- **JEI 19.70.0.469:** `versions/21.1-neoforge/gradle.properties` pins
  `jei_version = 19.70.0.469`. `jei-api/build.gradle.kts` pulls five JEI Maven
  artifacts (`common-api`, `neoforge-api`, `common`, `lib`, `neoforge`) and
  shades selected `mezz/jei/**` classes and `assets/jei/**` (114 entries) plus
  loader platform sources. JAR contains **588 `mezz/jei` classes; all 588 names
  exist in the JEI 19.70.0.469 artifacts** (0 missing; source/binary artifacts
  and all five sources jars are available at `maven.blamejared.com`). Byte
  equality is 0 because TMRV runs its remap/stonecutter pipeline and keeps local
  variable names (changelog 0.9.4); mapping is name/source-complete.
  `LICENSE_jei` is MIT (Copyright 2014-2015 mezz), SHA-256 `108c93a9…`,
  byte-identical to `jei-api/src/main/resources/LICENSE_jei` and included in
  the JAR.
- **EMI:** pinned source property `emi_version = 1.1.24+1.21.1`; README states
  some code was copied from EMI in compliance with its license; JAR and source
  carry `LICENSE_emi` (MIT, Copyright 2022 Emi, SHA-256 `4623d743…`). TMRV
  README states all modifications are under OSL-3.0.
- **LibNolij 0.6.0-dev.2 / ZSON 0.6.0-dev.4:** shaded and relocated into
  `dev/nolij/toomanyrecipeviewers/libnolij/` (17 classes) and
  `dev/nolij/toomanyrecipeviewers/zson/` (3 classes). Source tags exist at
  `Nolij/LibNolij` `release/0.6.0-dev.2` (commit `d429740d…`) and
  `Nolij/ZSON` `release/0.6.0-dev.4` (commit `de6e6625…`), both OSL-3.0;
  their LICENSE hashes `be4741d8…` match the JAR's identical OSL texts
  `LICENSE_libnolij` and `LICENSE_zson`.
- **MezzConfig 0.5.12:** nested JAR
  `META-INF/jarjar/mezz_config-1.21.1-neoforge-0.5.12.jar` (SHA-256
  `d6140c4f…`); metadata/license MIT (Copyright 2026 mezz), embeds
  `LICENSE-MezzConfig`, `LICENSE-DeduplicatingRunner`, `LICENSE-FileWatcher`;
  binary and sources jars for 0.5.12 available at `maven.blamejared.com`.
- Total JAR classes: 741 = 588 JEI + 133 TMRV + 17 LibNolij + 3 ZSON; plus
  114 `assets/jei` entries, `LICENSE_*` notices, javadoc/resources and nested
  MezzConfig.

### Rights and hosting disposition

- All component notices and source references are identified and retained in
  the JAR/repo; JEI/EMI/MezzConfig MIT notices permit reuse with preserved
  notices, and LibNolij/ZSON/TMRV OSL-3.0 have public exact source tags
  (TMRV fork source on Forgejo; original Nolij repo GitHub). This resolves the
  source-mapping and license/notice inventory, but publication/distribution
  still requires an owner/channel decision, especially because the JAR is a
  third-party fork not made/endorsed by the original TMRV authors and because
  the current external URL host is not accepted by Modrinth uploads.
- Options for owner decision (no action taken, no upstream contact authorized):
  1. Keep pinned 0.9.4 private-only for private/dev builds (current state).
  2. Authorize requesting the maintainer (TysonTheEmber) or original author to
     publish 0.9.4 on Modrinth or a whitelisted GitHub release.
  3. Trial Modrinth-hosted TMRV **0.9.0** (`pEhG9g9P`) for compatibility with
     JEI 19.70.0.469/EMI/JEI plugins; 0.9.4 fixes (e.g. Confluence/local-var
     mixin preservation) would be lost.
  4. Publish an unmodified 0.9.4 copy on a whitelisted host (GitHub) with OSL
     source/notice compliance, subject to owner rights/channel review; the
     current policy forbids off-platform sharing/bundled public ZIPs without
     clarification.
  5. Use CurseForge's own existing-system reference for a future CurseForge
     listing (owner target remains Modrinth first; needs separate channel
     assessment).

<a id="w15-synthetic-player-blocker-2026-12-18"></a>
## W-15 synthetic-player blocker — 2026-12-18

Status: bounded negative method result; **no valid 10–15-player headroom
evidence was produced**. The test copy remains local under
`/var/opencode-tmp/w15-20261218/` and is stopped. Receipt:
`/var/opencode-tmp/receipt-w15-synth.md`.

### What was tried

- Extracted the current server ZIP into a fresh 6 GB test copy
  (`-Xms6G -Xmx6G -XX:-UseBASE64Intrinsics`, test-only `online-mode=false`,
  `white-list=false`, `enforce-secure-profile=false`, `max-players=15`) and
  installed `mineflayer@4.39.1` / `minecraft-protocol@1.68.0` bots (up to 14)
  with a runner that boots, holds, samples RSS/heap/host availability, saves
  and stops.
- Run 1 (14 bots): fresh boot `Done (42.910s)`, but NeoForge rejected every
  vanilla client with
  `neoforge.network.negotiation.failure.vanilla.client.not_supported`
  (`multiplayer.disconnect.incompatible`); no bot joined and the runner had
  to terminate.
- Runs 2–6 used a **test-only** `w15test.jar` mixin harness in the extracted
  copy (never in pack inputs or archives) to bypass NeoForge vanilla-client
  negotiation and custom configuration tasks, then finally to set the
  connection type to `OTHER`:
  - Runs 2–4: vanilla bots reached configuration but timed out or stalled
    because NeoForge/modded configuration tasks cannot be sent to a client with
    no payload setup.
  - Runs 5–6: skipping custom configuration tasks let a bot log in
    (`W15Bot02 logged in with entity id 1830`), but the server then failed
    `Couldn't place player in world` on unconditional mod payloads
    (`sable:udp_activation`, `accessories:main`, `kubejs:sync_server_data`),
    kicked with `Incompatible client! Please use NeoForge 21.1.266`, and in
    run 6 crashed the test copy (`Server tick took 180.00 seconds` watchdog)
    after the rejected join. Runs 2–5 exited cleanly; all produced
    `ready=0`.

### Conclusion and bounds

- Vanilla `mineflayer` bots are not compatible with this NeoForge 21.1.266
  pack; making them work would require implementing NeoForge's modded
  negotiation/configuration protocol or shipping test-only server behavior
  changes, and even then would not exercise client mods, voice chat, or real
  network/player behavior. That path is not valid W-15 evidence.
- W-15 remains open for real NeoForge client load (10–15 clients) on the
  workstation/LAN setup; the existing zero-player 6 GB evidence and the
  `-Xmx8G` server template remain unchanged.

<a id="w69-sodium-config-audit-2026-12-18"></a>
## W-69 Sodium config rewrite audit — 2026-12-18

Status: static investigation complete; no pack change. Pinned Sodium
`0.8.15+mc1.21.1` (`sodium-neoforge-0.8.15+mc1.21.1.jar`, SHA-256
`2cb5842101f43d21ebeaa03dc0cf3cd5c88e3893306d00431f276ddfa599bb9a`)
unconditionally rewrites `config/sodium-options.json` during client
initialization. Receipt: `/var/opencode-tmp/receipt-w69-sodium.md`.

### Findings

- `SodiumClientMod.onInitialization` calls `SodiumOptions.loadFromDisk`,
  which parses an existing `sodium-options.json` (or builds defaults), then
  calls `SodiumOptions.writeToDisk(options)` on the success path even when the
  file already existed. `writeToDisk` serializes the whole options tree with
  pretty-printing via Gson and writes it with `FileUtil.writeTextRobustly`.
  A shipped override would therefore be reformatted/re-serialized on every
  client launch (and fingerprint changes can also flip notification fields and
  rewrite it).
- `sodium-mixins.properties` is different: `MixinConfig.load` writes the
  default file only when it is absent; an existing file is loaded as
  `Properties` and not rewritten.
- Decision: do not ship a `sodium-options.json` override; keep Sodium's own
  defaults. The rewrite is a file-formatting/mtime nit, not a reason to pin
  an override that the mod itself rewrites at startup.

<a id="w11-sable-collision-upstream-audit-2026-12-18"></a>
## W-11 Sable collision stall source/upstream audit — 2026-12-18

Status: static isolation/upstream review complete; live raid reproduction
remains open. No pack/config change made. Receipt:
`/var/opencode-tmp/receipt-w11-upstream.md`.

### What the crash stack and bytecode show

- The 2026-12-16 watchdog crash (`crash1.txt`) has the Server thread RUNNABLE
  inside `SubLevelEntityCollision.collide(SubLevelEntityCollision.java:270)`
  inside Sable 2.0.6 (`sable-neoforge-1.21.1-2.0.6.jar`, SHA-256
  `9c199157843bf953a47dff625fc5bb41c01a90538d35ad18e6996bbcb8a617c2`), called
  from `ItemEntity.tick -> Entity.move -> sable$collideRedirect`. Line 270 is
  the per-block `LevelAccelerator.getBlockState` call in the four-substep
  collision loop over `BlockPos.betweenClosed(localBounds min/max)`.
- The pinned Sable bytecode guards only `localBounds.volume() > 500^3`
  (`125,000,000` blocks), logging `Enormous local sub-level collision bounds,
  quitting.` and continuing without resolving the existing motion. That guard
  is far above the size of any normal collision pass, so a pose-jump union
  under the threshold can still walk millions of block positions four times
  per entity per tick.
- LocoNautics 0.1.4BETA wraps every `getBlockState` call in this loop with
  `SubLevelEntityCollisionCutMixin` -> `PortalCutLookup.hidden` ->
  `PortalColliders.hiddenAt`. When `PortalColliders.APPLIED` is empty,
  `hiddenAt` returns immediately (a cheap map-empty check); it becomes a
  per-block loop over cuts only when a portal cut is applied. It is not
  established as the cause; the Sable block-walk itself is the stall path.
- The Lookout raid existed at crash time (spawned 05:30:02, normal tick logs
  through 05:33:01, watchdog at 05:36:15; player session died at 05:27:20 and
  the ship was patrolling near the player/grave area), but the exact triggering
  entity/motion/pose delta was not captured.

### Upstream disposition (as of 2026-12-18)

- Sable **2.0.6+mc1.21.1** (2026-10-03) is still the latest 1.21.1 NeoForge
  release; LocoNautics 0.1.4BETA and Hostile Skies 0.3.0 are also latest.
- Open Sable PR **#1685** ("fix: don't publish the motion of an abandoned
  sub-level collision pass") documents the same oversized-collision guard:
  when the union of previous/current pose boxes is abandoned, the unresolved
  motion is returned to vanilla `Entity.collide`, producing an effectively
  unbounded collision sweep; the PR proposes narrowing the union and zeroing
  the abandoned motion. It is open and not merged (`mergeable_state
  unstable`).
- Related open Sable reports: #1629 (watchdog in `Entity.collide` near a moving
  structure), #1272 (`LevelAccelerator.grabChunkFast` synchronous chunk
  generation on the server thread), #1375 (watchdog in `Level.getChunk` during
  terrain generation with sub-levels), #601 (sublevel-empty tick CPU overhead)
  and #1655 (item collision shape ignored on sub-levels). None has a released
  fix.
- No local Sable patch is appropriate here (PolyForm Shield license; W-59
  already records no redistributed patch), and no upstream contact/report is
  authorized (owner decision 2026-12-18). Owner-gated content options if raids
  prove unstable in playtests: `hostile_skies-common.toml`
  `general.enableRaidSpawns=false` (disables automatic raid spawns) and/or
  `departure.enableExplosions=false` (clean departure without debris), or
  wait for a Sable release containing the collision fix. No config change was
  applied without a live reproduction/owner decision; W-11 remains open for a
  controlled raid reproduction with a NeoForge client.

<a id="batch-mod-updates-2026-12-18"></a>
## Batch mod updates: release/beta pins + Just Enough Resources (2026-12-18)

Status: applied and dedicated-boot verified; no client join was run on the
agent machine. User requested all release and beta updates from the
2026-12-18 availability table plus Just Enough Resources (whose newest build is
alpha). Final update count: **34 pins** = 31 Modrinth lock projects + 2
CurseForge external pins + 1 GitHub external pin. Receipt:
`/var/opencode-tmp/receipt-modupd.md`; staged external file hashes:
`/var/opencode-tmp/receipt-modupd-artifacts.md`.

### Pin changes

- **Modrinth (31 lock projects):** AmbientSounds 6.4.0, Asphodel API 1.4.5,
  Autochef's Delight 2.1.1 (beta), AzureLib 3.2.12, Collective 9.3,
  Create Aeronautics: AMBUSH 1.1.10-hotfix, Create Train Parts 0.7.1,
  Create: Deployer API 1.3.0, CreativeCore 2.13.59, Fast Paintings 1.3.2,
  FastLeafDecay 2.2.0, Field Guide 1.27.5, Fresh Animations: Extensions
  1.10.3, Fusion 1.3.18, JAOPCA 5.0.17.27, Jade 15.11.0 (beta), Just Enough
  Resources 1.6.0.66
  (alpha, explicit user request), LittleTiles 1.6.0-pre247 (beta), MezzConfig
  0.7.5 (beta), Modonomicon 1.123.4, MossyLib 2.2.0, NexusLib 1.2.3, Separate
  Sable Render Distance 2.1.1, Sophisticated Core 1.5.51.2541, Sophisticated
  JEI Index 1.2.5 (beta), Sophisticated Storage 1.6.30.2280,
  SuperMartijn642's Core Lib 1.1.29, Supplementaries 4.1.7, Trash Cans 1.1.3,
  [ETF] Entity Texture Features 7.2.10, and [Let's Do] Foundation 1.1.1.
  Exact old/new file names, file IDs, SHA-512s and dates are in the lock diff
  and receipt. Lock `required_dependencies` were refreshed from each new
  Modrinth version (no missing required project was introduced).
- **CurseForge external pins (2):** Boids `boids-1.21.1-NeoForge-2.0.0.jar`
  → `boids-1.21.1-NeoForge-2.0.1.jar` (CF 10419380, 72,170 bytes, SHA-512
  `33f9a103…dc667d`); Cosmonautics: Planetary Expansion
  `1.0.5.1` → `1.0.5.2` (CF 10320650, beta, 7,270,210 bytes, SHA-512
  `ffbe1f45…c5a04`). Exact publisher files staged in
  `run/candidate-intake/artifacts/`.
- **GitHub external pin (1):** Create Engines `v2.9.1` → `v2.9.2`
  (`create_engines-2.9.2-1.21.1.jar`, 4,910,871 bytes, SHA-512
  `fb5ef857…d3b82`, GitHub asset SHA-256 matched); staged in
  `run/candidate-intake/artifacts/`.
- Registry CSVs regenerated (`research/mod-registry.csv` / `research/pack-mods.csv`,
  794 registry / 633 pack rows); `build_mod_registry.py` gained the new
  Planetary Expansion filename keys and identity preservation while its
  `project_id` remains the previously recorded `149`. External and generator
  copies stayed in sync.

### Holds and rolled-back update

- **Create: Armored Constructs 1.05-prerelease-2.19 (beta) held at 1.0.0.**
  The first build with the beta reached dedicated `Done` and stopped cleanly,
  but fresh and restart logs added 32 `Parsing error loading recipe arcon:...`
  lines (16 unique recipes failed: unknown registry key
  `neoforge:fluid_ingredient_type: arcon:material` for nickel/tungsten recipes,
  plus Still/Unified error lines). That is a real recipe-load regression, so
  the beta was reverted to the pinned 1.0.0 release and the pair/ZIP rebuilt;
  the failed-beta attempt is preserved locally at
  `/var/opencode-tmp/modupd-20261218/` as negative evidence.
- **Create: Manned Cannons, An Ambush Addon held at 0.1.5** (W-43): 2.0.1
  remains the known failed-boot version (optional `openpartiesandclaims`
  range `<0.33` vs installed 0.34.1), so it was not upgraded.
- Remaining alpha-only updates not requested (AsyncParticles, Create: Bits 'n'
  Tracks CE, Create: CC Better Recipes) were left unchanged.

### Build and boot verification

Final artifacts under `/var/opencode-tmp/modupd-final-20261218/`:

- `client.mrpack` — 38,775,959 bytes, SHA-256
  `32ce6524d85c945e5b3048874c3630dec7dc90c038ad3b83b117367cde27857a`
- `server.mrpack` — 38,748,825 bytes, SHA-256
  `b6724671f740a2ebd8ee33590fe83ce2feda986c969cef0fcbb2e2bb8961ad8e`
  (582 files)
- `server.zip` — 1,674,291,060 bytes, SHA-256
  `51c50dd69caa21f8cea69a5397f96a50c059d98e09277d83b6e0b42f65f58add`
  (586 server mods, 1,144 entries)

Fresh extracted dedicated boot: `Done (61.455s)` at 2026-12-18T20:49:37Z,
Tailcraft ready, save-all + stop, exit 0, chunks saved. Restart boot:
`Done (31.944s)` at 20:52:51Z, Tailcraft ready, save-all + stop, exit 0, chunks
saved. Each boot had 25 DFC compiles, 0 recipe parse errors, 0 failed-start or
mandatory-dependency errors, 0 Every Compat/Spelunkery/loot/Continuum errors,
and no `Can't keep up!` lines. Log error triage vs the W-74 baseline differs
only in known classloading noise (Sophisticated Core's client-only
dist-cleaner target class name changed, the pre-existing `highlight` path
warning, and MixinHelper field warnings). `tools/check.py --self-test` and the
full fence passed before commit.

<!-- added 2026-12-18: W-80 config audit follow-up fixes -->

<a id="config-audit-fixes-2026-12-18"></a>
## Config audit follow-up fixes — 2026-12-18

Applied the deliberate-config audit dispositions (audit workbook:
`analysis/config-audit/`). Changes were made to tracked references, the private
Pakku mirror (`/var/opencode-tmp/diorama-20261215/private`) and
`pakku/full-source/overrides.sha256`, then the pair/ZIP was rebuilt and booted.

- **Thaumaturge:** `overrides/config/thaumaturge-common.toml`
  `world.taintedLandsStartingFlux` restored 1.0 → 0.35 (pinned 1.1.1 default
  per the file's own `# Default:` comment and `javap`; the 1.0 value was the
  1.1.0 default and leaked through the 1.1.1 update).
- **Create: Connected:** `overrides/config/create_connected-common.toml`
  keeps the three undocumented genesis toggles disabled per owner direction
  (2026-12-18 follow-up): `features.empty_fan_catalyst`,
  `features.redstone_link_wildcard` and `features.six_way_gearbox` remain
  `false` vs pinned 1.3.4 `CFeatures` defaults `true` (the initial audit-fix
  restoration to `true` was reversed on the owner's explicit request; original
  rationale is still unrecorded, so this is now the recorded decision). The
  documented copycat disables (9 features + `feature_categories.copycats`) remain.
- **spark:** removed the inert `useOsTmpDir` key from
  `overrides/config/spark/config.json` (pinned 1.10.124 reads only the JVM
  system property). Added `-Dspark.useOsTmpDir=true` to `USER_JVM_ARGS` in
  `tools/build-server-zip.py` for dedicated servers, and bumped `mineaero-core`
  to **0.1.3** (`MineaeroCore` constructor) to call
  `System.setProperty("spark.useOsTmpDir", "true")` during mod construction so
  the property also ships to client JVMs without launcher args (mod
  construction runs before spark's `FMLClientSetupEvent` /
  `ServerAboutToStartEvent` platform init). A KubeJS startup-script attempt was
  rejected because KubeJS's class filter blocks `java.lang.System`; the
  first-party core mod is the supported pack-side route. Embedded JAR pin,
  vendor/private copies, `export-pins.json`, `overrides.sha256`, notice and
  `mineaero-core/README.md` updated for 0.1.3 (SHA-256
  `224f70be09c8923ddfa4699dbcf70e81b9d7aed52f60758a33fc2afccec14281`).
- **ModernFix:** replaced the stale 5.27.27 option header in
  `overrides/config/modernfix-mixins.properties` with the pinned 5.28.0
  generated file (93 options), retaining the two true overrides
  (`dynamic_resources`, `faster_item_rendering`).
- **Removed dead override:** `overrides/config/everycomp-hazardous.toml`
  contained only pinned 2.11.64 defaults after the Rechiseled purge; removed
  from tracked overrides, private mirror and `overrides.sha256`.
- **Documented retained deviations:** Quark `tweaks.Double Door Opening` (+ its
  two options) stays false because the in-pack Serilum Double Doors mod
  (research/pack-mods.csv row 295) provides the same behavior; Tectonic
  `global_terrain.elevation_boost=0.05` (default 0.0) stays as deliberate
  mountain terrain tuning; KubeJS `auth=""` stays deliberately empty/fail-closed
  while `enabled=false` because the pinned `WebServerProperties.load()` would
  otherwise generate and rewrite a random token on every load (if the editor
  server is enabled, set a chosen token).
- **Owner confirmations (2026-12-18 follow-up):** keep `side-overrides/client/options.txt` `guiScale:3` for clients; keep ModernFix `mixin.perf.faster_item_rendering=true` on.
- **Doc/notice corrections:** `licenses/OVERRIDE-NOTICES.md` updated Create:
  Connected 1.3.3 → 1.3.4 references/source tag and loot-table JAR hash,
  Sparse Structures removed-spread-factor claim, Tectonic rationale, KubeJS
  auth rationale, and override counts (`432` overrides, `457` sha entries;
  `34` direct config files). `research/distribution.md` counts/client-reference
  row/notice hash updated; `research/power-balance.md#config-audit-2026-12-13`
  superseded note added; `docs/work-order.md` W-20 title/body corrected and
  W-80 added; `research/aeronautics-physics.csv` coaxial rotor values corrected
  to 60.98 / 85.18; `CHANGELOG.md` entry added.

### Verification

- `python3 tools/validate-pack.py`: `export pins and override checksums valid`;
  private mirror checked with `sha256sum --check --strict` after copying the
  changed files and removing `everycomp-hazardous.toml`.
- `tools/check.py --self-test` and the full fence passed (Ruff 0.17.5, export
  pins/checksums, CSV schemas, Pakku metadata, 70 unit tests).
- Pair/ZIP rebuilt from private inputs under `tools/heavy-jvm.py`:
  - `pair/client.mrpack` 38,776,364 bytes — SHA-256
    `6d3b5a4112e47228fbdcddef3475f1e7f45e999d1b59d84fa986f1c01858d3c8`
  - `pair/server.mrpack` 38,749,230 bytes — SHA-256
    `ad901b9aba2e9faa6af29efef88c09276320371340d6458f633bc2539afba137`
  - `server.zip` 1,680,178,081 bytes — SHA-256
    `9e00548ebd5d12d6e9bcd52c8d48f5d397e1dfb4b81a4dac6be2500423b6dd0f`
    (586 server mods, 1,144 entries, 1,680.2 MB); artifacts retained at
    `/var/opencode-tmp/cfgfix5-20261218/`.
- Fresh extracted `server.zip` (isolated test copy, EULA accepted by the
  agent, Java 21, `-Xmx8G`, host voicechat port 24455 because an unrelated
  long-running server holds UDP 24454): `Done (87.031s)`, `Saved the game`,
  clean `Stopping server`, exit 0. Restart boot on the same directory with
  Java 25: `Done (29.667s)`, saved, clean stop, exit 0; world `level.dat`
  persisted. A first restart attempt while another dedicated-server boot ran
  concurrently failed at mod construction with an EveryCompat
  `ConcurrentModificationException` (`forAllModules`); an immediate retry on
  the same directory passed cleanly (tracked as W-82, no config link). Both
  final logs had 0 failed-start, 0 missing mandatory dependencies, 0 recipe
  parse errors, 0 server-tick exceptions, one `Can't keep up` warning during
  settle/save, and the `mineaero_core` log line
  `Mineaero Core loaded (spark.useOsTmpDir=true, structure distance gradient scaffold)`.
- Packed configs verified after both boots: `config/thaumaturge-common.toml`,
  `config/create_connected-common.toml` (`empty_fan_catalyst`, `redstone_link_wildcard`, `six_way_gearbox`, `copycats` all `false`), `config/spark/config.json`,
  `config/modernfix-mixins.properties`, `kubejs/config/web_server.json`,
  `mods/mineaero_core-0.1.3.jar` and `user_jvm_args.txt` are byte-identical
  between the ZIP and the persisted server copy; `everycomp-hazardous.toml` is
  absent from the ZIP and generated at the 2.11.64 defaults on boot; the
  failed KubeJS startup-script attempt is absent from the ZIP;
  `user_jvm_args.txt` contains `-Dspark.useOsTmpDir=true`. Receipt:
  `/var/opencode-tmp/cfgfix5-20261218/receipt-configfix.md`.
- Client construction/in-world verification was not run; W-07/W-49 client
  smoke remains the open check for the client-side config effects (owner
  confirmations recorded above for `options.txt` `guiScale:3` and ModernFix
  `faster_item_rendering=true`).

<!-- added 2026-12-18: W-81 Arcon beta recipe fix + Manned Cannons retry -->

<a id="w81-arcon-au-2026-12-18"></a>
## Arcon beta recipe fix and Manned Cannons retry — 2026-12-18

Status: root cause identified and a pack-side recipe-ignore workaround verified;
Create: Armored Constructs 1.05-prerelease-2.19 re-enabled with the override,
and the Manned Cannons 2.0.1 retry reconfirmed the existing pre-load failure.
Local evidence is under `/var/opencode-tmp/w11/` (outside Git).

### Manned Cannons 2.0.1 retry (W-43)

Freshly extracted final pack copy (`modupd-final-20261218/server.zip`),
`manned_cannons-0.1.5.jar` replaced by the exact Modrinth 2.0.1 JAR
(404,395 bytes, SHA-512
`d48b94f4e5b0fd33b36180e7c66db9094bbdd9e21a2d8a0340b91cfb93981bf9494f651541be99c3672b3e1b11683b991d3c7f680e5166884fd128c06af03bbc`).
Dedicated boot failed pre-load in 15.0 s:

```text
Mod ID: 'openpartiesandclaims', Requested by: 'manned_cannons', Expected range: '[0.32.7,0.33)', Actual version: '0.34.1'
Error during pre-loading phase: Mod manned_cannons only supports openpartiesandclaims 0.32.7 or above, and below 0.33
Currently, openpartiesandclaims is 0.34.1
```

Log: `/var/opencode-tmp/w11/manned-boot.log`; summary
`/var/opencode-tmp/w11/manned-boot.summary`. Static check of 2.0.1's
`OpenPartyDiplomacy` shows it calls `ServerConfig.partiesEnabled`,
`OpenPACServerAPI.get`, `OpenPACServerAPI.getPartyManager`,
`IPartyManagerAPI.getPartyByMember`, `IServerPartyAPI.getId` and
`IServerPartyAPI.isAlly`, all present in installed OPAC 0.34.1; the blocker is
the loader-enforced optional version range, not a missing API. No metadata
patch or OPAC downgrade was applied, so the pack stays on Manned Cannons 0.1.5.

### Create: Armored Constructs beta recipe failures

The beta JAR (`arcon-1.05-prerelease-2.19.jar`, 7,647,013 bytes, SHA-512
`b8d9eeccb2528d490e14afa66871762394242c1bebd5034456ee6e166d71327a73751911b9efc4c65e737ab0272d2850750db455bf21137b1a0da408ee8a73ee`)
registers a custom ingredient type `arcon:material` through
`MaterialCompatibilityRegistry.register` (`DeferredRegister` on
`NeoForgeRegistries.Keys.INGREDIENT_TYPES`). Its `MaterialIngredient.CODEC`
requires the `item` key; the ingredient JSON also carries `tag` and
`processing`. Of the 58 Arcon recipes using `arcon:material`, only 16 failed,
and they are exactly the 16 listed by AlmostUnified as unified recipes that
threw exceptions.

Root cause in pinned AlmostUnified 1.21.1-1.4.2:
`UnificationHelperImpl.handleCustomIngredientUnification` returns `null` for an
unregistered custom type, so the generic input path runs `unifyInputItem`. For
an item in a unified tag it removes the `item` key and writes the unified `tag`
(`JsonObject.remove("item")`); that is valid for vanilla tag ingredients but
invalid for `arcon:material`, whose codec then reports
`No key item in MapLike[...]`. For Create processing recipes the parser's
first fluid-ingredient branch also reports
`Unknown registry key ... fluid_ingredient_type: arcon:material`. The affected
recipes use Arcon nickel/tungsten/aluminum/coke items that are unified with
other mods; single-provider Arcon materials are untouched.

Workaround: `config/almostunified/unification/materials.json` keeps the
generated schema/defaults and lists the 16 recipe IDs in `ignored_recipe_ids`.
`UnificationConfig.shouldIncludeRecipeId` full-matches those patterns and
returns false, so `RecipeTransformer.unifyRecipe` skips that config and leaves
the original recipe JSON (with both `item` and `tag`) intact. Verified on a
temp server copy with the beta JAR plus this config only:

- Fresh boot: `Loaded 35168 recipes` (vs 35152 in the failed-beta boot; +16
  restored), 0 `Parsing error loading recipe arcon:...` lines, no AlmostUnified
  `threw exceptions` list, `Done (63.879s)`, saved, clean stop, exit 0.
- Restart boot (Java 25): `Loaded 35169 recipes`, 0 arcon parse errors,
  `Done (29.221s)`, saved, clean stop, exit 0. The override file persisted
  unchanged after both boots.

Logs: `/var/opencode-tmp/w11/arcon-au-fresh.log`,
`/var/opencode-tmp/w11/arcon-au-restart.log`; summaries with the same stem.
The override is shipped in the tracked override tree, private mirror and
`overrides.sha256`, and the lock project is pinned to the beta.

### Final snapshot verification

The re-enabled beta, override, lock pin and registry CSV rows were built from
the private mirror (`/var/opencode-tmp/w11/private`) under `tools/heavy-jvm.py`:

- `client.mrpack` — 38,776,284 bytes, SHA-256
  `2c67edcfc17b3c9c3ec8227cbbfefb6f39c7ded8d83df3e04574d6cb5465bc1b`
- `server.mrpack` — 38,749,150 bytes, SHA-256
  `5a873081769e8db2c87ce35026340b6d168f927e4a9ccf72d7f6903b736c9891`
- `server.zip` — 1,680,178,001 bytes, SHA-256
  `f4e7a5ab11f1c654ff7e58ebca2884be8ffecc3f95c4e52f6a619e7c00fda2d9`
  (586 server mods, 1,144 entries); artifacts under `/var/opencode-tmp/w11/`.

Fresh extracted `server.zip` dedicated boot (Java 21, eula accepted for the
local test copy, voicechat port 24458): `Loaded 35168 recipes`,
`Done (49.028s)`, Tailcraft ready, saved, clean stop, exit 0; 0 recipe parse
errors, 0 arcon errors, 0 failed-start/mandatory-dependency errors. Restart
boot on the same directory (Java 25): `Loaded 35169 recipes`,
`Done (29.595s)`, Tailcraft ready, saved, clean stop, exit 0; 0 recipe parse
errors. Logs `/var/opencode-tmp/w11/final-fresh.log` and
`/var/opencode-tmp/w11/final-restart.log`; config persisted with all 16
ignored recipe IDs. `tools/check.py --self-test` and the full fence passed
before commit.

<!-- added 2026-12-18: W-83 Create: Lightworks 1.3.0 external pin -->
<a id="createlightworks-add-2026-12-18"></a>
## Create: Lightworks 1.3.0 added (W-83, 2026-12-18)

Status: owner requested adding https://github.com/Goldsk1n/CreateLightworks to
the pack. Added as a BOTH-side CurseForge external pin and verified at the
archive and dedicated-server level; client rendering, shader and in-flight
vehicle-lighting behavior remain for W-07.

### Pin and compatibility

- Pinned publisher artifact: `createlightworks-neoforge-1.21.1-1.3.0.jar` from
  CurseForge file `10255271` (`edge.forgecdn.net/files/10255/271/...`), project
  `1785136` (`create-lightworks`), 777,290 bytes, SHA-1
  `0e0d196a15759468c2be1982efbd2663f7c3bf57`, SHA-512
  `471f59efbada3d091cffb4ccde2b9343b02e5d7b189efeda52fcac20015fc87aba5d5546213b9a5af68e15ee81f720dd074d1617373113ba8864c8dbf1055916`,
  SHA-256 `fa2c15420c82a3119712bc5175e884ba6bfb2f9f610aace1e2f790cf690425c1`.
  Exact bytes staged at
  `run/candidate-intake/artifacts/createlightworks-neoforge-1.21.1-1.3.0.jar`.
  No Modrinth listing was found (`api.modrinth.com` search for CreateLightworks
  and lightworks returned 0 hits on 2026-12-18); upstream tag `v1.3.0` is
  commit `fe36ddc4`, the current source HEAD.
- Metadata: `modId = lightworks`, `version = 1.3.0`, license
  `PolyForm-Shield-1.0.0` with `LICENSE_lightworks` carrying the `Required
  Notice: Copyright (c) 2026 GoldskinMC` and additional modpack/server/add-on
  permissions; display URL points to the CurseForge project. Required
  dependencies: `neoforge [21.1.125,)`, `minecraft [1.21.1]`, `create
  [6.0.0,6.1.0)` all BOTH. Optional: `sable [1.0.4,)` BOTH, `curios [9,)`
  BOTH, `lambdynlights [4,)` CLIENT, `sodiumdynamiclights [1.0,)` CLIENT. Pack
  runtime is NeoForge 21.1.266 and Create 6.0.10, satisfying all ranges.
- Bundled jar-in-jar: `META-INF/jarjar/sable-companion-common-1.21.1-1.4.2.jar`
  declared with range `[1.4.2,)`; Sable 2.0.6 declares its own Companion
  `[1.6.0,)`. Boot resolved `sable-companion-common-1.21.1-1.6.0.jar` from
  `create_train_parts-0.7.1-1.21.1-6.0.10-281.jar` (1.6.0 satisfies both), so
  no downgrade occurred.
- Content: functional Create lighting (searchlight, floodlight, pan-tilt head,
  rotating beacon, warning/head/tail/brake/edge lights, focusing lens,
  flashlight/headlamp, beam sensor) that keeps working on Create contraptions,
  trains and Sable/Aeronautics vehicles; fixed lights place server-side
  invisible light blocks, moving lights use the client's world or optional
  LambDynamicLights/Sodium Dynamic Lights. Includes optional compat classes for
  Sable, Curios, Create: Radars, EntityCulling, Copycats+ and Iris shaders.
  Pack has Sable 2.0.6, Curios 9.6.1, Create: Radars 5.1.3, EntityCulling
  1.12.3, Copycats+ and Sodium 0.8.15 / Iris 1.8.14; LambDynamicLights and
  Sodium Dynamic Lights are not installed, and Create: Dynamic Lights (mutually
  exclusive with LambDynamicLights per upstream README) is not installed.
- Upstream issues checked 2026-12-18: #5 (open) reports dark areas under Bliss
  shaders with floodfill; maintainer says 1.3.0 fixed the dark areas and asks
  Bliss to add `lightworks:beam_light`; Bliss is not the pack's default shader
  and shaders stay optional/off by default, so this is informational for W-07
  shader testing. #2 (Create: Sky clouds over beams) and #3 (Create:
  Atmospherics waves over beams) were fixed in 1.2.0 and neither mod is in the
  pack. No open report contradicts the pinned setup.

### Pack changes and artifacts

- Added external pin `mods/createlightworks-neoforge-1.21.1-1.3.0.jar` with
  `side: BOTH` to `pakku/full-source/export-pins.json` (external refs 63 → 64;
  lock projects unchanged at 567).
- Updated `research/candidate-trials/build_mod_registry.py` (`CAT_OVERRIDE`,
  `EXTERNAL_IDENTITY`, `DIRECT_FILES`) and regenerated CSVs: registry rows
  795 → 796, pack rows 634 → 635; no missing or extra pack files; removed rows
  unchanged at 78. (This snapshot also contains the prior uncommitted More
  Mouse Tweaks 1.1.1 client-side add, committed separately as `1ba1145`.)
- Rebuilt artifact set `/var/opencode-tmp/lightworks-20261219/` (Pakku 1.5.0,
  Java 25; server ZIP builder with Java 21; both under `tools/heavy-jvm.py`):
  - `pair/client.mrpack` — 38,777,273 bytes, SHA-256
    `4947daba1657be2a515a946ff90de3e53ed6006e28257124de03658b859300ed`
    (631 files; Lightworks with `client: required`, `server: unsupported`,
    SHA-512/size matching the staged JAR).
  - `pair/server.mrpack` — 38,749,676 bytes, SHA-256
    `efc1309da8f43f890ef358cdcea3ed554557fac8d2a778928225b3a12cbbbfd9`
    (583 files; Lightworks with `client: unsupported`, `server: required`).
  - `server.zip` — 1,680,955,541 bytes (587 server mods, 1,145 entries),
    SHA-256 `0aa3e9bc4cc886a64a7280236fb37fc724ec1247e4a93f258c57d55e397aa3a0`;
    contains `mods/createlightworks-neoforge-1.21.1-1.3.0.jar` at the pinned
    SHA-512/size.

### Verification

- Fresh extracted `server.zip` (`/var/opencode-tmp/lightworks-20261219/srv`,
  EULA accepted for the test copy, voicechat port 24458 in the test copy only
  because another host process held UDP 24454) under the shared heavy-JVM lock,
  Java 21, `-Xmx8G`: launch `2026-12-19T09:17:02Z` → `Done (61.101s)` at
  `09:20:05Z`; Tailcraft ready `09:20:12Z`; save-all flush + stop after a 20 s
  grace period; clean exit 0 at `09:20:40Z` (`stopping=yes`,
  `chunks_saved=yes`).
- Restart boot on the same directory: launch `09:21:00Z` → `Done (30.494s)`
  at `09:23:30Z`; Tailcraft ready `09:23:37Z`; clean exit 0 at `09:24:05Z`
  (`stopping=yes`, `chunks_saved=yes`).
- Both server logs: `Create: Lightworks 1.3.0 (lightworks)` in the mod list,
  `lightworks.mixins.json` present in the Mixin Helper audit (3 common mixins),
  0 Lightworks error/exception lines, 0 mandatory-dependency or mod-file
  failures, 25 density-function compiles each, no `cache/c2me-dfc`;
  `config/lightworks-server.toml` generated with pinned defaults
  (`serverLightBlocks = true`, `maxBeamRange = 64`, `lightsMeltSnow = false`).
- Mods Optimizer logs "Found no valid modId" for the Lightworks JAR alongside
  existing noise for other JARs (e.g. `highlight`, `mezz_config`); NeoForge's
  own discovery loads the mod and its metadata normally.
- Fence: `tools/check.py --self-test` and `tools/check.py` passed. Receipt:
  `/var/opencode-tmp/receipt-lightworks.md`.

### Unresolved

- Client join, rendering, shader (Complementary/Iris) and in-flight lighting on
  contraptions/vehicles were not tested; remains W-07 client work. No gameplay
  or performance verdict is claimed.
- Distribution gate remains blocked. The JAR's PolyForm Shield 1.0.0 licence
  explicitly permits modpack and server use and its `Required Notice` is
  carried unmodified inside the JAR; CurseForge's own modpack reference rules
  still apply to any public release (see `research/distribution.md`).

<a id="w84-swaps-2026-12-19"></a>
## W-84 terrain, blend and graphics swaps (2026-12-19)

Status: owner requested three swaps; applied as source changes, rebuilt pair/ZIP,
and verified by fresh + restart dedicated boots. Client rendering/join behavior
was not tested (W-07).

### Changes

- **Tectonic → Lithosphere:** removed Tectonic 3.0.28 (`lWDHr9jE`,
  `n4iyW7aB`, MIT, lock `SERVER`) from `pakku.json`/`pakku-lock.json` and
  removed the `overrides/config/tectonic.json` override and its
  `overrides.sha256` line. Added Lithosphere 1.9 (`iv9jp2k9`, `U5WCfdKO`,
  `lithosphere-1.9.jar`, 1,178,986 bytes, SHA-512
  `7dc6b4d03091c63dcaf238948120236c72c67167516ae0148c31d371e7d8776c6e62da5e6e8549397b20f78c39f8a4f4c77057eecf4bf135c1bf8da574b0444a`,
  SHA-1 `1197851f35c71bebf308afa6334ff2f523437d0c`, Modrinth release
  2026-11-10, license `LicenseRef-All-Rights-Reserved`, lock side `SERVER`,
  manifest side `BOTH` per the server-required convention). Its Modrinth
  version declares required dependency Lithostitched `XaDC71GB`; pack keeps
  Lithostitched 1.8.1 (`cZu4cHY3`). Staged JAR is
  `run/candidate-intake/artifacts/lithosphere-1.9.jar`. The mod is a
  multi-loader datapack wrapper (`mr_lithosphere` 1.9) that overrides
  `minecraft:worldgen/noise_settings/overworld.json` and
  `large_biomes.json` plus `lithosphere:*` density functions; its docs note
  incompatibility with worldgen datapacks that also change vanilla
  `noise_settings`. Terralith and the other kept biome/content mods load with
  it; no Tectonic-dependent pin existed.
- **Better Biome Reblend → Better Biome Blend:** removed Reblend 1.5.2
  (`Xh8hkQmD`, `HZlLCOct`; 2025-04-05) and added the newer Better Biome Blend
  1.21.1-1.4.1-neoforge (`Rs6c7WyL`, `qmc1SklW`,
  `betterbiomeblend-neoforge-1.21.1-1.4.1.jar`, 80,512 bytes, SHA-512
  `54e3a0d71fcc7daab447bec67726808694e08e8800efe7cd191cf1560dbcdcff06afff7aabf504dd14aa001d6c8f7aebc59313bd4ccdcd2c0276d6b64e009d98`,
  SHA-1 `8b182828d9014a85aef975ccd2f3929d029f5585`, release 2026-07-08,
  client-only with no required deps; jar metadata `license = "LGPL"`, Modrinth
  decision row 502 labels `Unlicense` — record the mismatch for the rights
  review). Staged at
  `run/candidate-intake/artifacts/betterbiomeblend-neoforge-1.21.1-1.4.1.jar`.
- **Iris + Complementary → Luxium:** owner confirmed the swap after being
  shown that Luxium's page says "NOT COMPATIBLE WITH OCULUS AND IRIS". Removed
  from lock/manifest: Iris 1.8.14-beta.1 (`YL57xq9U`), Complementary
  Reimagined r5.10.1 (`HVnmMxH1`, SHADER), Iris Bonk 0.1.5 (`28XrxART`),
  Euphoria Patcher 1.11.7 (`4H6sumDB`), Enhanced Celestials 2: Shader Support
  2.0.0.4 (`6cEnKtmZ`, hard-requires Iris), and Colorwheel 1.3.3 (`BzHgFoGz`,
  "Allows you to use Iris Shaders with Flywheel", hard-requires Iris). Added
  Luxium: Let there be light `2.8.6-pre-alpha` (`luxium`, CurseForge project
  `1463807`, file `9978520`, `luxium-neoforge-2.8.6-pre-alpha-1.21.1-fixfixfixfix.jar`,
  9,074,701 bytes, SHA-512
  `b1f70d4af4247146f484b872fc161127b7bcaf85fbe47f42bcc9e903c6f5508e348a312fe49adb5f97b8928fc55d364c01bb837ab1840b178cfac46e9fc3985b`,
  SHA-1 `da08ef3a60b277e20faa5785b3d6fe617517500d`) as a CLIENT-side
  external pin. It requires `neoforge [21.1.227,21.2)` (pack 21.1.266),
  `minecraft [1.21.1]`, `sodium [0.8.13+mc1.21.1]` (pack 0.8.15+mc1.21.1).
  JAR `LICENSE.txt` is a custom proprietary license permitting unmodified
  modpack inclusion with credit to Vinlanx and an official project link;
  staged at
  `run/candidate-intake/artifacts/luxium-neoforge-2.8.6-pre-alpha-1.21.1-fixfixfixfix.jar`.
  `README.md` and `licenses/OVERRIDE-NOTICES.md` updated (Tectonic override
  notice removed; shader paragraph replaced).
- Registry CSVs regenerated from the ledger: 797 registry rows, 630 pack rows
  (635 → 630 = −1 terrain, −1 Reblend, −6 Iris stack, +1 Blend, +1 Luxium net).

### Build and verification

- Fence: `.venv/bin/python tools/check.py --self-test` and
  `.venv/bin/python tools/check.py` passed (Ruff, pins/checksums, CSV schemas,
  Pakku metadata, 70 unit tests).
- Pair rebuilt with Pakku 1.5.0 / Java 25 under `tools/heavy-jvm.py`:
  `client.mrpack` 38,770,476 bytes, SHA-256
  `3b9430ca47853444580a96f154eb60c3212a0986530bbce1d2ecb4b7185ea080` (626 files);
  `server.mrpack` 38,744,226 bytes, SHA-256
  `8a3f9bd5abdad2c3450d3ea566ee5dea79def0c463622788cee77309df2ff287` (581 files).
  Client contains `mods/lithosphere-1.9.jar`,
  `mods/betterbiomeblend-neoforge-1.21.1-1.4.1.jar` and
  `mods/luxium-neoforge-2.8.6-pre-alpha-1.21.1-fixfixfixfix.jar`; no
  `tectonic`, `iris`, `complementary`, `colorwheel` or `euphoria` entries
  remain on either side.
- Server ZIP built with Java 21 under the same lock: 1,681,284,837 bytes,
  SHA-256 `2ce9b6d6bedbf2f1cf245a2c59640c63742570e2933130f4f3d906d0441b4813`
  (585 server mods, 1,142 entries; includes `mods/lithosphere-1.9.jar`).
- Fresh extracted ZIP dedicated boot (Java 21, `-Xmx8G`, voicechat test copy
  port 24459, server port 25599): `Done (279.306s)` at 03:27:14Z, Tailcraft
  ready 03:27:22Z, `save-all flush` + `stop` after 20 s, exit 0, stopping=yes,
  chunks_saved=yes at 03:27:50Z. Restart boot on the same directory:
  `Done (239.711s)` at 03:33:52Z, exit 0, stopping=yes, chunks_saved=yes at
  03:34:28Z. Both logs: Lithosphere 1.9 in the mod list, 25 density-function
  compiles each, no missing/incompatible dependency or Lithosphere error; two
  vanilla-style `Creating a MIN/MAX function between two non-overlapping inputs`
  warnings reference `lithosphere:topography_final`/`river_mask` (data
  warnings, no failure). Boot wall times were inflated by host contention
  (another dedicated server process on the machine).
- Receipts kept outside git at `/var/opencode-tmp/swap-20261220/`:
  `receipt-build.md`, `receipt-zip.md`, `receipt-boot-fresh.md`,
  `receipt-boot-restart.md`, `run/timeline-*.txt`, `run/server-*.out`.

### Unresolved

- Client join, Luxium rendering on the target laptop, and the absence of
  Iris/Complementary were not tested; cluster under W-07.
- Blooming Biosphere has no 1.21.1 NeoForge build (Modrinth 1.21.1 max is 1.1.6,
  Fabric/Forge only; NeoForge files start at 1.21.5) — consolidation review
  remains open.
- Distribution gate stays blocked; Luxium is CurseForge-only and its license
  permits unmodified modpack inclusion but no rehosting; Modrinth channel rules
  would need separate clearance.

<a id="w85-removals-2026-12-20"></a>
## W-85 Remove Vibrant Journeys, AmbientSounds and Sound Physics Remastered (2026-12-20)

Status: owner requested removal of three biosphere/atmosphere mods while reviewing
consolidation toward Blooming Biosphere. Removed from lock/manifest and verified
by fresh + restart dedicated boots; client join/rendering remains W-07.

### Changes

- Removed from `pakku.json` and `pakku-lock.json`: Project: Vibrant Journeys
  1.21.1-7.0.9 (`Z8Xbk4yv`), AmbientSounds 6.4.0 (`fM515JnW`), Sound Physics
  Remastered 1.5.5 (`qyVF9oeo`). No kept lock project required any of them, and
  no tracked config/defaultconfig/override targeted them.
- Lock projects 561 → 558; `build_mod_registry.py` `REMOVED_SLUG` updated and
  CSVs regenerated: 797 registry rows, 627 pack rows (630 → 627).

### Blooming Biosphere 1.21.1 NeoForge check (2026-12-20)

Modrinth API lists 8 NeoForge files for Blooming Biosphere (`Ds9FyUc7`), none
for 1.21.1: lowest is 1.1.8 for 1.21.5/1.21.6 (2025-06-11); the newest
1.21.1-compatible files remain 1.1.6 `fabric`/`forge` plus the `datapack` file
`7foC4pVm`. No 1.21.1 NeoForge build exists as of this check; consolidation
onto it would require the 1.21.1 datapack route via OpenLoader or waiting for a
NeoForge port.

### Build and verification

- Fence: `.venv/bin/python tools/check.py --self-test` and
  `.venv/bin/python tools/check.py` passed.
- Pair rebuilt with Pakku 1.5.0 / Java 25 under `tools/heavy-jvm.py`:
  `client.mrpack` 38,769,081 bytes, SHA-256
  `fb8cbc208531a5a84c1e4ffc8f0d21ebf442feecd13817026bf1a62b7e99b197` (623 files);
  `server.mrpack` 38,742,831 bytes, SHA-256
  `440b7f3411f90a6650d0f918faa480cf8eb12e694d1a160610534cdf55861dbe` (578 files).
  Neither contains `projectvibrantjourneys`, `AmbientSounds` or
  `sound-physics`.
- Server ZIP built with Java 21: 1,595,079,888 bytes, SHA-256
  `2b0acadf314564cb81ae3692918f76408c5044d7ecf3f1435a77074b0fde2e71`
  (582 server mods, 1,139 entries).
- Fresh dedicated boot (Java 21, `-Xmx8G`, test ports 25599/24459):
  `Done (295.751s)` at 04:28:00Z, Tailcraft ready 04:28:09Z, exit 0,
  stopping=yes, chunks_saved=yes at 04:28:37Z. Restart boot: `Done (247.091s)`
  at 04:34:44Z, exit 0, stopping=yes, chunks_saved=yes at 04:35:20Z; 25 DFC
  compiles each. Receipts at `/var/opencode-tmp/w85-20261220/`.

### Unresolved

- Client behavior after removal (audio ambience, sound attenuation) was not
  tested; W-07 covers client smoke.
- W-84 record corrected: lock projects ended at 561 (not 562); W-85 then took
  them to 558.

<a id="w86-blooming-biosphere-2026-12-20"></a>
## W-86 Swap Terralith/Geophilic/Terraphilic to Blooming Biosphere datapack (2026-12-20)

Status: owner directive — keep Lithosphere, swap Terralith, Geophilic and
Terraphilic for the Blooming Biosphere 1.21.1 datapack, keep Tree Giant.
Applied and verified at archive + dedicated boot level; worldgen terrain,
biome layout and client behavior were not gameplay-tested (W-07).

### Pin and load-order design

- Removed from `pakku.json`/`pakku-lock.json`: Terralith 2.6.2 (`8oi3bsk5`,
  `IY93YaEe`), Geophilic 3.7 (`hl5OLM95`), Terraphilic (`8T4mO5eV`, the
  Geophilic–Terralith merger). Lock projects 558 → 555. Kept Geophilic
  Backport 1.3.3 (`uTfd4Kbj`, overrides beach/desert/pale_garden and bundles
  its own `geophilic:` features; BB's global pack wins desert) and Tree Giant
  2.0.0 (`8a1Ksvnk`).
- Added Blooming Biosphere 1.1.6 (`Ds9FyUc7`, datapack version `7foC4pVm`,
  `blooming-biospshere-v1.1.6.zip`, 369,908 bytes, SHA-512
  `4d02228954e286b3b15524002cd2c0b21e4f71653eb1c75ae95834ee6663b0ab2d63e2454bdae616d1594f2be87a948c6b043e1c3e66798b3ad700e4a85d794f`,
  CC-BY-NC-SA-4.0, 2025-02-15, loaders `datapack`, 1.21/1.21.1) by extracting
  the unmodified archive into
  `overrides/config/openloader/packs/blooming-biosphere/` (405 files, each
  checksummed in `overrides.sha256` and mirrored to the private witness).
  OpenLoader constructs global packs with `PackPosition.TOP` and required=true;
  `PackRepository` appends required packs in TreeMap pack-id order
  (`openloader/<absolute path>`) and `FallbackResourceManager` resolves from
  the end of the list, so the alphabetically last OpenLoader pack has priority
  over mod datapacks and earlier OpenLoader packs.
- Blooming Biosphere's 1.21.1 datapack overrides
  `data/minecraft/worldgen/noise_settings/overworld.json` (vanilla-based height
  384 + its surface rules) and `data/minecraft/dimension/overworld.json`
  (inline multi-noise biome layout with its 7 new biomes + 37 vanilla biome
  files), which collides with Lithosphere 1.9's own
  `noise_settings/overworld.json` (height 576, custom noise router).
- Compat pack added:
  `overrides/config/openloader/packs/zz-blooming-biosphere-lithosphere-compat/`
  (`pack.mcmeta` + `data/minecraft/worldgen/noise_settings/overworld.json`,
  filename SHA-256 `83388579…` / `98634a78…`). It sorts after
  `blooming-biosphere` so it wins the `overworld` noise settings file: the
  merged JSON is BB's file with Lithosphere's `noise`, `noise_router` and
  `spawn_target` values substituted, keeping BB's `surface_rule` (stone-lined
  cliffs, packed mud etc.). Net result: Lithosphere noise terrain and height
  from its dimension type/density functions + BB dimension biome layout,
  biomes, features, tags, lang and surface rules. This is a locally authored
  compatibility merge, not an upstream-supported combination.
- Geophilic Backport's mod data pack loads below the OpenLoader packs, so BB's
  `desert` wins; GB's `beach` and `pale_garden` overrides still apply.

### Verification

- Fence: `.venv/bin/python tools/check.py --self-test` and
  `.venv/bin/python tools/check.py` passed (Ruff, pins/checksums, CSV schemas,
  Pakku metadata, 70 unit tests). CSVs regenerated: 798 registry / 625 pack rows.
- Pair rebuilt with Pakku 1.5.0 / Java 25 under `tools/heavy-jvm.py`:
  `client.mrpack` 40,951,210 bytes, SHA-256
  `ad4525f2ee04b440e9ff2da5b0e95bc8170121aef570214d4867a7844bfe5fe9` (620 mod
  files); `server.mrpack` 40,924,960 bytes, SHA-256
  `ac6e19df741e400334715412caa41f5600087d7dcb7465f8088ff2e71c35de85` (575 mod
  files); neither contains Terralith, Geophilic or Terraphilic.
- Server ZIP built with Java 21: 1,593,039,750 bytes, SHA-256
  `d6778469e67666c6cb3d7d5c6aa06c8f12147c578a979b92b9bc6f5918a7c400` (579 server
  mods, 1,543 entries).
- Fresh dedicated boot (Java 21, `-Xmx8G`, test ports 25599/24459):
  `Done (161.139s)` at 04:57:25Z, exit 0, stopping=yes, chunks_saved=yes at
  04:58:02Z. Restart boot: `Done (98.315s)` at 05:01:36Z, exit 0,
  stopping=yes, chunks_saved=yes at 05:02:12Z; 25 DFC compiles each. OpenLoader
  log: `Located 7 packs`; `Found new data pack .../packs/blooming-biosphere` and
  `.../packs/zz-blooming-biosphere-lithosphere-compat` both loaded
  automatically in that sorted order; BB biomes appear in runtime biome
  warnings (`blooming_biosphere:autumnal_forest/chaparral/marsh/oak_woodland/
  rainforest` Quark CREATURE-under-MONSTER category warnings — data warnings,
  no failure); no datapack parse/missing-feature error and no new error class
  versus W-85 (brewinandchewin:pizza recipe parse error count unchanged at 4).
- Receipts at `/var/opencode-tmp/w86-20261220/`.

### Runtime confirmation that Lithosphere terrain is active (2026-12-20)

After the W-86 boot, a KubeJS `ServerEvents.loaded` probe was run on a copy of the
extracted server directory (`/var/opencode-tmp/w86-probe/srv`,
`kubejs/server_scripts/zz_rescheck.js`, removed from the main test copy after the
run) under the heavy-JVM lock (log:
`/var/opencode-tmp/w86-probe/run/server-probe3.out`, clean boot exit 0,
`Done (100.727s)`, stopping/chunks_saved yes). It logged, from the live server:

- `RESCHECK noise_settings source=openloader//var/opencode-tmp/w86-probe/srv/config/openloader/packs/zz-blooming-biosphere-lithosphere-compat`
  — the winning `minecraft:worldgen/noise_settings/overworld.json` is the compat
  pack file, whose `noise`, `noise_router` and `spawn_target` are Lithosphere
  1.9's values (BB's `surface_rule` retained).
- `RESCHECK large_biomes source=mod/mr_lithosphere` — the Lithosphere mod data
  pack supplies `large_biomes` noise settings.
- `RESCHECK dim height=576 logical=512 minY=-64` — the live overworld
  `DimensionType` is Lithosphere's (BB/vanilla is 384/384/-64).
- Chunk NBT from the generated W-86 world (`region/r.-1.-1.mca` …
  `region/r.0.0.mca`, 196–225 chunks each) has 36 sections spanning `Y -4..31`
  = 576 blocks (vanilla/BB `noise_settings` height is 384), and the BB pack's
  biome files/dimension pack are auto-loaded in `level.dat` `DataPacks.Enabled`
  after `mod_data` with `zz-blooming-biosphere-lithosphere-compat` last.

So the running server resolves Lithosphere's terrain noise settings and
dimension height, not BB's vanilla-height terrain; BB supplies biome layout,
biome JSONs, features, tags, lang and surface rules. This is a file-resolution
and chunk-format check, not a visual/immediate gameplay inspection of terrain
shape (W-07).

### Unresolved

- Terrain/biome/decoration outcomes, BB surface-rule behavior with Lithosphere's
  noise router, Streams Reflowing/YUNG's Cave Biomes/Tree Giant interactions
  with BB biome layout, and client rendering (Luxium) were not tested; W-07.
- `Geophilic Backport` documentation says it requires Geophilic, which is now
  removed; its jar bundles `geophilic:` features and booted without missing
  references, but biome decoration behavior without Geophilic is unproven.
- Distribution gate remains blocked; the tracked BB datapack copy and the
  merged compat file preserve upstream provenance/attribution in
  `licenses/OVERRIDE-NOTICES.md`, and BB's CC-BY-NC-SA-4.0 terms must be
  confirmed for any published channel.

<a id="w86-streams-yungs-compat-2026-12-20"></a>
## W-86 follow-up: Streams Reflowing and YUNG's Cave Biomes under Blooming Biosphere (2026-12-20)

Status: runtime compatibility probe on the W-86 extracted server copy
(`/var/opencode-tmp/w86-probe/`, KubeJS `ServerEvents.loaded` probe
`kubejs/server_scripts/zz_rescheck.js`, removed after the run; log
`/var/opencode-tmp/w86-probe/run/server-probe5.out`, clean boot exit 0,
`Done (97.394s)`, stopping/chunks_saved yes). Gameplay/visual outcomes remain
W-07.

### Results

- Active overworld biome source class:
  `dev.worldgen.lithostitched.impl.worldgen.biomeinjector.internal.InjectorBiomeSource`
  with **81 possible biomes**.
- `possibleBiomes()` contains all 7 Blooming Biosphere biomes
  (`rainforest`, `autumnal_forest`, `chaparral`, `marsh`, `oak_woodland`,
  `snowy_cherry_grove`, `tidepools`) **and**
  `yungscavebiomes:lost_caves` and `yungscavebiomes:frosted_caves`
  (`true`). Earlier boot log also shows TerraBlender
  `Registered region yungscavebiomes:overworld to index 2 for type OVERWORLD`
  and runtime yungscavebiomes biome/mob-category warnings. So YUNG's Cave
  Biomes is still injected into the overworld biome source alongside BB's
  inline `dimension/overworld.json` layout.
- `streamsreflowing:stream` is **not** in `possibleBiomes()` (it is not a
  surface biomes-source entry), but Streams Reflowing's biome modifiers applied:
  `minecraft:plains`, `minecraft:swamp`, `minecraft:desert` and BB's
  `blooming_biosphere:rainforest` all list generation features
  `streamsreflowing:river`, `streamsreflowing:water_skin`,
  `streamsreflowing:stream_vegetation`, `streamsreflowing:river_flow`,
  `streamsreflowing:snow_cleanup`. Streams Reflowing's
  `#streamsreflowing:stream_biomes` includes `#minecraft:is_overworld`, which
  BB extends via `#blooming_biosphere:is_overworld` (tag merge, `replace:false`),
  so BB biomes receive the stream features too.
- Upstream check 2026-12-20: Modrinth Blooming Biosphere listings show only
  Tectonic compatibility, Custom Biome Saplings and Fabric Seasons compat; no
  YUNG's Cave Biomes or Streams Reflowing compatibility pack/issue was found.
  Streams Reflowing's own description claims built-for-compatibility across
  worldgen mods; YUNG's Cave Biomes requires TerraBlender and injects in code
  (region registered as above).

### Unresolved

- No in-world `/locate biome` or chunk sampling was run for cave-biome
  placement or stream carving in BB biomes; boot + biome-source/feature
  attachment checks do not prove terrain visuals or density of generation.
  Track under W-07.


<!-- added 2026-12-20: W-88 Luxium removal and W-87 URL fix -->

<a id="w88-luxium-removal-2026-12-20"></a>
## Luxium removal and client packaging fixes (W-88 / W-87, 2026-12-20)

Status: fixed client packaging and removed the incompatible Luxium pin after a
fresh workstation client import/launch uncovered two release-blocking defects
in the W-84/W-86 pair. Server-side boots could not see either problem because
both affected client-only metadata.

### Findings

- **More Mouse Tweaks URL double-encoding (W-87):** the lock URL for
  `moremousetweaks-neoforge-1.1.1+1.21.1.jar` stored `%2B` instead of literal
  `+`. Pakku re-encoded the percent sign on export, producing
  `...1.1.1%252B1.21.1.jar` in the client MRPACK manifest; Prism's import
  failed the request with HTTP 404 and reported `Out of 620 requests, 1 have
  failed after 2 attempts`. Corrected the lock URL to literal `+`; added a
  read-only validation in `tools/audit-pakku.py --inventory` rejecting
  percent-encoded Modrinth lock URLs plus
  `tests/test_pakku_entrypoints.py::test_offline_inventory_rejects_percent_encoded_modrinth_url`.
- **Luxium incompatible Sodium range (W-88, corrects W-84):** a client launch
  on the W-86 pair stopped at the mod-load error screen: `Mod luxium requires
  sodium 0.8.13+mc1.21.1 Currently, sodium is 0.8.15+mc1.21.1`. Luxium
  2.8.6-pre-alpha's `META-INF/neoforge.mods.toml` declares
  `modId = "sodium"`, `versionRange = "[0.8.13+mc1.21.1]"` (exact version),
  while the pack's Sodium 0.8.15 is required by Reeses Sodium Options 2.2.9
  (`[0.8.15+mc1.21.1]` exact), CreateBetterFps 1.1.6
  (`[0.8.14-beta.1,)`), Flerovium 1.2.1 (`[0.8.14-beta.2,0.9)`) and Sable
  2.0.6's minimum (`>=0.8.12-alpha.2+mc1.21.1`); Sable 2.0.7 would require
  even newer Sodium `>=0.8.14-beta.3+mc1.21.1`. No Sodium version satisfies
  all pins, and CurseForge's Luxium project has only four files (latest
  1.21.1 NeoForge `9978520`, 2026-12-02) with no newer metadata fix. Removed
  the Luxium external pin from `export-pins.json`, registry CSVs (798/624),
  README and distribution notes. The shader/lighting stack is currently
  absent; choosing a replacement remains an owner decision.

### Build and verification

- Fence: `python3 tools/check.py --self-test` and `python3 tools/check.py`
  passed (Ruff, pins/checksums, CSV schemas, Pakku metadata, 71 unit tests).
- Rebuilt pair/ZIP under `tools/heavy-jvm.py` into
  `/var/opencode-tmp/ws-20261220/`:
  - `pair-fixed/client.mrpack` — 40,950,736 bytes, SHA-256
    `c52bd21e660e545ed693af6bb71924b76c513d8bc8d461551c212f893675249f`
    (619 mod files, no Luxium, More Mouse Tweaks URL `%2B`)
  - `pair-fixed/server.mrpack` — byte-identical to W-86
    (`ac6e19df741e400334715412caa41f5600087d7dcb7465f8088ff2e71c35de85`)
  - `server-fixed.zip` — byte-identical to W-86
    (`d6778469e67666c6cb3d7d5c6aa06c8f12147c578a979b92b9bc6f5918a7c400`,
    579 server mods, 1,543 entries)

Client smoke on the fixed pair is recorded in the next section.

<a id="w88-client-smoke-2026-12-20"></a>
## Fixed-client LAN smoke and log triage (2026-12-20)

Status: PASS for the fixed W-88 client MRPACK on a fresh Windows workstation
Prism instance. This was a real rendered LAN join and 6-minute in-world stay,
not a dedicated-server boot; human gameplay/flight checks remain W-01/W-02/W-03.

### Inputs and launch

- Client MRPACK: `/var/opencode-tmp/ws-20261220/pair-fixed/client.mrpack`,
  40,950,736 bytes, SHA-256
  `c52bd21e660e545ed693af6bb71924b76c513d8bc8d461551c212f893675249f`;
  manifest 616 mods + 3 resourcepacks + 4 `overrides/mods` jars = 620 effective
  client mod jars; 619/619 manifest SHA-1 matched, 4/4 override JAR SHA-256
  matched. Luxium absent; More Mouse Tweaks URL has `%2B` (not `%252B`);
  `guiScale:3` present in `options.txt` before launch and after Minecraft
  rewrote the file.
- Server: W-86/W-88 dedicated server on Debian LAN `192.168.0.71:25565`, fresh
  boot and restart `Done (100.419s)` on the test world; `online-mode=false`,
  `white-list=false`. Client connected over LAN (not Tailscale).
- Workstation environment `DSKT-Quang` (Windows, Ryzen 5 5600X, RTX 4070,
  31.93 GiB visible RAM, Prism 12.0.0, Temurin Java 21.0.13.1), scratch
  `C:\Users\nguco\.t3\scratch\2026-12-20-mineaeronatics-ws\`, instance
  `mineaeronatics-ws-20261220` left on disk. Memory 16384 MB (`-Xms/-Xmx`),
  JVM `-XX:+UseZGC -XX:+AlwaysPreTouch -XX:+UseStringDeduplication
  -XX:-UseBASE64Intrinsics`; pre-launch `PrintFlagsFinal` and runtime `jcmd
  VM.flags` both confirmed `UseBASE64Intrinsics = false` and 16 GiB heap.
- Launch at workstation local 22:48:50.587 (-08:00) via
  `prismlauncher.exe --launch mineaeronatics-ws-20261220 --server
  192.168.0.71:25565`; in-world 22:53:40.551 (ModernFix menu→world 22.52 s,
  total launch→world 286.07 s); graceful Alt+F4 at 22:59:44.525 = 6 min
  03.974 s in-world; all java/prism processes gone by 23:00:02.397. A Windows
  firewall prompt for OpenJDK Platform binary was approved once.
- No crash reports, no `hs_err`, no OOM/FATAL/heap-space, no
  disconnect/kick/reset lines; Crash Assistant logged normal completion.
  Shaders not enabled (no Iris/Oculus jar, empty `shaderpacks`).

### Server-side join evidence

- `/var/opencode-tmp/ws-20261220/run/server.log`:
  `22:53:26 Crunchmybeloved[/192.168.0.209:53787] logged in with entity id
  1535 at (341.5, 79.0, 212.5)`; `22:53:27 joined the game`;
  `22:53:34 [Sable] UDP authentication complete with /192.168.0.209:53787,
  UDP routing to /192.168.0.209:62509`; Chunksmith LOD hello (`voxy=false
  dh=false map=false, no LOD renderer`); voicechat secret exchange
  22:53:45; `22:59:46 lost connection: Disconnected` / left the game (graceful
  client close); clean `Stopping server` 23:06:05 and all dims saved.

### F3 / runtime capture

- `f3.png` (3440x1440, 22:59:01): Minecraft 1.21.1 NeoForge, Java 21.0.13.1,
  86 fps (T: 120 vsync, GPU 33%), HUD 28 fps (3 passes, max 60), p50=110
  p98=43 p99.5=31 fps; XYZ 341.500/79.00000/212.500, biome
  `minecraft:snowy_taiga`, overworld; Sodium 0.8.15+mc1.21.1, ModernFix 5.28.0,
  BadOptimizations 3.0.1, RTX 4070/OpenGL 4.6.0 NVIDIA 617.14; server
  `"neoforge"`, 30 tx 312 rx; memory `80% 13254/16384MB`, off-heap +1186 MB.
  `inworld-settled.png` at 22:58:49 (5m08.77s after join) shows 88 FPS;
  `inworld.png` at 22:54:12.
- `jcmd GC.heap_info`: ZHeap used 8,946M/capacity 16,384M at join and 8,064M
  settled; Metaspace ~937M. Working-set/tasklist reported ~51–54 GB on a
  31.93 GiB VM while private bytes were ~8.65 GiB — Windows/VM accounting
  anomaly; `jcmd` heap is authoritative.

### Log triage (final `latest.log`, 1,799,524 bytes, 9,940 lines)

- **TMRV/EMI (W-70):** TMRV initialized 22:53:33.730, locked registries
  22:54:05.815 (25 s after join). Dispatch: item subtypes 28 ms, fluid subtypes
  2 ms, ingredients 9 ms, extra ingredients 18 ms, aliases 86 ms, categories
  810 ms, vanilla extensions 29 ms, catalysts 7 ms, advanced 0 ms,
  **recipes 8,900 ms**, transfer handlers 63 ms, GUI handlers 19 ms, runtime
  0 ms, onRuntimeAvailable 215 ms, onRuntimeUnavailable 1 ms. EMI plugins:
  `toomanyrecipeviewers` 10,546 ms (slowest), `extra_mod_integrations_irons_spellbooks`
  6,421 ms, `extra_mod_integrations_farmers_delight` 4,420 ms, `emiffect`
  3,433 ms, `emi` 3,091 ms; `Baked 196291 recipes in 5445ms`, reload finished
  22:54:26.978 (~47 s after join) with no heap-pressure stall.
  Non-fatal anomalies: duplicate EMI categories `farmersdelight:cooking`,
  `cutting`, `decomposition`; `garnished:jei_plugin` IllegalStateException;
  `sophisticatedstorage` and `sophisticatedstorageinmotion` duplicate
  `CraftingDisplaySpec$SpecShapedRecipe` recipe extension; `thaumaturge:jei_plugin`
  mixin `IllegalClassLoadError`; two Apprentice's Codex "broken recipe" entries
  (`alchemists_flask`, `spellstained_runic_tablet`). No single plugin justified
  a `tmrv_plugins.json5` override; tracked advisory as W-89.
- **Epic Fight (W-71):** 21.17.3.1 loaded; shipped `epicfight-client.toml`
  (SHA-256 `3083e89d…`) had `enable_cosmetics=false`, `provider=NULL`, blank
  tokens; no cosmetics activity. Web-helper init/supported at 22:51:10.826/.833
  and automatic login failed at 22:51:10.947 with root cause
  `java.nio.channels.UnresolvedAddressException` (DNS/address failure) —
  non-fatal, single WARN, no retry. Bytecode check of
  `AuthenticationHelperImpl.initialize()` shows `autoLogin` is called whenever
  `User.getAccessToken()` != `"0"`, independent of `enable_cosmetics`/provider;
  original "skips request" premise was wrong and no pack toggle exists. Other
  non-fatal warnings: 16 missing `epicfight:*` tips, `FakeLevel.refLevel is
  null`, missing `air_slash` skill, `epicfight:sfx.no_sound`.
- **Cosmonautics (W-72):** 26.12.310, 57 data nodes, 17 planets loaded with no
  failures; `hasShownWorldBorderWarning=true`; 0 matches for `border` including
  `limit_world_border`; no prompt/overlay in screenshots.
- **KubeJS/Sodium (W-69):** `kubejs/config/web_server.json` stayed
  `enabled=false`; 0 KubeJS web-server/localhost/61423 lines; KubeJS loaded
  (79.02 ms; 21 missing-tag errors non-fatal). Sodium 0.8.15 rewrote
  `sodium-options.json` with default quality/advanced/performance blocks and
  no Iris/shader block (SHA-256 `44478bef…`).
- **Sable/Lithosphere/Blooming Biosphere/EveryCompat:** Sable 2.0.6 loaded,
  Sodium renderer mixins active, UDP auth succeeded; non-fatal warnings for
  missing Vista mixin target, `SableTrackBlockEntity` ClassNotFound,
  PlanetaryExpansion mixin version mismatch, two `SableSkyLightScale` uniform
  warnings. `mr_lithosphere` 1.9.0 loaded; both OpenLoader BB packs
  (`blooming-biosphere`, `zz-blooming-biosphere-lithosphere-compat`) loaded
  automatically 22:52:59; EveryCompat 1.21-2.11.64 loaded 15 modules / 3,465
  compat blocks (15.13%), client runtime gen 660.8 ms, no errors (W-82 not
  reproduced).
- Other external lookups failed non-fatally on the isolated LAN (NeoForge
  version check timeout 22:51:40, CraftPresence Discord retries); 17
  `GL_INVALID_VALUE` OpenGL debug messages during resource reload.

### Artifacts

Uploaded to `/var/opencode-tmp/ws-20261220/uploads/`: `latest-final.log`
(`d8576a82…`), `latest-inworld.log` (`94ce8fc4…`), `PrismLauncher-0.log`,
`instance.cfg` (`93ac25ec…`), `options.txt` (`4d427e91…`),
`epicfight-client.toml` (`3083e89d…`), `rocketnautics-client.toml`
(`f91e4c3b…`), `sodium-options.json` (`44478bef…`), `web_server.json`,
`materials.json`, `inworld.png`, `inworld-settled.png`, `f3.png` (`3b162b97…`),
`report.txt` (`f0ec82e5…`), `process-info.txt` (`89068bd2…`),
`log-matches-final.txt`, `debug.log.gz`. Receipt:
`/var/opencode-tmp/receipt-w88-client-smoke.md`. Coordination thread for the
workstation run: `t3-thread://v2/67db31a5-0b5d-4599-abbd-07e99fd5d1c3/mcp:launch:1fe4f87e87462f763c63e4463e2d426f34237d2073060c0de4a30cf94a209703`.

<a id="w57-sable-207-blocked-2026-12-20"></a>
## Sable 2.0.7 / Veil 4.6.0 evaluation blocked by ironsable (W-57, 2026-12-20)

Status: Sable 2.0.7 and Veil Bonk removal are **not** applied; the test build
failed pre-load and all pack edits were reverted. Pack remains Sable 2.0.6
(`fg9dTRz9`) + Veil Bonk 0.3.4 (`WLqv0cLZ`).

### Evaluation

- Modrinth Sable release `2.0.7+mc1.21.1` (`vmXpTRHT`, published
  `2026-12-20T03:35:55Z`), file `sable-neoforge-1.21.1-2.0.7.jar`,
  13,035,732 bytes, SHA-512
  `3256611d44bb29e496e529adbaa00e9c7afea63b8f78241ee75bc8109d84526e32d92f040affa5491b8d4e5165d3c307474256607fe10545eb7ee130dd31f3eb`,
  SHA-1 `862dac46490b223a6fa1b3034a4689161a02a44c`. Nested jarjar holds
  `veil-neoforge-1.21.1-4.6.0.jar`, `sable-companion-common-1.21.1-1.6.0.jar`
  and `sable_rapier-1.21.1-2.0.7.jar`. Changelog: update Veil to 4.6.0;
  entity/sub-level collision changes; sub-level storage/plot save fixes;
  Create sticker constraint persistence fix; Jade compatibility fix.
- Veil 4.6.0 metadata marks Sodium `[0.8.14-beta.3+mc1.21.1,)` optional and
  incompatible with rubidium/embeddium/celeritas; pack Sodium 0.8.15 satisfies
  it, so Veil Bonk's "new sodium with old veil" boot workaround (its 0.3.4
  changelog explicitly describes itself as mixin-squared/dependency-locator
  hacks for that pairing) is obsolete. Veil Bonk 0.3.4 is still latest on
  Modrinth.
- Test pack edits (later reverted): lock Sable `fg9dTRz9` → `vmXpTRHT`,
  remove lock/manifest project `veil-bonk`, add Veil Bonk removed-registry row
  (registry 798/623). Rebuilt under `tools/heavy-jvm.py` into
  `/var/opencode-tmp/sable207-20261220/`:
  `pair/client.mrpack` 40,950,289 bytes SHA-256
  `131378594dd10967d3fa04ddf1828401d5798f34b3e237969a7c8e355433dc82`;
  `pair/server.mrpack` 40,924,960 bytes SHA-256
  `4cc927eab4a9978fa71c16621fa15e0b86da349b11fca81608a941d717da9071`;
  `server.zip` 1,593,089,347 bytes SHA-256
  `7fd0f74acd9fd3c607617c1007be7425bf45d0b2c127f036a65160f91e90cc3c`
  (579 server mods, 1,543 entries). Client manifest had 618 files (615 mods +
  3 resourcepacks, 0 `veil_bonk`).
- Fresh extracted server boot log
  `/var/opencode-tmp/sable207-20261220/run/server.log` listed
  `Veil 4.6.0 (veil)` in mod discovery, then failed in 10.8 s pre-load:
  `Error during pre-loading phase: Mod ironsable requires sable 2.0.3 or
  above, and below 2.0.7` (crash report
  `srv/crash-reports/crash-2026-12-19_23.15.28-fml.txt`). Modrinth ironsable
  project `WB9oQ4EQ` latest is still 1.3.0 (`2026-12-07`), whose
  `META-INF/neoforge.mods.toml` declares
  `[[dependencies.ironsable]] modId="sable" versionRange="[2.0.3,2.0.7)"`.
  A scan of all 579 server JAR metadata found ironsable as the only explicit
  `<2.0.7` upper bound (other addons allow 2.0.7; createwingsplus declares a
  computed `sable_version` range that must be rechecked after the blocker is
  removed).
- No pack files changed; wait for an ironsable release allowing Sable 2.0.7,
  then retry the Sable/Veil update and re-run fresh/restart boots + client
  smoke.

<a id="w05-w06-client-ab-heap-2026-12-20"></a>
## Workstation client W-05 A/B and W-06 8 GB heap results (2026-12-20)

Status: **W-05 completed — keep `optimize_pack_lookup=true` (no measurable
benefit from false); W-06 completed — 8 GB is technically joinable but not
viable for normal play; keep 16 GB as the client minimum.** Both runs used the
W-88 fixed Prism instance `mineaeronatics-ws-20261220` (620 effective jars,
Temurin Java 21.0.13.1, `-XX:+UseZGC -XX:+AlwaysPreTouch
-XX:+UseStringDeduplication -XX:-UseBASE64Intrinsics`) on Windows workstation
`DSKT-Quang` (Ryzen 5 5600X, RTX 4070, 31.93 GiB RAM) against Debian LAN server
`192.168.0.71:25565`; local timestamps are Pacific (-08:00) on 2026-12-19.

### W-05 RandomOptimization A/B (16 GB)

- Original `minecraft/config/randomoptimization-common.toml` (583 bytes,
  SHA-256 `3071fc7bc6922059ffb26691f19537e82c74122b654901511066d815aa824594`)
  had `optimize_pack_lookup=true`, `predictable_item_drops=true`,
  `fix_boat_fall_damage=true` (unchanged gameplay defaults). Arm B changed
  only `optimize_pack_lookup = false` (SHA-256 `a3fe9bef…`) and was launched
  23:20:44.010; javaw PID 39304 had `-Xms16384m -Xmx16384m` and `jcmd
  VM.flags` confirmed ZGC/16 GiB/`UseBASE64Intrinsics=false`. It reached
  in-world 23:25:33.138 (wall 289.13 s), stayed 6m52s, and closed gracefully
  with no crash/OOM/stall; `jcmd` ZHeap used 11,190M/16,384M settled.
- Comparison against Arm A (W-88 baseline, default true): total load+open
  world 284.971 s vs 286.069 s (-1.098 s / -0.38%, noise); menu→in-game
  28.312 s vs 22.521 s (+5.791 s slower); "Game took to start" -6.889 s;
  TMRV `registerRecipes` 7,213 ms vs 8,900 ms (-1.69 s); REMI reload
  19.597 s vs 20.765 s (-1.17 s); in-world→EMI finished 45.267 s vs 46.427 s;
  F3 85 fps (p50=112/p98=48/p99.5=39, GPU 21%, Mem 71% 11736/16384MB) vs
  baseline 86 fps (FPS approximate: Arm B window 2293x892 vs baseline F3
  display 3436x1393). No win and no material regression; keep default true.
- Artifacts: `/var/opencode-tmp/ws-20261220/uploads/w05-*` (19 files:
  `w05-latest.log` 1,792,628 bytes SHA-256 `646e42d8…`, `w05-report.txt`,
  `w05-randomoptimization-common.toml`, `w05-instance.cfg`, `w05-options.txt`,
  `w05-f3.png`, `w05-settled.png`, jcmd/process/timeline/debug logs).

### W-06 8 GB client heap (default config)

- Restored original `randomoptimization-common.toml` (same SHA-256
  `3071fc7b…`) and set `MinMemAlloc=8192`/`MaxMemAlloc=8192`; `jcmd` on javaw
  PID 20456 confirmed `InitialHeapSize=MaxHeapSize 8589934592`, ZGC,
  `UseBASE64Intrinsics=false`. Launch 23:34:04.129 → in-world 23:40:21.414
  (wall 377.285 s / 6m17.3s; ModernFix total 372.951 s); no mod-load error,
  crash, OOM/OOM-kill, heapdump, or disconnect; dwell 7m32.4s, graceful
  Alt+F4, all processes gone.
- However heap saturated: `jcmd` ZHeap used 8192M/8192M at join and settled
  5m43, 7836M at 7m06, 7580M late; F3 showed Mem 90–95% (7416–7850/8192MB),
  Allocated 100%, allocation rate dropping to 000MB/s. Post-join TMRV/REMI
  work was 3.8–5.1x slower: `registerRecipes` 28,165 ms (+20.95 s),
  `onRuntimeAvailable` 2,654 ms, REMI reload 99.778 s (vs 19.597 s), in-world
  to EMI finished 172.851 s (2m52.9s vs 45.267 s). Window probes showed HUD 0,
  14, 0, 4, 0 fps through the first ~4 min and 9 fps at 5m42 settled; F3 at
  6m03 showed 1 fps / HUD 0 / p99.5 2 fps; at 7m06 81 fps / HUD 27 / p99.5
  1 fps. Non-fatal Sable UDP reset 23:44:30 and RightClickHarvest hello
  timeout 23:44:35 were collateral symptoms. Verdict: technically joins but
  not smoothly playable at 8 GB; 16 GB remains the practical minimum.
- Artifacts: `/var/opencode-tmp/ws-20261220/uploads/w06-*` (28 files:
  `w06-latest.log` 1,797,445 bytes, `w06-report.txt`, `w06-instance.cfg`
  8192 variant, `w06-f3.png`, `w06-f3-2347-81fps-p99.5-1fps.png`,
  `w06-settled.png`, probes, jcmd/process/timeline/debug logs). Instance and
  config were restored to the known-good 16 GB/original-config state and
  verified by hash.

<a id="w42-tailcraft-live-tunnel-2026-12-20"></a>
## Tailcraft live full-pack tunnel join, Sable UDP auth and reconnect (W-42/W-47, 2026-12-20)

Status: **passed live full-pack client joins through the Tailcraft address**
on the W-88 fixed client (620 effective jars, 16 GB heap) against the Debian
LAN server (W-88 server archive, `online-mode=false`, whitelist off), including
Sable UDP authentication through the tunnel and a reconnect run. W-42 remains
open only for the untested GUI edge cases listed in the work order.

### Debian server helper

- Restart boot `Done (100.171s)` at 23:20:15; Tailcraft logged ready at
  23:20:22 (~7 s after Done) with address
  `tcpGFwWCBvyN_tMHaB2HNa5RhU_kfocwKhLbBOrQUm1c2aOYw2B2FrWCC1NwAHbkkB7veiWhtPWjSSbAd3GphTo86TMWW3KTjMI2FxWCCuu8sPJ2T_WYsoRX16GpltCjGJKC0RcPLIrT9ygyVbVWFpGQEu`
  (154 chars; matches `srv/config/tailcraft.json`). Helper process
  `srv/.tailcraft/0.1.0-neoforge.1.21.1/linux-amd64/tailcraft-helper host
  --target 127.0.0.1:25565 --key-file srv/config/tailcraft/server.key`
  (PID 2428887, RSS ~21–22 MB) held ephemeral UDP sockets while Java
  continued listening on TCP/UDP 25565; `server.key` SHA-256
  `1bed0ccd0826c4280248968cddde092d16c04d4f8efbb26f859fbaf2b2a73819`.
  Console `/tailcraft address` and `/tc` printed the address and usage.

### Client Test 1 (join + chat denial + close)

- PrismLauncher CLI accepted the 154-char address unmodified:
  `prismlauncher.exe --launch mineaeronatics-ws-20261220 --server <addr>`.
  Launch 23:53:08.895 → in-world 23:58:07.605 (wall 4m58.7s; ModernFix total
  294.9 s); rendered in-world screenshots `w42-inworld.png` / `-join.png`.
- Client helper spawned at join start (23:57:36.387, PID 10356,
  `tailcraft-helper.exe join --address <addr>`, parent Minecraft javaw),
  brought up DERP `derp-302`/sfo, `netcheck udp=true`, WireGuard device,
  accepted TCP periodically; working set ~73 MB (private ~57 MB). On graceful
  Alt+F4 at 00:01:16.074, Minecraft `Stopping!` 00:01:16.390, Sable UDP closed,
  helper and all client processes gone by 00:01:25.134.
- Server side `/var/opencode-tmp/ws-20261220/run/server.log`:
  `[23:57:45] Crunchmybeloved[/127.0.0.1:52970] logged in with entity id 2252`;
  `[23:57:54] [Sable] UDP authentication complete with /127.0.0.1:52970, UDP
  routing to /127.0.0.1:32926`; left `[00:01:18]`. Client log shows
  `Received UDP authentication request, sending response over UDP to
  kubernetes.docker.internal/127.0.0.1:62304` at 23:57:52.327 and voice chat
  connecting to `127.0.0.1:24455`.
- Live non-op chat denial: typing `/tc address` (23:59:54.6) and
  `/tailcraft address` (00:00:32.6) produced red
  `Unknown or incomplete command, see below for error` responses (screenshots
  `w42-chat-tc-address.png`, `w42-chat-tailcraft-address.png`; client log
  `[CHAT]` lines confirm); no address leaked/returned. Server sees all tunnel
  players as 127.0.0.1 (IP-ban caveat confirmed).

### Client Test 2 (reconnect)

- Second launch 00:04:26.794 → in-world 00:09:18.611 (wall 4m51.8s; ModernFix
  total 287.751 s); new helper PID 19300 spawned at 00:08:49.369 and exited
  with client. Server log: `[00:08:57] Crunchmybeloved[/127.0.0.1:54304]
  logged in with entity id 2490`; `[00:09:06] [Sable] UDP authentication
  complete with /127.0.0.1:54304, UDP routing to /127.0.0.1:57535`; left
  `[00:10:40]`. Graceful Alt+F4 at 00:10:37.523, all processes gone by
  00:11:00.298; screenshot `w42r-reconnect.png` shows normal in-world view/HUD.
  Server helper session-expired log between runs was harmless; client
  re-handshook and rejoined normally.

### Artifacts

`/var/opencode-tmp/ws-20261220/uploads/w42-*` (`w42-report.txt` 19,749 bytes,
`w42-latest.log` 1,815,565 bytes, `w42-debug.log.gz`, `w42-PrismLauncher.log`,
events/process/sample logs, six screenshots) and `w42r-*` (`w42r-report.txt`
13,091 bytes, `w42r-latest.log` 1,808,180 bytes, `w42r-reconnect.png`,
process/events/logs). Both runs left instance config/options/mods unchanged
except Prism playtime bookkeeping.

<a id="w42-tailcraft-gui-2026-12-20"></a>
## Tailcraft GUI edge smoke: startup and invalid-address failure (W-42, 2026-12-20)

Status: time-boxed partial GUI session on workstation `DSKT-Quang` (Prism
12.0.0, W-88 fixed instance, 16 GB heap). Sub-test A passed; sub-test B passed
with deviations; valid-address server-list ping/idle and single-player Open to
LAN were not reached because synthetic clicks on the GLFW window were
unreliable (cua-driver input quirk; many clicks only hovered or failed to
activate buttons; keyboard Tab/Enter used where possible).

- **A — launch to title without `--server`:** Prism launch 00:19:10.650,
  javaw PID 31224 created 00:19:42, title screen confirmed 00:24:19.061
  (~4m27–4m37s from javaw start, <=4m38s from Launch click).
  `tailcraft-helper` process count was 0 at four pre-join checks and the fresh
  client log had 0 helper stdout/stderr lines during startup (only mod-list
  entries) — no helper startup cost before joining.
- **B — invalid Tailcraft address:** saved server entry "W42 Invalid" with
  the valid 154-char address ending `...GQEv` (last `u` → `v`, confirmed in
  `servers.dat`). Connection attempt 00:42:12.025: helper spawned (first
  stderr line 00:42:12.098), DERP `derp-303` (fra), netcheck `udp=true`;
  00:42:12.604 `derp-303 does not know about peer [b8jf7], removing route`;
  00:42:22.102 helper `dial remote Minecraft port: context deadline exceeded`;
  00:42:22.116 vanilla `ServerStatusPinger` ERROR `Can't ping ... Connection
  reset`; second dial timeout 00:42:32.120. Helper shutdown logs 00:43:11.913
  (`age 1m0s`, `wg: Device closing/closed`, 59.82 s after spawn, matching the
  client's 60 s idle timeout); helper count 1 at 00:42:15 and 0 from 00:44:51
  onward. Visible result was the vanilla server-list red `Can't connect to
  server` on "W42 Invalid" (screenshot taken at 00:44:53, same screen state
  retained); no Tailcraft `SystemToast` or `Tailcraft connection failed` /
  `tailcraft.connect.failed` log line was observed in this path.
- **Not tested:** valid-address GUI Add Server server-list ping + idle-close on
  valid ping, Tailcraft resolve-failure toast path, singleplayer Open to LAN
  toggle/temporary address/chat [Copy]/world-close invalidation. Client closed
  gracefully (Alt+F4 00:47:40.296, `Stopping!` 00:47:41.796), Prism closed,
  all process checks 0 by 00:51:29.
- **Artifacts:** `/var/opencode-tmp/ws-20261220/uploads/w42gui-*`
  (`w42gui-report.txt`, `w42gui-client-latest.log` 1,757,709 bytes,
  `w42gui-log-excerpt.txt`, `w42gui-title-screen.png`,
  `w42gui-invalid-address-form.png`, `w42gui-failure-serverlist*.png`,
  timings/process-check/addresses files).


## CreateBetterFps vs Colorwheel source review and pack overlap (2026-12-20)

Read-only source review for candidate rows 173 (`create-better-fps`, installed)
and 176 (`colorwheel`, removed W-84). No runtime test, no pack change; the
current pack ships no shader mod (W-03/W-84), so Colorwheel would be inert.
Inputs: `MoePus/CreateBetterFPS` 1.21.1 branch `ebceb28` plus pinned jar
`createbetterfps-1.21.1-1.1.6.jar` (`Ky9tEdcm`); `djefrey/Colorwheel` master
`ce88ac6` (1.3.3) plus historical trial jar
`colorwheel-neoforge-1.3.2+mc1.21.1.jar`; pinned `create-1.21.1-6.0.10.jar`
(bundles Flywheel 1.0.6 and Ponder 1.0.82 per `META-INF/jarjar/metadata.json`);
pinned `flerovium-...-1.2.1-all.jar`, `sodium 0.8.15`, `immediatelyfast 1.6.15`,
`obe 1.2.16-patch.1`, `smart_bounds 1.1.0`, `entityculling 1.12.3`,
`badoptimizations 3.0.1`, `GPUBooster 1.3.2`, `AsyncParticles 21.1.4.14`,
`vista 6.1.0`. Bytecode scan covered 326 of 555 lock jars present in
`run/candidate-intake/artifacts/` plus the rendering/perf jars downloaded and
inspected above; 229 missing lock jars were not scanned, so the peer list is
complete for inspected mods only.

### What each mod actually does

| | CreateBetterFps 1.1.6 | Colorwheel 1.3.3 |
| --- | --- | --- |
| Layer | Create's catnip `SuperByteBuffer` CPU vertex path (Create BERs, contraptions, schematics/blueprint, Ponder, hat/armor overlays; 86 Create classes reference `SuperByteBuffer`) | Flywheel 1.0 backend for kinetic block-entity visuals + Iris shader pipeline (Colorwheel 1.3.2: 228 classes, 53 GLSL files) |
| Mixin/entry targets | 3 catnip mixins (`ShadedBlockSbbBuilder`, `SuperBufferFactory`, `SuperByteBufferBuilder`) swap in `SodiumByteBuffer implements SuperByteBuffer` | Registers `colorwheel:instancing` and `colorwheel:indirect` backends; extends Iris programs/SSBO/OIT/shadow/blend, adds shaderpack GLSL programs (fallback mode when pack lacks them) |
| Dependencies | `sodium` required `[0.8.14-beta.1,)`; `iris` optional `[1.8.8,)` (Modrinth text says Iris needed for 1.21.1) | `iris` required `[1.8.0,)`; `flywheel` optional; `sable` optional; `irisflw` (Iris Flywheel Compat) declared incompatible |
| Mechanism | Replays the quad template with Sodium `VertexBufferWriter`/`VertexFormatRegistry`/`NormI8`/`MatrixHelper`; writes native or Iris TERRAIN/ENTITY vertex formats; per-quad backface culling (perspective only), diffuse/light caching, fast math | Replaces Flywheel's draw managers with Iris-aware instancing/indirect pipelines; indirect adds GPU culling (+30% claim in instance-heavy scenes); patches Iris for Flywheel geometry |
| Sodium use | Built on Sodium API | Zero `sodium`/`embeddium` references in 1.3.2 jar |
| Active when | Always (Sodium present); largest gain when Flywheel backends are off, i.e. Iris shaderpack on without Colorwheel | Only when an Iris shaderpack is active and supported (or fallback); inert with no shaderpack |

**Verdict: not the same thing.** They optimize different render stacks that
only meet at Iris vertex-format/Iris pipeline knowledge. Stock Flywheel 1.0.6
marks `flywheel:instancing`/`flywheel:indirect` unsupported when
`ShadersModHelper.isShaderPackInUse()`; with Iris on and no Colorwheel, Create
falls back to its catnip `SuperByteBuffer` renderers, which is exactly what
CreateBetterFps accelerates. With Colorwheel installed, Flywheel (63 Create
`Visual` classes: belts, arms, shafts, gears, water wheels, trains, contraptions)
stays on through Colorwheel, so CreateBetterFps only covers the remaining
catnip paths. They are complementary and coexisted in earlier trial clients
(`run/gm/2026-12-13-promote-473/client-test/mods/` has both 1.1.5 and 1.3.2).

### What else in the pack does similar work

Same mechanism or target as CreateBetterFps:

- **Flerovium 1.2.1** (installed, same author MoePus): sibling mod, same
  technique — rewrites entity, item, block-breaking decal and particle rendering
  through Sodium `VertexBufferWriter` into vanilla/Iris vertex formats with
  fast math, backface culling and light caching. Different targets, zero
  overlap with `SuperByteBuffer`.
- **Sodium 0.8.15**: the base API/pipeline CreateBetterFps plugs into; not a
  duplicate.
- **ImmediatelyFast 1.6.15**: same family of vertex-submission batching for
  immediate mode (HUD, text, signs, maps, item buffers); no Sodium API, has
  Iris compat. CreateBetterFps's own page recommends it.
- **OBE 1.2.16**: also speeds block-entity rendering, but by caching/baking
  static BE renders rather than optimizing vertex writes; its Sodium reference
  is only the config screen.
- **Create Smart Bounds 1.1.0**: same Create BER cost target, culling side —
  shrinks Create BE render bounds/caching (arms, belts, chain conveyors, factory
  panels, PSI/deployers, rollers, frog ports).
- **EntityCulling 1.12.3**: async path-traced visibility culling of entities and
  block entities; removes work instead of speeding vertex writes.
- Adjacent but not the same: **GPUBooster 1.3.2** (vanilla `BufferBuilder` DSA
  upload, matrix math, SIMD frustum culling), **AsyncParticles 21.1.4.14** (GPU
  particle vertices), **BadOptimizations 3.0.1** (mostly non-rendering),
  **ModernFix/Lithium/FerriteCore/Saturn/C2ME** (memory/tick/chunk work).

Same role as Colorwheel:

- **Nothing in the current pack.** No Iris/Luxium/Oculus, no shaderpack, no
  Iris Flywheel Compat (explicitly incompatible with Colorwheel, not shipped).
  Luxium and Iris were removed in W-84/W-88, Enhanced Celestials 2 Shader
  Support in W-84. Flywheel itself is bundled inside `create-1.21.1-6.0.10.jar`.
- Vista 6.1.0 is a content mod (TVs, mirrors, projectors) that Colorwheel only
  carries compat code for; it does not replace Flywheel or Iris.

**Not verified here:** no in-game FPS A/B, no boot with Iris/Colorwheel, and no
check of CreateBetterFps 1.1.6 against the current Sodium 0.8.15 beyond reading
its version range.

<a id="w91-iris-restore-and-nowheel-2026-12-20"></a>
## W-91 Iris stack restore and Create: Nowheel add (2026-12-20)

Status: owner requested restoring the pre-W-84 shader stack (replacing removed
Luxium) and adding Create: Nowheel. Source changes, pair/ZIP rebuild, dedicated
fresh+restart boots and local client construction completed; shader-on
rendering, FPS and human play remain W-03/W-07.

### Restored pre-W-84 Iris stack (from commit `4c89b43` lock/manifest)

| Project | Pin | Side | Metadata check |
| --- | --- | --- | --- |
| `iris` (YL57xq9U) | `iris-neoforge-1.8.14-beta.1+mc1.21.1.jar` (`KduFYu4t`) | CLIENT | latest 1.21.1 NeoForge build (2026-06-13); JAR declares minecraft `[1.21,1.21.1)`, embeddium incompatible (not installed), no Sodium pin |
| `colorwheel` (BzHgFoGz) | `colorwheel-neoforge-1.3.3+mc1.21.1.jar` (`jDPIQMH7`) | CLIENT | requires iris `[1.8.0,)`; optional flywheel `[1.0.0,2.0.0)` (pack 1.0.6 via Create), sable `[1.1.1,)` (pack 2.0.6); incompatible `irisflw` (absent) |
| `complementary-reimagined` (HVnmMxH1) | `ComplementaryReimagined_r5.10.1.zip` (`fokAwHpM`) | CLIENT | reference-only external download; W-37 terms unchanged, disabled by default |
| `euphoria-patches` (4H6sumDB) | `EuphoriaPatcher-1.11.7-r5.10.1-neoforge.jar` (`f3XBhmT4`) | CLIENT | matches Complementary r5.10.1 |
| `enhanced-celestials-2-shader-support` (6cEnKtmZ) | `Enhanced-Celestials-2-Shaders-NeoForge-1.21.1-2.0.0.4.jar` (`YySsQkKF`) | BOTH | requires iris `[1.8.14-beta.1,)`, sodium `[0.8.0,)`, dataanchor `[2.0.0.18,)`, corgilib `[5.0.0.9,)`, EC2 core `[2.0.3.1,)`; all satisfied (Sodium 0.8.15, Data Anchor 2.0.0.18, CorgiLib 5.0.0.10, EC2 core 2.0.3.4) |
| `irisbonk` (28XrxART) | `iris_bonk-1.21.1-0.1.5-neoforge.jar` (`sWjNqN1x`) | CLIENT | requires iris `[1.8,)` |

Registry builder stale `REMOVED_SLUG` entries for these six removed. No
Iris/Colorwheel config overrides existed in the pre-W-84 tree to restore.

### Create: Nowheel add

- Modrinth project `c47YxuuI` (`nowheel`, "Create: Nowheel"), version
  `3NKOvEei` `2.1.1+1.21.1neoforge`, file
  `nowheel-2.1.1+1.21.1neoforge.jar`, 86,568 bytes, SHA-512
  `87e71aa5c7db450c4f42242922cf192537be99ff041ae8c959c219938ddebc06455858693afe9a536c8d7fcfd6fda136a8d0f017c050e4f27d04350b7cb43956`,
  SHA-1 `83c6885a3e980ffbd458e89b6e5bcceb410e6840`, MIT, client-only
  (`server_side: unsupported`); staged at
  `run/candidate-intake/artifacts/nowheel-2.1.1+1.21.1neoforge.jar`. Lock URL
  uses literal `+` so Pakku exports `%2B` (W-87 rule).
- Required deps: NeoForge `[21.1.219,)` (pack 21.1.266), Create `[6.0.10,)`
  (pack 6.0.10), EntityCulling `[1.11.2,)` (pack 1.12.3); optional Cloth
  Config `[15,)` (pack 15.0.166). No Sodium dependency.
- Behavior: visibility/tick/distance culling for Create Flywheel visuals and
  EntityCulling integration, plus the EntityCulling + Sable disappearing-mob fix;
  config defaults `overrideEntityCulling=true`, `tickCulling=false`,
  `distanceCulling=false`, `forceRemoving=false` (potential-fidelity options
  off). Mixes Flywheel base visual/storage, EntityCulling and vanilla
  BE/renderer dispatcher; no direct Create/Smart Bounds mixin targets, so it
  coexists with Create Smart Bounds (Belt/Chain conveyor AABBs credited).
  README notes `flywheel:indirect` is needed for best results and Colorwheel
  1.3+ when shaders are on, both satisfied by restored Colorwheel 1.3.3.
- Added to lock/manifest as project `nowheel` CLIENT and
  `research/candidate-trials/build_mod_registry.py` `DIRECT_FILES`. Lock and
  manifest projects 555 → 562; registry CSVs 800 / 631 pack rows.

### Build and verification

- Fence: `.venv/bin/python tools/check.py --self-test` and
  `.venv/bin/python tools/check.py` passed (Ruff, pins/checksums, CSV schemas,
  Pakku metadata, unit tests).
- Pair built with `tools/build-pakku.sh` (Pakku 1.5.0, Java 25) from
  `/var/opencode-tmp/diorama-20261215/private` under `tools/heavy-jvm.py` into
  `/var/opencode-tmp/w90-20261220/pair/`:
  - `client.mrpack` 40,953,948 bytes, SHA-256
    `2027cedde09d0138226c2b018d215951b0077001e8d97f23eaabd3338b642601`, 626
    files (includes iris, colorwheel, iris_bonk, nowheel, EC2 shaders,
    EuphoriaPatcher and `shaderpacks/ComplementaryReimagined_r5.10.1.zip`).
  - `server.mrpack` 40,925,451 bytes, SHA-256
    `cea5d7ed69de0e71c3f1633e58b4608a3678d41aa852a253e7d91229c74fce81`, 576
    files (EC2 core/default events/shaders only; no client graphics mods).
- Server ZIP built with `tools/build-server-zip.py --java` Java 21:
  `/var/opencode-tmp/w90-20261220/server.zip`, 1,593,157,279 bytes, SHA-256
  `db742a9351bf0ec99adf06ad8a64177b8ec3940333e9d17850458277b15c96f3`,
  1,544 entries, 580 server mods.
- Dedicated boot on a fresh extraction (`srv2`, Java 21, `-Xmx8G`,
  `-XX:-UseBASE64Intrinsics`, ports 25600/24600):
  `Done (144.017s)`, `save-all flush`, `stop`, all dimensions saved, exit 0
  (`/var/opencode-tmp/w90-20261220/boot3.log`). Restart boot on `srv`
  (ports 25599/24599): `Done (78.957s)`, all dimensions saved, exit 0
  (`boot2.log`). No mod-dependency or mod-load errors. An earlier `srv` fresh
  attempt hit the shared host's voicechat UDP port 24454 in use and the JVM
  disappeared before the harness could stop it cleanly; the configs were moved
  to private ports and both documented boots completed cleanly.
- Local client construction on the agent machine (fresh directory, Xvfb
  llvmpipe, Java 21, `-Xmx4096M`): reached title-screen resource reload and
  atlas creation with no mod-load error screen; log shows Iris 1.8.14-beta.1,
  Colorwheel 1.3.3 (`Is OIT supported: true`), Nowheel 2.1.1
  (`Nowheel loaded`, `Nowheel Sable compat active`, `Overriden Entity Culling
  whitelist`), Iris Bonk and Euphoria Patcher loaded; no Nowheel/Colorwheel/Iris
  mixin errors in `/var/opencode-tmp/w90-20261220/client.log`. Screenshot
  capture was skipped (PIL unavailable in the shell); a full local join was not
  attempted (RAM-bound per W-88).

### Unresolved

- Shader-on rendering, Colorwheel/Nowheel FPS effect, and workstation play
  remain W-03/W-07; no shader-on test was possible on llvmpipe GL 4.5.
- Distribution gate stays blocked; restored Iris/Colorwheel/Nowheel are
  Modrinth lock references (unmodified, no rehosting) and Complementary stays
  W-37 reference-only.

<a id="nowheel-conflict-check-2026-12-20"></a>
## Nowheel conflict check vs CreateBetterFps, Smart Bounds and EntityCulling (2026-12-20)

Status: source/bytecode review plus local client construction; no hard mixin
conflicts found. In-world workstation run was prepared but not executed because
the shared `heavy-jvm` runtime lock was held by another lane's long-running
dedicated server; no server was booted outside the lock.

### Mixin target overlap (pinned jars)

| Pair | Shared targets | Result |
| --- | --- | --- |
| Nowheel 2.1.1 vs CreateBetterFps 1.1.6 | none (catnip `ShadedBlockSbbBuilder`/`SuperBufferFactory`/`SuperByteBufferBuilder` vs Flywheel/EntityCulling/vanilla targets) | Compatible, additive: Nowheel culls whole visuals/block entities; CreateBetterFps speeds the remaining catnip `SuperByteBuffer` vertex path |
| Nowheel vs Smart Bounds 1.1.0 | none (Smart Bounds targets 11 Create BE classes; Nowheel has no Create mixins) | No mixin conflict; see AABB duplication below |
| Nowheel vs EntityCulling 1.12.3 | `Entity`, `BlockEntity`, `BlockEntityRenderDispatcher` (+ Nowheel patches EntityCulling classes directly) | Intentional integration, not a hard conflict; see behavior changes below |
| Nowheel vs Colorwheel 1.3.3 (also in pack) | Flywheel `BlockEntityStorage`, `EntityStorage` (`createRaw`/`willAccept` HEAD injects); Colorwheel injects `createRaw` HEAD | Designed together; Nowheel's `legacy_removing` code only acts when the backend id path is `indirect` (`flywheel:indirect`/`colorwheel:indirect`) or `forceRemoving=true`, otherwise it returns early |

Details:

- **EntityCulling.** Nowheel requires EntityCulling `[1.11.2,)` (pack 1.12.3)
  and its targets exist in 1.12.3: `CullTask.cullBlockEntities`/`closerThan`,
  `Config.hitboxLimit`, `EntityCullingModBase.prefetchBlockEntityData`/
  `clientTick`/`blockEntityWhitelist`, `EntityCullingMod.setupAABB`. Both mods
  inject cancellable HEAD handlers into `BlockEntityRenderDispatcher.render`;
  neither uses `@Overwrite`. With defaults (`overrideEntityCulling=true`)
  Nowheel removes `create:rope_pulley` and `create:hose_pulley` from
  EntityCulling's block-entity whitelist on first client tick, treats
  Flywheel-visual-only block entities as renderable for EntityCulling's
  prefetch, raises EntityCulling's `hitboxLimit` to at least 1000, and
  redirects the block-entity `closerThan` call for distance culling. One
  behavioral difference: Nowheel's dispatcher HEAD cancel does not check
  `shouldRenderOffScreen` (EntityCulling's own handler does), so a culled
  `shouldRenderOffScreen` block entity that is not whitelisted/forced-visible
  could be skipped where EntityCulling alone would render it. Turning
  `overrideEntityCulling=false` stops the whitelist change only; the other
  EntityCulling mixins stay applied.
- **Create Smart Bounds.** No shared classes. Nowheel
  `compat/create/CreateBoxes` ports Smart Bounds' AABBs for belt controllers,
  chain conveyors and tracks (plus its own water-wheel box) and
  `EntityCullingModMixin.setupAABB` HEAD returns them for Create
  `CachedRenderBBBlockEntity` instances instead of EntityCulling reading
  `getRenderBoundingBox()`. Smart Bounds' mixins still apply to
  `createRenderBoundingBox`/`getRenderBoundingBox` and cover the other Create
  BEs (arm, factory panel, PSI, deployer, roller, frog port, ejector,
  schematicannon), so the two are compatible but duplicate AABB logic for
  EntityCulling on belt/chain-conveyor/track; a future Smart Bounds change
  would not automatically flow into Nowheel's copies.
- **CreateBetterFps.** Zero shared target classes or config interaction.
  CreateBetterFps optimizes Create's catnip `SuperByteBuffer` renderers;
  Nowheel culls Flywheel visuals and block entities through Flywheel/
  EntityCulling. No conflict expected; both benefit from the restored
  Colorwheel/Iris stack when shaders are on.
- **Colorwheel.** Nowheel's `legacy_removing` storage mixins share
  `BlockEntityStorage`/`EntityStorage` with Colorwheel's shader-material
  injection but gate on the indirect backend id and only cancel culled
  entries; both are HEAD injects without `@Overwrite`. Nowheel's README
  requires indirect Flywheel and Colorwheel 1.3+ under shaders, matching the
  restored Colorwheel 1.3.3. Local client startup applied both without mixin
  errors.

### Runtime evidence

- Local client construction on the agent machine (W-91 626-file client on
  Xvfb llvmpipe, `/var/opencode-tmp/w90-20261220/client.log`) loaded Nowheel
  2.1.1, EntityCulling 1.12.3, Smart Bounds 1.1.0, CreateBetterFps 1.1.6 and
  Colorwheel 1.3.3 with no mod-load error and no mixin apply failures for
  these mods; log lines `Nowheel loaded`, `Nowheel Sable compat active`,
  `Overriden Entity Culling whitelist`, `Is OIT supported: true`.
- In-world workstation LAN run (shaders off) — PASS, 2026-12-20: after the
  other lane released the runtime lock, the W-91 server (`srv2`, fresh W-91
  world, `online-mode=false`, `white-list=false`, ports 25565/24599) was run
  under `heavy-jvm` and a fresh Prism instance
  `mineaeronatics-ws-20261220-w91` on `DSKT-Quang` (imported from the W-91
  client MRPACK, SHA-256 `2027cedd…`, 626 jars, Temurin Java 21.0.13.1,
  `-Xms16384M -Xmx16384M`, `UseBASE64Intrinsics = false` verified, RTX 4070 /
  OpenGL 4.6.0) joined over LAN `192.168.0.71:25565`.
  - Timeline: launch 02:59:02, client connect 03:05:42, in-world from
    03:06:04, close request 03:13:06 (`Stopping!` 03:13:06.166); 6m52s–7m02s
    in-world. Server: `Crunchmybeloved [/192.168.0.209] logged in`, Sable
    UDP authentication complete, `lost connection: Disconnected` 03:13:08,
    clean stop 03:17:53 exit 0 with all dimensions saved.
  - Mods loaded: Nowheel 2.1.1 (`Nowheel loaded`, `Nowheel Sable compat
    active`, `Overriden Entity Culling whitelist`), EntityCulling 1.12.3
    (`Shutting down culling task!`, F3 `[Culling]` active: Ticked Entities 2
    Skipped 210→293), Smart Bounds 1.1.0 (config factory, no errors),
    CreateBetterFps 1.1.6 (only benign refmap warning), Colorwheel 1.3.3
    (`Is OIT supported: true`), Iris 1.8.14-beta.1 (`Shaders are disabled
    because no valid shaderpack is selected`, pipeline created for overworld),
    Flywheel 1.0.6.
  - No fatal errors, no mixin apply failures, no crash report and no hs_err
    files. Known noise only: Mixin Helper audit reflection errors (752 lines
    at startup, pre-existing), 17 `GL_INVALID_VALUE Invalid texture format`
    GlDebug lines during resource reload before join (none after join), 5
    ModernFix wrong-thread layer warnings (Magic Mirror/Tombstone), Vista's
    Iris visual-issues note, and benign missing-refmap warnings.
  - For shaders-off, Flywheel logged expected fallback `Flywheel backend fell
    back from 'colorwheel:indirect' to 'flywheel:indirect'` three times
    (Colorwheel backends are only supported with a shaderpack); that keeps
    Nowheel's indirect-path code active via `flywheel:indirect`. No error
    mentioned Nowheel/Smart Bounds/CreateBetterFps/EntityCulling/Flywheel
    culling failures.
  - F3 at 03:07:25: 73 fps (T: 120 vsync, GPU 20%), Mem 70%
    11472/16384 MB, Culling last pass 0.66ms/0.38ms; at 03:11:30: 88 fps
    (GPU 26%), Mem 57% 9386/16384 MB, Ticked Entities Skipped 293.
  - Player spawned in `skylands:floating_golden_islands` at
    (-2500, 40700000, 10500), so no Create block entities were nearby
    (`Rendered Block Entities: 0 Skipped: 0`). Client evidence saved on
    `DSKT-Quang` under
    `C:\Users\nguco\.t3\scratch\2026-12-20-act-as-the-test-sub-6e421b50`
    (`shaders_off_latest.log` 2,671,433 bytes, PrismLauncher log, three
    in-world/F3 PNGs); server log
    `/var/opencode-tmp/w90-20261220/server-ws.log`.
- In-world workstation LAN run with shaders ON and placed Create machines —
  PASS, 2026-12-20: the same fresh Prism instance (626 jars, Java 21.0.13.1,
  16 GB, RTX 4070) launched with `ComplementaryReimagined_r5.10.1.zip` selected
  in `config/iris.properties` (file 567,666 bytes, SHA-1 `7fc947d1…`, exact
  match; original shaders-off config restored after exit).
  - Test site built by server console at a smooth-stone platform (100,150,93
    player view) with ~20 Create blocks placed with `/setblock`: belt, shaft,
    cogwheel, gearbox, creative_motor, mechanical_press, mechanical_mixer,
    deployer, mechanical_arm, mechanical_roller, package_frogport, packager,
    factory_gauge, rope_pulley, hose_pulley, fluid_tank, steam_engine,
    water_wheel and chain_conveyor (initial `create:roller`/`frogport`/
    `factory_panel` ids were rejected and replaced with `mechanical_roller`/
    `package_frogport`/`factory_gauge`), plus a 6-block cluster ~40 blocks
    away at z=60; `forceload add 80 80 120 120`.
  - Timeline: launch 03:54:20, connect 03:59:22, join 03:59:31, teleport to
    `100.500 / 150.00000 / 93.500` facing the row, Sable UDP authentication
    complete 03:59:56, graceful close 04:08:15, disconnect 04:08:19 (~8m21s
    in-world); server stopped 04:08:28 exit 0 with all dimensions saved.
  - Shaders really active: `Using shaderpack:
    ComplementaryReimagined_r5.10.1.zip`, profile `HIGH`, Euphoria Patcher
    defines applied, Iris pipeline created for overworld; no shader
    compile/link failures (only 4 unresolved-uniform warnings and 3
    block-ID-map parse warnings).
  - Flywheel/Colorwheel: `Is OIT supported: true`; Colorwheel pipeline data
    created for `IrisRenderingPipeline`; debug.log shows active
    `colorwheel:indirect` pipeline compiles (`colorwheel:internal/indirect/...`,
    `pipeline/indirect/clrwl_gbuffers/...`, `.../clrwl_shadow/...`) and no
    `colorwheel:indirect -> flywheel:indirect` fallback warning. Nowheel
    loaded (`Nowheel loaded`, Sable compat, whitelist override); Smart Bounds
    mixins applied (`ChainConveyorBlockEntityMixin`); EntityCulling 1.12.3
    active; CreateBetterFps 1.1.6 only benign refmap warning.
  - F3: 47 fps early / 51 fps settled at 04:07:57 (GPU 73–79%, T: 120 vsync,
    p50 57→69, p99.5 18→20), Mem 68% 11,160/16,384 MB → 88%
    14,512/16,384 MB; `[Culling] Last pass: 2.12ms/0.54ms`, **Rendered Block
    Entities: 33 Skipped: 156**, Rendered Entities: 3 Skipped: 0, Ticked
    Entities: 1 Skipped: 315. Lower fps than shaders-off (73–88) is expected
    with Complementary HIGH enabled.
  - Screenshots show the full row of placed Create machines rendered with
    correct models, shadows and lighting under active Complementary sky/clouds;
    no missing, black or culled-away machines in view. The far 40-block
    cluster was behind/outside the camera view and was not visually inspected.
  - No FATAL, no mixin apply failures, no crash-reports, no `hs_err_*`, and no
    in-world ERROR/Exception lines mentioning these mods, culling or
    rendering; only unrelated recipe-viewer/CraftPresence noise. A stray
    Windows UAC prompt briefly paused the game at 03:56/04:04; not mod-related.
  - Client evidence under `C:\Users\nguco\.t3\scratch\2026-12-20-act-as-the-test-sub-6e421b50`:
    `shaders_on_latest.log`, `shaders_on_debug.log`,
    `shaders_on_PrismLauncher-0.log`,
    `shaders_on_inworld_f3.png`, `shaders_on_inworld_f3_settled.png`,
    `shaders_on_inworld_regular.png`. Server log:
    `/var/opencode-tmp/w90-20261220/server-ws.log`.

<a id="w91-far-cluster-shader-fps-matrix-2026-12-20"></a>
## W-91 far-cluster verification and shader-FPS tuning matrix (2026-12-20)

Status: far-cluster visual/culling check passed; shader profile and Nowheel
config tuning measured on the workstation; no pack change applied because none
showed a settled FPS gain. Client test conditions: fresh Prism instance
`mineaeronatics-ws-20261220-w91` on `DSKT-Quang` (Ryzen 5 5600X, RTX 4070,
Temurin 21.0.13.1, 16 GB heap, `-XX:-UseBASE64Intrinsics`, window 2293x892,
`maxFps=120`, vsync on, renderDistance 12, simulationDistance 12, Sodium
defaults) over LAN to the W-91 `srv2` server on port 25565. Test site: smooth
platform at (100,150,93) with the near row of ~20 Create blocks at z=100 and
the far cluster of 7 Create blocks at z=60 (~26-33 blocks away). Each arm was
a separate fresh launch with shaders set to Complementary Reimagined r5.10.1;
Iris reported the expected `Profile:` line and `Using shaderpack:` in every
arm; Colorwheel pipeline data was created with no Flywheel backend fallback or
Colorwheel/Flywheel errors; no shader compile/link failures, no FATAL, no mixin
apply failures, no crash-reports and no `hs_err` files.

### Far cluster (Arm 1, HIGH profile, Nowheel defaults)

| View | XYZ / yaw | F3 Culling BE rendered/skipped | Visual |
| --- | --- | --- | --- |
| Near row, facing south | 100.5 / 150 / 93.5, yaw 0 | 33 / 156 | all near-row machines rendered correctly |
| Near far cluster, facing north | 100.5 / 150 / 67.5, yaw 180 | 39 / 45 | all 7 far-cluster machines (mechanical arm, casings, rollers/frogport, pulleys, water wheel) rendered up close, lit/textured, none missing/black |
| Near row, facing north (33 blocks) | 100.5 / 150 / 93.5, yaw 180 | 36 / 51 | far cluster rendered at centre, none invisible/black |

Culling stats changed with camera view (33/156 → 39/45 → 36/51), confirming
EntityCulling/Nowheel visibility culling reacts while the far cluster still
renders correctly under shaders. Arm 2 (Nowheel `tickCulling=true`,
`distanceCulling=true`) reported 30 rendered / 159 skipped at the near-row
view; the far cluster was not re-checked there. Screenshots:
`arm1_A1.png`, `arm1_A2.png`, `arm1_far_near.png`, `arm1_far_fromrow.png`.

### Shader-FPS matrix (near-row viewpoint, 2293x892)

| Arm | Setup | Settled A3 fps (GPU%) | p50 / p98 / p99.5 (A3) | BE rend/skip | Shader/Iris notes |
| --- | --- | --- | --- | --- | --- |
| 1 | HIGH profile, Nowheel defaults | 50 settled (A2; A3 not captured) | 64 / 24 / 22 (A2) | 33 / 156 | baseline control |
| 2 | HIGH + Nowheel `tickCulling=true`, `distanceCulling=true` | 51 (77%) | 68 / 29 / 27 | 30 / 159 | `Profile: HIGH`; no shader errors |
| 3 | MEDIUM profile + Nowheel tuned | 48 (58%) | 64 / 33 / 30 | 30 / 159 | `Profile: MEDIUM`; no shader errors |
| 4 | LOW profile + Nowheel tuned | 51 (61%) | 74 / 34 / 32 | 30 / 159 | `Profile: LOW`; no shader errors |

Early A1 captures (~48 s after in-world) were 35–55 fps while memory/world
state warmed (Mem 45–56%); A2/A3 settled at Mem 73–89% of the 16 GB heap and
`Allocated 100% 16384MB` with ~190–360 MB/s allocation. Settled average fps
was 48–51 across HIGH/MEDIUM/LOW, i.e. within run-to-run noise. Lowering the
profile from HIGH to MEDIUM/LOW reduced GPU load from 77–79% to 58–61% and
slightly raised p99.5 (27 → 30–32), but did not raise average fps, pointing to
a CPU/memory-bound limit in this scene/resolution rather than GPU. Nowheel
`tickCulling`/`distanceCulling` gave no FPS gain over defaults (51 vs ~50) and
change culling/ticking behaviour, so the defaults stay off.

### Disposition

- No pack config or override change: keep Complementary default profile (HIGH
  when selected), shaders off by default, and Nowheel defaults
  (`overrideEntityCulling=true`, `tickCulling=false`, `distanceCulling=false`).
- Far-cluster rendering/culling is verified; lower-profile GPU headroom may
  help weaker GPUs but is not validated on the 5-year-old laptop target, and no
  settled avg-FPS gain was measured here.
- Workstation configs restored after the matrix (`iris.properties` shaders off,
  `nowheel.json` defaults, shader option `.txt` removed); no Prism/javaw
  processes remain. Artifacts on `DSKT-Quang` under
  `C:\\Users\\nguco\\.t3\\scratch\\2026-12-20-act-as-the-test-sub-6e421b50`
  (`arm1_*`..`arm4_*` logs and screenshots); server log
  `/var/opencode-tmp/w90-20261220/server-ws.log`. Server stopped cleanly at
  05:29:31 PST (exit 0, all dimensions saved) and the heavy-JVM lock/port were
  released.
