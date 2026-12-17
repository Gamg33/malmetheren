"""Concept 01 - Wayfarer Hall (Hearthvale starter hub), atlas footprint 64 x 52.

Timber-framed guild hall on a raised stone plinth, bell tower on the east side, market square
with stalls and a contract board in front, guild quarters upstairs.
Front faces south (+z).
"""
from lwbuild.shapes import (Palette, awning_stall, banner, door, double_door, fill, gable_roof, hanging_lantern,
                            lamp_post, new_rng, put, scatter, spire, stair_flight, timber_walls, walls, window)
from lwbuild.structure import Structure

META = {
    "id": "wayfarer_hall",
    "concept": "01",
    "name": "Wayfarer Hall",
    "region": "hearthvale",
    "role": "Starter hub",
    "footprint": [64, 52],
}

G = 3  # ground surface level; y < G is foundation skirt
FLOOR1 = G + 4  # hall ground floor (top of plinth)
FLOOR2 = FLOOR1 + 6
EAVE = FLOOR2 + 6


def build():
    s = Structure(META["id"], (64, 64, 52))
    rng = new_rng(META["id"])
    cobble = Palette(rng, [("stone_bricks", 6), ("cobblestone", 3), ("andesite", 2), ("mossy_stone_bricks", 1),
                           ("cracked_stone_bricks", 1)])
    paving = Palette(rng, [("stone_bricks", 4), ("polished_andesite", 3), ("cobblestone", 2), ("andesite", 2),
                           ("gravel", 1)])
    warm_path = Palette(rng, [("packed_mud", 3), ("mud_bricks", 3), ("bricks", 1), ("terracotta", 1)])
    plaster = "mushroom_stem"
    dark = "dark_oak_log"

    # ---------------- ground ----------------
    fill(s, 0, 0, 0, 63, G - 2, 51, "dirt")
    fill(s, 0, G - 1, 0, 63, G - 1, 51, "dirt")
    fill(s, 0, G - 1, 0, 63, G - 1, 51, "grass_block")
    for x in range(64):
        for z in range(30, 52):
            put(s, x, G - 1, z, paving)
    # warm path from the steps down the square, widening to the south edge
    for z in range(36, 52):
        w = 3 + (z - 36) // 4
        for x in range(32 - w, 32 + w):
            put(s, x, G - 1, z, warm_path)
    # cross path east-west through the market
    for x in range(4, 60):
        for z in (42, 43):
            if rng.random() < 0.8:
                put(s, x, G - 1, z, warm_path)

    # ---------------- main hall plinth ----------------
    fill(s, 10, G, 8, 49, FLOOR1 - 1, 29, cobble)
    fill(s, 24, G, 8, 39, FLOOR1 - 1, 32, cobble)  # central projection + landing
    # plinth cap
    for x in range(10, 50):
        for z in (29, 8):
            if not (24 <= x <= 39 and z == 29):
                s.set(x, FLOOR1 - 1, z, "polished_andesite")
    # grand stairs from the square up to the landing (z 33..35)
    stair_flight(s, 25, 38, 35, G, 4, "north", "stone_brick_stairs", fill_below=None)
    # fix: flight climbs north: step i at z=35-i, y=G+i ; fill beneath
    for i in range(4):
        for x in range(25, 39):
            for yy in range(G, G + i):
                s.set(x, yy, 35 - i, "stone_bricks")
    # stair cheek walls with lamp pillars
    for x in (24, 39):
        for i, z in enumerate(range(35, 31, -1)):
            for yy in range(G, G + i + 2):
                put(s, x, yy, z, cobble)
        s.set(x, G + 2, 35, "stone_brick_wall")
        s.set(x, G + 3, 35, "lantern")
    # landing floor
    fill(s, 25, FLOOR1 - 1, 32, 38, FLOOR1 - 1, 32, "polished_andesite")

    # ---------------- main hall body ----------------
    # floors
    fill(s, 11, FLOOR1 - 1, 9, 48, FLOOR1 - 1, 28, "spruce_planks")
    fill(s, 25, FLOOR1 - 1, 29, 38, FLOOR1 - 1, 31, "spruce_planks")
    # ground storey: stone lower course + timber frame with plank infill
    timber_walls(s, 10, FLOOR1, 8, 49, FLOOR2 - 1, 29, dark, "spruce_planks", beam="stripped_dark_oak_log")
    # upper storey jettied out by 1 on north and south
    timber_walls(s, 10, FLOOR2, 7, 49, EAVE - 1, 30, dark, plaster, beam="stripped_dark_oak_log")
    fill(s, 11, FLOOR2 - 1, 8, 48, FLOOR2 - 1, 29, "spruce_planks")
    for x in range(10, 50):  # jetty brackets
        s.set(x, FLOOR2 - 1, 30, "dark_oak_stairs[facing=north,half=top]")
        s.set(x, FLOOR2 - 1, 7, "dark_oak_stairs[facing=south,half=top]")
    # diagonal braces on the upper plaster panels (decorative)
    for x0 in range(11, 49, 4):
        if x0 + 2 <= 48:
            for z, f in ((30, "south"), (7, "north")):
                s.set(x0, EAVE - 2, z, "dark_oak_planks")
                s.set(x0 + 2, EAVE - 2, z, "dark_oak_planks")

    # central projection (taller, faces the square)
    timber_walls(s, 24, FLOOR1, 26, 39, FLOOR2 - 1, 31, dark, "spruce_planks", beam="stripped_dark_oak_log")
    timber_walls(s, 24, FLOOR2, 26, 39, EAVE + 2, 31, dark, plaster, beam="stripped_dark_oak_log")
    # open up the projection's back wall into the hall
    fill(s, 25, FLOOR1, 26, 38, EAVE + 2, 26, "air")
    fill(s, 25, FLOOR2 - 1, 27, 38, FLOOR2 - 1, 30, "spruce_planks")
    fill(s, 25, FLOOR1, 27, 38, FLOOR2 - 2, 30, "air")
    fill(s, 25, FLOOR2, 27, 38, EAVE + 2, 30, "air")

    # entrance: double doors under an arch, flanked by lanterns
    fill(s, 30, FLOOR1, 31, 33, FLOOR1 + 3, 31, "air")
    double_door(s, 30, FLOOR1, 31, "spruce", "south")
    double_door(s, 32, FLOOR1, 31, "spruce", "south")
    for x in (30, 31, 32, 33):
        s.set(x, FLOOR1 + 2, 31, "spruce_planks" if x in (30, 33) else "dark_oak_planks")
    s.set(30, FLOOR1 + 2, 31, "dark_oak_stairs[facing=east,half=top]")
    s.set(33, FLOOR1 + 2, 31, "dark_oak_stairs[facing=west,half=top]")
    s.set(31, FLOOR1 + 2, 31, "spruce_trapdoor[facing=south,half=top]")
    s.set(32, FLOOR1 + 2, 31, "spruce_trapdoor[facing=south,half=top]")
    fill(s, 29, FLOOR1 + 3, 31, 34, FLOOR1 + 3, 31, "stripped_dark_oak_log[axis=x]")
    for x in (28, 35):
        s.set(x, FLOOR1 + 1, 32, "dark_oak_fence")
        s.set(x, FLOOR1 + 2, 32, "lantern")
    # porch roof over the door
    for x in range(28, 36):
        s.set(x, FLOOR1 + 4, 32, "dark_oak_stairs[facing=north]")

    # windows: ground floor (tall), upper floor (pairs with flower boxes)
    for x in list(range(12, 23, 4)) + list(range(41, 49, 4)):
        window(s, x + 1, FLOOR1 + 1, 29, 2, 3, "x", sill="spruce_stairs", facing="south")
        window(s, x + 1, FLOOR1 + 1, 8, 2, 3, "x")
        window(s, x + 1, FLOOR2 + 1, 30, 2, 2, "x")
        window(s, x + 1, FLOOR2 + 1, 7, 2, 2, "x")
        for xx in (x + 1, x + 2):  # flower boxes under upper windows
            s.set(xx, FLOOR2, 31, "spruce_trapdoor[facing=south,open=false,half=top]")
    for x in (25, 26, 37, 38):
        window(s, x, FLOOR1 + 1, 31, 1, 3, "x")
    for x in (26, 28, 35, 37):
        window(s, x, FLOOR2 + 1, 31, 1, 3, "x")
    window(s, 30, FLOOR2 + 4, 31, 4, 1, "x")
    for z in (12, 16, 20, 24):
        window(s, 10, FLOOR1 + 1, z + 1, 2, 3, "z")
        window(s, 49, FLOOR1 + 1, z + 1, 2, 3, "z")
        window(s, 10, FLOOR2 + 1, z + 1, 2, 2, "z")

    # big guild banners on the central projection
    for x in (31, 32):
        banner(s, x, FLOOR2 + 2, 32, "red", "south", [("border", "yellow"), ("circle", "yellow"),
                                                        ("cross", "yellow"), ("flower", "red")])
    # vines / flowers hanging from the jetty
    for x in range(11, 49):
        if rng.random() < 0.35 and s.name_at(x, FLOOR2 - 2, 30) in (None, "air"):
            s.set(x, FLOOR2 - 2, 30, "vine[north=true]")
            if rng.random() < 0.5:
                s.set(x, FLOOR2 - 3, 30, "vine[north=true]")

    # ---------------- roofs ----------------
    roof = "deepslate_tile_stairs"
    top = gable_roof(s, 10, 7, 49, 30, EAVE, roof, ridge="x", overhang=1, gable=plaster,
                     underside="dark_oak_stairs[facing=south,half=top]")
    # trim: dark beams on gable ends
    for z in range(7, 31):
        for x in (10, 49):
            for yy in range(EAVE, top):
                if s.name_at(x, yy, z) == plaster and (z - 7) % 6 == 0:
                    s.set(x, yy, z, f"{dark}[axis=y]")
    # cross gable over the central projection, ridge north-south, rising above the main ridge
    gable_roof(s, 24, 18, 39, 31, EAVE + 3, roof, ridge="z", overhang=2, gable=plaster, steep=True)
    # small round window in the front gable
    fill(s, 30, EAVE + 7, 31, 33, EAVE + 9, 31, "glass_pane")
    fill(s, 31, EAVE + 11, 31, 32, EAVE + 12, 31, "glass_pane")
    # timber framing on the front gable face
    for y in range(EAVE + 3, EAVE + 20):
        for x in range(24, 40):
            if s.name_at(x, y, 31) == plaster:
                if (x - 24) % 3 == 0:
                    s.set(x, y, 31, f"{dark}[axis=y]")
                elif y in (EAVE + 6, EAVE + 10):
                    s.set(x, y, 31, "stripped_dark_oak_log[axis=x]")
    # chimney on the west part of the roof
    fill(s, 16, FLOOR1, 9, 17, top + 2, 10, cobble)
    fill(s, 16, FLOOR1, 9, 17, FLOOR1 + 2, 9, cobble)
    for x in (16, 17):
        for z in (9, 10):
            s.set(x, top + 3, z, "stone_brick_wall")
    s.set(16, top + 2, 9, "campfire[lit=true,signal_fire=false]")
    for dx in (14, 43):
        walls(s, dx, EAVE + 2, 26, dx + 3, EAVE + 4, 30, plaster)
        fill(s, dx + 1, EAVE + 2, 27, dx + 2, EAVE + 4, 30, "air")
        window(s, dx + 1, EAVE + 2, 30, 2, 2, "x")
        gable_roof(s, dx, 25, dx + 3, 30, EAVE + 5, roof, ridge="z", overhang=1, gable=plaster, steep=True)

    # ---------------- bell tower (east) ----------------
    tx0, tz0, tx1, tz1 = 50, 11, 56, 17
    tower_top = 40
    bel0 = 35
    for y in range(G, tower_top):
        for x in range(tx0, tx1 + 1):
            for z in range(tz0, tz1 + 1):
                if x in (tx0, tx1) or z in (tz0, tz1):
                    corner = x in (tx0, tx1) and z in (tz0, tz1)
                    put(s, x, y, z, "stone_bricks" if corner else cobble)
    # door from the hall into the tower
    fill(s, 50, FLOOR1, 13, 50, FLOOR1 + 1, 13, "air")
    fill(s, 49, FLOOR1, 13, 49, FLOOR1 + 1, 13, "air")
    # tower floors and ladder
    for y in (FLOOR1 - 1, FLOOR2 - 1, EAVE, 26, bel0 - 1):
        fill(s, tx0 + 1, y, tz0 + 1, tx1 - 1, y, tz1 - 1, "spruce_planks")
        s.set(tx1 - 1, y, tz0 + 1, "air")
    for y in range(FLOOR1, bel0):
        s.set(tx1 - 1, y, tz0 + 1, "ladder[facing=south]")
    # slit windows
    for y in (FLOOR1 + 2, FLOOR2 + 2, EAVE + 3, 29):
        s.set(53, y, tz1, "glass_pane")
        s.set(53, y + 1, tz1, "glass_pane")
        s.set(tx1, y, 14, "glass_pane")
    # tower banner
    for x in (53,):
        banner(s, x, 26, tz1 + 1, "red", "south", [("border", "yellow"), ("circle", "yellow"), ("cross", "yellow")])
    # belfry: open arches with timber posts
    for y in range(bel0, bel0 + 4):
        for x in range(tx0, tx1 + 1):
            for z in range(tz0, tz1 + 1):
                if x in (tx0, tx1) or z in (tz0, tz1):
                    if x in (tx0, tx1) and z in (tz0, tz1):
                        s.set(x, y, z, f"{dark}[axis=y]")
                    else:
                        s.set(x, y, z, "air")
        for x in range(tx0 + 1, tx1):
            for z in (tz0, tz1):
                if y == bel0:
                    s.set(x, y, z, "dark_oak_fence")
                if y == bel0 + 3:
                    s.set(x, y, z, "dark_oak_slab[type=top]")
        for z in range(tz0 + 1, tz1):
            for x in (tx0, tx1):
                if y == bel0:
                    s.set(x, y, z, "dark_oak_fence")
                if y == bel0 + 3:
                    s.set(x, y, z, "dark_oak_slab[type=top]")
    fill(s, tx0, bel0 + 4, tz0, tx1, bel0 + 4, tz1, "stripped_dark_oak_log[axis=x]")
    fill(s, tx0 + 1, bel0 + 4, tz0 + 1, tx1 - 1, bel0 + 4, tz1 - 1, "dark_oak_planks")
    s.set(53, bel0 + 3, 14, "bell[attachment=ceiling,facing=south]")
    s.set(53, bel0 + 3, 14, "dark_oak_planks")
    s.set(53, bel0 + 2, 14, "bell[attachment=ceiling,facing=south]")
    # spire
    spire(s, 53, 14, 4, bel0 + 5, roof, "deepslate_tiles", height_per_ring=3,
          tip=["lightning_rod", "red_banner[rotation=4]"])

    # ---------------- west wing ----------------
    fill(s, 1, G, 13, 9, FLOOR1 - 2, 27, cobble)
    fill(s, 2, FLOOR1 - 2, 14, 9, FLOOR1 - 2, 26, "spruce_planks")
    timber_walls(s, 1, FLOOR1 - 1, 13, 9, FLOOR2, 27, dark, plaster, beam="stripped_dark_oak_log")
    gable_roof(s, 1, 13, 9, 27, FLOOR2 + 1, roof, ridge="z", overhang=1, gable=plaster)
    for z in (16, 20, 24):
        window(s, 1, FLOOR1, z, 2, 2, "z")
    double_door(s, 4, FLOOR1 - 1, 27, "spruce", "south")
    stair_flight(s, 4, 5, 29, G, 2, "north", "stone_brick_stairs")
    s.set(4, G, 28, "stone_bricks")
    s.set(5, G, 28, "stone_bricks")
    # wing connects to the hall
    fill(s, 10, FLOOR1, 18, 10, FLOOR1 + 1, 18, "air")
    fill(s, 9, FLOOR1, 18, 9, FLOOR1 + 1, 18, "air")
    fill(s, 9, FLOOR1 - 1, 18, 10, FLOOR1 - 1, 18, "spruce_planks")

    # ---------------- interior: ground floor ----------------
    for x in range(11, 49):
        for z in range(9, 29):
            for y in range(FLOOR1, FLOOR2 - 1):
                if s.get(x, y, z) is None:
                    s.set(x, y, z, "air")
    # red carpet runner from the door to the contract desk
    for z in range(12, 31):
        for x in (31, 32):
            s.set(x, FLOOR1, z, "red_carpet")
    # contract desk at the back
    for x in range(26, 38):
        s.set(x, FLOOR1, 11, "spruce_planks" if x % 3 else "barrel[facing=up]")
        if x % 2:
            s.set(x, FLOOR1 + 1, 11, "spruce_slab[type=bottom]")
    s.set(31, FLOOR1, 10, "lectern[facing=south]")
    s.set(32, FLOOR1 + 1, 11, "lantern")
    for x in (28, 35):
        banner(s, x, FLOOR1 + 3, 9, "red", "south", [("border", "yellow"), ("circle", "yellow")])
    # long tables with benches either side of the runner
    for tx in (17, 41):
        for z in range(14, 25):
            s.set(tx, FLOOR1, z, "spruce_fence")
            s.set(tx, FLOOR1, z, "dark_oak_slab[type=top]")
            s.set(tx - 1, FLOOR1, z, "spruce_stairs[facing=west]")
            s.set(tx + 1, FLOOR1, z, "spruce_stairs[facing=east]")
        for z in (15, 19, 23):
            s.set(tx, FLOOR1 + 1, z, "candle[candles=3,lit=true]")
    # class mentor alcoves along the north wall (fighter, wizard, cleric, ranger stations)
    for x, block in ((13, "anvil[facing=south]"), (20, "enchanting_table"), (43, "brewing_stand"),
                     (46, "fletching_table")):
        s.set(x, FLOOR1, 9, block)
        banner(s, x, FLOOR1 + 3, 9, {13: "gray", 20: "blue", 43: "yellow", 46: "green"}[x], "south",
               [("border", "black")])
    # fireplace on the west wall
    fill(s, 11, FLOOR1, 13, 11, FLOOR1 + 4, 16, "stone_bricks")
    s.set(11, FLOOR1, 14, "campfire[lit=true,facing=east]")
    s.set(11, FLOOR1, 15, "campfire[lit=true,facing=east]")
    fill(s, 11, FLOOR1 + 1, 14, 11, FLOOR1 + 1, 15, "air")
    s.set(12, FLOOR1 + 2, 14, "stone_brick_stairs[facing=west,half=top]")
    s.set(12, FLOOR1 + 2, 15, "stone_brick_stairs[facing=west,half=top]")
    # chandeliers
    for cx, cz in ((20, 18), (31, 19), (43, 18)):
        hanging_lantern(s, cx, FLOOR2 - 1, cz, chain=1)
    for x in range(12, 48, 6):
        hanging_lantern(s, x, FLOOR2 - 1, 26, chain=0)
    # stairs up to the guild quarters (east end, along the back wall)
    for i in range(6):
        s.set(47 - i, FLOOR1 + i, 10, "spruce_stairs[facing=west]")
        s.set(47 - i, FLOOR1 + i, 9, "spruce_stairs[facing=west]")
        for yy in range(FLOOR1, FLOOR1 + i):
            s.set(47 - i, yy, 10, "spruce_planks")
            s.set(47 - i, yy, 9, "spruce_planks")
    fill(s, 40, FLOOR2 - 1, 9, 47, FLOOR2 - 1, 10, "air")

    # ---------------- interior: guild quarters (upper floor) ----------------
    for x in range(11, 49):
        for z in range(8, 30):
            for y in range(FLOOR2, EAVE):
                if s.get(x, y, z) is None:
                    s.set(x, y, z, "air")
    # railing around the stairwell
    for x in range(40, 48):
        s.set(x, FLOOR2, 11, "spruce_fence")
    # central corridor x 11..48 at z 17..20; rooms north and south
    for x in range(11, 49):
        for z in (16, 21):
            for y in range(FLOOR2, EAVE):
                if x % 7 == 4:
                    s.set(x, y, z, f"{dark}[axis=y]")
                else:
                    s.set(x, y, z, "spruce_planks")
    for x0 in range(11, 47, 7):
        for z0, zw, fz in ((12, 16, "north"), (22, 21, "south")):
            # partition walls between rooms
            for z in range(min(z0, zw), max(z0, zw) + 1) if fz == "north" else range(22, 30):
                for y in range(FLOOR2, EAVE):
                    if x0 + 6 <= 48:
                        s.set(x0 + 6, y, z, "spruce_planks")
            # door to corridor
            fill(s, x0 + 3, FLOOR2, zw, x0 + 3, FLOOR2 + 1, zw, "air")
            # bed + chest + lantern
            bz = (z0 if fz == "north" else 28)
            if fz == "north":
                s.set(x0 + 1, FLOOR2, 12, "red_bed[facing=north,part=head]")
                s.set(x0 + 1, FLOOR2, 13, "red_bed[facing=north,part=foot]")
            else:
                s.set(x0 + 1, FLOOR2, 28, "red_bed[facing=south,part=head]")
                s.set(x0 + 1, FLOOR2, 27, "red_bed[facing=south,part=foot]")
            s.set(x0 + 4, FLOOR2, bz, "chest[facing=south]" if fz == "north" else "chest[facing=north]")
            s.set(x0 + 5, FLOOR2, bz, "barrel[facing=up]")
            s.set(x0 + 5, FLOOR2 + 1, bz, "lantern")
    for x in range(13, 48, 7):
        hanging_lantern(s, x, EAVE, 18, chain=0)
    # projection room above the entrance: briefing balcony
    s.set(31, FLOOR2, 29, "cartography_table")
    s.set(32, FLOOR2, 29, "lectern[facing=north]")

    # ---------------- market square ----------------
    awning_stall(s, 50, G, 34, 7, 4, ["red", "white"], goods=["", "melon", "pumpkin", "hay_block", ""])
    awning_stall(s, 50, G, 45, 7, 4, ["red", "white"], goods=["", "barrel[facing=up]", "cauldron", ""])
    awning_stall(s, 14, G, 35, 6, 4, ["blue", "white"], goods=["", "decorated_pot", "flower_pot", ""])
    awning_stall(s, 41, G, 36, 5, 3, ["red", "white"], goods=["", "beehive[facing=south]", ""])

    # contract board (west of the square)
    bx0, bx1, bz = 2, 10, 36
    for x in (bx0, bx1):
        for y in range(G, G + 5):
            s.set(x, y, bz, f"{dark}[axis=y]")
    fill(s, bx0 + 1, G + 1, bz, bx1 - 1, G + 3, bz, "spruce_planks")
    fill(s, bx0, G + 4, bz, bx1, G + 4, bz, "stripped_dark_oak_log[axis=x]")
    for x in range(bx0 - 1, bx1 + 2):
        s.set(x, G + 5, bz, "spruce_slab[type=bottom]")
    msgs = ['"Contracts"', '"Escort"', '"Survey"', '"Bounty"', '"Supply run"', '"Mentors"', '"Party wanted"']
    for i, x in enumerate(range(bx0 + 1, bx1)):
        for j, y in enumerate((G + 1, G + 2, G + 3)):
            if (i + j) % 2 == 0:
                text = msgs[(i + j * 3) % len(msgs)]
                s.set(x, y, bz + 1, "birch_wall_sign[facing=south]",
                      {"id": "minecraft:sign",
                       "front_text": {"messages": ['""', text, '""', '""'], "has_glowing_text": 0,
                                      "color": "black"},
                       "back_text": {"messages": ['""', '""', '""', '""'], "has_glowing_text": 0,
                                     "color": "black"},
                       "is_waxed": 1})
    for x in (bx0, bx1):
        s.set(x, G, bz + 2, "barrel[facing=up]")
        s.set(x, G + 1, bz + 2, "lantern")

    # lamp posts along the warm path and around the square
    for x, z in ((26, 38), (37, 38), (24, 46), (39, 46), (12, 44), (51, 41), (8, 30), (57, 30)):
        lamp_post(s, x, G, z, height=3)
    # flower beds along the plinth front
    for x0, x1 in ((11, 22), (41, 48)):
        for x in range(x0, x1 + 1):
            s.set(x, G - 1, 30, "grass_block")
            s.set(x, G - 1, 31, "grass_block")
        scatter(s, rng, x0, 30, x1, 31, G, ["allium", "allium", "lilac" and "tall:lilac", "cornflower", "azure_bluet",
                                            "short_grass", "lily_of_the_valley"], 0.85, need_below=("grass_block",))
    # crates and barrels around stalls
    for x, z in ((58, 38), (58, 39), (49, 49), (21, 39), (13, 39), (59, 46)):
        s.set(x, G, z, "barrel[facing=up]" if (x + z) % 2 else "composter")
    # bushes and small trees at the edges
    for x, z in ((1, 48), (62, 49), (1, 31), (62, 33)):
        fill(s, x - 1, G, z - 1, x + 1, G + 1, z + 1, "oak_leaves[persistent=true]")
        s.set(x, G, z, "oak_log[axis=y]")
    for x, z in ((2, 5), (60, 4), (6, 3), (58, 24), (60, 8)):
        for y in range(G, G + 6):
            s.set(x, y, z, "spruce_log[axis=y]")
        for r, yy in ((2, G + 4), (2, G + 5), (1, G + 6), (1, G + 7), (0, G + 8)):
            for dx in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    if abs(dx) + abs(dz) <= r + 1 and s.get(x + dx, yy, z + dz) is None:
                        s.set(x + dx, yy, z + dz, "spruce_leaves[persistent=true]")
    # flag poles on the main roof ends
    s.carve_unset(G)
    s.finalize()
    return s
