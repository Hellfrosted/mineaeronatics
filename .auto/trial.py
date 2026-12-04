"""Stage the frozen control and run checked, single-candidate loopback worlds."""

import argparse
import hashlib
import io
import json
import math
import os
import re
import secrets
import shutil
import socket
import struct
import subprocess as sp
import tempfile
import time
import zlib
from contextlib import ExitStack
from importlib.metadata import version
from pathlib import Path
from zipfile import ZipFile

from minecraft_launcher_lib.command import get_minecraft_command
from minecraft_launcher_lib.types import MinecraftOptions
from PIL import ImageGrab
from receipt_cleanup import (
    configured_lane,
    journal_receipt,
    lease_fds,
    remove_runtime,
    runtime_lane,
)

ROOT = Path(os.environ["MINEA_ARTIFACT_ROOT"])
ARTIFACTS = ROOT / "run/mod-upgrade-followup.lDr2lj/canonical-0.1.2"
FROZEN_SHA256 = {
    "pair/client.mrpack": "3ef238b9310c1e01e512b58d695b95a9952cdb53c191a80e25e0202fb410aae8",
    "pair/server.mrpack": "5cb7de9c30e478fb4d92bc910a539fbe1909ba0cceb0613a997e475dfca248b0",
    "server.zip": "52d7b69e0688b3dcb639d3a1b63b1dfcdce010ab939caae7e497a515ffae12a8",
}
CACHED = ARTIFACTS.parent / "held-fresh-staff-aim/client"
JAVA = "/usr/lib/jvm/java-21-openjdk-amd64/bin/java"
LOADER = "21.1.266"
ENV = dict(os.environ, ALSOFT_DRIVERS="null", SDL_AUDIODRIVER="dummy", LP_NUM_THREADS="2")
ARGS = ["-Xms512M", "-Xmx4096M", "-XX:ActiveProcessorCount=6", "-XX:-UseBASE64Intrinsics"]
PLAYER = "TrialPilot"
OVERLAY_ARCHIVES = {
    20: ROOT / "run/candidate-intake/artifacts/gws_aeronautics_copycats-1.0.1.jar",
    24: ROOT / "run/candidate-intake/artifacts/copyfoxies-2.2.1.jar",
    37: ROOT / "run/candidate-intake/artifacts/createaeronauticscurios-neoforge-1.21.1-2.2.jar",
    48: ROOT / "run/candidate-intake/artifacts/create-aeronautics-lift-patch-1.1.0.jar",
    65: ROOT / "run/candidate-intake/artifacts/simulated_gauges-1.1.0.jar",
    67: ROOT / "run/candidate-intake/artifacts/aeronauticsdiscovery-2.2.0.jar",
    69: ROOT / "run/candidate-intake/artifacts/stickywheels-1.21.1-0.0.3.jar",
    73: ROOT / "run/candidate-intake/artifacts/offroadstepup-0.4.jar",
    74: ROOT / "run/candidate-intake/artifacts/createburnerfuel-1.0.2.jar",
    76: ROOT / "run/candidate-intake/artifacts/sim_copycats-1.3.2.jar",
    78: ROOT / "run/candidate-intake/artifacts/linearbearing-1.3.5.jar",
    79: ROOT
    / "run/candidate-intake/artifacts/create_aeronautics_Structures-1.0.0-neoforge-1.21.1.jar",
    86: ROOT / "run/candidate-intake/artifacts/dyeable-components-1.0.4+mc1.21.1.jar",
    90: ROOT / "run/candidate-intake/artifacts/bigtires-1.0.0-beta3.jar",
    92: ROOT / "run/candidate-intake/artifacts/createwingsplus-1.4.5.jar",
    96: ROOT / "run/candidate-intake/artifacts/docking_connectors_plus-2.1.1.jar",
    108: ROOT / "run/candidate-intake/artifacts/create_more_envelopes-10.0.0-neoforge-1.21.1.jar",
    120: ROOT / "run/candidate-intake/artifacts/createdeco-2.1.3.jar",
    125: ROOT / "run/candidate-intake/artifacts/Design-n-Decor-1.21.1-2.2b.jar",
    131: ROOT / "run/candidate-intake/artifacts/alloyed-3.0.12+1.21.1-neoforge.jar",
    133: ROOT / "run/candidate-intake/artifacts/create_vibrant_vaults-0.3.2.jar",
    135: ROOT / "run/candidate-intake/artifacts/torchmaster-neoforge-1.21.1-21.1.13.jar",
    146: ROOT / "run/candidate-intake/artifacts/sliceanddice-4.3.4-neoforge.jar",
    151: ROOT / "run/candidate-intake/artifacts/create-more-girder-2.3.0-neo.jar",
    165: ROOT / "run/candidate-intake/artifacts/trashcans-1.1.2-neoforge-mc1.21.jar",
    254: ROOT / "run/candidate-intake/artifacts/born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar",
    260: ROOT / "run/candidate-intake/artifacts/Chunky-NeoForge-1.4.23.jar",
    372: ROOT / "run/candidate-intake/artifacts/letmedespawn-neoforge-1.21.1-1.26.11.1.jar",
    514: ROOT / "run/candidate-intake/artifacts/ChunkyBorder-1.2.18.jar",
}
ALMANAC_DEPENDENCY = {
    "file": "almanac-neoforge-1.21.1-1.26.11.1.jar",
    "pin": "hvOxynOa",
    "publisher_pin": "https://modrinth.com/mod/almanac/version/hvOxynOa",
    "hash": {
        "sha512": "f7928461882dfa3ebc1d75021b44d75fd9327e2bbc92863a9638907c0d58acdab2413cd6246a31f2e590dfb8731e5f5b326f5083983d01b894c4df439d27141c"
    },
}
GAUGES_DEPENDENCY = {
    "file": "deployer-1.1.0.jar",
    "pin": "Ft787w8j",
    "publisher_pin": "https://modrinth.com/mod/deployer/version/Ft787w8j",
    "hash": {
        "sha512": "79de95ca85ccb17f622c9caff7a2dfded5dfb1845953010e0e9db662a9cf99545d9ba0aeb67a16ee21454525fdeb5eed88d683bc4271d3b2324870299ef4fd39"
    },
}
LINEAR_BEARING_FIX = {
    "file": "linearbearingsfix-1.0.3.jar",
    "pin": "MQ6XuOMQ",
    "publisher_pin": "https://modrinth.com/mod/linear-bearings-fix/version/MQ6XuOMQ",
    "hash": {
        "sha512": "a468de73f1cd009cd7ad522e7c998d68ad2cdb397359e42e9872a172a1dbcbd0117c712d6ed7ed6fc94b6a9f5788e5cb9234b553f0f018269855844e1c2b00e9"
    },
}
TRASH_CANS_DEPENDENCIES = (
    {
        "file": "supermartijn642configlib-1.1.8-neoforge-mc1.21.jar",
        "pin": "qKL9jM75",
        "publisher_pin": "https://modrinth.com/mod/supermartijn642s-config-lib/version/qKL9jM75",
        "hash": {
            "sha512": "768d8ca178c5e653986f5131b7aeb7fa57ce7d32c16ed399ced01b273565a2b640130c55c7092747efeff40dbb0348876b18b415f59b0d16dd2c7f32f1798ce2"
        },
    },
    {
        "file": "supermartijn642corelib-1.1.26b-neoforge-mc1.21.jar",
        "pin": "Bmsxj5pY",
        "publisher_pin": "https://modrinth.com/mod/supermartijn642s-core-lib/version/Bmsxj5pY",
        "hash": {
            "sha512": "58b1e2becece6a41e49b62312a452bb4b8669ba802f0036c5f724ca75a17fd511a75646bf300fc787095402a30755cbd97f4d7d29e2265bc28420a88cfc65cc4"
        },
    },
)
OVERLAY_DEPENDENCIES = {
    65: (GAUGES_DEPENDENCY,),
    78: (LINEAR_BEARING_FIX,),
    151: (
        {
            "file": "struts-1.3.1.jar",
            "pin": "BOTN7zzN",
            "publisher_pin": "https://modrinth.com/mod/struts/version/BOTN7zzN",
            "hash": {
                "sha512": "f7c9c3b66c926c163a8c747d3b50c45589f1796711bc9de0e3bb3f024cb18a552e9b7df6e667b813d12aba50377a39a1cd80a493925f164deb89c8a9dc709f49"
            },
        },
    ),
    165: TRASH_CANS_DEPENDENCIES,
    372: (ALMANAC_DEPENDENCY,),
}
CHUNKSMITH_FILE = "chunksmith-4.9.0+1.21.1-neoforge.jar"
CHUNKSMITH_SHA512 = "3b035d56b28101db83586126d32a2cc7fe8c5b405b491c8558404868779824e9d3bb1487ed1d8db87177f100e20f879564869a6bbed0ce148630cd83ddc5fcaa"
CHUNKY_CENTER = 16408  # Radius 16: chunk indices 1024 through 1026 inclusive.
VAULT_POSITIONS = (
    ("0 202 0", "orange_vertical_shipping_container"),
    ("2 202 0", "orange_shipping_container"),
)


def digest(path, algorithm="sha512"):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, algorithm).hexdigest()


def verify_archive(name):
    path = ARTIFACTS / name
    if digest(path, "sha256") != FROZEN_SHA256[name]:
        raise ValueError(f"Frozen artifact differs: {path}")
    return ZipFile(path)


def verified_refs(index, dest, cache=None):
    for ref in index["files"]:
        path = dest / ref["path"]
        expected = ref["hashes"]["sha512"]
        if cache is not None:
            other = cache / ref["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(other, path)
        if path.stat().st_size != ref["fileSize"] or digest(path) != expected:
            raise ValueError(f"Reference hash/size mismatch: {path}")


def stage(out):
    journal_receipt(out)
    client, server = out / "client", out / "server"
    client.mkdir()
    for name in ("versions", "assets", "libraries"):
        (client / name).symlink_to((CACHED / name).resolve(strict=True), target_is_directory=True)
    with verify_archive("pair/client.mrpack") as archive:
        index = json.loads(archive.read("modrinth.index.json"))
        verified_refs(index, client, CACHED)
        for entry in archive.infolist():
            if entry.filename.startswith("overrides/") and not entry.is_dir():
                path = client / entry.filename.removeprefix("overrides/")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(archive.read(entry))
    with verify_archive("server.zip") as archive:
        archive.extractall(server)
    with verify_archive("pair/server.mrpack") as archive:
        verified_refs(json.loads(archive.read("modrinth.index.json")), server)
        for name in archive.namelist():
            if name.startswith("overrides/mods/") and name.endswith(".jar"):
                if (server / name.removeprefix("overrides/")).read_bytes() != archive.read(name):
                    raise ValueError(f"Embedded server JAR differs: {name}")
    original = (CACHED / "options.txt").read_text().splitlines()
    excluded = {"skipMultiplayerWarning", "renderDistance", "simulationDistance", "fullscreen"}
    lines = [line for line in original if line.partition(":")[0] not in excluded]
    lines.extend(
        [
            "skipMultiplayerWarning:true",
            "renderDistance:6",
            "simulationDistance:5",
            "fullscreen:false",
        ]
    )
    (client / "options.txt").write_text("\n".join(lines) + "\n")
    iris = client / "config/iris.properties"
    iris.parent.mkdir(exist_ok=True)
    iris_lines = iris.read_text().splitlines() if iris.exists() else []
    iris.write_text(
        "\n".join(
            [line for line in iris_lines if not line.startswith("enableShaders=")]
            + ["enableShaders=false"]
        )
        + "\n"
    )
    # Scratch-only presentation change, not suppression of logs or diagnostics.
    (client / "config/neoforge-client.toml").write_text("showLoadWarnings = false\n")
    return client, server


def stop(proc):
    if proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=15)
        except sp.TimeoutExpired:
            proc.kill()
            proc.wait()


def start(stack, cmd, log, **kwargs):
    proc = sp.Popen(
        cmd,
        stdout=stack.enter_context(log.open("w")),
        stderr=sp.STDOUT,
        pass_fds=lease_fds(),
        **kwargs,
    )
    stack.callback(stop, proc)
    return proc


def wait(log, pattern, proc, offset=0, seconds=170):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        with log.open(errors="replace") as stream:
            stream.seek(offset)
            for line in stream:
                if re.search(pattern, line):
                    print(line.strip(), flush=True)
                    return line.strip()
        if proc.poll() is not None:
            raise RuntimeError(f"{log}: exit {proc.returncode} before {pattern}")
        time.sleep(0.5)
    raise RuntimeError(f"{log}: timed out waiting for {pattern}")


def loopback_port():
    # Keep below the agent's ephemeral range to reduce races with outbound sockets.
    for _ in range(64):
        port = (21000 if configured_lane() == "1" else 26500) + secrets.randbelow(5500)
        with socket.socket() as tcp, socket.socket(type=socket.SOCK_DGRAM) as udp:
            try:
                tcp.bind(("127.0.0.1", port))
                udp.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    raise RuntimeError("Could not find a loopback port free for both TCP and UDP")


def play(
    out, client, server, probes, phase, *, absent_region=None, probe_timeout=40, after_probes=None
):
    port = loopback_port()
    properties = [
        "server-ip=127.0.0.1",
        f"server-port={port}",
        "online-mode=false",
        "view-distance=6",
        "simulation-distance=5",
        "level-seed=20261124",
        "max-tick-time=120000",
        "gamemode=survival",
        "allow-flight=true",
        "white-list=false",
    ]
    (server / "server.properties").write_text("\n".join(properties) + "\n")
    (server / "eula.txt").write_text("eula=true\n")
    server_log, client_log = out / f"{phase}-server.log", out / f"{phase}-client.log"
    with ExitStack() as stack:
        s = start(
            stack,
            [JAVA, *ARGS, f"@libraries/net/neoforged/neoforge/{LOADER}/unix_args.txt", "nogui"],
            server_log,
            cwd=server,
            env=ENV,
            stdin=sp.PIPE,
            text=True,
        )
        stdin = s.stdin
        assert stdin is not None  # Popen was started with stdin=PIPE.

        def send(command, expected=None):
            offset = server_log.stat().st_size
            print(f"> {command}", flush=True)
            stdin.write(command + "\n")
            stdin.flush()
            if expected:
                return wait(server_log, expected, s, offset, probe_timeout)

        c = None
        try:
            wait(server_log, r"Done \(", s, seconds=300)
            options: MinecraftOptions = {
                "username": PLAYER,
                "uuid": "00000000000000000000000000000009",
                "token": "0",
                "executablePath": JAVA,
                "jvmArguments": ARGS,
                "resolutionWidth": "980",
                "resolutionHeight": "640",
            }
            cmd = get_minecraft_command(f"neoforge-{LOADER}", str(client), options)
            c = start(
                stack,
                [*cmd, "--quickPlayMultiplayer", f"127.0.0.1:{port}"],
                client_log,
                cwd=client,
                env=ENV,
            )
            # A loaded agent can still be baking client resources at the default deadline.
            wait(server_log, rf"{PLAYER} joined the game", c, seconds=360)
            wait(server_log, r"UDP authentication complete", c, seconds=80)
            wait(client_log, r"\[ChunkBuilder/\]: Started \d+ worker threads", c, seconds=60)
            if absent_region is not None:
                send("save-all flush", "Saved the game")
                if absent_region.exists():
                    raise RuntimeError(
                        f"Target region existed before pregeneration: {absent_region}"
                    )
                print(f"Target region absent before pregeneration: {absent_region}", flush=True)
            for command, expected in probes:
                send(command, expected)
            if after_probes is not None:
                after_probes(send)
            time.sleep(5)
            if c.poll() is not None:
                raise RuntimeError(f"Client exited after join: {c.returncode}")
            send("list", rf"players online:.*{PLAYER}")
            ImageGrab.grab().save(out / f"{phase}-in-world.png")
            send("save-all flush", "Saved the game")
        except Exception:
            if c is not None:
                ImageGrab.grab().save(out / f"{phase}-failed-screen.png")
            raise
        finally:
            if c is not None:
                stop(c)
            if s.poll() is None:
                send("stop")
                s.wait(timeout=75)
        if s.returncode != 0 or not (server / "world/level.dat").is_file():
            raise RuntimeError(f"Dedicated shutdown/save failed: {s.returncode}")


def vault_probes(reload=False):
    probes = []
    if not reload:
        probes.append(("fill -2 201 -2 4 201 5 minecraft:stone", r"Successfully filled"))
    probes.append((f"tp {PLAYER} 1 202 3 180 18", rf"Teleported {PLAYER}"))
    for pos, name in VAULT_POSITIONS:
        block = f"create_vibrant_vaults:{name}"
        if not reload:
            probes.append((f"setblock {pos} {block}", r"Changed the block at"))
        marker = f"INTAKE_133_{name}"
        probes.extend(
            [
                (f"execute if block {pos} {block} run say {marker}", rf"\[Server\].*{marker}"),
                (f"data get block {pos} id", r'has the following block data:.*"create:item_vault"'),
            ]
        )
    return probes


def copycat_probes(reload=False):
    probes = []
    if not reload:
        probes.append(("fill -3 198 -3 5 198 5 minecraft:stone", r"Successfully filled"))
    probes.append((f"tp {PLAYER} 4 199 4 140 0", rf"Teleported {PLAYER}"))
    if not reload:
        probes.extend(
            [
                ("setblock 0 200 0 minecraft:stone", r"Changed the block at"),
                ("setblock 1 200 0 sim_copycats:sticky_copycat", r"Changed the block at"),
                (
                    "execute if block 1 200 0 sim_copycats:sticky_copycat run say INTAKE_76_STICKY",
                    r"\[Server\].*INTAKE_76_STICKY",
                ),
                ("sable assemble area 0 200 0 1 200 0", r"Assembled a region 2 blocks"),
            ]
        )
    probes.append(("sable info @l", r"Mass: 3\.0(?:\s|$)"))
    return probes


def weightworks_probes(reload=False, *, control=False):
    probes = []
    if not reload:
        probes.append(("fill -3 198 -3 5 198 5 minecraft:stone", r"Successfully filled"))
    probes.append((f"tp {PLAYER} 3 199 3 135 14", rf"Teleported {PLAYER}"))
    if not reload:
        probes.extend(
            [
                ("setblock 0 199 0 copycats:copycat_block", r"Changed the block at"),
                (
                    "execute if block 0 199 0 copycats:copycat_block run say INTAKE_20_COPYCAT",
                    r"\[Server\].*INTAKE_20_COPYCAT",
                ),
                ("sable assemble area 0 199 0 0 199 0", r"Assembled a region 1 blocks"),
            ]
        )
    mass = "1.0" if control else "0.01"
    probes.append(("sable info @l", rf"Mass: {re.escape(mass)}(?:\s|$)"))
    return probes


def copyfoxies_trial(out, client, server):
    block = "copyfoxies:copyfox_dual_half_layer"
    changed = r"Changed the block at"
    aim = (f"tp {PLAYER} 1 202 4 180 15", rf"Teleported {PLAYER}")
    pause = ("sable paused true", r"Set physics paused to be true")
    drops = (
        ("fox_thin", "0.75 205 0.5", "202.5625"),
        ("fox_thick", "0.25 205 0.5", "202.75"),
        ("fox_empty", "2.25 205 0.5", "202.0"),
    )
    selector = "@e[type=minecraft:armor_stand,tag=intake_24]"

    def state(lower, upper):
        return f"{block}[facing=east,lower_layers={lower},upper_layers={upper}]"

    def fixture(x, lower, upper):
        # Materials color the fixture only. The block and its data pack supply collision and mass.
        colors = ",".join(
            f'{part}:{{material:{{Name:"minecraft:{color}_concrete"}},'
            f'consumedItem:{{id:"minecraft:{color}_concrete",count:1}}}}'
            for part, color in (("lower_layers", "cyan"), ("upper_layers", "orange"))
        )
        return (f"setblock {x} 202 0 {state(lower, upper)}{{material_data:{{{colors}}}}}", changed)

    def verify_collision_and_mass(send):
        for tag, position, _ in drops:
            send(
                f'summon minecraft:armor_stand {position} {{Small:1b,Tags:["intake_24","{tag}"]}}',
                r"Summoned new Armor Stand",
            )
        for tag, _, expected_y in drops:
            query = f"data get entity @e[type=minecraft:armor_stand,tag={tag},limit=1] Pos[1]"
            deadline = time.monotonic() + 12
            while time.monotonic() < deadline:
                line = send(query, r"has the following entity data: .*d$")
                if line and line.endswith(f": {expected_y}d"):
                    break
                time.sleep(0.5)
            else:
                raise RuntimeError(f"{tag} did not land at Y={expected_y}")
        # Sable reports a double; allow representation error, not a different mass value.
        line = send("sable info @l", r"Mass: \S+")
        if line is None or abs(float(line.rsplit("Mass: ", 1)[1]) - 0.5) > 1e-6:
            raise RuntimeError(f"Dual half-layer pair should weigh 0.5: {line}")

    play(
        out,
        client,
        server,
        [
            ("fill -3 201 -3 8 201 6 minecraft:stone", r"Successfully filled"),
            aim,
            fixture(0, 1, 4),
            fixture(2, 1, 0),
            fixture(4, 1, 0),
            fixture(5, 4, 0),
            pause,
            ("sable assemble area 4 202 0 5 202 0", r"Assembled a region 2 blocks"),
        ],
        "placement",
        after_probes=verify_collision_and_mass,
    )
    play(
        out,
        client,
        server,
        [
            aim,
            pause,
            (f"execute if block 0 202 0 {state(1, 4)}", r"Test passed"),
            (f"execute if block 2 202 0 {state(1, 0)}", r"Test passed"),
            (f"kill {selector}", r"Killed 3 entities"),
        ],
        "reload",
        after_probes=verify_collision_and_mass,
    )


def aeronautics_curios_trial(out, client, server):
    # Keep the frozen Cyber Goggles JAR, but disable its unconditional wearing
    # predicate in this scratch client so the award can identify the Curio path.
    config = client / "config/create_cyber_goggles-client.toml"
    with config.open("x", encoding="utf-8") as stream:
        stream.write("[goggles.gameMode]\nenableGoggles = false\n")
    goggles = "aeronautics:aviators_goggles"
    equipped = (
        f'data get entity {PLAYER} "neoforge:attachments"."curios:inventory".Curios'
        '[{Identifier:"head"}].StacksHandler.Stacks.Items[0].id',
        rf'has the following entity data: "{goggles}"',
    )
    bare_helmet = (f"execute unless items entity {PLAYER} armor.head *", r"Test passed")
    advancement = "create:stressometer"
    observed = f"execute if entity @a[name={PLAYER},advancements={{{advancement}=true}}]"
    unobserved = f"execute if entity @a[name={PLAYER},advancements={{{advancement}=false}}]"
    test_passed = r"Test passed"
    changed = r"Changed the block at"

    def aim(x):
        return (f"tp {PLAYER} {x}.5 202 3.5 180 2", rf"Teleported {PLAYER}")

    def wait_for_observation(send):
        # The real client's tooltip calls Create's observation hook. Do not grant the advancement.
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            result = send(observed, r"Test (?:passed|failed)")
            if result and "Test passed" in result:
                return
            time.sleep(0.5)
        raise RuntimeError("The rendered client did not observe the stressometer via its goggles")

    def placement(send):
        # Hold the same view with and without the Curio. Fail promptly if an
        # alternate tooltip path awards the advancement before equipping it.
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            result = send(unobserved, r"Test (?:passed|failed)")
            if not result or "Test passed" not in result:
                raise RuntimeError("The stressometer awarded its advancement before Curio equip")
            time.sleep(0.5)
        # Curios' admin command equips the fixture; the client generates the observed result.
        send(f"curios replace head 0 {PLAYER} with {goggles}")
        send(*equipped)
        send(*bare_helmet)
        wait_for_observation(send)

    def gauge_fixture(x):
        gauge = f"{x} 203 0"
        return [
            (f"setblock {gauge} create:stressometer[facing=south,axis_along_first=false]", changed),
            # Assign the normal placement owner before adding the motor: loading block NBT
            # can reset the kinetic connection. Do not put a speed or an award in the NBT.
            (
                f"data modify block {gauge} Owner set from entity {PLAYER} UUID",
                r"Modified block data",
            ),
            (f"setblock {x} 202 0 create:creative_motor[facing=up]", changed),
            (f"data get block {gauge} Speed", r"has the following block data: 16\.0f"),
        ]

    play(
        out,
        client,
        server,
        [
            ("fill -3 201 -3 10 201 6 minecraft:stone", r"Successfully filled"),
            bare_helmet,
            *gauge_fixture(0),
            aim(0),
        ],
        "placement",
        after_probes=placement,
    )
    # A fresh gauge after revoke avoids the client cache and the old gauge's award state.
    play(
        out,
        client,
        server,
        [
            equipped,
            bare_helmet,
            (f"advancement revoke {PLAYER} only {advancement}", r"Revoked"),
            (unobserved, test_passed),
            *gauge_fixture(6),
            aim(6),
        ],
        "reload",
        after_probes=wait_for_observation,
    )


def simulated_gauges_trial(out, client, server):
    changed = r"Changed the block at"
    sign = "1 202 0"
    power = "-2 202 0"
    line = (
        f"data get block {sign} front_text.messages[0]",
        r"has the following block data:.*\b202\.5(?:0)?[\\\"\']",
    )
    panel_type = (
        "data get block 0 202 0 CustomPanels.top_left",
        r'has the following block data: "simulated_gauges:altitude"',
    )
    aim = (f"tp {PLAYER} 1 202 2.5 180 28", rf"Teleported {PLAYER}")
    unpower = (f"setblock {power} minecraft:air", changed)
    blank_sign = (f"setblock {sign} minecraft:oak_sign[rotation=0]", changed)
    # Configure the slot and link, not the output. Falling redstone triggers a real refresh.
    play(
        out,
        client,
        server,
        [
            ("fill -3 201 -3 4 201 6 minecraft:stone", r"Successfully filled"),
            (f"setblock {power} minecraft:redstone_block", changed),
            blank_sign,
            (
                "setblock 0 202 0 create:factory_gauge[face=floor,facing=south]"
                '{CustomPanels:{top_left:"simulated_gauges:altitude"},top_left:{ScrollValue:0}}',
                changed,
            ),
            panel_type,
            (
                "setblock -1 202 0 create:display_link[facing=up,powered=true]"
                '{TargetOffset:[I;2,0,0],TargetLine:0,Source:{Id:"create:gauge_status"},'
                'LinkedGauges:[{pos:[I;0,202,0],slot:"top_left"}]}',
                changed,
            ),
            unpower,
            line,
            aim,
        ],
        "placement",
    )
    play(
        out,
        client,
        server,
        [
            panel_type,
            line,
            (f"setblock {power} minecraft:redstone_block", changed),
            (f"setblock {sign} minecraft:air", changed),
            blank_sign,
            unpower,
            line,
            aim,
        ],
        "reload",
    )


def burner_fuel_trial(out, client, server):
    burner_pos = "0 202 0"
    hopper_pos = "0 202 1"
    power_pos = "-1 202 0"
    burner = "aeronautics:adjustable_burner"
    changed = r"Changed the block at"
    data_pattern = r"has the following block data:"
    fuel_pattern = rf"{data_pattern} (\d+(?:\.\d+)?)d$"

    def fuel_ticks(send):
        result = send(f"data get block {burner_pos} RemainingFuelTicks", fuel_pattern)
        match = re.search(fuel_pattern, result or "")
        assert match is not None
        return float(match[1])

    def assert_powered(send, powered):
        state = "true" if powered else "false"
        marker = f"INTAKE_74_POWERED_{state}"
        send(
            f"execute if block {burner_pos} {burner}[powered={state}] run say {marker}",
            rf"\[Server\].*{marker}",
        )

    def verify_countdown(send):
        assert_powered(send, True)
        send(
            f"data get block {burner_pos} FuelInventory.Items[0].id",
            rf'{data_pattern} "minecraft:bucket"',
        )
        before = fuel_ticks(send)
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            time.sleep(0.5)
            if 0 < fuel_ticks(send) < before:
                return
        raise RuntimeError("Powered burner did not decrement its active fuel")

    paused_fuel = 0.0

    def placement(send):
        # Redstone alone must not power an empty burner.
        assert_powered(send, False)
        if fuel_ticks(send) != 0:
            raise RuntimeError("Empty burner had an active fuel reserve")
        send(f"setblock {power_pos} minecraft:air", changed)
        send(
            f"item replace block {hopper_pos} container.0 with minecraft:lava_bucket",
            r"Replaced a slot at",
        )
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            inventory = send(f"data get block {burner_pos} FuelInventory", data_pattern)
            if inventory and 'id: "minecraft:lava_bucket"' in inventory:
                break
            time.sleep(0.5)
        else:
            raise RuntimeError("Hopper did not feed a lava bucket to the burner")
        if fuel_ticks(send) != 0:
            raise RuntimeError("Unpowered burner consumed fuel")
        send(f"setblock {power_pos} minecraft:redstone_block", changed)
        # First server tick loads the inserted fuel; don't race it with the state query.
        deadline = time.monotonic() + 10
        while fuel_ticks(send) <= 0:
            if time.monotonic() >= deadline:
                raise RuntimeError("Redstone did not start burning the inserted fuel")
            time.sleep(0.5)
        verify_countdown(send)
        send(f"setblock {power_pos} minecraft:air", changed)
        assert_powered(send, False)
        nonlocal paused_fuel
        paused_fuel = fuel_ticks(send)

    def reload(send):
        assert_powered(send, False)
        restored = fuel_ticks(send)
        if restored != paused_fuel or restored <= 0:
            raise RuntimeError(
                f"Remaining fuel changed across restart: {paused_fuel} -> {restored}"
            )
        send(f"setblock {power_pos} minecraft:redstone_block", changed)
        verify_countdown(send)

    aim = (f"tp {PLAYER} 0.5 202 4.5 180 20", rf"Teleported {PLAYER}")
    play(
        out,
        client,
        server,
        [
            ("fill -3 201 -3 4 201 6 minecraft:stone", r"Successfully filled"),
            (f"setblock {burner_pos} {burner}[variant=fire]", changed),
            (f"setblock {hopper_pos} minecraft:hopper[facing=north]", changed),
            (f"setblock {power_pos} minecraft:redstone_block", changed),
            aim,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def sticky_wheels_trial(out, client, server):
    changed = r"Changed the block at"
    data = r"has the following block data: "
    sticky = "offroad:sticky_tire"
    crafter, chest, power = "-4 202 0", "-3 202 0", "-4 202 -1"
    display, saved, fresh = "0 202 0", "3 202 -4", "-4 202 -4"
    aim = (f"tp {PLAYER} 1.5 202 5.5 facing 0.5 202.6 0.9", rf"Teleported {PLAYER}")

    def craft_and_install(send, mount):
        for slot in (1, 3, 4, 5, 7):
            ingredient = "offroad:tire" if slot == 4 else "minecraft:honey_bottle"
            send(
                f"item replace block {crafter} container.{slot} with {ingredient}",
                r"Replaced a slot at",
            )
        send(f"setblock {power} minecraft:redstone_block", changed)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(f"data get block {chest} Items", data)
            if line and f'id: "{sticky}"' in line:
                break
            time.sleep(0.5)
        else:
            raise RuntimeError("Powered crafter did not produce an Offroad Sticky Tire")
        send(f"data get block {chest} Items[0].id", data + rf'"{sticky}"$')
        send(f"data get block {chest} Items[0].count", data + r"1$")
        # Transfer the actual recipe output as the fixture; do not inject tire components.
        send(f"setblock {mount} offroad:wheel_mount[facing=south]", changed)
        send(
            f"data modify block {mount} CurrentStack set from block {chest} Items[0]",
            r"Modified block data",
        )
        check_installed(send, mount)
        # Crafter ejects the honey bottles' empty remainders into the same chest.
        send(f"data remove block {chest} Items[]", r"Modified block data")
        send(f"setblock {power} minecraft:air", changed)

    def check_installed(send, pos):
        send(f"execute if block {pos} offroad:wheel_mount[facing=south]", r"Test passed$")
        send(f"data get block {pos} CurrentStack.id", data + rf'"{sticky}"$')
        send(f"data get block {pos} CurrentStack.count", data + r"1$")

    def recover(send, pos):
        matching_drop = (
            f'@e[type=minecraft:item,distance=..3,nbt={{Item:{{id:"{sticky}",count:1}}}}]'
        )
        command = f"execute positioned {pos}"
        send(f"{command} unless entity {matching_drop}", r"Test passed$")
        send(f"setblock {pos} minecraft:air destroy", changed)
        send(f"{command} if entity {matching_drop}", r"Test passed, count: 1$")

    def placement(send):
        craft_and_install(send, display)
        craft_and_install(send, saved)

    def reload(send):
        check_installed(send, display)
        check_installed(send, saved)
        recover(send, saved)
        # A second live craft after restart, then the normal block-drop path.
        craft_and_install(send, fresh)
        recover(send, fresh)

    play(
        out,
        client,
        server,
        [
            ("fill -7 201 -7 7 201 7 minecraft:stone", r"Successfully filled"),
            aim,
            (f"setblock {crafter} minecraft:crafter[orientation=east_up]", changed),
            (f"setblock {chest} minecraft:chest", changed),
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def big_tires_trial(out, client, server):
    wooden, iron = "bigtires:wooden_wheel", "bigtires:iron_wheel"
    changed = r"Changed the block at"
    data = r"has the following block data: "
    aim = (f"tp {PLAYER} 0.5 202 6.5 facing 0.5 202.7 0", rf"Teleported {PLAYER}")
    steel = "create:iron_sheet"
    log = "minecraft:stripped_oak_log"
    shaft = "create:shaft"
    wood_inputs = (log, log, log, steel, shaft, steel, log, log, log)
    kelp, ingot = "minecraft:dried_kelp", "minecraft:iron_ingot"
    iron_inputs = (kelp, ingot, kelp, ingot, shaft, ingot, kelp, ingot, kelp)

    def craft(send, x, ingredients, result):
        crafter, chest = f"{x} 202 -3", f"{x + 1} 202 -3"
        send(f"setblock {crafter} minecraft:crafter[orientation=east_up]", changed)
        send(f"setblock {chest} minecraft:chest", changed)
        for slot, item in enumerate(ingredients):
            send(
                f"item replace block {crafter} container.{slot} with {item}", r"Replaced a slot at"
            )
        send(f"setblock {x} 202 -4 minecraft:redstone_block", changed)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            reply = send(f"data get block {chest} Items", data) or ""
            if f'id: "{result}"' in reply:
                send(f"data get block {chest} Items[0].count", data + r"2$")
                return chest
            time.sleep(0.5)
        raise RuntimeError(f"Big Tires crafter did not produce {result} at {chest}")

    def check_mount(send, pos, item):
        send(f"execute if block {pos} offroad:wheel_mount[facing=south]", r"Test passed$")
        send(f"data get block {pos} CurrentStack.id", data + rf'"{item}"$')

    def install(send, pos, chest, item):
        send(f"setblock {pos} offroad:wheel_mount[facing=south]", changed)
        send(
            f"data modify block {pos} CurrentStack set from block {chest} Items[0]",
            r"Modified block data",
        )
        check_mount(send, pos, item)

    def placement(send):
        install(send, "-2 202 0", craft(send, -6, wood_inputs, wooden), wooden)
        install(send, "2 202 0", craft(send, 3, iron_inputs, iron), iron)

    def reload(send):
        check_mount(send, "-2 202 0", wooden)
        check_mount(send, "2 202 0", iron)
        send("data get block -5 202 -3 Items[0].id", data + rf'"{wooden}"$')
        send("data get block 4 202 -3 Items[0].id", data + rf'"{iron}"$')
        craft(
            send,
            -2,
            tuple("minecraft:stripped_birch_log" if item == log else item for item in wood_inputs),
            wooden,
        )

    play(
        out,
        client,
        server,
        [("fill -8 201 -6 8 201 8 minecraft:stone", r"Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def glass_envelopes_trial(out, client, server):
    horizontal = "create_more_envelopes:horizontal_envelope"
    vertical = "create_more_envelopes:vertical_glass_envelope"
    changed = r"Changed the block at"
    block_data = r"has the following block data: "
    window_positions = [("-1 202 0", horizontal), ("1 202 0", vertical)]
    aim = (f"tp {PLAYER} 0.5 202 4.6 facing 0.5 202.6 0", rf"Teleported {PLAYER}")

    def check_output(send, chest, recipe_result, count):
        send(f"data get block {chest} Items[0].id", block_data + rf'"{recipe_result}"$')
        send(f"data get block {chest} Items[0].count", block_data + rf"{count}$")

    def craft(send, x, ingredients, recipe_result, count):
        crafter, chest = f"{x} 202 -4", f"{x + 1} 202 -4"
        send(f"setblock {crafter} minecraft:crafter[orientation=east_up]", changed)
        send(f"setblock {chest} minecraft:chest", changed)
        for slot, source in ingredients:
            send(f"item replace block {crafter} container.{slot} {source}", r"Replaced a slot at")
        send(f"setblock {x} 202 -5 minecraft:redstone_block", changed)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            contents = send(f"data get block {chest} Items", block_data)
            if contents and f'id: "{recipe_result}"' in contents:
                check_output(send, chest, recipe_result, count)
                return chest
            time.sleep(0.5)
        raise RuntimeError(f"Glass Envelopes crafter did not produce {recipe_result} at {chest}")

    def check_windows(send):
        for pos, block in window_positions:
            for match in (block, "#aeronautics:envelope", "#aeronautics:airtight"):
                send(f"execute if block {pos} {match}", r"Test passed$")

    def placement(send):
        source = craft(
            send,
            -8,
            [(0, "with minecraft:glass"), (1, "with aeronautics:white_envelope")],
            horizontal,
            2,
        )
        # Copy a stack from the live recipe output to seed the conversion fixture.
        craft(send, -5, [(0, f"from block {source} container.0")], vertical, 1)
        for pos, block in window_positions:
            send(f"setblock {pos} {block}", changed)
        check_windows(send)

    def reload(send):
        check_windows(send)
        check_output(send, "-7 202 -4", horizontal, 2)
        check_output(send, "-4 202 -4", vertical, 1)
        source = craft(
            send,
            3,
            [(0, "with minecraft:glass"), (3, "with aeronautics:white_envelope")],
            vertical,
            2,
        )
        craft(send, 6, [(0, f"from block {source} container.0")], horizontal, 1)

    play(
        out,
        client,
        server,
        [
            ("fill -9 201 -6 9 201 7 minecraft:stone", r"Successfully filled"),
            ("setblock -1 202 -2 minecraft:magenta_wool", changed),
            ("setblock 1 202 -2 minecraft:lime_wool", changed),
            aim,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def narrow_roads_trial(out, client, server):
    compact = "offroadstepup:compact_wheel_mount"
    lateral = "offroadstepup:lateral_wheel_mount"
    tire = "offroadstepup:tiny_tire"
    changed = r"Changed the block at"
    block_data = r"has the following block data: "
    aim = (f"tp {PLAYER} 1.5 202 5.5 180 18", rf"Teleported {PLAYER}")
    lateral_shaft = ("setblock 1 202 0 create:shaft[axis=x]", changed)

    def craft(send, x, ingredients, result, count):
        crafter, chest = f"{x} 202 -3", f"{x + 1} 202 -3"
        send(f"setblock {crafter} minecraft:crafter[orientation=east_up]", changed)
        send(f"setblock {chest} minecraft:chest", changed)
        for slot, source in enumerate(ingredients):
            send(f"item replace block {crafter} container.{slot} {source}", r"Replaced a slot at")
        send(f"setblock {x} 202 -4 minecraft:redstone_block", changed)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(f"data get block {chest} Items", block_data)
            if line and f'id: "{result}"' in line:
                send(f"data get block {chest} Items[0].count", block_data + rf"{count}$")
                return
            time.sleep(0.5)
        raise RuntimeError(f"Narrow Roads crafter did not produce {result} at {chest}")

    def check_speed(send, pos, rpm):
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            line = send(f"data get block {pos} Speed", block_data)
            if line and re.search(block_data + rf"{rpm}\.0f$", line):
                return
            time.sleep(0.5)
        raise RuntimeError(f"Narrow Roads kinetic block at {pos} did not reach {rpm} RPM")

    def powered(send):
        # Create's north-facing motor generates negative rotation.
        check_speed(send, "0 202 0", -16)
        check_speed(send, "3 202 0", -16)
        check_speed(send, "1 202 0", -16)
        check_speed(send, "4 202 0", 0)

    def placement(send):
        craft(send, -6, ("with offroad:wheel_mount", "with simulated:spring"), compact, 2)
        craft(send, -3, ("with create:shaft", "from block -5 202 -3 container.0"), lateral, 1)
        craft(
            send,
            2,
            ("with create:shaft", "with create:shaft", "with minecraft:dried_kelp"),
            tire,
            2,
        )
        send(f"setblock 0 202 0 {lateral}[facing=north]", changed)
        send(f"setblock 3 202 0 {compact}[facing=north]", changed)
        send(*lateral_shaft)
        send("setblock 4 202 0 create:shaft[axis=x]", changed)
        check_speed(send, "1 202 0", 0)
        check_speed(send, "4 202 0", 0)
        for x in (0, 3):
            send(f"setblock {x} 202 1 create:creative_motor[facing=north]", changed)
        powered(send)

    inventory = [
        (f"data get block {x} 202 -3 Items[0].id", rf'{block_data}"{item}"')
        for x, item in ((-5, compact), (-2, lateral), (3, tire))
    ]
    tire_in_hand = (
        f"item replace entity {PLAYER} weapon.mainhand from block 3 202 -3 container.0",
        r"Replaced.*Tiny Tire",
    )

    def reload(send):
        powered(send)
        send("setblock 1 202 0 minecraft:air", changed)
        send(*lateral_shaft)
        check_speed(send, "1 202 0", -16)

    play(
        out,
        client,
        server,
        [
            ("fill -7 201 -5 6 201 7 minecraft:stone", r"Successfully filled"),
            aim,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim, *inventory, tire_in_hand], "reload", after_probes=reload)


def linear_bearing_trial(out, client, server):
    converter = "linearbearing:redstone_converter"
    lamp = "linearbearing:andesite_lamp"
    changed = r"Changed the block at"
    motor = ("setblock -1 202 0 create:creative_motor[facing=east]", changed)
    aim = (f"tp {PLAYER} 0.5 202 4.5 180 18", rf"Teleported {PLAYER}")
    converter_item = (
        "data get block -2 202 -3 Items[0].id",
        rf'has the following block data: "{converter}"',
    )
    recipe = {
        1: "create:iron_sheet",
        3: "minecraft:cobblestone",
        4: "minecraft:redstone",
        5: "minecraft:cobblestone",
        6: "create:andesite_casing",
        7: "create:shaft",
        8: "create:andesite_casing",
    }

    def check_power(send, power):
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(
                f"execute if block 1 202 0 {lamp}[mode=normal,power={power}]",
                r"Test (?:passed|failed)",
            )
            if line and "Test passed" in line:
                print(f"Andesite lamp measured power {power}", flush=True)
                return
            time.sleep(0.5)
        raise RuntimeError(f"Andesite lamp did not reach power {power}")

    def verify_powered(send):
        check_power(send, 2)
        send("data get block 0 202 0 Speed", r"has the following block data: 16\.0f$")

    def placement(send):
        check_power(send, 0)
        send(*motor)
        verify_powered(send)

    def reload(send):
        verify_powered(send)
        send("setblock -1 202 0 minecraft:air", changed)
        check_power(send, 0)
        send(*motor)
        verify_powered(send)

    play(
        out,
        client,
        server,
        [
            ("fill -4 201 -4 5 201 6 minecraft:stone", r"Successfully filled"),
            aim,
            ("setblock -3 202 -3 minecraft:crafter[orientation=east_up]", changed),
            ("setblock -2 202 -3 minecraft:chest", changed),
            *(
                (
                    f"item replace block -3 202 -3 container.{slot} with {item}",
                    r"Replaced a slot at",
                )
                for slot, item in recipe.items()
            ),
            ("setblock -3 202 -4 minecraft:redstone_block", changed),
            # The subsequent fixture commands give the crafter time to dispense its result.
            (f"setblock 0 202 0 {converter}[facing=east]", changed),
            (f"setblock 1 202 0 {lamp}[mode=normal]", changed),
            converter_item,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim, converter_item], "reload", after_probes=reload)
    for phase in ("placement", "reload"):
        log = (out / f"{phase}-server.log").read_text()
        if (
            "Patched Linear Bearing for dedicated server: removed 2 client listeners and 1 client initializer"
            not in log
        ):
            raise RuntimeError(
                f"Linear Bearings Fix did not log the expected dedicated patch in {phase}"
            )


def dyeable_components_trial(out, client, server):
    red_tire = "aeronautics_dyeable_components:red_tire"
    red_levitite = "aeronautics_dyeable_components:red_levitite"
    changed = r"Changed the block at"
    block_data = r"has the following block data: "
    aim = (f"tp {PLAYER} 2 202 5 180 16", rf"Teleported {PLAYER}")

    def wait_for_tire(send, x, item):
        # A redstone acknowledgement can arrive before the scheduled craft.
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(f"data get block {x} 202 0 Items", block_data)
            if line and f'id: "{item}"' in line:
                send(f"data get block {x} 202 0 Items[0].id", block_data + rf'"{item}"$')
                return
            time.sleep(0.4)
        raise RuntimeError(f"Dyeable Components crafter did not produce {item} at {x} 202 0")

    def placement(send):
        # Two powered crafters run the real Offroad and recoloring recipes.
        probes = []
        for x in (0, 2):
            probes.extend(
                [
                    (
                        f"setblock {x} 202 0 minecraft:crafter[orientation=east_up]",
                        r"Changed the block at",
                    ),
                    (f"setblock {x + 1} 202 0 minecraft:chest", r"Changed the block at"),
                ]
            )
        for slot in (1, 3, 4, 5, 7):
            ingredient = "create:shaft" if slot == 4 else "minecraft:dried_kelp"
            probes.append(
                (
                    f"item replace block 0 202 0 container.{slot} with {ingredient}",
                    r"Replaced a slot at",
                )
            )
        for command, expected in probes:
            send(command, expected)
        send("setblock 0 202 -1 minecraft:redstone_block", changed)
        send("item replace block 2 202 0 container.1 with minecraft:red_dye", r"Replaced a slot at")
        wait_for_tire(send, 1, "offroad:tire")
        send(
            "item replace block 2 202 0 container.0 from block 1 202 0 container.0",
            r"Replaced a slot at",
        )
        send("setblock 2 202 -1 minecraft:redstone_block", changed)
        send(f"setblock 3 202 -1 {red_levitite}", changed)
        wait_for_tire(send, 3, red_tire)
        verify(send)

    def verify(send):
        send("data get block 3 202 0 Items[0].id", block_data + rf'"{red_tire}"$')
        send(
            f"item replace entity {PLAYER} weapon.mainhand from block 3 202 0 container.0",
            r"Replaced.*Red Tire",
        )
        send(
            f"execute if block 3 202 -1 {red_levitite} run say INTAKE_86_LEVITITE",
            r"\[Server\].*INTAKE_86_LEVITITE",
        )

    play(
        out,
        client,
        server,
        [("fill -2 201 -3 5 201 7 minecraft:stone", r"Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=verify)


def docking_connectors_trial(out, client, server):
    changed = r"Changed the block at"
    connector = "docking_connectors_plus:docking_kinetic_connector"
    aim = (f"tp {PLAYER} 1.9 202 4.5 180 20", rf"Teleported {PLAYER}")
    block_data = r"has the following block data: "
    input_speed = ("data get block 0 202 0 Speed", block_data + r"16\.0f$")
    output_pos = "4 202 0"
    shaft = (f"setblock {output_pos} create:shaft[axis=x]", changed)

    def check_output_speed(send, rpm):
        target = block_data + rf"{rpm}\.0f$"
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            line = send(f"data get block {output_pos} Speed", block_data)
            if line and re.search(target, line):
                return
            time.sleep(0.5)
        raise RuntimeError(f"Docking output shaft did not reach {rpm} RPM")

    def placement(send):
        check_output_speed(send, 0)
        send("setblock 0 202 -1 minecraft:redstone_block", changed)
        send("setblock 3 202 -1 minecraft:redstone_block", changed)
        check_output_speed(send, 16)
        send("data get block 0 202 0 OtherConnector", block_data + r"\[I;\s*3,\s*202,\s*0\]")
        send("data get block 3 202 0 OtherConnector", block_data + r"\[I;\s*0,\s*202,\s*0\]")

    def reload(send):
        # A newly placed output shaft cannot be spinning from saved kinetic NBT.
        check_output_speed(send, 16)
        send(f"setblock {output_pos} minecraft:air", changed)
        send(*shaft)
        check_output_speed(send, 16)

    play(
        out,
        client,
        server,
        [
            ("fill -3 201 -3 6 201 6 minecraft:stone", r"Successfully filled"),
            (f"setblock 0 202 0 {connector}[facing=east]", changed),
            (f"setblock 3 202 0 {connector}[facing=west]", changed),
            shaft,
            ("setblock -1 202 0 create:creative_motor[facing=east]", changed),
            aim,
            input_speed,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim, input_speed], "reload", after_probes=reload)


def born_in_chaos_probes(reload=False):
    crab_type = "born_in_chaos_v1:thornshell_crab"
    crab = f"@e[type={crab_type},tag=intake254_crab,limit=1]"
    pig = "@e[type=minecraft:pig,tag=intake254_attacker,limit=1]"
    probes = []
    if not reload:
        probes.extend(
            [
                ("difficulty normal", r"(?i)difficulty.*\bnormal\b"),
                ("fill -3 201 -3 4 201 6 minecraft:stone", r"Successfully filled"),
                ("setblock 2 202 0 minecraft:chest", r"Changed the block at"),
            ]
        )
    probes.append((f"tp {PLAYER} 0.5 202 3.5 180 18", rf"Teleported {PLAYER}"))
    if not reload:
        # Disable locomotion so the probe isolates the crab's hurt callback, not melee AI.
        probes.extend(
            [
                (
                    f'summon {crab_type} 0.5 202 0.5 {{NoAI:1b,PersistenceRequired:1b,Tags:["intake254_crab"]}}',
                    r"Summoned new Thornshell Crab",
                ),
                (
                    'summon minecraft:pig 1.7 202 0.7 {NoAI:1b,PersistenceRequired:1b,Tags:["intake254_attacker"]}',
                    r"Summoned new Pig",
                ),
                (f"loot replace block 2 202 0 container.0 kill {crab}", r"Dropped [1-3] "),
            ]
        )
    before, after = (9, 8) if reload else (10, 9)
    probes.extend(
        [
            (
                "data get block 2 202 0 Items[{Slot:0b}].id",
                r'has the following block data: "born_in_chaos_v1:spiny_shell"',
            ),
            (
                f"data get entity {pig} Health",
                rf"has the following entity data: {before}\.0f(?:\s|$)",
            ),
            (
                f"damage {crab} 1 minecraft:generic by {pig}",
                r"Applied 1(?:\.0)? damage to Thornshell Crab",
            ),
            (
                f"data get entity {pig} Health",
                rf"has the following entity data: {after}\.0f(?:\s|$)",
            ),
        ]
    )
    return probes


def let_me_despawn_trial(out, client, server, *, control=False):
    near = (f"tp {PLAYER} 3.5 175 6.5 180 12", rf"Teleported {PLAYER}")
    far = (f"tp {PLAYER} 3.5 317 6.5", rf"Teleported {PLAYER}")
    success = r"Test passed(?:, count: 1)?$"

    def zombie(tag):
        return f"@e[type=minecraft:zombie,tag=intake372_{tag}]"

    def poll(send, condition):
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            line = send(condition, r"Test (?:passed|failed)")
            if line and re.search(success, line):
                return
            time.sleep(0.5)
        raise RuntimeError(f"Despawn fixture condition failed: {condition}")

    def check_held(send, tag, item):
        send(f"execute if entity {zombie(tag)}", r"Test passed, count: 1$")
        send(
            f"data get entity {zombie(tag)[:-1]},limit=1] HandItems[0].id",
            rf'has the following entity data: "minecraft:{item}"$',
        )

    def pickup(send, tag, x, item, *, named=False):
        name = ",CustomName:'\"Intake keeper\"'" if named else ""
        send(
            f'summon minecraft:zombie {x} 175 0.5 {{CanPickUpLoot:1b,Tags:["intake372_{tag}"]{name}}}',
            r"Summoned new (?:Zombie|Intake keeper)",
        )
        mob = zombie(tag)
        send(
            f'execute at {mob} run summon minecraft:item ~ ~ ~ {{PickupDelay:0s,Tags:["intake372_input"],'
            f'Item:{{id:"minecraft:{item}",count:1}}}}',
            r"Summoned new",
        )
        poll(send, f"execute if items entity {mob} weapon.mainhand minecraft:{item}")
        check_held(send, tag, item)
        send("execute unless entity @e[type=minecraft:item,tag=intake372_input]", success)

    def cross_threshold(send, tag, item):
        loot = f'@e[type=minecraft:item,nbt={{Item:{{id:"minecraft:{item}"}}}}]'
        send(f"execute unless entity {loot}", success)
        send(
            'summon minecraft:zombie 9.5 175 0.5 {Tags:["intake372_distance"]}',
            r"Summoned new Zombie",
        )
        send(f"execute if entity {zombie('distance')}", r"Test passed, count: 1$")
        send(*far)
        poll(send, f"execute unless entity {zombie('distance')}")
        if control:
            check_held(send, tag, item)
            send(f"execute unless entity {loot}", success)
        else:
            poll(send, f"execute unless entity {zombie(tag)}")
            send(f"execute if entity {loot}", r"Test passed, count: 1$")
            send(
                f"data get entity {loot[:-1]},limit=1] Item.count",
                r"has the following entity data: 1$",
            )
        check_held(send, "named", "iron_sword")
        send(*near)

    def placement(send):
        pickup(send, "named", 3.5, "iron_sword", named=True)
        pickup(send, "first", 0.5, "diamond_sword")
        cross_threshold(send, "first", "diamond_sword")
        pickup(send, "saved", 6.5, "golden_sword")

    def reload(send):
        # The unnamed zombie must already hold its picked-up sword upon loading.
        check_held(send, "saved", "golden_sword")
        cross_threshold(send, "saved", "golden_sword")

    # Both positions are in the same ticking chunk, but 142 blocks apart vertically.
    # The unequipped zombie independently proves that the distance check ran.
    play(
        out,
        client,
        server,
        [
            ("difficulty normal", r"(?i)difficulty.*\bnormal\b"),
            ("gamerule doMobSpawning false", r"doMobSpawning.*false"),
            ("gamerule mobGriefing true", r"mobGriefing.*true"),
            ("gamerule doDaylightCycle false", r"doDaylightCycle.*false"),
            ("time set midnight", r"Set the time"),
            ("fill -2 174 -2 11 174 8 minecraft:stone", r"Successfully filled"),
            ("fill 2 316 5 5 316 8 minecraft:stone", r"Successfully filled"),
            *(
                (
                    f"fill {x - 1} 174 -1 {x + 1} 178 1 minecraft:glass hollow",
                    r"Successfully filled",
                )
                for x in (0, 3, 6, 9)
            ),
            near,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [near], "reload", after_probes=reload)


def chunky_trial(out, client, server):
    center = CHUNKY_CENTER
    region = server / f"world/region/r.{center >> 9}.{center >> 9}.mca"
    play(
        out,
        client,
        server,
        [
            (
                f"chunky start minecraft:overworld square {center} {center} 16",
                r"Task finished for minecraft:overworld\. Processed: 9 chunks \(100(?:\.00)?%\)",
            ),
        ],
        "placement",
        absent_region=region,
        probe_timeout=120,
    )
    verify_chunky_region(region, out / "placement-chunks.json")
    play(
        out,
        client,
        server,
        [
            ("chunky progress", r"No tasks running\."),
            (f"gamemode spectator {PLAYER}", rf"Set {PLAYER}.*Spectator Mode"),
            (f"tp {PLAYER} {center + 0.5} 280 {center + 0.5} 45 60", rf"Teleported {PLAYER}"),
        ],
        "reload",
    )
    verify_chunky_region(region, out / "reload-chunks.json")


def anvil_chunk_nbt(region, data, x, z):
    entry = 4 * ((x % 32) + 32 * (z % 32))
    offset = int.from_bytes(data[entry : entry + 3], "big") * 4096
    if offset < 8192 or offset + 5 > len(data):
        raise RuntimeError(f"Missing chunk {x},{z} in {region}")
    end = offset + 4 + int.from_bytes(data[offset : offset + 4], "big")
    if data[offset + 4] != 2 or end > len(data):
        raise RuntimeError(f"Expected an inline zlib record for {x},{z} in {region}")
    return zlib.decompress(data[offset + 5 : end])


def verify_chunky_region(region, receipt):
    # Check the nine selected records only; neighboring proto-chunks are expected.
    data = region.read_bytes()
    first = (CHUNKY_CENTER - 16) >> 4
    last = (CHUNKY_CENTER + 16) >> 4
    chunks = []
    for z in range(first, last + 1):
        for x in range(first, last + 1):
            nbt = anvil_chunk_nbt(region, data, x, z)
            tags = (
                b"\x03\x00\x04xPos" + x.to_bytes(4, "big"),
                b"\x03\x00\x04zPos" + z.to_bytes(4, "big"),
                b"\x08\x00\x06Status\x00\x0eminecraft:full",
            )
            if not all(tag in nbt for tag in tags):
                raise RuntimeError(f"Expected minecraft:full at chunk {x},{z} in {region}")
            chunks.append({"x": x, "z": z, "status": "minecraft:full"})
    receipt.write_text(json.dumps(chunks, indent=2) + "\n")
    print(f"Verified {len(chunks)} saved full chunks: {receipt}", flush=True)


def chunky_border_trial(out, client, server):
    world = "minecraft:overworld"
    teleported = rf"Teleported {PLAYER}"
    pos = f"data get entity {PLAYER} Pos"
    inside = rf"{PLAYER} has the following entity data: \[13\.0d, 20[23]\.0d, 0\.0d\]"
    outside = rf"{PLAYER} has the following entity data: \[20\.0d, 202\.0d, 0\.0d\]"
    listed = rf"{world}: square with center 0, 0 and radius 16\."
    bypass = f"chunky border bypass {PLAYER}"
    # Decimal X/Z avoid vanilla's automatic block-center offset for integer arguments.
    target = f"tp {PLAYER} 20.0 202 0.0 -90 0"

    def verify_periodic_wrap(send):
        send(bypass, rf"Temporary border bypass enabled for literal\{{{PLAYER}\}}\.")
        send(target, teleported)
        send(pos, outside)
        send(bypass, rf"Temporary border bypass disabled for literal\{{{PLAYER}\}}\.")
        # No teleport command after disabling bypass: only the border task can move X to -13.
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            result = send(pos, rf"{PLAYER} has the following entity data: \[")
            if result and re.search(r"\[-13\.0d, 20[23]\.0d, 0\.0d\]", result):
                send(f"tp {PLAYER} 12.5 202 0.5 -90 0", teleported)
                return
            time.sleep(0.5)
        raise RuntimeError("ChunkyBorder did not wrap the stationary player to the loaded west pad")

    play(
        out,
        client,
        server,
        [
            ("fill -15 201 -2 22 201 2 minecraft:stone", r"Successfully filled"),
            (target, teleported),
            (pos, outside),
            (f"tp {PLAYER} 0 202 0 -90 0", teleported),
            (
                f"chunky border add {world} square 0 0 16",
                rf"Added square world border to {world} with center 0, 0, and radius 16\.",
            ),
            ("chunky border list", listed),
            (target, teleported),
            (pos, inside),
            ("chunky border wrap x", rf"World border wrap changed to x for {world}\."),
        ],
        "placement",
        after_probes=verify_periodic_wrap,
    )
    play(
        out,
        client,
        server,
        [
            ("chunky border list", listed),
            (target, teleported),
            (pos, inside),
        ],
        "reload",
        after_probes=verify_periodic_wrap,
    )


def lift_patch_trial(out, client, server, *, control=None, ballast=False):
    # Count game ticks, not wall clock: the same server-side fixture runs in both worlds.
    pack = server / "world/datapacks/intake_lift_fixture"
    functions = pack / "data/intake_lift/function"
    functions.mkdir(parents=True)
    (pack / "pack.mcmeta").write_text(
        json.dumps({"pack": {"pack_format": 48, "description": "Lift trial fixture"}})
    )
    (functions / "launch.mcfunction").write_text(
        "execute store result storage intake_lift:clock start int 1 run time query gametime\n"
        "sable paused false\n"
        "schedule function intake_lift:stop 20t replace\n"
    )
    (functions / "stop.mcfunction").write_text(
        "sable paused true\n"
        "execute store result storage intake_lift:clock end int 1 run time query gametime\n"
        "say INTAKE_LIFT_STOP\n"
    )
    pause = ("sable paused true", r"Set physics paused to be true")
    number = r"-?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?"
    vector = rf"({number}) ({number}) ({number})"
    samples = {}

    def measure(send, phase):
        def info(label, pattern):
            line = send("sable info @l", rf"{label}: {pattern}")
            match = re.search(rf"{label}: {pattern}", line or "")
            if match is None:
                raise RuntimeError(f"Invalid Sable {label} reply: {line!r}")
            return tuple(float(x) for x in match.groups())

        (mass,) = info("Mass", rf"({number})")
        start = info("Position", vector)
        if mass <= 0 or info("Linear Velocity", vector) != (0.0, 0.0, 0.0):
            raise RuntimeError(f"Lift fixture did not start at rest: mass={mass}, position={start}")
        send("function intake_lift:launch", r"\[Server\].*INTAKE_LIFT_STOP")
        ticks = []
        for key in ("start", "end"):
            line = send(
                f"data get storage intake_lift:clock {key}", r"has the following contents: \d+"
            )
            ticks.append(int((line or "").rsplit(": ", 1)[-1]))
        end = info("Position", vector)
        velocity = info("Linear Velocity", vector)
        value = dict(
            ticks=ticks[1] - ticks[0],
            mass=mass,
            initial_position=start,
            position=end,
            velocity=velocity,
        )
        samples[phase] = value
        (out / "lift-samples.json").write_text(json.dumps(samples, indent=2) + "\n")
        if value["ticks"] != 20 or not (198 < end[1] < start[1] - 0.5 and -24 < velocity[1] < 0):
            raise RuntimeError(f"Lift fixture did not produce an airborne descent sample: {value}")
        if control is not None:
            baseline = control[phase]
            if mass != baseline["mass"] or any(
                abs(a - b) > 0.1 for a, b in zip(start, baseline["initial_position"])
            ):
                raise RuntimeError(f"Lift fixture differs from control: {value} vs {baseline}")
            # Run 29 observed a faster descent, not the hypothesized slowing.
            if not (
                velocity[1] < baseline["velocity"][1] - 0.1
                and end[1] < baseline["position"][1] - 0.2
            ):
                raise RuntimeError(
                    f"Lift Patch did not reproduce the faster descent from run 29: {value} vs {baseline}"
                )
        pitch = -math.degrees(math.atan2(end[1] - 195.62, 5.0))
        send(f"tp {PLAYER} 0.5 194 5.5 180 {pitch:.2f}", rf"Teleported {PLAYER}")

    create_sail = [("setblock 0 210 0 create:white_sail[facing=up]", r"Changed the block")]
    if ballast:
        create_sail.extend(
            [
                ("setblock 0 209 0 copycats:copycat_block", r"Changed the block"),
                ("sable assemble area 0 209 0 0 210 0", r"Assembled a region 2 blocks"),
            ]
        )
    else:
        create_sail.append(("sable assemble area 0 210 0 0 210 0", r"Assembled a region 1 blocks"))
    play(
        out,
        client,
        server,
        [
            pause,
            ("fill -3 193 -5 3 193 8 minecraft:stone", r"Successfully filled"),
            (f"tp {PLAYER} 0.5 194 5.5 180 -65", rf"Teleported {PLAYER}"),
            *create_sail,
        ],
        "placement",
        after_probes=lambda send: measure(send, "placement"),
    )
    play(
        out,
        client,
        server,
        [
            pause,
            ("sable info @l", rf"Mass: {number}"),
            ("sable remove @l", r"Removed "),
            *create_sail,
        ],
        "reload",
        after_probes=lambda send: measure(send, "reload"),
    )
    return samples


def create_deco_trial(out, client, server):
    coin = "createdeco:gold_coin"
    stack = "createdeco:gold_coinstack"
    changed = r"Changed the block at"
    data = "has the following block data: "
    aim = (f"tp {PLAYER} 0.5 202 5.5 180 24", rf"Teleported {PLAYER}")

    def check_crafted_stack(send):
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send("data get block 6 202 2 Items", data)
            if line and f'id: "{stack}"' in line:
                send("data get block 6 202 2 Items[0].count", data + "1$")
                return
            time.sleep(0.5)
        raise RuntimeError("Create Deco crafter did not yield a gold coin stack")

    def break_stacks(send, z):
        for x, layers in ((-5, 1), (0, 3), (5, 8)):
            pos = f"{x} 202 {z}"
            send(f"execute if block {pos} {stack}[layers={layers}]", r"Test passed$")
            loot = f"@e[x={x + 0.5},y=202.3,z={z + 0.5},type=minecraft:item,distance=..2]"
            send(f"execute unless entity {loot}", r"Test passed$")
            send(f"setblock {pos} minecraft:air destroy", changed)
            send(f"execute if entity {loot}", r"Test passed, count: 1$")
            drop = f"{loot[:-1]},limit=1]"
            send(f"data get entity {drop} Item.id", rf'has the following entity data: "{coin}"$')
            send(
                f"data get entity {drop} Item.count",
                rf"has the following entity data: {4 * layers}$",
            )

    def placement(send):
        for slot in range(4):
            send(f"item replace block 5 202 2 container.{slot} with {coin}", r"Replaced a slot at")
        send("setblock 5 202 3 minecraft:redstone_block", changed)
        check_crafted_stack(send)
        for z in (0, -6):
            for x, layers in ((-5, 1), (0, 3), (5, 8)):
                send(f"setblock {x} 202 {z} {stack}[layers={layers}]", changed)
        break_stacks(send, 0)

    def reload(send):
        check_crafted_stack(send)
        break_stacks(send, -6)

    play(
        out,
        client,
        server,
        [
            ("fill -8 201 -8 8 201 7 minecraft:stone", "Successfully filled"),
            ("setblock 5 202 2 minecraft:crafter[orientation=east_up]", changed),
            ("setblock 6 202 2 minecraft:chest", changed),
            (f"setblock 0 202 2 {stack}[layers=8]", changed),
            aim,
        ],
        "placement",
        after_probes=placement,
    )
    play(
        out,
        client,
        server,
        [
            aim,
            (f"execute if block 0 202 2 {stack}[layers=8]", r"Test passed$"),
        ],
        "reload",
        after_probes=reload,
    )


def verify_overlay_archive(spec, archive):
    expected = spec["hash"]["sha512"]
    if archive.name != spec["file"] or digest(archive) != expected:
        raise ValueError(f"Trial archive name/hash mismatch: {archive}")


def stage_overlay(spec, archive, sides, client, server):
    verify_overlay_archive(spec, archive)
    for side in sides:
        target = (server if side == "server" else client) / "mods" / spec["file"]
        if target.exists():
            raise ValueError(f"Trial archive already in frozen control: {target}")
        shutil.copy2(archive, target)


def alloyed_trial(out, client, server):
    changed = r"Changed the block at"
    replaced = r"Replaced a slot at"
    data = "has the following block data: "
    aim = (f"tp {PLAYER} 0.5 202 6.5 180 0", rf"Teleported {PLAYER}")
    batches = (
        (
            -2,
            ("minecraft:iron_ingot",) * 3 + ("minecraft:coal", "minecraft:fire_charge"),
            "alloyed:steel_ingot",
            3,
        ),
        (
            2,
            ("minecraft:copper_ingot",) + ("create:zinc_nugget",) * 3 + ("create:cinder_flour",),
            "alloyed:bronze_ingot",
            1,
        ),
    )

    def check_unfueled(send, x, ingredients):
        send(f"execute if block {x} 204 0 alloyed:forge[lit=false]", r"Test passed$")
        send(f'data get block {x} 204 0 "forge.progress"', data + "0$")
        send(f"data get block {x + 1} 203 0 Items", data + r"\[\]$")
        for slot, ingredient in enumerate(ingredients):
            send(f"execute if items block {x} 204 0 container.{slot} {ingredient}", r"Test passed")

    def check_output(send, x, output, count):
        chest = f"{x + 1} 203 0"
        deadline = time.monotonic() + 40
        while time.monotonic() < deadline:
            line = send(f"data get block {chest} Items", data)
            if line and f'id: "{output}"' in line:
                amount = send(f"data get block {chest} Items[0].count", data)
                if amount and amount.endswith(data + str(count)):
                    for slot in range(5):
                        send(
                            f"execute unless items block {x} 204 0 container.{slot} *",
                            r"Test passed$",
                        )
                    return
            time.sleep(1)
        raise RuntimeError(f"Alloyed forge did not deliver {count} {output} to {chest}")

    def fuel(send, x):
        send(f"item replace block {x - 1} 204 0 container.0 with minecraft:charcoal", replaced)
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            line = send(f'data get block {x} 204 0 "forge.lit_time"', data)
            if line and re.search(data + r"[1-9]\d*$", line):
                send(f"execute if block {x} 204 0 alloyed:forge[lit=true]", r"Test passed$")
                return
            time.sleep(0.5)
        raise RuntimeError(f"Alloyed forge at x={x} did not accept hopper fuel")

    steel_x, steel_inputs, steel, steel_count = batches[0]
    bronze_x, bronze_inputs, bronze, bronze_count = batches[1]

    def placement(send):
        for x, ingredients, _, _ in batches:
            send(f"setblock {x} 204 0 alloyed:forge[facing=south]", changed)
            send(f"setblock {x - 1} 204 0 minecraft:hopper[facing=east]", changed)
            send(f"setblock {x} 203 0 minecraft:hopper[facing=east]", changed)
            send(f"setblock {x + 1} 203 0 minecraft:chest", changed)
            for slot, ingredient in enumerate(ingredients):
                send(f"item replace block {x} 204 0 container.{slot} with {ingredient}", replaced)
        check_unfueled(send, steel_x, steel_inputs)
        fuel(send, steel_x)
        check_output(send, steel_x, steel, steel_count)
        check_unfueled(send, bronze_x, bronze_inputs)

    def reload(send):
        check_output(send, steel_x, steel, steel_count)
        check_unfueled(send, bronze_x, bronze_inputs)
        fuel(send, bronze_x)
        check_output(send, bronze_x, bronze, bronze_count)

    play(
        out,
        client,
        server,
        [("fill -6 201 -4 6 201 8 minecraft:stone", "Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def torchmaster_trial(out, client, server):
    origin = (0, 203, 0)
    coords = "0 203 0"
    lantern = "torchmaster:feral_flare_lantern"
    light = "torchmaster:invisible_light"
    changed = r"Changed the block at"
    aim = (f"tp {PLAYER} 0.5 202 4.5 180 4", rf"Teleported {PLAYER}")

    def snapshot(send):
        line = send(f"data get block {coords} lights", r"has the following block data: \[I;")
        assert line is not None
        payload = line.split("[I;", 1)[1].removesuffix("]").strip()
        entries = [int(value) for value in payload.split(",")] if payload else []
        # The pinned encoder packs three signed byte offsets (X, Y, Z) into an int.
        children = sorted(
            {
                tuple(
                    base + (((entry >> shift) + 128) % 256 - 128)
                    for base, shift in zip(origin, (16, 8, 0), strict=True)
                )
                for entry in entries
            }
        )
        if len(children) != len(entries):
            raise RuntimeError("Torchmaster stored duplicate child-light positions")
        return children

    def await_lights(send):
        deadline = time.monotonic() + 35
        while time.monotonic() < deadline:
            if len(snapshot(send)) >= 8:
                return
            time.sleep(1)
        raise RuntimeError("Torchmaster lantern did not generate eight tracked lights")

    def check_blocks(send, children, block):
        for child in children:
            position = " ".join(map(str, child))
            line = send(f"execute if block {position} {block}", r"Test (?:passed|failed)$")
            if not line or not line.endswith("Test passed"):
                raise RuntimeError(f"Expected {block} at former/recorded child position {position}")

    def destroy_and_check(send, receipt, children):
        check_blocks(send, children, light)
        send(f"setblock {coords} minecraft:air destroy", changed)
        check_blocks(send, children, "minecraft:air")
        (out / receipt).write_text(json.dumps(children, indent=2) + "\n")

    def placement(send):
        send(f"setblock {coords} {lantern}[facing=down]", changed)
        await_lights(send)
        send("tick freeze", r"The game is frozen")
        destroy_and_check(send, "placement-cleared-lights.json", snapshot(send))
        send(f"setblock {coords} {lantern}[facing=down]", changed)
        send("tick unfreeze", r"The game is running normally")
        await_lights(send)
        # Snapshot and save the same child set; stop flushes it without any further block ticks.
        send("tick freeze", r"The game is frozen")
        saved = snapshot(send)
        check_blocks(send, saved, light)
        (out / "saved-lights.json").write_text(json.dumps(saved, indent=2) + "\n")

    def reload(send):
        send(f"execute if block {coords} {lantern}[facing=down]", r"Test passed$")
        send("tick freeze", r"The game is frozen")
        current = snapshot(send)
        saved = {tuple(pos) for pos in json.loads((out / "saved-lights.json").read_text())}
        if not saved <= set(current):
            raise RuntimeError(
                f"Torchmaster lost saved child-light entries: {saved - set(current)}"
            )
        destroy_and_check(send, "reload-cleared-lights.json", current)
        send("tick unfreeze", r"The game is running normally")

    play(
        out,
        client,
        server,
        [
            ("fill -16 201 -16 16 201 16 minecraft:stone", "Successfully filled"),
            ("setblock 0 202 0 minecraft:stone", changed),
            aim,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def trash_cans_trial(out, client, server):
    trash = "0 202 0"
    hopper = "0 203 0"
    block = "trashcans:item_trash_can"
    cobble = "minecraft:cobblestone"
    iron = "minecraft:iron_ingot"
    changed = r"Changed the block"
    aim = (f"tp {PLAYER} 2.5 202 3.5 146 19", r"Teleported TrialPilot")

    def expect_value(send, pos, path, value):
        send(f"data get block {pos} {path}", rf"has the following block data: {value}$")

    def check_filter(send):
        expect_value(send, trash, "data.itemFilterWhitelist", "1b")
        expect_value(send, trash, "data.itemFilter0.id", f'"{cobble}"')

    def put(send, slot, item, count):
        send(f"item replace block {hopper} container.{slot} with {item} {count}", "Replaced a slot")

    def check_history(send, stacks):
        for index, (count, renamed) in enumerate(stacks):
            path = f"data.deletedItems[{index}]"
            expect_value(send, trash, f"{path}.id", f'"{cobble}"')
            expect_value(send, trash, f"{path}.count", count)
            condition = "if" if renamed else "unless"
            send(
                f'execute {condition} data block {trash} {path}.components."minecraft:custom_name"',
                r"Test passed(?:, count: 1)?$",
            )
        send(f"execute unless data block {trash} data.deletedItems[{len(stacks)}]", r"Test passed$")
        expect_value(send, hopper, "Items[{Slot:2b}].id", f'"{iron}"')
        expect_value(send, hopper, "Items[{Slot:2b}].count", 7)
        for slot in (0, 1, 3, 4):
            send(f"execute unless data block {hopper} Items[{{Slot:{slot}b}}]", r"Test passed$")

    def wait_for_drain(send, slot):
        deadline = time.monotonic() + 100
        while time.monotonic() < deadline:
            line = send(
                f"execute unless data block {hopper} Items[{{Slot:{slot}b}}]",
                r"Test (?:passed|failed)(?:, count: \d+)?$",
            )
            if line and line.endswith("Test passed"):
                return
            time.sleep(2)
        raise RuntimeError(f"Item Trash Can did not drain hopper slot {slot}")

    plain_stacks = ((41, False), (64, False))
    saved_stacks = ((5, True), *plain_stacks)

    def placement(send):
        # Seed only the filter; the NeoForge hopper path must create all recovery entries.
        send(
            f"setblock {trash} {block}{{data:{{itemFilterWhitelist:1b,"
            f'itemFilter0:{{id:"{cobble}",count:1}}}}}}',
            changed,
        )
        check_filter(send)
        send(f"execute unless data block {trash} data.deletedItems[0]", r"Test passed$")
        send(f"setblock {hopper} minecraft:hopper[facing=down]", changed)
        put(send, 2, iron, 7)
        put(send, 0, cobble, 64)
        put(send, 1, cobble, 41)
        wait_for_drain(send, 1)
        check_history(send, plain_stacks)
        # The filter matches item IDs; recovery preserves distinct component variants.
        put(send, 3, f'{cobble}[minecraft:custom_name=\'{{"text":"Keep"}}\']', 5)
        wait_for_drain(send, 3)
        check_history(send, saved_stacks)

    def reload(send):
        send(f"execute if block {trash} {block}", r"Test passed$")
        check_filter(send)
        check_history(send, saved_stacks)
        put(send, 0, cobble, 11)
        wait_for_drain(send, 0)
        check_history(send, ((11, False), *saved_stacks))

    play(
        out,
        client,
        server,
        [("fill -16 201 -16 16 201 16 minecraft:stone", "Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def read_chunk_nbt(raw):
    data = io.BytesIO(raw)

    def number(fmt):
        return struct.unpack(fmt, data.read(struct.calcsize(fmt)))[0]

    def string():
        # The registry keys and piece data in this fixture are ASCII.
        return data.read(number(">H")).decode("utf-8", errors="replace")

    def tag(kind):
        if 1 <= kind <= 6:
            return number(">" + "bhiqfd"[kind - 1])
        if kind == 8:
            return string()
        if kind == 9:
            item, count = number(">B"), number(">i")
            return [tag(item) for _ in range(count)]
        if kind == 10:
            fields = {}
            while (child := number(">B")) != 0:
                name = string()
                fields[name] = tag(child)
            return fields
        if kind in (7, 11, 12):
            return data.read(number(">i") * {7: 1, 11: 4, 12: 8}[kind])
        raise ValueError(f"Unsupported saved chunk NBT tag type {kind}")

    kind = number(">B")
    string()
    root = tag(kind)
    if not isinstance(root, dict):
        raise ValueError("Saved chunk NBT root is not a compound")
    return root


def aeronautics_structures_trial(out, client, server):
    structure = "create_aeronautics_hangar:basic_hangar"
    template = "create_aeronautics_hangar:basic_hangar_1"

    def visit(send):
        line = send(
            f"execute positioned 0 100 0 run locate structure {structure}",
            rf"{structure}.*\[.*\].*blocks away",
        )
        match = re.search(r"\[(-?\d+), (?:~|-?\d+), (-?\d+)\]", line or "")
        if match is None:
            raise RuntimeError(f"Could not parse the located basic hangar: {line}")
        x, z = map(int, match.groups())
        cx, cz = x >> 4, z >> 4
        send(f"gamemode spectator {PLAYER}")
        send(f"execute if entity @a[name={PLAYER},gamemode=spectator]", r"Test passed, count: 1$")
        send(f"tp {PLAYER} {x} 312 {z}", r"Teleported TrialPilot")
        send(f"forceload add {x - 32} {z - 32} {x + 32} {z + 32}", r"Marked .*force loaded")
        deadline = time.monotonic() + 120
        while time.monotonic() < deadline:
            loaded = send(f"execute if loaded {x} 100 {z}", r"Test (?:passed|failed)$")
            if loaded and loaded.endswith("Test passed"):
                break
            time.sleep(2)
        else:
            raise RuntimeError(f"Hangar start chunk did not load at {cx}, {cz}")

        # Ask the live world to flush its naturally generated start, not to place a template.
        send("save-all flush", r"Saved the game")
        region = server / f"world/region/r.{cx >> 5}.{cz >> 5}.mca"
        chunk = read_chunk_nbt(anvil_chunk_nbt(region, region.read_bytes(), cx, cz))
        start = chunk.get("structures", {}).get("starts", {}).get(structure, {})
        if (
            chunk.get("Status") != "minecraft:full"
            or (chunk.get("xPos"), chunk.get("zPos")) != (cx, cz)
            or start.get("id") != structure
            or (start.get("ChunkX"), start.get("ChunkZ")) != (cx, cz)
            or len(start.get("Children", [])) != 1
        ):
            raise RuntimeError(
                f"No full chunk with a single saved hangar piece at {cx}, {cz}: {start}"
            )
        piece = start["Children"][0]
        if piece.get("pool_element", {}).get("location") != template:
            raise RuntimeError(f"Unexpected basic hangar template: {piece}")

        px, py, pz = (piece[k] for k in ("PosX", "PosY", "PosZ"))
        rotation = piece["rotation"]

        def world_pos(dx, dy, dz):
            rx, rz = {
                "NONE": (dx, dz),
                "CLOCKWISE_90": (-dz, dx),
                "CLOCKWISE_180": (-dx, -dz),
                "COUNTERCLOCKWISE_90": (dz, -dx),
            }[rotation]
            return f"{px + rx} {py + dy} {pz + rz}"

        markers = {
            "aeronautics:adjustable_burner": world_pos(16, 4, 7),
            "aeronautics:propeller_bearing": world_pos(16, 2, 7),
            "copycats:copycat_board": world_pos(2, 3, 17),
            "minecraft:barrel": world_pos(2, 1, 17),
        }
        for block, pos in markers.items():
            send(f"execute if block {pos} {block}", r"Test passed$")
        send(
            f"data get block {markers['aeronautics:adjustable_burner']} ScrollValue",
            r"has the following block data: 500(?:\.0[fd])?$",
        )
        send("time set noon", r"Set the time")
        send(
            f"tp {PLAYER} {world_pos(33, 25, -15)} facing {world_pos(9, 6, 13)}",
            r"Teleported TrialPilot",
        )
        send(
            f"forceload remove {x - 32} {z - 32} {x + 32} {z + 32}",
            r"Unmarked .* for force loading$",
        )
        return {
            "structure": structure,
            "template": template,
            "chunk": [cx, cz],
            "origin": [px, py, pz],
            "rotation": rotation,
            "markers": markers,
        }

    placement = None

    def first_visit(send):
        nonlocal placement
        placement = visit(send)
        (out / "placement-structure.json").write_text(json.dumps(placement, indent=2) + "\n")

    def second_visit(send):
        result = visit(send)
        if result != placement:
            raise RuntimeError(f"Hangar after restart differs: {result} != {placement}")
        (out / "reload-structure.json").write_text(json.dumps(result, indent=2) + "\n")

    play(out, client, server, [], "placement", probe_timeout=165, after_probes=first_visit)
    play(out, client, server, [], "reload", probe_timeout=165, after_probes=second_visit)


def discovery_trial(out, client, server):
    template = "aeronauticsdiscovery:balloon_loot"
    named_body = "@e[name=balloon_loot]"
    nearest_body = "@n[name=balloon_loot]"
    number = r"[-+]?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?"
    uid = r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}"

    def inspect(send, *, spawn):
        status = send("discovery flyover status", r"Flyover events: (?:enabled|disabled)") or ""
        flyovers_enabled = "Flyover events: enabled" in status
        if flyovers_enabled:
            send("discovery flyover toggle", r"Flyover events disabled$")
        send("discovery flyover status", r"Flyover events: disabled\b")
        send("sable paused true", r"Set physics paused to be true")
        send(f"gamemode spectator {PLAYER}")
        send(f"execute if entity @a[name={PLAYER},gamemode=spectator]", r"Test passed")
        send(f"tp {PLAYER} 2.5 216 18 facing 2.5 215 2.5", rf"Teleported {PLAYER}")
        if spawn:
            # The prefab includes an impact-triggered pin. A pad directly below the
            # template prevents a long drop when physics resumes on server restart.
            send("fill -2 209 -2 6 209 6 minecraft:stone", r"Successfully filled")
            send(f"sable info {named_body}", r"No sub-levels found$")
            send(
                f'spawnprefab 0 210 0 "{template}"',
                r"Prefab 'balloon_loot' enqueued for assembly at 0, 210, 0$",
            )
        deadline = time.monotonic() + 65
        while True:
            reply = (
                send(f"sable info {named_body}", r"No sub-levels found$|Found \d+ sub-levels:")
                or ""
            )
            if "Found 1 sub-levels:" in reply:
                break
            if "No sub-levels found" not in reply or time.monotonic() >= deadline:
                raise RuntimeError(f"Expected one assembled Discovery balloon, got: {reply}")
            time.sleep(1)

        def match(command, pattern):
            line = send(command, pattern) or ""
            result = re.search(pattern, line)
            if not result:
                raise RuntimeError(f"Unexpected reply to {command}: {line!r}")
            return result.groups()

        (body_id,) = match(
            f"data get sub_level {nearest_body} template_id",
            rf"balloon_loot.*?({uid}).*?auxiliary sub-level data: \"?{template}\"?$",
        )
        send(
            f"data get sub_level {nearest_body} mod_id",
            rf'{body_id}.*auxiliary sub-level data: "?aeronauticsdiscovery"?$',
        )
        (mass,) = match(f"sable info {named_body}", rf"Mass: ({number})$")
        position = list(
            map(
                float,
                match(f"sable info {named_body}", rf"Position: ({number}) ({number}) ({number})$"),
            )
        )
        x, y, z = position
        if not (float(mass) == 19.25 and abs(x - 2.5) < 2 and 212 < y < 218 and abs(z - 2.5) < 2):
            raise RuntimeError(
                f"Discovery balloon outside expected mass/position: {mass}, {position}"
            )
        send("execute if block 2 209 2 minecraft:stone", r"Test passed$")
        send("execute if block 2 211 2 minecraft:air", r"Test passed$")
        send("time set noon", r"Set the time")
        send(f"tp {PLAYER} {x + 9} {y + 5} {z + 13} facing {x} {y} {z}", rf"Teleported {PLAYER}")
        return {
            "uuid": body_id,
            "template": template,
            "mass": float(mass),
            "position": position,
            "flyovers_enabled_at_join": flyovers_enabled,
        }

    samples = {}

    def record(send, phase):
        sample = samples[phase] = inspect(send, spawn=phase == "placement")
        (out / "discovery-balloon.json").write_text(json.dumps(samples, indent=2) + "\n")
        if phase == "reload":
            previous = samples["placement"]
            if sample["uuid"] != previous["uuid"] or sample["mass"] != previous["mass"]:
                raise RuntimeError(
                    f"Discovery balloon changed after restart: {previous} vs {sample}"
                )

    for phase in ("placement", "reload"):
        play(out, client, server, [], phase, after_probes=lambda send: record(send, phase))


def design_decor_trial(out, client, server):
    mills = ((-2, "create:millstone"), (2, "dndecor:veridium_millstone"))
    changed = r"Changed the block at"
    data = r"has the following block data: "
    aim = (f"tp {PLAYER} 0.5 203 5.5 facing 0.5 202.7 0.5", rf"Teleported {PLAYER}")

    def mill(send, x, block, count):
        pos = f"{x} 202 0"
        send(f"execute if block {pos} {block}", r"Test passed$")
        send(f"data get block {pos} Speed", data + r"-?64\.0f$")
        send(
            f"summon minecraft:item {x + 0.5} 204 0.5 "
            '{Item:{id:"minecraft:cobblestone",count:1},PickupDelay:32767s}',
            r"Summoned new",
        )
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            line = send(f"data get block {pos} OutputInventory", data)
            if line and 'id: "minecraft:gravel"' in line:
                count_line = send(f"data get block {pos} OutputInventory.Items[0].count", data)
                if count_line and re.search(data + rf"{count}$", count_line):
                    return
            time.sleep(0.5)
        raise RuntimeError(
            f"{block} at {pos} did not mill dropped cobblestone into gravel #{count}"
        )

    def verify(send, *, reload=False):
        for x, block in mills:
            if reload:
                send(
                    f"data get block {x} 202 0 OutputInventory.Items[0].id",
                    data + r'"minecraft:gravel"$',
                )
                send(f"data get block {x} 202 0 OutputInventory.Items[0].count", data + r"1$")
            else:
                send(f"setblock {x} 202 0 {block}", changed)
                send(
                    f"setblock {x} 201 0 create:creative_motor[facing=up]{{ScrollValue:64}}",
                    changed,
                )
            mill(send, x, block, 2 if reload else 1)

    play(
        out,
        client,
        server,
        [("fill -5 201 -4 5 201 7 minecraft:stone", r"Successfully filled"), aim],
        "placement",
        after_probes=verify,
    )
    play(out, client, server, [aim], "reload", after_probes=lambda send: verify(send, reload=True))


def more_girder_trial(out, client, server):
    beam = "createmoregirder:brass_beam"
    strut = "createmoregirder:brass_beam_strut"
    encased = "createmoregirder:brass_beam_encased_shaft[axis=z]"
    changed = r"Changed the block at"
    data = r"has the following block data: "
    aim = (f"tp {PLAYER} 3.5 202 -3.5 facing 0.5 202.5 0.5", rf"Teleported {PLAYER}")
    shaft = ("setblock 0 202 -1 create:shaft[axis=z]", changed)
    beam_slots = {
        i: "with create:brass_sheet" if i < 3 else "with create:brass_ingot" for i in range(6)
    }

    def output(send, chest, item, count):
        send(f"data get block {chest} Items[0].id", data + rf'"{item}"$')
        send(f"data get block {chest} Items[0].count", data + rf"{count}$")

    def craft(send, x, slots, item, count):
        crafter, chest = f"{x} 202 3", f"{x + 1} 202 3"
        send(f"setblock {crafter} minecraft:crafter[orientation=east_up]", changed)
        send(f"setblock {chest} minecraft:chest", changed)
        for slot, ingredient in slots.items():
            send(
                f"item replace block {crafter} container.{slot} {ingredient}", r"Replaced a slot at"
            )
        send(f"setblock {x} 202 4 minecraft:redstone_block", changed)
        send(f"data get block {chest} Items", data)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(f"data get block {chest} Items", data)
            if line and f'id: "{item}"' in line:
                output(send, chest, item, count)
                return
            time.sleep(0.4)
        raise RuntimeError(f"More Girder crafter at {crafter} did not produce {item}")

    def rpm(send, value):
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send("data get block 0 202 -1 Speed", data)
            if line and re.search(data + rf"{value}\.0f$", line):
                return
            time.sleep(0.4)
        raise RuntimeError(f"More Girder output shaft did not reach {value} RPM")

    def placement(send):
        craft(send, -5, beam_slots, beam, 8)
        slots = {0: "with create:brass_ingot", 8: "with create:brass_ingot"}
        slots.update({i: "from block -4 202 3 container.0" for i in (3, 4, 5)})
        craft(send, -2, slots, strut, 6)
        send(f"setblock 0 202 0 {encased}", changed)
        send(*shaft)
        rpm(send, 0)
        send("setblock 0 202 1 create:creative_motor[facing=north]", changed)
        rpm(send, -16)

    def reload(send):
        output(send, "-4 202 3", beam, 8)
        output(send, "-1 202 3", strut, 6)
        send(f"execute if block 0 202 0 {encased}", r"Test passed$")
        rpm(send, -16)
        send("setblock 0 202 -1 minecraft:air", changed)
        send(*shaft)
        rpm(send, -16)
        craft(send, 4, beam_slots, beam, 8)

    play(
        out,
        client,
        server,
        [("fill -6 201 -5 6 201 5 minecraft:stone", r"Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def create_wings_plus_trial(out, client, server):
    block = "createwingsplus:angled_sail"
    changed = r"Changed the block at"
    data = r"has the following block data: "
    aim = (f"tp {PLAYER} 0.5 202 4.5 facing 0.5 202.5 0.5", rf"Teleported {PLAYER}")
    crafter = "0 202 2"
    chest = "1 202 2"
    sail = "0 202 -2"

    def output(send):
        send(f"data get block {chest} Items[0].id", data + rf'"{block}"$')
        send(f"data get block {chest} Items[0].count", data + r"3$")

    def craft(send, *, fresh=False):
        if fresh:
            send(f"item replace block {chest} container.0 with minecraft:air", r"Replaced a slot")
            send("setblock 0 202 3 minecraft:air", changed)
        else:
            send(f"setblock {crafter} minecraft:crafter[orientation=east_up]", changed)
            send(f"setblock {chest} minecraft:chest", changed)
        # angled_sail1.json: WW / W(blank), three Create white sails in a bent L.
        for slot in (0, 1, 3):
            send(
                f"item replace block {crafter} container.{slot} with create:white_sail",
                r"Replaced a slot at",
            )
        send("setblock 0 202 3 minecraft:redstone_block", changed)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(f"data get block {chest} Items", data)
            if line and f'id: "{block}"' in line:
                output(send)
                return
            time.sleep(0.4)
        raise RuntimeError("Create: Wings+ crafter did not produce three angled sails")

    def placement(send):
        craft(send)
        send(f"setblock {sail} {block}", changed)
        send(f"execute if block {sail} {block}", r"Test passed$")
        send("sable paused true", r"Set physics paused to be true")
        send(f"sable assemble area {sail} {sail}", r"Assembled a region 1 blocks")
        line = send("sable info @l", r"Mass: \S+")
        # The candidate puts angled_sail in create:windmill_sails, which Sable's
        # super_light tag (priority 1001) gives mass 0.25. The candidate's own
        # half_sail.json repeats "selector" keys; Gson keeps only the last one,
        # so its priority-1005 mass 0.125 does not apply to angled_sail here.
        if line is None or abs(float(line.rsplit("Mass: ", 1)[1]) - 0.25) > 1e-6:
            raise RuntimeError(f"The angled sail should have effective Sable mass 0.25: {line}")

    def reload(send):
        output(send)
        line = send("sable info @l", r"Mass: \S+")
        if line is None or abs(float(line.rsplit("Mass: ", 1)[1]) - 0.25) > 1e-6:
            raise RuntimeError(f"The saved angled-sail body did not retain its Sable mass: {line}")
        send("sable remove @l", r"Removed sub-level")
        craft(send, fresh=True)

    play(
        out,
        client,
        server,
        [("fill -3 201 -3 5 201 5 minecraft:stone", r"Successfully filled"), aim],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def overlay_plan(row):
    specs = {}
    for line in Path("research/candidate-trials/queue.jsonl").read_text().splitlines():
        spec = json.loads(line)
        if spec["row"] in {row, 260}:
            if spec["row"] in specs:
                raise ValueError(f"Duplicate queue pin for row {spec['row']}")
            specs[spec["row"]] = spec
    spec = specs[row]
    sides = ("server",) if row in {20, 79, 372} else ("client", "server")
    evidence: dict[str, object] = {**spec, "staged_sides": list(sides)}
    artifacts = [(spec, OVERLAY_ARCHIVES[row])]
    dependencies = OVERLAY_DEPENDENCIES.get(row, ())
    if row == 514:
        dependencies = (specs[260],)
    for dependency in dependencies:
        artifacts.append((dependency, OVERLAY_ARCHIVES[row].with_name(dependency["file"])))
    if len(dependencies) == 1:
        evidence["staged_dependency"] = dict(dependencies[0], staged_sides=list(sides))
    elif dependencies:
        evidence["staged_dependencies"] = [
            dict(dependency, staged_sides=list(sides)) for dependency in dependencies
        ]
    return evidence, artifacts, sides


def slice_and_dice_trial(out, client, server):
    # Fixture recipe: a plain sliceanddice:cutting recipe with a one-item input
    # and a tag tool. It distinguishes "converted Farmer's Delight recipes do
    # not match" from "the slicer cannot match any cutting recipe here".
    pack = server / "world/datapacks/intake_slicer_fixture"
    recipes = pack / "data/intake_fixture/recipe"
    recipes.mkdir(parents=True)
    (pack / "pack.mcmeta").write_text(
        json.dumps({"pack": {"pack_format": 48, "description": "Slicer trial fixture"}})
    )
    (recipes / "kelp_cut.json").write_text(
        json.dumps(
            {
                "type": "sliceanddice:cutting",
                "ingredients": [{"item": "minecraft:kelp"}],
                "results": [{"id": "minecraft:dried_kelp", "count": 2}],
                "tool": {"tag": "c:tools/knife"},
            },
            indent=2,
        )
    )
    slicer = "0 205 0"
    basin = "0 203 0"
    hopper = "-1 203 0"
    knife = "farmersdelight:iron_knife"
    changed = r"Changed the block at"
    data = r"has the following block data:"
    aim = (f"tp {PLAYER} 0.5 203 4.5 180 0", rf"Teleported {PLAYER}")

    def await_items(send, inventory, item, count):
        path = f'{inventory}.Items[{{id:"{item}"}}].count'
        line = None
        deadline = time.monotonic() + 35
        while time.monotonic() < deadline:
            line = send(f"data get block {basin} {path}", rf"{data} .*|Found no elements matching")
            if line and line.endswith(f"{data} {count}"):
                return
            time.sleep(1)
        raise RuntimeError(f"Slicer basin never held {count} {item} in {inventory}; last: {line}")

    def await_running(send, expected, timeout=20):
        line = None
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            line = send(f"data get block {slicer} Running", data + r" [01]b")
            if line and line.endswith(f"{expected}b"):
                return
            time.sleep(1)
        raise RuntimeError(f"Slicer Running never reached {expected}b: {line}")

    def read_knife(send, damage):
        send(f"data get block {slicer} HeldItem.id", rf'{data} "{knife}"$')
        if damage is None:
            return
        send(
            f'data get block {slicer} HeldItem.components."minecraft:damage"',
            rf"{data} {damage}$",
        )

    def feed(send, item):
        send(f"item replace block {hopper} container.0 with {item}", r"Replaced a slot at")

    def speed(send, expected):
        line = None
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            line = send(f"data get block {slicer} Speed", data + r" -?\d+(?:\.\d+)?f$")
            if line:
                value = float(line.rsplit(data, 1)[1].strip().removesuffix("f"))
                if value == expected:
                    return
            time.sleep(0.4)
        raise RuntimeError(f"Slicer did not reach signed speed {expected}: {line}")

    def placement(send):
        feed(send, "minecraft:kelp")
        await_items(send, "InputItems", "minecraft:kelp", 1)
        speed(send, 0)
        send(f"data get block {basin} OutputItems.Items", rf"{data} \[\]$")
        read_knife(send, None)
        # A Creative Motor drives opposite its facing. Scroll 32 so the
        # downward-driven cog turns the slicer at -32 RPM: Slice & Dice's
        # exact source accepts `speed < 0` when ignore_rotation is false,
        # and Create's MEDIUM threshold is 30 RPM.
        send("setblock 1 204 0 create:creative_motor[facing=up]{ScrollValue:32}", changed)
        speed(send, -32)
        await_running(send, "1")
        await_items(send, "OutputItems", "minecraft:dried_kelp", 2)
        await_running(send, "0")
        read_knife(send, 1)

    def reload(send):
        await_items(send, "OutputItems", "minecraft:dried_kelp", 2)
        read_knife(send, 1)
        feed(send, "minecraft:kelp")
        await_items(send, "InputItems", "minecraft:kelp", 1)
        await_running(send, "1")
        await_items(send, "OutputItems", "minecraft:dried_kelp", 4)
        read_knife(send, 2)

    play(
        out,
        client,
        server,
        [
            ("fill -6 202 -6 6 202 6 minecraft:stone", "Successfully filled"),
            (f"setblock {basin} create:basin", changed),
            (f"setblock {hopper} minecraft:hopper[facing=east]", changed),
            (
                f'setblock {slicer} sliceanddice:slicer{{HeldItem:{{id:"{knife}",count:1}}}}',
                changed,
            ),
            ("setblock 1 205 0 create:cogwheel[axis=y]", changed),
            aim,
        ],
        "placement",
        after_probes=placement,
    )
    play(out, client, server, [aim], "reload", after_probes=reload)


def verified_overlay(row, out, client, server, *, lift_control=None):
    evidence, artifacts, sides = overlay_plan(row)
    for spec, archive in artifacts:
        stage_overlay(spec, archive, sides, client, server)
    if row in {260, 514}:
        for instance in (client, server):
            replaced = instance / "mods" / CHUNKSMITH_FILE
            if digest(replaced) != CHUNKSMITH_SHA512:
                raise ValueError(f"Replacement requires the frozen Chunksmith pin: {replaced}")
            replaced.unlink()
        evidence["removed"] = {"file": CHUNKSMITH_FILE, "sha512": CHUNKSMITH_SHA512, "sides": sides}
    (out / "pin.json").write_text(json.dumps(evidence, indent=2) + "\n")
    if row == 48:
        if lift_control is None:
            raise RuntimeError("Lift Patch requires a paired frozen control")
        lift_patch_trial(out, client, server, control=lift_control)
        return
    trials = {
        24: copyfoxies_trial,
        37: aeronautics_curios_trial,
        65: simulated_gauges_trial,
        67: discovery_trial,
        69: sticky_wheels_trial,
        73: narrow_roads_trial,
        74: burner_fuel_trial,
        78: linear_bearing_trial,
        79: aeronautics_structures_trial,
        86: dyeable_components_trial,
        90: big_tires_trial,
        92: create_wings_plus_trial,
        96: docking_connectors_trial,
        108: glass_envelopes_trial,
        120: create_deco_trial,
        125: design_decor_trial,
        131: alloyed_trial,
        135: torchmaster_trial,
        146: slice_and_dice_trial,
        151: more_girder_trial,
        165: trash_cans_trial,
        260: chunky_trial,
        372: let_me_despawn_trial,
        514: chunky_border_trial,
    }
    if trial := trials.get(row):
        trial(out, client, server)
        return
    probes = {
        20: weightworks_probes,
        76: copycat_probes,
        133: vault_probes,
        254: born_in_chaos_probes,
    }[row]
    play(out, client, server, probes(), "placement")
    play(out, client, server, probes(reload=True), "reload")


def launcher_tree_sha256(cache, name):
    root = (cache / name).resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Missing launcher directory: {root}")
    entries = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unexpected nested launcher symlink: {path}")
        if path.is_file():
            entries.append((path.relative_to(root).as_posix(), digest(path, "sha256")))
        elif not path.is_dir():
            raise ValueError(f"Unexpected launcher entry: {path}")
    if not entries:
        raise ValueError(f"Empty launcher directory: {root}")
    return hashlib.sha256(json.dumps(entries, separators=(",", ":")).encode()).hexdigest()


def receipt_inputs():
    harness = Path(__file__).resolve().parent
    return {
        "frozen_sha256": FROZEN_SHA256,
        "harness_sha256": {
            name: digest(harness / name, "sha256")
            for name in ("trial.py", "measure.sh", "receipt_cleanup.py")
        },
        "launcher_tree_sha256": {
            name: launcher_tree_sha256(CACHED, name) for name in ("assets", "libraries", "versions")
        },
        "launcher_options_sha256": digest(CACHED / "options.txt", "sha256"),
        "launcher_packages": {name: version(name) for name in ("minecraft-launcher-lib", "Pillow")},
        "java_release_sha256": digest(Path(JAVA).resolve().parent.parent / "release", "sha256"),
    }


def validate_receipt(out, row):
    if row not in OVERLAY_ARCHIVES or row in {20, 48, 260, 372, 514}:
        raise ValueError(f"Receipt reuse is not supported for row {row}")
    pin = out / "pin.json"
    pin_bytes = pin.read_bytes()
    expected = {
        "schema": 2,
        "row": row,
        "result": "pass",
        "inputs": receipt_inputs(),
        "pin_sha256": hashlib.sha256(pin_bytes).hexdigest(),
        "control_receipt": None,
    }
    if json.loads((out / "completed.json").read_text()) != expected:
        raise ValueError(f"Receipt is stale or incomplete: {out}")
    evidence, artifacts, _ = overlay_plan(row)
    if json.loads(pin_bytes) != evidence:
        raise ValueError(f"Staged pin manifest differs from current plan: {pin}")
    for spec, archive in artifacts:
        verify_overlay_archive(spec, archive)
    for name in FROZEN_SHA256:
        with verify_archive(name) as archive:
            if name == "pair/client.mrpack":
                verified_refs(json.loads(archive.read("modrinth.index.json")), CACHED)


def run_rows(rows, *, full_replay):
    if (
        not isinstance(rows, list)
        or any(type(row) is not int for row in rows)
        or len(set(rows)) != len(rows)
    ):
        raise ValueError(".auto/selection.json must list distinct integer candidate rows")
    if set(rows) & {260, 514}:
        raise ValueError("Keep Chunksmith: Chunky and ChunkyBorder are historical comparisons only")
    if missing := set(rows) - OVERLAY_ARCHIVES.keys():
        raise ValueError(
            f"Missing configured exact-pin gameplay probes for candidate rows: {sorted(missing)}"
        )
    run_root = ROOT / "run/candidate-intake"
    run_root.mkdir(exist_ok=True)
    inputs = receipt_inputs() if rows else None
    controls = {}
    lift_control = None
    if 48 in rows:
        out = Path(tempfile.mkdtemp(prefix="control-48-", dir=run_root))
        print(f"Evidence: {out}", flush=True)
        client, server = stage(out)
        lift_control = lift_patch_trial(out, client, server)
        remove_runtime(out)
        controls[48] = out.name
    if 372 in rows:
        out = Path(tempfile.mkdtemp(prefix="control-372-", dir=run_root))
        print(f"Evidence: {out}", flush=True)
        client, server = stage(out)
        let_me_despawn_trial(out, client, server, control=True)
        remove_runtime(out)
        controls[372] = out.name
    if 20 in rows:
        out = Path(tempfile.mkdtemp(prefix="control-20-", dir=run_root))
        print(f"Evidence: {out}", flush=True)
        client, server = stage(out)
        play(out, client, server, weightworks_probes(control=True), "control")
        remove_runtime(out)
        controls[20] = out.name
    for row in rows or [None]:
        name = f"candidate-{row}" if row is not None else "control"
        out = Path(tempfile.mkdtemp(prefix=f"{name}-", dir=run_root))
        print(f"Evidence: {out}", flush=True)
        client, server = stage(out)
        if row is None:
            play(
                out,
                client,
                server,
                [("say INTAKE_CONTROL", r"\[Server\].*INTAKE_CONTROL")],
                "control",
            )
        else:
            verified_overlay(row, out, client, server, lift_control=lift_control)
        remove_runtime(out)
        if row is not None:
            if receipt_inputs() != inputs:
                raise RuntimeError("Trial inputs changed during the run; refusing a pass receipt")
            receipt = {
                "schema": 2,
                "row": row,
                "result": "pass",
                "inputs": inputs,
                "pin_sha256": digest(out / "pin.json", "sha256"),
                "control_receipt": controls.get(row),
            }
            pending = out / "completed.pending"
            pending.write_text(json.dumps(receipt, indent=2) + "\n")
            pending.replace(out / "completed.json")
    if full_replay:
        print(f"METRIC verified_trial_adds={len(rows)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--row", type=int)
    mode.add_argument("--full-replay", action="store_true")
    mode.add_argument("--validate-receipt", nargs=2, metavar=("ROW", "DIRECTORY"))
    args = parser.parse_args()
    if args.validate_receipt:
        row, directory = args.validate_receipt
        validate_receipt(Path(directory), int(row))
        print(f"Validated isolated receipt for row {row}: {directory}")
        return
    rows = json.loads(Path(".auto/selection.json").read_text()) if args.full_replay else [args.row]
    with runtime_lane(ROOT / "run/candidate-intake", configured_lane()):
        run_rows(rows, full_replay=args.full_replay)


if __name__ == "__main__":
    main()
