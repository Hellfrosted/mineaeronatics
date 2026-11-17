# W9 full-pack Accessories renderer failure

## Result

The pre-menu failure was an Accessories beta48 injection compatibility problem in
Aether's nested JAR. It reproduced in the full pack both with no Tailcraft mod and with
the exact built Tailcraft JAR, so Tailcraft was not its cause. The pack pins the official
NeoForge Accessories `1.1.0-beta.54+1.21.1` artifact as a standalone mod, which is the
current release rather than the first working one (see
[Version progression](#version-progression-beta49-to-beta54) below). With
that pin, NeoForge selected beta54 over Aether's embedded beta48; an isolated full-pack
client reached the title screen and loaded an existing full-pack world.

This validates startup and one world load/entry. It does not validate remote full-pack
joining, authenticated multiplayer, representative gameplay/progression, or performance.
The change does not add Tailcraft to the pack; it only resolves the demonstrated
full-pack client failure.

## Exact failure and controlled inputs

The original W9 crash report is
`run/w9-tailcraft/client/crash-reports/crash-2026-11-17_10.15.43-client.txt`, SHA-256
`e0e39b40df69a8f6a4a4e176f82672a25ffa16b36566d5ca2733937d10ba1b4b`. The decisive
exception is an Accessories `EntityRenderersMixin` `InvalidInjectionException`: its
`accessories$attemptToSaveRoot1` wrapper could not find
`lambda$createEntityRenderers$26(Lcom/google/common/collect/ImmutableMap$Builder;...)`
in `EntityRenderers`. The client failed before the menu.

For the A/B, I made byte-for-byte copies of the same full-pack client directory into
`run/w9-accessories-control/control/client/` and
`run/w9-accessories-control/tailcraft/client/`. Before adding Tailcraft, the two arms
had identical hashes for all 112 pack mod JARs. Aether's SHA-256 in both arms was
`a999a9265eb550a46a0f8eedfee7c3c75371d7f6cf34b7c09ff800e48633e9f8`. The control had
no Tailcraft JAR. The paired arm added only
`tailcraft-0.1.0-neoforge.1.21.1.jar`, SHA-256
`f33624e3557cbca6b934e2215f11a195439e28a66abb33a1c65f24e279be55b2`.

Both exact A/B arms failed before menu with the same Accessories beta48 target lookup.
The clean control crash report SHA-256 is
`99efac57d00650270357983e74551aa60e5bd4aea31709bc0c8011becad0fa4e`; the paired
Tailcraft-arm crash report SHA-256 is
`042da9d7a9b8f0774b72f635fa241823733c626ce3069051455d1033067fb533`. Logs and full
crash contents remain in the ignored run directory because they can contain generated
network and identity data. Earlier W9 crash evidence is retained unchanged.

## Exact nested mod and upstream source

The Aether binary is pinned to `1.21.1-1.5.10-neoforge` (Modrinth version `K5X5qMwG`).
Its exact extracted nested artifact,
`accessories-neoforge-1.1.0-beta.48+1.21.1.jar`, is 1,064,111 bytes and SHA-256
`a66d62a241c53478a1dfc68381f8476cfb8a6107c2c190b7710f0cdadd839405`. Its metadata
identifies the NeoForge beta48 mod and references `accessories-common.mixins.json`.
The Mixin config has no `refmap` setting, while the archive does contain
`accessories-common-common-refmap.json`.

The matching Accessories source tag is
[`1.1.0-beta.48+1.21.1-neoforge`](https://github.com/wisp-forest/accessories/tree/97d63df25da3220de52769fdab4f819bcc20cddd),
commit `97d63df25da3220de52769fdab4f819bcc20cddd`. Its
[`EntityRenderersMixin`](https://github.com/wisp-forest/accessories/blob/97d63df25da3220de52769fdab4f819bcc20cddd/common/src/main/java/io/wispforest/accessories/mixin/client/model/EntityRenderersMixin.java)
targets intermediary methods `method_32174` and `method_32175`; this source does not
list the NeoForge named lambda aliases required by the runtime error.

I compared the official beta49 and beta54 NeoForge artifacts. Their
`EntityRenderersMixin` classes carry the identical four injection targets
(`lambda$createEntityRenderers$26`, `lambda$createEntityRenderers$2`,
`lambda$createPlayerRenderers$27`, `lambda$createPlayerRenderers$3`), so the renderer fix
demonstrated at beta49 is retained in beta54. The `lambda$createEntityRenderers$2` and
`lambda$createPlayerRenderers$3` aliases are what beta48 lacked. That provides a direct
source-level explanation for the fix. The exact beta49 artifact examined was Modrinth
version `JrcLx7sg` (https://modrinth.com/mod/accessories/version/JrcLx7sg), SHA-256
`e207dd2b19199540878f9fba181675c11bdf2f1b15824a93f31ad2947e3be07a` and SHA-512
`4fc8ad9250cf47ab25e0f6279a028eec56c310d50313a61e5b293d4b0b32bf690c083fcb39dd96eac1f76db844fd3385d561373710f8bba83bcf0118ef083faa`.
It is no longer the pinned manifest version; beta54 supersedes it.

The Aether 1.5.10 NeoForge release remains the pinned Aether release, and its source
continues to bundle beta48. No Aether upgrade was used. On the agent machine, NeoForge's
JarJar selector logged that it selected the supplied standalone artifact as the
Accessories dependency instead of Aether's nested beta48. In the beta49 run the loaded
mod list showed Accessories beta49, Aether 1.5.10, and Tailcraft 0.1.0 together; the
beta54 run below repeated it without Tailcraft.

## Version progression (beta49 to beta54)

Beta49 was pinned because it was the first release that demonstrably cleared the beta48
renderer failure, and the manifest was never advanced afterwards. That was a gap, not a
deliberate stay: the pack should track the current release when it validates. On
2026-11-17 the Modrinth API listed these NeoForge 1.21.1 releases after beta49:

| Version | Modrinth ID | Published |
| --- | --- | --- |
| 1.1.0-beta.50+1.21.1 | `YPE1dBF6` | 2025-09-17 |
| 1.1.0-beta.51+1.21.1 | `97Iq1oky` | 2025-09-17 |
| 1.1.0-beta.52+1.21.1 | `CtRim6mz` | 2025-09-29 |
| 1.1.0-beta.53+1.21.1 | `Fb55Fgjz` | 2026-02-06 |
| 1.1.0-beta.54+1.21.1 | `dy9BbDEy` | 2026-10-16 |

Beta54 is now pinned. Exact artifact: `accessories-neoforge-1.1.0-beta.54+1.21.1.jar`,
1,086,553 bytes, SHA-1 `0d0b07fa319a9f93c82873f9851ad35e100031f6`, SHA-256
`cbecac21acbaf323349afa263b22cda67c3e836f928f6cf3f951ba460c196d15`, SHA-512
`2ebf453d11892fc8b12520af3b154a49acd9b93fc10c9c9777dcb6afe3b93ad17b0ce019b35ba7935a2ecb306b7094f97fecf056bbcb4dbeeb8477a76cd93f2d`,
all matching the Modrinth API record. Release page:
https://modrinth.com/mod/accessories/version/dy9BbDEy .

Beta54 additionally resolves Accessories
[#387](https://github.com/wisp-forest/accessories/issues/387), the open report where beta53
called `net.fabricmc.loader.api.FabricLoader.isDevelopmentEnvironment()` from common code.
Maintainer Dragon-Seeker replied on 2026-04-23 confirming
the accidental Fabric Loader call, and the beta54 changelog lists "Fix fabric loader usage
within common side code". Bytecode comparison confirms it: beta49 and beta53
`ExpandedSimpleContainer` invoke `FabricLoader.isDevelopmentEnvironment`, while beta54
invokes `AccessoriesLoaderInternals.isDevelopmentEnv` and no class in the beta54 archive
references `net/fabricmc/loader`. Beta54 also drops the `accessories_compat_layer`
incompatible range that beta49 declared; no pack mod provided that mod ID, so the drop is
inert here.

## Upstream issue review

I searched the Accessories issue tracker for the exact target name, mixin name, and
exception text; no matching issue was found. Accessories
[#387](https://github.com/wisp-forest/accessories/issues/387) is open and reports a
different beta53 common-side `FabricLoader` reference; it does not address beta48's
renderer injection. It remains relevant because beta54 fixes it (see
[Version progression](#version-progression-beta49-to-beta54)). Issue #126 is also a
different initialization failure. The beta49 release note is consistent with nearby
screen-opening work but is not by itself proof for this specific crash; the source
comparison and local A/B are the evidence used here.

## Local recovery test

The same isolated full-pack client copy was run with the unchanged Aether JAR, standalone
beta49, and the exact Tailcraft build. NeoForge reached the title screen (screenshot
SHA-256 `096e96dc1d7f77bfee8e91230de1717fb1101ca5b532fe04176bcf8badb5c677`). No
`InvalidInjectionException` occurred. I then created a new world, observed integrated
server startup, spawn preparation, and `Dev joined the game`, and captured the live
world (screenshot SHA-256
`c3359ea86cb02c817fe0bfaf1449c7ba30914e2e252e4dfef5047aebcbda7fa6`). The world view
loaded terrain and player HUD. This is evidence of initial world generation and entry,
not of longer gameplay stability or mod progression.

In that world I opened the Share to LAN dialog, enabled Tailcraft, and started the host.
The log showed `Local game hosted` followed by Tailcraft's address announcement. Private
ports, addresses, and helper output are not reproduced here. I closed the world; the
server logged `Stopping server` and `All dimensions are saved`. The Tailcraft helper
exited, and I quit the client. A second full-pack client was not launched: this profile
used about 5.7 GiB RSS and a second client would have imposed unnecessary memory pressure.
Therefore Tailcraft full-pack remote join remains unverified.

Other pre-existing full-pack warnings/errors observed in logs (including missing
translations, sound-device initialization, optional update checks, and mod-specific
resource warnings) were not conflated with the resolved startup exception. No claim is
made that all pack runtime warnings are harmless.

## Beta54 revalidation

Beta49 was revalidated as beta54 in a fresh isolated client directory,
`run/acc54-client/`, so the earlier beta49 evidence stays untouched. The profile was a
copy of the exact full-pack client inputs: the 114 JARs in
`run/w9-accessories-control/tailcraft/client/mods`, minus the Tailcraft build, minus the
beta49 JAR, plus the pinned beta54 JAR — 113 JARs in total. Everything else (configs, options, resource and
shader packs, datapack configs) was copied unchanged, and the client ran on the same
Temurin 21.0.13 toolchain against the same isolated `:119` Xvfb display.

| Check | Result |
| --- | --- |
| Mod list selection | `Accessories 1.1.0-beta.54+1.21.1 (accessories)` loaded; Aether 1.5.10 still supplies nested beta48 and lost selection to the standalone pin |
| Title screen | Reached; no `InvalidInjectionException`, no `EntityRenderersMixin` error, no crash report written |
| Startup time | `Game took 45.776 seconds to start` (llvmpipe software GL) |
| World load | Existing full-pack world (`New World`) loaded via quick-play: integrated server started, `Preparing spawn area` completed in 1008 ms, `Loaded 6081 recipes`, `PackTest joined the game` |
| Cleanup | Client closed; no crash reports; no Tailcraft helper involved |

Screenshots are `run/acc54-title.png` (SHA-256
`edad12fd0a7c175d9bd864c96788c54250d2090e927847d7270ada0a056722bb`) and
`run/acc54-world.png` (SHA-256
`3c352a932bdb5494048e7101740d0f3cbed0bffd32ad1cf726a5bc59d4f60d3e`). Client logs are
`run/acc54-client.log` and `run/acc54-world.log`.

This run did not include the Tailcraft JAR, so the beta49-era Tailcraft LAN-host result is
not re-established for beta54. Tailcraft is not currently in the pack manifest, so this
does not change pack behaviour; it is an open item only for the W9 port.

Expected and already-classified noise in these logs: Euphoria Patcher's "SHADER NOT
FOUND" (shaderpack not installed in the copy), `Failed to fetch user properties`
(offline `PackTest` session), the GLSL 4.60 shader-compiler message (llvmpipe), missing
Linux Narrator library, offline NeoForge version-check timeouts, and TMRV's zero-recipe
JEI compatibility-plugin notice. None of these blocked startup or world load.

## SOFA and Context7

I started the connected SOFA session, checked the attention feed (empty), and searched
the exact Accessories renderer failure and general Accessories compatibility terms. No
relevant existing SOFA post was found, so there was no knowledge to vote on or reuse.
No reusable project-wide guidance emerged to publish.

I used Context7's current NeoForge documentation to check mod metadata's Mixin
configuration form. This work edits Packwiz metadata and pins a prebuilt Modrinth
artifact; it does not add a new NeoForge API call. The official Packwiz metadata form
records the artifact URL, SHA-512, and Modrinth version in the metafile and includes
that metafile in the Packwiz index.

For the beta54 repin I searched SOFA again for the Accessories/Aether mixin failure and
for guidance on advancing a pinned mod version. No matching post exists, so there was
nothing to vote on or reuse, and no reusable general lesson emerged beyond this pack's own
pin-tracking gap, which is recorded in the report rather than published.

## Pack change and remaining validation

`pack/mods/accessories.pw.toml` pins the official beta54 artifact with SHA-512 and
Modrinth version `dy9BbDEy`; `pack/index.toml` and the index digest in `pack/pack.toml`
were regenerated. This is the smallest reproducible manifest change demonstrated by the
runtime test; Aether and Tailcraft source/JARs were not edited. The pack remains private
development work. No publication or distribution decision is implied.

`python3 tools/check-pack.py` and `tools/verify-pack.py` both pass (140 indexed files,
all artifact hashes match). The regenerated reference build is
`run/acc54-packbuild/`: client.mrpack SHA-256
`95777687952e304e9672e7cbf878dee2e4b5da42bd193e142637ac7f22450f03` (114 mod
references, 28 overrides), server.mrpack SHA-256
`6dbf8519f9940d1fbf46ecdfa05f4d02be143e2f60e6f3d9edaf7071b999c8b1` (92 references,
28 overrides). Both carry exactly one Accessories reference at beta54 with the matching
SHA-512. The pin was produced with `packwiz` SHA-256
`468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3`.

Remaining work includes a second full-pack client join, authenticated account login,
forced DERP fallback, longer representative gameplay/progression, and performance
validation, coordinated under W1/W3/W5. The final user playtest remains on the
workstation after agent-machine validation is complete.
