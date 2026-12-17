"""Concept 17 - The Sovereign Vault (Ashen Reach chapter fortress), atlas footprint 112 x 96.

A dark ancient fortress in red badlands: a broken road with outer encounter ruins and a rally
point, an outer gate, a guard court, a grand stairway up to the keep, and the sealed vault door
glowing with ember light. Towers with red banners and braziers. Front faces south (+z).
The interior beyond the vault door is Chamber of the Ember (concept 18), a separate template.
"""
from lwbuild.kit import brazier, curtain_wall, square_tower, value_noise
from lwbuild.shapes import Palette, banner, circle_points, fill, new_rng, put, scatter, spire, stair_flight
from lwbuild.structure import Structure

META = {"id": "sovereign_vault", "concept": "17", "name": "The Sovereign Vault", "region": "ashen_reach",
        "role": "Chapter fortress", "footprint": [112, 96]}
G = 3
C = G + 6      # court level
K = G + 14     # keep terrace


def build():
    s = Structure(META["id"], (112, 72, 96))
    rng = new_rng(META["id"])
    dark = Palette(rng, [("polished_blackstone_bricks", 5), ("cracked_polished_blackstone_bricks", 2),
                         ("deepslate_bricks", 3), ("blackstone", 1), ("deepslate_tiles", 1)])
    badland = Palette(rng, [("red_terracotta", 3), ("terracotta", 2), ("orange_terracotta", 1), ("red_sand", 2),
                            ("brown_terracotta", 1)])
    red = [("border", "black"), ("cross", "yellow"), ("circle", "red"), ("triangle_top", "black")]
    n = value_noise(rng, 112, 96, 10)

    # badlands terrain with mesas at the edges
    for x in range(112):
        for z in range(96):
            h = G + int(n(x, z) * 3)
            if x < 8 or x > 103:
                h += int(n(x, z % 90) * 14)
            for y in range(0, h):
                put(s, x, y, z, badland if y > h - 5 else "terracotta")
    # ---- outer encounter ruins and the broken road (south)
    for z in range(66, 96):
        for x in range(50, 62):
            y = G + int(n(x, z) * 3)
            if rng.random() < 0.75:
                s.set(x, y - 1, z, rng.choice(["polished_blackstone_bricks", "cracked_polished_blackstone_bricks",
                                               "blackstone", "gravel"]))
    for x, z in ((40, 80), (70, 78), (36, 70), (76, 88), (44, 90)):
        for y in range(G, G + rng.randint(3, 7)):
            put(s, x, y, z, dark)
            if rng.random() < 0.5:
                put(s, x + 1, y, z, dark)
    # rally point: flat ring with banners and braziers before the gate
    for dx, dz in circle_points(6, filled=True):
        s.set(56 + dx, G + 1, 80 + dz, "polished_blackstone")
        for y in range(G + 2, G + 6):
            s.set(56 + dx, y, 80 + dz, "air")
    for dx, dz in ((-6, 0), (6, 0)):
        for y in range(G + 2, G + 7):
            s.set(56 + dx, y, 80 + dz, "dark_oak_fence")
        banner(s, 56 + dx, G + 6, 81 + dz, "red", "south", red)
    for dx, dz in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
        brazier(s, 56 + dx, G + 1, 80 + dz)

    # ---- outer wall with gate (z ~ 60)
    curtain_wall(s, (14, 60), (49, 60), G, 12, dark, thick=3, walk="polished_blackstone")
    curtain_wall(s, (63, 60), (97, 60), G, 12, dark, thick=3, walk="polished_blackstone")
    curtain_wall(s, (14, 20), (14, 62), G, 12, dark, thick=3, walk="polished_blackstone")
    curtain_wall(s, (95, 20), (95, 62), G, 12, dark, thick=3, walk="polished_blackstone")
    for tx in (10, 46, 60, 92):
        square_tower(s, tx, 57, 9, G, 18, dark, crenel="polished_blackstone_wall")
        banner(s, tx + 4, G + 12, 66, "red", "south", red)
        brazier(s, tx + 4, G + 18, 61)
    # gate passage and doors
    for x in range(50, 63):
        for z in range(56, 66):
            for y in range(G, G + 10):
                s.set(x, y, z, "air")
    for x in range(50, 63):
        for y in range(G + 10, G + 13):
            for z in range(57, 64):
                put(s, x, y, z, dark)
    for x in range(51, 62):
        for y in range(G, G + 8):
            if x in (51, 61) or y == G + 7:
                s.set(x, y, 60, "iron_bars")
    for x in range(50, 63):
        s.set(x, G + 10, 64, "polished_blackstone_brick_stairs[facing=north,half=top]")
    fill(s, 50, G - 1, 56, 62, G - 1, 66, "polished_blackstone_bricks")

    # ---- guard court (between outer wall and keep terrace)
    for x in range(17, 95):
        for z in range(23, 57):
            for y in range(G, C):
                put(s, x, y, z, "blackstone" if y < C - 1 else dark)
            for y in range(C, C + 12):
                s.set(x, y, z, "air")
    stair_flight(s, 50, 62, 58, G, C - G, "north", "polished_blackstone_brick_stairs")
    for x in range(50, 63):
        for i in range(C - G):
            for y in range(G, G + i):
                s.set(x, y, 58 - i, "polished_blackstone_bricks")
    for x, z in ((24, 30), (24, 48), (88, 30), (88, 48)):
        for y in range(C, C + 8):
            put(s, x, y, z, dark)
        brazier(s, x, C + 8, z)
    for x in range(20, 92, 6):
        brazier(s, x, C, 54)

    # ---- keep terrace and grand stairway
    for x in range(30, 82):
        for z in range(8, 36):
            for y in range(C, K):
                put(s, x, y, z, dark)
    stair_flight(s, 48, 64, 46, C, K - C, "north", "polished_blackstone_brick_stairs",
                 fill_below="polished_blackstone_bricks")
    for x in (47, 65):
        for i in range(K - C + 1):
            put(s, x, C + i, 46 - i, dark)
            if i % 3 == 0:
                brazier(s, x, C + i + 1, 46 - i)
    # the keep
    kx0, kz0, kx1, kz1 = 36, 8, 76, 30
    for y in range(K, K + 30):
        for x in range(kx0, kx1 + 1):
            for z in range(kz0, kz1 + 1):
                if x in (kx0, kx1) or z in (kz0, kz1):
                    put(s, x, y, z, dark)
                elif y == K:
                    s.set(x, y, z, "polished_blackstone")
                else:
                    s.set(x, y, z, "air")
    # buttresses and stepped upper storeys
    for x in range(kx0, kx1 + 1, 5):
        for i in range(10):
            for y in range(K, K + 22 - i * 2):
                put(s, x, y, kz1 + i // 3, dark)
    for (tx, tz) in ((kx0 - 4, kz0 - 2), (kx1 - 4, kz0 - 2), (kx0 - 4, kz1 - 6), (kx1 - 4, kz1 - 6)):
        square_tower(s, tx, tz, 9, K, 36, dark, roof="deepslate_tile_stairs", roof_block="deepslate_tiles",
                     window="red_stained_glass_pane")
    for y in range(K + 30, K + 42):
        for x in range(46, 67):
            for z in range(12, 26):
                if x in (46, 66) or z in (12, 25):
                    put(s, x, y, z, dark)
    for x in range(46, 67):
        for z in range(12, 26):
            s.set(x, K + 42, z, "polished_blackstone_bricks")
    spire(s, 56, 18, 7, K + 43, "deepslate_tile_stairs", "deepslate_tiles", height_per_ring=2)
    # glowing slits up the keep face
    for x in (44, 50, 62, 68):
        for y in range(K + 8, K + 26):
            if y % 3:
                s.set(x, y, kz1, "red_stained_glass")
    # the vault door: huge recessed portal with an ember sigil
    dx0, dx1 = 49, 63
    for x in range(dx0, dx1 + 1):
        for y in range(K + 1, K + 17):
            for z in (kz1, kz1 + 1, kz1 + 2, kz1 + 3):
                s.set(x, y, z, "air")
    for x in range(dx0 + 1, dx1):
        for y in range(K + 1, K + 16):
            dx = x - 56
            dy = y - (K + 8)
            on_sigil = abs(dx) == abs(dy) or dx == 0 or (dx * dx + dy * dy) in range(20, 30)
            s.set(x, y, kz1, "shroomlight" if on_sigil and abs(dy) < 7 else
                  ("red_nether_bricks" if (x + y) % 4 else "polished_blackstone"))
    for x in range(dx0, dx1 + 1):
        s.set(x, K + 17, kz1 + 3, "polished_blackstone_brick_stairs[facing=north,half=top]")
        s.set(x, K + 16, kz1 + 3, "chain" if x % 3 == 0 else "air")
    for x in (dx0 - 2, dx1 + 2):
        banner(s, x, K + 14, kz1 + 4, "red", "south", red)
        brazier(s, x, K, kz1 + 6)

    s.carve_unset(G)
    s.finalize()
    return s
