# packwiz installer comparison: end-user experience

Compared:

- [ookkoouu/packwiz-install](https://github.com/ookkoouu/packwiz-install)
- [packwiz/packwiz-installer](https://github.com/packwiz/packwiz-installer)

## Executive summary

`packwiz-install` is the lower-friction runtime for a pack author who can configure a
launcher pre-launch hook: it is a native executable, needs no Java, and has a small
command surface. For the player, however, it is mostly a silent command-line updater:
the player gets little feedback, no optional-mod chooser, and no interactive recovery
when individual downloads fail.

`packwiz-installer` has more player-facing behavior. Its bootstrapper can keep the
installer current, it normally opens a GUI, shows progress, supports optional-mod
selection, lets players continue while excluding failed downloads, and can update
MultiMC/Prism-style component metadata. The tradeoff is a Java runtime plus the
installer/bootstrapper integration, and a more involved first-time setup.

## Player-facing comparison

| Area | `packwiz-install` | `packwiz-installer` |
|---|---|---|
| Runtime prerequisite | Ships native Linux, macOS, and Windows x64/arm64 binaries; README explicitly says Java is not required. ([README](https://github.com/ookkoouu/packwiz-install#readme), [release assets](https://github.com/ookkoouu/packwiz-install/releases/latest), [GoReleaser config](https://github.com/ookkoouu/packwiz-install/blob/main/.goreleaser.yaml)) | A JAR; the README says it needs [packwiz-installer-bootstrap](https://github.com/comp500/packwiz-installer-bootstrap) to be used, so the player depends on Java and the bootstrap/launcher arrangement. ([README](https://github.com/packwiz/packwiz-installer#readme), [build.gradle.kts](https://github.com/packwiz/packwiz-installer/blob/main/build.gradle.kts)) |
| First install | Player downloads/copies a binary into `.minecraft` and runs `packwiz-install install <URL>`. The documented automatic path requires the pack author to configure a launcher pre-launch hook. ([README](https://github.com/ookkoouu/packwiz-install#readme)) | Typically invoked by the bootstrapper as part of the launcher instance. The installer accepts a pack URI and defaults its pack folder to the JAR directory; it can also work in CLI mode. ([Main.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/Main.kt)) |
| Update experience | Re-downloads the pack metadata and compares local files by hashes, then prints `Added`, `Removed`, `Unchanged`, and `Complete.` There is no progress UI or per-file interactive state. ([install.go](https://github.com/ookkoouu/packwiz-install/blob/main/cmd/install.go), [installer.go](https://github.com/ookkoouu/packwiz-install/blob/main/core/installer.go)) | Shows staged progress such as loading manifests, checking local files, comparing files, and downloading. The GUI has a progress bar, cancel button, and optional-mod button. ([UpdateManager.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/UpdateManager.kt), [InstallWindow.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/InstallWindow.kt)) |
| Optional mods | The converted internal model contains path/hash/side/download data but no optional-mod selection flow; the documented command installs the pack as one unit. ([pack.go](https://github.com/ookkoouu/packwiz-install/blob/main/core/pack.go), [install.go](https://github.com/ookkoouu/packwiz-install/blob/main/cmd/install.go)) | GUI players can open an optional-mod dialog, see names/descriptions, and toggle choices. The selection is persisted in the local manifest. CLI mode currently enables options automatically because choice is not implemented there. ([GUIHandler.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/GUIHandler.kt), [OptionsSelectWindow.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/OptionsSelectWindow.kt), [CLIHandler.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/cli/CLIHandler.kt)) |
| Failed downloads | The install aborts on an error and returns an error to the command line; there is no documented per-file continue/ignore flow. ([installer.go](https://github.com/ookkoouu/packwiz-install/blob/main/core/installer.go), [root.go](https://github.com/ookkoouu/packwiz-install/blob/main/cmd/root.go)) | GUI lists failed files and stack traces, and offers `Continue`, `Cancel launch`, `Ignore update`, `Open missing mods`, and `Report issue` where applicable. A player can therefore launch without a broken optional/downloaded file, subject to pack behavior. ([ExceptionListWindow.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/ExceptionListWindow.kt), [GUIHandler.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/GUIHandler.kt)) |
| Cancellation | The command context can stop work, but the normal end-user path is a shell command rather than a visible cancelable window. ([install.go](https://github.com/ookkoouu/packwiz-install/blob/main/cmd/install.go)) | GUI cancellation closes the HTTP client, asks whether to quit or ignore the update, and can let the game start without updating. ([GUIHandler.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/GUIHandler.kt), [UpdateManager.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/UpdateManager.kt)) |
| Minecraft/loader version changes | The inspected code installs pack files but does not update launcher component metadata. ([pack.go](https://github.com/ookkoouu/packwiz-install/blob/main/core/pack.go), [installer.go](https://github.com/ookkoouu/packwiz-install/blob/main/core/installer.go)) | Detects and updates supported MultiMC component entries for Minecraft, Forge, NeoForge, Fabric, Quilt, and LiteLoader, and asks the player to update, continue, or cancel. ([LauncherUtils.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/LauncherUtils.kt), [GUIHandler.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/ui/gui/GUIHandler.kt)) |
| Offline/stale local state | Uses a simple `.pw-install/installed.json` cache and validates files during installation. A failed run returns an error. ([installer.go](https://github.com/ookkoouu/packwiz-install/blob/main/core/installer.go)) | Uses a manifest cache with hashes, cached locations, optional-state, and side information; it can distinguish already-valid files, removed files, wrong-side files, and failed files. ([ManifestFile.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/metadata/ManifestFile.kt), [DownloadTask.kt](https://github.com/packwiz/packwiz-installer/blob/main/src/main/kotlin/link/infra/packwiz/installer/DownloadTask.kt)) |

## Recommendation by audience

- **Best default for a polished public modpack:** `packwiz-installer`, especially when
  the target audience uses Prism/MultiMC-like launchers and the pack has optional mods
  or a meaningful chance of transient download failures.
- **Best for a controlled/simple deployment:** `packwiz-install`, when the pack author
  controls the launcher pre-launch hook, wants no Java dependency, and is comfortable
  with command-line output and fail-the-update behavior.
- **Best migration consideration:** changing to `packwiz-install` is not just swapping
  binaries. It changes the player contract from an interactive launcher updater to a
  pre-launch command, and pack authors should specifically verify optional mods,
  loader-version updates, failure behavior, and whether their chosen launcher exposes
  the required hook consistently.

## Maintenance caveat

The latest GitHub releases visible for this comparison are `v1.1.4` for
`packwiz-install` (2024-03-29) and `v0.5.14` for `packwiz-installer` (2024-04-21):
[packwiz-install releases](https://github.com/ookkoouu/packwiz-install/releases/latest),
[packwiz-installer releases](https://github.com/packwiz/packwiz-installer/releases/latest).
That does not by itself establish which is safer, but it means pack authors should
test against their current launcher and Java versions rather than infer compatibility
from release recency.
