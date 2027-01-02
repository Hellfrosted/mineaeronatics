# Compile-only EMI / integration API stubs

Minimal source stubs of the pinned EMI 1.1.24+1.21.1+neoforge API (plus the small TMRV /
bountifulfares surface referenced by optional client mixins). They exist only so `mineaero-core`
can compile its client-only mixins offline without vendoring third-party JARs. `build.gradle.kts`
excludes `dev/emi/**`, `dev/nolij/**`, `mezz/**` and `net/hecco/**` from the built JAR, so these
classes are never packaged or loaded at runtime; the real mod classes are used instead.
