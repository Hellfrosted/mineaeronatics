# Distribution release gate

**Blocked.** Private development may continue. No live snapshot is approved for publication, rehosting or updates — [why](learn.md#distribution-gate). Earlier [rights reviews](../research/distribution-review.md) apply only to their frozen inputs.

- **Complementary:** Do not upload the shader ZIP. Verify the exact file, credit and platform terms. For an off-platform archive or update feed, obtain exact-channel clarification or review a shader-free variant. [Shader license](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt)
- **TMRV Updated 0.9.4:** The CurseForge CDN fails Modrinth upload validation; exact source mapping and component rights remain open. [Evidence](../research/tmrv-094-distribution-rights.md)
- **Copied configs and data:** Resolve Sparse Structures MIT/CC0 provenance, Tectonic's incomplete MIT notice, and Create: Connected comment and loot-table obligations. Include ServerCore and newer datapacks in the review. [Notices](../licenses/OVERRIDE-NOTICES.md) · [override review](../research/expanded-override-rights.md)
- **Embedded JARs:** Review the [patched Alternate Current](../vendor/alternate-current/README.md) and every JAR in the runnable server ZIP as bundled material, not links.

To clear the gate, the owner must designate an exact snapshot and channel. Freeze and hash build inputs, inventory every shipped reference and nested asset, and confirm rights, required notices/source and platform rules. [Expanded inventory](../research/distribution-expanded-inventory.md) · [channel scope](../research/distribution-platform-scope.md)

[Build](building.md) twice and compare with [`compare-pack-archives.py`](reference.md#compare-pack-archives.py). Record archive SHA-256/SHA-512; inspect files, sides, hashes and notices. Install the exact archives cleanly, verify startup and a join ([evidence](learn.md#verification-and-evidence)), then pass the [gameplay and load gates](pack-catalog-and-work-orders.md). Publication requires a human decision for that snapshot and channel; changed inputs or terms reopen review.
