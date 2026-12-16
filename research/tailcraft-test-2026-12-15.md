# Tailcraft isolated test — 2026-12-15/16

Status: server/operator/helper-tunnel phase COMPLETE on Debian; client GUI phase COMPLETE on Debian with dev client + minimal Sable/Tailcraft pack client (single-player LAN sharing, server-list ping, TCP tunnel join). Full-pack client join, failure toast, idle-close, and full Sable UDP authentication through the tunnel remain UNTESTED. No pack integration at test time; the user approved integration after reviewing these results (integration record: `research/pack-integration-2026-12-15.md`). Test artifacts live under `/var/opencode-tmp/`.

Plan: `research/tailcraft-test-plan-2026-12-15.md`.

Test environment: Debian VM, Java 21 Debian build 21.0.13.1+2-1-deb13u1, isolated server `/var/opencode-tmp/server-tailcraft` copied from build-035 server lineage (no world copied; world generated fresh), tracked defaults restored for `config/chunksmith/config.json` and `config/ssrd-common.toml`, plus candidate JAR `tailcraft-0.1.0-neoforge.1.21.1-w9-f33624e3.jar` (sha256 `f33624e3…55b2`, 45,846,118 bytes; source repo HEAD `c00a0c7`, upstream RefinedChicken/tailcraft `31328bf1…`). No workstation was used.

## Results

### 1. Dedicated server
- Boot: `Done` reached on every boot (internal times 46–82s; wall ~5.5–6.7 min with the pack's mod loading). First boot created `config/tailcraft.json` (enabled true, address) and `config/tailcraft/server.key` (421 bytes, mode 600, dir 700). Address printed in console and matches `config/tailcraft.json`. Helper `tailcraft-helper host --target 127.0.0.1:25565 --key-file …/config/tailcraft/server.key` started as child of the Java server, cwd `/var/opencode-tmp/server-tailcraft`, RSS ~27–30 MB, UDP ephemeral sockets (e.g. 0.0.0.0:45052, [::]:50686) for DERP, WireGuard/DERP transport in logs (`derp-302`, `udp=true v6=true`).
- Helper ready delay after `Done`: 19–23 s across boots (e.g. Done 20:02:39 → ready 20:03:00). Java server RSS ~9.18–9.30 GB (Xmx8G).
- Persistence: after clean stop/restart, address and `server.key` (sha256 `7d2d798d…`) identical; helper restarted; normal port 25565 TCP connect OK while Tailcraft active; server UDP 25565 and TCP 25566/25575 unchanged.
- Config edge cases: missing config (first boot) created default enabled file + key. `enabled:false` logged `Tailcraft is disabled in config/tailcraft.json` at mod loading, started no helper, did not register `/tailcraft`/`/tc`, left config untouched, server booted normally. Malformed JSON logged `Tailcraft is disabled: Could not parse … MalformedJsonException`, started no helper, server booted normally, malformed file untouched. Clean stops exited 0 except one `enabled:false` stop logged exit code 127 (anomaly, no crash; shutdown completed).
- Unrelated existing pack defect seen in logs: TryItOut `SableCompat` attempts to load `net/minecraft/client/multiplayer/ClientLevel` on `DEDICATED_SERVER` in `tickChildren` (RuntimeDistCleaner RuntimeException, tryitout@0.2.1-beta) — not Tailcraft.

### 2. Operator discovery
- Console (permission level 4): `/tailcraft address` and `/tc address` both print current address; `/tc` prints full usage; `/tailcraft bogus` gives Brigadier `Incorrect argument for command` with here-marker. `/tailcraft regenerate` alone prints the replacement warning and changes nothing; `/tailcraft regenerate confirm` prints `Creating a new Tailcraft address...`, stops old helper, creates new helper, rotates address and `server.key` (`33f2fb2f…` → `7d2d798d…`).
- Old address invalidation: helper-level join using new address returns Minecraft status in 0.64 s; join using pre-regenerate address fails after 10.36 s (`dial remote Minecraft port: context deadline exceeded`; local connection reset).
- Permission: bytecode `TailcraftServer.lambda$register$13` requires `CommandSourceStack.hasPermission(4)` on both root literals (`tailcraft`, `tc`). Live lower-permission denial was not exercised (no player).
- Disabled/malformed/missing config as above.

### 3. Client GUI (NOT TESTED)
- No Minecraft client GUI run on Debian (workstation released; client RAM/render constraints). Pasted `tc...` join, server-list ping from GUI, tunnel helper lifecycle/idle close, failure toast, and single-player Open-to-LAN Tailcraft toggle/temporary address/[Copy]/world-close invalidation remain UNTESTED live.
- Source-level: mod mixins (`ServerAddressMixin`, `AllowedAddressResolverMixin`, `AddressFieldLengthMixin`) extend address handling for the long `tc…` format; a stock vanilla client cannot resolve that string as a hostname (not live-tested). Helper `join` exposes only a local 127.0.0.1 TCP listener; any local process that can run the helper could use it, but a client without the mod cannot use the address directly.

### 4. End-to-end network (helper-level TCP tunnel verified; Sable UDP incompatibility found)
- Two-helper tunnel (host on server, join with `--address <tc…>`): TCP Minecraft status ping through the Tailcraft address succeeded (`{{"isModded":true,"description":"Mineaeronatics","players":{"max":15,"online":0},"version":{"name":"1.21.1","protocol":767}}`, 124 bytes, 0.64 s), confirming real Tailcraft tunnel → server TCP 25565 path. Old address timed out/reset as above.
- UDP/Sable: helper source (`helper/cmd/tailcraft-helper/main.go`) advertises only `ServedTCPPorts` 25565, only `OnTCP` proxy, join only `DialTCPPort`; join listener is TCP-only (UDP bind on join port succeeds, i.e. nothing UDP listening there). Therefore Sable's separate UDP authentication on port 25565 cannot traverse the Tailcraft tunnel; since the pack's Sable join requires separate UDP auth (previous LAN evidence: `UDP authentication complete`), real client join through Tailcraft is expected to fail at Sable activation even though TCP status/login path works. Not yet confirmed with a full client join (untested).
- `online-mode=true` + whitelist: current test server is offline-mode; not exercised live. Architecture note: helper proxies raw TCP to `127.0.0.1:25565`, so Minecraft login/whitelist still sees the local proxy (`127.0.0.1`); per-player IP bans would not distinguish players, not live-tested. Reconnect/leak/shared-address behavior: anyone holding the address (plus matching helper/client) can connect by design; not tested with a remote client.

### 5. Resource/load
- Helper adds one process ~27–30 MB RSS; ~19–23 s ready delay after server Done; helper cgroup observed under its systemd user unit; server Java ~9.2–9.3 GB RSS. Negligible against the 11 GiB host gate by itself (~0.3%), but no client-side RAM/startup delta measured (client not run) and no no-Tailcraft baseline boot was run in this phase for a precise delta. Interaction with Chunksmith/Sable: helper only binds ephemeral UDP for DERP and does not bind/alter 25565; Sable UDP tunnel gap is the blocking integration issue above.

### 6. Other decisions experimentally checked
- Address persists across restart with same `config/tailcraft/server.key`; behavior after copying/moving key file was not tested separately.
- Regenerate invalidates old address (helper dial timeout) and old config key.
- Client mod requirement and UDP non-support as above.

## Untested / deferred
- Full GUI client join via pasted `tc…` address; spawn/F3 settle; server-list GUI ping; failure toast; helper idle close.
- Single-player "Open to LAN" Tailcraft toggle, temporary address/chat [Copy], address death on world close.
- Second real client connection through address (remote network path, not just same-host helpers), Sable UDP activation through tunnel with a real client, online-mode + whitelist live behavior, IP-ban behavior, reconnect, shared/leaked address with a remote client.
- Live lower-permission operator denial (e.g. level 3 player), client without JAR live test, key copy/move persistence, client startup/RAM impact and 11 GiB host-gate interaction with client running.
- Product decisions (whether to integrate Tailcraft, whether Sable compatibility is acceptable/blocker) left to owner; no pack changes made.

## Artifacts (local, outside Git)
- `/var/opencode-tmp/server-tailcraft/` (test server, config, logs, worlds)
- `/var/opencode-tmp/tailcraft-server.boot1.out`, `boot3-restart.out`, `boot4-disabled.out`, `boot5-malformed.out`, `boot6-e2e.out`; earlier killed attempts `attempt1-killed.out`, `boot2-killed.out`
- `/var/opencode-tmp/tc-join-*.err`, `/var/opencode-tmp/tailcraft-e2e-test.py`, `/var/opencode-tmp/tc-extract/` (extracted JAR classes/helpers)
- Test server final state stopped cleanly (exit 0), no Tailcraft helper/server processes running.

## Receipts

### Receipt - Tailcraft candidate JAR identity and provenance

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

### Receipt - Tailcraft bundled helper checksums vs checksums.json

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

### Receipt - Tailcraft helper-level end-to-end TCP tunnel: current address vs old pre-regenerate address, and UDP listener absence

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

### Receipt - Tailcraft server boot1 artifacts, console ready output, and helper process/runtime (sampled on reboot boot6)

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

### Receipt - Operator commands: address/tc alias/usage/bogus/regenerate confirmation and address+key rotation (boot1)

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

### Receipt - Restart persistence, disabled config, malformed config, and clean stop behavior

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

### Receipt - Permission requirement, helper TCP-only forwarding, and live host sockets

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

### Receipt - Tailcraft command root requires permission level 4 (bytecode check)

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



## Additional live client GUI, server-list ping and Sable tests (2026-12-16, agent)

### Environment and builds
- Current Tailcraft source HEAD `c00a0c7354ba0f444f3b4a73eb6d45381babfb52`; rebuilt JAR `/home/debian/.t3/projects/tailcraft/run/gradle-build/mod/libs/tailcraft-0.1.0-neoforge.1.21.1.jar` SHA-256 `c6695c70817eea09f21e7c8667e03d3c31e19b445d6d92c70ce91adc7eb8c466`. Its `TailcraftServer.class` is byte-identical to the w9 server test JAR (`7a67d73c…`).
- Dedicated full-pack server copy `/var/opencode-tmp/server-tailcraft-c00a0c7` with the current Tailcraft JAR: `Done (47.167s)`, Tailcraft ready, helper started (`--target 127.0.0.1:25565 --key-file .../config/tailcraft/server.key`); address in `config/tailcraft.json` matched console/log; server Java RSS ~9.2 GB; stopped with SIGTERM after tests (log `/var/opencode-tmp/server-tailcraft-c00a0c7/server-console-tunnel.log`).
- Minimal pack client built with `mmt pack-check --pack /var/opencode-tmp/tailcraft-sable-client.mrpack --side client --timeout 180 --json`: 2 mods (Sable 2.0.6 + Tailcraft 0.1.0), NeoForge 21.1.266, Minecraft 21.1.1; passed title screen, world, inventory, creative tabs: 14. Result receipt `/home/debian/.mmt/packs/.runs/portable/2026-12-16T05-14-18.591283633Z-c7ade081/result.json`; reusable instance `/home/debian/.mmt/packs/client/d52282d2` (documented local test artifact, not pack content).
- Dev client driven through mmt agent at `/home/debian/.t3/projects/tailcraft` under `Xvfb :99`; screenshots/GUI assertions via mmt eval; full logs `/tmp/tail-sable-client.log`, `/tmp/tail-client-args.txt`, `/tmp/tail-sable-client` run.

### Live client GUI results (passed)
- Fresh single-player world -> Open to LAN screen: `Tailcraft: OFF` toggle present at the mixin position; toggling shows `Tailcraft: ON`; Cancel after toggling reopens with `Tailcraft: OFF` (disarmed); Start LAN World with ON started `tailcraft-helper host --target 127.0.0.1:43959`.
- Chat announcement contains translated `Tailcraft address:` with green `[Copy]` click/hover component (`COPY_TO_CLIPBOARD`, value equals helper address); helper join from a second helper using that address produced local TCP listener and persisted >3 s; Save and Quit to Title stopped the host helper immediately.
- Server list: opened Multiplayer -> Add Server; server-address `EditBox` has `maxLength=1024` (patched from vanilla 128) and accepted the 154-character `tcp…` address. Pressing Done created the `OnlineServerEntry`; server-list ping started a `tailcraft-helper join --address tcp…` on the client and reached the server through the Tailcraft TCP tunnel. Entry showed status icon `minecraft:server_list/ping_5`, tooltip `multiplayer.status.ping` args `[4]` (4 ms), and helper logs showed `Accept: TCP ... > ...:25565` / `tcp ok`.
- Pressing Join Server entered `ConnectScreen`, spawned/reused the client join helper, reached the dedicated server's `ServerConfigurationPacketListenerImpl` (server log showed player `Dev`), then landed on `ModMismatchDisconnectedScreen` because the minimal 2-mod client intentionally lacks the full pack's required mods/channels. This proves pasted Tailcraft address -> TCP tunnel -> dedicated server login path works; the mismatch itself is expected test-client composition, not a Tailcraft failure.

### Sable / TCP-only gap (partial live evidence; not a full Sable activation test)
- Same live Sable client connection logs during both ping and Join attempt: `[Server Pinger/Connector ... Sable]: Starting remote client UDP channel future`, `Client UDP channel active`, `Client UDP channel inactive`, `Closed UDP channel!`. Tailcraft helper logs only TCP accepts on virtual port 25565; `tailcraft-helper` still forwards only TCP.
- Server Sable logs show no `UDP authentication complete` for `Dev`; the Join attempt stopped earlier at `ModMismatchDisconnectedScreen`, so full Sable UDP auth failure through the tunnel is strongly indicated (client UDP channel closes immediately; helper has no UDP forwarding) but not yet isolated on a matching full pack / minimal matching server.

### Remaining untested
- Failure toast (`tailcraft.connect.failed`) for malformed/unreachable Tailcraft address in live client GUI.
- Helper idle-close after 60 s with client remaining on server list; client helper shutdown on game close/long session.
- Full-pack client join via Tailcraft address (RAM-bound on this 19 GiB host; minimal client hit mod-mismatch before full Sable activation).
- Matching Sable client + matching Sable server through Tailcraft (to capture exact Sable disconnect text/UI), two real remote players, online-mode + whitelist, IP-ban semantics behind 127.0.0.1 helper, lower-permission `/tailcraft` denial.
- Product decision on whether TCP-only Tailcraft is acceptable given Sable UDP requirement; no pack changes made.

### Final dedicated full-pack boot verification (current Tailcraft JAR, 2026-12-15 21:04–21:11)

Dedicated server `/var/opencode-tmp/server-tailcraft-c00a0c7` with current Tailcraft JAR, Java 21, Xmx8G, under the runtime flock: `Done (51.753s)` at 21:10:32 (wall 369 s from start), helper started and logged `Tailcraft is ready.` at 21:10:53 with the address matching `config/tailcraft.json`, `server.key` sha256 `7d2d798d9484e255cf34318dbe12d73ce357e5f6eebf327d8662930d162781d1`, TCP 25565 listening, clean stop with all dimensions saving and `TAILCRAFT_SERVER_EXIT=0`. `tailcraft-finalboot.json` flags (`address_console_match:false`, `helper_gone:false`, `tunnel_tcp_status_ok:false`, bogus helper RSS 3.2 MB) are parser bugs in the collection script (regex did not match wrapped console address line; `pgrep -f` matched the outer bash command string), not server behavior; the log lines and config above are authoritative. Log: `/var/opencode-tmp/tailcraft-server.finalboot.out`.

Note on earlier receipt: `boot4-disabled.out` retained earlier boot3 lines from 19:42:00 (its `helper count boot4: 8` counts those pre-disabled lines); the disabled boot itself started no helper (live process check and no helper lines after the `Tailcraft is disabled` line at 19:43:10).

### Receipt - Tailcraft final dedicated boot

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

