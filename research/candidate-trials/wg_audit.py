"""Worldgen audit world generator: stages dedicated-server worlds on the
frozen 0.1.2 pair (control / +verified worldgen mods / +all big structure
candidates), forceloads a fixed 48x48-chunk area at seed 20261124, saves,
and leaves region files for wg_analyze.py. Run with the intake venv:
  venv/bin/python research/candidate-trials/wg_audit.py control|verified|big PORT
Worlds land in run/candidate-intake/control-10{1,2,3}-a1b2c3d4/.
"""
import os, sys, json, time, shutil, subprocess, hashlib
from pathlib import Path

WT = "/home/debian/.t3/worktrees/projects/t3-26045671-4975940332aabea6/mineaeronatics"
os.chdir(WT)
os.environ["MINEA_ARTIFACT_ROOT"] = "/home/debian/.t3/projects/mineaeronatics"
sys.path.insert(0, f"{WT}/.auto")
import trial  # noqa

BASE = Path("/home/debian/.t3/projects/mineaeronatics/run/candidate-intake")
ARTS = Path("/home/debian/.t3/projects/mineaeronatics/run/candidate-intake/artifacts")
QUEUE = {}
for line in open("research/candidate-trials/queue.jsonl"):
    r = json.loads(line)
    QUEUE[r["row"]] = r

VERIFIED_WG = [234, 389, 218, 319, 407, 575, 625, 595]
BIG_EXTRA = [490, 296, 452, 453, 432, 352, 434, 441, 442, 334, 497, 599,
             476, 477, 478, 479, 480, 481, 482, 483, 484, 485, 486, 487, 488,
             501, 502, 638]

def stage_one(client, server, spec, archive):
    target = server / "mods" / spec["file"]
    if target.exists():
        if hashlib.sha512(target.read_bytes()).hexdigest() == spec["hash"]["sha512"]:
            return "skip-present"
        raise RuntimeError(f"conflicting jar {target}")
    trial.stage_overlay(spec, archive, ("server",), client, server)
    return "staged"

def add_row(client, server, row):
    plan, artifacts, sides = trial.overlay_plan(row)
    for spec, jar in artifacts:
        print(" ", row, stage_one(client, server, spec, jar), spec["file"], flush=True)

def add_tmp_row(client, server, row):
    spec = QUEUE[row]
    src = Path(f"/tmp/opencode/j{row}/m.jar")
    dest_dir = Path("/tmp/opencode/wgaudit-deps")
    dest_dir.mkdir(parents=True, exist_ok=True)
    archive = dest_dir / spec["file"]
    if not archive.exists():
        shutil.copy2(src, archive)
    h = hashlib.sha512(archive.read_bytes()).hexdigest()
    if h != spec["hash"]["sha512"]:
        print(" ", row, "HASH MISMATCH skip", spec["file"], flush=True)
        return
    print(" ", row, stage_one(client, server, spec, archive), spec["file"], flush=True)

def add_extra_dep(client, server, fname, pin, pub, archive):
    h = hashlib.sha512(archive.read_bytes()).hexdigest()
    spec = {"file": fname, "pin": pin, "publisher_pin": pub, "hash": {"sha512": h}}
    print("  dep", stage_one(client, server, spec, archive), fname, flush=True)

def chunk_count(world):
    total = 0
    for mca in world.glob("region/*.mca"):
        data = mca.read_bytes()[:4096]
        total += sum(1 for i in range(1024) if data[i*4:i*4+3] != b"\x00\x00\x00")
    return total

def run_world(name, configure, port):
    seq = {"control": 101, "verified": 102, "big": 103}[name]
    out = BASE / f"control-{seq}-a1b2c3d4"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    print(f"=== world {name}: staging", flush=True)
    client, server = trial.stage(out)
    configure(client, server)
    props = [
        "server-ip=127.0.0.1", f"server-port={port}", "online-mode=false",
        "view-distance=4", "simulation-distance=2", "level-seed=20261124",
        "max-tick-time=600000", "gamemode=survival", "allow-flight=true", "white-list=false",
    ]
    (server / "server.properties").write_text("\n".join(props) + "\n")
    (server / "eula.txt").write_text("eula=true\n")
    log = out / "server.log"
    (out / "worldlink").write_text("x")
    with open(log, "w") as lf:
        proc = subprocess.Popen(
            [trial.JAVA, *trial.ARGS, "@libraries/net/neoforged/neoforge/21.1.266/unix_args.txt", "nogui"],
            cwd=server, env=dict(os.environ, **trial.GAME_ENV),
            stdin=subprocess.PIPE, stdout=lf, stderr=subprocess.STDOUT, text=True,
        )
        try:
            deadline = time.time() + 600
            while time.time() < deadline:
                if proc.poll() is not None:
                    raise RuntimeError(f"server exited {proc.returncode} before Done; see {log}")
                if "Done (" in log.read_text(errors="ignore"):
                    break
                time.sleep(5)
            else:
                raise RuntimeError("timeout waiting Done")
            print(f"=== {name}: up, forceloading", flush=True)
            time.sleep(10)
            proc.stdin.write("say wg-handshake\n"); proc.stdin.flush()
            hs_deadline = time.time() + 60
            while time.time() < hs_deadline and "wg-handshake" not in log.read_text(errors="ignore"):
                time.sleep(3)
            marked = False
            for attempt in range(4):
                for bx in (-384, -128, 128):
                    for bz in (-384, -128, 128):
                        proc.stdin.write(f"forceload add {bx} {bz} {bx+255} {bz+255}\n"); proc.stdin.flush()
                        time.sleep(1)
                t0 = time.time()
                while time.time() - t0 < 30:
                    if "Marked chunk" in log.read_text(errors="ignore"):
                        marked = True; break
                    time.sleep(3)
                if marked: break
                print(f"  forceload attempt {attempt} no Marked yet", flush=True)
            print(f"  forceload marked={marked}", flush=True)
            world = server / "world"
            target = 48 * 48
            stable = 0
            start_t = time.time()
            last = -1
            while time.time() - start_t < 1200:
                time.sleep(30)
                proc.stdin.write("save-all flush\n"); proc.stdin.flush()
                time.sleep(3)
                n = chunk_count(world)
                print(f"  chunks {n}/{target} t={int(time.time()-start_t)}s", flush=True)
                if n >= target * 0.97:
                    break
                if n == last:
                    stable += 1
                    if stable >= 4:
                        break
                else:
                    stable = 0
                last = n
            proc.stdin.write("save-all flush\n"); proc.stdin.flush()
            time.sleep(10)
            proc.stdin.write("forceload remove all\n"); proc.stdin.flush()
            time.sleep(5)
            proc.stdin.write("stop\n"); proc.stdin.flush()
            proc.wait(timeout=180)
        finally:
            if proc.poll() is None:
                proc.kill()
    print(f"=== {name}: done rc={proc.returncode}", flush=True)

def conf_control(client, server):
    pass

def conf_verified(client, server):
    for row in VERIFIED_WG:
        add_row(client, server, row)

def conf_big(client, server):
    for row in VERIFIED_WG:
        add_row(client, server, row)
    # extra deps first
    add_extra_dep(client, server, "YungsApi-1.21.1-NeoForge-5.1.9.jar", "2prKITKh",
                  "https://modrinth.com/mod/yungs-api/version/2prKITKh",
                  ARTS / "YungsApi-1.21.1-NeoForge-5.1.9.jar")
    add_extra_dep(client, server, "TerraBlender-neoforge-1.21.1-4.1.0.8.jar", "6e8GCrLb",
                  "https://modrinth.com/mod/terrablender/version/6e8GCrLb",
                  Path("/tmp/opencode/wgaudit-deps/TerraBlender-neoforge-1.21.1-4.1.0.8.jar"))
    add_tmp_row(client, server, 346)
    terr = Path("/tmp/opencode/wgaudit-deps/Terralith_1.21.1_v2.6.2_Neoforge.jar")
    if terr.exists():
        add_extra_dep(client, server, terr.name, "IY93YaEe",
                      "https://modrinth.com/mod/terralith/version/IY93YaEe", terr)
    for row in BIG_EXTRA:
        try:
            add_tmp_row(client, server, row)
        except Exception as e:
            print("  FAILED row", row, e, flush=True)

if __name__ == "__main__":
    which = sys.argv[1]
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 25601
    conf = {"control": conf_control, "verified": conf_verified, "big": conf_big}[which]
    with trial.runtime_lane(BASE, trial.configured_lane()):
        run_world(which, conf, port)
