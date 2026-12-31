#!/usr/bin/env python3
"""Generate the Dye Depot colour-variant asset pack for five consumer mods.

Reads pinned mod JARs (unmodified Modrinth references) and writes an OpenLoader
resource pack providing the 16 Dye Depot colour variants that the consumers
register through DyeColor.values() but do not ship assets for.

Usage:
    python3 tools/generate-dye-depot-assets.py --jar-dir JARS \
        --create-jar CREATE_JAR --output side-overrides/client/config/openloader/packs/minea-dye-depot-assets
"""

import argparse
import json
import struct
import zlib
from pathlib import Path

NEW_COLORS = (
    "maroon", "rose", "coral", "indigo", "navy", "slate", "olive", "amber",
    "beige", "teal", "mint", "aqua", "verdant", "forest", "ginger", "tan",
)

# DDDyes colour field values from dye_depot 2.1.3 (registry.DDDyes static init).
COLOR_RGB = {
    "maroon": 8070931, "rose": 16735844, "coral": 14645080, "indigo": 3350103,
    "navy": 1391972, "slate": 5004934, "olive": 9211690, "amber": 14135040,
    "beige": 14800291, "teal": 3111783, "mint": 3722877, "aqua": 6222028,
    "verdant": 2447124, "forest": 3318566, "ginger": 13590817, "tan": 16030813,
}


def rgb_tuple(value):
    return ((value >> 16) & 0xFF, (value >> 8) & 0xFF, value & 0xFF)


def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def decode_png(data):
    """Decode a non-interlaced 1/2/4/8-bit PNG into (width, height, RGBA pixels)."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    pos = 8
    width = height = bit_depth = color_type = 0
    interlace = -1
    palette = []
    alpha = b""
    idat = bytearray()
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if kind == b"IHDR":
            width, height, bit_depth, color_type, _comp, _filt, interlace = struct.unpack(
                ">IIBBBBB", chunk)
        elif kind == b"PLTE":
            palette = [tuple(chunk[i:i + 3]) for i in range(0, len(chunk), 3)]
        elif kind == b"tRNS":
            alpha = chunk
        elif kind == b"IDAT":
            idat.extend(chunk)
        elif kind == b"IEND":
            break
    if width == 0 or height == 0 or interlace != 0 or bit_depth not in (1, 2, 4, 8):
        raise ValueError(f"unsupported PNG layout: {width}x{height} bd={bit_depth} interlace={interlace}")
    if color_type not in (0, 2, 3, 4, 6):
        raise ValueError(f"unsupported PNG colour type: {color_type}")
    if color_type == 3 and not palette:
        raise ValueError("indexed PNG is missing PLTE")
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
    row_bytes = (width * channels * bit_depth + 7) // 8
    bpp = max(1, (channels * bit_depth + 7) // 8)
    raw = zlib.decompress(bytes(idat))
    rows = []
    prev = bytearray(row_bytes)
    cursor = 0
    for _ in range(height):
        filter_type = raw[cursor]
        cursor += 1
        row = bytearray(raw[cursor:cursor + row_bytes])
        cursor += row_bytes
        for i in range(row_bytes):
            left = row[i - bpp] if i >= bpp else 0
            up = prev[i]
            up_left = prev[i - bpp] if i >= bpp else 0
            if filter_type == 1:
                row[i] = (row[i] + left) & 0xFF
            elif filter_type == 2:
                row[i] = (row[i] + up) & 0xFF
            elif filter_type == 3:
                row[i] = (row[i] + ((left + up) >> 1)) & 0xFF
            elif filter_type == 4:
                row[i] = (row[i] + _paeth(left, up, up_left)) & 0xFF
            elif filter_type != 0:
                raise ValueError(f"unsupported PNG filter {filter_type}")
        rows.append(row)
        prev = row

    def sample(row, x):
        if bit_depth == 8:
            return row[x]
        bit_pos = x * bit_depth
        byte = row[bit_pos // 8]
        shift = 8 - bit_depth - (bit_pos % 8)
        return (byte >> shift) & ((1 << bit_depth) - 1)

    pixels = []
    max_sample = (1 << bit_depth) - 1
    for row in rows:
        for x in range(width):
            if color_type == 0:
                value = sample(row, x) * 255 // max_sample if bit_depth < 8 else row[x]
                pixels.append((value, value, value, 255))
            elif color_type == 2:
                o = x * 3
                pixels.append((row[o], row[o + 1], row[o + 2], 255))
            elif color_type == 3:
                index = sample(row, x)
                r, g, b = palette[index]
                a = alpha[index] if index < len(alpha) else 255
                pixels.append((r, g, b, a))
            elif color_type == 4:
                o = x * 2
                pixels.append((row[o], row[o], row[o], row[o + 1]))
            else:
                o = x * 4
                pixels.append((row[o], row[o + 1], row[o + 2], row[o + 3]))
    return width, height, pixels


def encode_png(width, height, pixels):
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            r, g, b, a = pixels[y * width + x]
            raw.extend((r, g, b, a))
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(
            ">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def tint_png(data, color_name):
    width, height, pixels = decode_png(data)
    tr, tg, tb = rgb_tuple(COLOR_RGB[color_name])
    lums = []
    for r, g, b, a in pixels:
        if a:
            lums.append((0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0)
    ref = max(lums) if lums else 1.0
    ref = max(ref, 0.5)
    out = []
    for r, g, b, a in pixels:
        if a == 0:
            out.append((0, 0, 0, 0))
            continue
        lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
        scale = min(1.0, lum / ref)
        out.append((round(tr * scale), round(tg * scale), round(tb * scale), a))
    return encode_png(width, height, out)


def replace_color(text, template_color, color):
    return text.replace(template_color, color)


class Generator:
    def __init__(self, jars, create_jar, output):
        self.jars = {name: Path(path) for name, path in jars.items()}
        self.create_jar = Path(create_jar)
        self.output = Path(output)
        self.written = {}
        self.files = {}
        for name, path in self.jars.items():
            self.files[name] = self._read_jar(path)
        self.files["create"] = self._read_jar(self.create_jar)

    @staticmethod
    def _read_jar(path):
        import zipfile
        z = zipfile.ZipFile(path)
        return {n: z.read(n) for n in z.namelist() if not n.endswith("/")}

    def write(self, rel, data):
        if rel.endswith((".json", ".mcmeta")):
            data = data.replace(b"\r\n", b"\n")
        old = self.written.get(rel)
        if old is not None and old != data:
            raise ValueError(f"conflicting generated file: {rel}")
        self.written[rel] = data

    def copy_template(self, jar, source, dest, template_color, color):
        text = self.files[jar][source].decode("utf-8")
        self.write(dest, replace_color(text, template_color, color).encode("utf-8"))

    def copy_raw(self, jar, source, dest):
        self.write(dest, self.files[jar][source])

    def tint_texture(self, jar, source, dest, color):
        self.write(dest, tint_png(self.files[jar][source], color))

    def generate(self):
        # 1. TFMG: 9 blockstates, 11 block models, 9 item models, 6 textures/mcmeta per colour.
        tfmg = "tfmg"
        states = [
            "white_concrete", "white_concrete_slab", "white_concrete_stairs",
            "white_concrete_wall", "white_rebar_concrete", "white_rebar_concrete_slab",
            "white_rebar_concrete_stairs", "white_rebar_concrete_wall",
            "liquid_white_concrete",
        ]
        block_models = [
            "liquid_white_concrete", "white_concrete", "white_concrete_bottom",
            "white_concrete_top", "white_concrete_stairs", "white_concrete_stairs_inner",
            "white_concrete_stairs_outer", "white_concrete_wall_post",
            "white_concrete_wall_side", "white_concrete_wall_side_tall",
            "white_rebar_concrete",
        ]
        item_models = [
            "liquid_white_concrete_bucket", "white_concrete", "white_concrete_slab",
            "white_concrete_stairs", "white_concrete_wall", "white_rebar_concrete",
            "white_rebar_concrete_slab", "white_rebar_concrete_stairs",
            "white_rebar_concrete_wall",
        ]
        for color in NEW_COLORS:
            for name in states:
                dest = replace_color(f"assets/tfmg/blockstates/{name}.json", "white", color)
                self.copy_template(tfmg, f"assets/tfmg/blockstates/{name}.json", dest, "white", color)
            for name in block_models:
                dest = replace_color(f"assets/tfmg/models/block/{name}.json", "white", color)
                self.copy_template(tfmg, f"assets/tfmg/models/block/{name}.json", dest, "white", color)
            for name in item_models:
                dest = replace_color(f"assets/tfmg/models/item/{name}.json", "white", color)
                self.copy_template(tfmg, f"assets/tfmg/models/item/{name}.json", dest, "white", color)
            # concrete texture: Dye Depot's own colour-matched concrete art (raw PNG copy).
            self.copy_raw(
                "dye_depot",
                f"assets/dye_depot/textures/block/{color}_concrete.png",
                f"assets/tfmg/textures/block/concrete/{color}.png",
            )
            for suffix in ("still", "flow"):
                src = f"assets/tfmg/textures/fluid/concrete/white_{suffix}.png"
                dst = f"assets/tfmg/textures/fluid/concrete/{color}_{suffix}.png"
                self.tint_texture("tfmg", src, dst, color)
                cm = src + ".mcmeta"
                self.copy_raw("tfmg", cm, dst + ".mcmeta")
            self.tint_texture(
                "tfmg",
                "assets/tfmg/textures/item/concrete_bucket/white.png",
                f"assets/tfmg/textures/item/concrete_bucket/{color}.png",
                color,
            )

        # 2. Bits 'n' Bobs: the colour blockstates are identical to the vanilla-colour ones.
        bits = "bits"
        for color in NEW_COLORS:
            for template, family in (("black_nixie_board", "nixie_board"),
                                     ("black_large_nixie_tube", "large_nixie_tube")):
                self.copy_raw(
                    bits,
                    f"assets/bits_n_bobs/blockstates/{template}.json",
                    f"assets/bits_n_bobs/blockstates/{color}_{family}.json",
                )

        # 3. Create Deco shipping containers: state, block model, item model, 12 tinted textures.
        deco = "createdeco"
        container_textures = sorted(
            name[len("assets/createdeco/textures/block/palettes/shipping_containers/white/"):]
            for name in self.files[deco]
            if name.startswith("assets/createdeco/textures/block/palettes/shipping_containers/white/")
            and name.endswith(".png")
        )
        for color in NEW_COLORS:
            self.copy_template(
                deco, "assets/createdeco/blockstates/white_shipping_container.json",
                f"assets/createdeco/blockstates/{color}_shipping_container.json", "white", color)
            self.copy_template(
                deco, "assets/createdeco/models/block/white_shipping_container.json",
                f"assets/createdeco/models/block/{color}_shipping_container.json", "white", color)
            self.copy_template(
                deco, "assets/createdeco/models/item/white_shipping_container.json",
                f"assets/createdeco/models/item/{color}_shipping_container.json", "white", color)
            for texture in container_textures:
                src = f"assets/createdeco/textures/block/palettes/shipping_containers/white/{texture}"
                dst = f"assets/createdeco/textures/block/palettes/shipping_containers/{color}/{texture}"
                self.tint_texture(deco, src, dst, color)

        # 4. Create High Seas sails: state/model plus side and Create canvas textures.
        seas = "seas"
        for color in NEW_COLORS:
            self.copy_template(
                seas, "assets/create_high_seas/blockstates/black_sail.json",
                f"assets/create_high_seas/blockstates/{color}_sail.json", "black", color)
            self.copy_template(
                seas, "assets/create_high_seas/models/block/black_sail.json",
                f"assets/create_high_seas/models/block/{color}_sail.json", "black", color)
            self.tint_texture(
                seas, "assets/create_high_seas/textures/block/sail/side_white.png",
                f"assets/create_high_seas/textures/block/sail/side_{color}.png", color)
            self.tint_texture(
                "create", "assets/create/textures/block/sail/canvas_white.png",
                f"assets/create/textures/block/sail/canvas_{color}.png", color)

        # 5. Joy of Creation balloons: state/model/item/deflated item + three textures.
        joc = "joc"
        for color in NEW_COLORS:
            self.copy_template(
                joc, "assets/joc/blockstates/white_balloon.json",
                f"assets/joc/blockstates/{color}_balloon.json", "white", color)
            self.copy_template(
                joc, "assets/joc/models/block/balloon_white.json",
                f"assets/joc/models/block/balloon_{color}.json", "white", color)
            self.copy_template(
                joc, "assets/joc/models/item/white_balloon.json",
                f"assets/joc/models/item/{color}_balloon.json", "white", color)
            self.copy_template(
                joc, "assets/joc/models/item/deflated_balloon_white.json",
                f"assets/joc/models/item/deflated_balloon_{color}.json", "white", color)
            self.tint_texture(
                joc, "assets/joc/textures/block/balloon_white.png",
                f"assets/joc/textures/block/balloon_{color}.png", color)
            self.tint_texture(
                joc, "assets/joc/textures/block/balloon_white_connected.png",
                f"assets/joc/textures/block/balloon_{color}_connected.png", color)
            self.tint_texture(
                joc, "assets/joc/textures/item/deflated_balloon_white.png",
                f"assets/joc/textures/item/deflated_balloon_{color}.png", color)

        pack_meta = {
            "pack": {
                "pack_format": 34,
                "description": "Mineaeronatics: Dye Depot colour-variant assets for TFMG, Bits 'n' Bobs, Create Deco, Create High Seas and JOC",
            }
        }
        self.write("pack.mcmeta", (json.dumps(pack_meta, indent=2) + "\n").encode("utf-8"))

    def validate(self):
        """Check every generated model/texture reference resolves in jars or generated files."""
        present = set(self.written)
        for files in self.files.values():
            present.update(files)
        errors = []
        def resolve_model(ref):
            ns, _, path = ref.partition(":")
            if not path:
                ns, path = "minecraft", ns
            if ns == "minecraft":
                return None
            return f"assets/{ns}/models/{path}.json"
        def check_model(path, seen=None):
            if path is None:
                return
            seen = seen if seen is not None else set()
            if path in seen or path in self.seen_ok:
                return
            if path not in present:
                errors.append(f"missing model {path}")
                return
            seen.add(path)
            data = self.written.get(path)
            if data is None:
                for files in self.files.values():
                    if path in files:
                        data = files[path]
                        break
            if data is None or path.endswith(".json") is False:
                return
            doc = json.loads(data.decode("utf-8"))
            parent = doc.get("parent")
            if parent:
                check_model(resolve_model(parent), seen)
            for texture in (doc.get("textures") or {}).values():
                ns, _, tex = texture.partition(":")
                if not tex:
                    ns, tex = "minecraft", ns
                if ns == "minecraft":
                    continue
                tex_path = f"assets/{ns}/textures/{tex}.png"
                if tex_path not in present:
                    errors.append(f"missing texture {tex_path} (from {path})")
            self.seen_ok.add(path)
        self.seen_ok = set()
        blockstates = [p for p in self.written if "/blockstates/" in p and p.endswith(".json")]
        for path in blockstates:
            doc = json.loads(self.written[path].decode("utf-8"))
            models = set()
            def walk(node):
                if isinstance(node, dict):
                    if isinstance(node.get("model"), str):
                        models.add(node["model"])
                    for v in node.values():
                        walk(v)
                elif isinstance(node, list):
                    for v in node:
                        walk(v)
            walk(doc)
            for model in models:
                check_model(resolve_model(model))
        model_files = [p for p in self.written if "/models/" in p and p.endswith(".json")]
        for path in model_files:
            check_model(path)
        if len(blockstates) != 224:
            errors.append(f"expected 224 generated blockstates, got {len(blockstates)}")
        return errors

    def flush(self):
        if self.output.exists():
            raise ValueError(f"output already exists: {self.output}")
        self.output.mkdir(parents=True)
        for rel in sorted(self.written):
            target = self.output / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(self.written[rel])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jar-dir", type=Path, required=True)
    parser.add_argument("--create-jar", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    jars = {
        "tfmg": args.jar_dir / "tfmg-1.21.1-1.3.3a-community.jar",
        "bits": args.jar_dir / "bits_n_bobs-2.3.5.jar",
        "createdeco": args.jar_dir / "createdeco-2.2.0.jar",
        "seas": args.jar_dir / "create_submarine-3.4.8.jar",
        "joc": args.jar_dir / "joc-1.2.1.jar",
        "dye_depot": args.jar_dir / "dye-depot-1.21.1-neoforge-2.1.3.jar",
    }
    gen = Generator(jars, args.create_jar, args.output)
    gen.generate()
    errors = gen.validate()
    if errors:
        for error in errors[:40]:
            print("ERROR", error)
        return 1
    gen.flush()
    counts = {}
    for rel in gen.written:
        key = rel.split("/")[1] if rel.startswith("assets/") else "pack.mcmeta"
        counts[key] = counts.get(key, 0) + 1
    print(f"wrote {len(gen.written)} files to {args.output}: {dict(sorted(counts.items()))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
