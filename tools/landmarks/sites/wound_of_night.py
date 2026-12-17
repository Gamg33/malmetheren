"""Concept 21 - The Wound of Night (rift gateway), atlas footprint 64 x 60.

A fortified boundary outpost at the edge of the corruption. A lower plaza holds the expedition
lodge (with its brass ward engine), the supply cache, the ward stone and the return gate at the
south entrance; a grand stair climbs to the upper bluff where the spired rift portal stands beside
a ruined tower, ringed by a soul-lantern perimeter.
The portal opening is purple stained glass, a decorative stand-in: the real rift transition is
mod content (no vanilla nether portal blocks, which would send players to the Nether).
"""
import math

from lwbuild.kit import gear, rock_mass, tree, value_noise
from lwbuild.shapes import (Palette, banner, door, fill, gable_roof, hanging_lantern, new_rng, put,
                            scatter, timber_walls, window)
from lwbuild.structure import Structure

META = {"id": "wound_of_night", "concept": "21", "name": "The Wound of Night", "region": "wound_of_night",
        "role": "Rift gateway", "footprint": [64, 60]}
G = 3
UP = G + 10          # walking level of the upper bluff
W, H, D = 64, 46, 60
SIGIL = [("cross", "white"), ("circle", "white"), ("border", "black")]


def soul_post(s, x, y, z):
    s.set(x, y, z, "polished_deepslate")
    s.set(x, y + 1, z, "deepslate_tile_wall")
    s.set(x, y + 2, z, "deepslate_tile_wall")
    s.set(x, y + 3, z, "soul_lantern[hanging=false]")


def portal(s, x0, z, y, rng):
    """Pointed spired gate, 15 wide, opening 9 x 13 of purple glass."""
    corrupt = Palette(rng, [("crying_obsidian", 3), ("obsidian", 2), ("purpur_block", 1)])
    w, h = 15, 18
    for dx in range(w):
        for dy in range(h):
            x = x0 + dx
            c = dx - (w - 1) / 2
            # pointed arch: opening narrows above dy 9
            half = 4.5 if dy < 9 else 4.5 - (dy - 9) * 0.75
            inside = abs(c) < half and dy < 15
            if inside:
                for dz in (0, 1):
                    s.set(x, y + dy, z + dz, "purple_stained_glass")
            elif abs(c) < half + 2 and dy < 17:
                for dz in (-1, 0, 1, 2):
                    put(s, x, y + dy, z + dz, corrupt if abs(c) >= half + 1 or dz in (0, 1) else "purpur_pillar[axis=y]")
    s.set(x0 + 7, y + 14, z - 1, "amethyst_block")
    # side spires
    for sx in (x0 - 2, x0 + w + 1):
        for dy in range(0, 20):
            r = 1 if dy < 15 else 0
            for dx in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    s.set(sx + dx, y + dy, z + 1 + dz, "purpur_pillar[axis=y]" if dx == dz == 0 else "deepslate_bricks")
        s.set(sx, y + 20, z + 1, "amethyst_cluster[facing=up]")
        for dy in (6, 12):
            s.set(sx, y + dy, z - 1, "soul_lantern[hanging=false]")
    for dx in (2, 7, 12):
        s.set(x0 + dx, y + 17, z, "end_rod[facing=up]")
    # threshold
    fill(s, x0 - 1, y - 1, z - 4, x0 + w, y - 1, z + 4, "polished_blackstone_bricks")
    for dx in range(3, 12):
        s.set(x0 + dx, y - 1, z - 2, "crying_obsidian" if dx % 2 else "obsidian")


def build():
    s = Structure(META["id"], (W, H, D))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("deepslate", 5), ("cobbled_deepslate", 3), ("tuff", 1), ("stone", 2)])
    brick = Palette(rng, [("deepslate_bricks", 5), ("cracked_deepslate_bricks", 2), ("deepslate_tiles", 1)])
    noise = value_noise(rng, W, D, cell=9)

    fill(s, 0, 0, 0, W - 1, G - 2, D - 1, "deepslate")
    fill(s, 0, G - 1, 0, W - 1, G - 1, D - 1, "coarse_dirt")
    for x in range(W):
        for z in range(D):
            r = rng.random()
            s.set(x, G - 1, z, "podzol" if r < 0.35 else ("moss_block" if r < 0.45 else "coarse_dirt"))

    # upper bluff (north), rough rock faces
    def bluff(x, z):
        edge = 24 + noise(x, z) * 5
        if z > edge:
            return 0
        return UP + (noise(x, (z + 30) % D) * 4 if (x < 8 or x > 56 or z < 3) else 0)
    rock_mass(s, rng, 0, 0, W - 1, 30, bluff, base=G - 1, pal=rock, top="moss_block")
    for x in range(W):
        for z in range(0, 31):
            if s.get(x, UP - 1, z) is not None and s.get(x, UP, z) is None:
                s.set(x, UP - 1, z, "podzol" if rng.random() < 0.6 else "moss_block")
            if s.get(x, UP - 1, z) is not None and rng.random() < 0.05:
                s.set(x, UP, z, "sculk")

    # grand stair from the plaza to the bluff
    sx0, sx1 = 28, 37
    for i in range(10):
        z = 32 - i
        for x in range(sx0, sx1 + 1):
            for y in range(G - 1, G + i):
                s.set(x, y, z, "deepslate_bricks")
            s.set(x, G + i, z, "deepslate_brick_stairs[facing=south]")
            for y in range(G + i + 1, UP + 6):
                s.set(x, y, z, "air")
        for x in (sx0 - 1, sx1 + 1):
            for y in range(G - 1, G + i + 1):
                s.set(x, y, z, "deepslate_bricks")
            s.set(x, G + i + 1, z, "deepslate_brick_wall")
    for z in range(13, 23):
        for x in range(sx0, sx1 + 1):
            for y in range(UP, UP + 6):
                if s.get(x, y, z) is not None and s.name_at(x, y, z) != "air":
                    s.set(x, y, z, "air")
            s.set(x, UP - 1, z, "polished_deepslate" if (x + z) % 3 else "deepslate_tiles")
    for x, z in ((sx0 - 1, 33), (sx1 + 1, 33), (sx0 - 1, 22), (sx1 + 1, 22)):
        soul_post(s, x, G if z > 30 else UP, z)
    for x in (sx0 - 1, sx1 + 1):
        banner(s, x, G + 3, 34, "purple", "south", SIGIL)

    # the rift portal on the bluff
    portal(s, 25, 8, UP, rng)
    # corruption bleeding out around the portal
    for _ in range(140):
        a = rng.uniform(0, math.pi * 2)
        r = rng.uniform(3, 15)
        x, z = int(32 + math.cos(a) * r), int(9 + math.sin(a) * r * 0.6)
        if 0 <= x < W and 0 <= z < 31 and s.get(x, UP - 1, z) is not None and s.get(x, UP, z) is None:
            s.set(x, UP - 1, z, rng.choice(["crying_obsidian", "sculk", "sculk", "obsidian"]))
    for x, z in ((19, 14), (45, 14), (21, 4), (44, 4), (14, 20), (50, 20)):
        if s.get(x, UP, z) is None:
            s.set(x, UP, z, "amethyst_block")
            s.set(x, UP + 1, z, "amethyst_cluster[facing=up]")

    # ruined tower (north-west on the bluff)
    tx, tz = 8, 6
    for y in range(UP, UP + 26):
        for dx in range(-4, 5):
            for dz in range(-4, 5):
                if max(abs(dx), abs(dz)) == 4:
                    gone = y > UP + 12 + int(noise(tx + dx + 10, tz + dz) * 14) and abs(dx) != abs(dz)
                    if not gone:
                        put(s, tx + dx, y, tz + dz, brick)
                elif y > UP:
                    s.set(tx + dx, y, tz + dz, "air")
    for y in range(UP + 4, UP + 12):
        for dx in (-1, 0, 1):
            s.set(tx + dx, y, tz + 4, "air" if y < UP + 11 else "deepslate_bricks")
        s.set(tx, y, tz - 4, "purple_stained_glass_pane")
    for y in range(UP, UP + 3):
        s.set(tx, y, tz + 4, "air")
    for y in range(UP + 2, UP + 20, 3):
        s.set(tx + rng.choice((-4, 4)), y, tz + rng.choice((-2, 0, 2)), "crying_obsidian")
    for k in range(10):
        x, z = tx + rng.randint(-6, 6), tz + rng.randint(5, 9)
        if s.get(x, UP, z) is None and s.get(x, UP - 1, z) is not None:
            s.set(x, UP, z, rng.choice(["cobbled_deepslate", "deepslate_brick_slab[type=bottom]", "deepslate_bricks"]))

    # expedition lodge (plaza, west)
    lx0, lz0, lx1, lz1 = 3, 34, 19, 46
    fill(s, lx0, G - 1, lz0, lx1, G - 1, lz1, "cobbled_deepslate")
    fill(s, lx0 + 1, G - 1, lz0 + 1, lx1 - 1, G - 1, lz1 - 1, "spruce_planks")
    timber_walls(s, lx0, G, lz0, lx1, G + 4, lz1, "dark_oak_log", "spruce_planks", beam="stripped_dark_oak_log")
    timber_walls(s, lx0, G + 5, lz0, lx1, G + 7, lz1, "dark_oak_log", "stripped_spruce_log", beam="stripped_dark_oak_log")
    fill(s, lx0 + 1, G, lz0 + 1, lx1 - 1, G + 7, lz1 - 1, "air")
    fill(s, lx0 + 1, G + 4, lz0 + 1, lx1 - 1, G + 4, lz1 - 1, "spruce_planks")
    gable_roof(s, lx0, lz0, lx1, lz1, G + 8, "deepslate_tile_stairs", ridge="x", overhang=1, gable="spruce_planks",
               steep=True)
    door(s, 11, G, lz1, "dark_oak", "south")
    for x in (5, 8, 14, 17):
        window(s, x, G + 1, lz1, 1, 2, "x", glass="yellow_stained_glass_pane")
        window(s, x, G + 5, lz1, 1, 2, "x", glass="yellow_stained_glass_pane")
    for z in (37, 43):
        window(s, lx1, G + 1, z, 1, 2, "z", glass="yellow_stained_glass_pane")
    for x in (7, 15):
        banner(s, x, G + 7, lz1 + 1, "purple", "south", SIGIL)
    for y in range(G, G + 14):
        s.set(5, y, 36, "cobblestone" if y < G + 13 else "campfire[lit=true]")
    # interior: map table, bunks, armour stand corner
    s.set(10, G, 40, "cartography_table")
    s.set(12, G, 40, "lectern[facing=south]")
    for x in (6, 8):
        s.set(x, G, 44, "red_bed[facing=north,part=foot]")
        s.set(x, G, 43, "red_bed[facing=north,part=head]")
    hanging_lantern(s, 11, G + 3, 40, chain=0)
    # market awning on the lodge's east end
    for z in range(lz0 + 2, lz1 - 1):
        s.set(lx1 + 1, G + 3, z, "red_wool")
        s.set(lx1 + 2, G + 2, z, "red_wool")
    for z in (lz0 + 2, lz1 - 2):
        for y in range(G, G + 2):
            s.set(lx1 + 2, y, z, "dark_oak_fence")
    # brass ward engine in front of the lodge: wheel, boiler drum, copper pipes
    gear(s, 6, G + 4, 51, 4, plane="xy", rim="stripped_dark_oak_log", spoke="dark_oak_planks", hub="copper_block")
    for x in range(9, 19):
        for dy in range(0, 3):
            for dz in range(-1, 2):
                if abs(dy - 1) + abs(dz) <= 1 or x in (9, 18):
                    s.set(x, G + dy, 51 + dz, "waxed_cut_copper" if x % 3 else "waxed_copper_block")
        if x % 3 == 1:
            s.set(x, G + 1, 53, "waxed_copper_bulb[lit=true]")
    for y in range(G, G + 7):
        s.set(16, y, 49, "lightning_rod")
    for x in range(16, 22):
        s.set(x, G + 7, 49, "lightning_rod[facing=east]")

    # supply cache (east side of the plaza)
    for x in range(44, 56):
        for z in range(36, 44):
            s.set(x, G - 1, z, "spruce_planks" if (x + z) % 5 else "cobbled_deepslate")
    for x, z in ((44, 36), (55, 36), (44, 43), (55, 43)):
        for y in range(G, G + 4):
            s.set(x, y, z, "dark_oak_log[axis=y]")
    for x in range(43, 57):
        for z in range(35, 45):
            s.set(x, G + 4, z, "dark_oak_slab[type=bottom]")
    for x in range(45, 55):
        s.set(x, G, 37, rng.choice(["barrel[facing=up]", "chest[facing=south]", "barrel[facing=up]"]))
        if rng.random() < 0.5:
            s.set(x, G + 1, 37, "barrel[facing=up]")
    for x in (46, 49, 52):
        s.set(x, G, 41, "barrel[facing=up]")
        s.set(x + 1, G, 41, "hay_block")
    s.set(54, G, 41, "fletching_table")
    hanging_lantern(s, 50, G + 3, 40, chain=0, lamp="soul_lantern")

    # ward stone (centre of the plaza)
    wx, wz = 33, 44
    fill(s, wx - 3, G - 1, wz - 3, wx + 3, G - 1, wz + 3, "polished_deepslate")
    for dx, dz in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        s.set(wx + dx, G, wz + dz, "chiseled_deepslate")
    s.set(wx, G, wz, "lodestone")
    s.set(wx, G + 1, wz, "chiseled_polished_blackstone")
    s.set(wx, G + 2, wz, "polished_blackstone_wall")
    s.set(wx, G + 3, wz, "soul_lantern[hanging=false]")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s.set(wx + dx, G, wz + dz, "light_blue_stained_glass")

    # return gate at the south entrance and the lantern perimeter
    for x in (27, 38):
        for y in range(G, G + 8):
            s.set(x, y, 56, "polished_deepslate" if y < G + 7 else "chiseled_deepslate")
            s.set(x, y, 57, "polished_deepslate")
    for x in range(27, 39):
        s.set(x, G + 8, 56, "deepslate_tile_slab[type=bottom]")
        s.set(x, G + 8, 57, "deepslate_tile_slab[type=bottom]")
    for x in range(28, 38):
        s.set(x, G + 7, 56, "deepslate_tile_stairs[facing=south,half=top]")
    s.set(32, G + 6, 56, "soul_lantern[hanging=true]")
    s.set(33, G + 6, 56, "soul_lantern[hanging=true]")
    s.set(33, G + 8, 57, "lodestone")
    for z in range(34, D):
        for x in range(29, 37):
            put(s, x, G - 1, z, Palette(rng, [("cobbled_deepslate", 3), ("deepslate_tiles", 1), ("mossy_cobblestone", 1)]))
    for x in range(1, W, 7):
        soul_post(s, x, G, D - 2)
    for z in range(34, D - 2, 7):
        soul_post(s, 1, G, z)
        soul_post(s, W - 2, G, z)
    for a in range(0, 360, 30):
        x, z = int(32 + math.cos(math.radians(a)) * 20), int(10 + math.sin(math.radians(a)) * 12)
        if 0 <= z < 31 and s.get(x, UP, z) is None and s.get(x, UP - 1, z) is not None:
            soul_post(s, x, UP, z)

    # luminous corruption growths and dark pines around the edge
    for _ in range(26):
        x, z = rng.randint(40, W - 3), rng.randint(46, D - 4)
        if s.get(x, G, z) is None and not 27 <= x <= 38:
            s.set(x, G - 1, z, "sculk")
            s.set(x, G, z, rng.choice(["amethyst_cluster[facing=up]", "large_amethyst_bud[facing=up]",
                                       "sculk_vein[down=true]"]))
    for x, z in ((2, 28), (60, 28), (58, 50), (24, 50), (42, 52), (61, 6), (57, 2)):
        y = G
        while s.get(x, y, z) is not None and y < UP + 6:
            y += 1
        tree(s, rng, x, y, z, "spruce", h=rng.randint(9, 13))
    scatter(s, rng, 0, 31, W - 1, D - 1, G, ["fern", "short_grass", "dead_bush"], 0.05,
            need_below=("podzol", "moss_block", "coarse_dirt"))
    for x in range(W):
        for z in range(0, 31):
            if s.get(x, UP, z) is None and s.name_at(x, UP - 1, z) in ("moss_block", "podzol") and rng.random() < 0.06:
                s.set(x, UP, z, "fern")
    s.carve_unset(G)
    s.finalize()
    return s
