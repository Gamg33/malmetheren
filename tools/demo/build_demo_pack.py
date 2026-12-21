#!/usr/bin/env python3
"""Generate the Hall of Beginnings demo datapack (vanilla Minecraft 1.21.1, pack_format 48).

This is a playable PROTOTYPE for feel-testing onboarding today. It is not the canonical
implementation: the real class system (PR #1, Iron's Spells adapter), economy and siege
(PR #3) live in the `livingworld` mod. Everything here uses vanilla commands only, so the
pack runs in any 1.21.1 world, modded or not.

Usage: python3 tools/demo/build_demo_pack.py [output_dir]
Default output: pack/datapacks/livingworld_demo
"""
import json
import shutil
import sys
from pathlib import Path

NS = "lwdemo"
DATA_VERSION = 2  # bump + add a migration in migrate() when scoreboards/state change shape

# ---------------------------------------------------------------- layout constants
FLOOR = 64           # floor block layer = grass level of the demo flat preset (bedrock, 124 stone, 3 dirt, grass)
Y = FLOOR + 1        # standing level. Kept above y=40 so superflat slime-chunk spawning cannot happen.
HALL = dict(x1=-16, x2=16, z1=-30, z2=30, top=Y + 12)
SPAWN = (0, Y, 26)
PEDESTAL = (0, Y, 0)
ALTAR = (0, Y, -110)
ARMORY_ZONE = (-16, -29, -4, -16)    # x1 z1 x2 z2 (inclusive)
EXCHANGE_ZONE = (4, -29, 16, -16)
START_MARKS = 100
BUILD_TICKS = 600    # trial build phase before wave 1 and between waves (30 s; all-ready skips to 3 s)
RESPEC_PRICE = 25
# Tower pads around the Threshold altar (x, z): two per lane (west, east, north). Read by the towers pack.
PADS = [(ALTAR[0] - 10, ALTAR[2] - 4), (ALTAR[0] - 10, ALTAR[2] + 4), (ALTAR[0] + 10, ALTAR[2] - 4),
        (ALTAR[0] + 10, ALTAR[2] + 4), (ALTAR[0] - 5, ALTAR[2] - 15), (ALTAR[0] + 5, ALTAR[2] - 15)]

files: dict[str, list[str]] = {}


def fn(name: str, *lines: str) -> None:
    files.setdefault(f"data/{NS}/function/{name}.mcfunction", []).extend(lines)


def tj(obj) -> str:
    """Compact JSON text component for a command argument."""
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def snbt_str(obj) -> str:
    """JSON text component wrapped as a single-quoted SNBT string."""
    s = tj(obj).replace("\\", "\\\\").replace("'", "\\'")
    return f"'{s}'"


def say(target: str, *parts) -> str:
    return f"tellraw {target} {tj(['', *parts])}"


def click(text, cmd, color="green", hover=None):
    c = {"text": text, "color": color, "clickEvent": {"action": "run_command", "value": cmd}}
    if hover:
        c["hoverEvent"] = {"action": "show_text", "contents": hover}
    return c


PREFIX = {"text": "[Hall] ", "color": "gold"}


def sign(x, y, z, facing, lines, cmd=None, wood="spruce", glow=False):
    msgs = []
    for i in range(4):
        t = lines[i] if i < len(lines) else ""
        comp = t if isinstance(t, dict) else {"text": t}
        if i == 0 and cmd:
            comp = dict(comp, clickEvent={"action": "run_command", "value": cmd})
        msgs.append(snbt_str(comp))
    g = ",has_glowing_text:1b" if glow else ""
    return (f"setblock {x} {y} {z} minecraft:{wood}_wall_sign[facing={facing}]"
            f"{{is_waxed:1b,front_text:{{messages:[{','.join(msgs)}]{g}}}}} replace")


def text_display(x, y, z, text, scale=1.5, tag="lwd.deco"):
    return (f"summon minecraft:text_display {x} {y} {z} {{Tags:[\"{tag}\"],billboard:\"center\",alignment:\"center\","
            f"text:{snbt_str(text)},background:1073741824,"
            f"transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],"
            f"translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f]}}}}")


# ---------------------------------------------------------------- data: classes
# id, name, text color, banner color, role, ability, ability text, cooldown s, passive, display
CLASSES = [
    ("fighter", "Fighter", "red", "red", "Frontline", "Second Wind",
     "Heal 3 hearts and gain Resistance for 5 s.", 20, ("generic.armor", 2, "add_value"),
     dict(chest="iron_chestplate", head="iron_helmet", main="iron_sword", off="shield")),
    ("wizard", "Wizard", "blue", "blue", "Ranged control", "Frost Nova",
     "Freeze enemies within 6 blocks: 5 damage and heavy slow.", 10, None,
     dict(chest=("leather_chestplate", 3361970), head=("leather_helmet", 3361970), main="blaze_rod")),
    ("cleric", "Cleric", "yellow", "white", "Healer", "Ward Circle",
     "Heal allies within 8 blocks; undead nearby are seared.", 20, ("generic.max_health", 2, "add_value"),
     dict(chest="golden_chestplate", head="golden_helmet", main="mace")),
    ("rogue", "Rogue", "gray", "gray", "Scout and burst", "Smoke Step",
     "Vanish for 4 s with a burst of speed; enemies nearby are blinded.", 15,
     ("generic.attack_speed", 0.15, "add_multiplied_base"),
     dict(chest=("leather_chestplate", 1908001), head=("leather_helmet", 1908001), main="iron_sword", off="iron_sword")),
    ("barbarian", "Barbarian", "gold", "orange", "Bruiser", "Rage",
     "Strength and Resistance for 8 s.", 25, ("generic.max_health", 6, "add_value"),
     dict(chest="chainmail_chestplate", main="iron_axe")),
    ("bard", "Bard", "light_purple", "magenta", "Support", "Rally Song",
     "Allies within 10 blocks gain Speed, Haste and Strength for 10 s.", 25, None,
     dict(chest=("leather_chestplate", 13061821), main="goat_horn")),
    ("druid", "Druid", "dark_green", "green", "Nature control", "Entangle",
     "Root enemies within 6 blocks; allies regenerate.", 15, ("generic.max_health", 2, "add_value"),
     dict(chest=("leather_chestplate", 6192150), main="oak_sapling")),
    ("monk", "Monk", "aqua", "brown", "Mobility", "Flurry",
     "Strike enemies within 3.5 blocks for 4 damage and dash away fast.", 8,
     ("generic.movement_speed", 0.1, "add_multiplied_base"),
     dict(chest=("leather_chestplate", 8606770), main="bamboo")),
    ("paladin", "Paladin", "white", "yellow", "Tank and support", "Sacred Aura",
     "Allies within 8 blocks gain Resistance; undead nearby take 6 damage.", 20,
     ("generic.max_health", 4, "add_value"),
     dict(chest="iron_chestplate", head="golden_helmet", main="iron_sword", off="shield")),
    ("ranger", "Ranger", "green", "lime", "Ranged scout", "Mark Quarry",
     "The nearest enemy within 24 blocks glows, is slowed and takes 4 damage.", 10,
     ("generic.movement_speed", 0.05, "add_multiplied_base"),
     dict(chest=("leather_chestplate", 5470243), main="bow")),
    ("sorcerer", "Sorcerer", "dark_purple", "purple", "Burst caster", "Flame Burst",
     "Ignite enemies within 5 blocks for 6 damage.", 12, None,
     dict(chest=("leather_chestplate", 8339378), main="fire_charge")),
    ("warlock", "Warlock", "dark_gray", "black", "Sustained magic", "Eldritch Siphon",
     "Drain the nearest enemy within 12 blocks: 5 damage, Wither, and you heal.", 8, None,
     dict(chest=("leather_chestplate", 1973019), main="ender_eye")),
]
assert len(CLASSES) == 12

# ---------------------------------------------------------------- data: shops
# id, label, price, give commands (relative to @s), zone
ARMORY = [
    (1, "Iron Sword", 25, ["give @s minecraft:iron_sword"]),
    (2, "Iron Axe", 30, ["give @s minecraft:iron_axe"]),
    (3, "Bow + 24 Arrows", 30, ["give @s minecraft:bow", "give @s minecraft:arrow 24"]),
    (4, "Crossbow + 16 Arrows", 35, ["give @s minecraft:crossbow", "give @s minecraft:arrow 16"]),
    (5, "Shield", 15, ["give @s minecraft:shield"]),
    (6, "Mace", 60, ["give @s minecraft:mace"]),
    (7, "Stone Sword (budget)", 8, ["give @s minecraft:stone_sword"]),
    (8, "24 Arrows", 6, ["give @s minecraft:arrow 24"]),
    (11, "Chainmail Set (4 pieces)", 30, ["give @s minecraft:chainmail_helmet", "give @s minecraft:chainmail_chestplate",
                                          "give @s minecraft:chainmail_leggings", "give @s minecraft:chainmail_boots"]),
    (12, "Iron Chestplate", 25, ["give @s minecraft:iron_chestplate"]),
    (13, "Iron Helmet", 12, ["give @s minecraft:iron_helmet"]),
    (14, "Iron Leggings", 20, ["give @s minecraft:iron_leggings"]),
    (15, "Iron Boots", 10, ["give @s minecraft:iron_boots"]),
    (16, "8 Bread", 5, ["give @s minecraft:bread 8"]),
    (17, "16 Torches", 3, ["give @s minecraft:torch 16"]),
    (18, "Stone Tool Set", 8, ["give @s minecraft:stone_pickaxe", "give @s minecraft:stone_shovel", "give @s minecraft:stone_axe"]),
]
ARMORY_WEAPONS = [1, 2, 3, 4, 5, 6, 7, 8]
ARMORY_GEAR = [11, 12, 13, 14, 15, 16, 17, 18]
EXCHANGE_BUY = [
    (21, "16 Coal", 8, ["give @s minecraft:coal 16"]),
    (22, "4 Iron Ingots", 14, ["give @s minecraft:iron_ingot 4"]),
    (23, "8 Copper Ingots", 6, ["give @s minecraft:copper_ingot 8"]),
    (24, "2 Gold Ingots", 12, ["give @s minecraft:gold_ingot 2"]),
    (25, "8 Redstone", 10, ["give @s minecraft:redstone 8"]),
    (26, "8 Lapis Lazuli", 10, ["give @s minecraft:lapis_lazuli 8"]),
    (27, "1 Diamond", 40, ["give @s minecraft:diamond 1"]),
    (28, "64 Stone", 6, ["give @s minecraft:stone 64"]),
    (29, "16 Oak Logs", 6, ["give @s minecraft:oak_log 16"]),
]
# id, label, item (or #tag), count, payout
EXCHANGE_SELL = [
    (1, "Wheat", "minecraft:wheat", 16, 6),
    (2, "Logs (any)", "#minecraft:logs", 16, 5),
    (3, "Rotten Flesh", "minecraft:rotten_flesh", 8, 3),
    (4, "Bones", "minecraft:bone", 8, 4),
    (5, "String", "minecraft:string", 8, 4),
    (6, "Gunpowder", "minecraft:gunpowder", 4, 5),
    (7, "Cobblestone", "minecraft:cobblestone", 64, 4),
    (8, "Arrows", "minecraft:arrow", 16, 2),
]

# ---------------------------------------------------------------- data: quests
# n, title, objective text, marks reward
QUESTS = [
    (1, "A Calling", "Choose your class at one of the twelve shrines.", 10),
    (2, "Arm Yourself", "Buy something at the Armory.", 5),
    (3, "Honest Work", "Sell goods at the Exchange (wheat from the Common Field works).", 10),
    (4, "Fair Trade", "Buy a resource at the Exchange instead of mining it.", 5),
    (5, "Prove Yourself", "Slay 5 hostile creatures.", 15),
    (6, "The Banner Bearer", "Carry the Banner of Beginnings to the Threshold altar, north up the road.", 20),
    (7, "Hold the Line", "Win the Trial of the Banner at the Threshold.", 50),
]

KILL_OBJS = [("zombie", 2), ("husk", 2), ("drowned", 2), ("skeleton", 2), ("stray", 2), ("spider", 2),
             ("creeper", 3), ("vindicator", 4), ("pillager", 3), ("witch", 3)]

HOSTILES = ["zombie", "husk", "drowned", "zombie_villager", "skeleton", "stray", "bogged", "wither_skeleton",
            "spider", "cave_spider", "creeper", "witch", "vindicator", "pillager", "evoker", "illusioner",
            "ravager", "vex", "slime", "magma_cube", "phantom", "silverfish", "endermite", "blaze", "breeze",
            "guardian", "elder_guardian", "hoglin", "zoglin", "piglin_brute", "ghast", "shulker"]
UNDEAD = ["zombie", "husk", "drowned", "zombie_villager", "skeleton", "stray", "bogged", "wither_skeleton",
          "phantom", "zoglin", "zombie_horse", "skeleton_horse", "zombified_piglin", "wither"]

FRIENDLY = ["player", "villager", "wandering_trader", "iron_golem", "snow_golem", "allay", "armor_stand", "item",
            "experience_orb", "item_frame", "glow_item_frame", "painting", "marker", "text_display", "block_display",
            "item_display", "interaction", "arrow", "spectral_arrow", "trident", "firework_rocket", "potion",
            "experience_bottle", "snowball", "egg", "ender_pearl", "fishing_bobber", "lightning_bolt", "area_effect_cloud",
            "falling_block", "tnt", "boat", "chest_boat", "minecart", "leash_knot", "end_crystal",
            "cat", "wolf", "horse", "donkey", "mule", "llama", "trader_llama", "parrot", "axolotl", "fox", "cow", "mooshroom",
            "pig", "sheep", "chicken", "rabbit", "bee", "goat", "frog", "tadpole", "camel", "sniffer", "armadillo", "turtle",
            "ocelot", "panda", "polar_bear", "strider", "dolphin", "squid", "glow_squid", "cod", "salmon", "pufferfish",
            "tropical_fish", "bat", "skeleton_horse", "zombie_horse"]
FLAG_PRED = "*[minecraft:custom_data={lwd_flag:1b}]"
FLAG_ITEM = ("minecraft:white_banner[minecraft:custom_data={lwd_flag:1b},"
             "minecraft:item_name='{\"text\":\"Banner of Beginnings\",\"color\":\"gold\"}',"
             "minecraft:rarity=\"epic\","
             "minecraft:banner_patterns=[{pattern:\"minecraft:cross\",color:\"red\"},"
             "{pattern:\"minecraft:border\",color:\"yellow\"}],"
             "minecraft:lore=['{\"text\":\"Carry it to the Threshold altar.\",\"color\":\"gray\"}']]")
FLAG_BLOCK_NBT = ('{patterns:[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],'
                  'CustomName:\'{"text":"Banner of Beginnings"}\'}')
SIGIL_PRED = "minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b}]"


def in_box(sel_extra: str, box) -> str:
    x1, z1, x2, z2 = box
    return f"@s[x={x1},y={FLOOR - 3},z={z1},dx={x2 - x1},dy=20,dz={z2 - z1}{sel_extra}]"


HALL_BOX = (HALL["x1"] - 1, HALL["z1"] - 1, HALL["x2"] + 1, HALL["z2"] + 1)


# ================================================================ load / migrate / tick
def gen_core():
    objs = [
        ("lwd.data", "dummy"), ("lwd.marks", "dummy", {"text": "Marks", "color": "gold"}),
        ("lwd.class", "dummy"), ("lwd.respecs", "dummy"), ("lwd.cd", "dummy"), ("lwd.tmp", "dummy"),
        ("lwd.kills", "dummy"), ("lwd.crate_ok", "dummy"), ("lwd.trials", "dummy"),
        ("lwd.used", "minecraft.used:minecraft.carrot_on_a_stick"),
        ("lwd.deaths", "deathCount"), ("lwd.alive", "minecraft.custom:minecraft.time_since_death"), ("lwd.dead", "dummy"), ("lwd.leave", "minecraft.custom:minecraft.leave_game"),
        ("lwd.menu", "trigger"), ("lwd.buy", "trigger"), ("lwd.sell", "trigger"), ("lwd.pick", "trigger"),
        ("lwd.flag", "trigger"), ("lwd.trial", "trigger"), ("lwd.crate", "trigger"),
    ] + [(f"lwd.q{n}", "dummy") for n, *_ in QUESTS] + [
        (f"lwd.k_{m}", f"minecraft.killed:minecraft.{m}") for m, _ in KILL_OBJS]
    lines = []
    for o in objs:
        disp = f" {tj(o[2])}" if len(o) > 2 else ""
        lines.append(f"scoreboard objectives add {o[0]} {o[1]}{disp}")
    fn("load", "# Runs on every /reload and server start. Idempotent.", *lines,
       "scoreboard objectives setdisplay sidebar lwd.marks",
       "execute unless score #version lwd.data matches 1.. run function lwdemo:migrate/fresh",
       "function lwdemo:migrate/run",
       "bossbar add lwdemo:ward {\"text\":\"Banner Ward\",\"color\":\"gold\"}",
       "bossbar set lwdemo:ward max 20",
       "bossbar set lwdemo:ward color yellow",
       f"tellraw @a[tag=lwd.admin] {tj([PREFIX, 'Living World demo pack loaded (data v', {'score': {'name': '#version', 'objective': 'lwd.data'}}, ').'])}")
    fn("migrate/fresh",
       "# First install: initialise global state records.",
       f"scoreboard players set #version lwd.data {DATA_VERSION}",
       "scoreboard players set #flag lwd.data 0",
       "scoreboard players set #ambush lwd.data 0",
       "scoreboard players set #trial lwd.data 0",
       "scoreboard players set #wave lwd.data 0",
       "scoreboard players set #ward lwd.data 20",
       "scoreboard players set #cool lwd.data 0",
       "scoreboard players set #phase lwd.data 0",
       "scoreboard players set #idle lwd.data 0",
       "scoreboard players set #built lwd.data 0")
    fn("migrate/run",
       "# Explicit, ordered migrations. Each step upgrades #version by exactly one.",
       f"# Current data version: {DATA_VERSION}. Add 'execute if score #version lwd.data matches N run function lwdemo:migrate/vN_to_vN+1' here.",
       "execute if score #version lwd.data matches 1 run function lwdemo:migrate/v1_to_v2",
       f"execute if score #version lwd.data matches {DATA_VERSION + 1}.. run tellraw @a {tj([PREFIX, {'text': 'Demo data is newer than this pack. Do not downgrade; restore a backup instead.', 'color': 'red'}])}")
    fn("migrate/v1_to_v2",
       "# v2 adds the trial build phase (#phase: 0 idle, 1 build, 2 wave). A trial running during the upgrade is ended safely.",
       "scoreboard players set #phase lwd.data 0",
       "execute if score #trial lwd.data matches 1 run function lwdemo:trial/end_common",
       "scoreboard players set #version lwd.data 2",
       "tellraw @a[tag=lwd.admin] {\"text\":\"[Hall] Demo data migrated v1 -> v2\",\"color\":\"gold\"}")
    files["data/minecraft/tags/function/load.json"] = [json.dumps({"values": [f"{NS}:load"]})]
    files["data/minecraft/tags/function/tick.json"] = [json.dumps({"values": [f"{NS}:tick"]})]

    fn("tick",
       "scoreboard players add #t lwd.data 1",
       "execute as @a[tag=!lwd.joined] run function lwdemo:player/first_join",
       "execute as @a[scores={lwd.leave=1..}] run function lwdemo:player/rejoin",
       "scoreboard players enable @a lwd.menu", "scoreboard players enable @a lwd.buy",
       "scoreboard players enable @a lwd.sell", "scoreboard players enable @a lwd.pick",
       "scoreboard players enable @a lwd.flag", "scoreboard players enable @a lwd.trial",
       "scoreboard players enable @a lwd.crate",
       "execute as @a[scores={lwd.menu=1..}] at @s run function lwdemo:menu/dispatch",
       "execute as @a[scores={lwd.buy=1..}] at @s run function lwdemo:shop/buy_dispatch",
       "execute as @a[scores={lwd.sell=1..}] at @s run function lwdemo:shop/sell_dispatch",
       "execute as @a[scores={lwd.pick=1..}] at @s run function lwdemo:class/pick_dispatch",
       "execute as @a[scores={lwd.flag=1..}] at @s run function lwdemo:flag/request",
       "execute as @a[scores={lwd.trial=1..}] at @s run function lwdemo:trial/request",
       "execute as @a[scores={lwd.crate=1..}] run function lwdemo:trial/crate_dispatch",
       "scoreboard players remove @a[scores={lwd.cd=1..}] lwd.cd 1",
       "execute as @a[scores={lwd.used=1..}] at @s run function lwdemo:class/use_sigil",
       "execute as @a[scores={lwd.deaths=1..}] at @s run function lwdemo:player/died",
       "# time_since_death only counts while alive, so this fires after the respawn, not on the corpse.",
       "execute as @a[scores={lwd.dead=1,lwd.alive=1..}] run function lwdemo:player/respawned",
       "function lwdemo:flag/tick",
       "execute if score #trial lwd.data matches 1 run function lwdemo:trial/tick",
       "function lwdemo:quest/kills",
       "execute if score #built lwd.data matches 1 run function lwdemo:player/zones",
       "scoreboard players operation #m20 lwd.tmp = #t lwd.data",
       "scoreboard players set #20 lwd.data 20",
       "scoreboard players operation #m20 lwd.tmp %= #20 lwd.data",
       "execute if score #m20 lwd.tmp matches 0 if score #built lwd.data matches 1 run function lwdemo:map/sweep")
    x1, z1, x2, z2 = HALL_BOX
    box = f"x={x1},y={FLOOR - 3},z={z1},dx={x2 - x1},dy=20,dz={z2 - z1}"
    fn("player/zones",
       "# Inside the hall players are in adventure mode (look, click, no griefing); outside survival.",
       f"execute as @a[gamemode=survival,{box}] run gamemode adventure @s",
       f"execute as @a[gamemode=adventure] unless entity @s[{box}] run gamemode survival @s")
    fn("player/first_join",
       "tag @s add lwd.joined",
       f"scoreboard players set @s lwd.marks {START_MARKS}",
       "scoreboard players set @s lwd.class 0",
       "scoreboard players set @s lwd.respecs 0",
       "scoreboard players set @s lwd.cd 0",
       *[f"scoreboard players set @s lwd.q{n} 0" for n, *_ in QUESTS],
       "scoreboard players set @s lwd.kills 0",
       "scoreboard players set @s lwd.crate_ok 0",
       "execute if score #built lwd.data matches 1 run tp @s {} {} {} facing {} {} {}".format(*SPAWN, *PEDESTAL),
       "advancement grant @s only lwdemo:root",
       "title @s times 10 60 20",
       f"title @s subtitle {tj({'text': 'Choose a calling. Arm yourself. Raise the banner.', 'color': 'gray'})}",
       f"title @s title {tj({'text': 'Hall of Beginnings', 'color': 'gold', 'bold': True})}",
       "function lwdemo:menu/help")
    fn("player/respawned",
       "# The vanilla respawn search puts players on the hall roof (top block at spawn). Bring them inside,",
       "# unless they set their own bed or anchor spawn.",
       "scoreboard players set @s lwd.dead 0",
       "execute unless data entity @s SpawnX if score #built lwd.data matches 1 run tp @s {} {} {} facing {} {} {}".format(*SPAWN, *PEDESTAL))
    fn("player/rejoin",
       "scoreboard players set @s lwd.leave 0",
       say("@s", PREFIX, "Welcome back. Your class, Marks and quests are kept. ",
           click("[Journal]", "/trigger lwd.menu set 2")))
    fn("player/died",
       "scoreboard players set @s lwd.deaths 0",
       "# A score, not a tag: entity tags do not survive the respawn.",
       "scoreboard players set @s lwd.dead 1",
       "scoreboard players set @s lwd.alive 0",
       "# keepInventory may be on: the banner still falls where its bearer fell.",
       f"execute if items entity @s container.* {FLAG_PRED} run function lwdemo:flag/drop_from_dead",
       f"execute if items entity @s armor.head {FLAG_PRED} run function lwdemo:flag/drop_from_dead",
       f"execute if items entity @s weapon.offhand {FLAG_PRED} run function lwdemo:flag/drop_from_dead")


# ================================================================ menus / help / journal
def gen_menus():
    fn("menu/dispatch",
       "execute if score @s lwd.menu matches 1 run function lwdemo:menu/help",
       "execute if score @s lwd.menu matches 2 run function lwdemo:menu/journal",
       "execute if score @s lwd.menu matches 3 run function lwdemo:menu/balance",
       "execute if score @s lwd.menu matches 4 run function lwdemo:class/respec",
       "execute if score @s lwd.menu matches 5 run function lwdemo:menu/classes",
       "execute if score @s lwd.menu matches 10 run function lwdemo:shop/menu_weapons",
       "execute if score @s lwd.menu matches 11 run function lwdemo:shop/menu_gear",
       "execute if score @s lwd.menu matches 20 run function lwdemo:shop/menu_buy",
       "execute if score @s lwd.menu matches 21 run function lwdemo:shop/menu_sell",
       "scoreboard players set @s lwd.menu 0")
    fn("menu/help",
       say("@s", {"text": "\n=== Hall of Beginnings ===", "color": "gold", "bold": True}),
       say("@s", {"text": "1. ", "color": "gray"}, "Pick a class at a shrine along the walls (click its sign). Free; your first change is free too."),
       say("@s", {"text": "2. ", "color": "gray"}, f"You start with {START_MARKS} Marks. Spend them at the Armory (north-west)."),
       say("@s", {"text": "3. ", "color": "gray"}, "No need to mine for everything: sell crops, logs and mob drops at the Exchange (north-east) and buy coal, iron or diamonds."),
       say("@s", {"text": "4. ", "color": "gray"}, "When the party is ready, one of you raises the Banner in the centre and carries it north to the Threshold altar. That starts the campaign."),
       say("@s", {"text": "Class ability: ", "color": "gray"}, "right-click your Sigil (works in your off hand)."),
       say("@s", click("[Journal] ", "/trigger lwd.menu set 2"), click("[Marks] ", "/trigger lwd.menu set 3", "gold"),
           click("[Classes]", "/trigger lwd.menu set 5", "aqua")))
    fn("menu/balance",
       say("@s", PREFIX, "You have ", {"score": {"name": "@s", "objective": "lwd.marks"}, "color": "gold"}, {"text": " Marks.", "color": "gold"}))
    lines = [say("@s", {"text": "\n=== Journal ===", "color": "gold", "bold": True})]
    for n, title, obj, reward in QUESTS:
        lines.append(f"execute if score @s lwd.q{n} matches 1 run " +
                     say("@s", {"text": " \u2714 ", "color": "green"}, {"text": title, "color": "dark_gray", "strikethrough": True}))
        lines.append(f"execute unless score @s lwd.q{n} matches 1 run " +
                     say("@s", {"text": " \u2022 ", "color": "yellow"}, {"text": title, "color": "white", "bold": True},
                         {"text": f" - {obj} ", "color": "gray"}, {"text": f"(+{reward} Marks)", "color": "gold"}))
    lines.append("execute unless score @s lwd.q5 matches 1 run " +
                 say("@s", {"text": "   Hostiles slain: ", "color": "gray"}, {"score": {"name": "@s", "objective": "lwd.kills"}}, "/5"))
    lines.append("execute if score @s lwd.crate_ok matches 1 run function lwdemo:trial/crate_offer")
    fn("menu/journal", *lines)
    lines = [say("@s", {"text": "\n=== The Twelve Callings ===", "color": "gold", "bold": True})]
    for i, (cid, name, color, _b, role, ab, abtxt, cd, passive, _d) in enumerate(CLASSES, 1):
        lines.append(say("@s", {"text": f"{name} ", "color": color, "bold": True}, {"text": f"({role}) ", "color": "gray"},
                         {"text": f"{ab}: ", "color": "white"}, {"text": f"{abtxt} {cd}s cooldown.", "color": "gray"}))
    fn("menu/classes", *lines)


# ================================================================ classes
def gen_classes():
    disp = [f"execute unless entity @s[x=-16,y={FLOOR - 3},z=-30,dx=32,dy=20,dz=60] run " +
            say("@s", PREFIX, {"text": "Choose your class at the shrines inside the Hall.", "color": "red"})]
    for i, c in enumerate(CLASSES, 1):
        disp.append(f"execute if score @s lwd.pick matches {i} if entity @s[x=-16,y={FLOOR - 3},z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/{c[0]}")
    disp.append("scoreboard players set @s lwd.pick 0")
    fn("class/pick_dispatch", *disp)
    ability = ["# Dispatch by class id."]
    for i, (cid, name, color, banner, role, ab, abtxt, cd, passive, d) in enumerate(CLASSES, 1):
        passive_cmd = []
        if passive:
            attr, val, op = passive
            passive_cmd = [f"attribute @s minecraft:{attr} modifier add lwdemo:class_passive {val} {op}"]
        sigil = (f"minecraft:carrot_on_a_stick[minecraft:custom_data={{lwd_sigil:1b}},"
                 f"minecraft:item_name='{{\"text\":\"{name} Sigil: {ab}\",\"color\":\"{color}\"}}',"
                 f"minecraft:lore=['{{\"text\":\"Right-click (main or off hand). {cd}s cooldown.\",\"color\":\"gray\"}}'],"
                 f"minecraft:unbreakable={{show_in_tooltip:false}},minecraft:enchantment_glint_override=true]")
        fn(f"class/pick/{cid}",
           "execute if score @s lwd.class matches 1.. run " + say("@s", PREFIX, "You already follow a calling. Use ",
                                                                   click("[Change Calling]", "/trigger lwd.menu set 4", "aqua"), " first."),
           "execute if score @s lwd.class matches 1.. run return 0",
           f"scoreboard players set @s lwd.class {i}",
           f"tag @s add lwd.c.{cid}",
           *passive_cmd,
           f"give @s {sigil}",
           "scoreboard players set @s lwd.cd 0",
           f"title @s title {tj({'text': name, 'color': color, 'bold': True})}",
           f"title @s subtitle {tj({'text': role, 'color': 'gray'})}",
           "playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 1.2",
           say("@a", PREFIX, {"selector": "@s"}, " has chosen the path of the ", {"text": name, "color": color, "bold": True}, "."),
           say("@s", PREFIX, f"Your Sigil grants {ab}: {abtxt}"),
           "execute unless score @s lwd.q1 matches 1 run function lwdemo:quest/complete/1")
        ability.append(f"execute if score @s lwd.class matches {i} run function lwdemo:class/ability/{cid}")
    fn("class/cast", *ability)
    fn("class/use_sigil",
       "scoreboard players set @s lwd.used 0",
       f"execute unless items entity @s weapon.mainhand {SIGIL_PRED} unless items entity @s weapon.offhand {SIGIL_PRED} run return 0",
       "execute if score @s lwd.class matches 0 run return 0",
       "execute if score @s lwd.cd matches 1.. run function lwdemo:class/on_cooldown",
       "execute if score @s lwd.cd matches 1.. run return 0",
       "function lwdemo:class/cast")
    fn("class/on_cooldown",
       "scoreboard players operation @s lwd.tmp = @s lwd.cd",
       "scoreboard players add @s lwd.tmp 19",
       "scoreboard players set #20 lwd.data 20",
       "scoreboard players operation @s lwd.tmp /= #20 lwd.data",
       f"title @s actionbar {tj(['', {'text': 'Recharging: ', 'color': 'gray'}, {'score': {'name': '@s', 'objective': 'lwd.tmp'}, 'color': 'yellow'}, {'text': 's', 'color': 'gray'}])}")
    fn("class/respec",
       "execute if score @s lwd.class matches 0 run " + say("@s", PREFIX, "You have no calling yet. Click a shrine sign to choose one."),
       "execute if score @s lwd.class matches 0 run return 0",
       f"execute if score @s lwd.respecs matches 1.. unless score @s lwd.marks matches {RESPEC_PRICE}.. run " +
       say("@s", PREFIX, {"text": f"Changing your calling again costs {RESPEC_PRICE} Marks.", "color": "red"}),
       f"execute if score @s lwd.respecs matches 1.. unless score @s lwd.marks matches {RESPEC_PRICE}.. run return 0",
       f"execute if score @s lwd.respecs matches 1.. run scoreboard players remove @s lwd.marks {RESPEC_PRICE}",
       "scoreboard players add @s lwd.respecs 1",
       "scoreboard players set @s lwd.class 0",
       *[f"tag @s remove lwd.c.{c[0]}" for c in CLASSES],
       *[f"attribute @s minecraft:{a} modifier remove lwdemo:class_passive" for a in
         sorted({c[8][0] for c in CLASSES if c[8]})],
       f"clear @s {SIGIL_PRED}",
       say("@s", PREFIX, "Your calling is cleared. Click any shrine to choose again. ",
           {"text": f"(Further changes cost {RESPEC_PRICE} Marks.)", "color": "gray"}))

    U = "#lwdemo:undead"
    # Any entity that is not on the friendly list counts as an enemy, so modded mobs are hit too.
    # Damage/effects on non-living entities simply fail.
    ENEMY = "type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper"

    def ab(cid, cd, *lines):
        fn(f"class/ability/{cid}", f"scoreboard players set @s lwd.cd {cd * 20}", *lines)

    cds = {c[0]: c[7] for c in CLASSES}
    ab("fighter", cds["fighter"], "effect give @s minecraft:instant_health 1 0 true",
       "effect give @s minecraft:resistance 5 0 true",
       "particle minecraft:totem_of_undying ~ ~1 ~ 0.4 0.6 0.4 0.2 30",
       "playsound minecraft:item.armor.equip_iron player @a ~ ~ ~ 1 0.8",
       f"title @s actionbar {tj({'text': 'Second Wind!', 'color': 'red'})}")
    ab("wizard", cds["wizard"],
       f"execute as @e[{ENEMY},distance=..6] run damage @s 5 minecraft:magic by @p",
       f"effect give @e[{ENEMY},distance=..6] minecraft:slowness 4 3 true",
       "particle minecraft:snowflake ~ ~1 ~ 3 0.5 3 0.05 200",
       "playsound minecraft:block.glass.break player @a ~ ~ ~ 1 0.6",
       f"title @s actionbar {tj({'text': 'Frost Nova!', 'color': 'aqua'})}")
    ab("cleric", cds["cleric"],
       "effect give @a[distance=..8] minecraft:instant_health 1 0 true",
       "effect give @a[distance=..8] minecraft:regeneration 5 0 true",
       f"execute as @e[type={U},distance=..6] run damage @s 6 minecraft:magic by @p",
       "particle minecraft:end_rod ~ ~0.2 ~ 4 0.2 4 0.02 120",
       "playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 1 1.2",
       f"title @s actionbar {tj({'text': 'Ward Circle!', 'color': 'yellow'})}")
    ab("rogue", cds["rogue"], "effect give @s minecraft:invisibility 4 0 true",
       "effect give @s minecraft:speed 4 1 true",
       f"effect give @e[{ENEMY},distance=..5] minecraft:blindness 3 0 true",
       "particle minecraft:large_smoke ~ ~1 ~ 1 1 1 0.02 80",
       "playsound minecraft:entity.ender_dragon.flap player @a ~ ~ ~ 0.6 1.6",
       f"title @s actionbar {tj({'text': 'Smoke Step!', 'color': 'gray'})}")
    ab("barbarian", cds["barbarian"], "effect give @s minecraft:strength 8 0 true",
       "effect give @s minecraft:resistance 8 0 true",
       "particle minecraft:angry_villager ~ ~1.5 ~ 0.5 0.5 0.5 0 12",
       "playsound minecraft:entity.ravager.roar player @a ~ ~ ~ 0.8 1.2",
       f"title @s actionbar {tj({'text': 'RAGE!', 'color': 'gold', 'bold': True})}")
    ab("bard", cds["bard"], "effect give @a[distance=..10] minecraft:speed 10 0 true",
       "effect give @a[distance=..10] minecraft:haste 10 0 true",
       "effect give @a[distance=..10] minecraft:strength 10 0 true",
       "particle minecraft:note ~ ~2 ~ 3 1 3 1 30",
       "playsound minecraft:item.goat_horn.sound.1 player @a ~ ~ ~ 1 1",
       f"title @s actionbar {tj({'text': 'Rally Song!', 'color': 'light_purple'})}")
    ab("druid", cds["druid"], f"effect give @e[{ENEMY},distance=..6] minecraft:slowness 4 5 true",
       f"effect give @e[{ENEMY},distance=..6] minecraft:weakness 4 0 true",
       "effect give @a[distance=..6] minecraft:regeneration 6 0 true",
       "particle minecraft:happy_villager ~ ~0.5 ~ 3 0.3 3 0 80",
       "playsound minecraft:block.azalea_leaves.break player @a ~ ~ ~ 1 0.6",
       f"title @s actionbar {tj({'text': 'Entangle!', 'color': 'dark_green'})}")
    ab("monk", cds["monk"], f"execute as @e[{ENEMY},distance=..3.5] run damage @s 4 minecraft:player_attack by @p",
       "effect give @s minecraft:speed 3 2 true",
       "effect give @s minecraft:jump_boost 3 1 true",
       "particle minecraft:sweep_attack ~ ~1 ~ 1.5 0.3 1.5 0 8",
       "playsound minecraft:entity.player.attack.sweep player @a ~ ~ ~ 1 1.3",
       f"title @s actionbar {tj({'text': 'Flurry!', 'color': 'aqua'})}")
    ab("paladin", cds["paladin"], "effect give @a[distance=..8] minecraft:resistance 6 0 true",
       f"execute as @e[type={U},distance=..5] run damage @s 6 minecraft:magic by @p",
       "particle minecraft:wax_off ~ ~1 ~ 4 1 4 0 80",
       "playsound minecraft:block.beacon.activate player @a ~ ~ ~ 1 1.4",
       f"title @s actionbar {tj({'text': 'Sacred Aura!', 'color': 'white'})}")
    fn("class/ability/ranger",
       f"execute unless entity @e[{ENEMY},distance=..24] run title @s actionbar {tj({'text': 'No quarry in range.', 'color': 'gray'})}",
       f"execute unless entity @e[{ENEMY},distance=..24] run return 0",
       f"scoreboard players set @s lwd.cd {cds['ranger'] * 20}",
       f"execute as @e[{ENEMY},distance=..24,sort=nearest,limit=1] at @s run function lwdemo:class/ability/ranger_hit",
       "playsound minecraft:entity.arrow.hit_player player @s ~ ~ ~ 1 0.8",
       f"title @s actionbar {tj({'text': 'Quarry marked!', 'color': 'green'})}")
    fn("class/ability/ranger_hit", "effect give @s minecraft:glowing 10 0 true",
       "effect give @s minecraft:slowness 5 1 true", "damage @s 4 minecraft:arrow by @p",
       "particle minecraft:crit ~ ~1 ~ 0.3 0.5 0.3 0.2 20")
    ab("sorcerer", cds["sorcerer"], f"execute as @e[{ENEMY},distance=..5] run damage @s 6 minecraft:magic by @p",
       f"execute as @e[{ENEMY},distance=..5] run data merge entity @s {{Fire:80s}}",
       "particle minecraft:flame ~ ~1 ~ 2.5 0.6 2.5 0.05 150",
       "playsound minecraft:item.firecharge.use player @a ~ ~ ~ 1 0.8",
       f"title @s actionbar {tj({'text': 'Flame Burst!', 'color': 'dark_purple'})}")
    fn("class/ability/warlock",
       f"execute unless entity @e[{ENEMY},distance=..12] run title @s actionbar {tj({'text': 'Nothing to siphon.', 'color': 'gray'})}",
       f"execute unless entity @e[{ENEMY},distance=..12] run return 0",
       f"scoreboard players set @s lwd.cd {cds['warlock'] * 20}",
       f"execute as @e[{ENEMY},distance=..12,sort=nearest,limit=1] at @s run function lwdemo:class/ability/warlock_hit",
       "effect give @s minecraft:regeneration 3 2 true",
       "playsound minecraft:entity.evoker.cast_spell player @a ~ ~ ~ 1 0.6",
       f"title @s actionbar {tj({'text': 'Eldritch Siphon!', 'color': 'dark_gray'})}")
    fn("class/ability/warlock_hit", "damage @s 5 minecraft:magic by @p",
       "effect give @s minecraft:wither 3 0 true",
       "particle minecraft:soul ~ ~1 ~ 0.3 0.5 0.3 0.05 25")


# ================================================================ shops / exchange
def gen_shops():
    by_id = {i: (label, price, cmds) for i, label, price, cmds in ARMORY + EXCHANGE_BUY}
    disp = []
    for i, (label, price, cmds) in sorted(by_id.items()):
        zone = ARMORY_ZONE if i < 20 else EXCHANGE_ZONE
        zname = "Armory" if i < 20 else "Exchange"
        quest = "2" if i < 20 else "4"
        disp.append(f"execute if score @s lwd.buy matches {i} run function lwdemo:shop/item/{i}")
        x1, z1, x2, z2 = zone
        fn(f"shop/item/{i}",
           f"# {label} - {price} Marks at the {zname}. Server validates position and balance.",
           f"execute unless entity {in_box('', zone)} run " + say("@s", PREFIX, {"text": f"Stand at the {zname} counter to buy that.", "color": "red"}),
           f"execute unless entity {in_box('', zone)} run return 0",
           f"execute unless score @s lwd.marks matches {price}.. run " + say("@s", PREFIX, {"text": f"{label} costs {price} Marks; you have ", "color": "red"},
                                                                         {"score": {"name": "@s", "objective": "lwd.marks"}, "color": "red"}, {"text": ".", "color": "red"}),
           f"execute unless score @s lwd.marks matches {price}.. run return 0",
           f"scoreboard players remove @s lwd.marks {price}",
           *cmds,
           "playsound minecraft:entity.villager.yes player @s ~ ~ ~ 1 1",
           say("@s", PREFIX, f"Bought {label} for {price} Marks. Balance: ", {"score": {"name": "@s", "objective": "lwd.marks"}, "color": "gold"}),
           f"execute unless score @s lwd.q{quest} matches 1 run function lwdemo:quest/complete/{quest}")
    disp.append("scoreboard players set @s lwd.buy 0")
    fn("shop/buy_dispatch", *disp)

    def menu(name, title, ids, zone_name):
        lines = [say("@s", {"text": f"\n=== {title} ===", "color": "gold", "bold": True}, {"text": "  Balance: ", "color": "gray"},
                     {"score": {"name": "@s", "objective": "lwd.marks"}, "color": "gold"})]
        for i in ids:
            label, price, _ = by_id[i]
            lines.append(say("@s", click("[Buy] ", f"/trigger lwd.buy set {i}", hover=f"Buy {label} for {price} Marks"),
                             {"text": label, "color": "white"}, {"text": f"  {price} Marks", "color": "gold"}))
        fn(name, *lines)
    menu("shop/menu_weapons", "Armory: Weapons", ARMORY_WEAPONS, "Armory")
    menu("shop/menu_gear", "Armory: Armour and Supplies", ARMORY_GEAR, "Armory")
    menu("shop/menu_buy", "Exchange: Buy Resources", [i for i, *_ in EXCHANGE_BUY], "Exchange")

    lines = [say("@s", {"text": "\n=== Exchange: Sell Goods ===", "color": "gold", "bold": True},
                 {"text": "  Earn Marks from farming, logging and hunting.", "color": "gray"})]
    disp = []
    for i, label, item, count, pay in EXCHANGE_SELL:
        lines.append(say("@s", click("[Sell] ", f"/trigger lwd.sell set {i}", "aqua", f"Sell {count} {label} for {pay} Marks"),
                         {"text": f"{count} {label}", "color": "white"}, {"text": f"  +{pay} Marks", "color": "gold"}))
        disp.append(f"execute if score @s lwd.sell matches {i} run function lwdemo:shop/sell/{i}")
        fn(f"shop/sell/{i}",
           f"execute unless entity {in_box('', EXCHANGE_ZONE)} run " + say("@s", PREFIX, {"text": "Stand at the Exchange counter to sell.", "color": "red"}),
           f"execute unless entity {in_box('', EXCHANGE_ZONE)} run return 0",
           f"execute store result score @s lwd.tmp run clear @s {item} 0",
           f"execute unless score @s lwd.tmp matches {count}.. run " + say("@s", PREFIX, {"text": f"You need {count} {label}; you have ", "color": "red"},
                                                                         {"score": {"name": "@s", "objective": "lwd.tmp"}, "color": "red"}, {"text": ".", "color": "red"}),
           f"execute unless score @s lwd.tmp matches {count}.. run return 0",
           f"clear @s {item} {count}",
           f"scoreboard players add @s lwd.marks {pay}",
           "playsound minecraft:block.note_block.bell player @s ~ ~ ~ 1 1.5",
           say("@s", PREFIX, f"Sold {count} {label} for {pay} Marks. Balance: ", {"score": {"name": "@s", "objective": "lwd.marks"}, "color": "gold"}),
           "execute unless score @s lwd.q3 matches 1 run function lwdemo:quest/complete/3")
    disp.append("scoreboard players set @s lwd.sell 0")
    fn("shop/menu_sell", *lines)
    fn("shop/sell_dispatch", *disp)


# ================================================================ quests
def gen_quests():
    for n, title, obj, reward in QUESTS:
        fn(f"quest/complete/{n}",
           f"# Idempotent: callers check lwd.q{n}; re-check here so a reward can never be paid twice.",
           f"execute if score @s lwd.q{n} matches 1 run return 0",
           f"scoreboard players set @s lwd.q{n} 1",
           f"scoreboard players add @s lwd.marks {reward}",
           f"advancement grant @s only lwdemo:q{n}",
           "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1",
           say("@s", PREFIX, {"text": "Quest complete: ", "color": "green"}, {"text": title, "bold": True},
               {"text": f" (+{reward} Marks)", "color": "gold"}),
           "function lwdemo:quest/next_hint")
    lines = []
    for n, title, obj, reward in QUESTS:
        lines.append(f"execute unless score @s lwd.q{n} matches 1 run " +
                     say("@s", {"text": "Next: ", "color": "yellow"}, {"text": title, "bold": True}, {"text": f" - {obj}", "color": "gray"}))
        lines.append(f"execute unless score @s lwd.q{n} matches 1 run return 0")
    fn("quest/next_hint", "# Shows the first unfinished quest in order (quests can be done in any order).", *lines)
    lines = ["# Bounty: Marks per hostile kill, and progress for Prove Yourself."]
    for mob, pay in KILL_OBJS:
        lines += [f"execute as @a[scores={{lwd.k_{mob}=1..}}] run scoreboard players operation @s lwd.kills += @s lwd.k_{mob}",
                  f"execute as @a[scores={{lwd.k_{mob}=1..}}] run scoreboard players operation @s lwd.tmp = @s lwd.k_{mob}",
                  f"execute as @a[scores={{lwd.k_{mob}=1..}}] run scoreboard players set #pay lwd.data {pay}",
                  f"execute as @a[scores={{lwd.k_{mob}=1..}}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data",
                  f"execute as @a[scores={{lwd.k_{mob}=1..}}] run scoreboard players operation @s lwd.marks += @s lwd.tmp",
                  f"execute as @a[scores={{lwd.k_{mob}=1..}}] run title @s actionbar " + tj(['', {'text': 'Bounty: +', 'color': 'gold'}, {'score': {'name': '@s', 'objective': 'lwd.tmp'}, 'color': 'gold'}, {'text': ' Marks', 'color': 'gold'}]),
                  f"scoreboard players set @a[scores={{lwd.k_{mob}=1..}}] lwd.k_{mob} 0"]
    lines.append("execute as @a[scores={lwd.kills=5..,lwd.q5=0}] run function lwdemo:quest/complete/5")
    fn("quest/kills", *lines)

    adv = f"data/{NS}/advancement"
    files[f"{adv}/root.json"] = [json.dumps({
        "display": {"icon": {"id": "minecraft:white_banner"}, "title": "Hall of Beginnings",
                    "description": "Arrive in the Hall.", "background": "minecraft:textures/block/stone_bricks.png",
                    "show_toast": False, "announce_to_chat": False},
        "criteria": {"granted": {"trigger": "minecraft:impossible"}}}, indent=2)]
    icons = {1: "minecraft:carrot_on_a_stick", 2: "minecraft:iron_sword", 3: "minecraft:wheat", 4: "minecraft:diamond",
             5: "minecraft:bone", 6: "minecraft:white_banner", 7: "minecraft:shield"}
    parent = {1: "root", 2: "q1", 3: "root", 4: "q3", 5: "q2", 6: "q5", 7: "q6"}
    for n, title, obj, reward in QUESTS:
        files[f"{adv}/q{n}.json"] = [json.dumps({
            "parent": f"{NS}:{parent[n]}",
            "display": {"icon": {"id": icons[n]}, "title": title, "description": obj,
                        "frame": "challenge" if n >= 6 else "task", "show_toast": True, "announce_to_chat": n >= 6},
            "criteria": {"granted": {"trigger": "minecraft:impossible"}}}, indent=2)]


# ================================================================ the banner (flag)
def gen_flag():
    px, py, pz = PEDESTAL
    ax, ay, az = ALTAR
    fn("flag/request",
       "scoreboard players set @s lwd.flag 0",
       "execute unless score #flag lwd.data matches 0 run " + say("@s", PREFIX, {"text": "The Banner is not on its pedestal.", "color": "red"}),
       "execute unless score #flag lwd.data matches 0 run return 0",
       f"execute unless entity @s[x={px - 4},y={FLOOR - 2},z={pz - 4},dx=8,dy=8,dz=8] run " + say("@s", PREFIX, {"text": "Stand at the pedestal to raise the Banner.", "color": "red"}),
       f"execute unless entity @s[x={px - 4},y={FLOOR - 2},z={pz - 4},dx=8,dy=8,dz=8] run return 0",
       "execute if score @s lwd.class matches 0 run " + say("@s", PREFIX, {"text": "Only one who has chosen a calling may bear the Banner.", "color": "red"}),
       "execute if score @s lwd.class matches 0 run return 0",
       f"setblock {px} {py + 1} {pz} minecraft:air",
       f"execute unless items entity @s armor.head * run item replace entity @s armor.head with {FLAG_ITEM}",
       f"execute unless items entity @s armor.head {FLAG_PRED} run give @s {FLAG_ITEM}",
       "scoreboard players set #flag lwd.data 1",
       "scoreboard players set #ambush lwd.data 0",
       "playsound minecraft:item.armor.equip_leather player @a ~ ~ ~ 1 0.7",
       say("@a", PREFIX, {"selector": "@s"}, {"text": " has raised the Banner of Beginnings! ", "color": "yellow"},
           "Escort them north along the road to the Threshold altar."),
       "title @a times 10 50 15",
       f"title @a subtitle {tj({'text': 'Escort the bearer to the Threshold', 'color': 'gray'})}",
       f"title @a title {tj({'text': 'The Banner is raised', 'color': 'gold'})}")
    holds = [f"execute as @a if items entity @s {slot} {FLAG_PRED} run tag @s add lwd.carrier"
             for slot in ("container.*", "armor.head", "weapon.offhand", "player.cursor", "player.crafting.*")]
    fn("flag/tick",
       "tag @a remove lwd.carrier",
       *holds,
       "# On the pedestal or planted: any stray copy (chest, crafting grid) is removed; the world block is the truth.",
       f"execute if score #flag lwd.data matches 0 run clear @a[tag=lwd.carrier] {FLAG_PRED}",
       f"execute if score #flag lwd.data matches 3 run clear @a[tag=lwd.carrier] {FLAG_PRED}",
       "execute if score #flag lwd.data matches 0 run return 0",
       "execute if score #flag lwd.data matches 3 run return 0",
       "# In play (1 carried, 2 dropped):",
       "execute if entity @a[tag=lwd.carrier] run function lwdemo:flag/carried",
       "execute unless entity @a[tag=lwd.carrier] if entity @e[type=minecraft:item,tag=lwd.flag_item] run scoreboard players set #flag lwd.data 2",
       "execute unless entity @a[tag=lwd.carrier] unless entity @e[type=minecraft:item,tag=lwd.flag_item] as @e[type=minecraft:item] if items entity @s contents " + FLAG_PRED + " run function lwdemo:flag/mark_dropped",
       "execute unless entity @a[tag=lwd.carrier] unless entity @e[type=minecraft:item,tag=lwd.flag_item] run function lwdemo:flag/return")
    fn("flag/mark_dropped",
       "tag @s add lwd.flag_item",
       "data merge entity @s {Glowing:1b,Invulnerable:1b,Age:-32768s}",
       "scoreboard players set #flag lwd.data 2",
       say("@a", PREFIX, {"text": "The Banner has fallen! Pick it up to carry it on.", "color": "yellow"}))
    fn("flag/carried",
       "scoreboard players set #flag lwd.data 1",
       "kill @e[type=minecraft:item,tag=lwd.flag_item]",
       "scoreboard players operation #m lwd.tmp = #t lwd.data",
       "scoreboard players set #20 lwd.data 20",
       "scoreboard players operation #m lwd.tmp %= #20 lwd.data",
       "execute if score #m lwd.tmp matches 0 run effect give @a[tag=lwd.carrier] minecraft:glowing 2 0 true",
       "execute if score #m lwd.tmp matches 0 run effect give @a[tag=lwd.carrier] minecraft:slowness 2 0 true",
       f"execute if score #ambush lwd.data matches 0 if entity @a[tag=lwd.carrier,x=-12,y={FLOOR - 3},z=-72,dx=24,dy=20,dz=8] run function lwdemo:flag/ambush",
       f"execute positioned {ax + 0.5} {ay} {az + 0.5} if entity @a[tag=lwd.carrier,distance=..4] run function lwdemo:campaign/start")
    fn("flag/drop_from_dead",
       f"clear @s {FLAG_PRED}",
       f"summon minecraft:item ~ ~1 ~ {{Tags:[\"lwd.flag_item\"],Glowing:1b,Invulnerable:1b,Age:-32768s,PickupDelay:40s,Item:{{id:\"minecraft:white_banner\",count:1}}}}",
       f"item replace entity @e[type=minecraft:item,tag=lwd.flag_item,limit=1,sort=nearest] contents with {FLAG_ITEM}",
       "scoreboard players set #flag lwd.data 2",
       say("@a", PREFIX, {"selector": "@s"}, {"text": " fell; the Banner lies where they fell. Recover it!", "color": "yellow"}))
    fn("flag/return",
       "# Lost (destroyed, placed, stored): it returns to its pedestal. Never silently disappears.",
       f"clear @a {FLAG_PRED}",
       "kill @e[type=minecraft:item,tag=lwd.flag_item]",
       f"setblock {px} {py + 1} {pz} minecraft:white_banner[rotation=0]{FLAG_BLOCK_NBT}",
       "scoreboard players set #flag lwd.data 0",
       say("@a", PREFIX, {"text": "The Banner was lost and has returned to the pedestal in the Hall.", "color": "yellow"}))
    fn("flag/ambush",
       "scoreboard players set #ambush lwd.data 1",
       say("@a", PREFIX, {"text": "Raiders burst from the roadside to seize the Banner!", "color": "red"}),
       "playsound minecraft:event.raid.horn master @a ~ ~ ~ 4 1",
       *[f"function lwdemo:trial/spawn/zombie {{x:{x},z:{z}}}" for x, z in [(-10, -78), (10, -78), (-12, -66), (12, -66)]],
       *[f"function lwdemo:trial/spawn/skeleton {{x:{x},z:{z}}}" for x, z in [(-8, -80), (8, -80)]],
       "tag @e[tag=lwd.siege] add lwd.ambusher",
       "tag @e[tag=lwd.ambusher] remove lwd.siege")


# ================================================================ campaign + trial (siege drill)
def gen_campaign():
    ax, ay, az = ALTAR
    fn("campaign/start",
       "# Idempotent: only from state 1.",
       "execute unless score #flag lwd.data matches 1 run return 0",
       f"clear @a {FLAG_PRED}",
       f"setblock {ax} {ay + 1} {az} minecraft:white_banner[rotation=0]{FLAG_BLOCK_NBT}",
       "scoreboard players set #flag lwd.data 3",
       "execute as @a[tag=lwd.carrier] run scoreboard players add @s lwd.marks 10",
       say("@a", PREFIX, {"selector": "@a[tag=lwd.carrier]"}, {"text": " planted the Banner at the Threshold. The campaign has begun!", "color": "gold", "bold": True}),
       "title @a times 10 70 20",
       f"title @a subtitle {tj({'text': 'The road beyond the Threshold is open', 'color': 'gray'})}",
       f"title @a title {tj({'text': 'The Campaign Begins', 'color': 'gold', 'bold': True})}",
       "playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 1 1",
       *[f"summon minecraft:firework_rocket {ax + dx} {ay + 1} {az + dz} {{LifeTime:30,FireworksItem:{{id:\"minecraft:firework_rocket\",count:1,"
         f"components:{{\"minecraft:fireworks\":{{flight_duration:1b,explosions:[{{shape:\"large_ball\",colors:[I;16766720,16711680],has_twinkle:1b}}]}}}}}}}}"
         for dx, dz in [(-3, -3), (3, -3), (0, 3)]],
       "execute as @a unless score @s lwd.q6 matches 1 run function lwdemo:quest/complete/6",
       say("@a", PREFIX, "When you are ready, the party may take the ", {"text": "Trial of the Banner", "color": "gold"},
           ": click the sign on the altar. It is optional and only runs while you are here.",
           click(" [Begin Trial]", "/trigger lwd.trial set 1", "red")))

    fn("trial/request",
       "execute if score @s lwd.trial matches 2 run function lwdemo:trial/ready",
       "execute if score @s lwd.trial matches 2 run return run scoreboard players set @s lwd.trial 0",
       "scoreboard players set @s lwd.trial 0",
       "execute unless score #flag lwd.data matches 3 run " + say("@s", PREFIX, {"text": "The Banner must be planted at the Threshold first.", "color": "red"}),
       "execute unless score #flag lwd.data matches 3 run return 0",
       "execute if score #trial lwd.data matches 1 run " + say("@s", PREFIX, {"text": "The Trial is already under way!", "color": "red"}),
       "execute if score #trial lwd.data matches 1 run return 0",
       f"execute unless entity @s[x={ax - 10},y={FLOOR - 3},z={az - 10},dx=20,dy=20,dz=20] run " + say("@s", PREFIX, {"text": "Stand at the altar to begin the Trial.", "color": "red"}),
       f"execute unless entity @s[x={ax - 10},y={FLOOR - 3},z={az - 10},dx=20,dy=20,dz=20] run return 0",
       "function lwdemo:trial/start")
    fn("trial/start",
       "scoreboard players set #trial lwd.data 1",
       "scoreboard players set #wave lwd.data 0",
       "scoreboard players set #ward lwd.data 20",
       "scoreboard players set #idle lwd.data 0",
       "tag @a remove lwd.trial_p",
       f"execute positioned {ax} {ay} {az} run tag @a[distance=..48] add lwd.trial_p",
       "kill @e[tag=lwd.keeper]",
       f"summon minecraft:villager {ax + 0.5} {ay} {az - 1.5} {{Tags:[\"lwd.keeper\"],NoAI:1b,Silent:1b,PersistenceRequired:1b,"
       f"CustomName:'{{\"text\":\"Banner Keeper\",\"color\":\"gold\"}}',CustomNameVisible:1b,"
       f"VillagerData:{{type:\"minecraft:plains\",profession:\"minecraft:cleric\",level:5}},Offers:{{Recipes:[]}},"
       f"active_effects:[{{id:\"minecraft:resistance\",amplifier:4b,duration:-1,show_particles:0b}}]}}",
       "bossbar set lwdemo:ward value 20",
       "bossbar set lwdemo:ward players @a[tag=lwd.trial_p]",
       "bossbar set lwdemo:ward visible true",
       say("@a[tag=lwd.trial_p]", PREFIX, {"text": "The Trial of the Banner begins! ", "color": "red", "bold": True},
           "Three waves will come for the Banner Keeper along the west, east and north lanes. Each foe that reaches the altar cracks the Ward. Hold the line!"),
       "playsound minecraft:event.raid.horn master @a[tag=lwd.trial_p] ~ ~ ~ 4 1",
       "function lwdemo:trial/build_phase")
    fn("trial/build_phase",
       "# Build phase (Dungeon Defenders style): towers may be built on the lwd.pad pads now (see the towers pack).",
       "scoreboard players set #phase lwd.data 1",
       f"scoreboard players set #cool lwd.data {BUILD_TICKS}",
       "tag @a remove lwd.ready",
       say("@a[tag=lwd.trial_p]", PREFIX, {"text": f"Build phase: {BUILD_TICKS // 20} s. ", "color": "aqua", "bold": True},
           "Build and upgrade towers on the pads, re-arm and position. ",
           click("[Ready]", "/trigger lwd.trial set 2", "green", "Everyone ready skips the rest of the build phase")))
    fn("trial/ready",
       "execute unless score #trial lwd.data matches 1 run return fail",
       "execute unless score #phase lwd.data matches 1 run " + say("@s", PREFIX, {"text": "There is no build phase to skip right now.", "color": "red"}),
       "execute unless score #phase lwd.data matches 1 run return fail",
       "execute unless entity @s[tag=lwd.trial_p] run return fail",
       "tag @s add lwd.ready",
       say("@a[tag=lwd.trial_p]", PREFIX, {"selector": "@s"}, {"text": " is ready.", "color": "green"}),
       "execute unless entity @a[tag=lwd.trial_p,tag=!lwd.ready] if score #cool lwd.data matches 61.. run scoreboard players set #cool lwd.data 60",
       "execute unless entity @a[tag=lwd.trial_p,tag=!lwd.ready] run " + say("@a[tag=lwd.trial_p]", PREFIX, {"text": "Everyone is ready. The wave comes in 3 seconds!", "color": "red"}))
    fn("trial/tick",
       "# No offline or absentee sieges: the trial pauses when nobody is near and is called off after 30 s.",
       f"execute positioned {ax} {ay} {az} unless entity @a[tag=lwd.trial_p,distance=..64] run scoreboard players add #idle lwd.data 1",
       f"execute positioned {ax} {ay} {az} if entity @a[tag=lwd.trial_p,distance=..64] run scoreboard players set #idle lwd.data 0",
       "execute if score #idle lwd.data matches 600.. run function lwdemo:trial/abort",
       "execute if score #idle lwd.data matches 1.. run return 0",
       "# Siege mobs that reach the keeper damage the ward, then vanish (no loot).",
       f"execute as @e[tag=lwd.siege] at @s if entity @e[tag=lwd.keeper,distance=..2.5] run function lwdemo:trial/ward_hit",
       f"execute as @e[tag=lwd.siege] positioned {ax} {ay} {az} unless entity @s[distance=..48] run tp @s {ax} {ay} {az - 24}",
       "execute if score #ward lwd.data matches ..0 run function lwdemo:trial/defeat",
       "execute unless score #trial lwd.data matches 1 run return 0",
       "execute store result bossbar lwdemo:ward value run scoreboard players get #ward lwd.data",
       "execute unless entity @e[tag=lwd.siege] run function lwdemo:trial/between_waves")
    fn("trial/ward_hit",
       "scoreboard players remove #ward lwd.data 2",
       "execute if entity @s[type=minecraft:vindicator] run scoreboard players remove #ward lwd.data 2",
       "particle minecraft:explosion ~ ~1 ~ 0 0 0 0 1",
       "playsound minecraft:block.anvil.land hostile @a ~ ~ ~ 0.6 1.4",
       "tp @s ~ -200 ~",
       "kill @s")
    fn("trial/between_waves",
       "execute if score #wave lwd.data matches 3.. run function lwdemo:trial/victory",
       "execute if score #wave lwd.data matches 3.. run return 0",
       "execute if score #phase lwd.data matches 2 run " + say("@a[tag=lwd.trial_p]", PREFIX, {"text": "Wave cleared!", "color": "green"}),
       "execute if score #phase lwd.data matches 2 run function lwdemo:trial/build_phase",
       "scoreboard players remove #cool lwd.data 1",
       "scoreboard players operation #s lwd.tmp = #cool lwd.data",
       "scoreboard players set #20 lwd.data 20",
       "scoreboard players operation #r lwd.tmp = #cool lwd.data",
       "scoreboard players operation #r lwd.tmp %= #20 lwd.data",
       "scoreboard players operation #s lwd.tmp /= #20 lwd.data",
       "execute if score #r lwd.tmp matches 0 run bossbar set lwdemo:ward name [{\"text\":\"Build phase - wave \",\"color\":\"aqua\"},{\"score\":{\"name\":\"#wave\",\"objective\":\"lwd.data\"},\"color\":\"aqua\"},{\"text\":\" cleared, next in \",\"color\":\"aqua\"},{\"score\":{\"name\":\"#s\",\"objective\":\"lwd.tmp\"},\"color\":\"white\"},{\"text\":\" s\",\"color\":\"aqua\"}]",
       "execute if score #cool lwd.data matches ..0 run function lwdemo:trial/next_wave")
    sp = {"w": (ax - 20, az), "e": (ax + 20, az), "n": (ax, az - 22)}

    def spawn(kind, where):
        x, z = sp[where]
        return f"function lwdemo:trial/spawn/{kind} {{x:{x},z:{z}}}"
    fn("trial/next_wave",
       "scoreboard players add #wave lwd.data 1",
       "scoreboard players set #phase lwd.data 2",
       "tag @a remove lwd.ready",
       "execute if score #wave lwd.data matches 1 run function lwdemo:trial/wave/1",
       "execute if score #wave lwd.data matches 2 run function lwdemo:trial/wave/2",
       "execute if score #wave lwd.data matches 3 run function lwdemo:trial/wave/3",
       "# Scale with party size: one extra zombie per extra participant (cap 4).",
       "execute store result score #n lwd.tmp if entity @a[tag=lwd.trial_p]",
       "execute if score #n lwd.tmp matches 2.. run " + spawn("zombie", "w"),
       "execute if score #n lwd.tmp matches 3.. run " + spawn("zombie", "e"),
       "execute if score #n lwd.tmp matches 4.. run " + spawn("zombie", "n"),
       "execute if score #n lwd.tmp matches 5.. run " + spawn("zombie", "w"),
       "execute store result score #m lwd.tmp if entity @e[tag=lwd.siege]",
       "bossbar set lwdemo:ward name [{\"text\":\"Banner Ward - wave \",\"color\":\"gold\"},{\"score\":{\"name\":\"#wave\",\"objective\":\"lwd.data\"},\"color\":\"gold\"},{\"text\":\"/3\",\"color\":\"gold\"}]",
       say("@a[tag=lwd.trial_p]", PREFIX, {"text": "Wave ", "color": "red"}, {"score": {"name": "#wave", "objective": "lwd.data"}, "color": "red"},
           {"text": " of 3: ", "color": "red"}, {"score": {"name": "#m", "objective": "lwd.tmp"}}, " foes approach!"),
       "playsound minecraft:event.raid.horn master @a[tag=lwd.trial_p] ~ ~ ~ 4 1.2")
    fn("trial/wave/1", *[spawn("zombie", w) for w in ("w", "w", "e", "e")])
    fn("trial/wave/2", *[spawn("zombie", w) for w in ("w", "e", "n", "n")], *[spawn("skeleton", w) for w in ("w", "e", "n")])
    fn("trial/wave/3", *[spawn("zombie", w) for w in ("w", "w", "e", "e", "n")], *[spawn("skeleton", w) for w in ("w", "e", "n")],
       spawn("captain", "n"), *[spawn("phantom", w) for w in ("w", "e")])
    helmet = "{id:\"minecraft:leather_helmet\",count:1,components:{\"minecraft:dyed_color\":{rgb:6045741}}}"
    common = f"Tags:[\"lwd.siege\"],PersistenceRequired:1b,ArmorDropChances:[0f,0f,0f,0f],HandDropChances:[0f,0f]"
    fn("trial/spawn/zombie",
       f"$summon minecraft:zombie $(x) {ay} $(z) {{{common},ArmorItems:[{{}},{{}},{{}},{helmet}]}}")
    fn("trial/spawn/skeleton",
       f"$summon minecraft:skeleton $(x) {ay} $(z) {{{common},ArmorItems:[{{}},{{}},{{}},{helmet}],HandItems:[{{id:\"minecraft:bow\",count:1}},{{}}]}}")
    fn("trial/spawn/phantom",
       f"$summon minecraft:phantom $(x) {ay + 14} $(z) {{{common},Size:0,"
       f"active_effects:[{{id:\"minecraft:fire_resistance\",amplifier:0b,duration:-1,show_particles:0b}}]}}")
    fn("trial/spawn/captain",
       f"$summon minecraft:vindicator $(x) {ay} $(z) {{{common},PatrolLeader:0b,CustomName:'{{\"text\":\"Warband Captain\",\"color\":\"red\"}}',"
       f"HandItems:[{{id:\"minecraft:iron_axe\",count:1}},{{}}],attributes:[{{id:\"minecraft:generic.max_health\",base:40d}}],Health:40f}}")
    fn("trial/end_common",
       "scoreboard players set #trial lwd.data 0",
       "scoreboard players set #wave lwd.data 0",
       "scoreboard players set #phase lwd.data 0",
       "tag @a remove lwd.ready",
       "execute as @e[tag=lwd.siege] at @s run tp @s ~ -200 ~",
       "kill @e[tag=lwd.siege]",
       "kill @e[tag=lwd.keeper]",
       "bossbar set lwdemo:ward visible false")
    fn("trial/victory",
       "function lwdemo:trial/end_common",
       "title @a[tag=lwd.trial_p] times 10 70 20",
       f"title @a[tag=lwd.trial_p] title {tj({'text': 'The Line Held', 'color': 'green', 'bold': True})}",
       "playsound minecraft:ui.toast.challenge_complete master @a[tag=lwd.trial_p] ~ ~ ~ 1 1",
       "# Rewards: first win = quest reward + resource crate choice (claimed once); repeat wins = 10 Marks.",
       "execute as @a[tag=lwd.trial_p] if score @s lwd.q7 matches 1 run scoreboard players add @s lwd.marks 10",
       "execute as @a[tag=lwd.trial_p] if score @s lwd.q7 matches 1 run " + say("@s", PREFIX, "Repeat victory: +10 Marks."),
       "execute as @a[tag=lwd.trial_p] unless score @s lwd.q7 matches 1 run scoreboard players set @s lwd.crate_ok 1",
       "execute as @a[tag=lwd.trial_p] unless score @s lwd.q7 matches 1 run function lwdemo:quest/complete/7",
       "execute as @a[tag=lwd.trial_p,scores={lwd.crate_ok=1}] run function lwdemo:trial/crate_offer",
       "scoreboard players add @a[tag=lwd.trial_p] lwd.trials 1",
       "tag @a remove lwd.trial_p")
    fn("trial/defeat",
       "function lwdemo:trial/end_common",
       say("@a", PREFIX, {"text": "The Ward shattered and the Trial is lost. ", "color": "red"},
           "Nothing is taken from you; regroup, re-arm and try again from the altar."),
       "tag @a remove lwd.trial_p")
    fn("trial/abort",
       "function lwdemo:trial/end_common",
       say("@a", PREFIX, {"text": "Nobody stood at the Threshold, so the Trial was called off. ", "color": "yellow"}, "No penalty."),
       "tag @a remove lwd.trial_p")
    crates = [
        (1, "Ore Crate", "16 coal, 8 iron, 4 gold, 2 diamonds",
         ["give @s minecraft:coal 16", "give @s minecraft:iron_ingot 8", "give @s minecraft:gold_ingot 4", "give @s minecraft:diamond 2"]),
        (2, "Builder Crate", "64 stone bricks, 64 oak planks, 32 glass, 16 lanterns",
         ["give @s minecraft:stone_bricks 64", "give @s minecraft:oak_planks 64", "give @s minecraft:glass 32", "give @s minecraft:lantern 16"]),
        (3, "Quartermaster Crate", "60 Marks, 16 cooked beef, 4 golden apples",
         ["scoreboard players add @s lwd.marks 60", "give @s minecraft:cooked_beef 16", "give @s minecraft:golden_apple 4"]),
    ]
    fn("trial/crate_offer",
       say("@s", {"text": "\nChoose one reward crate (once): ", "color": "gold", "bold": True}),
       *[say("@s", click(f"[{name}] ", f"/trigger lwd.crate set {i}", "aqua", desc), {"text": desc, "color": "gray"}) for i, name, desc, _ in crates])
    disp = []
    for i, name, desc, cmds in crates:
        fn(f"trial/crate/{i}",
           "execute unless score @s lwd.crate_ok matches 1 run " + say("@s", PREFIX, {"text": "You have no crate to claim.", "color": "red"}),
           "execute unless score @s lwd.crate_ok matches 1 run return 0",
           "scoreboard players set @s lwd.crate_ok 0",
           *cmds,
           say("@s", PREFIX, f"Claimed the {name}."))
        disp.append(f"execute if score @s lwd.crate matches {i} run function lwdemo:trial/crate/{i}")
    fn("trial/crate_dispatch", *disp, "scoreboard players set @s lwd.crate 0")


# ================================================================ world build
def gen_build():
    x1, x2, z1, z2, top = HALL["x1"], HALL["x2"], HALL["z1"], HALL["z2"], HALL["top"]
    ax, ay, az = ALTAR
    L = []
    A = L.append
    A("# Builds the Hall of Beginnings, the road, fields and the Threshold. Idempotent; called by lwdemo:setup.")
    A("kill @e[tag=lwd.deco]")
    # clear + shell
    A(f"fill {x1 - 3} {Y} {z1 - 4} {x2 + 3} {top + 20} {z2 + 3} minecraft:air")
    A(f"fill {x1} {FLOOR} {z1} {x2} {top} {z2} minecraft:stone_bricks hollow")
    A(f"fill {x1 - 1} {FLOOR} {z1 - 1} {x2 + 1} {FLOOR} {z2 + 1} minecraft:stone_bricks")
    # wall pillars and base trim
    for z in range(z1, z2 + 1, 5):
        for x in (x1, x2):
            A(f"fill {x} {FLOOR} {z} {x} {top} {z} minecraft:deepslate_bricks")
    for x in range(x1, x2 + 1, 4):
        for z in (z1, z2):
            A(f"fill {x} {FLOOR} {z} {x} {top} {z} minecraft:deepslate_bricks")
    A(f"fill {x1} {top} {z1} {x2} {top} {z2} minecraft:deepslate_tiles")
    A(f"fill {x1 + 1} {top} {z1 + 1} {x2 - 1} {top} {z2 - 1} minecraft:spruce_planks")
    for z in range(z1 + 3, z2 - 1, 5):
        A(f"fill {x1 + 1} {top - 1} {z} {x2 - 1} {top - 1} {z} minecraft:stripped_dark_oak_log[axis=x]")
    # windows high on the long walls
    for z in range(z1 + 3, z2 - 1, 5):
        for x in (x1, x2):
            A(f"fill {x} {Y + 6} {z} {x} {Y + 8} {z + 1} minecraft:glass_pane")
    # floor
    A(f"fill {x1 + 1} {FLOOR} {z1 + 1} {x2 - 1} {FLOOR} {z2 - 1} minecraft:spruce_planks")
    A(f"fill -2 {FLOOR} {z1 + 1} 2 {FLOOR} {z2 - 1} minecraft:polished_andesite")
    A(f"fill -1 {Y} {z1 + 1} 1 {Y} -5 minecraft:red_carpet")
    A(f"fill -1 {Y} 5 1 {Y} {z2 - 1} minecraft:red_carpet")
    A(f"fill -4 {FLOOR} -4 4 {FLOOR} 4 minecraft:polished_deepslate")
    A(f"fill -3 {FLOOR} -3 3 {FLOOR} 3 minecraft:chiseled_stone_bricks")
    # invisible lighting so nothing spawns inside
    for x in range(x1 + 3, x2 - 1, 6):
        for z in range(z1 + 3, z2 - 1, 6):
            A(f"setblock {x} {top - 2} {z} minecraft:light[level=15]")
    for x, z in [(-8, -20), (8, -20), (-8, 0), (8, 0), (-8, 20), (8, 20), (0, -14), (0, 14)]:
        A(f"setblock {x} {top - 1} {z} minecraft:chain")
        A(f"setblock {x} {top - 2} {z} minecraft:lantern[hanging=true]")
    # north doorway out to the road
    A(f"fill -2 {Y} {z1} 2 {Y + 4} {z1} minecraft:air")
    A(f"fill -3 {Y + 5} {z1} 3 {Y + 5} {z1} minecraft:chiseled_stone_bricks")
    # pedestal + banner
    px, py, pz = PEDESTAL
    A(f"setblock {px} {py} {pz} minecraft:gold_block")
    A(f"setblock {px} {py + 1} {pz} minecraft:white_banner[rotation=0]{FLAG_BLOCK_NBT}")
    raise_lines = [{"text": "Raise the", "color": "dark_red", "bold": True}, {"text": "Banner", "color": "dark_red", "bold": True},
                   "Carry it north", "to the Threshold"]
    A(sign(px, py, pz + 1, "south", raise_lines, "/trigger lwd.flag set 1", "dark_oak", True))
    A(sign(px, py, pz - 1, "north", raise_lines, "/trigger lwd.flag set 1", "dark_oak", True))
    for dx, dz in [(-3, -3), (3, -3), (-3, 3), (3, 3)]:
        A(f"setblock {dx} {Y} {dz} minecraft:polished_blackstone_wall")
        A(f"setblock {dx} {Y + 1} {dz} minecraft:lantern")
    L2 = [text_display(0.5, Y + 3.2, 0.5, {"text": "The Banner of Beginnings", "color": "gold", "bold": True}, 1.2)]
    # class shrines
    zs = [-12, -7, -2, 3, 8, 13]
    for i, c in enumerate(CLASSES):
        cid, name, color, banner, role, ab, abtxt, cd, passive, d = c
        west = i < 6
        z = zs[i % 6]
        px_ = x1 + 2 if west else x2 - 2
        sx = px_ + 1 if west else px_ - 1
        bx = x1 + 1 if west else x2 - 1
        facing = "east" if west else "west"
        A(f"setblock {px_} {Y} {z} minecraft:chiseled_stone_bricks")
        A(f"setblock {bx} {Y + 3} {z} minecraft:{banner}_wall_banner[facing={facing}]")
        A(sign(sx, Y, z, facing, [{"text": name, "color": "black", "bold": True}, role, "", {"text": "Click to choose", "color": "dark_green"}],
               f"/trigger lwd.pick set {i + 1}", "spruce"))

        def it(v):
            if v is None:
                return "{}"
            if isinstance(v, tuple):
                return f"{{id:\"minecraft:{v[0]}\",count:1,components:{{\"minecraft:dyed_color\":{{rgb:{v[1]}}}}}}}"
            return f"{{id:\"minecraft:{v}\",count:1}}"
        yaw = -90 if west else 90
        L2.append(f"summon minecraft:armor_stand {px_ + 0.5} {Y + 1} {z + 0.5} {{Tags:[\"lwd.deco\",\"lwd.shrine\"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,"
                  f"NoBasePlate:1b,DisabledSlots:4144959,Rotation:[{yaw}f,0f],"
                  f"CustomName:{snbt_str({'text': name, 'color': color, 'bold': True})},CustomNameVisible:1b,"
                  f"ArmorItems:[{it(None)},{it(None)},{it(d.get('chest'))},{it(d.get('head'))}],"
                  f"HandItems:[{it(d.get('main'))},{it(d.get('off'))}]}}")
    L2.append(text_display(-12.5, Y + 5, 0.5, {"text": "Choose your Calling", "color": "aqua"}, 1.4))
    L2.append(text_display(13.5, Y + 5, 0.5, {"text": "Choose your Calling", "color": "aqua"}, 1.4))
    # shops
    for (cx1, cx2, label, color, signs, keeper, frames) in [
        (-14, -6, "Armory", "red", [(-12, "Weapons", 10), (-8, "Armour", 11)], (-10, "weaponsmith"),
         ["iron_sword", "bow", "shield", "mace", "iron_axe", "crossbow"]),
        (6, 14, "Exchange", "green", [(8, "Buy", 20), (12, "Sell", 21)], (10, "mason"),
         ["diamond", "coal", "iron_ingot", "wheat", "oak_log", "redstone"]),
    ]:
        A(f"fill {cx1} {Y} -22 {cx2} {Y} -22 minecraft:stripped_spruce_wood")
        A(f"fill {cx1} {Y} -26 {cx1} {Y} -23 minecraft:stripped_spruce_wood")
        A(f"fill {cx2} {Y} -26 {cx2} {Y} -23 minecraft:stripped_spruce_wood")
        A(f"fill {cx1 + 1} {Y} -29 {cx2 - 1} {Y} -29 minecraft:barrel[facing=up]")
        for sx, what, menu_id in signs:
            A(sign(sx, Y, -21, "south", [{"text": label, "color": "black", "bold": True}, what, "",
                                         {"text": "Click to browse", "color": "dark_green"}], f"/trigger lwd.menu set {menu_id}", "spruce"))
        kx, prof = keeper
        L2.append(f"summon minecraft:villager {kx + 0.5} {Y} -24.5 {{Tags:[\"lwd.deco\"],NoAI:1b,Invulnerable:1b,Silent:1b,PersistenceRequired:1b,"
                  f"Rotation:[0f,0f],CustomName:{snbt_str({'text': label + ' Keeper', 'color': color})},CustomNameVisible:1b,"
                  f"VillagerData:{{type:\"minecraft:plains\",profession:\"minecraft:{prof}\",level:5}},Offers:{{Recipes:[]}}}}")
        for j, item in enumerate(frames):
            fx = cx1 + 1 + j
            L2.append(f"summon minecraft:item_frame {fx} {Y + 2} -29 {{Tags:[\"lwd.deco\"],Facing:3b,Fixed:1b,Invulnerable:1b,"
                      f"Item:{{id:\"minecraft:{item}\",count:1}}}}")
        L2.append(text_display((cx1 + cx2) / 2 + 0.5, Y + 4.5, -22.5, {"text": label, "color": color, "bold": True}, 2))
    # notice posts near spawn
    for x, signs in [(-3, [(Y + 2, ["", {"text": "Help", "color": "black", "bold": True}, "How it works"], 1),
                           (Y + 1, ["", {"text": "Journal", "color": "black", "bold": True}, "Your quests"], 2)]),
                     (3, [(Y + 2, ["", {"text": "My Marks", "color": "black", "bold": True}, "Balance"], 3),
                          (Y + 1, ["", {"text": "Change", "color": "black", "bold": True}, "Calling", "first one free"], 4)])]:
        A(f"fill {x} {Y} 23 {x} {Y + 2} 23 minecraft:dark_oak_log")
        A(f"setblock {x} {Y + 3} 23 minecraft:lantern")
        for y, lines, menu_id in signs:
            A(sign(x, y, 24, "south", lines, f"/trigger lwd.menu set {menu_id}", "dark_oak", True))
    L2.append(text_display(0.5, Y + 3.5, 23.5, {"text": "Welcome, Wayfarer", "color": "gold"}, 1.5))
    # road, fields, Threshold (outside: survival)
    A(f"fill -1 {FLOOR} {az + 6} 1 {FLOOR} {z1 - 1} minecraft:dirt_path")
    for z in range(z1 - 4, az + 6, -8):
        for x in (-3, 3):
            A(f"setblock {x} {Y} {z} minecraft:spruce_fence")
            A(f"setblock {x} {Y + 1} {z} minecraft:lantern")
    # Common Field (wheat) west of the road
    A(f"fill -27 {FLOOR} -52 -18 {FLOOR} -40 minecraft:farmland[moisture=7]")
    A(f"fill -27 {Y} -52 -18 {Y} -40 minecraft:wheat[age=7]")
    A(f"fill -23 {FLOOR} -52 -23 {FLOOR} -40 minecraft:water")
    A(f"fill -23 {Y} -52 -23 {Y} -40 minecraft:air")
    A(f"fill -28 {Y} -53 -17 {Y} -53 minecraft:oak_fence")
    A(f"setblock -16 {Y} -46 minecraft:oak_planks")
    A(sign(-15, Y, -46, "east", ["", {"text": "Common Field", "color": "black", "bold": True}, "Harvest, replant,", "sell at Exchange"], None, "oak"))
    # Woodlot east of the road
    for x, z in [(19, -42), (25, -43), (21, -49), (27, -50), (19, -56), (26, -57)]:
        A(f"place feature minecraft:oak {x} {Y} {z}")
    A(f"setblock 17 {Y} -46 minecraft:oak_planks")
    A(sign(16, Y, -46, "west", ["", {"text": "Woodlot", "color": "black", "bold": True}, "Logs sell at", "the Exchange"], None, "oak"))
    # The Threshold
    A(f"fill {ax - 5} {FLOOR} {az - 5} {ax + 5} {FLOOR} {az + 5} minecraft:polished_blackstone_bricks")
    A(f"fill {ax - 3} {FLOOR} {az - 3} {ax + 3} {FLOOR} {az + 3} minecraft:polished_blackstone")
    A(f"setblock {ax} {ay} {az} minecraft:chiseled_polished_blackstone")
    A(f"setblock {ax} {ay + 1} {az} minecraft:air")
    A(sign(ax, ay, az + 1, "south", [{"text": "Trial of the", "color": "dark_red", "bold": True}, {"text": "Banner", "color": "dark_red", "bold": True},
                                     "Optional siege drill", "Click to begin"], "/trigger lwd.trial set 1", "dark_oak", True))
    for dx, dz, h in [(-7, -3, 5), (-7, 3, 3), (7, -3, 4), (7, 3, 6), (-3, 7, 2), (3, 7, 4)]:
        A(f"fill {ax + dx} {Y} {az + dz} {ax + dx} {Y + h} {az + dz} minecraft:mossy_stone_bricks")
    A(f"fill {ax - 4} {Y} {az - 8} {ax - 4} {Y + 7} {az - 8} minecraft:stone_bricks")
    A(f"fill {ax + 4} {Y} {az - 8} {ax + 4} {Y + 7} {az - 8} minecraft:stone_bricks")
    A(f"fill {ax - 5} {Y + 8} {az - 8} {ax + 5} {Y + 8} {az - 8} minecraft:chiseled_stone_bricks")
    A(f"setblock {ax - 4} {Y + 9} {az - 8} minecraft:lantern")
    A(f"setblock {ax + 4} {Y + 9} {az - 8} minecraft:lantern")
    L2.append(text_display(ax + 0.5, Y + 10, az - 7.5, {"text": "The Threshold", "color": "gold", "bold": True}, 2.5))
    L2.append(text_display(ax + 0.5, Y + 3.5, az + 0.5, {"text": "Plant the Banner here", "color": "yellow"}, 1.2))
    P = []  # polish pass: exterior, interior details, landscape, Threshold pads and lanes
    B = P.append
    # -- exterior: buttresses on the long walls
    for z in range(z1 + 5, z2, 5):
        for x, xo, f in ((x1, x1 - 1, "west"), (x2, x2 + 1, "east")):
            xo2 = xo - 1 if f == "west" else xo + 1
            B(f"fill {xo} {Y} {z} {xo} {Y + 8} {z} minecraft:stone_bricks")
            B(f"fill {xo2} {Y} {z} {xo2} {Y + 4} {z} minecraft:stone_bricks")
            B(f"setblock {xo2} {Y + 5} {z} minecraft:stone_brick_stairs[facing={'east' if f == 'west' else 'west'}]")
            B(f"setblock {xo} {Y + 9} {z} minecraft:stone_brick_stairs[facing={'east' if f == 'west' else 'west'}]")
    # -- pitched roof (deepslate tile stairs) with gable ends and rose windows
    for k in range(0, 18):
        xw, xe, y = x1 - 2 + k, x2 + 2 - k, top + 1 + k
        if xw >= xe:
            break
        B(f"fill {xw} {y} {z1 - 2} {xw} {y} {z2 + 2} minecraft:deepslate_tile_stairs[facing=east]")
        B(f"fill {xe} {y} {z1 - 2} {xe} {y} {z2 + 2} minecraft:deepslate_tile_stairs[facing=west]")
        if xe - xw >= 2:
            for gz in (z1, z2):
                B(f"fill {xw + 1} {y} {gz} {xe - 1} {y} {gz} minecraft:stone_bricks")
    B(f"fill 0 {top + 18} {z1 - 2} 0 {top + 18} {z2 + 2} minecraft:deepslate_tile_slab")
    for gz in (z1, z2):
        B(f"fill -2 {top + 4} {gz} 2 {top + 8} {gz} minecraft:orange_stained_glass_pane")
        B(f"fill -1 {top + 3} {gz} 1 {top + 9} {gz} minecraft:orange_stained_glass_pane")
        B(f"setblock 0 {top + 6} {gz} minecraft:yellow_stained_glass_pane")
    # -- corner towers with crenellations and a lantern
    for cx in (x1, x2):
        for cz in (z1, z2):
            B(f"fill {cx - 1} {FLOOR} {cz - 1} {cx + 1} {top + 5} {cz + 1} minecraft:deepslate_bricks")
            for dx, dz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                B(f"setblock {cx + dx} {top + 6} {cz + dz} minecraft:deepslate_brick_wall")
            B(f"setblock {cx} {top + 6} {cz} minecraft:lantern")
            for h in (4, 8):
                B(f"setblock {cx + (1 if cx > 0 else -1)} {Y + h} {cz} minecraft:soul_lantern")
    # -- north portico over the exit
    for px_ in (-4, 4):
        B(f"fill {px_} {Y} {z1 - 3} {px_} {Y + 5} {z1 - 3} minecraft:polished_deepslate_wall")
        B(f"setblock {px_} {Y + 6} {z1 - 3} minecraft:chiseled_deepslate")
    B(f"fill -4 {Y + 6} {z1 - 3} 4 {Y + 6} {z1 - 1} minecraft:deepslate_tile_slab[type=bottom]")
    B(f"fill -4 {Y + 6} {z1 - 3} 4 {Y + 6} {z1 - 3} minecraft:chiseled_deepslate")
    for bx_ in (-3, 3):
        B(f"setblock {bx_} {Y + 3} {z1 - 1} minecraft:red_wall_banner[facing=north]")
    B(f"setblock -5 {Y} {z1 - 6} minecraft:spruce_fence")
    B(f"setblock -5 {Y + 1} {z1 - 6} minecraft:spruce_fence")
    B(f"setblock -5 {Y + 2} {z1 - 6} minecraft:spruce_planks")
    B(sign(-5, Y + 2, z1 - 7, "north", ["", {"text": "The Threshold", "color": "black", "bold": True}, "straight ahead", "\u2191 north \u2191"], None, "spruce"))
    L2.append(text_display(0.5, Y + 8, z1 - 2.5, {"text": "Hall of Beginnings", "color": "gold", "bold": True}, 2.2))
    # -- interior: shrine carpets, benches, library wall, potted plants
    for i, c in enumerate(CLASSES):
        z = zs[i % 6]
        west = i < 6
        cx = (x1 + 4, x1 + 5) if west else (x2 - 5, x2 - 4)
        B(f"fill {cx[0]} {Y} {z - 1} {cx[1]} {Y} {z + 1} minecraft:{c[3]}_carpet")
    for z in (14, 16, 18):
        for xa, xb in ((-9, -4), (4, 9)):
            B(f"fill {xa} {Y} {z} {xb} {Y} {z} minecraft:spruce_stairs[facing=south]")
    for xa, xb in ((x1 + 1, -6), (6, x2 - 1)):
        B(f"fill {xa} {Y} {z2 - 1} {xb} {Y + 2} {z2 - 1} minecraft:bookshelf")
        B(f"fill {xa} {Y + 3} {z2 - 1} {xb} {Y + 3} {z2 - 1} minecraft:spruce_slab[type=bottom]")
    for x in (-5, 5):
        B(f"setblock {x} {Y} {z2 - 1} minecraft:lectern[facing=north]")
    for x, z in ((-5, -5), (5, -5), (-5, 5), (5, 5)):
        B(f"setblock {x} {Y} {z} minecraft:potted_flowering_azalea_bush")
    # -- landscape: hedges and flowers by the hall, a creek with a bridge on the road
    for x, z in ((-24, -20), (-24, 0), (-24, 20), (24, -20), (24, 0), (24, 20), (-10, 36), (10, 36), (-28, -32), (28, -32)):
        B(f"place feature minecraft:flower_default {x} {Y} {z}")
    for x in (x1 - 4, x2 + 4):
        B(f"fill {x} {Y} {z1 + 2} {x} {Y} {z2 - 2} minecraft:oak_leaves[persistent=true]")
    B(f"fill -45 {FLOOR - 1} -86 45 {FLOOR} -84 minecraft:water")
    B(f"fill -2 {FLOOR} -87 2 {FLOOR} -83 minecraft:stone_bricks")
    B(f"fill -2 {Y} -87 -2 {Y} -83 minecraft:stone_brick_wall")
    B(f"fill 2 {Y} -87 2 {Y} -83 minecraft:stone_brick_wall")
    B(f"fill -1 {FLOOR} -87 1 {FLOOR} -83 minecraft:polished_andesite")
    # -- Threshold: siege lanes and tower pads (contract with the towers pack: marker tag lwd.pad + lwd.pad.<n>,
    #    3x3 footprint, 6 blocks of clear air above, inside the permanently forceloaded area)
    for (xa, za, xb, zb) in ((ax - 20, az - 1, ax - 6, az + 1), (ax + 6, az - 1, ax + 20, az + 1), (ax - 1, az - 22, ax + 1, az - 6)):
        B(f"fill {xa} {FLOOR} {za} {xb} {FLOOR} {zb} minecraft:coarse_dirt")
        B(f"fill {xa} {Y} {za} {xb} {Y + 6} {zb} minecraft:air")
    for n, (px_, pz_) in enumerate(PADS, 1):
        B(f"fill {px_ - 1} {Y} {pz_ - 1} {px_ + 1} {Y + 6} {pz_ + 1} minecraft:air")
        B(f"fill {px_ - 1} {FLOOR} {pz_ - 1} {px_ + 1} {FLOOR} {pz_ + 1} minecraft:polished_andesite")
        B(f"setblock {px_} {FLOOR} {pz_} minecraft:chiseled_stone_bricks")
        for cx_, cz_ in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
            B(f"setblock {px_ + cx_} {FLOOR} {pz_ + cz_} minecraft:polished_blackstone_bricks")
        L2.append(f"summon minecraft:marker {px_ + 0.5} {Y} {pz_ + 0.5} {{Tags:[\"lwd.deco\",\"lwd.pad\",\"lwd.pad.{n}\"]}}")
        L2.append(text_display(px_ + 0.5, Y + 0.6, pz_ + 0.5, {"text": f"Tower Pad {n}", "color": "aqua"}, 0.8))
    # spawn-proofing: invisible light blocks 2 above the floor every 4 blocks (only where there is air)
    for x in range(x1 + 2, x2 - 1, 4):
        for z in range(z1 + 2, z2 - 1, 4):
            B(f"execute if block {x} {Y + 2} {z} minecraft:air run setblock {x} {Y + 2} {z} minecraft:light[level=15]")
    B(sign(ax, ay, az - 1, "north", [{"text": "Ready!", "color": "dark_green", "bold": True}, "Skip the rest of", "the build phase", ""], "/trigger lwd.trial set 2", "dark_oak", True))
    fn("map/world", *L, *P, *L2, "scoreboard players set #built lwd.data 1")


def gen_sweep():
    fn("map/sweep",
       "# Belt and braces on top of the lighting: no hostile mob may stand in or on the hall. Removed without loot.",
       "execute as @e[type=#lwdemo:hostile,x=-19,y=-64,z=-34,dx=38,dy=400,dz=67] at @s run tp @s ~ -200 ~",
       "# Settlement safe zone (#safe 1): the whole plateau, except mobs our own trials, ambushes and towers summon.",
       "execute if score #safe lwd.data matches 1 as @e[type=#lwdemo:hostile,x=-48,y=-64,z=-144,dx=96,dy=400,dz=192,"
       "tag=!lwd.siege,tag=!lwd.ambusher,tag=!lwt.foe] at @s run function lwdemo:map/void")
    fn("map/void",
       "# Moves the mob below the world and removes it there: no loot or XP on the grounds, and gone at once even",
       "# in a chunk that is not ticking (where void damage would never happen).",
       "tp @s ~ -200 ~",
       "kill @s")
    # Spawn-proofing for the open grounds: hostile mobs only spawn at block light 0. An invisible light
    # block (level 15) every 10 blocks keeps every spot of the plateau at light 1 or more.
    lights = [f"execute if block {x} {Y + 1} {z} minecraft:air run setblock {x} {Y + 1} {z} minecraft:light[level=15]"
              for x in range(-44, 48, 10) for z in range(-140, 48, 10)]
    fn("map/safezone",
       "# Makes the settlement plateau (x -48..47, z -144..47) a safe zone: lights the open ground so nothing",
       "# hostile spawns there, and turns on the sweep that removes hostile mobs walking in. Idempotent.",
       "# The area must be loaded: setup_settlement calls it while it is; on a live world use lwdemo:admin/safezone_on.",
       "# Turn the sweep off again with lwdemo:admin/safezone_off (the lights stay).",
       *lights,
       "scoreboard players set #safe lwd.data 1",
       "say [lwdemo] safe zone on: settlement grounds lit, hostile mobs removed every second")
    fn("admin/safezone_on",
       "# Live world: loads the settlement area, waits 3 s, then runs lwdemo:map/safezone.",
       "forceload add -48 -144 47 47",
       "schedule function lwdemo:admin/safezone_2 60t replace",
       "say [lwdemo] safe zone: loading the settlement area")
    fn("admin/safezone_2",
       "function lwdemo:map/safezone",
       "forceload remove -48 -144 47 47",
       "forceload add -16 -128 15 15")
    fn("admin/safezone_off", "scoreboard players set #safe lwd.data 0",
       "say [lwdemo] safe zone sweep off (the invisible lights stay)")


def gen_setup_admin():
    fn("setup",
       "# One-time map setup for a fresh superflat 1.21.1 world. Safe to re-run (rebuilds the map, keeps player data).",
       "gamerule commandModificationBlockLimit 100000",
       "gamerule keepInventory true",
       "gamerule spawnRadius 0",
       "gamerule doInsomnia false",
       "gamerule doPatrolSpawning false",
       "gamerule doTraderSpawning false",
       "difficulty normal",
       "forceload add -48 -144 47 47",
       f"setworldspawn {SPAWN[0]} {SPAWN[1]} {SPAWN[2]} 180",
       "scoreboard players set #terrain lwd.data 0",
       "scoreboard players set #tries lwd.tmp 0",
       "schedule function lwdemo:setup_wait 20t replace",
       "say [lwdemo] setup: waiting for the build area to load")
    # Wait until every chunk of the build area is loaded (a modded server can take many seconds to
    # generate 72 fresh chunks). Building into unloaded chunks silently drops blocks and entities.
    checks = [f"execute unless loaded {x} {Y} {z} run scoreboard players add #unloaded lwd.tmp 1"
              for x in range(-48, 48, 16) for z in range(-144, 48, 16)]
    fn("setup_wait",
       "scoreboard players set #unloaded lwd.tmp 0",
       *checks,
       "scoreboard players add #tries lwd.tmp 1",
       "execute if score #unloaded lwd.tmp matches 0 run function lwdemo:setup_2",
       "execute if score #unloaded lwd.tmp matches 0 run return 0",
       "execute if score #tries lwd.tmp matches 120.. run say [lwdemo] SETUP FAILED: build area still not loaded after 120 s",
       "execute if score #tries lwd.tmp matches 120.. run return fail",
       "schedule function lwdemo:setup_wait 20t replace")
    # Settlement mode: the same hall on real (modded) terrain, e.g. the ATM10 Aeronautics server.
    # Leaves world-wide gamerules (keepInventory, traders, patrols, insomnia) as the server has them.
    fn("setup_settlement",
       "# One-time setup on a normal (non-flat) world: carves a level plateau at x -48..47, z -144..47,",
       f"# floor at y={FLOOR}, then builds the hall on it. Players spawn in the hall and walk out into the world.",
       "# Destructive for that area only: everything above the floor there is removed. Run once on a fresh world.",
       "gamerule commandModificationBlockLimit 100000",
       "gamerule spawnRadius 0",
       "forceload add -48 -144 47 47",
       f"setworldspawn {SPAWN[0]} {SPAWN[1]} {SPAWN[2]} 180",
       "scoreboard players set #terrain lwd.data 1",
       "scoreboard players set #tries lwd.tmp 0",
       "schedule function lwdemo:setup_wait 20t replace",
       "say [lwdemo] setup: settlement mode, waiting for the build area to load")
    # The plateau is carved one 16-block row of chunks per call, 5 ticks apart, so no single tick
    # changes millions of blocks. Each fill stays under commandModificationBlockLimit (16*16*255 = 65280).
    rows = list(range(-144, 48, 16))
    for i, z in enumerate(rows):
        lines = [f"# Plateau row {i + 1}/{len(rows)} (z {z}..{z + 15})."]
        for x in range(-48, 48, 16):
            lines += [f"fill {x} {Y} {z} {x + 15} 319 {z + 15} minecraft:air",
                      f"fill {x} {FLOOR - 8} {z} {x + 15} {FLOOR - 4} {z + 15} minecraft:stone",
                      f"fill {x} {FLOOR - 3} {z} {x + 15} {FLOOR - 1} {z + 15} minecraft:dirt",
                      f"fill {x} {FLOOR} {z} {x + 15} {FLOOR} {z + 15} minecraft:grass_block"]
        nxt = f"schedule function lwdemo:map/terrain/row_{i + 1} 5t replace" if i + 1 < len(rows) else \
            "schedule function lwdemo:setup_build 5t replace"
        fn(f"map/terrain/row_{i}", *lines, nxt)
    fn("setup_2",
       "# Settlement mode carves the plateau first and continues in setup_build; flat worlds build right away.",
       "execute if score #terrain lwd.data matches 1 run say [lwdemo] setup: carving the settlement plateau",
       "execute if score #terrain lwd.data matches 1 run return run function lwdemo:map/terrain/row_0",
       "function lwdemo:setup_build")
    fn("setup_build",
       "kill @e[type=minecraft:item,x=-48,y=-64,z=-144,dx=96,dy=400,dz=192]",
       "execute as @e[type=#lwdemo:hostile,x=-48,y=-64,z=-144,dx=96,dy=400,dz=192] run tp @s ~ -200 ~",
       "execute if score #terrain lwd.data matches 1 run scoreboard players set #settle lwd.tmp 1",
       "scoreboard players set #terrain lwd.data 0",
       "scoreboard players set #built lwd.data 0",
       "function lwdemo:map/world",
       "execute unless score #built lwd.data matches 1 run say [lwdemo] SETUP FAILED: lwdemo:map/world did not run. The datapack is incomplete; rebuild it with tools/demo/build_demo_pack.py.",
       "execute unless score #built lwd.data matches 1 run return fail",
       "function lwdemo:flag/reset",
       "time set day",
       "execute if score #settle lwd.tmp matches 1 run function lwdemo:map/safezone",
       "scoreboard players set #settle lwd.tmp 0",
       "forceload remove -48 -144 47 47",
       "forceload add -16 -128 15 15",
       "say [lwdemo] setup: build complete")
    fn("flag/reset",
       f"clear @a {FLAG_PRED}",
       "kill @e[type=minecraft:item,tag=lwd.flag_item]",
       f"setblock {PEDESTAL[0]} {PEDESTAL[1] + 1} {PEDESTAL[2]} minecraft:white_banner[rotation=0]{FLAG_BLOCK_NBT}",
       f"setblock {ALTAR[0]} {ALTAR[1] + 1} {ALTAR[2]} minecraft:air",
       "scoreboard players set #flag lwd.data 0",
       "scoreboard players set #ambush lwd.data 0",
       "execute if score #trial lwd.data matches 1 run function lwdemo:trial/end_common")
    fn("admin/reset_me",
       "# Run as a player (op) to replay onboarding from scratch.",
       *[f"tag @s remove lwd.c.{c[0]}" for c in CLASSES],
       *[f"attribute @s minecraft:{a} modifier remove lwdemo:class_passive" for a in sorted({c[8][0] for c in CLASSES if c[8]})],
       f"clear @s {SIGIL_PRED}",
       "advancement revoke @s from lwdemo:root",
       "tag @s remove lwd.joined")
    fn("admin/marks_100", "scoreboard players add @s lwd.marks 100")
    fn("admin/night", "time set night")
    fn("admin/status",
       say("@s", PREFIX, "flag=", {"score": {"name": "#flag", "objective": "lwd.data"}}, " (0 pedestal, 1 carried, 2 dropped, 3 planted) trial=",
           {"score": {"name": "#trial", "objective": "lwd.data"}}, " wave=", {"score": {"name": "#wave", "objective": "lwd.data"}},
           " ward=", {"score": {"name": "#ward", "objective": "lwd.data"}}, " data v", {"score": {"name": "#version", "objective": "lwd.data"}}))
    fn("uninstall",
       "# Removes scoreboards, bossbar and helper entities. Does not touch built blocks.",
       "kill @e[tag=lwd.deco]", "kill @e[tag=lwd.keeper]", "kill @e[tag=lwd.siege]",
       "bossbar remove lwdemo:ward",
       "forceload remove all",
       *[f"scoreboard objectives remove {o}" for o in
         ["lwd.data", "lwd.marks", "lwd.class", "lwd.respecs", "lwd.cd", "lwd.tmp", "lwd.kills", "lwd.crate_ok", "lwd.trials",
          "lwd.used", "lwd.deaths", "lwd.alive", "lwd.dead", "lwd.leave", "lwd.menu", "lwd.buy", "lwd.sell", "lwd.pick", "lwd.flag", "lwd.trial", "lwd.crate"]
         + [f"lwd.q{n}" for n, *_ in QUESTS] + [f"lwd.k_{m}" for m, _ in KILL_OBJS]])

    # Self-test for headless servers: prints PASS/FAIL lines to the console via `say`.
    checks = [
        (f"block {PEDESTAL[0]} {PEDESTAL[1] + 1} {PEDESTAL[2]} minecraft:white_banner", "banner on pedestal"),
        (f"block {PEDESTAL[0]} {PEDESTAL[1]} {PEDESTAL[2] + 1} minecraft:dark_oak_wall_sign", "raise-banner sign"),
        (f"block {ALTAR[0]} {ALTAR[1]} {ALTAR[2]} minecraft:chiseled_polished_blackstone", "Threshold altar"),
        (f"block {ALTAR[0]} {ALTAR[1]} {ALTAR[2] + 1} minecraft:dark_oak_wall_sign", "trial sign"),
        (f"block {HALL['x1'] + 3} {Y} -12 minecraft:spruce_wall_sign", "west class shrine sign"),
        (f"block {HALL['x2'] - 3} {Y} 13 minecraft:spruce_wall_sign", "east class shrine sign"),
        (f"block -12 {Y} -21 minecraft:spruce_wall_sign", "armory sign"),
        (f"block 12 {Y} -21 minecraft:spruce_wall_sign", "exchange sign"),
        (f"block -20 {Y} -45 minecraft:wheat[age=7]", "wheat field"),
        ("entity @e[type=minecraft:armor_stand,tag=lwd.deco]", "class display stands"),
        ("entity @e[type=minecraft:text_display,tag=lwd.deco]", "floating labels"),
        ("entity @e[type=minecraft:marker,tag=lwd.pad.6]", "tower pad 6 marker"),
        (f"block {PADS[0][0]} {Y + 5} {PADS[0][1]} minecraft:air", "tower pad 1 headroom clear"),
        (f"block 0 {HALL['top'] + 18} 0 minecraft:deepslate_tile_slab", "roof ridge"),
        ("score #version lwd.data matches 1..", "data version record"),
        ("score #built lwd.data matches 1", "built flag"),
        ("block -40 200 -140 minecraft:air", "open sky over the settlement"),
        (f"block 40 {FLOOR - 2} 40 minecraft:dirt", "solid ground under the settlement"),
    ]
    lines = ["scoreboard players set #fail lwd.tmp 0"]
    for cond, label in checks:
        lines.append(f"execute if {cond} run say [lwdemo-selftest] PASS {label}")
        lines.append(f"execute unless {cond} run say [lwdemo-selftest] FAIL {label}")
        lines.append(f"execute unless {cond} run scoreboard players add #fail lwd.tmp 1")
    lines.append("execute store result score #n lwd.tmp if entity @e[type=minecraft:armor_stand,tag=lwd.deco]")
    lines.append("execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS 12 class stands")
    lines.append("execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL expected 12 class stands")
    lines.append("execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1")
    for what, path in [("main-hand item", "HandItems[0].id"), ("chest armour", "ArmorItems[2].id")]:
        lines.append("scoreboard players set #n lwd.tmp 0")
        lines.append(f"execute as @e[type=minecraft:armor_stand,tag=lwd.shrine] if data entity @s {path} run scoreboard players add #n lwd.tmp 1")
        lines.append(f"execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS 12 shrine stands show {what}")
        lines.append(f"execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL shrine stands missing {what}")
        lines.append("execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1")
    lines.append("scoreboard players set #n lwd.tmp 0")
    for i, c in enumerate(CLASSES):
        west = i < 6
        x = HALL["x1"] + 2 if west else HALL["x2"] - 2
        z = [-12, -7, -2, 3, 8, 13][i % 6]
        lines.append(f"execute positioned {x} {Y + 1} {z} if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1")
    lines.append("execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS all 12 class displays stand on their pedestals")
    lines.append("execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL some class displays are off their pedestals")
    lines.append("execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1")
    lines.append("execute if score #fail lwd.tmp matches 0 run say [lwdemo-selftest] ALL PASS")
    lines.append("execute unless score #fail lwd.tmp matches 0 run say [lwdemo-selftest] SOME FAILED")
    fn("test/selftest", *lines)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "pack/datapacks/livingworld_demo"
    gen_core(); gen_menus(); gen_classes(); gen_shops(); gen_quests(); gen_flag(); gen_campaign(); gen_build(); gen_sweep(); gen_setup_admin()
    files[f"data/{NS}/tags/entity_type/hostile.json"] = [json.dumps({"values": [f"minecraft:{m}" for m in HOSTILES]}, indent=2)]
    files[f"data/{NS}/tags/entity_type/friendly.json"] = [json.dumps({"values": [f"minecraft:{m}" for m in FRIENDLY]}, indent=2)]
    files[f"data/{NS}/tags/entity_type/undead.json"] = [json.dumps({"values": [f"minecraft:{m}" for m in UNDEAD]}, indent=2)]
    files["pack.mcmeta"] = [json.dumps({"pack": {"pack_format": 48, "description": "Living World demo: Hall of Beginnings (MC 1.21.1)"}}, indent=2)]
    if out.exists():
        shutil.rmtree(out)
    for rel, lines in files.items():
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(files)} files to {out}")


if __name__ == "__main__":
    main()
