"""Concept 04 - Emberwatch Outpost (Hearthvale player settlement), atlas footprint 96 x 96.

A small starter town: palisade with corner watchtowers marking the claim boundary, a charter
hall on a raised terrace, a ward-crystal plaza, stockpile, workshop, a few cottages, and open
staked expansion plots that players fill with their own districts (no mandatory templates).
Gate faces south (+z).
"""
from lwbuild.kit import cottage, palisade, watchtower
from lwbuild.shapes import (Palette, banner, circle_points, double_door, fill, gable_roof, hanging_lantern,
                            hip_roof, lamp_post, new_rng, put, scatter, stair_flight, timber_walls, window)
from lwbuild.structure import Structure

META = {
    "id": "emberwatch_outpost",
    "concept": "04",
    "name": "Emberwatch Outpost",
    "region": "hearthvale",
    "role": "Player settlement",
    "footprint": [96, 96],
}

G = 3


def build():
    s = Structure(META["id"], (96, 44, 96))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 5), ("cobblestone", 3), ("andesite", 2), ("mossy_stone_bricks", 1)])
    paving = Palette(rng, [("stone_bricks", 4), ("polished_andesite", 3), ("cobblestone", 2), ("andesite", 2)])

    # ground
    fill(s, 0, 0, 0, 95, G - 2, 95, "dirt")
    fill(s, 0, G - 1, 0, 95, G - 1, 95, "grass_block")

    # palisade (claim boundary) with corner towers and a south gate
    palisade(s, rng, [(4, 4), (91, 4), (91, 91)], G, height=6)
    palisade(s, rng, [(4, 4), (4, 91), (43, 91)], G, height=6)
    palisade(s, rng, [(52, 91), (91, 91)], G, height=6)
    for x, z in ((2, 2), (86, 2), (2, 86), (86, 86)):
        watchtower(s, x, G, z, size=7, height=9, flag="blue")
    # gatehouse
    for x in (42, 43, 52, 53):
        for y in range(G, G + 10):
            s.set(x, y, 91, "spruce_log[axis=y]")
            s.set(x, y, 92, "spruce_log[axis=y]")
    fill(s, 42, G + 7, 90, 53, G + 7, 93, "spruce_planks")
    for x in range(42, 54):
        s.set(x, G + 8, 90, "spruce_fence")
        s.set(x, G + 8, 93, "spruce_fence")
    gable_roof(s, 42, 90, 53, 93, G + 10, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
    for x in (44, 51):
        hanging_lantern(s, x, G + 7, 93, chain=1)
    banner(s, 47, G + 6, 94, "blue", "south", [("border", "yellow"), ("flower", "yellow")])

    # main road from the gate to the plaza and a ring road
    for z in range(30, 96):
        for x in range(44, 52):
            put(s, x, G - 1, z, paving)
    for x in range(12, 84):
        for z in (60, 61, 62):
            put(s, x, G - 1, z, paving)

    # ---------------- plaza with ward crystal ----------------
    pcx, pcz = 48, 46
    for dx, dz in circle_points(12, filled=True):
        put(s, pcx + dx, G - 1, pcz + dz, paving)
    # raised octagonal pedestal with steps
    for dx, dz in circle_points(5, filled=True):
        put(s, pcx + dx, G, pcz + dz, stone)
        if abs(dx) + abs(dz) <= 6:
            s.set(pcx + dx, G + 1, pcz + dz, "polished_andesite")
    stair_flight(s, pcx - 1, pcx + 1, pcz + 6, G, 2, "north", "stone_brick_stairs")
    for dx, dz in circle_points(4, filled=True):
        if abs(dx) + abs(dz) > 6 and s.get(pcx + dx, G + 1, pcz + dz) is None:
            s.set(pcx + dx, G + 1, pcz + dz, "allium" if (dx + dz) % 2 else "cornflower")
            s.set(pcx + dx, G, pcz + dz, "grass_block")
    # crystal
    s.set(pcx, G + 2, pcz, "amethyst_block")
    for y in range(G + 3, G + 7):
        s.set(pcx, y, pcz, "light_blue_stained_glass")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s.set(pcx + dx, G + 3, pcz + dz, "light_blue_stained_glass")
        s.set(pcx + dx, G + 4, pcz + dz, "light_blue_stained_glass")
        s.set(pcx + dx, G + 2, pcz + dz, "budding_amethyst" if dx else "amethyst_block")
    s.set(pcx, G + 7, pcz, "amethyst_cluster[facing=up]")
    s.set(pcx, G + 1, pcz, "sea_lantern")
    # golden arch over the crystal (east-west)
    for i, (dx, y) in enumerate(((-4, 2), (-4, 3), (-4, 4), (-4, 5), (-4, 6), (-3, 7), (-2, 8), (-1, 8), (0, 8),
                                 (1, 8), (2, 8), (3, 7), (4, 6), (4, 5), (4, 4), (4, 3), (4, 2))):
        s.set(pcx + dx, G + y, pcz, "gold_block" if y in (2, 8) else "waxed_cut_copper")
    s.set(pcx, G + 7, pcz, "chain")
    s.set(pcx, G + 6, pcz, "light_blue_stained_glass")
    for dx in (-5, 5):
        for dz in (-5, 5):
            lamp_post(s, pcx + dx, G + 1, pcz + dz, post="stone_brick_wall", height=2)

    # ---------------- charter hall on a terrace ----------------
    hx0, hz0, hx1, hz1 = 30, 9, 66, 29
    fill(s, hx0 - 2, G, hz0 - 2, hx1 + 2, G + 2, hz1 + 3, stone)
    fill(s, hx0 - 1, G + 2, hz1 + 1, hx1 + 1, G + 2, hz1 + 3, "polished_andesite")
    stair_flight(s, 43, 52, hz1 + 6, G, 3, "north", "stone_brick_stairs", fill_below="stone_bricks")
    for x in (42, 53):
        for z in range(hz1 + 3, hz1 + 7):
            s.set(x, G + 3, z, "stone_brick_wall")
        s.set(x, G + 4, hz1 + 6, "lantern")
    F = G + 3
    fill(s, hx0, F - 1, hz0, hx1, F - 1, hz1, "spruce_planks")
    timber_walls(s, hx0, F, hz0, hx1, F + 5, hz1, "dark_oak_log", "stone_bricks", beam="stripped_dark_oak_log")
    timber_walls(s, hx0, F + 6, hz0, hx1, F + 10, hz1, "dark_oak_log", "mushroom_stem", beam="stripped_dark_oak_log")
    fill(s, hx0 + 1, F, hz0 + 1, hx1 - 1, F + 10, hz1 - 1, "air")
    fill(s, hx0 + 1, F + 5, hz0 + 1, hx1 - 1, F + 5, hz1 - 1, "spruce_planks")
    fill(s, hx0 + 4, F + 5, hz0 + 3, hx0 + 8, F + 5, hz0 + 4, "air")  # stairwell
    for i in range(5):
        s.set(hx0 + 8 - i, F + i, hz0 + 2, "spruce_stairs[facing=west]")
    top = gable_roof(s, hx0, hz0, hx1, hz1, F + 11, "deepslate_tile_stairs", ridge="x", overhang=1,
                     gable="mushroom_stem")
    # central front gable
    timber_walls(s, 42, F, hz1, 53, F + 13, hz1 + 2, "dark_oak_log", "mushroom_stem", beam="stripped_dark_oak_log")
    fill(s, 43, F, hz1, 52, F + 12, hz1 + 1, "air")
    gable_roof(s, 42, hz1 - 6, 53, hz1 + 2, F + 14, "deepslate_tile_stairs", ridge="z", overhang=1,
               gable="mushroom_stem", steep=True)
    for x in (47, 48):
        for y in (F, F + 1, F + 2):
            s.set(x, y, hz1 + 2, "air")
    double_door(s, 47, F, hz1 + 2, "dark_oak", "south")
    for x in (47, 48):
        banner(s, x, F + 10, hz1 + 3, "blue", "south", [("border", "yellow"), ("flower", "yellow"),
                                                          ("circle", "blue")])
    for x in (44, 51):
        window(s, x, F + 2, hz1 + 2, 1, 3, "x")
        window(s, x, F + 7, hz1 + 2, 1, 3, "x")
    for x in range(hx0 + 2, hx1 - 1, 4):
        if not 41 <= x <= 54:
            window(s, x, F + 2, hz1, 2, 2, "x")
            window(s, x, F + 7, hz1, 2, 2, "x")
            window(s, x, F + 2, hz0, 2, 2, "x")
    # towers flanking the hall
    for tx in (hx0 - 3, hx1 - 1):
        for y in range(G, F + 14):
            for x in range(tx, tx + 5):
                for z in (hz0 + 6, hz0 + 10):
                    put(s, x, y, z, stone)
            for z in range(hz0 + 6, hz0 + 11):
                for x in (tx, tx + 4):
                    put(s, x, y, z, stone)
        fill(s, tx + 1, F, hz0 + 7, tx + 3, F + 13, hz0 + 9, "air")
        hip_roof(s, tx, hz0 + 6, tx + 4, hz0 + 10, F + 14, "deepslate_tile_stairs", overhang=1)
        window(s, tx + 2, F + 9, hz0 + 10, 1, 2, "x")
    # chimney
    fill(s, hx0 + 6, F, hz0 + 1, hx0 + 7, top + 3, hz0 + 2, "cobblestone")
    s.set(hx0 + 6, top + 3, hz0 + 1, "campfire[lit=true]")
    # charter interior: treasury, table, lectern
    s.set(48, F, hz0 + 2, "lectern[facing=south]")
    for x in range(44, 53):
        s.set(x, F, hz0 + 8, "dark_oak_slab[type=top]")
        s.set(x, F, hz0 + 7, "spruce_stairs[facing=south]")
        s.set(x, F, hz0 + 9, "spruce_stairs[facing=north]")
    for x in (hx1 - 3, hx1 - 2):
        s.set(x, F, hz0 + 1, "chest[facing=south]")
    for x in range(hx0 + 4, hx1 - 3, 6):
        hanging_lantern(s, x, F + 5, (hz0 + hz1) // 2, chain=1)

    # ---------------- cottages around the plaza ----------------
    cottage(s, 18, G - 1, 36, 28, 44, wall_h=4, ridge="x", door_side="east", roof="spruce_stairs",
            chimney=(20, 38))
    cottage(s, 68, G - 1, 36, 78, 44, wall_h=4, ridge="x", door_side="west", roof="spruce_stairs",
            upper_infill="mushroom_stem")
    cottage(s, 18, G - 1, 66, 27, 76, wall_h=4, ridge="z", door_side="north", roof="dark_oak_stairs")
    cottage(s, 30, G - 1, 66, 39, 76, wall_h=4, ridge="z", door_side="north", roof="spruce_stairs",
            chimney=(32, 74))

    # ---------------- workshop (open front) and stockpile ----------------
    wx0, wz0, wx1, wz1 = 62, 66, 76, 76
    fill(s, wx0, G - 1, wz0, wx1, G - 1, wz1, "stone_bricks")
    for x, z in ((wx0, wz0), (wx1, wz0), (wx0, wz1), (wx1, wz1), ((wx0 + wx1) // 2, wz0),
                 ((wx0 + wx1) // 2, wz1)):
        for y in range(G, G + 5):
            s.set(x, y, z, "spruce_log[axis=y]")
    fill(s, wx0 + 1, G, wz1, wx1 - 1, G + 4, wz1, "spruce_planks")
    gable_roof(s, wx0, wz0, wx1, wz1, G + 5, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
    for x, b in ((wx0 + 2, "anvil[facing=east]"), (wx0 + 4, "smithing_table"), (wx0 + 6, "grindstone[face=floor]"),
                 (wx0 + 8, "crafting_table"), (wx0 + 10, "blast_furnace[facing=north,lit=true]"),
                 (wx0 + 12, "stonecutter")):
        s.set(x, G, wz1 - 1, b)
    hanging_lantern(s, (wx0 + wx1) // 2, G + 5, (wz0 + wz1) // 2, chain=1)
    # stockpile: lean-to with crates, hay and logs
    sx0, sz0 = 80, 50
    for x, z in ((sx0, sz0), (sx0 + 8, sz0), (sx0, sz0 + 6), (sx0 + 8, sz0 + 6)):
        for y in range(G, G + 4):
            s.set(x, y, z, "spruce_fence")
    for x in range(sx0 - 1, sx0 + 10):
        for z in range(sz0 - 1, sz0 + 8):
            s.set(x, G + 4, z, "spruce_slab[type=bottom]")
    for x in range(sx0 + 1, sx0 + 8):
        for z in range(sz0 + 1, sz0 + 6):
            r = rng.random()
            if r < 0.3:
                s.set(x, G, z, "barrel[facing=up]")
            elif r < 0.5:
                s.set(x, G, z, "hay_block")
                if rng.random() < 0.5:
                    s.set(x, G + 1, z, "hay_block")
            elif r < 0.7:
                s.set(x, G, z, "spruce_log[axis=x]")
            elif r < 0.8:
                s.set(x, G, z, "chest[facing=west]")

    # ---------------- expansion plots: staked, empty, ready for players ----------------
    plots = [(8, 8, 24, 26), (70, 8, 86, 26), (8, 80, 36, 88), (58, 80, 86, 88), (8, 48, 15, 58)]
    for x0, z0, x1, z1 in plots:
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                edge = x in (x0, x1) or z in (z0, z1)
                if edge and (x + z) % 2 == 0:
                    s.set(x, G - 1, z, "coarse_dirt")
        for x, z in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
            s.set(x, G, z, "cobblestone_wall")
            s.set(x, G + 1, z, "cobblestone_wall")
            s.set(x, G + 2, z, "lantern")
        s.set(x0 + 1, G, z0, "oak_sign[rotation=8]",
              {"id": "minecraft:sign", "is_waxed": 1,
               "front_text": {"messages": ['""', '"Open plot"', '"claim at the hall"', '""'], "color": "black",
                              "has_glowing_text": 0},
               "back_text": {"messages": ['""', '""', '""', '""'], "color": "black", "has_glowing_text": 0}})

    # street lamps, greenery
    for z in range(34, 90, 8):
        lamp_post(s, 43, G, z, post="spruce_fence")
        lamp_post(s, 52, G, z, post="spruce_fence")
    scatter(s, rng, 5, 5, 90, 90, G, ["short_grass", "short_grass", "dandelion", "allium", "tall:tall_grass"], 0.05,
            need_below=("grass_block",))
    for x, z in ((28, 52), (68, 52), (60, 36), (11, 66), (84, 70)):
        for y in range(G, G + 5):
            s.set(x, y, z, "oak_log[axis=y]")
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                for y in (G + 3, G + 4, G + 5):
                    if abs(dx) + abs(dz) < (4 if y < G + 5 else 2) and s.get(x + dx, y, z + dz) is None:
                        s.set(x + dx, y, z + dz, "oak_leaves[persistent=true]")

    s.carve_unset(G)
    s.finalize()
    return s
