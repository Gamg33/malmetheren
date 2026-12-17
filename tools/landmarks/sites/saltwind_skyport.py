"""Concept 13 - Saltwind Skyport (Saltwind Coast aviation hub), atlas footprint 128 x 88.

A working coastal dock for player-built aircraft: three raised berths on stone and timber piers
out over the sea, a stone quay, a two-storey terminal with the customs board, a cargo warehouse,
a crane gantry, a repair yard with a scaffolded hull cradle and a harbour light. Berths are left
empty on purpose: they receive real Create Aeronautics ships. Sea to the south (+z).
"""
from lwbuild.kit import crane, gear, tree
from lwbuild.shapes import (Palette, banner, double_door, fill, gable_roof, hanging_lantern, lamp_post, new_rng,
                            put, spire, stair_flight, timber_walls, window)
from lwbuild.structure import Structure

META = {"id": "saltwind_skyport", "concept": "13", "name": "Saltwind Skyport", "region": "saltwind_coast",
        "role": "Aviation hub", "footprint": [128, 88]}
W = 4          # sea surface
G = 8          # quay / land level
B = G + 10     # berth deck level
SEA_Z = 50


def sign(lines):
    msgs = [f'"{t}"' if t else '""' for t in (lines + ["", "", "", ""])[:4]]
    return {"id": "minecraft:sign", "is_waxed": 1,
            "front_text": {"messages": msgs, "color": "black", "has_glowing_text": 0},
            "back_text": {"messages": ['""'] * 4, "color": "black", "has_glowing_text": 0}}


def build():
    s = Structure(META["id"], (128, 44, 88))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 5), ("cobblestone", 2), ("mossy_stone_bricks", 1), ("andesite", 2)])
    quay = Palette(rng, [("stone_bricks", 4), ("polished_andesite", 3), ("cobblestone", 1)])

    # land and sea
    fill(s, 0, 0, 0, 127, G - 2, SEA_Z - 1, "stone")
    fill(s, 0, G - 1, 0, 127, G - 1, SEA_Z - 1, "grass_block")
    for x in range(128):
        for z in range(SEA_Z, 88):
            s.set(x, 0, z, "sand")
            for y in range(1, W + 1):
                s.set(x, y, z, "water")
            for y in range(W + 1, G):
                s.set(x, y, z, "air")
    # quay along the shore
    for x in range(128):
        for z in range(42, SEA_Z + 3):
            for y in range(1, G):
                put(s, x, y, z, stone)
            put(s, x, G - 1, z, quay)
        if x % 8 == 3:
            s.set(x, G, SEA_Z + 2, "cobblestone_wall")
            s.set(x, G + 1, SEA_Z + 2, "chain")
    for x in range(0, 128, 12):
        lamp_post(s, x + 6, G, 44, post="dark_oak_fence", height=3)
    for x in range(10, 120):
        for z in range(0, 42):
            if 18 <= z <= 21 or x % 30 in (0, 1):
                put(s, x, G - 1, z, quay)

    # ---- three raised berths over the sea, with stairs from the quay
    for bx in (14, 52, 90):
        x0, x1, z0, z1 = bx, bx + 22, SEA_Z + 4, SEA_Z + 22
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                s.set(x, B - 1, z, "spruce_planks" if (x + z) % 5 else "stripped_spruce_log[axis=x]")
        for x in range(x0, x1 + 1, 6):
            for z in (z0, z1):
                for y in range(1, B - 1):
                    put(s, x, y, z, stone if y < W + 3 else "spruce_log[axis=y]")
        for x in range(x0, x1 + 1):  # railings with a gap at the outer end for the ship
            for z in (z0, z1):
                if not (z == z1 and x0 + 5 <= x <= x1 - 5):
                    s.set(x, B, z, "spruce_fence")
        for z in range(z0, z1 + 1):
            s.set(x0, B, z, "spruce_fence")
            s.set(x1, B, z, "spruce_fence")
        # landing marks
        for x in range(x0 + 4, x1 - 3):
            s.set(x, B - 1, (z0 + z1) // 2, "yellow_terracotta")
        for z in range(z0 + 3, z1 - 2):
            s.set((x0 + x1) // 2, B - 1, z, "yellow_terracotta")
        # mooring masts
        for x in (x0 + 2, x1 - 2):
            for y in range(B, B + 7):
                s.set(x, y, z1 - 2, "stripped_dark_oak_log[axis=y]")
            s.set(x, B + 7, z1 - 2, "lantern")
            banner(s, x, B + 5, z1 - 1, "red", "south", [("border", "white"), ("stripe_middle", "white")])
        for x in (x0 + 1, x1 - 1):
            s.set(x, B, z0 + 1, "barrel[facing=up]")
        # stairs along the quay, then a raised walkway out to the berth
        sx = x0 + 4
        stair_flight(s, 45, 46, sx, G, B - G, "east", "spruce_stairs", fill_below=None)
        for x in range(sx, sx + B - G):
            for z in (45, 46):
                for y in range(G, G + (x - sx)):
                    s.set(x, y, z, "spruce_planks" if y == G + (x - sx) - 1 else "air")
        wx = sx + B - G
        for z in range(45, z0):
            for x in (wx, wx + 1):
                s.set(x, B - 1, z, "spruce_planks")
            s.set(wx - 1, B, z, "spruce_fence")
            s.set(wx + 2, B, z, "spruce_fence")
            if z % 4 == 0:
                for y in range(1, B - 1):
                    if s.name_at(wx, y, z) in (None, "air", "water"):
                        s.set(wx, y, z, "spruce_log[axis=y]")
        sx = wx
        s.set(sx - 1, B, z0, "lantern")
        s.set(sx + 4, B, z0, "lantern")
        sig = s.inside(sx - 1, B, z0 - 1)
        if sig:
            s.set(sx - 1, B + 1, z0 - 1, "oak_sign[rotation=8]",
                  sign(["Berth " + {14: "I", 52: "II", 90: "III"}[bx], "Report to", "customs"]))

    # ---- terminal (customs and contracts), two storeys
    tx0, tz0, tx1, tz1 = 40, 20, 82, 40
    fill(s, tx0, G - 1, tz0, tx1, G - 1, tz1, "stone_bricks")
    timber_walls(s, tx0, G, tz0, tx1, G + 6, tz1, "dark_oak_log", stone, beam="stripped_dark_oak_log", every=6)
    timber_walls(s, tx0, G + 7, tz0, tx1, G + 12, tz1, "dark_oak_log", "spruce_planks", beam="stripped_dark_oak_log",
                 every=6)
    fill(s, tx0 + 1, G, tz0 + 1, tx1 - 1, G + 12, tz1 - 1, "air")
    fill(s, tx0 + 1, G + 6, tz0 + 1, tx1 - 1, G + 6, tz1 - 1, "spruce_planks")
    fill(s, tx0 + 3, G + 6, tz0 + 2, tx0 + 9, G + 6, tz0 + 3, "air")
    for i in range(6):
        s.set(tx0 + 9 - i, G + i, tz0 + 2, "spruce_stairs[facing=west]")
    gable_roof(s, tx0, tz0, tx1, tz1, G + 13, "deepslate_tile_stairs", ridge="x", overhang=1, gable="spruce_planks",
               underside="dark_oak_stairs[facing=south,half=top]")
    gable_roof(s, 55, tz0 + 6, 67, tz1 + 1, G + 13, "deepslate_tile_stairs", ridge="z", overhang=1,
               gable="spruce_planks", steep=True)
    for y in range(G, G + 6):
        for x in range(58, 65):
            s.set(x, y, tz1, "air")
    for x in range(57, 66):
        s.set(x, G + 6, tz1, "stripped_dark_oak_log[axis=x]")
    double_door(s, 59, G, tz1, "dark_oak", "south")
    double_door(s, 62, G, tz1, "dark_oak", "south")
    for x in range(tx0 + 2, tx1 - 1, 4):
        if not 54 <= x <= 68:
            window(s, x, G + 2, tz1, 2, 3, "x")
            window(s, x, G + 8, tz1, 2, 3, "x")
    window(s, 59, G + 9, tz1 + 1, 5, 4, "x")
    for x in (56, 66):
        banner(s, x, G + 5, tz1 + 1, "red", "south", [("border", "yellow"), ("stripe_middle", "white"), ("circle", "yellow")])
    # customs board outside (sign wall)
    for x in range(44, 53):
        s.set(x, G, 44 - 1, "spruce_planks")
        s.set(x, G + 1, 43, "spruce_planks")
        s.set(x, G + 2, 43, "stripped_spruce_log[axis=x]")
    for i, x in enumerate(range(44, 53, 2)):
        s.set(x, G + 1, 44, "spruce_wall_sign[facing=south]",
              sign([["CUSTOMS", "Declare cargo"], ["Freight", "to Hearthvale"], ["Route", "Ironspine"],
                    ["Repairs", "east yard"], ["Tolls", "posted daily"]][i]))
    # terminal interior: counters
    for x in range(tx0 + 4, tx1 - 3):
        s.set(x, G, tz1 - 6, "spruce_planks" if x % 4 else "lectern[facing=south]")
    for x in range(tx0 + 6, tx1 - 5, 8):
        hanging_lantern(s, x, G + 6, tz0 + 12, chain=1)

    # ---- cargo warehouse (west)
    wx0, wz0, wx1, wz1 = 4, 6, 32, 34
    fill(s, wx0, G - 1, wz0, wx1, G - 1, wz1, "stone_bricks")
    timber_walls(s, wx0, G, wz0, wx1, G + 8, wz1, "spruce_log", "spruce_planks", beam="stripped_spruce_log", every=7)
    fill(s, wx0 + 1, G, wz0 + 1, wx1 - 1, G + 8, wz1 - 1, "air")
    gable_roof(s, wx0, wz0, wx1, wz1, G + 9, "spruce_stairs", ridge="z", overhang=1, gable="spruce_planks")
    for x in range(14, 23):
        for y in range(G, G + 6):
            s.set(x, y, wz1, "air")
    for x in range(wx0 + 2, wx1 - 1):
        for z in range(wz0 + 2, wz1 - 3):
            if (x % 4 != 0) and (z % 5 != 0) and rng.random() < 0.6:
                h = rng.randint(1, 3)
                for y in range(G, G + h):
                    s.set(x, y, z, rng.choice(["barrel[facing=up]", "spruce_planks", "hay_block", "chest[facing=south]"]))
    # crane gantry on the quay
    crane(s, 34, G, 46, height=16, jib=12, facing="south", load="barrel[facing=up]")
    crane(s, 86, G, 46, height=14, jib=10, facing="south", load="chest[facing=south]")
    gear(s, 38, G + 4, 47, 3, plane="xy", rim="waxed_cut_copper", spoke="spruce_planks", hub="iron_block")

    # ---- repair yard (east): hull cradle under scaffolding
    yx0, yz0, yx1, yz1 = 92, 6, 124, 38
    for x in range(yx0, yx1 + 1):
        for z in range(yz0, yz1 + 1):
            s.set(x, G - 1, z, "gravel" if rng.random() < 0.3 else "packed_mud")
    for x in range(yx0 + 6, yx1 - 5):  # hull ribs (a keel and U-shaped frames)
        s.set(x, G, 22, "stripped_spruce_log[axis=x]")
        if x % 3 == 0:
            for dz in range(-5, 6):
                h = int((25 - dz * dz) ** 0.5)
                s.set(x, G + 6 - h + 1 if h else G + 6, 22 + dz, "spruce_planks")
            for dz in (-6, 6):
                for y in range(G, G + 8):
                    s.set(x, y, 22 + dz, "scaffolding")
    for x in (yx0 + 2, yx1 - 2):
        for z in (yz0 + 2, yz1 - 2):
            s.set(x, G, z, "anvil[facing=north]")
    for z in range(yz0 + 2, yz1 - 1, 3):
        s.set(yx1, G, z, "barrel[facing=up]")
        s.set(yx1, G + 1, z, "chest[facing=west]" if z % 2 else "barrel[facing=up]")
    crane(s, yx0 + 2, G, 30, height=14, jib=10, facing="east", load="iron_block")

    # ---- harbour light on the east pier
    for z in range(SEA_Z, 80):
        for x in range(118, 123):
            for y in range(1, G):
                put(s, x, y, z, stone)
    lx, lz = 120, 78
    for y in range(G, G + 18):
        for dx in (-2, -1, 0, 1, 2):
            for dz in (-2, -1, 0, 1, 2):
                if abs(dx) == 2 or abs(dz) == 2:
                    if not (abs(dx) == 2 and abs(dz) == 2):
                        s.set(lx + dx, y, lz + dz, "white_terracotta" if (y // 3) % 2 else "red_terracotta")
                else:
                    s.set(lx + dx, y, lz + dz, "air")
    for y in range(G, G + 18):
        s.set(lx - 1, y, lz - 1, "ladder[facing=south]")
    fill(s, lx - 2, G + 18, lz - 2, lx + 2, G + 18, lz + 2, "stone_bricks")
    s.set(lx, G + 19, lz, "sea_lantern")
    for dx, dz in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        s.set(lx + dx, G + 19, lz + dz, "glass")
    spire(s, lx, lz, 2, G + 20, "deepslate_tile_stairs", "deepslate_tiles", height_per_ring=2)

    # stairs onto the quay from the land, trees inland
    for x, z in ((2, 2), (36, 4), (88, 2), (126, 4), (36, 30)):
        tree(s, rng, x, G, z, "oak", h=6)

    s.carve_unset(G)
    s.finalize()
    return s
