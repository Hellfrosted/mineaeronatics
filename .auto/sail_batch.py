"""Factorial coexistence check for two Sable physics overlays."""

import json
import math
import tempfile
from pathlib import Path

from receipt_cleanup import configured_lane, remove_runtime, runtime_lane
from trial import OVERLAY_ARCHIVES, ROOT, lift_patch_trial, stage, stage_overlay

CASES = {"frozen": (), "weightworks": (20,), "lift-patch": (48,), "combined": (20, 48)}
SIDES = {20: ("server",), 48: ("client", "server")}


def main():
    specs = {
        spec["row"]: spec
        for line in Path("research/candidate-trials/queue.jsonl").read_text().splitlines()
        if (spec := json.loads(line))["row"] in SIDES
    }
    run_root = ROOT / "run/candidate-intake"
    batch = Path(tempfile.mkdtemp(prefix="batch-sable-sail-", dir=run_root))
    print(f"Sail batch evidence: {batch}", flush=True)
    results = {}
    for name, rows in CASES.items():
        out = batch / name
        out.mkdir()
        client, server = stage(out)
        pins = []
        for row in rows:
            stage_overlay(specs[row], OVERLAY_ARCHIVES[row], SIDES[row], client, server)
            pins.append(dict(specs[row], staged_sides=SIDES[row]))
        (out / "batch-pins.json").write_text(json.dumps(pins, indent=2) + "\n")
        results[name] = lift_patch_trial(out, client, server, ballast=True)
        remove_runtime(out)
    (batch / "samples.json").write_text(json.dumps(results, indent=2) + "\n")
    for phase in ("placement", "reload"):
        for name, rows in CASES.items():
            mass = results[name][phase]["mass"]
            expected = 0.26 if 20 in rows else 1.25
            if not math.isclose(mass, expected, abs_tol=1e-6):
                raise RuntimeError(
                    f"{phase} {name}: expected sail body mass {expected}, got {mass}"
                )
        for plain, patched in (("frozen", "lift-patch"), ("weightworks", "combined")):

            def vertical_speed(name):
                return results[name][phase]["velocity"][1]

            if abs(vertical_speed(plain) - vertical_speed(patched)) < 1e-4:
                raise RuntimeError(f"{phase}: no measurable Lift Patch change in {plain}/{patched}")
    print("Sail batch passed: Weightworks mass and Lift Patch descent changes coexist", flush=True)


if __name__ == "__main__":
    with runtime_lane(ROOT / "run/candidate-intake", configured_lane()):
        main()
