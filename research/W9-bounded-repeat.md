# W9 bounded localhost repeat — evidence reconciliation

**Repeat window:** 2026-11-17 22:11–22:42 PST (as recorded in `run/w9-repeat-20261117/REPEAT-REPORT.md`). This is a bounded diagnostic repeat, not ordinary private-playtest acceptance and not proof of the historical root cause.

## Scope and constraints

One isolated localhost server/client repeat using the existing Tailcraft NeoForge 1.21.1 JAR (reported SHA-256 `f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2`), Minecraft 1.21.1 / NeoForge 21.1.266, offline development profile, and a single client. The original report states exclusive runtime ownership, a roughly 15-minute idle-but-loaded session, orderly server/RCON shutdown, and no new build, source/manifest changes, or workstation use. This recovery did not start any runtime or rerun.

## Repeat result (reported and checked against available raw evidence)

The report records server `Done (5.107s)!` and client join at 22:13:02, followed by actual world loading (`Time from main menu to in-game was 13.856737 seconds`; total load/open 65.27074 seconds). It reports about 16 minutes of play with no Minecraft watchdog, crash, host-helper termination, invalid WireGuard response, wake/time-jump, or session expiry while the client was alive. It records one ordinary startup `Can't keep up` warning (2037ms / 40 ticks behind), and an in-world skeleton death event. These are the report's documented observations; they establish a successful single localhost join and bounded no-reproduction interval, not general stability.

The report says the client was deliberately SIGTERM-terminated at 22:29:55; the helper closed cleanly at 22:30:35; server timeout followed at 22:31:04; helper session expiration occurred at 22:32:01, after client helper exit. It explicitly classifies this as expected peer-removal behavior, not reproduction of the symptom with both peers alive. Escape did not disconnect, so no controlled disconnect/rejoin was achieved. `run/w9-repeat-20261117/rcon-shutdown.log` records RCON list as zero players and a clean stop command. `repeat-meta.txt` records run/start/readiness/client launch and client/Xvfb shutdown requests.

## Evidence inventory and discrepancies

Available principal evidence: `run/w9-repeat-20261117/REPEAT-REPORT.md`, `server-repeat.log`, `client-repeat.log`, `server/logs/`, `client/logs/`, `repeat-meta.txt`, `rcon-shutdown.log`, `final-processes.txt`, `final-listeners.txt`, `final-crash-reports.txt`, plus preflight and process snapshots. The principal log files and claimed backup directories exist in the run tree.

The report's “Key current logs” sentence names `server-jcmd-41761.out`, `server-jcmd-41761-thread.print`, and `cleanup-status.txt` / `cleanup-processes.txt`. **Those files are absent from the inspected repeat tree and absent from the inspected `run/` tree.** They must not be cited as retained evidence. Likewise, the claimed live thread-dump observation (22:25:18, normal server/watchdog threads) is present only as a statement in the report; the dump itself was not found. Exact snapshot/capture evidence therefore cannot independently corroborate that claim.

The cleanup evidence that is actually retained is narrower: `rcon-shutdown.log` shows stop invocation; `final-processes.txt` contains the process-inspection command itself and its grep/tee children, with no Java/server/helper/Xvfb matches; `final-listeners.txt` is empty; `final-crash-reports.txt` contains `37` (a byte count/output artifact, not a crash report listing). The report describes a later recheck and complete cleanup, but no separate status/process files for that recheck were found. The final process capture is consistent with no matching game processes, but its own inspection process appears in the output; it cannot alone establish every cleanup assertion or the precise later recheck timestamp.

## Snapshot / retained-state limits

The available `process-snapshot.txt`, `memory-snapshot.txt`, `watchdog-window.txt`, `preflight-processes.txt`, and final capture are point-in-time artifacts. `process-snapshot.txt` is 18 KB and captures processes, but does not substitute for the missing named jcmd/thread dump. The exact server thread state at 22:25:18 is therefore unverified from retained raw evidence. The report states the crashed world was copied into the isolated repeat path and no new crash report was produced; the historical report is named `crash-2026-11-17_14.58.23-server.txt`. `final-crash-reports.txt` only contains `37`, so it does not resolve the inventory independently.

## Diagnosis boundaries and remaining gaps

The historical watchdog did not reproduce in this single bounded idle localhost repeat. This is weak evidence against a deterministic failure under that exact tested setup; it modestly lowers, but does not eliminate, hypotheses involving co-tenant resource pressure or a host wake/clock event. It does not clear Accessories, establish the original root cause, or verify sustained gameplay, separate peers, online authentication, relay-only transport, controlled reconnect, terrain/world behavior, or ordinary playtest readiness.

The prior report separates the Java watchdog from helper invalid-response/time-jump messages and notes watchdog shutdown preceded helper sleep/rebind/session-expiry logs. These are temporal observations, not proof of helper causation. It records review of Tailscale #124, #21773, #6985, Accessories #410, Sable #1288/#1603, and pinned wireguard-go source at `run/w9-tailcraft/go-mod-cache/github.com/tailscale/wireguard-go@v0.0.0-20260928213353-e61b6b78110b/device/receive.go:389`; no exact Minecraft-watchdog match or Accessories beta54 fix was established. This report inherits those as prior research notes, not a fresh independent upstream re-verification.

## Safe next step

Use this bounded repeat summary as evidence for continued diagnosis only. If a later investigation needs the missing thread dump or cleanup recheck artifacts, first search the relevant original capture location/backups; if unrecoverable, mark them unavailable rather than reconstructing them. Any new runtime test requires separately authorized runtime ownership. No catalog or pin changes are supported by this repeat.
