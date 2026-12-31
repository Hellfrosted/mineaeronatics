# MagicLib repacked embedded JAR: LGPL notice and corresponding-source offer

This notice accompanies `mods/MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar` in the
Mineaeronatics pack. It is a modified copy of MagicLib, distributed under the GNU Lesser
General Public License v3.0 (the pinned JAR declares `LGPL-3`; Modrinth labels it
`LGPL-3.0-only`).

## Work and provenance

- Upstream project: [Hendrix-Shen/MagicLib](https://github.com/Hendrix-Shen/MagicLib),
  tag `0.8-patch.17`, commit `e3415015670294479745f7ae9cc319ba4ddefe2a`.
- Pinned publisher file: Modrinth version
  [`t8Km6ejk`](https://modrinth.com/mod/magiclib/version/t8Km6ejk),
  `MagicLib-mc1.21.1-neoforge-0.8.882-stable.jar`, 1,752,639 bytes, SHA-512
  `ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3`.
- Local modified JAR: 1,730,664 bytes, SHA-256
  `c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002`, SHA-512
  `a6fba0e6e71984e7a405155c9dcd5581b66af7c7e82590f3dfa26ecdccddb05f54d665a1184f2b65c3528dda1e89e3fb1395c09f9dc78e882c22004a091e841f`.

## Local modifications

The repack is reproducible with `luajit tools/packtools.lua magiclib-repack` and the tracked files in
`vendor/magiclib/metadata/`. It makes three entry removals and three metadata replacements:

- removes `magiclib-malilib-extra.mixins.json`,
  `top/hendrixshen/magiclib/entrypoint/malilib/` and
  `top/hendrixshen/magiclib/entrypoint/malilib/MagicLibNeoForge.class` (that mixin targets a
  method removed in the frozen-pack MaLiLib);
- replaces `META-INF/MANIFEST.MF`, `META-INF/mods.toml` and `META-INF/neoforge.mods.toml`
  (template placeholders expanded; malilib-extra submod, mixin entry and dependency removed;
  license metadata left `LGPL-3`).

All other 1,291 common entries are byte-identical to the publisher JAR. The modified JAR retains
the upstream `LICENSE` (LGPLv3, also [MagicLib-LGPL-3.0.txt](MagicLib-LGPL-3.0.txt)) and
`LICENSE_MixinExtras` (MIT, also [MixinExtras-MIT.txt](MixinExtras-MIT.txt)). The pack also
ships those files in its `mineaeronatics-licenses/` directory.

## Corresponding source

The complete corresponding source for this modified JAR is:

1. the upstream source tree at commit
   `e3415015670294479745f7ae9cc319ba4ddefe2a`, available from
   <https://github.com/Hendrix-Shen/MagicLib/tree/e3415015670294479745f7ae9cc319ba4ddefe2a>
   and as the immutable archive
   <https://github.com/Hendrix-Shen/MagicLib/archive/e3415015670294479745f7ae9cc319ba4ddefe2a.tar.gz>
   (573,505 bytes, SHA-256
   `4405ab75645e0713c32372ed8a0524c74e97725aac3b50772a097475d817b5c9`); and
2. the local modification files under `vendor/magiclib/` in the Mineaeronatics repository:
   `tools/packtools.lua`, `tools/packlib.lua`, `README.md` and
   `metadata/META-INF/{MANIFEST.MF,mods.toml,neoforge.mods.toml}`.

`luajit tools/packtools.lua magiclib-source-bundle OUTPUT.zip` fetches the pinned upstream archive,
verifies its SHA-256 and writes a single deterministic ZIP containing the complete upstream
source tree, the local modification files, the license texts and this notice.

**Written offer:** the pack maintainer (Hellfrosted) will provide the complete corresponding
source described above, on physical or electronic media or by download, to any third party who
requests it, for at least three years from the date this pack version is distributed, at no more
than the cost of performing the source distribution. Requests can be made through
<https://github.com/Hellfrosted/mineaeronatics/issues>. This offer is in addition to the public
upstream URL and the reproducible bundle script above.
