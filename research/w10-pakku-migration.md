# W10 Pakku migration evaluation

**Status: no cutover.** Packwiz remains the source of truth. This report records isolated parity and updater experiments; it does not establish that the migration is ready for the live pack.

## Required cutover gate

The candidate must preserve exact artifacts and hashes, client/server sides, overrides, and special pins (TMRV Updated, Generator Accelerator 2, and the metadata-patched Alternate Current JAR). Migrate builders, version auditing, validation, CI, and install/update documentation. Replace the Packwiz-specific Prism updater path with a verified equivalent.

Before switching, compare both Pakku exports against a frozen Packwiz baseline; verify repeatable exports, clean client and server installs, startup, a localhost join, and the Prism update path on the agent machine. Keep Packwiz authoritative until every check passes. Record the cutover commit and final verified Packwiz commit and hashes, and document rollback.

## Results

- The initial Pakku 1.5.0 import/re-export control failed W5 archive parity: 76 override paths and 5 file references were missing, with 187 side/environment differences.
- An isolated Pakku project using explicit sides, overrides, and a deterministic adapter matched the frozen W5 client and server MRPACKs in a full unfiltered comparison. Two projected builds matched byte-for-byte; two runnable server ZIP builds also matched the frozen W5 ZIP byte-for-byte. Raw Pakku exports are intermediates, not canonical archives.
- Prism 11.1.1 loaded a disposable instance. An offline payload rehearsal passed install, repeat, controlled update, and rollback.

These results do not verify automatic updates, loader/base-game acquisition, or rollback after gameplay. Hosted CI still needs an approved way to provision the candidate source and frozen comparison archives. Prism delivery and clean install, boot, and join using the migration output remain open. Do not cut over until those gates and the full validation above pass.
