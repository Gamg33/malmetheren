"""Concept 08 - Cinderforge Hall (Ironspine crafting destination), atlas footprint 58 x 44.

A master smith's workshop on a mountain ledge: stone plinth with switchback stairs, a timber
hall with an open forge arcade, copper roofs, three chimneys, anvil stations, an ore intake
balcony with loaded carts, a weapon display wall and a cargo crane. Front faces south (+z).
"""
from lwbuild.kit import crane, ore_cart, rock_mass, tree, value_noise
from lwbuild.shapes import (Palette, banner, fill, gable_roof, hanging_lantern, lamp_post, new_rng, put,
                            stair_flight, timber_walls, window)
from lwbuild.structure import Structure

META = {"id": "cinderforge_hall", "concept": "08", "name": "Cinderforge Hall", "region": "ironspine",
        "role": "Crafting destination", "footprint": [58, 44]}
G = 3
P = G + 6   # plinth / hall floor level


def build():
    s = Structure(META["id"], (58, 46, 44))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 3), ("cobblestone", 2), ("tuff", 1)])
    brick = Palette(rng, [("stone_bricks", 5), ("cracked_stone_bricks", 1), ("mossy_stone_bricks", 1),
                          ("andesite", 1)])
    roof = "waxed_cut_copper_stairs"
    roof2 = "waxed_weathered_cut_copper_stairs"
    n = value_noise(rng, 58, 44, 8)

    fill(s, 0, 0, 0, 57, G - 1, 43, "stone")
    # mountain ledge: rock rising behind, plinth platform in front of it
    rock_mass(s, rng, 0, 0, 57, 43, lambda x, z: G + 2 + n(x, z) * 3 if z > 34 else
              (P if z > 6 else P + 6 + n(x, z) * 8), base=G, pal=rock)
    for x in range(58):
        for z in range(44):
            for y in range(s.sy - 1, 0, -1):
                if s.name_at(x, y, z) not in (None, "air"):
                    if s.name_at(x, y, z) in ("stone", "andesite", "cobblestone", "tuff") and rng.random() < 0.5:
                        s.set(x, y, z, "grass_block" if z > 34 or z < 7 else "stone")
                    break
    # dressed plinth face and the forecourt
    for x in range(4, 54):
        for y in range(G, P):
            put(s, x, y, 34, brick)
        for z in range(7, 34):
            s.set(x, P - 1, z, "polished_andesite" if (x + z) % 3 else "stone_bricks")
    for x in range(4, 54, 2):
        s.set(x, P, 34, "stone_brick_wall")
    # switchback stair from the path up to the forecourt
    stair_flight(s, 12, 15, 40, G, 6, "north", "stone_brick_stairs", fill_below="stone_bricks")
    for z in range(34, 36):
        for x in range(12, 16):
            s.set(x, P, z, "air")
            s.set(x, P - 1, z, "stone_bricks")
    for x in (11, 16):
        for z in range(35, 41):
            s.set(x, G + 1 + (40 - z), z, "stone_brick_wall")
        s.set(x, P + 1, 34, "lantern")
        s.set(x, P, 34, "stone_bricks")

    # ---------------- the hall ----------------
    hx0, hz0, hx1, hz1 = 8, 9, 44, 24
    # back (enclosed) workshop: stone lower, timber upper
    timber_walls(s, hx0, P, hz0, hx1, P + 6, hz0 + 7, "dark_oak_log", brick, beam="stripped_dark_oak_log", every=6)
    timber_walls(s, hx0, P + 7, hz0, hx1, P + 11, hz0 + 7, "dark_oak_log", "spruce_planks",
                 beam="stripped_dark_oak_log", every=6)
    fill(s, hx0 + 1, P, hz0 + 1, hx1 - 1, P + 11, hz0 + 6, "air")
    fill(s, hx0 + 1, P + 6, hz0 + 1, hx1 - 1, P + 6, hz0 + 6, "spruce_planks")
    # open arcade in front: stone piers + timber beams
    for x in range(hx0, hx1 + 1, 6):
        for y in range(P, P + 7):
            put(s, x, y, hz1, brick)
            if x in (hx0, hx1):
                put(s, x, y, hz0 + 8, brick)
    for x in range(hx0, hx1 + 1):
        s.set(x, P + 7, hz1, "stripped_dark_oak_log[axis=x]")
        if (x - hx0) % 6 in (1, 5):
            s.set(x, P + 6, hz1, f"dark_oak_stairs[facing={'east' if (x - hx0) % 6 == 1 else 'west'},half=top]")
    for z in range(hz0 + 8, hz1 + 1):
        for x in (hx0, hx1):
            s.set(x, P + 7, z, "stripped_dark_oak_log[axis=z]")
    for x in range(hx0, hx1 + 1):
        for z in range(hz0 + 8, hz1):
            s.set(x, P - 1, z, "stone_bricks" if (x + z) % 2 else "polished_andesite")
    # roofs: main roof over everything (ridge east-west), copper; front gable over the forge bay
    gable_roof(s, hx0, hz0, hx1, hz1, P + 12, roof, ridge="x", overhang=1, gable="spruce_planks",
               underside="dark_oak_stairs[facing=south,half=top]")
    # lower lean-to over the arcade front
    for x in range(hx0 - 1, hx1 + 2):
        s.set(x, P + 8, hz1 + 1, f"{roof2}[facing=north]")
    gable_roof(s, 21, hz1 - 6, 31, hz1 + 2, P + 9, roof, ridge="z", overhang=1, gable="spruce_planks", steep=True)
    for x in (24, 28):
        window(s, x, P + 11, hz1 + 2, 1, 3, "x", glass="orange_stained_glass_pane")
    for x in (25, 26, 27):
        window(s, x, P + 14, hz1 + 2, 1, 1, "x", glass="orange_stained_glass_pane")
    # chimneys
    for cx in (14, 26, 38):
        top = P + 22 if cx == 26 else P + 19
        for y in range(P, top):
            for dx in (0, 1):
                for dz in (0, 1):
                    put(s, cx + dx, y, hz0 + 2 + dz, brick)
        s.set(cx, top, hz0 + 2, "campfire[lit=true]")
        s.set(cx + 1, top, hz0 + 3, "campfire[lit=true]")

    # central forge hearth under the gable
    fx = 26
    fill(s, fx - 3, P, hz1 - 6, fx + 3, P, hz1 - 3, "bricks")
    fill(s, fx - 2, P + 1, hz1 - 6, fx + 2, P + 4, hz1 - 6, "bricks")
    for x in range(fx - 2, fx + 3):
        s.set(x, P, hz1 - 4, "lava" if abs(x - fx) < 2 else "magma_block")
        s.set(x, P + 1, hz1 - 5, "campfire[lit=true]")
    for x in range(fx - 3, fx + 4):
        s.set(x, P + 5, hz1 - 5, "bricks")
        s.set(x, P + 5, hz1 - 4, "brick_stairs[facing=north,half=top]")
    for y in range(P + 6, P + 12):
        s.set(fx, y, hz1 - 5, "bricks")
        if y > P + 8:
            s.set(fx, y, hz1 - 4, "chain")
    # anvil stations and work tables
    for x in range(hx0 + 2, hx1 - 1, 4):
        if abs(x - fx) > 4:
            s.set(x, P, hz1 - 3, "anvil[facing=east]")
            s.set(x, P, hz1 - 5, "smithing_table" if x % 8 else "grindstone[face=floor]")
    for x in (fx - 5, fx + 5):
        s.set(x, P, hz1 - 1, "anvil[facing=north]")
    # weapon display on the back wall, ore intake bins
    for x in range(hx0 + 2, hx1 - 1):
        if x % 3 == 0:
            s.set(x, P + 2, hz0 + 7, "lightning_rod[facing=up]")
            s.set(x, P + 3, hz0 + 7, "iron_bars")
    for x, c in ((hx0 + 4, "red"), (hx1 - 4, "red"), (fx - 4, "red"), (fx + 4, "red")):
        banner(s, x, P + 5, hz1 + 1, c, "south", [("border", "yellow"), ("triangle_top", "yellow"), ("circle", "black")])
    for x in range(hx0 + 1, hx1):
        if x % 4 == 1:
            s.set(x, P, hz0 + 1, "blast_furnace[facing=south,lit=true]")
            s.set(x + 1, P, hz0 + 1, "chest[facing=south]")
    for x in range(hx0 + 4, hx1 - 3, 8):
        hanging_lantern(s, x, P + 7, (hz0 + hz1) // 2 + 3, chain=1)
        hanging_lantern(s, x, P + 6, hz0 + 4, chain=0)

    # ore intake balcony (east), with carts on a short rail, crane above
    for x in range(hx1 + 1, 56):
        for z in range(14, 28):
            s.set(x, P - 1, z, "spruce_planks")
        s.set(x, P, 13, "spruce_fence")
        s.set(x, P, 28, "spruce_fence")
    for z in range(14, 28):
        s.set(56, P, z, "spruce_fence")
    for x in range(hx1 + 2, 55, 4):
        for y in range(G, P - 1):
            s.set(x, y, 27, "spruce_log[axis=y]")
            s.set(x, y, 14, "spruce_log[axis=y]")
    for z in range(15, 27):
        s.set(50, P, z, "rail[shape=north_south]")
    for z, ore in ((17, "raw_iron_block"), (20, "raw_gold_block"), (23, "raw_copper_block")):
        ore_cart(s, 50, P, z, ore, axis="z")
    crane(s, 53, P, 9, height=12, jib=8, facing="south", load="barrel[facing=up]")

    # path, lamps, trees
    for x, z in ((4, 38), (24, 40), (40, 39), (52, 40)):
        lamp_post(s, x, G + 2 if s.name_at(x, G + 1, z) not in (None, "air") else G, z, post="spruce_fence")
    for x, z in ((2, 40), (32, 42), (48, 42), (55, 36), (2, 2), (54, 3)):
        y = max(yy for yy in range(s.sy) if s.name_at(x, yy, z) not in (None, "air")) + 1
        tree(s, rng, x, y, z, "spruce", h=7)

    s.carve_unset(G)
    s.finalize()
    return s
