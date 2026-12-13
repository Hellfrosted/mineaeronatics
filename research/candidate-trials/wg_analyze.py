import sys, struct, zlib, json
from pathlib import Path
from collections import Counter

class R:
    def __init__(self, b): self.b=b; self.i=0
    def u8(self): v=self.b[self.i]; self.i+=1; return v
    def i16(self): v=struct.unpack_from('>h', self.b, self.i)[0]; self.i+=2; return v
    def i32(self): v=struct.unpack_from('>i', self.b, self.i)[0]; self.i+=4; return v
    def i64(self): v=struct.unpack_from('>q', self.b, self.i)[0]; self.i+=8; return v
    def f32(self): v=struct.unpack_from('>f', self.b, self.i)[0]; self.i+=4; return v
    def f64(self): v=struct.unpack_from('>d', self.b, self.i)[0]; self.i+=8; return v
    def s(self):
        n=self.i16(); v=self.b[self.i:self.i+n].decode('utf-8', 'replace'); self.i+=n; return v
    def arr(self, n): v=self.b[self.i:self.i+n]; self.i+=n; return v

def read_tag(r, t):
    if t == 1: return r.u8()
    if t == 2: return r.i16()
    if t == 3: return r.i32()
    if t == 4: return r.i64()
    if t == 5: return r.f32()
    if t == 6: return r.f64()
    if t == 7:
        n = r.i32(); return r.arr(n)
    if t == 8: return r.s()
    if t == 9:
        et = r.u8(); n = r.i32()
        return [read_tag(r, et) for _ in range(n)]
    if t == 10:
        out = {}
        while True:
            tt = r.u8()
            if tt == 0: break
            name = r.s()
            out[name] = read_tag(r, tt)
        return out
    if t == 11:
        n = r.i32(); return [r.i32() for _ in range(n)]
    if t == 12:
        n = r.i32(); return [r.i64() for _ in range(n)]
    raise ValueError(f"type {t}")

def parse_chunk(data):
    # data: compression byte + payload (1.21: 1=gzip,2=zlib,3=none, 0x80+ = custom)
    comp = data[0]
    payload = data[1:]
    if comp == 2: raw = zlib.decompress(payload)
    elif comp == 1:
        import gzip; raw = gzip.decompress(payload)
    else: raw = payload
    r = R(raw)
    t = r.u8()
    if t != 10: return None
    _name = r.s()
    return read_tag(r, 10)

def analyze_world(world: Path):
    stats = {
        "chunks": 0, "heights": [], "biomes": Counter(), "sections_biomes": 0,
        "structures": Counter(), "structure_chunks": 0, "errors": 0,
    }
    regions = sorted(world.glob("region/*.mca")) + sorted(world.glob("DIM*/region/*.mca"))
    for mca in regions:
        blob = mca.read_bytes()
        if len(blob) < 8192: continue
        for idx in range(1024):
            off_sec = blob[idx*4:idx*4+3]
            off = int.from_bytes(off_sec, 'big')
            if off == 0: continue
            start = off * 4096
            length = struct.unpack_from('>I', blob, start)[0]
            # length includes compression byte; sector data follows 4-byte length
            payload = blob[start+4:start+4+length]
            try:
                root = parse_chunk(payload)
            except Exception:
                stats["errors"] += 1
                continue
            if not root: continue
            # 1.21.2+ chunk root has 'Level' key in older, root-level in 1.21.1? handle both
            lvl = root.get('Level', root)
            stats["chunks"] += 1
            hm = (lvl.get('Heightmaps') or root.get('Heightmaps') or {})
            mb = hm.get('MOTION_BLOCKING')
            if mb:
                # 256 entries, 9 bits each, 7 per long LSB-first (top bit unused)
                vals = []
                mb = [x & 0xFFFFFFFFFFFFFFFF for x in mb]
                mask = (1 << 9) - 1
                for lng in mb:
                    for k in range(7):
                        vals.append((lng >> (9 * k)) & mask)
                stats["heights"].extend(vals[:256])
            # biomes from sections
            for sec in lvl.get('sections') or []:
                b = sec.get('biomes') or {}
                pal = b.get('palette') or []
                for name in pal:
                    if isinstance(name, str):
                        stats["biomes"][name] += 1
                stats["sections_biomes"] += 1
            structs = lvl.get('structures') or root.get('structures') or {}
            starts = structs.get('starts') or {}
            if starts:
                stats["structure_chunks"] += 1
                for sid in starts.keys():
                    stats["structures"][sid] += 1
    return stats

def summarize(name, world):
    st = analyze_world(Path(world))
    h = st["heights"]
    if h:
        mean = sum(h)/len(h)
        var = sum((x-mean)**2 for x in h)/len(h)
        hstat = f"h_mean={mean:.1f} h_std={var**0.5:.1f} h_min={min(h)} h_max={max(h)} n={len(h)}"
    else:
        hstat = "no heightmaps"
    total_biome_sections = sum(st["biomes"].values()) or 1
    top_biomes = st["biomes"].most_common(8)
    print(f"== {name}")
    print(f" chunks={st['chunks']} errors={st['errors']} {hstat}")
    print(f" distinct_biomes={len(st['biomes'])} top={top_biomes}")
    print(f" structure_start_chunks={st['structure_chunks']} distinct_structures={len(st['structures'])}")
    for sid, c in st["structures"].most_common(30):
        print(f"   {c:4d} {sid}")
    return st

if __name__ == "__main__":
    summarize(sys.argv[1], sys.argv[2])
