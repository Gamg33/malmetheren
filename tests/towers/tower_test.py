#!/usr/bin/env python3
"""Dedicated-server test for the siege towers datapack, on a real vanilla 1.21.1 server.

Installs the Hall of Beginnings demo pack and the towers pack into a fresh flat world, builds both maps and then
drives the towers through the server console. Players are stood in for by armor stands ("buyers") so purchase,
phase, ownership, refund and repair rules are checked without clients. Then a real test wave walks the range lane
and the towers must kill it while an untagged cow next to them survives. Finally the server restarts and the towers
must still be there.

    python3 tests/towers/tower_test.py <workdir>

Needs java 21 and network access to piston-meta.mojang.com / piston-data.mojang.com (runs in GitHub Actions).
Exit code 0 only if every check passed.
"""
import hashlib
import os
import json
import re
import shutil
import subprocess
import sys
import tarfile
import io
import threading
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
WORK = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else sys.exit("usage: tower_test.py <workdir>")
SERVER = WORK / "server"
Y = 65
RANGE_PADS = [(x, z) for x in (294, 306) for z in (-24, -10, 4, 18)]
DEMO_PAD1 = (-10, -114)

passes, failures = 0, 0


def check(ok, label, extra=""):
    global passes, failures
    if ok:
        passes += 1
        print(f"PASS {label}", flush=True)
    else:
        failures += 1
        print(f"FAIL {label} {extra}", flush=True)


def fetch_server():
    jar = SERVER / "server.jar"
    if jar.exists():
        return
    m = json.load(urllib.request.urlopen("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"))
    v = json.load(urllib.request.urlopen(next(x["url"] for x in m["versions"] if x["id"] == "1.21.1")))
    d = v["downloads"]["server"]
    data = urllib.request.urlopen(d["url"]).read()
    assert hashlib.sha1(data).hexdigest() == d["sha1"], "server jar sha1 mismatch"
    jar.write_bytes(data)


def install():
    SERVER.mkdir(parents=True, exist_ok=True)
    fetch_server()
    world = SERVER / "world"
    if world.exists():
        shutil.rmtree(world)
    dp = world / "datapacks"
    dp.mkdir(parents=True)
    # test exactly what is committed
    # The demo pack lives on the Hall of Beginnings branch until it merges; DEMO_REF overrides (default: HEAD if it
    # has the pack, else FETCH_HEAD, which the workflow fetches from that branch).
    for pack in ("livingworld_demo", "livingworld_towers"):
        ref = "HEAD"
        if pack == "livingworld_demo":
            has = subprocess.run(["git", "-C", str(REPO), "cat-file", "-e", f"HEAD:pack/datapacks/{pack}/pack.mcmeta"]).returncode == 0
            ref = os.environ.get("DEMO_REF") or ("HEAD" if has else "FETCH_HEAD")
        print(f"installing {pack} from {ref}", flush=True)
        arc = subprocess.run(["git", "-C", str(REPO), "archive", ref, f"pack/datapacks/{pack}"], check=True,
                             capture_output=True).stdout
        with tarfile.open(fileobj=io.BytesIO(arc)) as t:
            t.extractall(WORK / "src")
        shutil.copytree(WORK / "src" / "pack" / "datapacks" / pack, dp / pack)
    (SERVER / "eula.txt").write_text("eula=true\n")
    (SERVER / "server.properties").write_text("\n".join([
        "level-name=world", "level-type=minecraft\\:flat",
        'generator-settings={"layers"\\:[{"block"\\:"minecraft\\:bedrock","height"\\:1},{"block"\\:"minecraft\\:stone","height"\\:124},'
        '{"block"\\:"minecraft\\:dirt","height"\\:3},{"block"\\:"minecraft\\:grass_block","height"\\:1}],"biome"\\:"minecraft\\:plains"}',
        "generate-structures=false", "difficulty=normal", "gamemode=survival", "online-mode=false", "spawn-protection=0",
        "view-distance=8", "simulation-distance=8", "enable-command-block=false"]) + "\n")


class Server:
    def __init__(self):
        self.out = []
        self.p = subprocess.Popen(["java", "-Xmx2G", "-jar", "server.jar", "nogui"], cwd=SERVER, stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self):
        for line in self.p.stdout:
            line = line.rstrip()
            self.out.append(line)
            print("[srv] " + line, flush=True)

    def cmd(self, c):
        self.p.stdin.write(c + "\n")
        self.p.stdin.flush()

    def wait(self, pattern, timeout=30, start=0):
        rx = re.compile(pattern)
        end = time.time() + timeout
        while time.time() < end:
            for line in self.out[start:]:
                if rx.search(line):
                    return line
            time.sleep(0.1)
        return None

    def query(self, c, pattern, timeout=5):
        start = len(self.out)
        self.cmd(c)
        return self.wait(pattern, timeout, start)

    def score(self, holder, obj):
        line = self.query(f"scoreboard players get {holder} {obj}", rf"{re.escape(holder)} has (-?\d+)|Can't get value|None is set|Unknown")
        m = line and re.search(r"has (-?\d+)", line)
        return int(m.group(1)) if m else None

    def test(self, c):
        line = self.query(c, r"Test (passed|failed)")
        return bool(line and "passed" in line)

    def stop(self):
        self.cmd("save-all flush")
        time.sleep(2)
        self.cmd("stop")
        self.p.wait(timeout=120)


def report(s):
    s.cmd("function lwtower:test/report")
    time.sleep(0.3)
    return {k: s.score(f"#{k}", o) for k, o in [("towers", "lwt.data"), ("rfoes", "lwt.data"), ("rleak", "lwt.data"),
                                                 ("heads", "lwt.tmp"), ("off", "lwt.tmp"), ("traps", "lwt.tmp")]}


def buyer(s, x, z, marks, y=Y + 1):
    s.cmd(f"function lwtower:test/buyer {{x:{x + 0.5},y:{y},z:{z + 0.5},marks:{marks}}}")
    time.sleep(0.3)


def marks(s):
    s.cmd("execute as @e[tag=lwt.buyer] run scoreboard players operation #bm lwt.tmp = @s lwd.marks")
    time.sleep(0.2)
    return s.score("#bm", "lwt.tmp")


def main():
    install()
    s = Server()
    check(s.wait(r"Done \(", 300) is not None, "server started")
    bad = [l for l in s.out if re.search(r"Failed to load function|Couldn't load|Unknown or incomplete command", l)]
    check(not bad, "both datapacks load without function errors", "\n".join(bad[:20]))
    dl = s.query("datapack list enabled", r"data pack\(s\) enabled", 5) or ""
    check("livingworld_towers" in dl and "livingworld_demo" in dl, "both packs enabled", dl)

    s.cmd("function lwdemo:setup")
    check(s.wait(r"\[lwdemo\] setup: build complete", 120) is not None, "demo map built")
    s.cmd("function lwtower:setup")
    check(s.wait(r"\[lwtower\] range built", 60) is not None, "tower test range built")
    s.cmd("time set day")
    s.cmd("gamerule doDaylightCycle false")
    s.cmd("function lwtower:pads/refresh")
    time.sleep(1)

    # --- A: one of each tower on the free range pads
    # flak first, on the pad nearest the phantoms' spawn point
    for t, (px, pz) in zip([4, 1, 2, 3, 5, 6, 7], RANGE_PADS[:7]):
        buyer(s, px, pz, 0)
        s.cmd(f"function lwtower:test/build {{type:{t}}}")
        time.sleep(0.3)
    s.cmd("execute as @e[type=minecraft:marker,tag=lwt.tower] run data get entity @s Pos")
    time.sleep(0.5)
    r = report(s)
    check(r["towers"] == 7, "7 towers built on free range pads", str(r))
    check(r["heads"] == 7, "each tower has its head display", str(r))

    # --- B: demo pad costs Marks
    buyer(s, *DEMO_PAD1, 10, y=Y)
    s.cmd("function lwtower:test/build {type:1}")
    time.sleep(0.3)
    check(report(s)["towers"] == 7 and marks(s) == 10, "demo pad: building refused with too few Marks")
    s.cmd("scoreboard players set @e[tag=lwt.buyer] lwd.marks 100")
    s.cmd("function lwtower:test/build {type:1}")
    time.sleep(0.3)
    check(report(s)["towers"] == 8 and marks(s) == 80, "demo pad: ballista bought for 20 Marks")
    s.cmd("function lwtower:test/build {type:2}")
    time.sleep(0.3)
    check(report(s)["towers"] == 8 and marks(s) == 80, "occupied pad: second tower refused")

    # --- C: trial phases gate upgrades and selling (fake trial state is set and cleared within one tick)
    lvl2 = f"execute positioned {DEMO_PAD1[0] + 0.5} {Y} {DEMO_PAD1[1] + 0.5} if entity @e[type=minecraft:marker,tag=lwt.tower,distance=..2,scores={{lwt.lvl=2}}]"
    s.cmd("function lwtower:test/act_in_trial {act:2,phase:2}")
    time.sleep(0.3)
    check(not s.test(lvl2) and marks(s) == 80, "upgrade refused during a wave")
    s.cmd("function lwtower:test/act_in_trial {act:3,phase:2}")
    time.sleep(0.3)
    check(report(s)["towers"] == 8 and marks(s) == 80, "sell refused during a wave")
    s.cmd("function lwtower:test/act_in_trial {act:2,phase:1}")
    time.sleep(0.3)
    s.cmd("execute as @e[type=minecraft:marker,tag=lwt.tower] run scoreboard players get @s lwt.lvl")
    time.sleep(0.5)
    check(s.test(lvl2) and marks(s) == 60, "upgrade to level II in the build phase costs 20")
    s.cmd("function lwtower:test/act_in_trial {act:3,phase:1}")
    time.sleep(0.3)
    check(report(s)["towers"] == 7 and marks(s) == 80, "sell in the build phase refunds 50% of 40")
    time.sleep(0.3)
    check(s.test(f"execute positioned {DEMO_PAD1[0] + 0.5} {Y} {DEMO_PAD1[1] + 0.5} unless block ~ ~1 ~ minecraft:stripped_spruce_log"),
          "sold tower's blocks are cleared")

    # --- D: ownership: a different player cannot sell someone else's tower
    buyer(s, *RANGE_PADS[0], 0)
    s.cmd("function lwtower:test/act {act:3}")
    time.sleep(0.3)
    check(report(s)["towers"] == 7, "selling another player's tower is refused")

    # --- E: repair a knocked-out tower
    px, pz = RANGE_PADS[0]
    s.cmd(f"execute positioned {px + 0.5} {Y + 1} {pz + 0.5} as @e[type=minecraft:marker,tag=lwt.tower,distance=..1.5] run function lwtower:tower/disable")
    time.sleep(0.5)
    r = report(s)
    check(r["off"] == 1, "tower can be knocked out", str(r))
    s.cmd("function lwtower:test/act {act:4}")
    time.sleep(0.3)
    check(report(s)["off"] == 0, "repair brings it back")

    # --- F: real wave against all seven towers; an untagged cow beside them must not be hurt
    s.cmd(f"summon minecraft:cow {px - 2} {Y} {pz} {{Tags:[\"lwt.safety\"],NoAI:1b,PersistenceRequired:1b}}")
    s.cmd("function lwtower:range/wave")
    time.sleep(2)
    r = report(s)
    check(r["rfoes"] == 13, "test wave spawned 13 foes", str(r))
    end = time.time() + 150
    while time.time() < end:
        time.sleep(5)
        r = report(s)
        print(f"  wave: {r}", flush=True)
        if r["rfoes"] == 0:
            break
    if r["rfoes"]:
        s.cmd("function lwtower:test/foes")
        s.cmd("execute as @e[tag=lwt.foe] run data get entity @s Pos")
        time.sleep(1)
    check(r["rfoes"] == 0, "wave fully resolved within 150 s", str(r))
    check(r["rleak"] is not None and r["rleak"] <= 6, "towers killed most of the wave (at most 6 of 13 leaked)", str(r))
    check(s.test("execute if entity @e[type=minecraft:cow,tag=lwt.safety,nbt={Health:10.0f}]"), "untagged cow next to the towers is unharmed")

    # --- G: trap on the range lane
    buyer(s, 300, 0, 0, y=Y)
    s.cmd("function lwtower:test/act {act:5}")
    time.sleep(0.3)
    check(report(s)["traps"] == 1, "trap placed on the range lane")

    # --- H: persistence across a restart
    s.cmd("kill @e[tag=lwt.buyer]")
    s.stop()
    s = Server()
    check(s.wait(r"Done \(", 300) is not None, "server restarted")
    time.sleep(3)
    r = report(s)
    check(r["towers"] == 7 and r["heads"] == 7, "towers persist across a restart", str(r))
    s.stop()

    print(f"\n{passes} passed, {failures} failed", flush=True)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
