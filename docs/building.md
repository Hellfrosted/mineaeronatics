# Build and install a private snapshot

From the repository root, use Python 3, Java 25 on `PATH` for [Pakku 1.5.0](https://github.com/juraj-hrivnak/Pakku/releases/tag/v1.5.0), and Java 21 for Minecraft. The builder verifies the Pakku JAR and the private `.pakku/` inputs listed in [overrides.sha256](../research/w10-pakku-slice/full-source/overrides.sha256). Keep the override root outside the checkout. Tracked config references are not build inputs. Both sides get the [tracked Geology recipe fixes](../overrides/openloader/minea-geology-fixes/), not the experimental lowercase aliases.

```sh
bash tools/build-pakku.sh /path/to/private-overrides /path/to/pakku.jar /path/to/new/pair
python3 tools/build-server-zip.py --source /path/to/new/pair/server.mrpack \
  --output /path/to/new/server.zip --java /path/to/java21/bin/java
```

The first command creates a new directory holding `client.mrpack` and `server.mrpack`. The ZIP is built from that server MRPACK, not Pakku's native server pack.

- **Client:** Verify the archive SHA-256, then use **Prism → Add Instance → Import** in a fresh instance. Expect trust warnings for external publishers and embedded patched Alternate Current; do not bypass them on an unverified archive. For private hosting use a scoped, expiring URL. In-place Prism updates and save-preserving rollback are unverified.
- **Server:** Extract the ZIP into a fresh directory, review and accept the EULA yourself, then use the included start script. Installing just the server MRPACK requires a hash-verifying installer that supports the pinned NeoForge version.
- **Java 21:** Use a vendor build fixed for [CVE-2026-114938](https://calif.io/java4shell/#recommendations), or set `-XX:-UseBASE64Intrinsics` for the client and in the HotSpot server's `user_jvm_args.txt` (included in the ZIP). Restart and verify the flag with `java @user_jvm_args.txt -XX:+PrintFlagsFinal -version`.
- **Remote playtest:** Enable online mode and an allowlist. Sable uses UDP on the Minecraft TCP port; verify a separate `UDP authentication complete` for each client. Chunksmith's optional LOD downloads use TCP on game port + 1; restrict it to intended clients. Record network conditions.
- **Worlds:** Back up the complete world off-instance after a clean stop and test a restore in a fresh instance of the same build. Keep the old server and untouched save together for rollback. Fast Async Backups does not schedule backups and exposes backup and retention commands to non-ops; restrict or replace them before admitting untrusted players.

[Checks and receipts](../CONTRIBUTING.md) · [Playtest gates](pack-catalog-and-work-orders.md) · [Distribution gate](distribution-release-gate.md)
