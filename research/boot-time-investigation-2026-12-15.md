# Boot-time investigation — QUEUED (2026-12-15)

User request: find why pack boot is so slow using Spark profiling from the
very start of launch. Status: **identified, not yet run** — needs a free
heavy-JVM slot (current slot: FPS/server-spark measurement session).

## Identification (verified in pinned JARs)

- **ModernFix 5.28.0** (`modernfix-neoforge-5.28.0+mc1.21.1.jar`) has
  `mixin.feature.spark_profile_launch` — "If enabled, and a compatible
  version of Spark is installed, the entire launch sequence will be
  profiled until the main menu." Classes under
  `org/embeddedt/modernfix/common/mixin/feature/spark_profile_launch/…`
  plus `spark_profile_world_join` (Connection/Minecraft/WorldLoader mixins).
- Shipped `overrides/config/modernfix-mixins.properties` lines 48–49:
  both options commented out, **default false**. Enable by appending
  `mixin.feature.spark_profile_launch=true` (properties format: uncommented
  line, per file header instructions).
- Client-oriented (main menu); the VM client cannot reach the menu inside
  the RAM gate (needs ~14G true heap; VM available ~13G idle, host 19G).
  **Client boot profiling therefore runs on the workstation** via delegate.
- Server-side equivalent: spark background profiler (`backgroundProfiler`)
  starts at spark mod init. With the shipped config
  `backgroundProfilerEngine: "java"` (commit c18be07), it captures real
  stacks on this VM (async engine gets zero samples here — no perf
  counters, `perf_event_open` ENOENT). After Done, `spark profiler stop`
  uploads the boot span.

## Procedure (when a slot frees)

### Client boot (workstation, via delegate — temporary, revert after)
1. Append `mixin.feature.spark_profile_launch=true` to the test instance's
   `config/modernfix-mixins.properties` (NOT shipped pack config).
2. Launch at proven 14336 MB. Feature profiles launch → main menu.
3. Retrieve result: upload URL in client log after menu reached (verify
   mechanism at runtime; fallback in-game `/sparkc profiler stop`).
4. Analyze: time split mod construction vs resource reload vs model bake
   vs atlas; name top 5 offender mods/methods.
5. Revert the instance config line.

### Server boot (VM, flock slot)
1. Boot test server copy (current `server-multi032` lineage) with shipped
   spark java-engine config copied into its `config/spark/config.json`.
2. After Done, RCON: `spark profiler stop` → upload URL from server log.
3. Correlate with wall-clock phase timestamps in the boot log
   (JVM start → modloading → world load → Done).

## Done criteria
- Upload URL(s) with non-empty trees (verify bytebin has Server-thread /
  Render-thread stacks before reporting).
- Ranked list of boot-time offenders with second-order check: does the
  top offender also explain client 13-min title load / server ~5 min
  modloading, or are they separate?
- No shipped-config changes from this investigation unless a lever wins
  (then separate commit, fence green).
