# Server-only view-distance flapping: APT vs SSRD (2026-12-15)

> Follow-up: the candidate `adaptive_view_distance` disable was applied in commit `1208ad6`; see the later record for the applied config and boot verification. This record covers only the pre-change A/B measurement.

## Question

DD1 observed `ChunkMap: Changing watch distance` flapping throughout server sessions; earlier hypothesis blamed Sable/SSRD (Sable physics range). We isolated server-only boot behavior with **no players connected** on the current pack (Diorama-era server copy, Java 21, `-Xms8G -Xmx8G`, runtime flock held per boot) to separate Adaptive Performance Tweaks (APT) from SSRD.

## Method

- Instance `/var/opencode-tmp/server-lagtest2` copied from the current `diorama-20261215/server-run` (Diorama server, no removed Xaero mods); fresh `world` copy per variant from `/var/opencode-tmp/lagtest2-world-base`.
- Fixed SSRD config for both variants: `config/ssrd-common.toml` `physicsRenderDistance = 128`, `minPhysicsRenderDistance = 16`, `maxPhysicsRenderDistance = 4096`.
- Baseline APT config: `config/adaptive_performance_tweaks/view_distance.cfg` `enabled=auto` (and `core.cfg` unchanged).
- `apt_off` variant: same files, only `view_distance.cfg` `enabled=false`.
- Each variant: boot to `Done`, then sample 120 s with no players, 10 s RSS/MemAvailable samples, `spark health --memory` at ~20 s and at end, then `save-all flush` and `stop`; logs `/var/opencode-tmp/lagtest-<variant>.out`, results `/var/opencode-tmp/lagtest-<variant>.json`. Scripts `/var/opencode-tmp/lagtest-run.py`, `/var/opencode-tmp/lagtest-all.sh`.
- An earlier attempt against an older server copy failed at mixin init (`crash_assistant.mixins.json`, old Xaero/CrashAssistant mix); discarded and re-created the instance from the current server-run above.
- `ssrd_cap` variant was not run: `apt_off` alone removed the post-`Done` flapping, so SSRD range was not the cause under this test.

## Results (120 s after `Done`, zero players)

| variant | APT view_distance | boot to Done | watch changes post-Done | values post-Done | APT load changes | Java RSS mean / max | exit |
|---|---|---:|---:|---|---:|---:|---:|
| baseline | `enabled=auto` (log: `Adaptive view distance enabled (range 4-32)`) | 345.1 s | 200 | 8,7,6,5,4 cycling | 2 | 9903 / 9961 MB | 0 |
| apt_off | `enabled=false` (feature not enabled in log) | 335.1 s | 2 | 8 only | 2 | 10105 / 10139 MB | 0 |

Both logs had 1 `Can't keep up` and 2 APT load-change lines; baseline total watch changes 222 (200 post-Done), apt_off total 24 (2 post-Done). Memory comparison is not a treatment effect: both use ~10 GB RSS; MemAvailable stayed >5.9 GiB after boot on this 19 GiB host.

## Finding

**Adaptive Performance Tweaks' `adaptive_view_distance` is the cause of the continuous 4↔10 watch-distance flapping**, not SSRD or Sable: turning only `adaptive_view_distance` off eliminated the cycling (`watch_changes_post_done` 200 → 2, all remaining changes fixed `to 8` at startup). APT also logs an independent conflict on `adaptive_simulation_distance` (`expected simulation distance to be 6 but found 7 ... Another mod or plugin changes the same setting ... consider feature.adaptive_simulation_distance=false`) and warns that `servercore` overlaps `adaptive_view_distance` and `adaptive_simulation_distance`.

Candidate config change (not applied to the pack in this record): ship `config/adaptive_performance_tweaks/view_distance.cfg` with `enabled=false` (or `feature.adaptive_view_distance=false` equivalent in the same feature config), and consider resolving the simulation-distance overlap with ServerCore. Needs pack decision and a built boot before shipping.

## Untested

- Player-present sessions and client chunk load/frame pacing (DD1/#553) under `apt_off`.
- Longer than 120 s; repeat runs; `ssrd_cap` interaction; ServerCore/APT overlap resolution; actual in-game view distance behavior when APT is disabled and ServerCore is active.
- The initial failed attempt's mixin error is unrelated old-instance noise; current server boots normally.

### Receipt - APT adaptive view distance vs server-only lagtest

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

