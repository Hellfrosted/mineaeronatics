# Isolated dedicated-server baseline

Compatibility fixture with [its own lock](mods.lock.json), not the full pack. Requires Java 21, an
empty target directory, and network access:

```sh
JAVA_HOME=/path/to/java-21 python3 server-baseline/install.py /path/to/new-empty-server
```

Review and accept the EULA yourself.
