"""Concept 10 - The Lantern Archive (Verdant March arcane dungeon), atlas footprint 54 x 64.

An underground library: a vaulted reading hall with tiered shelves and galleries, a glowing
casting circle, lecterns with guarded alcoves, an armillary chandelier, purple banners, a long
arched corridor of sealed stacks (behind iron bars), a gear mechanism, and an escape stair to a
small ruined entrance on the surface. Solid rock block with the archive carved inside.
"""
from lwbuild.kit import arch_wall, gear
from lwbuild.shapes import Palette, banner, circle_points, fill, hanging_lantern, new_rng, put
from lwbuild.structure import Structure

META = {"id": "lantern_archive", "concept": "10", "name": "The Lantern Archive", "region": "verdant_march",
        "role": "Arcane dungeon", "footprint": [54, 64]}
SURF = 32
F = 6
CEIL = 26
EXTRA_VIEWS = {"cutaway": {"scale": 10, "clip": lambda x, y, z: y >= CEIL - 1 or z >= 52 or x >= 48}}


def build():
    s = Structure(META["id"], (54, 40, 64))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("deepslate", 3), ("tuff", 2), ("andesite", 1)])
    wall = Palette(rng, [("stone_bricks", 5), ("polished_andesite", 2), ("cracked_stone_bricks", 1),
                         ("chiseled_stone_bricks", 1)])
    floor = Palette(rng, [("polished_andesite", 3), ("stone_bricks", 3), ("smooth_stone", 1)])
    purple = [("border", "yellow"), ("cross", "yellow"), ("circle", "purple"), ("flower", "yellow")]

    for x in range(54):
        for z in range(64):
            for y in range(SURF):
                put(s, x, y, z, rock)
            s.set(x, SURF - 1, z, "grass_block")
            s.set(x, SURF - 2, z, "dirt")

    def carve(x0, y0, z0, x1, y1, z1, lining=None):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    edge = x in (x0, x1) or z in (z0, z1) or y in (y0, y1)
                    if lining and edge:
                        put(s, x, y, z, lining)
                    else:
                        s.set(x, y, z, "air")

    # ---- reading hall
    hx0, hz0, hx1, hz1 = 4, 26, 49, 58
    carve(hx0, F - 1, hz0, hx1, CEIL, hz1, lining=wall)
    for x in range(hx0 + 1, hx1):
        for z in range(hz0 + 1, hz1):
            put(s, x, F - 1, z, floor)
    # vaulted ribs across the ceiling
    for z in range(hz0 + 4, hz1, 6):
        for x in range(hx0 + 1, hx1):
            d = abs(x - (hx0 + hx1) / 2) / ((hx1 - hx0) / 2)
            y = int(CEIL - 1 - d * d * 6)
            for yy in range(y, CEIL):
                put(s, x, yy, z, wall)
        for y in range(F, CEIL - 6):
            put(s, hx0 + 1, y, z, wall)
            put(s, hx1 - 1, y, z, wall)
    # tiered shelves: two gallery levels along both long walls
    for gy, inset in ((F + 6, 5), (F + 12, 3)):
        for z in range(hz0 + 1, hz1):
            for x in range(hx0 + 1, hx0 + 1 + inset):
                s.set(x, gy - 1, z, "dark_oak_planks")
            for x in range(hx1 - inset, hx1):
                s.set(x, gy - 1, z, "dark_oak_planks")
            s.set(hx0 + inset, gy, z, "dark_oak_fence")
            s.set(hx1 - inset, gy, z, "dark_oak_fence")
            for y in range(gy, gy + 4):
                s.set(hx0 + 1, y, z, "bookshelf" if z % 6 != 4 else "chiseled_bookshelf[facing=east]")
                s.set(hx1 - 1, y, z, "bookshelf" if z % 6 != 4 else "chiseled_bookshelf[facing=west]")
        for z in range(hz0 + 3, hz1, 6):
            for y in range(F, gy - 1):
                s.set(hx0 + inset, y, z, "stripped_dark_oak_log[axis=y]")
                s.set(hx1 - inset, y, z, "stripped_dark_oak_log[axis=y]")
    # ground-floor shelf rows with reading nooks
    for z in range(hz0 + 2, hz1 - 1):
        for x in (hx0 + 1, hx1 - 1):
            for y in range(F, F + 5):
                s.set(x, y, z, "bookshelf")
    for x0 in (hx0 + 7, hx1 - 9):
        for z in range(hz0 + 3, hz1 - 3, 5):
            for x in range(x0, x0 + 3):
                for y in range(F, F + 3):
                    s.set(x, y, z, "bookshelf")
            s.set(x0 + 1, F + 3, z, "candle[candles=4,lit=true]")
    # ladders to galleries and side stairs
    for z in (hz0 + 6, hz1 - 6):
        for y in range(F, F + 12):
            s.set(hx0 + 6, y, z, "ladder[facing=east]")
            s.set(hx1 - 6, y, z, "ladder[facing=west]")
    # casting circle (purple/amethyst rings) at the hall centre
    cx, cz = (hx0 + hx1) // 2, 44
    for dx, dz in circle_points(7, filled=True):
        d = (dx * dx + dz * dz) ** 0.5
        b = "polished_andesite"
        if d > 6.4:
            b = "chiseled_stone_bricks"
        elif int(d) in (2, 5):
            b = "amethyst_block"
        elif dx == 0 or dz == 0 or abs(dx) == abs(dz):
            b = "purpur_block"
        s.set(cx + dx, F - 1, cz + dz, b)
    for dx, dz in circle_points(5, filled=True):
        if (dx * dx + dz * dz) ** 0.5 > 4.5:
            s.set(cx + dx, F, cz + dz, "purple_carpet")
    s.set(cx, F - 1, cz, "crying_obsidian")
    s.set(cx, F, cz, "amethyst_cluster[facing=up]")
    # lecterns on pedestals around the circle
    for dx, dz, f in ((-6, -6, "south"), (6, -6, "south"), (-6, 6, "north"), (6, 6, "north")):
        s.set(cx + dx, F, cz + dz, "chiseled_stone_bricks")
        s.set(cx + dx, F + 1, cz + dz, f"lectern[facing={f}]")
        s.set(cx + dx + (1 if dx > 0 else -1), F, cz + dz, "amethyst_cluster[facing=up]")
    # armillary sphere chandelier
    ay = CEIL - 8
    for y in range(ay + 4, CEIL):
        s.set(cx, y, cz, "chain")
    for dx, dy in circle_points(3):
        s.set(cx + dx, ay + dy, cz, "waxed_cut_copper" if (dx + dy) % 2 else "gold_block")
        s.set(cx, ay + dy, cz + dx, "waxed_cut_copper" if (dx + dy) % 2 else "gold_block")
    s.set(cx, ay, cz, "shroomlight")
    # carpet runner from the corridor to the circle
    for z in range(hz0 + 1, cz - 7):
        for x in (cx - 1, cx, cx + 1):
            s.set(x, F, z, "purple_carpet" if x == cx else "yellow_carpet")
    for z in range(cz + 8, hz1):
        for x in (cx - 1, cx, cx + 1):
            s.set(x, F, z, "purple_carpet" if x == cx else "yellow_carpet")
    for x, z in ((hx0 + 3, hz0 + 10), (hx1 - 3, hz0 + 10), (hx0 + 3, hz1 - 10), (hx1 - 3, hz1 - 10)):
        banner(s, x, F + 16, z, "purple", "east" if x < cx else "west", purple)
    for x, z in ((cx - 10, 36), (cx + 10, 36), (cx - 10, 52), (cx + 10, 52)):
        hanging_lantern(s, x, CEIL - 6, z, chain=3)
    # amethyst growths in the ceiling corners
    for x, z in ((hx0 + 3, hz0 + 2), (hx1 - 3, hz0 + 2), (hx0 + 3, hz1 - 2)):
        for dx in (-1, 0, 1):
            s.set(x + dx, CEIL - 1, z, "amethyst_block")
            s.set(x + dx, CEIL - 2, z, "amethyst_cluster[facing=down]")
    # gear mechanism on the west wall
    gear(s, hx0 + 1, F + 4, cz + 8, 3, plane="yz", rim="gold_block", spoke="waxed_cut_copper", hub="iron_block")

    # ---- corridor of sealed stacks (north)
    carve(cx - 4, F - 1, 4, cx + 4, F + 9, hz0, lining=wall)
    for z in range(5, hz0 + 1):
        for x in (cx - 1, cx, cx + 1):
            s.set(x, F, z, "purple_carpet" if x == cx else "yellow_carpet")
        if z % 4 == 0:
            for y in range(F, F + 9):
                s.set(cx - 3, y, z, "stone_bricks")
                s.set(cx + 3, y, z, "stone_bricks")
            for x in range(cx - 3, cx + 4):
                s.set(x, F + 8, z, "chiseled_stone_bricks")
            s.set(cx, F + 7, z, "lantern[hanging=true]")
        else:
            for y in range(F, F + 6):
                s.set(cx - 4, y, z, "bookshelf")
                s.set(cx + 4, y, z, "bookshelf")
            for y in range(F, F + 4):
                s.set(cx - 3, y, z, "iron_bars")
                s.set(cx + 3, y, z, "iron_bars")
    arch_wall(s, cx - 4, cx + 4, F, hz0, 9, wall, opening=True)
    # sealed vault at the far end: research chests behind an iron door
    s.set(cx, F, 4, "iron_door[facing=north,half=lower]")
    s.set(cx, F + 1, 4, "iron_door[facing=north,half=upper]")
    carve(cx - 3, F - 1, 0, cx + 3, F + 4, 4, lining=None)
    for x in range(cx - 3, cx + 4):
        s.set(x, F - 1, 0, "deepslate_tiles")
        if x != cx:
            s.set(x, F, 0, "chest[facing=south]" if x % 2 else "barrel[facing=south]")
        for y in range(F - 1, F + 5):
            if x in (cx - 3, cx + 3):
                s.set(x, y, 1, "deepslate_tiles")
    for x in range(cx - 3, cx + 4):
        for z in range(0, 5):
            s.set(x, F + 4, z, "deepslate_tiles")
    for x in range(cx - 2, cx + 3):
        s.set(x, F - 1, 2, "deepslate_tiles")
        s.set(x, F - 1, 3, "deepslate_tiles")
    s.set(cx, F, 2, "enchanting_table")
    s.set(cx + 1, F + 1, 5, "stone_button[face=wall,facing=south]")
    banner(s, cx - 2, F + 3, 5, "purple", "south", purple)
    banner(s, cx + 2, F + 3, 5, "purple", "south", purple)

    # ---- escape staircase (south-east corner) up to a ruined entrance on the surface
    # spiral shaft beside the south-east corner of the hall
    shx, shz = cx + 12, hz1 + 2
    for y in range(F, SURF + 1):
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                if abs(dx) == 2 or abs(dz) == 2:
                    put(s, shx + dx, y, shz + dz, wall)
                else:
                    s.set(shx + dx, y, shz + dz, "air")
        s.set(shx, y, shz, "stripped_dark_oak_log[axis=y]")
        ring = [(-1, -1, "east"), (0, -1, "east"), (1, -1, "south"), (1, 0, "south"), (1, 1, "west"),
                (0, 1, "west"), (-1, 1, "north"), (-1, 0, "north")]
        k = (y - F) % 8
        ddx, ddz, f = ring[k]
        s.set(shx + ddx, y, shz + ddz, f"stone_brick_stairs[facing={f}]")
        ddx2, ddz2, _ = ring[(k + 7) % 8]
        s.set(shx + ddx2, y, shz + ddz2, "stone_bricks")
    for y in range(F, F + 3):
        s.set(shx - 2, y, shz, "air")
        s.set(shx - 3, y, shz, "air")
    for y in range(F, F + 3):
        for z in range(hz1, shz):
            s.set(shx - 3, y, z, "air")
    # ruined surface entrance
    for dx in range(-3, 4):
        for dz in range(-3, 4):
            if abs(dx) == 3 or abs(dz) == 3:
                h = rng.randint(1, 4)
                for y in range(SURF, SURF + h):
                    put(s, shx + dx, y, shz + dz, wall)
    for y in range(SURF, SURF + 3):
        s.set(shx, y, shz + 3, "air")
    s.set(shx + 3, SURF + 3, shz + 3, "lantern")
    for dx in range(-2, 3):
        for dz in range(-2, 3):
            if (dx, dz) != (0, 0):
                s.set(shx + dx, SURF, shz + dz, "air")
    s.finalize()
    return s
