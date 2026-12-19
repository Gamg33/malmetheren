#!/usr/bin/env python3
"""Generate the Living World siege towers datapack (vanilla Minecraft 1.21.1, pack_format 48).

A playable PROTOTYPE of the tower-defence design in docs/design/DEFENCE_SYSTEM.md, so the owner can feel-test
towers on the live server today with no mod install. Canonical towers will live in the `livingworld` mod.

It plugs into the Hall of Beginnings demo pack (namespace lwdemo) through a small, stable contract:
  reads:  entity tag lwd.siege (siege mobs), marker tag lwd.pad (build pads), lwd.keeper (ward keeper),
          #trial / #phase / #ward on lwd.data, player Marks on lwd.marks
  writes: #ward lwd.data (ward pylon, +1 up to 20), lwd.marks (prices and refunds)
  own:    everything lwt.* and namespace lwtower
Without the demo pack it still works in its own test range (lwtower:setup).

Usage: python3 tools/towers/build_tower_pack.py [output_dir]
Default output: pack/datapacks/livingworld_towers
"""
import json
import shutil
import sys
from pathlib import Path

NS = "lwtower"
DATA_VERSION = 1
Y = 65                     # standing level of the demo flat world (grass at 64)
RANGE = dict(x=300, z=0)   # test range centre, far from the demo map (altar at 0,-110)
RANGE_PAD_X = (294, 306)
RANGE_PAD_Z = (-24, -10, 4, 18)
TOWER_CAP = 16             # most towers that may exist at once (load budget)
TRAP_COOLDOWN = 900        # ticks (45 s) per player
REPAIR_COOLDOWN = 40       # ticks per player
REPAIR_AMOUNT = 10
REFUND_IDLE = 75           # % refund outside a trial
REFUND_BUILD = 50          # % refund during a trial build phase (never during a wave)

files: dict[str, list[str]] = {}


def fn(name: str, *lines: str) -> None:
    files.setdefault(f"data/{NS}/function/{name}.mcfunction", []).extend(lines)


def tj(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def snbt_str(obj) -> str:
    s = tj(obj).replace("\\", "\\\\").replace("'", "\\'")
    return f"'{s}'"


def say(target: str, *parts) -> str:
    return f"tellraw {target} {tj(['', *parts])}"


def click(text, cmd, color="green", hover=None):
    c = {"text": text, "color": color, "clickEvent": {"action": "run_command", "value": cmd}}
    if hover:
        c["hoverEvent"] = {"action": "show_text", "contents": hover}
    return c


def sc(name, obj="lwt.tmp", color=None):
    c = {"score": {"name": name, "objective": obj}}
    if color:
        c["color"] = color
    return c


PREFIX = {"text": "[Towers] ", "color": "aqua"}
STARS = {1: "I", 2: "II", 3: "III"}

# ---------------------------------------------------------------- tower data
# kind: single (one target), aoe (pulse), air (flyers only), pylon (aura), watch (reveal)
# per level: r = range/radius, d = damage, cd = cooldown ticks, hp = tower HP; extras per kind.
TOWERS = [
    dict(id=1, key="ballista", name="Ballista", color="gold", cost=20, kind="single", elite=True, crew=True,
         desc="Long-range bolts. Prefers elites like the Captain. Crew it for +50% damage and aimed shots.",
         head=("minecraft:crossbow", 1.3, 2.4), trail="minecraft:crit", dtype="minecraft:arrow",
         sound=("minecraft:item.crossbow.shoot", 1.0, 0.8),
         lv=[dict(r=20, d=6, cd=30, hp=20), dict(r=24, d=9, cd=26, hp=30), dict(r=28, d=13, cd=22, hp=40)]),
    dict(id=2, key="repeater", name="Repeater", color="yellow", cost=15, kind="single", elite=False, crew=False,
         desc="Rapid light bolts at the nearest foe. Shreds zombies and skeletons.",
         head=("minecraft:dispenser", 0.7, 2.2), trail="minecraft:electric_spark", dtype="minecraft:arrow",
         sound=("minecraft:block.dispenser.launch", 0.6, 1.7),
         lv=[dict(r=12, d=2, cd=8, hp=16), dict(r=14, d=3, cd=6, hp=24), dict(r=16, d=4, cd=5, hp=32)]),
    dict(id=3, key="obelisk", name="Arcane Obelisk", color="light_purple", cost=25, kind="aoe", elite=False, crew=False,
         desc="Pulses arcane force: damages and slows every foe nearby.",
         head=("minecraft:amethyst_shard", 1.0, 4.3), trail=None, dtype="minecraft:magic",
         sound=("minecraft:block.amethyst_block.resonate", 1.2, 0.8),
         lv=[dict(r=7, d=2, cd=50, hp=18, slow=1), dict(r=8, d=3, cd=45, hp=27, slow=2),
             dict(r=10, d=4, cd=40, hp=36, slow=2)]),
    dict(id=4, key="flak", name="Flak Lantern", color="red", cost=20, kind="air", elite=False, crew=False,
         desc="Anti-air only: bursts of fire at flyers such as phantoms.",
         head=("minecraft:firework_rocket", 1.0, 3.2), trail="minecraft:firework", dtype="minecraft:fireworks",
         sound=("minecraft:entity.firework_rocket.launch", 1.0, 1.2),
         lv=[dict(r=24, d=6, cd=20, hp=16), dict(r=28, d=9, cd=16, hp=24), dict(r=32, d=12, cd=12, hp=32)]),
    dict(id=5, key="pylon", name="Ward Pylon", color="aqua", cost=30, kind="pylon", elite=False, crew=False,
         desc="Restores the Banner Ward when the Keeper is in range, shields defenders, weakens foes.",
         head=("minecraft:heart_of_the_sea", 1.0, 4.2), trail=None, dtype=None,
         sound=("minecraft:block.beacon.ambient", 1.0, 1.4),
         lv=[dict(r=10, d=0, cd=200, hp=24), dict(r=12, d=0, cd=160, hp=36), dict(r=14, d=0, cd=120, hp=48)]),
    dict(id=6, key="watchtower", name="Watchtower", color="green", cost=15, kind="watch", elite=False, crew=False,
         desc="Reveals every foe in a wide radius (they glow). Level III also weakens and slows them.",
         head=("minecraft:spyglass", 1.4, 5.0), trail=None, dtype=None,
         sound=("minecraft:block.bell.use", 0.5, 1.5),
         lv=[dict(r=32, d=0, cd=40, hp=20), dict(r=40, d=0, cd=40, hp=30), dict(r=48, d=0, cd=40, hp=40)]),
    dict(id=7, key="cannon", name="Heavy Cannon", color="dark_red", cost=40, kind="single", elite=True, crew=True,
         desc="Slow, heavy shells with splash. Cannot hit foes closer than 4 blocks. Crew it for aimed shots.",
         head=("minecraft:spyglass", 2.6, 1.9), trail="minecraft:smoke", dtype="minecraft:explosion",
         sound=("minecraft:entity.generic.explode", 1.2, 1.3),
         lv=[dict(r=18, d=14, cd=100, hp=30, sr=3, sd=5), dict(r=22, d=20, cd=85, hp=45, sr=3, sd=8),
             dict(r=26, d=28, cd=70, hp=60, sr=3.5, sd=11)]),
]
BY_ID = {t["id"]: t for t in TOWERS}


def upgrade_cost(t, to_level):
    return t["cost"] * (to_level - 1)


# ---------------------------------------------------------------- tower blocks (3x3, at most 6 high)
# Coordinates are relative to the tower marker (feet level, centre of the pad). Pad blocks are at ~-1.
SIDES = [(0, -1), (0, 1), (-1, 0), (1, 0)]
CORNERS = [(-1, -1), (1, -1), (-1, 1), (1, 1)]


def blocks(t, lvl):
    k = t["key"]
    b = []

    def put(dx, dy, dz, blk):
        b.append(f"setblock ~{dx} ~{dy} ~{dz} {blk}")

    lantern = {1: None, 2: "minecraft:lantern", 3: "minecraft:soul_lantern"}[lvl]
    if k in ("ballista", "repeater"):
        base, slab, wall, post = (("minecraft:polished_andesite", "minecraft:spruce_slab", "minecraft:stone_brick_wall",
                                   "minecraft:stripped_spruce_log") if k == "ballista" else
                                  ("minecraft:cobblestone", "minecraft:cobblestone_slab", "minecraft:mossy_cobblestone_wall",
                                   "minecraft:oak_log"))
        put(0, 0, 0, base)
        for dx, dz in SIDES:
            put(dx, 0, dz, slab)
        for dx, dz in CORNERS:
            put(dx, 0, dz, wall)
            if lantern:
                put(dx, 1, dz, lantern)
        put(0, 1, 0, post)
    elif k == "obelisk":
        put(0, 0, 0, "minecraft:polished_blackstone_bricks")
        for dx, dz in CORNERS:
            put(dx, 0, dz, "minecraft:polished_blackstone_wall")
        put(0, 1, 0, "minecraft:polished_blackstone_bricks")
        put(0, 2, 0, "minecraft:chiseled_polished_blackstone")
        put(0, 3, 0, "minecraft:amethyst_block" if lvl == 3 else "minecraft:crying_obsidian")
        if lvl >= 2:
            for dx, dz in SIDES:
                put(dx, 0, dz, "minecraft:amethyst_cluster[facing=up]")
    elif k == "flak":
        put(0, 0, 0, "minecraft:deepslate_tiles")
        for dx, dz in CORNERS:
            put(dx, 0, dz, "minecraft:deepslate_tile_wall")
            if lantern:
                put(dx, 1, dz, lantern)
        put(0, 1, 0, "minecraft:polished_deepslate")
        put(0, 2, 0, "minecraft:iron_bars")
    elif k == "pylon":
        put(0, 0, 0, "minecraft:quartz_block")
        for dx, dz in CORNERS:
            put(dx, 0, dz, "minecraft:quartz_slab")
        put(0, 1, 0, "minecraft:quartz_pillar")
        put(0, 2, 0, "minecraft:quartz_pillar")
        put(0, 3, 0, "minecraft:beacon" if lvl == 3 else "minecraft:sea_lantern")
        if lvl >= 2:
            for dx, dz in SIDES:
                put(dx, 0, dz, "minecraft:prismarine_wall")
    elif k == "watchtower":
        for dx, dz in CORNERS:
            for dy in range(0, 4):
                put(dx, dy, dz, "minecraft:spruce_log")
        b.append("fill ~-1 ~4 ~-1 ~1 ~4 ~1 minecraft:spruce_slab")
        put(0, 0, 0, "minecraft:hay_block")
        if lantern:
            for dx, dz in CORNERS:
                put(dx, 5, dz, lantern)
        if lvl == 3:
            put(0, 4, 0, "minecraft:soul_campfire")
    elif k == "cannon":
        b.append("fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:polished_deepslate")
        for dx, dz in CORNERS:
            put(dx, 1, dz, "minecraft:deepslate_tile_wall")
        put(0, 1, 0, "minecraft:smooth_stone_slab")
        if lvl >= 2:
            for dx, dz in SIDES:
                put(dx, 0, dz, "minecraft:cut_copper" if lvl == 3 else "minecraft:chiseled_deepslate")
    return b


def label_height(t):
    return {"watchtower": 6.3, "obelisk": 5.4, "pylon": 5.2, "flak": 4.3}.get(t["key"], 3.6)


# ================================================================ load / tick
def gen_core():
    objs = ["lwt.data", "lwt.tmp", "lwt.type", "lwt.lvl", "lwt.cd", "lwt.hp", "lwt.maxhp", "lwt.id", "lwt.owner",
            "lwt.spent", "lwt.pid", "lwt.near", "lwt.trapcd", "lwt.repcd", "lwt.life"]
    fn("load",
       "# Runs on every /reload and server start. Idempotent.",
       *[f"scoreboard objectives add {o} dummy" for o in objs],
       "scoreboard objectives add lwt.build trigger",
       "scoreboard objectives add lwt.act trigger",
       "# Shared with the demo pack (no-ops when it already created them).",
       "scoreboard objectives add lwd.data dummy",
       "scoreboard objectives add lwd.marks dummy {\"text\":\"Marks\",\"color\":\"gold\"}",
       "execute unless score #version lwt.data matches 1.. run function lwtower:migrate/fresh",
       f"execute if score #version lwt.data matches {DATA_VERSION + 1}.. run " +
       say("@a", PREFIX, {"text": "Tower data is newer than this pack. Do not downgrade; restore a backup instead.", "color": "red"}),
       *[f"scoreboard players set #{n} lwt.data {n}" for n in (2, 10, 20, 100)],
       f"scoreboard players set #cap lwt.data {TOWER_CAP}",
       "bossbar add lwtower:range {\"text\":\"Tower Range\",\"color\":\"aqua\"}",
       "bossbar set lwtower:range color blue",
       "function lwtower:pads/refresh",
       say("@a[tag=lwt.admin]", PREFIX, "Siege towers pack loaded."))
    fn("migrate/fresh",
       f"scoreboard players set #version lwt.data {DATA_VERSION}",
       "scoreboard players set #nextid lwt.data 0",
       "scoreboard players set #nextpid lwt.data 0",
       "scoreboard players set #towers lwt.data 0",
       "scoreboard players set #free lwt.data 0",
       "scoreboard players set #rwave lwt.data 0",
       "scoreboard players set #rleak lwt.data 0")
    files["data/minecraft/tags/function/load.json"] = [json.dumps({"values": [f"{NS}:load"]})]
    files["data/minecraft/tags/function/tick.json"] = [json.dumps({"values": [f"{NS}:tick"]})]

    fn("tick",
       "scoreboard players add #t lwt.data 1",
       "scoreboard players enable @a lwt.build",
       "scoreboard players enable @a lwt.act",
       "execute as @a unless score @s lwt.pid matches 1.. run function lwtower:player/assign",
       "execute as @a[scores={lwt.build=1..}] at @s run function lwtower:act/build",
       "execute as @a[scores={lwt.act=1..}] at @s run function lwtower:act/dispatch",
       "scoreboard players remove @a[scores={lwt.trapcd=1..}] lwt.trapcd 1",
       "scoreboard players remove @a[scores={lwt.repcd=1..}] lwt.repcd 1",
       "scoreboard players operation #m lwt.tmp = #t lwt.data",
       "scoreboard players operation #m lwt.tmp %= #2 lwt.data",
       "execute if score #m lwt.tmp matches 0 run function lwtower:towers/tick_all",
       "scoreboard players operation #m lwt.tmp = #t lwt.data",
       "scoreboard players operation #m lwt.tmp %= #10 lwt.data",
       "execute if score #m lwt.tmp matches 0 run function lwtower:tick10",
       "scoreboard players operation #m lwt.tmp = #t lwt.data",
       "scoreboard players operation #m lwt.tmp %= #20 lwt.data",
       "execute if score #m lwt.tmp matches 0 run function lwtower:tick20",
       "scoreboard players operation #m lwt.tmp = #t lwt.data",
       "scoreboard players operation #m lwt.tmp %= #100 lwt.data",
       "execute if score #m lwt.tmp matches 0 run function lwtower:pads/refresh")
    fn("tick10",
       "execute as @a[gamemode=!spectator] at @s run function lwtower:ui/player",
       "execute as @e[type=minecraft:item_display,tag=lwt.spin] at @s run tp @s ~ ~ ~ ~12 ~",
       "execute as @e[type=minecraft:marker,tag=lwt.trap] at @s run function lwtower:trap/tick")
    fn("tick20",
       "execute as @e[type=minecraft:marker,tag=lwt.tower] at @s run function lwtower:tower/hp_check",
       "function lwtower:range/tick")
    fn("player/assign",
       "scoreboard players add #nextpid lwt.data 1",
       "scoreboard players operation @s lwt.pid = #nextpid lwt.data",
       "scoreboard players set @s lwt.near 0")
    fn("pads/refresh",
       "# Any lwd.pad (demo map) or lwt.pad (test range) marker is a build pad. Occupancy is recomputed from",
       "# the towers themselves, so a map rebuild that re-summons pads can never strand or double-book a pad.",
       "tag @e[type=minecraft:marker,tag=lwd.pad] add lwt.padlike",
       "tag @e[type=minecraft:marker,tag=lwt.pad] add lwt.padlike",
       "tag @e[type=minecraft:marker,tag=lwt.padlike] remove lwt.occupied",
       "execute as @e[type=minecraft:marker,tag=lwt.tower] at @s run tag @e[type=minecraft:marker,tag=lwt.padlike,distance=..0.75] add lwt.occupied",
       "execute store result score #towers lwt.data if entity @e[type=minecraft:marker,tag=lwt.tower]")


# ================================================================ targeting and firing
def gen_towers():
    fn("towers/tick_all",
       "# Only entities the siege system tagged can ever be targeted: no players, villagers or pets.",
       "tag @e[tag=lwt.target] remove lwt.target",
       "tag @e[tag=lwd.siege,type=!minecraft:player] add lwt.target",
       "tag @e[tag=lwt.foe,type=!minecraft:player] add lwt.target",
       "execute as @e[type=minecraft:marker,tag=lwt.tower,tag=!lwt.off] at @s run function lwtower:tower/tick")
    disp = ["scoreboard players remove @s lwt.cd 2",
            "execute if score @s lwt.cd matches 1.. run return 0",
            "scoreboard players operation #id lwt.tmp = @s lwt.id"]
    for t in TOWERS:
        for i in range(3):
            disp.append(f"execute if score @s lwt.type matches {t['id']} if score @s lwt.lvl matches {i + 1} "
                        f"run return run function lwtower:fire/{t['key']}_{i + 1}")
    fn("tower/tick", *disp)

    fn("tower/aim_head",
       "execute as @e[type=minecraft:item_display,tag=lwt.head,distance=..8] if score @s lwt.id = #id lwt.tmp at @s "
       "run tp @s ~ ~ ~ facing entity @e[tag=lwt.aim,limit=1] eyes")

    # crewing: the nearest player within 2.5 blocks aims with their eyes
    fn("crew/ray",
       "execute if entity @e[tag=lwt.target,distance=..1.3] run return run function lwtower:crew/hit",
       "scoreboard players remove #steps lwt.tmp 1",
       "execute if score #steps lwt.tmp matches 1.. if block ~ ~ ~ #lwtower:see_through positioned ^ ^ ^0.5 run function lwtower:crew/ray")
    fn("crew/hit",
       "tag @e[tag=lwt.target,distance=..1.3,sort=nearest,limit=1] add lwt.aim",
       "scoreboard players set #crew lwt.tmp 1")

    trails = sorted({t["trail"] for t in TOWERS if t["trail"]})
    for p in trails:
        k = p.split(":")[1]
        fn(f"fx/trail_{k}",
           f"particle {p} ~ ~ ~ 0 0 0 0 1 force",
           "scoreboard players remove #steps lwt.tmp 1",
           "execute if score #steps lwt.tmp matches 1.. unless entity @e[tag=lwt.aim,distance=..0.8] positioned ^ ^ ^0.8 "
           f"run function lwtower:fx/trail_{k}")

    for t in TOWERS:
        for i, L in enumerate(t["lv"]):
            lvl = i + 1
            name = f"fire/{t['key']}_{lvl}"
            r, d, cd = L["r"], L["d"], L["cd"]
            snd, vol, pitch = t["sound"]
            if t["kind"] in ("single", "air"):
                hx = t["head"][2] + 0.2
                lines = ["tag @e[tag=lwt.aim] remove lwt.aim", "scoreboard players set #crew lwt.tmp 0"]
                mind = "4" if t["key"] == "cannon" else ""
                sel = f"distance={mind}..{r}"
                if t["crew"]:
                    lines += [f"scoreboard players set #steps lwt.tmp {r * 2}",
                              "execute as @p[distance=..2.5,gamemode=!spectator] at @s anchored eyes positioned ^ ^ ^ run function lwtower:crew/ray",
                              f"execute if score #crew lwt.tmp matches 1 unless entity @e[tag=lwt.aim,{sel}] run scoreboard players set #crew lwt.tmp 0",
                              f"execute if score #crew lwt.tmp matches 0 run tag @e[tag=lwt.aim] remove lwt.aim"]
                if t["kind"] == "air":
                    lines.append(f"tag @e[tag=lwt.target,type=#lwtower:flying,{sel},sort=nearest,limit=1] add lwt.aim")
                else:
                    if t["elite"]:
                        lines.append(f"execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=#lwtower:elite,{sel},sort=nearest,limit=1] add lwt.aim")
                    lines.append(f"execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=!#lwtower:flying,{sel},sort=nearest,limit=1] add lwt.aim")
                lines += ["execute unless entity @e[tag=lwt.aim] run return run scoreboard players set @s lwt.cd 0",
                          "function lwtower:tower/aim_head",
                          f"scoreboard players set #steps lwt.tmp {int(r * 1.3) + 2}",
                          f"execute positioned ~ ~{hx} ~ facing entity @e[tag=lwt.aim,limit=1] eyes run function lwtower:fx/trail_{t['trail'].split(':')[1]}",
                          f"playsound {snd} block @a[distance=..48] ~ ~ ~ {vol} {pitch}",
                          f"execute if score #crew lwt.tmp matches 0 as @e[tag=lwt.aim,limit=1] run damage @s {d} {t['dtype']}",
                          f"execute if score #crew lwt.tmp matches 1 as @e[tag=lwt.aim,limit=1] run damage @s {round(d * 1.5)} {t['dtype']}",
                          f"scoreboard players set @s lwt.cd {cd}",
                          f"execute if score #crew lwt.tmp matches 1 run scoreboard players set @s lwt.cd {round(cd * 0.75)}"]
                if t["key"] == "cannon":
                    lines += ["execute at @e[tag=lwt.aim,limit=1] run particle minecraft:explosion ~ ~1 ~ 0.5 0.5 0.5 0 3 force",
                              f"execute at @e[tag=lwt.aim,limit=1] as @e[tag=lwt.target,tag=!lwt.aim,distance=..{L['sr']}] run damage @s {L['sd']} minecraft:explosion"]
                if t["key"] == "ballista":
                    lines.append("execute at @e[tag=lwt.aim,limit=1] run particle minecraft:damage_indicator ~ ~1.2 ~ 0.2 0.2 0.2 0 3")
                if t["kind"] == "air":
                    lines.append("execute at @e[tag=lwt.aim,limit=1] run particle minecraft:flame ~ ~ ~ 0.4 0.4 0.4 0.05 12 force")
                fn(name, *lines)
            elif t["kind"] == "aoe":
                slow_s = 3
                lines = [f"execute unless entity @e[tag=lwt.target,distance=..{r}] run return run scoreboard players set @s lwt.cd 0",
                         f"execute as @e[tag=lwt.target,distance=..{r}] run damage @s {d} {t['dtype']}",
                         f"effect give @e[tag=lwt.target,distance=..{r}] minecraft:slowness {slow_s} {L['slow']} true",
                         *([f"effect give @e[tag=lwt.target,distance=..{r}] minecraft:weakness {slow_s} 0 true"] if lvl == 3 else []),
                         f"particle minecraft:witch ~ ~1 ~ {r / 2:.1f} 0.3 {r / 2:.1f} 0 {20 + 8 * r} force",
                         f"particle minecraft:reverse_portal ~ ~4 ~ 0.2 0.4 0.2 0.3 30 force",
                         f"playsound {snd} block @a[distance=..32] ~ ~ ~ {vol} {pitch}",
                         f"scoreboard players set @s lwt.cd {cd}"]
                fn(name, *lines)
            elif t["kind"] == "pylon":
                lines = ["# Restores the Banner Ward (demo trial) when the Keeper is within range.",
                         f"execute if score #trial lwd.data matches 1 if score #ward lwd.data matches ..19 if entity @e[tag=lwd.keeper,distance=..{r}] run function lwtower:fx/ward_mend",
                         f"effect give @a[distance=..{r},gamemode=!spectator] minecraft:resistance 8 0 true",
                         *([f"effect give @a[distance=..{r},gamemode=!spectator] minecraft:regeneration 4 0 true"] if lvl == 3 else []),
                         f"effect give @e[tag=lwt.target,distance=..{r}] minecraft:weakness 8 0 true",
                         f"particle minecraft:end_rod ~ ~4 ~ {r / 3:.1f} 0.5 {r / 3:.1f} 0.02 40 force",
                         f"playsound {snd} block @a[distance=..24] ~ ~ ~ {vol} {pitch}",
                         f"scoreboard players set @s lwt.cd {cd}"]
                fn(name, *lines)
            elif t["kind"] == "watch":
                lines = [f"execute unless entity @e[tag=lwt.target,distance=..{r}] run return run scoreboard players set @s lwt.cd 0",
                         f"effect give @e[tag=lwt.target,distance=..{r}] minecraft:glowing 3 0 true",
                         *([f"effect give @e[tag=lwt.target,distance=..{r}] minecraft:weakness 3 0 true",
                            f"effect give @e[tag=lwt.target,distance=..{r}] minecraft:slowness 3 0 true"] if lvl == 3 else []),
                         f"scoreboard players set @s lwt.cd {cd}"]
                fn(name, *lines)
    fn("fx/ward_mend",
       "scoreboard players add #ward lwd.data 1",
       "execute at @e[tag=lwd.keeper,limit=1] run particle minecraft:heart ~ ~2.3 ~ 0.3 0.2 0.3 0 3",
       "execute at @e[tag=lwd.keeper,limit=1] run playsound minecraft:block.beacon.power_select block @a[distance=..24] ~ ~ ~ 0.6 1.6")

    # tower HP: foes standing next to a tower wear it down; at 0 it is disabled (never destroyed) until repaired
    fn("tower/hp_check",
       "execute if entity @s[tag=lwt.off] run return run particle minecraft:large_smoke ~ ~2 ~ 0.3 0.6 0.3 0.01 6",
       "execute store result score #n lwt.tmp if entity @e[tag=lwt.target,distance=..2.4]",
       "execute if score #n lwt.tmp matches 0 run return 0",
       "scoreboard players operation @s lwt.hp -= #n lwt.tmp",
       "particle minecraft:block{block_state:{Name:\"minecraft:stone_bricks\"}} ~ ~1 ~ 0.5 0.5 0.5 0 8",
       "execute if score @s lwt.hp matches ..0 run function lwtower:tower/disable")
    fn("tower/disable",
       "scoreboard players set @s lwt.hp 0",
       "tag @s add lwt.off",
       "playsound minecraft:block.anvil.break block @a[distance=..32] ~ ~ ~ 1 0.8",
       say("@a[distance=..48]", PREFIX, {"text": "A tower has been knocked out! Stand next to it and click ", "color": "red"},
           click("[Repair]", "/trigger lwt.act set 4", "yellow")))


# ================================================================ building, upgrading, selling, repairing
def gen_actions():
    fn("act/dispatch",
       "execute if score @s lwt.act matches 1 run function lwtower:ui/menu",
       "execute if score @s lwt.act matches 2 run function lwtower:act/upgrade",
       "execute if score @s lwt.act matches 3 run function lwtower:act/sell",
       "execute if score @s lwt.act matches 4 run function lwtower:act/repair",
       "execute if score @s lwt.act matches 5 run function lwtower:act/trap",
       "execute if score @s lwt.act matches 6 run function lwtower:ui/help",
       "execute if score @s lwt.act matches 10 run function lwtower:range/wave_request",
       "execute if score @s lwt.act matches 11 run function lwtower:range/clear_request",
       "execute if score @s lwt.act matches 12 run function lwtower:range/reset_request",
       "execute if score @s lwt.act matches 20 run function lwtower:range/goto",
       "execute if score @s lwt.act matches 21 run function lwtower:range/back",
       "scoreboard players set @s lwt.act 0")

    fn("gate/build_phase",
       "# 1 if building/selling is allowed now: outside a trial, or during its build phase.",
       "execute unless score #trial lwd.data matches 1 run return 1",
       "execute if score #phase lwd.data matches 1 run return 1",
       "return 0")
    fn("gate/price",
       "# #price lwt.tmp = cost of building #type; 0 on a free pad (test range) or when #free is on.",
       *[f"execute if score #type lwt.tmp matches {t['id']} run scoreboard players set #price lwt.tmp {t['cost']}" for t in TOWERS],
       "execute if score #free lwt.data matches 1 run scoreboard players set #price lwt.tmp 0",
       "execute if entity @e[type=minecraft:marker,tag=lwt.padlike,tag=lwt.free,tag=!lwt.occupied,distance=..2.2] run scoreboard players set #price lwt.tmp 0")

    fn("act/build",
       "# Run as a player standing on an empty pad, with lwt.build = tower type.",
       "scoreboard players operation #type lwt.tmp = @s lwt.build",
       "scoreboard players set @s lwt.build 0",
       f"execute unless score #type lwt.tmp matches 1..{len(TOWERS)} run return fail",
       "execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0",
       "execute unless entity @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2] run return run " +
       say("@s", PREFIX, {"text": "Stand on an empty build pad to build a tower.", "color": "red"}),
       "execute store result score #ok lwt.tmp run function lwtower:gate/build_phase",
       "execute if score #ok lwt.tmp matches 0 run return run " +
       say("@s", PREFIX, {"text": "The wave is on! Towers can only be built during the build phase.", "color": "red"}),
       "execute if score #towers lwt.data >= #cap lwt.data run return run " +
       say("@s", PREFIX, {"text": f"The tower limit ({TOWER_CAP}) is reached. Sell one first.", "color": "red"}),
       "function lwtower:gate/price",
       "execute if score @s lwd.marks < #price lwt.tmp run return run " +
       say("@s", PREFIX, {"text": "Not enough Marks: this tower costs ", "color": "red"}, sc("#price", color="gold"), {"text": ".", "color": "red"}),
       "scoreboard players operation @s lwd.marks -= #price lwt.tmp",
       "scoreboard players operation #owner lwt.tmp = @s lwt.pid",
       "execute as @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2,sort=nearest,limit=1] at @s run function lwtower:tower/create",
       "playsound minecraft:block.anvil.use block @a[distance=..16] ~ ~ ~ 0.8 1.2",
       *[f"execute if score #type lwt.tmp matches {t['id']} run " +
         say("@s", PREFIX, "Built a ", {"text": t["name"], "color": t["color"]}, " for ", sc("#price", color="gold"),
             " Marks. ", click("[Tower menu]", "/trigger lwt.act set 1", "aqua")) for t in TOWERS])

    fn("tower/create",
       "# As the pad marker. #type, #owner and #price are set by the caller.",
       "tag @s add lwt.occupied",
       "scoreboard players add #nextid lwt.data 1",
       "summon minecraft:marker ~ ~ ~ {Tags:[\"lwt.tower\",\"lwt.new\"]}",
       "execute if entity @s[tag=lwt.free] run tag @e[type=minecraft:marker,tag=lwt.new] add lwt.free",
       "execute as @e[type=minecraft:marker,tag=lwt.new] at @s run function lwtower:tower/init",
       "scoreboard players add #towers lwt.data 1")
    hp_lines = []
    for t in TOWERS:
        for i, L in enumerate(t["lv"]):
            hp_lines.append(f"execute if score @s lwt.type matches {t['id']} if score @s lwt.lvl matches {i + 1} "
                            f"run scoreboard players set @s lwt.maxhp {L['hp']}")
    fn("tower/set_maxhp", *hp_lines)
    fn("tower/init",
       "tag @s remove lwt.new",
       "scoreboard players operation @s lwt.type = #type lwt.tmp",
       "scoreboard players set @s lwt.lvl 1",
       "scoreboard players operation @s lwt.id = #nextid lwt.data",
       "scoreboard players operation @s lwt.owner = #owner lwt.tmp",
       "scoreboard players operation @s lwt.spent = #price lwt.tmp",
       "scoreboard players set @s lwt.cd 20",
       "function lwtower:tower/set_maxhp",
       "scoreboard players operation @s lwt.hp = @s lwt.maxhp",
       "function lwtower:tower/visual",
       "particle minecraft:cloud ~ ~1 ~ 1 1 1 0.02 30")

    vis = ["# As the tower marker: (re)draw blocks, head and label for its type and level.",
           "scoreboard players operation #id lwt.tmp = @s lwt.id",
           "execute as @e[tag=lwt.part,distance=..8] if score @s lwt.id = #id lwt.tmp run kill @s",
           "fill ~-1 ~ ~-1 ~1 ~5 ~1 minecraft:air"]
    for t in TOWERS:
        for i in range(3):
            vis.append(f"execute if score @s lwt.type matches {t['id']} if score @s lwt.lvl matches {i + 1} "
                       f"run function lwtower:visual/{t['key']}_{i + 1}")
    vis += ["execute as @e[tag=lwt.newpart] run scoreboard players operation @s lwt.id = #id lwt.tmp",
            "tag @e[tag=lwt.newpart] remove lwt.newpart"]
    fn("tower/visual", *vis)
    for t in TOWERS:
        item, scale, hy = t["head"]
        spin = t["kind"] in ("aoe", "pylon", "watch")
        tags = '"lwt.part","lwt.head","lwt.newpart"' + (',"lwt.spin"' if spin else "")
        extra = ""
        if item == "minecraft:crossbow":
            extra = ",components:{\"minecraft:charged_projectiles\":[{id:\"minecraft:arrow\",count:1}]}"
        for i in range(3):
            lvl = i + 1
            label = {"text": "", "extra": [{"text": t["name"] + " ", "color": t["color"], "bold": True},
                                           {"text": STARS[lvl], "color": "white"}]}
            fn(f"visual/{t['key']}_{lvl}",
               *blocks(t, lvl),
               f"summon minecraft:item_display ~ ~{hy} ~ {{Tags:[{tags}],item:{{id:\"{item}\",count:1{extra}}},"
               f"item_display:\"fixed\",teleport_duration:3,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],"
               f"translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f]}}}}",
               f"summon minecraft:text_display ~ ~{label_height(t)} ~ {{Tags:[\"lwt.part\",\"lwt.label\",\"lwt.newpart\"],"
               f"billboard:\"center\",alignment:\"center\",background:1073741824,text:{snbt_str(label)}}}")

    def nearest_tower(then):
        return f"execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run {then}"

    fn("act/upgrade",
       "execute unless entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run " +
       say("@s", PREFIX, {"text": "Stand next to a tower to upgrade it.", "color": "red"}),
       "execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0",
       "execute store result score #ok lwt.tmp run function lwtower:gate/build_phase",
       "execute if score #ok lwt.tmp matches 0 run return run " +
       say("@s", PREFIX, {"text": "The wave is on! Upgrade during the build phase.", "color": "red"}),
       nearest_tower("function lwtower:tower/read"),
       "execute if score #lvl lwt.tmp matches 3.. run return run " + say("@s", PREFIX, {"text": "This tower is already at level III.", "color": "yellow"}),
       "execute if score @s lwd.marks < #upcost lwt.tmp run return run " +
       say("@s", PREFIX, {"text": "Not enough Marks: the upgrade costs ", "color": "red"}, sc("#upcost", color="gold"), {"text": ".", "color": "red"}),
       "scoreboard players operation @s lwd.marks -= #upcost lwt.tmp",
       nearest_tower("function lwtower:tower/level_up"),
       "playsound minecraft:block.smithing_table.use block @a[distance=..16] ~ ~ ~ 1 1",
       say("@s", PREFIX, {"text": "Upgraded! ", "color": "green"}, click("[Tower menu]", "/trigger lwt.act set 1", "aqua")))
    up = ["# Copies the tower's stats into fake players on lwt.tmp (#type #lvl #hp #maxhp #spent #upcost #refund #owner).",
          "scoreboard players operation #type lwt.tmp = @s lwt.type",
          "scoreboard players operation #lvl lwt.tmp = @s lwt.lvl",
          "scoreboard players operation #hp lwt.tmp = @s lwt.hp",
          "scoreboard players operation #maxhp lwt.tmp = @s lwt.maxhp",
          "scoreboard players operation #spent lwt.tmp = @s lwt.spent",
          "scoreboard players operation #owner lwt.tmp = @s lwt.owner",
          "scoreboard players set #upcost lwt.tmp 0"]
    for t in TOWERS:
        for lvl in (1, 2):
            up.append(f"execute if score @s lwt.type matches {t['id']} if score @s lwt.lvl matches {lvl} "
                      f"run scoreboard players set #upcost lwt.tmp {upgrade_cost(t, lvl + 1)}")
    up += ["execute if score #free lwt.data matches 1 run scoreboard players set #upcost lwt.tmp 0",
           "execute if entity @s[tag=lwt.free] run scoreboard players set #upcost lwt.tmp 0",
           f"scoreboard players set #pct lwt.tmp {REFUND_IDLE}",
           f"execute if score #trial lwd.data matches 1 run scoreboard players set #pct lwt.tmp {REFUND_BUILD}",
           "scoreboard players operation #refund lwt.tmp = #spent lwt.tmp",
           "scoreboard players operation #refund lwt.tmp *= #pct lwt.tmp",
           "scoreboard players operation #refund lwt.tmp /= #100 lwt.data"]
    fn("tower/read", *up)
    fn("tower/level_up",
       "scoreboard players add @s lwt.lvl 1",
       "scoreboard players operation @s lwt.spent += #upcost lwt.tmp",
       "function lwtower:tower/set_maxhp",
       "scoreboard players operation @s lwt.hp = @s lwt.maxhp",
       "tag @s remove lwt.off",
       "function lwtower:tower/visual",
       "particle minecraft:happy_villager ~ ~2 ~ 1 1.5 1 0 30")

    fn("act/sell",
       "execute unless entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run " +
       say("@s", PREFIX, {"text": "Stand next to a tower to sell it.", "color": "red"}),
       "execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0",
       "execute store result score #ok lwt.tmp run function lwtower:gate/build_phase",
       "execute if score #ok lwt.tmp matches 0 run return run " +
       say("@s", PREFIX, {"text": "You cannot sell towers while a wave is attacking.", "color": "red"}),
       nearest_tower("function lwtower:tower/read"),
       "execute unless score #owner lwt.tmp = @s lwt.pid unless entity @s[tag=lwt.admin] run return run " +
       say("@s", PREFIX, {"text": "Only the player who built this tower can sell it.", "color": "red"}),
       "scoreboard players operation @s lwd.marks += #refund lwt.tmp",
       nearest_tower("function lwtower:tower/remove"),
       "playsound minecraft:entity.item.pickup block @a[distance=..16] ~ ~ ~ 1 0.8",
       say("@s", PREFIX, "Tower sold for ", sc("#refund", color="gold"), " Marks."))
    fn("tower/remove",
       "scoreboard players operation #id lwt.tmp = @s lwt.id",
       "execute as @e[tag=lwt.part,distance=..8] if score @s lwt.id = #id lwt.tmp run kill @s",
       "fill ~-1 ~ ~-1 ~1 ~5 ~1 minecraft:air",
       "particle minecraft:poof ~ ~1 ~ 1 1 1 0.02 30",
       "tag @e[type=minecraft:marker,tag=lwt.padlike,distance=..0.75] remove lwt.occupied",
       "kill @s",
       "scoreboard players remove #towers lwt.data 1")

    fn("act/repair",
       "execute unless entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run " +
       say("@s", PREFIX, {"text": "Stand next to a tower to repair it.", "color": "red"}),
       "execute if score @s lwt.repcd matches 1.. run return run " + say("@s", PREFIX, {"text": "Catch your breath a moment before repairing again.", "color": "yellow"}),
       nearest_tower("function lwtower:tower/read"),
       "execute if score #hp lwt.tmp >= #maxhp lwt.tmp run return run " + say("@s", PREFIX, {"text": "This tower is in full repair.", "color": "yellow"}),
       f"scoreboard players set @s lwt.repcd {REPAIR_COOLDOWN}",
       nearest_tower("function lwtower:tower/repair"),
       "playsound minecraft:block.anvil.use block @a[distance=..16] ~ ~ ~ 0.6 1.6",
       nearest_tower("function lwtower:tower/read"),
       say("@s", PREFIX, "Repaired: ", sc("#hp", color="green"), "/", sc("#maxhp"), " HP."))
    fn("tower/repair",
       f"scoreboard players add @s lwt.hp {REPAIR_AMOUNT}",
       "execute if score @s lwt.hp > @s lwt.maxhp run scoreboard players operation @s lwt.hp = @s lwt.maxhp",
       "tag @s remove lwt.off",
       "particle minecraft:wax_off ~ ~1.5 ~ 0.6 0.8 0.6 0 15")

    # traps: one per player per cooldown, only during a trial or in the test range
    rx, rz = RANGE["x"], RANGE["z"]
    fn("act/trap",
       "execute if score @s lwt.trapcd matches 1.. run return run " +
       say("@s", PREFIX, {"text": "Your next trap is not ready yet (one every 45 s).", "color": "yellow"}),
       f"execute unless score #trial lwd.data matches 1 unless entity @s[x={rx - 30},y={Y - 5},z={rz - 60},dx=60,dy=30,dz=120] run return run " +
       say("@s", PREFIX, {"text": "Traps only work during the Trial of the Banner or in the tower test range.", "color": "red"}),
       "execute if entity @e[tag=lwd.keeper,distance=..6] run return run " + say("@s", PREFIX, {"text": "Too close to the Keeper; set traps out on the lanes.", "color": "red"}),
       "execute if entity @e[type=minecraft:marker,tag=lwt.trap,distance=..3] run return run " + say("@s", PREFIX, {"text": "There is already a trap here.", "color": "red"}),
       f"scoreboard players set @s lwt.trapcd {TRAP_COOLDOWN}",
       "summon minecraft:marker ~ ~ ~ {Tags:[\"lwt.trap\",\"lwt.newtrap\"]}",
       "summon minecraft:block_display ~-0.4 ~0.02 ~-0.4 {Tags:[\"lwt.trapfx\",\"lwt.newtrap\"],block_state:{Name:\"minecraft:cobweb\"},"
       "transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.25f,0.8f]}}",
       "scoreboard players set @e[tag=lwt.newtrap] lwt.life 60",
       "tag @e[tag=lwt.newtrap] remove lwt.newtrap",
       "playsound minecraft:block.chain.place block @a[distance=..16] ~ ~ ~ 1 0.8",
       say("@s", PREFIX, "Caltrops set: foes that cross them are slowed and hurt for 30 s."))
    fn("trap/tick",
       "scoreboard players remove @s lwt.life 1",
       "effect give @e[tag=lwt.target,distance=..1.8] minecraft:slowness 2 2 true",
       "execute as @e[tag=lwt.target,distance=..1.8] run damage @s 2 minecraft:cactus",
       "particle minecraft:crit ~ ~0.2 ~ 0.6 0 0.6 0 2",
       "execute if score @s lwt.life matches ..0 run kill @e[type=minecraft:block_display,tag=lwt.trapfx,distance=..1]",
       "execute if score @s lwt.life matches ..0 run kill @s")


# ================================================================ player UI
def gen_ui():
    fn("ui/player",
       "# Every 10 ticks per player: show a menu once when stepping up to a tower or an empty pad, plus a status line.",
       "scoreboard players set #near lwt.tmp 0",
       "execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] run scoreboard players operation #near lwt.tmp = @s lwt.id",
       "execute if score #near lwt.tmp matches 0 if entity @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2] run scoreboard players set #near lwt.tmp -1",
       "execute unless score @s lwt.near = #near lwt.tmp unless score #near lwt.tmp matches 0 run function lwtower:ui/menu",
       "scoreboard players operation @s lwt.near = #near lwt.tmp",
       "execute if score #near lwt.tmp matches 1.. run function lwtower:ui/status",
       "execute if score #near lwt.tmp matches -1 run title @s actionbar " +
       tj([{"text": "Build pad ", "color": "aqua", "bold": True}, {"text": "- choose a tower in chat, or ", "color": "gray"},
           {"text": "/trigger lwt.act set 1", "color": "white"}]))
    status = ["execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] run function lwtower:tower/read",
              "scoreboard players set #off lwt.tmp 0",
              "execute if entity @e[type=minecraft:marker,tag=lwt.tower,tag=lwt.off,distance=..3,sort=nearest,limit=1] run scoreboard players set #off lwt.tmp 1"]
    for t in TOWERS:
        status.append(f"execute if score #type lwt.tmp matches {t['id']} if score #off lwt.tmp matches 0 run title @s actionbar " +
                      tj([{"text": t["name"] + " ", "color": t["color"], "bold": True}, {"text": "lvl ", "color": "gray"}, sc("#lvl"),
                          {"text": "  HP ", "color": "gray"}, sc("#hp", color="green"), "/", sc("#maxhp")]))
    status.append("execute if score #off lwt.tmp matches 1 run title @s actionbar " +
                  tj([{"text": "Tower knocked out! ", "color": "red", "bold": True}, {"text": "Repair it: ", "color": "gray"},
                      {"text": "/trigger lwt.act set 4", "color": "white"}]))
    fn("ui/status", *status)
    fn("ui/menu",
       "execute if entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run function lwtower:ui/menu_tower",
       "execute if entity @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2] run return run function lwtower:ui/menu_build",
       "function lwtower:ui/help")
    build = ["execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0",
             "scoreboard players set #type lwt.tmp 1",
             "function lwtower:gate/price",
             "scoreboard players set #isfree lwt.tmp 0",
             "execute if score #price lwt.tmp matches 0 run scoreboard players set #isfree lwt.tmp 1",
             say("@s", {"text": "\n=== Build pad ===", "color": "aqua", "bold": True}, {"text": "  Your Marks: ", "color": "gray"},
                 sc("@s", "lwd.marks", "gold")),
             "execute if score #isfree lwt.tmp matches 1 run " + say("@s", {"text": "Building is free here (test range).", "color": "green"})]
    for t in TOWERS:
        hover = {"text": f"{t['desc']}\nRange {t['lv'][0]['r']} / {t['lv'][1]['r']} / {t['lv'][2]['r']} by level", "color": "gray"}
        build.append(say("@s", click(f"[{t['name']}]", f"/trigger lwt.build set {t['id']}", t["color"], hover),
                         {"text": f" {t['cost']} Marks ", "color": "gold"}, {"text": t["desc"], "color": "gray"}))
    build.append(say("@s", {"text": "Hover a name for details. ", "color": "dark_gray"}, click("[Help]", "/trigger lwt.act set 6", "aqua")))
    fn("ui/menu_build", *build)
    tm = ["execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] run function lwtower:tower/read"]
    for t in TOWERS:
        tm.append(f"execute if score #type lwt.tmp matches {t['id']} run " +
                  say("@s", {"text": f"\n=== {t['name']} ", "color": t["color"], "bold": True}, {"text": "level ", "color": "gray"}, sc("#lvl"),
                      {"text": "  HP ", "color": "gray"}, sc("#hp", color="green"), "/", sc("#maxhp")))
        tm.append(f"execute if score #type lwt.tmp matches {t['id']} run " + say("@s", {"text": t["desc"], "color": "gray"}))
    tm += ["execute if score #lvl lwt.tmp matches ..2 run " +
           say("@s", click("[Upgrade]", "/trigger lwt.act set 2", "green"), {"text": " for ", "color": "gray"}, sc("#upcost", color="gold"),
               {"text": " Marks", "color": "gray"}),
           "execute if score #lvl lwt.tmp matches 3 run " + say("@s", {"text": "Max level reached.", "color": "gray"}),
           say("@s", click("[Repair]", "/trigger lwt.act set 4", "yellow", {"text": f"+{REPAIR_AMOUNT} HP, free; allowed during waves"}), " ",
               click("[Sell]", "/trigger lwt.act set 3", "red", {"text": "Builder only; not during a wave"}),
               {"text": " for ", "color": "gray"}, sc("#refund", color="gold"), {"text": " Marks", "color": "gray"}),
           "execute if score #type lwt.tmp matches 1 run " + say("@s", {"text": "Crew it: stand next to it and look at a foe for aimed, stronger shots.", "color": "dark_aqua"}),
           "execute if score #type lwt.tmp matches 7 run " + say("@s", {"text": "Crew it: stand next to it and look at a foe for aimed, stronger shots.", "color": "dark_aqua"})]
    fn("ui/menu_tower", *tm)
    fn("ui/help",
       say("@s", {"text": "\n=== Siege towers ===", "color": "aqua", "bold": True}),
       say("@s", {"text": "1. ", "color": "gray"}, "Stand on an empty build pad (3x3 polished stone) and pick a tower in chat."),
       say("@s", {"text": "2. ", "color": "gray"}, "Build and upgrade during the Trial's build phase (30 s before each wave), or any time outside a trial."),
       say("@s", {"text": "3. ", "color": "gray"}, "Towers fire on their own. Stand next to a Ballista or Cannon and look at a foe to crew it."),
       say("@s", {"text": "4. ", "color": "gray"}, "Foes next to a tower wear it down. Repair it any time, even mid-wave."),
       say("@s", {"text": "5. ", "color": "gray"}, "Drop caltrops on a lane once every 45 s: ", click("[Set trap]", "/trigger lwt.act set 5", "yellow")),
       say("@s", {"text": "Test range: ", "color": "gray"}, click("[Go to range]", "/trigger lwt.act set 20", "aqua"), " ",
           click("[Back to the Hall]", "/trigger lwt.act set 21", "aqua")))


# ================================================================ test range
def gen_range():
    rx, rz = RANGE["x"], RANGE["z"]
    x1, x2 = rx - 14, rx + 14
    z1, z2 = rz - 48, rz + 44
    lane_x1, lane_x2 = rx - 2, rx + 2
    keeper = (rx, Y, rz + 37)
    spawn_z = rz - 44
    L = ["# Tower test range: one walled lane, 8 free build pads, a Range Keeper the foes walk to. Idempotent.",
         "kill @e[tag=lwt.rdeco]",
         "kill @e[type=minecraft:marker,tag=lwt.rpad]",
         f"fill {x1} {Y} {z1} {x2} {Y + 10} {z2} minecraft:air",
         f"fill {x1} {Y - 1} {z1} {x2} {Y - 1} {z2} minecraft:grass_block",
         f"fill {lane_x1} {Y - 1} {z1 + 2} {lane_x2} {Y - 1} {z2 - 10} minecraft:dirt_path",
         "# lane walls (1.5 high: foes cannot hop them, players on the raised pads can see over)",
         f"fill {lane_x1 - 1} {Y} {z1 + 1} {lane_x1 - 1} {Y} {z2 - 12} minecraft:stone_brick_wall",
         f"fill {lane_x2 + 1} {Y} {z1 + 1} {lane_x2 + 1} {Y} {z2 - 12} minecraft:stone_brick_wall",
         f"fill {lane_x1 - 1} {Y} {z1 + 1} {lane_x2 + 1} {Y} {z1 + 1} minecraft:stone_brick_wall",
         "# keeper courtyard",
         f"fill {rx - 4} {Y} {rz + 32} {rx + 4} {Y + 1} {rz + 41} minecraft:stone_bricks hollow",
         f"fill {rx - 3} {Y} {rz + 33} {rx + 3} {Y + 1} {rz + 40} minecraft:air",
         f"fill {lane_x1} {Y} {rz + 32} {lane_x2} {Y + 1} {rz + 32} minecraft:air",
         f"fill {rx - 3} {Y - 1} {rz + 33} {rx + 3} {Y - 1} {rz + 40} minecraft:mossy_stone_bricks"]
    for x in range(x1 + 2, x2, 6):
        for z in range(z1 + 2, z2, 6):
            L.append(f"setblock {x} {Y + 6} {z} minecraft:light[level=15]")
    n = 0
    for px in RANGE_PAD_X:
        for pz in RANGE_PAD_Z:
            n += 1
            L += [f"fill {px - 1} {Y - 1} {pz - 1} {px + 1} {Y} {pz + 1} minecraft:polished_andesite",
                  f"setblock {px} {Y} {pz} minecraft:chiseled_stone_bricks",
                  f"summon minecraft:marker {px + 0.5} {Y + 1} {pz + 0.5} {{Tags:[\"lwt.pad\",\"lwt.rpad\",\"lwt.free\",\"lwt.pad.{n}\"]}}",
                  f"setblock {px + (2 if px > rx else -2)} {Y} {pz} minecraft:oak_stairs[facing={'west' if px > rx else 'east'}]"]
    # entry platform with signs
    ex, ez = rx - 12, rz
    L += [f"fill {ex - 1} {Y - 1} {ez - 3} {ex + 1} {Y - 1} {ez + 3} minecraft:spruce_planks",
          f"summon minecraft:text_display {ex}.5 {Y + 3.3} {ez}.5 {{Tags:[\"lwt.rdeco\"],billboard:\"center\",alignment:\"center\","
          f"background:1073741824,text:{snbt_str({'text': 'Tower Test Range', 'color': 'aqua', 'bold': True})},"
          f"transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.6f,1.6f,1.6f]}}}}",
          f"summon minecraft:text_display {ex}.5 {Y + 2.5} {ez}.5 {{Tags:[\"lwt.rdeco\"],billboard:\"center\",alignment:\"center\","
          f"background:1073741824,text:{snbt_str({'text': 'Building is free here. Stand on a pad to build.', 'color': 'gray'})}}}"]
    signs = [(ez - 2, ["Spawn a", "test wave", "", "(13 foes)"], "/trigger lwt.act set 10"),
             (ez - 1, ["Clear", "all foes"], "/trigger lwt.act set 11"),
             (ez, ["Remove", "range towers"], "/trigger lwt.act set 12"),
             (ez + 1, ["Help"], "/trigger lwt.act set 6"),
             (ez + 2, ["Back to", "the Hall"], "/trigger lwt.act set 21")]
    for z, lines, cmd in signs:
        msgs = []
        for i in range(4):
            tx = lines[i] if i < len(lines) else ""
            comp = {"text": tx, "color": "dark_blue" if i == 0 else "black"}
            if i == 0:
                comp["clickEvent"] = {"action": "run_command", "value": cmd}
            msgs.append(snbt_str(comp))
        L.append(f"setblock {ex - 1} {Y} {z} minecraft:oak_sign[rotation=12]{{is_waxed:1b,front_text:{{messages:[{','.join(msgs)}]}}}} replace")
    kx, ky, kz = keeper
    L += [f"summon minecraft:villager {kx}.5 {ky} {kz}.5 {{Tags:[\"lwt.rdeco\",\"lwt.rkeeper\"],NoAI:1b,Silent:1b,Invulnerable:1b,"
          f"PersistenceRequired:1b,CustomName:'{{\"text\":\"Range Keeper\",\"color\":\"aqua\"}}',CustomNameVisible:1b,"
          f"VillagerData:{{type:\"minecraft:plains\",profession:\"minecraft:cartographer\",level:5}},Offers:{{Recipes:[]}}}}",
          "function lwtower:pads/refresh",
          "scoreboard players set #rbuilt lwt.data 1",
          "say [lwtower] range built"]
    fn("range/build", *L)
    fn("setup",
       "# Run once as an operator: builds the tower test range at x=300 and keeps its chunks loaded.",
       f"forceload add {x1 - 16} {z1 - 16} {x2 + 16} {z2 + 16}",
       "schedule function lwtower:range/build 40t replace",
       "say [lwtower] setup: range chunks loading, building in 2 seconds")

    rkx, rkz = keeper[0], keeper[2]
    sz = spawn_z
    helmet = "{id:\"minecraft:leather_helmet\",count:1,components:{\"minecraft:dyed_color\":{rgb:3361970}}}"
    common = ("Tags:[\"lwt.foe\"],PersistenceRequired:1b,ArmorDropChances:[0f,0f,0f,0f],HandDropChances:[0f,0f],"
              "attributes:[{id:\"minecraft:generic.follow_range\",base:96d}]")
    common_air = "Tags:[\"lwt.foe\"],PersistenceRequired:1b"
    fn("range/wave_request",
       f"execute unless score #rbuilt lwt.data matches 1 run return run " + say("@s", PREFIX, {"text": "The range is not built yet. An operator runs /function lwtower:setup", "color": "red"}),
       "execute store result score #n lwt.tmp if entity @e[tag=lwt.foe]",
       "execute if score #n lwt.tmp matches 20.. run return run " + say("@s", PREFIX, {"text": "Too many foes on the range already. Clear them first.", "color": "red"}),
       "function lwtower:range/wave",
       say("@a[tag=lwt.inrange]", PREFIX, {"selector": "@s"}, " sent a test wave down the lane!"))
    fn("range/wave",
       "scoreboard players add #rwave lwt.data 1",
       *[f"summon minecraft:zombie {rx + dx} {Y} {sz + dz} {{{common},ArmorItems:[{{}},{{}},{{}},{helmet}]}}"
         for dx, dz in [(-1, 0), (1, 0), (0, 1), (-1, 2), (1, 2), (0, 3)]],
       "# zombie villagers instead of skeletons/pillagers: those ignore the Keeper and would idle at the spawn",
       *[f"summon minecraft:zombie_villager {rx + dx} {Y} {sz + dz} {{{common},ArmorItems:[{{}},{{}},{{}},{helmet}]}}"
         for dx, dz in [(-1, 4), (1, 4), (0, 5)]],
       f"summon minecraft:husk {rx} {Y} {sz + 6} {{{common},HandItems:[{{}},{{id:\"minecraft:shield\",count:1}}]}}",
       f"summon minecraft:vindicator {rx} {Y} {sz + 7} {{Tags:[\"lwt.foe\"],PersistenceRequired:1b,HandDropChances:[0f,0f],"
       f"CustomName:'{{\"text\":\"Range Captain\",\"color\":\"red\"}}',HandItems:[{{id:\"minecraft:iron_axe\",count:1}},{{}}],"
       f"attributes:[{{id:\"minecraft:generic.max_health\",base:40d}},{{id:\"minecraft:generic.follow_range\",base:96d}}],Health:40f}}",
       *[f"summon minecraft:phantom {rx + dx} {Y + 14} {sz + 10} {{{common_air},active_effects:[{{id:\"minecraft:fire_resistance\",amplifier:0b,duration:-1,show_particles:0b}}]}}"
         for dx in (-3, 3)],
       f"playsound minecraft:event.raid.horn master @a[x={rx},y={Y},z={rz},distance=..80] {rx} {Y} {rz} 3 1.2")
    fn("range/tick",
       "# Foes that reach the Range Keeper's courtyard count as leaked and vanish; strays are removed.",
       f"execute as @e[tag=lwt.foe,x={rx - 4},y={Y - 2},z={rz + 31},dx=8,dy=8,dz=10] at @s run function lwtower:range/leak",
       "# Foes that dawdle at the lane start for 15 s are nudged 10 blocks down the lane (vanilla pathing to a far",
       "# target sometimes gives up); the lane is walled, so this never puts them anywhere unfair.",
       f"scoreboard players add @e[tag=lwt.foe,x={lane_x1},y={Y - 2},z={z1 + 1},dx=4,dy=6,dz=12] lwt.life 1",
       f"execute as @e[tag=lwt.foe,scores={{lwt.life=15..}}] at @s run tp @s ~ ~ ~10",
       f"scoreboard players set @e[tag=lwt.foe,scores={{lwt.life=15..}}] lwt.life 0",
       f"execute as @e[tag=lwt.foe] unless entity @s[x={x1 - 20},y={Y - 20},z={z1 - 20},dx={x2 - x1 + 40},dy=80,dz={z2 - z1 + 40}] run kill @s",
       f"tag @a remove lwt.inrange",
       f"tag @a[x={x1 - 10},y={Y - 10},z={z1 - 10},dx={x2 - x1 + 20},dy=60,dz={z2 - z1 + 20}] add lwt.inrange",
       "execute store result score #rfoes lwt.data if entity @e[tag=lwt.foe]",
       "bossbar set lwtower:range players @a[tag=lwt.inrange]",
       "bossbar set lwtower:range name " + tj([{"text": "Tower Range  ", "color": "aqua"}, {"text": "foes ", "color": "gray"}, sc("#rfoes", "lwt.data"),
                                               {"text": "   leaked ", "color": "gray"}, sc("#rleak", "lwt.data", "red"),
                                               {"text": "   towers ", "color": "gray"}, sc("#towers", "lwt.data")]),
       "execute if entity @a[tag=lwt.inrange] run bossbar set lwtower:range visible true",
       "execute unless entity @a[tag=lwt.inrange] run bossbar set lwtower:range visible false")
    fn("range/leak",
       "scoreboard players add #rleak lwt.data 1",
       "particle minecraft:explosion ~ ~1 ~ 0 0 0 0 1",
       "tp @s ~ -200 ~",
       "kill @s")
    fn("range/clear_request", "function lwtower:range/clear", say("@s", PREFIX, "Range cleared."))
    fn("range/clear",
       "execute as @e[tag=lwt.foe] run tp @s ~ -200 ~",
       "kill @e[tag=lwt.foe]",
       "scoreboard players set #rleak lwt.data 0")
    fn("range/reset_request",
       f"execute as @e[type=minecraft:marker,tag=lwt.tower,x={x1},y={Y - 5},z={z1},dx={x2 - x1},dy=20,dz={z2 - z1}] at @s run function lwtower:tower/remove",
       say("@s", PREFIX, "Range towers removed."))
    fn("range/goto",
       f"execute unless score #rbuilt lwt.data matches 1 run return run " + say("@s", PREFIX, {"text": "The range is not built yet. An operator runs /function lwtower:setup", "color": "red"}),
       f"tp @s {ex + 1}.5 {Y} {ez}.5 facing {rx} {Y} {rz}",
       say("@s", PREFIX, "Welcome to the tower test range. Building is free here. ", click("[Help]", "/trigger lwt.act set 6", "aqua")))
    fn("range/back",
       "tp @s 0 65 26 facing 0 65 0",
       say("@s", PREFIX, "Back at the Hall of Beginnings."))


# ================================================================ admin, tests, uninstall
def gen_admin():
    fn("admin/free_on", "scoreboard players set #free lwt.data 1", "say [lwtower] building is now free everywhere")
    fn("admin/free_off", "scoreboard players set #free lwt.data 0", "say [lwtower] building costs Marks again (except in the test range)")
    fn("admin/me", "tag @s add lwt.admin", say("@s", PREFIX, "You can now sell any tower."))
    fn("admin/remove_all",
       "execute as @e[type=minecraft:marker,tag=lwt.tower] at @s run function lwtower:tower/remove",
       "say [lwtower] all towers removed")
    fn("uninstall",
       "function lwtower:admin/remove_all",
       "kill @e[tag=lwt.rdeco]", "kill @e[tag=lwt.rpad]", "kill @e[tag=lwt.trap]", "kill @e[tag=lwt.trapfx]",
       "function lwtower:range/clear",
       "bossbar remove lwtower:range",
       *[f"scoreboard objectives remove {o}" for o in ["lwt.data", "lwt.tmp", "lwt.type", "lwt.lvl", "lwt.cd", "lwt.hp", "lwt.maxhp",
                                                       "lwt.id", "lwt.owner", "lwt.spent", "lwt.pid", "lwt.near", "lwt.trapcd",
                                                       "lwt.repcd", "lwt.life", "lwt.build", "lwt.act"]],
       "say [lwtower] uninstalled; now run /datapack disable \"file/livingworld_towers\"")

    # Server-console test hooks (used by tests/towers/tower_test.py). A "buyer" is an armor stand standing in for
    # a player, so purchase rules can be checked on a dedicated server without clients.
    fn("test/buyer",
       "kill @e[tag=lwt.buyer]",
       "$summon minecraft:armor_stand $(x) $(y) $(z) {Tags:[\"lwt.buyer\"],Invisible:1b,NoGravity:1b,Invulnerable:1b}",
       "$scoreboard players set @e[tag=lwt.buyer] lwd.marks $(marks)",
       "execute as @e[tag=lwt.buyer] run function lwtower:player/assign")
    fn("test/build", "$scoreboard players set @e[tag=lwt.buyer] lwt.build $(type)",
       "execute as @e[tag=lwt.buyer] at @s run function lwtower:act/build")
    fn("test/act", "$scoreboard players set @e[tag=lwt.buyer] lwt.act $(act)",
       "execute as @e[tag=lwt.buyer] at @s run function lwtower:act/dispatch")
    fn("test/act_in_trial",
       "# Runs an action as if a demo trial were in the given phase, then restores idle, all in one tick so the",
       "# demo pack's own trial logic never sees the fake state.",
       "scoreboard players set #trial lwd.data 1",
       "$scoreboard players set #phase lwd.data $(phase)",
       "$scoreboard players set @e[tag=lwt.buyer] lwt.act $(act)",
       "execute as @e[tag=lwt.buyer] at @s run function lwtower:act/dispatch",
       "scoreboard players set #trial lwd.data 0",
       "scoreboard players set #phase lwd.data 0")
    fn("test/foes", "execute as @e[tag=lwt.foe] at @s run say foe still alive here")
    fn("test/report",
       "execute store result score #rfoes lwt.data if entity @e[tag=lwt.foe]",
       "execute store result score #towers lwt.data if entity @e[type=minecraft:marker,tag=lwt.tower]",
       "execute store result score #t1 lwt.tmp if entity @e[type=minecraft:marker,tag=lwt.tower,scores={lwt.type=1}]",
       "execute store result score #off lwt.tmp if entity @e[type=minecraft:marker,tag=lwt.tower,tag=lwt.off]",
       "execute store result score #heads lwt.tmp if entity @e[type=minecraft:item_display,tag=lwt.head]",
       "execute store result score #traps lwt.tmp if entity @e[type=minecraft:marker,tag=lwt.trap]")


def gen_tags():
    files[f"data/{NS}/tags/entity_type/elite.json"] = [json.dumps({"values": [
        "minecraft:vindicator", "minecraft:ravager", "minecraft:evoker", "minecraft:illusioner", "minecraft:piglin_brute",
        "minecraft:wither_skeleton", "minecraft:husk"]}, indent=2)]
    files[f"data/{NS}/tags/entity_type/flying.json"] = [json.dumps({"values": [
        "minecraft:phantom", "minecraft:vex", "minecraft:blaze", "minecraft:ghast", "minecraft:breeze", "minecraft:bee"]}, indent=2)]
    files[f"data/{NS}/tags/block/see_through.json"] = [json.dumps({"values": [
        "minecraft:air", "minecraft:cave_air", "minecraft:short_grass", "minecraft:tall_grass", "minecraft:light",
        "#minecraft:flowers", "#minecraft:impermeable", "minecraft:glass_pane", "#minecraft:fences", "#minecraft:walls",
        "minecraft:iron_bars", "minecraft:chain", "minecraft:lantern", "minecraft:soul_lantern", "minecraft:cobweb"]}, indent=2)]
    files[f"data/{NS}/tags/entity_type/displays.json"] = [json.dumps({"values": [
        "minecraft:item_display", "minecraft:block_display", "minecraft:text_display"]}, indent=2)]


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "pack/datapacks/livingworld_towers"
    gen_core()
    gen_towers()
    gen_actions()
    gen_ui()
    gen_range()
    gen_admin()
    gen_tags()
    if out.exists():
        shutil.rmtree(out)
    for rel, lines in files.items():
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "pack.mcmeta").write_text(json.dumps({"pack": {"pack_format": 48, "description":
                                                          "Living World siege towers prototype (MC 1.21.1)"}}, indent=2) + "\n")
    print(f"wrote {len(files)} files to {out}")


if __name__ == "__main__":
    main()
