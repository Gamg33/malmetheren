"""Concept 05 - Ironspine Mine Gate (Ironspine regional hub), atlas footprint 96 x 72.

A mountain face (north) with a timber-framed rail tunnel, miners' buildings on terraces cut
into the cliff, a crane yard and trestle on the west, an ore sorting shed, a waterfall and a
safe walkway into the tunnel. Front faces south (+z).
"""
from lwbuild.kit import cottage, crane, ore_cart, rock_mass, trestle, tunnel_arch, tree, value_noise
from lwbuild.shapes import Palette, banner, fill, gable_roof, lamp_post, new_rng, put, scatter, stair_flight
from lwbuild.structure import Structure

META = {"id": "ironspine_mine_gate", "concept": "05", "name": "Ironspine Mine Gate", "region": "ironspine",
        "role": "Regional hub", "footprint": [96, 72]}
G = 3


def build():
    s = Structure(META["id"], (96, 56, 72))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 3), ("cobblestone", 2), ("tuff", 1), ("gravel", 1)])
    brick = Palette(rng, [("stone_bricks", 5), ("cracked_stone_bricks", 1), ("mossy_stone_bricks", 1)])
    n = value_noise(rng, 96, 72, cell=10)

    # ground and the mountain: cliff rising sharply behind z ~ 34, with two cut terraces
    fill(s, 0, 0, 0, 95, G - 1, 71, "stone")
    fill(s, 0, G - 1, 36, 95, G - 1, 71, "grass_block")

    def height(x, z):
        if z >= 36:
            return G
        h = G + 14 + (35 - z) * 1.3 + n(x, z) * 8
        if z < 6:
            h -= (6 - z) * 3
        return min(54, h)

    def grassy(x, z):
        return abs(height(x, z) - height(x, z + 1)) < 1.6 and abs(height(x, z) - height(x + 1, z)) < 1.6
    rock_mass(s, rng, 0, 0, 95, 35, height, base=G, pal=rock)
    for x in range(96):
        for z in range(36):
            h = int(height(x, z))
            if grassy(x, z) and rng.random() < 0.8:
                s.set(x, h - 1, z, "grass_block")
    # terraces cut into the mountain, open to the south
    for (tz0, tz1, ty) in ((24, 35, G + 12), (8, 19, G + 26)):
        for x in range(4, 70):
            for z in range(tz0, tz1 + 1):
                for y in range(ty, s.sy):
                    s.set(x, y, z, "air")
                s.set(x, ty - 1, z, "stone_bricks" if z == tz1 else "packed_mud")
        for x in range(4, 70, 2):
            s.set(x, ty, tz1, "spruce_fence")
    # dressed retaining face under the lower terrace
    for x in range(4, 70):
        for y in range(G, G + 11):
            put(s, x, y, 35, brick)

    # tunnel portal in the cliff face (east), rails going in
    tx0, tx1 = 70, 78
    for x in range(tx0 - 2, tx1 + 3):
        for y in range(G, G + 11):
            put(s, x, y, 35, brick)
    tunnel_arch(s, tx0, tx1, 35, G, 7, 30)
    for x in range(tx0 - 1, tx1 + 2):  # heavy lintel
        s.set(x, G + 8, 36, "stripped_dark_oak_log[axis=x]")
        s.set(x, G + 9, 36, "dark_oak_stairs[facing=north]")
    for y in range(G, G + 8):
        s.set(tx0 - 1, y, 36, "stripped_dark_oak_log[axis=y]")
        s.set(tx1 + 1, y, 36, "stripped_dark_oak_log[axis=y]")
    banner(s, 74, G + 12, 36, "red", "south", [("border", "yellow"), ("cross", "yellow"), ("circle", "red")])
    for x in (71, 76):
        for z in range(5, 72):
            if s.name_at(x, G, z) in (None, "air"):
                s.set(x, G - 1, z, "gravel")
                s.set(x, G, z, "rail[shape=north_south]")
    for z in (44, 52):
        ore_cart(s, 71, G, z, "raw_iron_block", axis="z")
    ore_cart(s, 76, G, 58, "raw_gold_block", axis="z")
    for x in (69, 79):
        for z in range(38, 72, 6):
            lamp_post(s, x, G, z, post="spruce_fence", height=3)

    # front yard paving and ore sorting shed
    for x in range(30, 92):
        for z in range(38, 72):
            if s.name_at(x, G - 1, z) == "grass_block" and (x > 60 or rng.random() < 0.7):
                s.set(x, G - 1, z, "packed_mud" if rng.random() < 0.6 else "gravel")
    sx0, sz0, sx1, sz1 = 82, 47, 94, 61
    for x, z in ((sx0, sz0), (sx1, sz0), (sx0, sz1), (sx1, sz1), (sx0, 54), (sx1, 54)):
        for y in range(G, G + 5):
            s.set(x, y, z, "spruce_log[axis=y]")
    gable_roof(s, sx0, sz0, sx1, sz1, G + 5, "brick_stairs", ridge="z", overhang=1, gable="spruce_planks")
    for z in range(sz0 + 1, sz1):
        for x in (sx0 + 2, sx0 + 4):
            s.set(x, G, z, "barrel[facing=up]" if z % 3 else "chest[facing=east]")
        s.set(sx1 - 2, G, z, "hopper" if z % 2 else "composter")
    for z in range(sz0 + 2, sz1, 4):
        s.set(sx0 + 6, G, z, "raw_copper_block")
        s.set(sx0 + 7, G, z, "coal_block")
        s.set(sx0 + 8, G, z, "raw_iron_block")

    # buildings on the terraces (warm timber, brick-red roofs)
    cottage(s, 8, G + 11, 25, 22, 33, wall_h=4, log="spruce_log", infill="spruce_planks", roof="brick_stairs",
            upper_infill="mushroom_stem", door_side="south", chimney=(10, 27))
    cottage(s, 28, G + 11, 25, 42, 33, wall_h=4, log="dark_oak_log", infill="stone_bricks", roof="brick_stairs",
            door_side="south")
    cottage(s, 48, G + 11, 26, 60, 33, wall_h=4, log="spruce_log", infill="mushroom_stem", roof="brick_stairs",
            door_side="south", chimney=(58, 28))
    cottage(s, 10, G + 25, 9, 30, 17, wall_h=5, log="spruce_log", infill="mushroom_stem", roof="brick_stairs",
            upper_infill="mushroom_stem", door_side="south", chimney=(12, 11))
    cottage(s, 38, G + 25, 9, 54, 17, wall_h=4, log="dark_oak_log", infill="spruce_planks", roof="brick_stairs",
            door_side="south", chimney=(52, 11))
    # zig-zag stairs connecting ground, terraces
    stair_flight(s, 63, 65, 40, G, 12, "north", "stone_brick_stairs", fill_below="stone_bricks")
    stair_flight(s, 64, 66, 23, G + 12, 14, "north", "cobblestone_stairs", fill_below="cobblestone")
    for i in range(14):  # headroom above the upper flight
        for x in range(64, 67):
            for y in range(G + 13 + i, G + 17 + i):
                s.set(x, y, 23 - i, "air")
    for i in range(12):
        for x in range(63, 66):
            for y in range(G + 1 + i, G + 5 + i):
                if s.name_at(x, y, 40 - i) not in (None,):
                    s.set(x, y, 40 - i, "air")

    # waterfall down the cliff east of the tunnel into a plunge pool
    for y in range(G, G + 30):
        for x in (86, 87):
            s.set(x, y, 35, "water")
    for x in range(82, 93):
        for z in range(36, 43):
            if (x - 86.5) ** 2 / 25 + (z - 38) ** 2 / 9 <= 1:
                s.set(x, G - 1, z, "water")
                s.set(x, G - 2, z, "water")

    # crane yard and trestle on the west
    trestle(s, 0, 20, 48, G + 6, axis="x", ground=G, every=4)
    crane(s, 6, G, 56, height=18, jib=10, facing="north", load="barrel[facing=up]")
    crane(s, 44, G + 12, 30, height=12, jib=8, facing="south", load="raw_iron_block")
    for x, z in ((12, 60), (14, 60), (13, 62), (2, 66)):
        s.set(x, G, z, "barrel[facing=up]")
        s.set(x, G + 1, z, "barrel[facing=up]" if (x + z) % 2 else "raw_iron_block")

    # vegetation
    for x, z in ((4, 40), (18, 68), (90, 68), (58, 66), (44, 70)):
        tree(s, rng, x, G, z, "spruce")
    for x in range(0, 96, 7):
        for z in range(0, 40, 6):
            hx = int(height(x, z))
            if hx < 52 and s.name_at(x, hx - 1, z) == "grass_block" and s.get(x, hx, z) is None \
                    and rng.random() < 0.35:
                tree(s, rng, x, hx, z, "spruce", h=rng.randint(4, 7))
    scatter(s, rng, 0, 38, 30, 71, G, ["short_grass", "fern", "short_grass"], 0.15, need_below=("grass_block",))

    s.carve_unset(G)
    s.finalize()
    return s
