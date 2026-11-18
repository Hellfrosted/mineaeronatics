# Bootable server archive: build and boot evidence

Date: 2026-11-17. Agent machine, Java 21 (`/usr/lib/jvm/java-21-openjdk-amd64`), NeoForge
21.1.266. This records one build and one boot of the pack-controlled server default layer and
the new server ZIP. It is not a multiplayer, load or gameplay test.

## What changed

Two additions, both requested decisions: ship pack-controlled server defaults, and ship a
bootable server archive rather than only a reference `.mrpack`.

1. `defaultconfigs/` — partial `*-server.toml` files that the loader copies over generated
   values. Two entries; rationale per key, with the exact JAR comment strings quoted, is in
   [defaultconfigs/README.md](../../defaultconfigs/README.md).
2. `tools/build-server-zip.py` — resolves the server reference list into a directory that
   boots: runs the pinned NeoForge installer, downloads and SHA-512-verifies each server mod,
   applies overrides and `defaultconfigs/`, and writes `server.properties`, `user_jvm_args.txt`
   and `start.sh`/`start.bat`.

## The `defaultconfigs/` mechanism, verified rather than assumed

Before relying on it, I placed one partial file and observed the loader:

- Wrote `defaultconfigs/create-server.toml` containing only `[kinetics.contraptions]` and
  `maxBlocksMoved = 1024`, moved the generated `config/create-server.toml` aside, and booted
  the existing verified server install.
- `logs/latest.log` recorded
  `[net.neoforged.fml.config.ConfigTracker/CONFIG]: Loading default config file from path .../defaultconfigs/create-server.toml`
  and the regenerated `config/create-server.toml` contained `maxBlocksMoved = 1024`.
- The test mutation was then reverted: the backup was restored and the test
  `defaultconfigs/` directory removed, so the verified install is back at 2048.

The loader class confirming this is in
`libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar`:
`FMLConfig$ConfigValue.DEFAULT_CONFIG_PATH` with value `defaultconfigs` and the description
"Default config path for servers", plus `ConfigTracker.loadDefaultServerConfigs`.

## Build

```sh
python3 tools/build-pack.py --packwiz ~/go/bin/packwiz \
  --packwiz-sha256 468f40ebfd0d1cba8f23b390dd30d42ec8cf1b91a9ce815bda45a7ac7f36eba3 \
  --output /tmp/minea-build
python3 tools/build-server-zip.py --source /tmp/minea-build/server.mrpack \
  --output /tmp/minea-build/server.zip
```

| Artifact | Detail | SHA-256 |
| --- | --- | --- |
| `server.mrpack` | 92 mod references, 30 overrides | `3be2d489997aa656b4e6fdeda2235e0c7c4149a9828caa4c1d30d43d3e904842` |
| `server.zip` | 92 server mods, 230 entries, 477.9 MB | `0219f68298662d3367dd87375cad280cc27ef02f8fc5764fd7759af46df1cca3` |

`client.mrpack` from the same run had 114 mod references and 30 overrides; 22 client-only mods
are correctly absent from the server artefacts.

The server ZIP is 477.9 MB because `libraries/` is included: the patched NeoForge server jar
and the loader classpath ship in the archive so it boots without a second install step. An
earlier draft excluded `libraries/` and then asserted its presence — a self-contradictory
check that failed the first build; the exclusion was wrong, not the assertion.

## Boot

Fresh extract to an empty directory, `eula.txt` set to true by hand (the builder does not
accept the EULA), then `./start.sh nogui`:

```
[Server thread/INFO] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Loading default config file from path /tmp/boot2/defaultconfigs/create-server.toml
[Server thread/INFO] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Loading default config file from path /tmp/boot2/defaultconfigs/create_submarine-server.toml
[Server thread/INFO] [net.minecraft.server.dedicated.DedicatedServer/]: Preparing level "world"
[Server thread/INFO] [net.minecraft.server.dedicated.DedicatedServer/]: Done (16.546s)! For help, type "help"
```

The two partial defaults loaded, and the generated configs carry the pack values:
`config/create-server.toml` has `maxBlocksMoved = 1024` in `[kinetics.contraptions]`, and
`config/create_submarine-server.toml` takes `hullStrength.shapeMaxBlocks = 40000`. The boot log
`towed-server.toml` is absent by design: it was removed after its comment string showed it
caps ropes on mobs, not craft load, and the mod regenerated its own file at the default
`max_ropes_per_entity = 2`, which is the intended outcome. Full log:
[server-zip-boot.log](server-zip-boot.log).

## Log lines that are informational, not new defects

- Two `RuntimeDistCleaner ... invalid dist DEDICATED_SERVER` errors for `net.minecraft.client.Options`
  and `LevelRenderer`: client classes referenced by client-side mods that are not installed
  here. This is the normal cross-side pattern on a dedicated server, not a pack fault.
- `Couldn't load fabric:overlays metadata`: the Forgified Fabric API overlay pack, already
  observed in earlier server runs.
- `Unknown resource condition key: tectonic:config` (four times): the Tectonic warning already
  classified harmless by the Tectonic maintainer in issue #377 and recorded in
  [known-issues.md](../../docs/pack-catalog-and-work-orders.md#known-issues).
- Assorted `Error loading class ... ClassNotFoundException` mixin warnings for optional mods
  (easyanvils, environmental, copycatsplus, lithium, sodium, starlight): missing optional
  targets, present in the earlier baseline logs too.

Three ERROR lines total, all in the categories above. No new warning class was introduced.

## Limits

One player count of zero. No client joined, no world was explored, no vehicle or contraption was
assembled, nothing was played. The defaults are reasoned from the design constraints and are
not measured: `maxBlocksMoved = 1024` and `hullStrength.shapeMaxBlocks = 40000` have not been
exercised under load. The Create value is intended to be noticeable — it pushes large builds
onto the physics system — so confirm intended player builds still assemble. Re-measure before release, and treat
[the distribution gate](../../docs/distribution-release-gate.md) as still applying to this ZIP:
it contains 92 third-party JARs, which the reference `.mrpack` does not.

The build is not reproducible from these hashes alone: the ZIP embeds installer-generated
libraries whose bytes vary with the installer run, so only the mod set, `defaultconfigs/` and
`start.sh` contents are stable across rebuilds.
