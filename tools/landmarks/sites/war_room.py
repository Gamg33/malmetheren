"""Concept 02 - The War Room (Hearthvale roleplay interior), atlas footprint 24 x 20.

Stone hall with a wooden gallery, central campaign map table, heraldic banners, weapon racks,
armour displays, a forge corner and a ready board. Self-contained so it can stand next to
Wayfarer Hall or be placed inside a larger build. Entrance faces south (+z).
"""
from lwbuild import nbt
from lwbuild.shapes import (Palette, banner, double_door, fill, hanging_lantern, hip_roof, new_rng, put, walls,
                            window)
from lwbuild.structure import Structure

META = {
    "id": "war_room",
    "concept": "02",
    "name": "The War Room",
    "region": "hearthvale",
    "role": "Roleplay interior",
    "footprint": [24, 20],
}
PREVIEW_CUT = 12
EXTRA_VIEWS = {"interior": {"scale": 22, "clip": lambda x, y, z: y >= 13 or z == 19 or x == 23}}

GALLERY = 7  # gallery floor level
CEIL = 14


def armor_stand(s, x, z, y, facing_yaw, pieces):
    s.entities.append({
        "pos": nbt.TypedList(nbt.DOUBLE, [x + 0.5, y, z + 0.5]),
        "blockPos": nbt.TypedList(nbt.INT, [x, int(y), z]),
        "nbt": {
            "id": "minecraft:armor_stand",
            "Rotation": nbt.TypedList(nbt.FLOAT, [float(facing_yaw), 0.0]),
            "ArmorItems": nbt.TypedList(nbt.COMPOUND, [{"id": f"minecraft:{p}", "count": 1} for p in pieces]),
            "ShowArms": nbt.Byte(1),
        },
    })


def build():
    s = Structure(META["id"], (24, 26, 20))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 7), ("cracked_stone_bricks", 1), ("mossy_stone_bricks", 1),
                          ("andesite", 1)])
    floor = Palette(rng, [("polished_andesite", 3), ("stone_bricks", 3), ("andesite", 1), ("cobblestone", 1)])
    dark = "dark_oak_log"

    # floor and shell
    for x in range(24):
        for z in range(20):
            put(s, x, 0, z, floor)
    walls(s, 0, 1, 0, 23, CEIL, 19, stone)
    # timber pilasters on the inside of the long walls
    for x in (0, 23):
        for z in (4, 9, 14):
            for y in range(1, CEIL + 1):
                s.set(x, y, z, f"{dark}[axis=y]")
    for z in (0, 19):
        for x in (5, 11, 12, 18):
            for y in range(1, CEIL + 1):
                s.set(x, y, z, f"{dark}[axis=y]")
    # interior air
    for x in range(1, 23):
        for y in range(1, CEIL):
            for z in range(1, 19):
                s.set(x, y, z, "air")
    # ceiling with beams
    for x in range(1, 23):
        for z in range(1, 19):
            s.set(x, CEIL, z, "spruce_planks")
    for x in range(1, 23):
        for z in (4, 9, 14):
            s.set(x, CEIL - 1, z, "stripped_dark_oak_log[axis=x]")

    # carpet: red field with a gold border around the map table
    for x in range(4, 20):
        for z in range(5, 17):
            edge = x in (4, 19) or z in (5, 16)
            s.set(x, 1, z, "yellow_carpet" if edge else "red_carpet")

    # campaign map table
    tx0, tx1, tz0, tz1 = 8, 15, 8, 13
    for x in range(tx0, tx1 + 1):
        for z in range(tz0, tz1 + 1):
            s.set(x, 1, z, "dark_oak_planks")
    # map surface: simple procedural island map in carpets
    cx, cz = (tx0 + tx1) / 2, (tz0 + tz1) / 2
    for x in range(tx0, tx1 + 1):
        for z in range(tz0, tz1 + 1):
            d = ((x - cx) / 4.2) ** 2 + ((z - cz) / 3.0) ** 2 + rng.uniform(-0.25, 0.25)
            if x in (tx0, tx1) or z in (tz0, tz1):
                c = "brown_carpet"  # frame
            elif d > 0.85:
                c = "light_blue_carpet"
            elif d > 0.6:
                c = "yellow_carpet"
            elif d < 0.06:
                c = "white_carpet"
            elif d < 0.16:
                c = "gray_carpet"
            else:
                c = "green_carpet" if rng.random() < 0.6 else "lime_carpet"
            s.set(x, 2, z, c)
    s.set(11, 2, 10, "red_carpet")  # objective marker
    s.set(13, 3, 11, "candle[candles=1,lit=true]")
    # chairs around the table
    for x in range(tx0 + 1, tx1, 2):
        s.set(x, 1, tz0 - 1, "dark_oak_stairs[facing=north]")
        s.set(x, 1, tz1 + 1, "dark_oak_stairs[facing=south]")
    for z in range(tz0 + 1, tz1, 2):
        s.set(tx0 - 1, 1, z, "dark_oak_stairs[facing=west]")
        s.set(tx1 + 1, 1, z, "dark_oak_stairs[facing=east]")
    # brass globe / navigator's instrument at the table end
    s.set(tx1 + 2, 1, tz0, "dark_oak_fence")
    s.set(tx1 + 2, 2, tz0, "waxed_copper_bulb[lit=true]")

    # chandelier: ring of lanterns on chains
    for x, z in ((10, 9), (13, 9), (10, 12), (13, 12)):
        for y in range(CEIL - 3, CEIL):
            s.set(x, y, z, "chain")
        s.set(x, CEIL - 4, z, "lantern[hanging=true]")
    for x in range(10, 14):
        for z in (9, 12):
            if x in (11, 12):
                s.set(x, CEIL - 3, z, "dark_oak_trapdoor[half=top,facing=north]")
    for z in (10, 11):
        for x in (10, 13):
            s.set(x, CEIL - 3, z, "dark_oak_trapdoor[half=top,facing=west]")

    # west wall: weapon racks below heraldic shields (banners)
    for z in range(5, 15):
        if z in (9,):
            continue
        s.set(1, 1, z, "spruce_slab[type=top]")
        s.set(1, 2, z, "lightning_rod" if z % 2 else "iron_bars")
        if z % 2 == 0:
            s.set(1, 3, z, "spruce_trapdoor[facing=east,open=true]")
    for z, color, emblem in ((6, "red", "cross"), (8, "blue", "flower"), (11, "yellow", "skull"),
                             (13, "green", "creeper")):
        banner(s, 1, 5, z, color, "east", [("border", "black"), (emblem, "white")])
    # two war banners on the north wall
    for x, color in ((3, "red"), (20, "red")):
        banner(s, x, CEIL - 2, 1, color, "south", [("border", "yellow"), ("stripe_center", "yellow"),
                                                   ("triangle_top", "black")])

    # armour displays (armour stands, north-west)
    for x in (3, 6):
        s.set(x, 1, 2, "polished_andesite_slab[type=bottom]")
    armor_stand(s, 3, 2, 1.5, 0, ["iron_boots", "iron_leggings", "iron_chestplate", "iron_helmet"])
    armor_stand(s, 6, 2, 1.5, 0, ["chainmail_boots", "chainmail_leggings", "chainmail_chestplate",
                                  "chainmail_helmet"])

    # gallery along north, east and west walls
    for x in range(1, 23):
        for z in range(1, 19):
            on_gallery = z <= 3 or x <= 2 or x >= 20
            if on_gallery:
                s.set(x, GALLERY, z, "spruce_planks")
    for x in range(3, 20):
        s.set(x, GALLERY, 4, "dark_oak_stairs[facing=north,half=top]")
        s.set(x, GALLERY + 1, 4, "dark_oak_fence")
    for z in range(4, 19):
        s.set(3, GALLERY, z, "dark_oak_stairs[facing=west,half=top]")
        s.set(3, GALLERY + 1, z, "dark_oak_fence")
        s.set(19, GALLERY, z, "dark_oak_stairs[facing=east,half=top]")
        s.set(19, GALLERY + 1, z, "dark_oak_fence")
    # gallery posts
    for x, z in ((3, 4), (19, 4), (3, 11), (19, 11), (3, 18), (19, 18), (11, 4)):
        for y in range(1, GALLERY + 2):
            s.set(x, y, z, f"{dark}[axis=y]")
    # bookshelves and a desk on the gallery
    for x in range(5, 19):
        if x not in (11, 12):
            s.set(x, GALLERY + 1, 1, "bookshelf")
            s.set(x, GALLERY + 2, 1, "bookshelf")
    s.set(11, GALLERY + 1, 2, "lectern[facing=south]")
    s.set(12, GALLERY + 1, 2, "cartography_table")
    # staircase to the gallery along the east wall (south-east corner going north)
    for i in range(GALLERY):
        z = 17 - i
        for x in (20, 21, 22):
            s.set(x, i + 1, z, "spruce_stairs[facing=north]")
            for y in range(1, i + 1):
                s.set(x, y, z, "spruce_planks")
            for y in range(i + 2, GALLERY + 1):
                if s.name_at(x, y, z) == "spruce_planks":
                    s.set(x, y, z, "air")
    for z in range(11, 19):
        for x in (20, 21, 22):
            if s.name_at(x, GALLERY, z) == "spruce_planks":
                s.set(x, GALLERY, z, "air")
    for i in range(GALLERY):  # handrail along the open side of the staircase
        s.set(19, i + 2, 17 - i, "dark_oak_fence")

    # forge corner (north-east under the gallery)
    fill(s, 19, 1, 1, 22, 4, 1, "bricks")
    s.set(21, 1, 2, "blast_furnace[facing=south,lit=true]")
    s.set(20, 1, 2, "campfire[lit=true]")
    s.set(22, 1, 2, "anvil[facing=east]")
    s.set(19, 1, 3, "grindstone[face=floor,facing=east]")
    s.set(20, 1, 3, "smithing_table")

    # ready board (south wall, west of the door): signs for party roles
    roles = ['"Vanguard"', '"Striker"', '"Arcanist"', '"Warden"', '"Scout"', '"Healer"']
    for i, x in enumerate(range(3, 9)):
        s.set(x, 3, 18, "spruce_planks")
        s.set(x, 4, 18, "spruce_planks")
        s.set(x, 3, 17, "spruce_wall_sign[facing=north]",
              {"id": "minecraft:sign", "is_waxed": nbt.Byte(1),
               "front_text": {"messages": ['""', roles[i], '"[ ready ]"', '""'], "color": "black",
                              "has_glowing_text": nbt.Byte(0)},
               "back_text": {"messages": ['""', '""', '""', '""'], "color": "black",
                             "has_glowing_text": nbt.Byte(0)}})
    s.set(5, 5, 17, "spruce_wall_sign[facing=north]",
          {"id": "minecraft:sign", "is_waxed": nbt.Byte(1),
           "front_text": {"messages": ['""', '"READY BOARD"', '""', '""'], "color": "black",
                          "has_glowing_text": nbt.Byte(1)},
           "back_text": {"messages": ['""', '""', '""', '""'], "color": "black",
                         "has_glowing_text": nbt.Byte(0)}})
    # supply chests
    for x in (14, 15, 16, 17):
        s.set(x, 1, 18, "barrel[facing=north]" if x % 2 else "chest[facing=north]")

    # entrance and windows
    for y in (1, 2, 3):
        for x in (11, 12):
            s.set(x, y, 19, "air")
    double_door(s, 11, 1, 19, "dark_oak", "south")
    s.set(11, 3, 19, "dark_oak_stairs[facing=east,half=top]")
    s.set(12, 3, 19, "dark_oak_stairs[facing=west,half=top]")
    # tall arched window on the north wall above the gallery
    for x in range(9, 15):
        for y in range(GALLERY + 1, CEIL - 1):
            s.set(x, y, 0, "glass_pane")
    for x in (9, 14):
        s.set(x, CEIL - 2, 0, "stone_bricks")
    window(s, 0, 3, 6, 2, 3, "z")
    window(s, 0, 3, 12, 2, 3, "z")
    window(s, 23, GALLERY + 2, 6, 2, 3, "z")
    # wall lanterns
    for x, z in ((2, 10), (21, 10), (8, 17), (15, 17)):
        hanging_lantern(s, x, CEIL - 1 if s.name_at(x, CEIL - 1, z) else CEIL, z, chain=1)
    for x, z in ((6, 3), (17, 3)):
        hanging_lantern(s, x, CEIL, z, chain=2)

    # exterior detailing
    for x in range(24):
        for z in (0, 19):
            if s.name_at(x, 1, z) != "dark_oak_door":
                s.set(x, 1, z, "cobblestone" if rng.random() < 0.6 else "mossy_cobblestone")
            s.set(x, GALLERY, z, "stripped_dark_oak_log[axis=x]")
    for z in range(20):
        for x in (0, 23):
            s.set(x, 1, z, "cobblestone" if rng.random() < 0.6 else "mossy_cobblestone")
            s.set(x, GALLERY, z, "stripped_dark_oak_log[axis=z]")
    window(s, 15, 3, 19, 2, 3, "x")
    window(s, 15, GALLERY + 2, 19, 2, 3, "x")
    window(s, 7, GALLERY + 2, 19, 2, 3, "x")
    for x in (10, 13):
        s.set(x, 3, 20 - 1, "stone_bricks")
    banner(s, 11, 5, 18, "red", "north", [("border", "yellow"), ("stripe_center", "yellow")])

    # roof
    fill(s, 0, CEIL + 1, 0, 23, CEIL + 1, 19, "stone_brick_slab[type=bottom]")
    hip_roof(s, 0, 0, 23, 19, CEIL + 1, "deepslate_tile_stairs", overhang=1)
    # chimney for the forge
    fill(s, 21, CEIL + 1, 1, 22, CEIL + 8, 2, "bricks")
    s.set(21, CEIL + 8, 1, "campfire[lit=true]")

    s.finalize()
    return s
