"""Concept 14 - The Skybreak Monastery (Skybreak Isles aerial landmark), atlas footprint 110 x 85.

A chain of floating islands: a large main island crowned by the ruined monastery (gothic arches,
rose window, bell tower stump, shrine chambers), smaller islets linked by rope bridges, a timber
landing deck with a painted circle for aircraft, flight-approach marker posts with lanterns,
cherry trees and waterfalls spilling off the island edges.
Place high in the sky: the template has no ground; y=0 is the bottom of the deepest island.
"""
from lwbuild.kit import arch_wall, floating_island, leaf_blob, rope_bridge, value_noise
from lwbuild.shapes import Palette, banner, circle_points, fill, lamp_post, new_rng, put, scatter, spire
from lwbuild.structure import Structure

META = {"id": "skybreak_monastery", "concept": "14", "name": "The Skybreak Monastery", "region": "skybreak_isles",
        "role": "Aerial landmark", "footprint": [110, 85]}


def cherry(s, rng, x, y, z):
    for yy in range(y, y + 5):
        s.set(x, yy, z, "cherry_log[axis=y]")
    s.set(x + 1, y + 4, z, "cherry_log[axis=x]")
    s.set(x - 1, y + 3, z, "cherry_log[axis=x]")
    leaf_blob(s, rng, x, y + 6, z, 3, "cherry_leaves[persistent=true]", ry=2)


def build():
    s = Structure(META["id"], (110, 70, 85))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 3), ("tuff", 2), ("calcite", 1), ("diorite", 1)])
    ruin = Palette(rng, [("stone_bricks", 4), ("mossy_stone_bricks", 3), ("cracked_stone_bricks", 2),
                         ("polished_andesite", 1)])
    n = value_noise(rng, 110, 85, 6)

    # islands: (cx, cz, top, radius, depth)
    main = (60, 30, 42, 22, 26)
    islands = [main, (20, 22, 36, 10, 14), (14, 60, 30, 9, 12), (52, 68, 26, 12, 14), (95, 60, 38, 9, 12),
               (98, 16, 48, 7, 9)]
    for cx, cz, top, r, d in islands:
        floating_island(s, rng, cx, cz, top, r, d, rock=rock, noise=n)
    T = main[2]

    # ---- the monastery ruin on the main island
    mx0, mz0, mx1, mz1 = 48, 14, 74, 36
    for x in range(mx0, mx1 + 1):
        for z in range(mz0, mz1 + 1):
            put(s, x, T - 1, z, ruin)
    # nave walls with gothic arched windows, partly collapsed
    for z in range(mz0, mz1 + 1):
        for x in (mx0, mx1):
            h = 14 if (z - mz0) % 5 else 16
            if rng.random() < 0.12:
                h = rng.randint(4, 9)
            for y in range(T, T + h):
                put(s, x, y, z, ruin)
    for zz in range(mz0 + 2, mz1 - 2, 5):
        for x in (mx0, mx1):
            for y in range(T + 4, T + 10):
                for dz in (1, 2):
                    if s.name_at(x, y, zz + dz) not in (None, "air"):
                        s.set(x, y, zz + dz, "air")
    # west (rear) wall with a rose window
    for x in range(mx0, mx1 + 1):
        for y in range(T, T + 18 - abs(x - 61) // 2):
            put(s, x, y, mz0, ruin)
    for dx, dy in circle_points(4, filled=True):
        d = (dx * dx + dy * dy) ** 0.5
        p = (61 + dx, T + 11 + dy, mz0)
        s.set(*p, "stone_bricks" if d > 3.4 or dx == 0 or dy == 0 or abs(dx) == abs(dy) else
              ("pink_stained_glass_pane" if d < 2 else "light_blue_stained_glass_pane"))
    # front facade with a great arch (south)
    arch_wall(s, mx0, mx1, T, mz1, 16, ruin, opening=True, depth=2)
    for x in range(mx0, mx1 + 1):
        if rng.random() < 0.3:
            for y in range(T + 13, T + 16):
                s.set(x, y, mz1, "air")
    # bell tower stump (north-east corner)
    for y in range(T, T + 26):
        for x in range(mx1 - 2, mx1 + 4):
            for z in range(mz0 - 3, mz0 + 3):
                if x in (mx1 - 2, mx1 + 3) or z in (mz0 - 3, mz0 + 2):
                    if y < T + 22 or rng.random() < 0.6:
                        put(s, x, y, z, ruin)
    for y in range(T + 18, T + 22):
        for x in (mx1, mx1 + 1):
            s.set(x, y, mz0 - 3, "air")
    # shrine chamber at the apse: altar, candles, banners
    fill(s, 58, T, mz0 + 2, 64, T, mz0 + 4, "chiseled_stone_bricks")
    s.set(61, T + 1, mz0 + 3, "lodestone")
    for x in (58, 64):
        s.set(x, T + 1, mz0 + 3, "candle[candles=4,lit=true]")
        banner(s, x, T + 6, mz0 + 1, "red", "south", [("border", "white"), ("flower", "white"), ("circle", "pink")])
    # moss and vines on the ruin
    for (x, y, z), st in list(s.blocks.items()):
        if st[0] in ("mossy_stone_bricks",) and s.get(x, y, z + 1) is None and rng.random() < 0.25:
            s.set(x, y, z + 1, "vine[north=true]")
    # broad stairs from the landing deck up to the monastery
    for i in range(6):
        for x in range(58, 65):
            s.set(x, T - 1 - i, mz1 + 3 + i, "mossy_stone_brick_stairs[facing=north]")
            for y in range(T - 6, T - 1 - i):
                s.set(x, y, mz1 + 3 + i, "stone_bricks")
    # columns of a cloister along the east side
    for z in range(mz0 + 2, mz1, 4):
        for y in range(T, T + 6):
            put(s, mx1 + 5, y, z, ruin)
        s.set(mx1 + 5, T + 6, z, "mossy_stone_brick_slab[type=bottom]")

    # ---- landing deck (south-east of the main island, cantilevered)
    lx, lz, ly = 80, 40, T - 6
    for dx, dz in circle_points(8, filled=True):
        s.set(lx + dx, ly, lz + dz, "spruce_planks")
    for dx, dz in circle_points(6):
        s.set(lx + dx, ly, lz + dz, "white_terracotta")
    for d in range(-3, 4):
        s.set(lx + d, ly, lz, "red_terracotta")
        s.set(lx, ly, lz + d, "red_terracotta")
    for dx, dz in circle_points(9):
        s.set(lx + dx, ly + 1, lz + dz, "spruce_fence")
    for dx, dz in ((-9, 0), (9, 0), (0, 9), (0, -9)):
        s.set(lx + dx, ly + 1, lz + dz, "air")
    for dx, dz in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
        for y in range(ly - 10, ly):
            s.set(lx + dx, y, lz + dz, "spruce_log[axis=y]")
        lamp_post(s, lx + dx, ly + 1, lz + dz, post="spruce_fence", height=2)
    # canopy pavilion on the deck edge
    for x in range(lx + 3, lx + 9):
        for z in range(lz - 8, lz - 4):
            s.set(x, ly + 4, z, "red_wool" if x % 2 else "white_wool")
    for x, z in ((lx + 3, lz - 8), (lx + 8, lz - 8), (lx + 3, lz - 5), (lx + 8, lz - 5)):
        for y in range(ly + 1, ly + 4):
            s.set(x, y, z, "spruce_fence")
    rope_bridge(s, (lx - 9, ly, lz), (mx1 - 2, T - 1, lz), sag=0)

    # ---- rope bridges between islands
    rope_bridge(s, (29, 35, 22), (39, T - 1, 24), sag=2)
    rope_bridge(s, (20, 35, 31), (16, 29, 52), sag=3)
    rope_bridge(s, (22, 29, 60), (41, 25, 66), sag=2)
    rope_bridge(s, (63, 25, 66), (86, 37, 60), sag=3)
    rope_bridge(s, (60, T - 1, 51), (55, 25, 57), sag=1)
    rope_bridge(s, (80, T - 1, 22), (92, 47, 17), sag=1)

    # ---- flight approach markers: lantern posts with streamers along the islands' rims
    for x, z, top in ((20, 22, 36), (14, 60, 30), (52, 68, 26), (95, 60, 38), (98, 16, 48)):
        for y in range(top, top + 5):
            s.set(x, y, z, "stripped_dark_oak_log[axis=y]")
        s.set(x, top + 5, z, "lantern")
        banner(s, x, top + 3, z + 1, "red", "south", [("stripe_middle", "white"), ("border", "white")])
    # small shrine on the north-east islet
    sx, sz, st = 98, 16, 48
    for dx in (-2, 2):
        for dz in (-2, 2):
            for y in range(st, st + 4):
                put(s, sx + dx, y, sz + dz, ruin)
    spire(s, sx, sz, 3, st + 4, "deepslate_tile_stairs", "deepslate_tiles", height_per_ring=1)
    s.set(sx, st, sz, "chiseled_stone_bricks")
    s.set(sx, st + 1, sz, "lantern")

    # ---- cherry trees, grass, waterfalls off the edges
    for x, z in ((40, 34), (46, 42), (76, 30), (24, 18), (16, 24), (12, 62), (54, 70), (48, 64), (96, 62)):
        top = max((y for y in range(s.sy) if s.name_at(x, y, z) == "grass_block"), default=None)
        if top is not None:
            cherry(s, rng, x, top + 1, z)
    for cx, cz, top, r, d in islands:
        scatter(s, rng, cx - r, cz - r, cx + r, cz + r, top, ["short_grass", "pink_petals[flower_amount=3]",
                                                              "short_grass", "allium", "fern"], 0.25,
                need_below=("grass_block",))
    for (x, z, top) in ((60, 52, T), (30, 22, 36), (52, 80, 26), (103, 60, 38)):
        for y in range(max(0, top - 30), top):
            if s.get(x, y, z) is None or s.name_at(x, y, z) == "air":
                s.set(x, y, z, "water")
        s.set(x, top - 1, z, "water")
    s.finalize()
    return s
