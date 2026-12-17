"""Concept 15 - Frostwatch Observatory (Frostwatch exploration outpost), atlas footprint 54 x 48.

A high-altitude station on a snowy summit: a round stone observatory with a copper-slit dome and
a brass telescope, a lattice beacon tower, a timber weather shelter with an instrument room and a
glass conservatory, a weather vane and windsock, and a landing ledge with a switchback stair.
Front faces south (+z).
"""
from lwbuild.kit import dome, rock_mass, tree, value_noise
from lwbuild.shapes import (Palette, banner, circle_points, fill, gable_roof, hanging_lantern, lamp_post, new_rng,
                            put, window)
from lwbuild.structure import Structure

META = {"id": "frostwatch_observatory", "concept": "15", "name": "Frostwatch Observatory", "region": "frostwatch",
        "role": "Exploration outpost", "footprint": [54, 48]}
G = 3
S = G + 16   # summit plateau


def build():
    s = Structure(META["id"], (54, 62, 48))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 2), ("tuff", 1), ("packed_ice", 1), ("snow_block", 2)])
    wall = Palette(rng, [("stone_bricks", 5), ("cracked_stone_bricks", 1), ("polished_andesite", 2)])
    n = value_noise(rng, 54, 48, 7)

    # snowy mountain: plateau in the middle, slopes down to the edges
    def height(x, z):
        d = max(abs(x - 26) / 27, abs(z - 20) / 26)
        if d < 0.55:
            return S
        return S - (d - 0.55) * 36 + n(x, z) * 4
    fill(s, 0, 0, 0, 53, G - 1, 47, "stone")
    rock_mass(s, rng, 0, 0, 53, 47, lambda x, z: max(G, height(x, z)), base=G, pal=rock)
    for x in range(54):
        for z in range(48):
            h = int(max(G, height(x, z)))
            s.set(x, h - 1, z, "snow_block")
            if rng.random() < 0.6:
                s.set(x, h, z, f"snow[layers={rng.randint(1, 3)}]")

    # plateau paving
    for x in range(12, 42):
        for z in range(6, 34):
            if s.name_at(x, S - 1, z) == "snow_block" and rng.random() < 0.6:
                put(s, x, S - 1, z, wall)
            if s.name_at(x, S, z) == "snow":
                if rng.random() < 0.6:
                    s.set(x, S, z, "air")

    # ---- observatory: round tower, dome, telescope
    ox, oz, r = 26, 16, 7
    for y in range(S, S + 12):
        for dx, dz in circle_points(r):
            put(s, ox + dx, y, oz + dz, wall)
        for dx, dz in circle_points(r - 1, filled=True):
            s.set(ox + dx, y, oz + dz, "air" if y > S else "polished_andesite")
    for dx, dz in circle_points(r, filled=True):
        s.set(ox + dx, S + 12, oz + dz, "stone_bricks")
    for dx, dz in circle_points(r + 1):
        s.set(ox + dx, S + 12, oz + dz, "stone_brick_slab[type=bottom]")
        s.set(ox + dx, S + 13, oz + dz, "spruce_fence")
    dome(s, ox, S + 13, oz, r - 1, "smooth_quartz", slit=("x", 3, "waxed_cut_copper"))
    for dx, dz in circle_points(r - 2, filled=True):
        for y in range(S + 13, S + 13 + r - 1):
            if (dx * dx + dz * dz + (y - S - 13) ** 2) ** 0.5 < r - 2:
                s.set(ox + dx, y, oz + dz, "air")
    # telescope: brass tube angled up and out through the slit (south)
    for i in range(11):
        y = S + 15 + i // 2
        z = oz + 1 + i
        for dx in (-1, 0, 1):
            if abs(dx) == 1 and i in (0, 10):
                continue
            s.set(ox + dx, y, z, "waxed_cut_copper" if i % 4 else "gold_block")
        s.set(ox, y + 1, z, "waxed_cut_copper")
    s.set(ox, S + 21, oz + 11, "light_blue_stained_glass")
    for y in range(S + 1, S + 15):
        s.set(ox, y, oz, "stripped_dark_oak_log[axis=y]")
    # windows, door, banner
    for y in (S + 3, S + 8):
        for dx, dz in ((0, r), (r, 0), (-r, 0)):
            s.set(ox + dx, y, oz + dz, "glass_pane")
            s.set(ox + dx, y + 1, oz + dz, "glass_pane")
    s.set(ox, S + 1, oz + r, "spruce_door[facing=south,half=lower]")
    s.set(ox, S + 2, oz + r, "spruce_door[facing=south,half=upper]")
    banner(s, ox, S + 6, oz + r + 1, "red", "south", [("border", "yellow"), ("circle", "yellow"), ("cross", "red")])
    # interior: spiral stair, star charts
    for i in range(11):
        ring = [(-5, 0), (-4, 3), (-2, 5), (1, 5), (4, 3), (5, 0), (4, -3), (1, -5), (-2, -5), (-4, -3), (-5, -1)]
        dx, dz = ring[i]
        s.set(ox + dx, S + 1 + i, oz + dz, "spruce_planks")
    s.set(ox - 3, S + 1, oz - 3, "cartography_table")
    s.set(ox + 3, S + 1, oz - 3, "lectern[facing=south]")
    s.set(ox - 3, S + 1, oz + 3, "chest[facing=east]")

    # ---- weather shelter and instrument room (east), with glass conservatory
    wx0, wz0, wx1, wz1 = 34, 18, 44, 28
    fill(s, wx0, S - 1, wz0, wx1, S - 1, wz1, "spruce_planks")
    for x in range(wx0, wx1 + 1):
        for z in range(wz0, wz1 + 1):
            if x in (wx0, wx1) or z in (wz0, wz1):
                for y in range(S, S + 5):
                    s.set(x, y, z, "spruce_log[axis=y]" if (x in (wx0, wx1) and z in (wz0, wz1)) else "spruce_planks")
            else:
                for y in range(S, S + 5):
                    s.set(x, y, z, "air")
    gable_roof(s, wx0, wz0, wx1, wz1, S + 5, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
    for x in range(wx0 - 1, wx1 + 2):
        for z in range(wz0 - 1, wz1 + 2):
            for y in range(S + 5, S + 14):
                if s.name_at(x, y, z) == "spruce_stairs" and s.get(x, y + 1, z) is None:
                    s.set(x, y + 1, z, "snow[layers=2]")
    window(s, wx0 + 2, S + 2, wz1, 2, 2, "x")
    window(s, wx1 - 3, S + 2, wz1, 2, 2, "x")
    s.set(wx0 + 5, S, wz1, "spruce_door[facing=south,half=lower]")
    s.set(wx0 + 5, S + 1, wz1, "spruce_door[facing=south,half=upper]")
    s.set(wx0 + 2, S, wz0 + 2, "campfire[lit=true]")
    s.set(wx1 - 2, S, wz0 + 2, "bookshelf")
    s.set(wx1 - 2, S + 1, wz0 + 2, "lectern[facing=west]")
    hanging_lantern(s, (wx0 + wx1) // 2, S + 5, (wz0 + wz1) // 2, chain=0)
    # conservatory (glass room) south-west
    cx0, cz0, cx1, cz1 = 14, 22, 22, 30
    fill(s, cx0, S - 1, cz0, cx1, S - 1, cz1, "polished_andesite")
    for x in range(cx0, cx1 + 1):
        for z in range(cz0, cz1 + 1):
            edge = x in (cx0, cx1) or z in (cz0, cz1)
            for y in range(S, S + 5):
                corner = x in (cx0, cx1) and z in (cz0, cz1)
                s.set(x, y, z, "waxed_cut_copper" if corner else ("glass" if edge else "air"))
            s.set(x, S + 5, z, "glass" if not edge else "waxed_cut_copper_slab[type=bottom]")
    for x in range(cx0 + 1, cx1):
        for z in range(cz0 + 1, cz1):
            if (x + z) % 3 == 0:
                s.set(x, S, z, "potted_fern" if (x + z) % 2 else "flowering_azalea")

    # ---- lattice beacon tower (west)
    bx, bz = 10, 10
    for y in range(S, S + 22):
        for dx, dz in ((0, 0), (3, 0), (0, 3), (3, 3)):
            s.set(bx + dx, y, bz + dz, "iron_bars" if y % 4 else "polished_andesite")
        if y % 4 == 0:
            for k in range(4):
                for p in ((bx + k, bz), (bx + k, bz + 3), (bx, bz + k), (bx + 3, bz + k)):
                    s.set(p[0], y, p[1], "stripped_spruce_log[axis=x]" if p[1] in (bz, bz + 3) else "stripped_spruce_log[axis=z]")
    fill(s, bx, S + 22, bz, bx + 3, S + 22, bz + 3, "smooth_stone")
    for dx, dz in ((1, 1), (2, 1), (1, 2), (2, 2)):
        s.set(bx + dx, S + 23, bz + dz, "sea_lantern")
        s.set(bx + dx, S + 24, bz + dz, "light_blue_stained_glass")
    for k in range(4):
        for p in ((bx + k, bz), (bx + k, bz + 3), (bx, bz + k), (bx + 3, bz + k)):
            s.set(p[0], S + 23, p[1], "iron_bars")
    s.set(bx + 1, S + 25, bz + 1, "lightning_rod")
    # weather vane and windsock on the shelter roof
    for y in range(S + 11, S + 15):
        s.set(wx0 + 1, y, wz0 + 1, "iron_bars" if y < S + 14 else "lightning_rod")
    s.set(wx0 + 2, S + 13, wz0 + 1, "red_wool")
    s.set(wx0 + 3, S + 13, wz0 + 1, "white_wool")
    s.set(wx0 + 4, S + 13, wz0 + 1, "red_wool")

    # ---- landing ledge (east, lower) and switchback stair down the south face
    for x in range(44, 54):
        for z in range(6, 18):
            s.set(x, S - 1, z, "spruce_planks" if (x + z) % 4 else "stripped_spruce_log[axis=x]")
            for y in range(S, S + 6):
                s.set(x, y, z, "air")
        if x % 3 == 0:
            for y in range(G, S - 1):
                if s.name_at(x, y, 17) in (None, "air"):
                    s.set(x, y, 17, "spruce_log[axis=y]")
    for x in range(44, 54):
        s.set(x, S, 5, "spruce_fence")
        s.set(x, S, 18, "spruce_fence")
    for z in range(6, 18):
        s.set(53, S, z, "spruce_fence")
    for z in (8, 15):
        lamp_post(s, 52, S, z, post="spruce_fence", height=2)
    for z in range(9, 15):
        s.set(48, S - 1, z, "yellow_terracotta")
    # switchback stair: from the south edge up to the plateau
    sx, sz = 28, 47
    y = G
    z = sz
    x = sx
    flights = 0
    while y < S and flights < 8:
        for i in range(5):
            if y >= S:
                break
            for w in (0, 1, 2):
                s.set(x + w, y, z, "stone_brick_stairs[facing=north]")
                for yy in range(G, y):
                    if s.name_at(x + w, yy, z) in (None, "air"):
                        s.set(x + w, yy, z, "stone_bricks")
                for yy in range(y + 1, y + 4):
                    s.set(x + w, yy, z, "air")
            s.set(x - 1, y + 1, z, "spruce_fence")
            s.set(x + 3, y + 1, z, "spruce_fence")
            y += 1
            z -= 1
        flights += 1
    lamp_post(s, sx - 1, G, sz, post="spruce_fence", height=3)
    # snowy spruces
    for x, z in ((3, 40), (8, 44), (46, 42), (50, 36), (2, 30), (48, 26)):
        h = int(max(G, height(x, z)))
        tree(s, rng, x, h, z, "spruce", h=6)
    s.finalize()
    return s
