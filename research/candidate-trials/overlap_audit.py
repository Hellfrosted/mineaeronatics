#!/usr/bin/env python3
"""Functional-overlap audit for candidate intake.

Isolated trials prove a pin loads and its probe works; they do not compare
function against the frozen pack or other verified adds. This audit fills
that gap without touching the trial harness (existing receipts keep their
harness fingerprints):

  python3 overlap_audit.py --rows 538,496,591   # candidate rows to audit
  python3 overlap_audit.py --rows 538 --recipes  # also recipe-signature collisions

It extracts item/block English names from each jar's en_us lang file,
matches functional keywords against (a) the frozen 0.1.2 mod set and
(b) every other jar already staged in the artifacts directory, and prints
candidate items whose function already exists elsewhere. Identical
English names under different namespaces (e.g. two different "Wind Rune"
items) are reported as hard collisions.

Frozen jars are read from the held client cache; set FROZEN_MODS_DIR to
override. Recipe mode additionally compares normalized shaped/shapeless
ingredient signatures between the candidate and all staged/frozen jars.
"""
import argparse
import glob
import json
import os
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _project_root() -> Path:
    if os.environ.get("MINEA_ARTIFACT_ROOT"):
        return Path(os.environ["MINEA_ARTIFACT_ROOT"])
    import subprocess

    common = subprocess.check_output(
        ["git", "rev-parse", "--git-common-dir"], cwd=ROOT, text=True
    ).strip()
    return (ROOT / common).resolve().parent


PROJECT = _project_root()
ARTIFACTS = PROJECT / "run/candidate-intake/artifacts"
FROZEN_MODS = Path(
    os.environ.get(
        "FROZEN_MODS_DIR",
        str(PROJECT)
        + "/run/mod-upgrade-followup.lDr2lj/held-fresh-staff-aim/client/mods",
    )
)

# Functional keywords: an item whose English name contains one of these
# competes with every other item (frozen or candidate) matching the same key.
FUNCTION_KEYWORDS = [
    "rune", "spell book", "spellbook", "grimoire", "staff", "wand",
    "essence", "ink", "mana", "altar", "pedestal",
    "compass", "drawer", "cabinet", "bookshelf", "shelf", "storage terminal",
    "window", "door", "trapdoor", "fence", "gate", "roof", "bridge",
    "chair", "table", "bench", "desk", "couch", "lamp", "lantern",
    "countertop", "counter", "cupboard", "toolbox",
    "backpack", "bag", "barrel", "crate", "chest",
    "backpack", "jetpack", "elytra",
    "pickaxe", "axe", "shovel", "hoe", "sword", "hammer",
    "furnace", "smelter", "kiln", "oven",
    "bed", "sleeping bag", "tent",
    "painting", "frame", "display",
    "seed", "crop", "fertilizer",
    "bucket", "bottle",
]


def jar_items(jar: Path) -> dict[str, str]:
    """{namespace:path: english name} from en_us lang entries."""
    out = {}
    try:
        z = zipfile.ZipFile(jar)
    except Exception:
        return out
    for n in z.namelist():
        m = re.match(r"assets/([^/]+)/lang/en_us\.json$", n)
        if not m:
            continue
        try:
            data = json.loads(z.read(n).decode(errors="ignore"))
        except Exception:
            continue
        for key, value in data.items():
            if ".tooltip." in key or key.endswith((".description", ".summary")):
                continue
            mm = re.match(r"(?:item|block)\.([^./]+)\.(.+)", key)
            if mm:
                out[f"{mm.group(1)}:{mm.group(2)}"] = value
    return out


def jar_recipes(jar: Path) -> dict[str, str]:
    """{recipe id-ish path: normalized signature} for shaped/shapeless."""
    out = {}
    try:
        z = zipfile.ZipFile(jar)
    except Exception:
        return out
    for n in z.namelist():
        if "/recipe/" not in n or not n.endswith(".json") or "advancement" in n:
            continue
        try:
            d = json.loads(z.read(n).decode(errors="ignore"))
        except Exception:
            continue
        rtype = d.get("type", "")
        if "shaped" in rtype:
            keys = d.get("key") or {}
            def norm(v):
                if isinstance(v, dict):
                    return v.get("item") or v.get("tag") or "?"
                if isinstance(v, list):
                    return "|".join(norm(x) for x in v)
                return "?"
            pattern = "/".join(d.get("pattern") or [])
            sig_items = ",".join(
                f"{ch}={norm(keys.get(ch, {}))}" for ch in sorted(set(pattern.replace("/", "")))
            )
            result = (d.get("result") or {}).get("id", "?")
            out[n] = f"shaped[{pattern}]{sig_items}->{result}"
        elif "shapeless" in rtype:
            ings = []
            for ing in d.get("ingredients") or []:
                if isinstance(ing, dict):
                    ings.append(ing.get("item") or ing.get("tag") or "?")
                elif isinstance(ing, list):
                    ings.append("|".join(
                        x.get("item") or x.get("tag") or "?" for x in ing if isinstance(x, dict)
                    ))
            result = (d.get("result") or {}).get("id", "?")
            out[n] = f"shapeless[{','.join(sorted(ings))}]->{result}"
    return out


def load_queue_rows(rows):
    queue = {}
    for line in (ROOT / "research/candidate-trials/queue.jsonl").read_text().splitlines():
        spec = json.loads(line)
        queue[spec["row"]] = spec
    return {r: queue[r] for r in rows if r in queue}


def keyword_index(items: dict[str, str]) -> dict[str, list[str]]:
    index = defaultdict(list)
    for item_id, name in items.items():
        low = name.lower()
        for kw in FUNCTION_KEYWORDS:
            if kw in low:
                index[kw].append(f"{name} ({item_id})")
    return index


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True, help="comma-separated candidate rows")
    ap.add_argument("--recipes", action="store_true", help="also compare recipe signatures")
    args = ap.parse_args()
    rows = [int(r) for r in args.rows.split(",") if r.strip()]
    specs = load_queue_rows(rows)

    candidate_items = {}
    for row, spec in specs.items():
        jar = ARTIFACTS / spec["file"]
        candidate_items[row] = jar_items(jar) if jar.exists() else {}
        print(f"row {row} {spec.get('name')} ({spec['file']}): {len(candidate_items[row])} item/block names")

    # Frozen inventory
    frozen_items: dict[str, str] = {}
    frozen_jars = sorted(glob.glob(str(FROZEN_MODS / "*.jar")))
    for jar in frozen_jars:
        frozen_items.update(jar_items(Path(jar)))
    print(f"frozen pack: {len(frozen_jars)} jars, {len(frozen_items)} item/block names")

    # Other staged candidates (already-audited/verified jars)
    staged_items: dict[str, str] = {}
    for jar in sorted(ARTIFACTS.glob("*.jar")):
        if any(jar.name == s["file"] for s in specs.values()):
            continue
        staged_items.update(jar_items(jar))
    print(f"other staged candidates: {len(staged_items)} item/block names")

    frozen_index = keyword_index(frozen_items)
    staged_index = keyword_index(staged_items)

    print("\n== Hard name collisions (same English name, different namespace) ==")
    owner = {}
    for source, items in [("frozen", frozen_items), ("staged", staged_items)] + [
        (f"row{row}", items) for row, items in candidate_items.items()
    ]:
        for item_id, name in items.items():
            owner.setdefault(name.lower(), []).append((source, item_id))
    for name, sources in sorted(owner.items()):
        namespaces = {s for s, _ in sources}
        involved = namespaces & {f"row{r}" for r in rows}
        if involved and len(sources) > 1:
            print(f"  {name!r}: {sources}")

    print("\n== Functional keyword overlaps ==")
    for row, items in candidate_items.items():
        index = keyword_index(items)
        print(f"-- row {row} {specs[row].get('name')}")
        for kw in sorted(index):
            frozen_hits = frozen_index.get(kw, [])
            staged_hits = staged_index.get(kw, [])
            own = index[kw]
            if frozen_hits or staged_hits:
                print(f"  [{kw}] own={len(own)} frozen={len(frozen_hits)} staged={len(staged_hits)}")
                for hit in own[:6]:
                    print(f"      own: {hit}")
                for hit in frozen_hits[:3]:
                    print(f"      frozen: {hit}")
                for hit in staged_hits[:3]:
                    print(f"      staged: {hit}")

    if args.recipes:
        print("\n== Recipe signature collisions (same inputs, different result) ==")
        known = {}
        for jar in frozen_jars:
            for path, sig in jar_recipes(Path(jar)).items():
                head = sig.split("->")[0]
                known.setdefault(head, []).append((Path(jar).name, sig))
        for jar in sorted(ARTIFACTS.glob("*.jar")):
            if any(jar.name == s["file"] for s in specs.values()):
                continue
            for path, sig in jar_recipes(jar).items():
                known.setdefault(sig.split("->")[0], []).append((jar.name, sig))
        for row, spec in specs.items():
            jar = ARTIFACTS / spec["file"]
            for path, sig in jar_recipes(jar).items():
                head = sig.split("->")[0]
                for other_jar, other_sig in known.get(head, []):
                    if other_sig != sig:
                        print(f"  row {row}: {sig}  COLLIDES {other_jar}: {other_sig}")


if __name__ == "__main__":
    main()
