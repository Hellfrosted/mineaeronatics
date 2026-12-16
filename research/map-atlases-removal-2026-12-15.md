# Map Atlases removal — 2026-12-15

Status: removed from pack inputs; fresh export, server ZIP, dependency scan, and dedicated boot verified on Debian. Client join/playtest not run.

## What changed

- Removed **Map Atlases [Forge] 1.21-7.0.1** (`map_atlases-1.21-7.0.1-neoforge.jar`, Modrinth project `4hwXMFif`, version `ecuMnNO4`, side BOTH, GPL-3.0-only) from `pakku/full-source/pakku.json`, `pakku/full-source/pakku-lock.json`, `research/pack-mods.csv`, and marked removed in `research/mod-registry.csv`.
- Pinned JAR metadata (`META-INF/neoforge.mods.toml`) shows its only required dependency besides NeoForge/Minecraft is **Moonlight Lib** (`moonlight`, version `[1.21.1-3.6.10,)`, side BOTH). Lock/SHA-512 matched the pinned artifact `28146573…87861b`.
- Dependency scan over all lock projects found **zero** projects requiring `map_atlases`. **Moonlight Lib (`moonlight-1.21.1-3.9.6-neoforge.jar`) is required by 8 retained mods** — Supplementaries, Vista TV, Amendments, Every Compat, MmmMmmMmmMmm, Fast Paintings, Spelunkery, and Labels — so it is retained as a shared library, not a Map Atlases-only dependency. No other library was exclusive to Map Atlases.
- `side-overrides/client/config/immediatelyfast.json` retains `"map_atlas_generation": true`; that is ImmediatelyFast's own per-feature config key, unrelated mod config, and harmless without Map Atlases.
- No tracked override, recipe, config, side-override, or external-pin changes were needed.

## Verification

- Full Pakku export from the canonical private witness inputs succeeded (`native-full.mrpack`, 596 files, no `map_atlases`, Moonlight present) and `pakku/project-exports.py` produced the client/server pair; `tools/build-server-zip.py` produced a 618-mod server ZIP (1019 entries, 1759.0 MB) with no `map_atlases` and with Moonlight.
- Fresh extraction of the server ZIP, EULA accepted, Java 21, `-Xmx8G`, runtime flock held: `Done (77.962s)`, `Saved the game`, clean stop, exit 0 (total 417.7 s). No Map Atlases or missing-dependency error; normal existing pack warnings only.
- Full fence (`tools/check.py --self-test` + `tools/check.py`) run after edits.
- Artifacts under `/var/opencode-tmp/map-atlases-removal-20261215/` (logs, MRPACK pair, server ZIP, boot script). Not run: client rendered join/gameplay, long-running world with existing Map Atlases items removed, publication gates.

## Receipts

### Receipt - Map Atlases removal build, dependency scan, and fresh dedicated boot

- Exit: 0

Command:

```sh
bash -c 'sha256sum /var/opencode-tmp/map-atlases-removal-20261215/native-full.mrpack /var/opencode-tmp/map-atlases-removal-20261215/pair/client.mrpack /var/opencode-tmp/map-atlases-removal-20261215/pair/server.mrpack /var/opencode-tmp/map-atlases-removal-20261215/server.zip /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log; python3 - <<"PY"
import zipfile,json
z=zipfile.ZipFile("/var/opencode-tmp/map-atlases-removal-20261215/native-full.mrpack"); idx=json.loads(z.read("modrinth.index.json")); ps=[f["path"] for f in idx["files"]]
print("native_files",len(ps),"map_atlases",[p for p in ps if "map_atlases" in p.lower() or "map-atlases" in p.lower()],"moonlight",[p for p in ps if "moonlight" in p.lower()])
sz=zipfile.ZipFile("/var/opencode-tmp/map-atlases-removal-20261215/server.zip"); sn=sz.namelist(); print("server_zip_entries",len(sn),"map_atlases",[x for x in sn if "map_atlases" in x.lower() or "map-atlases" in x.lower()],"moonlight",[x for x in sn if "moonlight" in x.lower()])
PY
grep -aE "Done \(|Saved the game|Stopping server|All chunks are saved" /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log | head -3; grep -aE "All chunks are saved" /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log | tail -1; cat /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.json'
```

Output:

```text
9bc07345f3b2ce36bc9d3e0240858e600c4848be7e6f10aa35c5d6888d2bbc6c  /var/opencode-tmp/map-atlases-removal-20261215/native-full.mrpack
62a093f83598ad856529e153a9986f6371dc46ec669aeaa2d379a1fca0cb4b8f  /var/opencode-tmp/map-atlases-removal-20261215/pair/client.mrpack
6abe13d274652163f153e17e55cb3a5db5748a6a8c7d6679a115960ef4a0f1d8  /var/opencode-tmp/map-atlases-removal-20261215/pair/server.mrpack
40cbdedbac44a9138714913925a2c47761c188b815c9d9c4b8b44d141e6891b6  /var/opencode-tmp/map-atlases-removal-20261215/server.zip
2112c1456803180f486e5d232b71ab417f0fc5bcc9f372955798e8a7510a9750  /var/opencode-tmp/map-atlases-removal-20261215/server-run/boot1.log
native_files 596 map_atlases [] moonlight ['mods/moonlight-1.21.1-3.9.6-neoforge.jar']
server_zip_entries 1019 map_atlases [] moonlight ['mods/moonlight-1.21.1-3.9.6-neoforge.jar']
[22:28:07] [Server thread/INFO] [minecraft/DedicatedServer]: Done (77.962s)! For help, type "help"
[22:28:38] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (world): All chunks are saved
[22:28:38] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (fulgor): All chunks are saved
[22:28:39] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage (bedrock): All chunks are saved
{
  "done": true,
  "exit": 0,
  "secs": 417.7
}
```

### Receipt - Map Atlases dependency scan

- Exit: 0

Command:

```sh
python3 -
```

Output:

```text
lock projects with required dep on Map Atlases: []
lock projects with required dep on Moonlight (8):
  ('supplementaries', 'BOTH', 'supplementaries-1.21.1-4.1.6-neoforge.jar')
  ('vista_tv', 'BOTH', 'vista-1.21.1-6.1.0-neoforge.jar')
  ('amendments', 'BOTH', 'amendments-1.21-2.3.6-neoforge.jar')
  ('every-compat', 'BOTH', 'everycomp-1.21-2.11.64-neoforge.jar')
  ('mmmmmmmmmmmm', 'BOTH', 'dummmmmmy-1.21-2.1.2-neoforge.jar')
  ('fast-paintings', 'BOTH', 'fastpaintings-1.21-1.3.1-neoforge.jar')
  ('spelunkery', 'BOTH', 'spelunkery-1.21.1-0.4.5-neoforge.jar')
  ('labels', 'BOTH', 'labels-neoforge-1.21-2.1.1.jar')
```

