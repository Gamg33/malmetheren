"""Concept 20 - The Citadel of Dawn (player settlement endgame example), atlas footprint 180 x 160.

What a mature free-build city can grow into: an outer curtain wall with artillery bastions and a
south gatehouse, a terraced upper ward with the keep, round towers and the central ward pylon
(a glass light column inside a gold ring), a workshop quarter with forges in the east, a sky pier
with a docked airship in the north-east, and an outer town with farms, pens and a market to the
south. Vanilla blocks only; the pylon and airship are decorative stand-ins for mod content.
Not carved (far too large): place it on flattened ground.
"""
import math

from lwbuild.kit import brazier, cannon, cottage, crop_field, curtain_wall, ellipsoid, square_tower, tree
from lwbuild.shapes import (Palette, banner, circle_points, double_door, fill, gable_roof, hanging_lantern,
                            lamp_post, new_rng, put, scatter, awning_stall)
from lwbuild.structure import Structure

META = {"id": "citadel_of_dawn", "concept": "20", "name": "The Citadel of Dawn", "region": "player_settlement",
        "role": "Endgame example", "footprint": [180, 160]}
G = 3
W, H, D = 180, 80, 160
WH = 12            # outer wall height
T1, T2 = G + 4, G + 8   # terrace walking levels (lower ward, upper ward)
BLUE = [("border", "yellow"), ("flower", "yellow")]


def round_tower(s, cx, cz, r, y, h, stone, roof="deepslate_tiles", windows=True):
    """Hollow round tower with a floor every 6 blocks, windows, and a conical tiled roof with a gold tip."""
    for yy in range(y, y + h):
        for dx, dz in circle_points(r):
            put(s, cx + dx, yy, cz + dz, stone)
        for dx, dz in circle_points(r - 1, filled=True):
            if (dx, dz) not in circle_points(r):
                s.set(cx + dx, yy, cz + dz, "spruce_planks" if (yy - y) % 6 == 0 else "air")
    if windows:
        for yy in range(y + 3, y + h - 1, 6):
            for dx, dz in ((r, 0), (-r, 0), (0, r), (0, -r)):
                s.set(cx + dx, yy, cz + dz, "yellow_stained_glass_pane")
                s.set(cx + dx, yy + 1, cz + dz, "yellow_stained_glass_pane")
    top = y + h
    for dx, dz in circle_points(r + 1):
        s.set(cx + dx, top, cz + dz, "polished_andesite")
    rr, yy = r + 1, top + 1
    while rr >= 0:
        for dx, dz in circle_points(rr, filled=True):
            if rr == 0 or math.hypot(dx, dz) > rr - 1.5:
                s.set(cx + dx, yy, cz + dz, roof)
        yy += 1
        rr -= 1 if yy % 2 else 0
    s.set(cx, yy, cz, "gold_block")
    s.set(cx, yy + 1, cz, "lightning_rod")
    return yy


def forge(s, rng, x0, z0, x1, z1, stone):
    """Stone workshop hall with a smoking forge chimney and work stations."""
    fill(s, x0, T1 - 1, z0, x1, T1 - 1, z1, "polished_andesite")
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if x in (x0, x1) or z in (z0, z1):
                for y in range(T1, T1 + 5):
                    put(s, x, y, z, stone)
    for x in range(x0 + 1, x1):
        for z in range(z0 + 1, z1):
            for y in range(T1, T1 + 5):
                s.set(x, y, z, "air")
    gable_roof(s, x0, z0, x1, z1, T1 + 5, "deepslate_tile_stairs", ridge="x", overhang=1, gable="stone_bricks")
    # open front (west side) with a wide door
    mz = (z0 + z1) // 2
    for z in range(mz - 1, mz + 2):
        for y in range(T1, T1 + 3):
            s.set(x0, y, z, "air")
    for z in range(z0 + 2, z1 - 1, 3):
        if abs(z - mz) > 2:
            s.set(x1, T1 + 2, z, "glass_pane")
    cx = x1 - 2
    for y in range(T1, T1 + 10):
        s.set(cx, y, z0 + 2, "bricks")
    s.set(cx, T1 + 10, z0 + 2, "campfire[lit=true]")
    s.set(cx - 1, T1, z0 + 2, "blast_furnace[facing=west,lit=true]")
    s.set(cx, T1 + 1, z0 + 3, "lava_cauldron")
    stations = ["anvil[facing=north]", "smithing_table", "grindstone[face=floor,facing=north]", "crafting_table",
                "stonecutter[facing=north]", "barrel[facing=up]", "cauldron", "loom[facing=north]"]
    for i, x in enumerate(range(x0 + 2, x1 - 3, 2)):
        s.set(x, T1, z1 - 1, stations[(i + rng.randint(0, 7)) % len(stations)])
    hanging_lantern(s, (x0 + x1) // 2, T1 + 4, mz, chain=0)


def sky_pier(s, stone):
    """Stone pier tower with a timber dock at altitude and a docked airship."""
    tx0, tz0 = 140, 12
    square_tower(s, tx0, tz0, 9, T1, 34, stone, crenel="stone_brick_wall", floors=(T1 + 11, T1 + 22),
                 window="yellow_stained_glass_pane")
    for y in range(T1, T1 + 33):
        s.set(tx0 + 4, y, tz0 + 1, "ladder[facing=south]")
    dy = T1 + 33
    # dock deck running east from the tower top, braced by struts
    for x in range(tx0 + 9, 176):
        for z in range(tz0 + 2, tz0 + 7):
            s.set(x, dy, z, "spruce_planks" if z not in (tz0 + 2, tz0 + 6) else "stripped_spruce_log[axis=x]")
        for z in (tz0 + 2, tz0 + 6):
            s.set(x, dy + 1, z, "spruce_fence")
    for x in range(tx0 + 12, 176, 6):
        for i in range(1, 9):
            s.set(x - i // 2, dy - i, tz0 + 4, "spruce_fence" if i < 8 else "spruce_log[axis=y]")
    for x in range(tx0 + 12, 176, 8):
        lamp_post(s, x, dy + 1, tz0 + 2, post="spruce_fence", height=2)
    # crane arm and cargo
    for y in range(dy + 1, dy + 7):
        s.set(tx0 + 11, y, tz0 + 6, "spruce_log[axis=y]")
    for x in range(tx0 + 11, tx0 + 17):
        s.set(x, dy + 7, tz0 + 6, "stripped_spruce_log[axis=x]")
    for y in range(dy + 3, dy + 7):
        s.set(tx0 + 16, y, tz0 + 6, "chain")
    s.set(tx0 + 16, dy + 2, tz0 + 6, "barrel[facing=up]")
    for x in (tx0 + 10, tx0 + 13):
        s.set(x, dy + 1, tz0 + 4, "barrel[facing=up]")
    # airship: balloon envelope above a gondola, moored beside the dock (north side)
    bx, by, bz = 160, dy + 13, 6
    ellipsoid(s, bx, by, bz, 14, 5, 5, "white_wool")
    for x in range(bx - 13, bx + 14, 4):
        for dz in range(-5, 6):
            for dy2 in range(-5, 6):
                if s.get(x, by + dy2, bz + dz) is not None and abs(dz) + abs(dy2) >= 5:
                    s.set(x, by + dy2, bz + dz, "yellow_wool")
    for y in range(by - 2, by + 3):
        for z in range(bz - 1, bz + 2):
            s.set(bx + 14, y, z, "blue_wool")
    for x in range(bx - 8, bx + 9):
        for z in range(bz - 2, bz + 3):
            s.set(x, dy + 1, z, "dark_oak_planks")
            if z in (bz - 2, bz + 2) or x in (bx - 8, bx + 8):
                s.set(x, dy + 2, z, "dark_oak_fence")
    for x in range(bx - 8, bx + 9):
        s.set(x, dy, bz, "dark_oak_slab[type=top]")
    for x in (bx - 7, bx, bx + 7):
        for z in (bz - 2, bz + 2):
            for y in range(dy + 3, by - 4):
                s.set(x, y, z, "chain")
    s.set(bx + 9, dy + 2, bz, "dark_oak_fence")
    s.set(bx - 9, dy + 1, bz, "dark_oak_trapdoor[facing=west,half=bottom]")
    for z in (bz - 1, bz + 1):
        s.set(bx - 3, dy + 2, z, "barrel[facing=up]")
    s.set(bx + 4, dy + 2, bz, "lectern[facing=east]")
    for x in range(bx - 1, bx + 2):
        s.set(x, dy + 2, bz + 2, "spruce_trapdoor[facing=south,half=bottom,open=true]")
    banner(s, bx, by, bz + 6, "blue", "south", BLUE)
    banner(s, bx, by, bz - 6, "blue", "north", BLUE)
    # gangway from dock to gondola
    for z in range(bz + 3, tz0 + 2):
        s.set(bx, dy, z, "spruce_slab[type=top]")
        s.set(bx - 1, dy + 1, z, "spruce_fence")
        s.set(bx + 1, dy + 1, z, "spruce_fence")


def build():
    s = Structure(META["id"], (W, H, D))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 7), ("cracked_stone_bricks", 1), ("mossy_stone_bricks", 1),
                          ("andesite", 1)])
    light = Palette(rng, [("polished_diorite", 3), ("calcite", 2), ("smooth_stone", 1)])

    fill(s, 0, 0, 0, W - 1, G - 2, D - 1, "dirt")
    fill(s, 0, G - 1, 0, W - 1, G - 1, D - 1, "grass_block")

    # ---------------------------------------------------------------- outer curtain wall + bastions
    a0, a1, b0, b1 = 16, 161, 6, 106          # wall ring (outer faces), thick 3
    curtain_wall(s, (a0, b0), (a1 + 2, b0), G, WH, stone, crenel="stone_brick_wall")
    curtain_wall(s, (a0, b1), (83, b1), G, WH, stone, crenel="stone_brick_wall")
    curtain_wall(s, (96, b1), (a1 + 2, b1), G, WH, stone, crenel="stone_brick_wall")
    curtain_wall(s, (a0, b0), (a0, b1 + 2), G, WH, stone, crenel="stone_brick_wall")
    curtain_wall(s, (a1, b0), (a1, b1 + 2), G, WH, stone, crenel="stone_brick_wall")
    for x in range(a0 + 6, a1, 12):
        if not 78 <= x <= 100:
            banner(s, x, G + WH - 3, b1 + 3, "blue", "south", BLUE)
    # artillery bastions: corners and mid-walls, each with two cannons
    for cx, cz in ((a0 + 1, b0 + 1), (a1 + 1, b0 + 1), (a0 + 1, b1 + 1), (a1 + 1, b1 + 1),
                   (a0 + 1, 56), (a1 + 1, 56)):
        if (cx, cz) == (a1 + 1, b0 + 1):
            continue   # the sky pier tower stands near this corner
        top = round_tower(s, cx, cz, 5, G, WH + 6, stone, windows=True) if cz == 56 else None
        if top is None:
            square_tower(s, cx - 5, cz - 5, 11, G, WH + 4, stone, crenel="stone_brick_wall",
                         floors=(G + WH - 1,))
            y = G + WH + 3
            cannon(s, cx, y, cz + 2, facing="south" if cz > 50 else "north")
            cannon(s, cx + (2 if cx > 90 else -2), y, cz, facing="east" if cx > 90 else "west")
            brazier(s, cx - 3, y, cz - 3, base="stone_bricks")
    # mid-wall gun platforms on the north and south walls
    for x in (46, 132):
        for z, f in ((b0, "north"), (b1, "south")):
            fill(s, x - 2, G + WH - 1, z - 2 if f == "north" else z + 3, x + 2, G + WH - 1,
                 z - 1 if f == "north" else z + 4, "stone_bricks")
            fill(s, x - 2, G, z - 2 if f == "north" else z + 3, x + 2, G + WH - 2,
                 z - 1 if f == "north" else z + 4, "stone_bricks")
            cannon(s, x, G + WH, z - 1 if f == "north" else z + 3, facing=f)

    # gatehouse (south) with portcullis, drum towers and a road
    gx0, gx1 = 82, 97
    for x in range(gx0, gx1 + 1):
        for z in range(b1 - 3, b1 + 6):
            for y in range(G, G + WH + 4):
                if x in (gx0, gx1) or z in (b1 - 3, b1 + 5) or y >= G + WH + 1:
                    put(s, x, y, z, stone)
                else:
                    s.set(x, y, z, "air")
    for x in range(gx0 + 3, gx1 - 2):
        for z in range(b1 - 3, b1 + 6):
            for y in range(G, G + 8):
                s.set(x, y, z, "air")
        for y in range(G + 4, G + 8):
            s.set(x, y, b1 + 2, "iron_bars")
        s.set(x, G + 8, b1 + 5, "chiseled_stone_bricks")
    for x in range(gx0, gx1 + 1):
        if (x - gx0) % 2 == 0:
            s.set(x, G + WH + 4, b1 + 5, "stone_brick_wall")
    for cx in (gx0 - 2, gx1 + 2):
        round_tower(s, cx, b1 + 3, 4, G, WH + 8, stone)
        banner(s, cx, G + WH, b1 + 8, "blue", "south", BLUE)
    for x in (gx0 + 2, gx1 - 2):
        lamp_post(s, x, G, b1 + 8, post="stone_brick_wall", height=3)

    # ---------------------------------------------------------------- terraced upper ward
    # lower ward terrace (T1) and upper ward terrace (T2), retaining walls of stone bricks
    for (x0, z0, x1, z1, top) in ((36, 14, 143, 84, T1), (58, 18, 121, 62, T2)):
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                edge = x in (x0, x1) or z in (z0, z1)
                for y in range(G - 1, top - 1):
                    s.set(x, y, z, "stone_bricks" if edge else "dirt")
                s.set(x, top - 1, z, "stone_bricks" if edge else "grass_block")
                if edge:
                    s.set(x, top, z, "stone_brick_wall")
    # grand stair from the gate road up both terraces
    for x in range(84, 96):
        for i in range(4):
            s.set(x, G + i, 85 + 3 - i, "stone_brick_stairs[facing=south]")
            for y in range(G - 1, G + i):
                s.set(x, y, 85 + 3 - i, "stone_bricks")
            s.set(x, T1 + i, 63 + 3 - i, "stone_brick_stairs[facing=south]")
            for y in range(T1 - 1, T1 + i):
                s.set(x, y, 63 + 3 - i, "stone_bricks")
        for z in (84, 62):
            s.set(x, (G if z == 84 else T1) + 4, z, "air")
        s.set(x, T1, 84, "air")
        s.set(x, T2, 62, "air")
        s.set(x, T1 - 1, 84, "stone_bricks")
        s.set(x, T2 - 1, 62, "stone_bricks")
    for z in range(85, 89):
        for x in (83, 96):
            s.set(x, G + (88 - z), z, "stone_brick_wall")
    # paved processional road: gate -> stairs -> keep
    for z in range(89, b1 - 3):
        for x in range(84, 96):
            s.set(x, G - 1, z, "stone_bricks" if (x + z) % 4 else "polished_andesite")
    for z in range(63, 84):
        for x in range(86, 94):
            s.set(x, T1 - 1, z, "stone_bricks" if (x + z) % 4 else "polished_andesite")
    for x, z in ((85, 100), (94, 100), (85, 92), (94, 92), (85, 76), (94, 76), (85, 68), (94, 68)):
        lamp_post(s, x, G if z > 85 else T1, z, post="stone_brick_wall", height=3)

    # ---------------------------------------------------------------- keep, towers and pylon
    kx0, kz0, kx1, kz1 = 66, 24, 113, 54
    kh = 16
    for x in range(kx0, kx1 + 1):
        for z in range(kz0, kz1 + 1):
            wall = x in (kx0, kx1) or z in (kz0, kz1)
            for y in range(T2, T2 + kh):
                if wall:
                    b = light if (y - T2) % 5 else "chiseled_stone_bricks"
                    put(s, x, y, z, b)
                else:
                    s.set(x, y, z, "air")
            s.set(x, T2 - 1, z, "polished_andesite" if wall or (x + z) % 2 else "polished_diorite")
    for x in range(kx0, kx1 + 1):
        for z in range(kz0, kz1 + 1):
            if x in (kx0, kx1) or z in (kz0, kz1):
                if (x + z) % 2 == 0:
                    s.set(x, T2 + kh, z, "stone_brick_wall")
            else:
                s.set(x, T2 + kh - 1, z, "stone_bricks")
    # tall windows on every side
    for x in range(kx0 + 4, kx1 - 2, 6):
        for z in (kz0, kz1):
            for y in range(T2 + 2, T2 + 6):
                s.set(x, y, z, "yellow_stained_glass_pane")
            for y in range(T2 + 9, T2 + 13):
                s.set(x, y, z, "yellow_stained_glass_pane")
    for z in range(kz0 + 4, kz1 - 2, 6):
        for x in (kx0, kx1):
            for y in range(T2 + 2, T2 + 6):
                s.set(x, y, z, "yellow_stained_glass_pane")
    # great door with banners
    for x in range(87, 93):
        for y in range(T2, T2 + 6):
            s.set(x, y, kz1, "air")
    double_door(s, 89, T2, kz1, "dark_oak", "south", axis="x")
    for x in (87, 88, 91, 92):
        s.set(x, T2, kz1, "chiseled_stone_bricks")
        s.set(x, T2 + 1, kz1, "chiseled_stone_bricks")
    for y in range(T2 + 2, T2 + 6):
        for x in (87, 88, 91, 92):
            s.set(x, y, kz1, "gold_block" if y == T2 + 5 else "air")
    for x in (84, 95):
        banner(s, x, T2 + 9, kz1 + 1, "blue", "south", BLUE)
    for x in (80, 99):
        banner(s, x, T2 + 9, kz1 + 1, "blue", "south", BLUE)
    # hall interior: throne dais, long table, carpet
    for z in range(kz0 + 3, kz1):
        for x in (89, 90):
            s.set(x, T2, z, "blue_carpet")
    fill(s, 86, T2, kz0 + 1, 93, T2, kz0 + 3, "polished_andesite")
    s.set(89, T2 + 1, kz0 + 2, "quartz_stairs[facing=south]")
    s.set(90, T2 + 1, kz0 + 2, "quartz_stairs[facing=south]")
    for x in (88, 91):
        s.set(x, T2 + 1, kz0 + 2, "gold_block")
        s.set(x, T2 + 2, kz0 + 2, "lantern")
    for z in range(kz0 + 8, kz0 + 22):
        for x in (78, 101):
            s.set(x, T2, z, "dark_oak_planks" if z % 2 else "dark_oak_fence")
            s.set(x, T2 + 1, z, "dark_oak_pressure_plate" if z % 2 else "air")
    for x in range(kx0 + 6, kx1 - 4, 8):
        for z in range(kz0 + 6, kz1 - 4, 8):
            hanging_lantern(s, x, T2 + 6, z, chain=1)
    # keep roof terrace, four corner round towers, and two inner towers
    for cx, cz in ((kx0, kz0), (kx1, kz0), (kx0, kz1), (kx1, kz1)):
        round_tower(s, cx, cz, 4, T2, kh + 10, light)
    for cx in (80, 99):
        round_tower(s, cx, kz0 + 6, 3, T2 + kh, 10, light)
    # central ward pylon: stepped plinth, glowing glass column, gold ring held by chains
    px, pz = 90, 38
    base = T2 + kh
    for k, r in enumerate((6, 5, 4)):
        for dx, dz in circle_points(r, filled=True):
            s.set(px + dx, base + k, pz + dz, "quartz_bricks" if k < 2 else "chiseled_quartz_block")
    for y in range(base + 3, base + 40):
        for dx, dz in circle_points(2, filled=True):
            edge = (dx, dz) in circle_points(2)
            if edge:
                b = "gold_block" if (y - base) % 8 == 0 else ("quartz_pillar[axis=y]" if (dx == 0 or dz == 0)
                                                               else "light_blue_stained_glass")
            else:
                b = "sea_lantern" if (y - base) % 4 == 0 else "light_blue_stained_glass"
            s.set(px + dx, y, pz + dz, b)
    for y in range(base + 40, base + 46):
        s.set(px, y, pz, "light_blue_stained_glass")
    s.set(px, base + 46, pz, "end_rod[facing=up]")
    for y in range(base + 3, base + 12):
        for dx, dz in ((3, 0), (-3, 0), (0, 3), (0, -3)):
            s.set(px + dx, y, pz + dz, "quartz_pillar[axis=y]")
    ring_y = base + 30
    for dx, dz in circle_points(12):
        s.set(px + dx, ring_y, pz + dz, "gold_block")
        s.set(px + dx, ring_y + 1, pz + dz, "waxed_cut_copper" if (dx + dz) % 3 else "glowstone")
    for dx, dz in ((12, 0), (-12, 0), (0, 12), (0, -12)):
        for i in range(1, 10):
            fx, fz = round(dx * (1 - i / 10)), round(dz * (1 - i / 10))
            if abs(fx) > 2 or abs(fz) > 2:
                s.set(px + fx, ring_y + 1 + i // 2, pz + fz, "chain")

    # ---------------------------------------------------------------- upper/lower ward buildings
    # chapel-hall (west, upper ward) and garden with cherry trees
    cottage(s, 60, T2 - 1, 30, 64, 46, wall_h=5, log="spruce_log", infill="calcite",
            roof="deepslate_tile_stairs", ridge="z", door_side="east", door_wood="spruce")
    cottage(s, 115, T2 - 1, 30, 119, 46, wall_h=5, log="spruce_log", infill="calcite",
            roof="deepslate_tile_stairs", ridge="z", door_side="west", door_wood="spruce")
    for x, z in ((70, 59), (110, 59), (62, 22), (118, 22)):
        tree(s, rng, x, T2, z, "cherry", h=5)
    # lower ward: barracks (west) and the workshop quarter (east)
    for i, z in enumerate((20, 34, 48, 66)):
        cottage(s, 40, T1 - 1, z, 52, z + 8, wall_h=4, log="spruce_log", infill="stone_bricks",
                roof="deepslate_tile_stairs", ridge="x", door_side="east", door_wood="spruce",
                upper_infill="white_terracotta" if i % 2 else None, chimney=(42, z + 2))
    for z in (18, 34, 50, 66):
        forge(s, rng, 126, z, 139, z + 11, stone)
    # training yard and stables between the barracks and the stair
    fill(s, 58, T1 - 1, 66, 80, T1 - 1, 80, "coarse_dirt")
    for x in range(58, 81, 4):
        s.set(x, T1, 66, "spruce_fence")
        s.set(x, T1, 80, "spruce_fence")
    for x, z in ((63, 72), (69, 72), (75, 72)):
        s.set(x, T1, z, "hay_block")
        s.set(x, T1 + 1, z, "target")
    for x, z in ((104, 70), (116, 76), (60, 64)):
        tree(s, rng, x, T1, z, "oak", h=6)
    tree(s, rng, 110, T1, 80, "cherry", h=5)
    # market row along the lower ward road
    for i, x in enumerate((100, 106, 112)):
        awning_stall(s, x, T1, 66, 5, 4, ["blue", "white"] if i % 2 else ["yellow", "white"], facing="south",
                     goods=["melon", "", "pumpkin", "hay_block"])

    # ---------------------------------------------------------------- inside the wall, south flats
    for x0 in (22, 52, 108, 134):
        cottage(s, x0, G - 1, 90, x0 + 10, 98, wall_h=4, log="dark_oak_log", infill="white_terracotta",
                roof="spruce_stairs", ridge="x", door_side="south", door_wood="dark_oak",
                upper_infill="white_terracotta", chimney=(x0 + 2, 92))
    for x, z in ((40, 100), (128, 100), (70, 90), (150, 92)):
        tree(s, rng, x, G, z, "oak", h=6)

    # ---------------------------------------------------------------- sky pier (north-east)
    sky_pier(s, stone)

    # ---------------------------------------------------------------- outer town and farms (south)
    for z in range(b1 + 6, D):
        for x in range(85, 95):
            put(s, x, G - 1, z, Palette(rng, [("dirt_path", 4), ("cobblestone", 1), ("gravel", 1)]))
    for x in range(10, 170):
        for z in range(128, 132):
            if not 85 <= x < 95:
                s.set(x, G - 1, z, "dirt_path" if rng.random() < 0.8 else "coarse_dirt")
    for i, x0 in enumerate((18, 34, 50, 66, 104, 120, 136, 152)):
        roof = ("spruce_stairs", "dark_oak_stairs", "mangrove_stairs")[i % 3]
        cottage(s, x0, G - 1, 116, x0 + 9, 124, wall_h=4, log="spruce_log",
                infill="white_terracotta" if i % 2 else "stripped_birch_log", roof=roof, ridge="x",
                door_side="south", door_wood="spruce", chimney=(x0 + 7, 118))
    crop_field(s, rng, 12, 137, 50, 152, G - 1, ["wheat", "carrots", "beetroots", "potatoes"], channel_every=5)
    crop_field(s, rng, 128, 137, 168, 152, G - 1, ["potatoes", "wheat", "carrots"], channel_every=5)
    for x0, x1 in ((11, 51), (127, 169)):
        for x in range(x0, x1 + 1):
            for z in (136, 153):
                s.set(x, G, z, "spruce_fence")
        for z in range(136, 154):
            s.set(x0, G, z, "spruce_fence")
            s.set(x1, G, z, "spruce_fence")
        s.set((x0 + x1) // 2, G, 136, "spruce_fence_gate[facing=north]")
    # animal pens with hay and troughs (animals are left to spawn/eggs in game)
    for x0 in (58, 100):
        for x in range(x0, x0 + 22):
            for z in (137, 154):
                s.set(x, G, z, "oak_fence")
        for z in range(137, 155):
            s.set(x0, G, z, "oak_fence")
            s.set(x0 + 21, G, z, "oak_fence")
        s.set(x0 + 10, G, 137, "oak_fence_gate[facing=north]")
        for x, z in ((x0 + 3, 140), (x0 + 4, 140), (x0 + 3, 141)):
            s.set(x, G, z, "hay_block")
        for x in range(x0 + 14, x0 + 18):
            s.set(x, G, 151, "composter[level=0]" if x % 2 else "water_cauldron[level=3]")
    # outer market by the gate road
    for i, (x, z) in enumerate(((70, 108), (76, 108), (100, 108), (106, 108))):
        awning_stall(s, x, G, z, 5, 4, ["blue", "white"] if i % 2 else ["light_blue", "white"],
                     facing="south", goods=["melon", "barrel[facing=up]", "pumpkin", ""])
    for x, z in ((84, 126), (95, 126), (84, 134), (95, 134), (60, 127), (120, 127), (30, 127), (150, 127)):
        lamp_post(s, x, G, z, post="spruce_fence", height=3)
    s.set(90, G - 1, 141, "water")
    for dx, dz in circle_points(3):
        s.set(90 + dx, G, 141 + dz, "stone_brick_wall")
        s.set(90 + dx, G - 1, 141 + dz, "stone_bricks")
    for dx, dz in circle_points(2, filled=True):
        s.set(90 + dx, G - 1, 141 + dz, "water")
    s.set(90, G, 141, "stone_bricks")
    s.set(90, G + 1, 141, "stone_brick_wall")
    s.set(90, G + 2, 141, "lantern")
    for x, z in ((6, 112), (172, 114), (8, 156), (174, 156), (56, 158), (124, 158), (4, 70), (174, 70),
                 (6, 30), (174, 40)):
        tree(s, rng, x, G, z, "oak" if (x + z) % 3 else "birch", h=6)
    for x, z in ((26, 110), (156, 110), (98, 156)):
        tree(s, rng, x, G, z, "cherry", h=5)
    scatter(s, rng, 0, 0, W - 1, D - 1, G, ["short_grass", "short_grass", "poppy", "cornflower", "dandelion"], 0.05,
            need_below=("grass_block",))
    scatter(s, rng, 36, 14, 143, 84, T1, ["short_grass", "cornflower", "lily_of_the_valley"], 0.04,
            need_below=("grass_block",))
    s.finalize()
    return s


