# MagicLib 0.8.882: Mineaeronatics repack recipe and corresponding source

`overrides/mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` is a local metadata-only repack
of the pinned publisher file `MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` from
[Modrinth version t8Km6ejk](https://modrinth.com/mod/magiclib/version/t8Km6ejk).

- Publisher file: 1,752,639 bytes, SHA-512
  `ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3`
  (SHA-256 `c8f68db9bc4d09cd1c98f5bb8da1cbc2f7296e11aaae2dff9e348cc413fa8c35`).
- Upstream source: [Hendrix-Shen/MagicLib](https://github.com/Hendrix-Shen/MagicLib),
  tag `0.8-patch.17`, commit `e3415015670294479745f7ae9cc319ba4ddefe2a`.
- Repacked output: 1,730,664 bytes, SHA-256
  `c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002`, SHA-512
  `a6fba0e6e71984e7a405155c9dcd5581b66af7c7e82590f3dfa26ecdccddb05f54d665a1184f2b65c3528dda1e89e3fb1395c09f9dc78e882c22004a091e841f`.

The local repack makes exactly these changes and leaves the other 1,291 common entries
byte-identical:

1. Removes `magiclib-malilib-extra.mixins.json`,
   `top/hendrixshen/magiclib/entrypoint/malilib/` and its `MagicLibNeoForge.class`, because that
   mixin targets a method removed in the frozen-pack MaLiLib.
2. Replaces `META-INF/MANIFEST.MF`, `META-INF/mods.toml` and `META-INF/neoforge.mods.toml` with
   the tracked files under `metadata/` (template placeholders expanded; malilib-extra submod,
   mixin entry and dependency removed; license metadata left `LGPL-3`).

## Reproduce the embedded JAR

```sh
luajit tools/packtools.lua magiclib-repack \
  /path/to/publisher/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar \
  /tmp/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar
```

The script verifies the publisher SHA-512, preserves each ZIP entry's order, compression,
timestamps, permissions and flags, writes the tracked metadata files in place, verifies the
output SHA-256/SHA-512, and refuses to overwrite an existing output.

To let a clean clone build the pack without downloading the publisher file, the repacked output
is also tracked at `vendor/magiclib/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` with the
hashes above. `luajit tools/packtools.lua stage-public-inputs` copies it into `.pakku/overrides/mods/` and verifies
it against `pakku/full-source/overrides.sha256`.

## Corresponding source (LGPL-3.0)

MagicLib's metadata declares `LGPL-3` (Modrinth labels it `LGPL-3.0-only`), and the publisher
JAR embeds `LICENSE` (LGPLv3, preserved as
[MagicLib-LGPL-3.0.txt](../../licenses/MagicLib-LGPL-3.0.txt)) and `LICENSE_MixinExtras` (MIT,
preserved as [MixinExtras-MIT.txt](../../licenses/MixinExtras-MIT.txt)). The repacked JAR is a
modified library, so recipients must be able to obtain its corresponding source: the upstream
source at commit `e3415015670294479745f7ae9cc319ba4ddefe2a` plus the local modification files.

`magiclib-source-bundle` builds that complete corresponding-source archive:

```sh
luajit tools/packtools.lua magiclib-source-bundle /tmp/MagicLib-0.8.882-corresponding-source.zip
```

It downloads
`https://github.com/Hendrix-Shen/MagicLib/archive/e3415015670294479745f7ae9cc319ba4ddefe2a.tar.gz`
(573,505 bytes, SHA-256
`4405ab75645e0713c32372ed8a0524c74e97725aac3b50772a097475d817b5c9`), verifies that hash,
and writes a deterministic ZIP containing `upstream/` (source tree at that commit), `local/`
(`tools/packtools.lua`, `tools/packlib.lua`, this README, the three `metadata/` files), the
LGPL/MixinExtras license texts, the corresponding-source notice and `SOURCE-MANIFEST.txt`. The
same source is available publicly at the upstream URL above, and
[MagicLib-CORRESPONDING-SOURCE.md](../../licenses/MagicLib-CORRESPONDING-SOURCE.md) carries the
written offer shipped with the pack.
