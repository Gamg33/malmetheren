"""Concept 09 - The Rootwoven Shrine (Verdant March sacred ruin), atlas footprint 68 x 60.

Terraced forest ruin: a path climbs past herb gardens to a stone circle with a central spring,
a giant hollow tree shrine on the west, the ritual altar temple set into a second giant tree on
the upper terrace, and waterfalls cascading down the east side into a lily pool.
Four empty runestone sockets around the circle are the quest objective (runestones are items).
Front faces south (+z).
"""
from lwbuild.kit import arch_wall, giant_tree, leaf_blob, tree
from lwbuild.shapes import Palette, banner, circle_points, fill, lamp_post, new_rng, put, scatter, stair_flight
from lwbuild.structure import Structure

META = {"id": "rootwoven_shrine", "concept": "09", "name": "The Rootwoven Shrine", "region": "verdant_march",
        "role": "Sacred ruin", "footprint": [68, 60]}
G = 3
T1 = G + 4    # stone circle terrace
T2 = G + 10   # temple terrace


def build():
    s = Structure(META["id"], (68, 64, 60))
    rng = new_rng(META["id"])
    ruin = Palette(rng, [("mossy_stone_bricks", 4), ("stone_bricks", 3), ("cracked_stone_bricks", 2),
                         ("mossy_cobblestone", 2), ("cobblestone", 1)])
    path = Palette(rng, [("mossy_stone_bricks", 2), ("stone_bricks", 2), ("cobblestone", 1), ("moss_block", 1),
                         ("dirt_path", 2)])
    flowers = ["allium", "allium", "tall:lilac", "oxeye_daisy", "azure_bluet", "lily_of_the_valley", "red_tulip",
               "short_grass", "short_grass", "fern", "pink_petals[flower_amount=4]", "tall:peony"]

    # terrain: three terraces rising to the north
    fill(s, 0, 0, 0, 67, G - 2, 59, "dirt")
    for x in range(68):
        for z in range(60):
            top = G if z >= 40 else (T1 if z >= 20 else T2)
            for y in range(G - 1, top):
                s.set(x, y, z, "dirt")
            s.set(x, top - 1, z, "grass_block" if rng.random() < 0.8 else "moss_block")
    # retaining ruin walls
    for x in range(68):
        for y in range(G - 1, T1):
            put(s, x, y, 39, ruin)
        for y in range(T1 - 1, T2):
            put(s, x, y, 19, ruin)
        if rng.random() < 0.5:
            s.set(x, T1, 39, "mossy_stone_brick_wall")
        if rng.random() < 0.5:
            s.set(x, T2, 19, "mossy_stone_brick_wall")

    # path climbing the middle
    for z in range(40, 60):
        for x in range(26, 31):
            put(s, x, G - 1, z, path)
    stair_flight(s, 26, 30, 43, G, 4, "north", "mossy_stone_brick_stairs", fill_below="mossy_stone_bricks")
    for z in range(36, 40):
        for x in range(26, 31):
            s.set(x, T1, z, "air")
            s.set(x, T1 - 1, z, "mossy_stone_bricks")
    for x, z in ((25, 50), (31, 50), (25, 44), (31, 44)):
        lamp_post(s, x, G, z, post="mossy_stone_brick_wall", height=2)

    # ---- stone circle with spring (middle terrace)
    cx, cz = 30, 29
    for dx, dz in circle_points(8, filled=True):
        put(s, cx + dx, T1 - 1, cz + dz, path)
    for dx, dz in circle_points(2, filled=True):
        s.set(cx + dx, T1 - 1, cz + dz, "water")
        s.set(cx + dx, T1 - 2, cz + dz, "mossy_stone_bricks")
    for dx, dz in circle_points(3):
        s.set(cx + dx, T1 - 1, cz + dz, "mossy_stone_bricks")
        s.set(cx + dx, T1, cz + dz, "mossy_stone_brick_slab[type=bottom]")
    s.set(cx, T1 - 1, cz, "mossy_stone_bricks")
    s.set(cx, T1, cz, "mossy_stone_brick_wall")
    s.set(cx, T1 + 1, cz, "water")
    # trilithons around the circle (some fallen)
    import math
    for k in range(8):
        a = k * math.pi / 4
        x = cx + int(round(math.cos(a) * 9))
        z = cz + int(round(math.sin(a) * 9))
        if k == 2:  # gap where the path enters (south)
            continue
        fallen = k in (5,)
        h = 5 if k % 2 == 0 else 4
        if fallen:
            for i in range(4):
                put(s, x + i, T1, z, ruin)
            continue
        for y in range(T1, T1 + h):
            put(s, x, y, z, ruin)
            put(s, x + (1 if abs(math.sin(a)) > 0.5 else 0), y, z + (1 if abs(math.cos(a)) > 0.5 else 0), ruin)
        for d in range(-1, 3):
            px = x + (d if abs(math.sin(a)) > 0.5 else 0)
            pz = z + (d if abs(math.cos(a)) > 0.5 else 0)
            if rng.random() < 0.8:
                put(s, px, T1 + h, pz, ruin)
        s.set(x, T1 + h + 1, z, "moss_carpet")
    # four empty runestone sockets
    for dx, dz in ((-5, -5), (5, -5), (-5, 5), (5, 5)):
        s.set(cx + dx, T1, cz + dz, "chiseled_stone_bricks")
        s.set(cx + dx, T1 + 1, cz + dz, "mossy_stone_brick_slab[type=bottom]")
    s.set(cx, T1, cz + 6, "lodestone")

    # ---- giant hollow tree shrine (west), doorway facing east toward the circle
    giant_tree(s, rng, 11, T1, 29, r=5, h=26, hollow_door="east", canopy=12, vines=0.2)
    for z in (27, 31):
        banner(s, 17, T1 + 3, z, "green", "east", [("border", "yellow"), ("flower", "yellow")])
    s.set(11, T1, 29, "mossy_stone_bricks")
    s.set(11, T1 + 1, 29, "flowering_azalea")
    for dz in (-2, 2):
        s.set(9, T1, 29 + dz, "candle[candles=3,lit=true]")

    # ---- ritual altar temple in the second tree (upper terrace)
    giant_tree(s, rng, 34, T2, 8, r=6, h=30, canopy=13, vines=0.2)
    # temple facade carved into the trunk front
    for x in range(28, 41):
        for y in range(T2, T2 + 10):
            for z in (14, 15):
                s.set(x, y, z, "air")
    arch_wall(s, 28, 40, T2, 15, 10, ruin, opening=True, depth=1)
    for x in range(29, 40):
        for y in range(T2, T2 + 8):
            for z in range(8, 15):
                if abs(x - 34) <= 4:
                    s.set(x, y, z, "air")
    fill(s, 30, T2 - 1, 8, 38, T2 - 1, 15, "mossy_stone_bricks")
    s.set(34, T2, 9, "chiseled_stone_bricks")
    s.set(34, T2 + 1, 9, "enchanting_table")
    for x in (32, 36):
        s.set(x, T2, 10, "moss_block")
        s.set(x, T2 + 1, 10, "azalea")
        s.set(x, T2, 12, "candle[candles=4,lit=true]")
    for x in (29, 39):
        banner(s, x, T2 + 5, 16, "green", "south", [("border", "yellow"), ("flower", "yellow"), ("stripe_bottom", "lime")])
    s.set(34, T2 + 8, 16, "lantern")
    stair_flight(s, 32, 36, 22, T1, T2 - T1, "north", "mossy_stone_brick_stairs", fill_below="mossy_stone_bricks")
    for z in range(16, 20):
        for x in range(32, 37):
            for y in range(T2, T2 + 4):
                s.set(x, y, z, "air")
            s.set(x, T2 - 1, z, "mossy_stone_bricks")

    # ---- waterfalls down the east side into a lily pool (front right)
    for x in range(52, 68):
        for z in range(40, 60):
            if (x - 59) ** 2 / 64 + (z - 50) ** 2 / 81 <= 1:
                s.set(x, G - 1, z, "water")
                s.set(x, G - 2, z, "water")
                s.set(x, G - 3, z, "clay")
                for y in range(G, G + 3):
                    s.set(x, y, z, "air")
    for x, z in ((56, 48), (60, 52), (62, 46), (58, 55)):
        s.set(x, G, z, "lily_pad")
    for wx in (55, 61):
        for z in range(0, 20):
            s.set(wx, T2 - 1, z, "water")
        for y in range(G, T2):
            s.set(wx, y, 19 if y >= T1 - 1 else 39, "water")
        for z in range(20, 40):
            s.set(wx, T1 - 1, z, "water")
    # mossy ruin pillars at the falls
    for x, z, h in ((53, 21, 7), (64, 23, 5), (50, 41, 4), (66, 38, 6)):
        for y in range(s_y(z), s_y(z) + h):
            put(s, x, y, z, ruin)

    # herb gardens either side of the lower path
    for x0, x1 in ((4, 22), (34, 48)):
        for x in range(x0, x1 + 1):
            for z in (41, 50):
                if rng.random() < 0.6:
                    put(s, x, G, z, ruin)
        scatter(s, rng, x0, 42, x1, 58, G, flowers, 0.45, need_below=("grass_block", "moss_block"))
    scatter(s, rng, 0, 20, 67, 38, T1, flowers, 0.12, need_below=("grass_block", "moss_block"))
    scatter(s, rng, 0, 0, 67, 18, T2, ["fern", "short_grass", "moss_carpet", "allium"], 0.2,
            need_below=("grass_block", "moss_block"))
    for x, z in ((2, 56), (48, 58), (64, 4), (22, 4), (4, 8), (60, 30)):
        tree(s, rng, x, s_y(z), z, "oak", h=6)
        leaf_blob(s, rng, x, s_y(z) + 6, z, 3, "oak_leaves[persistent=true]", vines=0.15)

    s.carve_unset(G)
    s.finalize()
    return s


def s_y(z):
    return G if z >= 40 else (T1 if z >= 20 else T2)
