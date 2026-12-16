# APT adaptive distance configs — 2026-12-15

Status: shipped in tracked overrides and private inputs; fresh dedicated server boot verified. Player-present behavior not tested.

## What changed

- Added `overrides/config/adaptive_performance_tweaks/view_distance.cfg` and `sim_distance.cfg` (pinned APT 12.10.0 defaults, with `enabled=false` in both). Mirrored the files into the canonical private witness `/var/opencode-tmp/diorama-20261215/private/.pakku/overrides/config/adaptive_performance_tweaks/` and added both SHA-256 lines to `pakku/full-source/overrides.sha256`.
- **Why:** `research/server-lag-apt-2026-12-15.md` showed APT `adaptive_view_distance` caused continuous 4–10 watch-distance flapping with zero players (200 post-`Done` changes vs 2 with it off). APT also logged a ServerCore simulation-distance conflict (`expected simulation distance to be 6 but found 7`), while ServerCore's tracked config already owns dynamic `VIEW_DISTANCE` and `SIMULATION_DISTANCE`. Disabling both APT distance features leaves ServerCore as the single dynamic owner.
- No other APT features changed; no ServerCore config changes.

## Verification

- Isolated boot on `/var/opencode-tmp/server-lagtest2` with both APT config files from this change, SSRD baseline unchanged, Java 21 `-Xmx8G`, zero players: `Done`, then 120 s samples, save-all flush, clean stop exit 0. `Changing watch distance` post-`Done`: **2** (all to 8 vs baseline 200 cycling 8,7,6,5,4). No `adaptive_view_distance` / `adaptive_simulation_distance` / `expected simulation distance` warning lines.
- Final pack built after `7632255` (39 mod updates): `tools/build-pakku.sh` pair + `tools/build-server-zip.py` server ZIP (618 server mods, 1021 entries, 1767.7 MB). Packed configs confirmed `enabled=false` for both; TryItOut 0.3.0-beta present; no Map Atlases. Fresh extracted server boot under runtime lock: `Done (60.211s)`, saved, clean stop, exit 0; no APT distance warning lines.
- Fence: `tools/check.py --self-test` and `tools/check.py` green.
- Not tested: player-present sessions and client frame pacing under disabled APT, long sessions, in-game ServerCore dynamic distance behavior, client join. Artifacts under `/var/opencode-tmp/apt-fix-20261215/`.

## Receipts

### Receipt - APT adaptive view and simulation distance disabled — dedicated boot

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/view_distance.cfg /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/sim_distance.cfg /var/opencode-tmp/apt-fix-20261215/boot-both-off.out; cat /var/opencode-tmp/apt-fix-20261215/boot-both-off.json; echo "== Done/save/stop"; grep -aE "Done \(|Saved the game|Stopping server" /var/opencode-tmp/apt-fix-20261215/boot-both-off.out | head -5; echo "== APT distance lines"; grep -aE "Adaptive view distance|adaptive_simulation_distance|adaptive_view_distance|expected simulation distance" /var/opencode-tmp/apt-fix-20261215/boot-both-off.out | head -10 || true; echo "== enabled flags"; grep -nE "^enabled=" /var/opencode-tmp/server-lagtest2/config/adaptive_performance_tweaks/{view_distance,sim_distance}.cfg'
```

Output:

```text
a73f7283431a59f1dcab0129ab2caab38e7e021b54e2158716c8d9a846c6f430  /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/view_distance.cfg
ea13bca91674dd55584569a0b6da3320575c75fc52edd790190e0ef18aadbaf8  /var/opencode-tmp/apt-fix-20261215/stage/config/adaptive_performance_tweaks/sim_distance.cfg
b68066627cdc52fdd74208d82c46fd18c4a5433b61042c6e602637575b6ce464  /var/opencode-tmp/apt-fix-20261215/boot-both-off.out
{
  "done": true,
  "boot_seconds": 360.1,
  "rss_done_mb": 9952.3,
  "samples": [
    {
      "t": 0.0,
      "rss_mb": 9952.3,
      "memavail_mb": 4565.4
    },
    {
      "t": 10.0,
      "rss_mb": 9966.7,
      "memavail_mb": 4517.3
    },
    {
      "t": 20.0,
      "rss_mb": 9969.8,
      "memavail_mb": 4509.2
    },
    {
      "t": 30.0,
      "rss_mb": 10036.6,
      "memavail_mb": 4445.3
    },
    {
      "t": 40.0,
      "rss_mb": 10094.2,
      "memavail_mb": 4374.6
    },
    {
      "t": 50.0,
      "rss_mb": 10119.1,
      "memavail_mb": 4484.9
    },
    {
      "t": 60.0,
      "rss_mb": 10137.3,
      "memavail_mb": 4354.7
    },
    {
      "t": 70.0,
      "rss_mb": 10156.0,
      "memavail_mb": 4192.9
    },
    {
      "t": 80.0,
      "rss_mb": 10157.1,
      "memavail_mb": 4183.4
    },
    {
      "t": 90.0,
      "rss_mb": 10157.0,
      "memavail_mb": 4300.9
    },
    {
      "t": 100.0,
      "rss_mb": 10157.3,
      "memavail_mb": 4302.5
    },
    {
      "t": 110.0,
      "rss_mb": 10157.8,
      "memavail_mb": 4341.0
    }
  ],
  "exit": 0,
  "total_seconds": 488.2,
  "watch_changes_total": 24,
  "watch_changes_post_done": 2,
  "watch_values": {
    "8": 24
  },
  "apt_lines": [
    "\u001b[m[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Initializing Adaptive Performance Tweaks (NeoForge) ...",
    "[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Add new logger config for APTweaks with level INFO ...",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Warning: The log level for APTweaks is set to ALL. This logs all debug information and may cause performance issues. This is expected in a developer environment or during large-scale troubleshooting. To mitigate this, debug mode has been automatically adjusted to info level. Use /aptweaks debug <module> to re-enable debug mode.",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Feature 'items' remains enabled, but mod 'servercore' may overlap with this functionality.",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Feature 'experience_orbs' auto-disabled: mod 'clumps' already handles this functionality.",
    "[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Player login protection enabled (max 60 secs).",
    "[22:40:56] [modloading-worker-0/WARN] [APTweaks/]: Feature 'spawn' remains enabled, but mod 'servercore' may overlap with this functionality.",
    "[22:40:56] [modloading-worker-0/INFO] [APTweaks/]: Register Adaptive Performance Tweaks Feature Registry (common) ...",
    "[22:45:10] [Server thread/INFO] [APTweaks/]: Server starting ...",
    "[22:46:33] [Server thread/INFO] [APTweaks/]: \u2191 Server load changed from NORMAL (avg. 50.0ms) to VERY_HIGH (avg. 253.6ms)",
    "[22:46:43] [Server thread/INFO] [APTweaks/]: \u2193 Server load changed from VERY_HIGH (avg. 253.6ms) to VERY_LOW (avg. 10.8ms)",
    "[22:48:05] [Server thread/INFO] [APTweaks/]: Server stopping ..."
  ],
  "sim_warn": [],
  "rss_max_mb": 10157.8,
  "rss_mean_mb": 10088.4,
  "memavail_min_mb": 4183.4
}== Done/save/stop
[22:45:58] [Server thread/INFO] [minecraft/DedicatedServer]: Done (49.477s)! For help, type "help"
[22:48:00] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
[22:48:05] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
== APT distance lines
== enabled flags
/var/opencode-tmp/server-lagtest2/config/adaptive_performance_tweaks/view_distance.cfg:27:enabled=false
/var/opencode-tmp/server-lagtest2/config/adaptive_performance_tweaks/sim_distance.cfg:25:enabled=false
```

### Receipt - APT distance configs final pair build + fresh dedicated boot

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/apt-fix-20261215/pair/client.mrpack /var/opencode-tmp/apt-fix-20261215/pair/server.mrpack /var/opencode-tmp/apt-fix-20261215/server.zip /var/opencode-tmp/apt-fix-20261215/final-run/boot.log; echo "== zip configs"; unzip -l /var/opencode-tmp/apt-fix-20261215/server.zip | grep -E "adaptive_performance_tweaks|tryitout|map_atlases" || true; echo "== packed configs"; unzip -p /var/opencode-tmp/apt-fix-20261215/server.zip config/adaptive_performance_tweaks/view_distance.cfg | grep "^enabled="; unzip -p /var/opencode-tmp/apt-fix-20261215/server.zip config/adaptive_performance_tweaks/sim_distance.cfg | grep "^enabled="; echo "== boot"; cat /var/opencode-tmp/apt-fix-20261215/final-run/boot.json; grep -aE "Done \(|Saved the game|Stopping server" /var/opencode-tmp/apt-fix-20261215/final-run/boot.log | head -4; echo "== APT distance lines (expected none when disabled)"; grep -aE "Adaptive view distance|adaptive_simulation_distance|adaptive_view_distance|expected simulation distance" /var/opencode-tmp/apt-fix-20261215/final-run/boot.log | head -5 || true'
```

Output:

```text
b807b35337cb22321b4e6bd141a571e89f51eb46506a6f001f6dab3708ce00bb  /var/opencode-tmp/apt-fix-20261215/pair/client.mrpack
0ab9a321a2d3e485360323f58d11ddae6b7d9ec01d3247c14b8ac1e6c44d5e12  /var/opencode-tmp/apt-fix-20261215/pair/server.mrpack
6c967763b876ae0909b16b6300d0df5aba968207a8f4206ed7831a9985609424  /var/opencode-tmp/apt-fix-20261215/server.zip
46293143e1611aadccc19a023cb281355de1d4a14800f665817b80fa557ccfbc  /var/opencode-tmp/apt-fix-20261215/final-run/boot.log
== zip configs
     2402  1980-01-01 00:00   config/adaptive_performance_tweaks/sim_distance.cfg
     2399  1980-01-01 00:00   config/adaptive_performance_tweaks/view_distance.cfg
   496835  1980-01-01 00:00   mods/adaptive_performance_tweaks-neoforge-1.21.1-12.10.0.jar
   583908  1980-01-01 00:00   mods/tryitout-neoforge-0.3.0-beta.jar
== packed configs
enabled=false
enabled=false
== boot
{
  "done": true,
  "exit": 0,
  "secs": 316.3
}[23:12:18] [Server thread/INFO] [minecraft/DedicatedServer]: Done (60.211s)! For help, type "help"
[23:12:48] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
[23:12:48] [Server thread/INFO] [minecraft/MinecraftServer]: Stopping server
== APT distance lines (expected none when disabled)
```

