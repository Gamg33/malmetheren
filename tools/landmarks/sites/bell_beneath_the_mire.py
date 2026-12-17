"""Concept 22 - The Bell Beneath the Mire (horror dungeon), atlas footprint 68 x 72.

A drowned crypt in the Hollow. From the south bank, flooded stairs descend into the black water
and rise again to the ward ring, where a cracked bronze bell hangs from a ruined stone frame.
Four ward anchors (lodestone pedestals) sit on the ring for the stabilise-the-wards objective.
Behind it a crypt facade with mourning statues leads down into a half-flooded gallery; ruined
arcades (the dark galleries) line the east shore. The pool is carved into the template, so it
should be placed with its ground level matching the surrounding terrain.
"""
import math

from lwbuild.kit import arch_wall, knight_statue, tree, value_noise
from lwbuild.shapes import Palette, fill, gable_roof, hanging_lantern, new_rng, put, scatter
from lwbuild.structure import Structure

META = {"id": "bell_beneath_the_mire", "concept": "22", "name": "The Bell Beneath the Mire", "region": "the_hollow",
        "role": "Horror dungeon", "footprint": [68, 72]}
G = 8                # bank level (top of ground is G - 1)
WATER = G - 1        # water surface height
FLOOR = G - 6        # pool floor (top block)
W, H, D = 68, 44, 72
BX, BZ = 36, 38      # bell centre
CRYPT = (6, 4, 24, 18)


def pool_shape(noise):
    def inside(x, z):
        return math.hypot((x - BX) / 28, (z - BZ) / 26) + (noise(x, z) - 0.5) * 0.18 < 1.0
    return inside


def anchor(s, x, y, z):
    s.set(x, y, z, "chiseled_stone_bricks")
    s.set(x, y + 1, z, "lodestone")
    s.set(x, y + 2, z, "mossy_stone_brick_wall")
    s.set(x, y + 3, z, "lantern[hanging=false]")


def bell(s, cx, ytop, cz, rng):
    """Hollow bronze bell about 11 wide and 10 tall, with a jagged crack on its south face."""
    profile = [2, 3, 3, 3.5, 3.5, 4, 4, 4.5, 5, 5.5]
    bronze = ["waxed_weathered_cut_copper", "waxed_oxidized_cut_copper", "waxed_weathered_cut_copper",
              "waxed_exposed_cut_copper"]
    for i, r in enumerate(profile):
        y = ytop - i
        for dx in range(-6, 7):
            for dz in range(-6, 7):
                d = math.hypot(dx, dz)
                if d <= r + 0.3 and (d >= r - 1.1 or i == 0):
                    b = bronze[(dx * 3 + dz + i) % 4] if i < len(profile) - 1 else "waxed_weathered_copper"
                    s.set(cx + dx, y, cz + dz, b)
    # crack: jagged dark line on the south face
    dx = 0
    for i in range(1, len(profile)):
        dx += rng.choice((-1, 0, 1)) if i > 2 else 0
        r = profile[i]
        dz = int(round(math.sqrt(max(r * r - dx * dx, 0))))
        s.set(cx + dx, ytop - i, cz + dz, "polished_blackstone" if i % 3 else "air")
    # yoke and chains to the beam
    fill(s, cx - 1, ytop + 1, cz - 1, cx + 1, ytop + 1, cz + 1, "stripped_dark_oak_wood")
    for y in range(ytop + 2, ytop + 5):
        s.set(cx, y, cz, "chain")
    # clapper hanging inside
    for y in range(ytop - 7, ytop):
        s.set(cx, y, cz, "chain")
    s.set(cx, ytop - 8, cz, "iron_block")


def build():
    s = Structure(META["id"], (W, H, D))
    rng = new_rng(META["id"])
    noise = value_noise(rng, W, D, cell=10)
    stone = Palette(rng, [("mossy_stone_bricks", 4), ("stone_bricks", 3), ("cracked_stone_bricks", 2),
                          ("mossy_cobblestone", 1)])
    deep = Palette(rng, [("deepslate_bricks", 3), ("cracked_deepslate_bricks", 1), ("mossy_stone_bricks", 2)])
    inside = pool_shape(noise)

    # ground: mud and moss banks around a large black pool
    fill(s, 0, 0, 0, W - 1, G - 3, D - 1, "mud")
    for x in range(W):
        for z in range(D):
            if inside(x, z):
                for y in range(FLOOR + 1, WATER + 1):
                    s.set(x, y, z, "water")
                for y in range(0, FLOOR + 1):
                    s.set(x, y, z, "mud" if y < FLOOR else rng.choice(["mud", "mud", "clay", "gravel"]))
            else:
                s.set(x, G - 2, z, "mud")
                r = rng.random()
                s.set(x, G - 1, z, "moss_block" if r < 0.45 else ("mud" if r < 0.7 else "podzol"))

    # ward ring: round island platform with the bell frame
    for dx in range(-9, 10):
        for dz in range(-9, 10):
            d = math.hypot(dx, dz)
            if d <= 9.4:
                for y in range(0, G - 1):
                    s.set(BX + dx, y, BZ + dz, "stone_bricks" if d > 8.4 else "mud")
                put(s, BX + dx, G - 1, BZ + dz, stone if d > 3 else ("chiseled_stone_bricks" if (dx + dz) % 2 else
                                                                    "polished_andesite"))
            if 8.4 < d <= 9.4 and rng.random() < 0.55:
                s.set(BX + dx, G, BZ + dz, "mossy_stone_brick_wall")
    # the bell's drop hole is a dark well in the platform
    for dx in range(-4, 5):
        for dz in range(-4, 5):
            if math.hypot(dx, dz) <= 3.2:
                for y in range(FLOOR, G):
                    s.set(BX + dx, y, BZ + dz, "water" if y <= WATER - 1 else "air")
                s.set(BX + dx, FLOOR - 1, BZ + dz, "sculk")
    for dx, dz in ((-7, -7), (7, -7), (-7, 7), (7, 7)):
        anchor(s, BX + dx, G, BZ + dz)
    # frame: two square pillars and a stone lintel with a dark-oak beam
    for px in (BX - 10, BX + 10):
        for y in range(FLOOR - 1, G + 22):
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    put(s, px + dx, y, BZ + dz, deep if y > G + 10 else stone)
        s.set(px, G + 8, BZ + 2, "lantern[hanging=false]")
    for x in range(BX - 11, BX + 12):
        for dz in (-1, 0, 1):
            put(s, x, G + 22, BZ + dz, deep)
            put(s, x, G + 23, BZ + dz, stone if abs(x - BX) < 10 or dz == 0 else deep)
        if (x - BX) % 2 == 0 and abs(x - BX) < 11:
            s.set(x, G + 24, BZ, "mossy_stone_brick_wall")
    for x in range(BX - 9, BX + 10):
        s.set(x, G + 20, BZ, "stripped_dark_oak_log[axis=x]")
    for x in (BX - 9, BX + 9):
        s.set(x, G + 21, BZ, "stripped_dark_oak_log[axis=y]")
    bell(s, BX, G + 15, BZ, rng)
    # hanging moss on the frame
    for x in range(BX - 11, BX + 12, 2):
        for dz in (-1, 1):
            n = rng.randint(1, 5)
            for k in range(n):
                s.set(x, G + 21 - k, BZ + dz, "cave_vines_plant[berries=false]" if k < n - 1 else
                      "cave_vines[berries=false,age=0]")

    # flooded stairs from the south bank down into the pool and up onto the ring
    sx0, sx1 = BX - 3, BX + 3
    bank_z = None
    for z in range(D - 1, BZ, -1):
        if inside(BX, z):
            bank_z = z
            break
    path = []
    z = bank_z + 3
    for k in range(6):          # down from the bank
        path.append((z - k, G - 1 - k))
    zlow = z - 6
    while zlow - 6 > BZ + 9:   # submerged landing
        path.append((zlow, FLOOR + 1))
        zlow -= 1
    for k in range(6):          # back up to the ring
        path.append((zlow - k, FLOOR + 1 + k))
    for z, top in path:
        for x in range(sx0, sx1 + 1):
            for y in range(FLOOR - 1, top):
                s.set(x, y, z, "stone_bricks")
            put(s, x, top, z, "mossy_stone_brick_stairs[facing=south]" if top < G - 1 else stone)
            for y in range(top + 1, G + 3):
                s.set(x, y, z, "water" if y <= WATER else "air")
        for x in (sx0 - 1, sx1 + 1):
            if z % 3 == 0:
                for y in range(FLOOR, top + 2):
                    s.set(x, y, z, "mossy_stone_brick_wall" if y > top else "stone_bricks")
            if z % 6 == 0:
                s.set(x, top + 2, z, "lantern[hanging=false]")
    for x in range(sx0 - 2, sx1 + 3):
        for z in range(bank_z + 3, bank_z + 8):
            if s.inside(x, G - 1, z):
                put(s, x, G - 1, z, stone)

    # broken pillars standing in the water
    for _ in range(16):
        a = rng.uniform(0, math.pi * 2)
        r = rng.uniform(12, 22)
        x, z = int(BX + math.cos(a) * r), int(BZ + math.sin(a) * r)
        if not inside(x, z) or abs(x - BX) <= 5 and z > BZ:
            continue
        h = rng.randint(2, 9)
        for y in range(FLOOR, WATER + h):
            for dx in (0, 1):
                for dz in (0, 1):
                    put(s, x + dx, y, z + dz, stone)
        if rng.random() < 0.5:
            s.set(x, WATER + h, z, "lantern[hanging=false]")

    # crypt facade (north-west): steep roof, statues either side of the doorway, stair down to the gallery
    x0, z0, x1, z1 = CRYPT
    fill(s, x0 - 1, G - 1, z1 + 1, x1 + 1, G - 1, z1 + 5, "stone_bricks")
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            for y in range(1, G - 1):
                put(s, x, y, z, deep if x in (x0, x1) or z in (z0, z1) or y in (1,) else "air")
            put(s, x, G - 1, z, deep if x in (x0, x1) or z in (z0, z1) else "polished_deepslate")
            for y in range(G, G + 9):
                if x in (x0, x1) or z in (z0, z1):
                    put(s, x, y, z, stone)
                else:
                    s.set(x, y, z, "air")
    gable_roof(s, x0, z0, x1, z1, G + 9, "deepslate_tile_stairs", ridge="z", overhang=1, gable="mossy_stone_bricks")
    mx = (x0 + x1) // 2
    arch_wall(s, mx - 3, mx + 3, G, z1, 7, stone, opening=True)
    for x in (mx - 1, mx, mx + 1):
        s.set(x, G + 7, z1, "chiseled_stone_bricks")
    for x in (mx - 6, mx + 6):
        for y in range(G + 3, G + 7):
            s.set(x, y, z1, "cyan_stained_glass_pane")
    for x in (mx - 8, mx + 8):
        knight_statue(s, x, G, z1 + 3, facing="south", stone="stone_bricks", moss="mossy_stone_bricks",
                      sword="cracked_stone_bricks")
    for x in (mx - 4, mx + 4):
        s.set(x, G, z1 + 1, "stone_bricks")
        s.set(x, G + 1, z1 + 1, "lantern[hanging=false]")
    # stair down into the half-flooded gallery under the crypt
    for k in range(G - 3):
        for x in (mx - 1, mx, mx + 1):
            s.set(x, G - 1 - k, z1 - 2 - k, "deepslate_brick_stairs[facing=south]")
            for y in range(G - k, G + 2):
                if s.name_at(x, y, z1 - 2 - k) != "deepslate_brick_stairs":
                    s.set(x, y, z1 - 2 - k, "air")
    for x in range(x0 + 1, x1):
        for z in range(z0 + 1, z1 - 8):
            s.set(x, 2, z, "water")
    for x in range(x0 + 3, x1 - 2, 4):
        for y in range(2, G - 1):
            put(s, x, y, z0 + 4, deep)
            put(s, x, y, z1 - 9, deep)
    for x in range(x0 + 2, x1 - 1, 4):
        s.set(x, 3, z0 + 1, "stone_brick_slab[type=bottom]")
        s.set(x + 1, 3, z0 + 1, "stone_brick_slab[type=bottom]")
        hanging_lantern(s, x, G - 2, z0 + 6, chain=0, lamp="soul_lantern")
    s.set(mx, 2, z0 + 2, "chest[facing=south]")

    # dark galleries: ruined arcades along the east shore
    for i, z0g in enumerate(range(10, 60, 10)):
        h = 12 + rng.randint(-3, 2)
        arch_wall(s, z0g, z0g + 8, G - 1, 60, h, stone, opening=True, axis="z", depth=2)
        top = G - 1 + h
        for z in range(z0g, z0g + 9):
            if rng.random() < 0.35:
                for dx in (0, 1):
                    s.set(60 + dx, top - 1, z, "air")
    for z in range(10, 59, 3):
        for x in (57, 58):
            if not inside(x, z) and s.get(x, G, z) is None:
                s.set(x, G - 1, z, "stone_bricks")

    # mire vegetation: lily pads, seagrass, dead mangroves, fog-blue lanterns on the bank
    for x in range(W):
        for z in range(D):
            if s.name_at(x, WATER, z) == "water":
                if s.get(x, WATER + 1, z) is None and rng.random() < 0.06:
                    s.set(x, WATER + 1, z, "lily_pad")
                if s.name_at(x, FLOOR, z) in ("mud", "clay", "gravel") and rng.random() < 0.12:
                    s.set(x, FLOOR + 1, z, "seagrass")
    for x, z in ((4, 30), (6, 50), (10, 66), (62, 66), (64, 8), (40, 4), (2, 62)):
        if not inside(x, z):
            tree(s, rng, x, G, z, "mangrove", h=rng.randint(6, 9))
    for x, z in ((14, 64), (50, 68), (60, 40), (30, 2), (2, 22)):
        if not inside(x, z):
            s.set(x, G, z, "mossy_cobblestone")
            s.set(x, G + 1, z, "lantern[hanging=false]")
    scatter(s, rng, 0, 0, W - 1, D - 1, G, ["fern", "short_grass", "brown_mushroom", "moss_carpet"], 0.08,
            need_below=("moss_block", "podzol", "mud"))
    s.carve_unset(G)
    s.finalize()
    return s


EXTRA_VIEWS = {"gallery": {"scale": 9, "clip": lambda x, y, z: y >= G - 1 or z >= 16 or x >= 26}}
