# W9 — Bounded localhost repeat (2026-11-17)

22:11–22:42 PST, one offline MC 1.21.1 / NeoForge 21.1.266 client. Tailcraft JAR SHA-256 (reported) `f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2`. Local evidence: `run/w9-repeat-20261117/`.

- Server `Done (5.107s)!`, join at 22:13:02 and rendered world. Roughly 16 minutes loaded, one startup stall (2037 ms / 40 ticks), no watchdog/helper failure observed while both peers lived.
- Client SIGTERM at 22:29:55, helper exit 22:30:35, server timeout 22:31:04, helper session expiry 22:32:01. Expiry followed helper exit, not a live-peer repro. No controlled reconnect; RCON listed zero players and sent stop.
- `REPEAT-REPORT.md` cites missing `server-jcmd-41761.out`, `server-jcmd-41761-thread.print`, `cleanup-status.txt` and `cleanup-processes.txt`; the claimed 22:25:18 thread snapshot/recheck is unverified. Retained `final-processes.txt` shows only inspection commands; `final-listeners.txt` is empty; `final-crash-reports.txt` contains `37`, not an inventory.
- Original watchdog preceded helper time-jump/rebind/expiry logs; temporal order does not establish cause. Prior Tailscale #124/#21773/#6985, Accessories #410, Sable #1288/#1603 and exact wireguard-go inspection found no matching watchdog disposition or verified beta54 fix.

One idle localhost non-repro does not clear Accessories, relay, authenticated reconnect, sustained gameplay or the original cause. [W9 closeout](w9-current-voice-gate-20261119.md)
