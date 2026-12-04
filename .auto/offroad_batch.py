"""Combined Offroad compatibility gate; never contributes isolated-pass credit."""

import json
import tempfile
import time
from pathlib import Path

from receipt_cleanup import configured_lane, runtime_lane
from trial import OVERLAY_ARCHIVES, PLAYER, ROOT, play, stage, stage_overlay

ROWS = (69, 73, 90)
SIDES = ("client", "server")
CHANGED = r"Changed the block at"
DATA = r"has the following block data: "
LATERAL = "offroadstepup:lateral_wheel_mount"
WHEELS = ("offroad:sticky_tire", "bigtires:wooden_wheel")


def craft(send, x, inputs, result, count):
    crafter, chest = f"{x} 202 -4", f"{x + 1} 202 -4"
    send(f"setblock {crafter} minecraft:crafter[orientation=east_up]", CHANGED)
    send(f"setblock {chest} minecraft:chest", CHANGED)
    for slot, item in inputs.items():
        send(f"item replace block {crafter} container.{slot} {item}", r"Replaced a slot at")
    send(f"setblock {x} 202 -5 minecraft:redstone_block", CHANGED)
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        if f'id: "{result}"' in (send(f"data get block {chest} Items", DATA) or ""):
            send(f"data get block {chest} Items[0].id", DATA + rf'"{result}"$')
            send(f"data get block {chest} Items[0].count", DATA + rf"{count}$")
            return chest
        time.sleep(0.5)
    raise RuntimeError(f"Offroad batch: no {result} at {chest}")


def speed(send, pos, rpm):
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        if (send(f"data get block {pos} Speed", DATA) or "").endswith(f": {rpm}.0f"):
            return
        time.sleep(0.5)
    raise RuntimeError(f"Offroad batch: {pos} did not reach {rpm} RPM")


def axle(send, x, wheel):
    mount, shaft = f"{x} 202 0", f"{x + 1} 202 0"
    send(f"execute if block {mount} {LATERAL}[facing=north]", r"Test passed$")
    send(f"data get block {mount} CurrentStack.id", DATA + rf'"{wheel}"$')
    speed(send, shaft, -16)


def placement(send):
    compact = craft(
        send,
        -8,
        {0: "with offroad:wheel_mount", 1: "with simulated:spring"},
        "offroadstepup:compact_wheel_mount",
        2,
    )
    # Verify the lateral recipe using actual compact output before setting matching blocks.
    craft(send, -5, {0: "with create:shaft", 1: f"from block {compact} container.0"}, LATERAL, 1)
    sticky = craft(
        send,
        -2,
        {
            i: "with offroad:tire" if i == 4 else "with minecraft:honey_bottle"
            for i in (1, 3, 4, 5, 7)
        },
        WHEELS[0],
        1,
    )
    wooden = craft(
        send,
        2,
        {
            i: "with "
            + (
                "create:shaft"
                if i == 4
                else "create:iron_sheet"
                if i in (3, 5)
                else "minecraft:stripped_spruce_log"
            )
            for i in range(9)
        },
        WHEELS[1],
        2,
    )
    for x, chest, wheel in zip((-3, 2), (sticky, wooden), WHEELS, strict=True):
        mount, shaft = f"{x} 202 0", f"{x + 1} 202 0"
        send(f"setblock {mount} {LATERAL}[facing=north]", CHANGED)
        send(
            f"data modify block {mount} CurrentStack set from block {chest} Items[0]",
            r"Modified block data",
        )
        send(f"setblock {shaft} create:shaft[axis=x]", CHANGED)
        speed(send, shaft, 0)
        send(f"setblock {x} 202 1 create:creative_motor[facing=north]", CHANGED)
        axle(send, x, wheel)


def reload(send):
    for x, wheel in zip((-3, 2), WHEELS, strict=True):
        axle(send, x, wheel)
        shaft = f"{x + 1} 202 0"
        send(f"setblock {shaft} minecraft:air", CHANGED)
        send(f"setblock {shaft} create:shaft[axis=x]", CHANGED)
        axle(send, x, wheel)


def main():
    specs = {
        spec["row"]: spec
        for line in Path("research/candidate-trials/queue.jsonl").read_text().splitlines()
        if (spec := json.loads(line))["row"] in ROWS
    }
    out = Path(tempfile.mkdtemp(prefix="batch-offroad-", dir=ROOT / "run/candidate-intake"))
    print(f"Batch evidence: {out}", flush=True)
    client, server = stage(out)
    pins = []
    for row in ROWS:
        spec = specs[row]
        stage_overlay(spec, OVERLAY_ARCHIVES[row], SIDES, client, server)
        pins.append(dict(spec, staged_sides=SIDES))
    (out / "batch-pins.json").write_text(json.dumps(pins, indent=2) + "\n")
    aim = (f"tp {PLAYER} 0.5 202 6.5 facing 0.5 202.7 0", rf"Teleported {PLAYER}")
    play(
        out,
        client,
        server,
        [("fill -9 201 -6 8 201 8 minecraft:stone", r"Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)
    print("Offroad batch passed: rows 69, 73, 90", flush=True)


if __name__ == "__main__":
    with runtime_lane(ROOT / "run/candidate-intake", configured_lane()):
        main()
