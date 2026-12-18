### Receipt - config audit build + independent validation at snapshot 3fac329

- Exit: 0
- Recorded: 2026-12-18T21:00:56Z
- Working directory: /home/debian/.t3/projects/mineaeronatics
- Platform: Linux-7.3.4+deb13-amd64-x86_64-with-glibc2.41
- Python: 3.13.5
- Git: f7551b236b5f7995621ed43711754a850904498e (dirty)

Command:

```sh
python3 analysis/config-audit/build_audit.py --rev 3fac32990155636a9a0feaf2815ba46a1c149a1c --parts analysis/config-audit/evidence/parts
```

Output:

```text
scope files: 42; part files: 42; tweak rows: 80
seams found: ['flight-physics', 'perf-server', 'gameplay-worldgen', 'client']
errors: 0; warnings: 2
WARN: side-overrides/client/config/epicfight-client.toml::ingame.camera.zoom: TOML Default comment differs but row change_type='no-op' (scanner expects tuned)
WARN: tweak side-overrides/client/options.txt::guiScale: owner_mod 'Minecraft' aligned to file row 'Minecraft (vanilla options.txt; NeoForge 21.1.266 / MC 1.21.1 client)'
Wrote data.json, config-tweaks.csv, config-files.csv, README.md, dashboard.html
```

