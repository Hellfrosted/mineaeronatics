# Build and install a private snapshot

End result: a new directory holding the `client.mrpack` / `server.mrpack` pair, and a bootable `server.zip` built from that pair.

Assumes, from the repository root: Python 3, Java 25 and Java 21 ([why](learn.md#java-runtimes)), a private overrides root kept outside the checkout, and a Pakku JAR. The concepts are [Private snapshot](learn.md#private-snapshot), [Sides and overrides](learn.md#sides-and-overrides) and [Pakku pipeline](learn.md#pakku-pipeline).

Run [`build-pakku.sh`](reference.md#build-pakku.sh), then [`build-server-zip.py`](reference.md#build-server-zip.py):

```sh
bash tools/build-pakku.sh /path/to/private-overrides /path/to/pakku.jar /path/to/new/pair
python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack \
  --output /path/to/new/server.zip --java /path/to/java21/bin/java
```

- **Client:** verify the archive SHA-256, then use **Prism → Add Instance → Import** in a fresh instance. Expect trust warnings for external publishers and the embedded patched Alternate Current; do not bypass them on an unverified archive. For private hosting use a scoped, expiring URL. In-place Prism updates and save-preserving rollback are unverified ([Worlds and rollback](learn.md#worlds-and-rollback)).
- **Server:** extract the ZIP into a fresh directory, review and accept the EULA yourself ([Network exposure](learn.md#network-exposure)), then use the included start script. Installing just the server MRPACK requires a hash-verifying installer that supports the pinned NeoForge version.
- **Java flag:** apply the CVE-2026-114938 flag and verify it as described in [Java runtimes](learn.md#java-runtimes).
- **One heavy JVM at a time:** before any manual boot on the agent machine, `mkdir -p run/candidate-intake` and hold an exclusive `flock` on `run/candidate-intake/.runtime.lock` for the session — the same gate the autoresearch lanes share (`.auto/measure.sh` already holds it per lane). Concurrent JVMs invalidated benchmarks and OOM-killed boots in past threads; if the lock is held, wait or report blocked, do not boot anyway.
- **Remote playtest:** online mode, allowlist, and per-client UDP verification live in [Network exposure](learn.md#network-exposure). Record network conditions.
- **Worlds:** back up, test a restore, and keep the old server with its save, per [Worlds and rollback](learn.md#worlds-and-rollback).

[Checks and receipts](../CONTRIBUTING.md) · [Playtest gates](pack-catalog-and-work-orders.md) · [Distribution gate](distribution-release-gate.md) · [Learn](learn.md)
