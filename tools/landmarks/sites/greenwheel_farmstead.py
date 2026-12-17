"""Concept 03 - Greenwheel Farmstead (Hearthvale production site), atlas footprint 72 x 64.

Three terraces: lower fields with a pond, mill house and waterwheel; middle crop terraces and
the communal kitchen; upper terrace with farmhouse, windmill and processing barn.
A rail spur and machine bay are left for a real Create harvester (players build the working
machinery; the prop here is vanilla blocks only). Front faces south (+z).
"""
from lwbuild.kit import cottage, crop_field, waterwheel
from lwbuild.shapes import (Palette, circle_points, fill, gable_roof, hanging_lantern, lamp_post, new_rng, put,
                            scatter, spire, stair_flight, timber_walls, window)
from lwbuild.structure import Structure

META = {
    "id": "greenwheel_farmstead",
    "concept": "03",
    "name": "Greenwheel Farmstead",
    "region": "hearthvale",
    "role": "Production",
    "footprint": [72, 64],
}

G = 3          # lower terrace surface
T1 = G + 3     # middle terrace
T2 = G + 6     # upper terrace


def retaining_wall(s, pal, x0, x1, z, y0, y1):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            put(s, x, y, z, pal)


def build():
    s = Structure(META["id"], (72, 44, 64))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 4), ("cobblestone", 3), ("mossy_cobblestone", 2), ("andesite", 1),
                          ("mossy_stone_bricks", 1)])

    # ---------------- terrain: three terraces ----------------
    fill(s, 0, 0, 0, 71, G - 2, 63, "dirt")
    fill(s, 0, G - 1, 40, 71, G - 1, 63, "grass_block")
    fill(s, 0, G - 1, 0, 71, T1 - 2, 39, "dirt")
    fill(s, 0, T1 - 1, 0, 71, T1 - 1, 39, "grass_block")
    fill(s, 0, T1 - 1, 0, 71, T2 - 2, 21, "dirt")
    fill(s, 0, T2 - 1, 0, 71, T2 - 1, 21, "grass_block")
    retaining_wall(s, stone, 0, 71, 39, G - 1, T1 - 1)
    retaining_wall(s, stone, 0, 71, 21, T1 - 1, T2 - 1)
    for x in range(0, 72, 2):  # wall coping
        s.set(x, T1, 39, "cobblestone_wall")
        s.set(x, T2, 21, "cobblestone_wall")
    # central stairs between terraces (x 33..36)
    for x in range(33, 37):
        s.set(x, T1, 39, "air")
        s.set(x, T2, 21, "air")
    stair_flight(s, 33, 36, 42, G, 3, "north", "stone_brick_stairs", fill_below="stone_bricks")
    fill(s, 33, G - 1, 39, 36, T1 - 1, 39, "stone_bricks")
    stair_flight(s, 33, 36, 24, T1, 3, "north", "stone_brick_stairs", fill_below="stone_bricks")
    fill(s, 33, T1 - 1, 21, 36, T2 - 1, 21, "stone_bricks")
    # gravel/dirt paths
    for z in range(43, 64):
        for x in (34, 35):
            s.set(x, G - 1, z, "dirt_path")
    for x in range(4, 70):
        s.set(x, T1 - 1, 23, "dirt_path")
        s.set(x, T2 - 1, 19, "dirt_path")
    for z in range(22, 39):
        for x in (34, 35):
            s.set(x, T1 - 1, z, "dirt_path")

    # ---------------- lower terrace: fields, pond, mill, harvester bay ----------------
    crop_field(s, rng, 22, 45, 31, 62, G - 1, "wheat", channel_every=5, axis="z")
    crop_field(s, rng, 38, 45, 47, 50, G - 1, ["carrots", "potatoes"], channel_every=5)
    crop_field(s, rng, 52, 59, 70, 63, G - 1, ["beetroots", "carrots"], channel_every=4)
    for x in range(21, 49):  # field fences
        if x not in (34, 35):
            s.set(x, G, 44, "spruce_fence")
    # pond fed by the mill race
    for dx, dz in circle_points(7, filled=True):
        x, z = 10 + dx, 56 + dz
        if 0 <= x <= 20 and 44 <= z <= 63:
            s.set(x, G - 1, z, "water")
            s.set(x, G - 2, z, "water" if abs(dx) + abs(dz) < 7 else "clay")
            s.set(x, G, z, "air")
    for x, z in ((8, 55), (12, 58), (6, 59), (11, 53)):
        s.set(x, G, z, "lily_pad")
    scatter(s, rng, 0, 44, 20, 63, G, ["short_grass", "allium", "oxeye_daisy", "pink_petals[flower_amount=3]"],
            0.25, need_below=("grass_block",))
    # mill house (lower left) and waterwheel against the terrace wall
    cottage(s, 1, G - 1, 41, 11, 50, wall_h=5, log="spruce_log", infill="stone_bricks",
            roof="spruce_stairs", ridge="z", door_side="east", chimney=None)
    # mill race: channel on the middle terrace, dropping over the wall onto the wheel
    for z in range(24, 40):
        s.set(14, T1 - 1, z, "water")
        s.set(13, T1 - 1, z, "stone_bricks")
        s.set(15, T1 - 1, z, "stone_bricks")
        s.set(14, T1 - 2, z, "stone_bricks")
    s.set(14, T1 - 1, 39, "water")
    waterwheel(s, 13, G + 3, 45, 5, plane="yz", wood="spruce")
    for y in range(G - 1, T1):
        s.set(14, y, 40, "water")
    # harvester machine bay: rail spur and a vanilla stand-in machine
    for x in range(40, 72):
        s.set(x, G - 1, 55, "gravel")
        s.set(x, G, 55, "rail[shape=east_west]")
    hx, hz = 50, 53
    fill(s, hx, G + 1, hz, hx + 7, G + 3, hz + 4, "spruce_planks")
    fill(s, hx + 1, G + 1, hz, hx + 6, G + 3, hz + 4, "air")
    for x in range(hx, hx + 8):
        for z in (hz, hz + 4):
            s.set(x, G + 1, z, "stripped_spruce_log[axis=x]")
            s.set(x, G + 3, z, "waxed_cut_copper")
    for z in range(hz, hz + 5):
        for x in (hx, hx + 7):
            s.set(x, G + 2, z, "iron_block" if z == hz + 2 else "spruce_planks")
    fill(s, hx + 1, G + 4, hz + 1, hx + 6, G + 4, hz + 3, "waxed_cut_copper_slab[type=bottom]")
    s.set(hx + 3, G + 5, hz + 2, "waxed_copper_bulb[lit=true]")
    s.set(hx + 5, G + 5, hz + 2, "lightning_rod")
    for z in range(hz, hz + 5):  # reel at the front
        s.set(hx - 1, G + 1, z, "hay_block")
        s.set(hx - 2, G + 1, z, "spruce_fence")
        s.set(hx - 2, G + 2, z, "stripped_spruce_log[axis=z]")
    for x in (hx + 1, hx + 6):  # wheels
        for z in (hz - 1, hz + 5):
            s.set(x, G + 1, z, "grindstone[face=wall,facing=north]" if z < hz else "grindstone[face=wall,facing=south]")

    # ---------------- middle terrace: crop terraces and communal kitchen ----------------
    crop_field(s, rng, 18, 25, 31, 37, T1 - 1, ["potatoes", "carrots", "wheat"], channel_every=4)
    crop_field(s, rng, 38, 25, 47, 37, T1 - 1, ["beetroots", "wheat"], channel_every=4)
    # kitchen pavilion: open timber hall with a stone hearth
    kx0, kz0, kx1, kz1 = 51, 25, 69, 37
    fill(s, kx0, T1 - 1, kz0, kx1, T1 - 1, kz1, "spruce_planks")
    for x in range(kx0, kx1 + 1):
        for z in (kz0, kz1):
            if (x - kx0) % 6 == 0:
                for y in range(T1, T1 + 5):
                    s.set(x, y, z, "spruce_log[axis=y]")
    for z in range(kz0, kz1 + 1, 6):
        for x in (kx0, kx1):
            for y in range(T1, T1 + 5):
                s.set(x, y, z, "spruce_log[axis=y]")
    for x in range(kx0, kx1 + 1):
        s.set(x, T1 + 5, kz0, "stripped_spruce_log[axis=x]")
        s.set(x, T1 + 5, kz1, "stripped_spruce_log[axis=x]")
    for z in range(kz0, kz1 + 1):
        s.set(kx0, T1 + 5, z, "stripped_spruce_log[axis=z]")
        s.set(kx1, T1 + 5, z, "stripped_spruce_log[axis=z]")
    gable_roof(s, kx0, kz0, kx1, kz1, T1 + 6, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
    # hearth with oven and chimney on the east end
    fill(s, kx1 - 4, T1, kz0 + 3, kx1, T1 + 4, kz1 - 3, "bricks")
    fill(s, kx1 - 3, T1, kz0 + 4, kx1 - 1, T1 + 2, kz1 - 4, "air")
    s.set(kx1 - 2, T1, (kz0 + kz1) // 2, "campfire[lit=true]")
    s.set(kx1 - 3, T1, (kz0 + kz1) // 2 - 1, "smoker[facing=west,lit=true]")
    s.set(kx1 - 3, T1, (kz0 + kz1) // 2 + 1, "furnace[facing=west,lit=true]")
    for y in range(T1 + 5, T1 + 16):
        s.set(kx1 - 2, y, (kz0 + kz1) // 2, "bricks")
        s.set(kx1 - 3, y, (kz0 + kz1) // 2, "bricks")
    s.set(kx1 - 2, T1 + 16, (kz0 + kz1) // 2, "campfire[lit=true]")
    # long tables and benches
    for z in (28, 34):
        for x in range(kx0 + 2, kx1 - 6):
            s.set(x, T1, z, "spruce_slab[type=top]" if x % 4 else "spruce_fence")
            s.set(x, T1, z - 1, "spruce_stairs[facing=south]")
            s.set(x, T1, z + 1, "spruce_stairs[facing=north]")
        s.set(kx0 + 4, T1 + 1, z, "cake")
        s.set(kx0 + 7, T1 + 1, z, "candle[candles=2,lit=true]")
    for x in range(kx0 + 2, kx1 - 5, 3):  # hanging herbs and pots
        hanging_lantern(s, x, T1 + 5, 31, chain=1)
    for x, z in ((kx0 + 1, kz0 + 1), (kx0 + 1, kz1 - 1), (kx1 - 6, kz0 + 1)):
        s.set(x, T1, z, "barrel[facing=up]")
        s.set(x, T1 + 1, z, "barrel[facing=up]")
    s.set(kx1 - 6, T1, kz1 - 1, "cauldron")
    s.set(kx1 - 7, T1, kz1 - 1, "composter")

    # ---------------- upper terrace: farmhouse, windmill, processing barn, pantry ----------------
    cottage(s, 3, T2 - 1, 3, 19, 15, wall_h=4, log="spruce_log", infill="mushroom_stem",
            upper_infill="mushroom_stem", roof="spruce_stairs", ridge="x", door_side="south",
            chimney=(5, 5))
    # windmill: stone base, timber tower, cap and four sails facing south
    wx, wz = 31, 10
    for y in range(T2, T2 + 6):
        for dx, dz in circle_points(4, filled=False):
            put(s, wx + dx, y, wz + dz, stone)
    for y in range(T2 + 6, T2 + 16):
        for dx, dz in circle_points(3, filled=False):
            s.set(wx + dx, y, wz + dz, "spruce_planks" if (dx + dz + y) % 5 else "stripped_spruce_log[axis=y]")
    for dx, dz in circle_points(4, filled=True):
        if abs(dx) == 4 or abs(dz) == 4:
            s.set(wx + dx, T2 + 6, wz + dz, "spruce_slab[type=bottom]")
    for dx, dz in circle_points(3, filled=True):
        if s.get(wx + dx, T2 + 6, wz + dz) is None:
            s.set(wx + dx, T2 + 6, wz + dz, "spruce_planks")
    for y in range(T2, T2 + 16):
        for dx, dz in circle_points(3 if y >= T2 + 6 else 4, filled=True):
            if s.get(wx + dx, y, wz + dz) is None:
                s.set(wx + dx, y, wz + dz, "air")
    s.set(wx, T2, wz + 4, "spruce_door[facing=south,half=lower]")
    s.set(wx, T2 + 1, wz + 4, "spruce_door[facing=south,half=upper]")
    window(s, wx, T2 + 9, wz + 3, 1, 2, "x")
    window(s, wx - 3, T2 + 9, wz, 1, 2, "z")
    spire(s, wx, wz, 4, T2 + 16, "dark_oak_stairs", "dark_oak_planks", height_per_ring=1)
    # sails: an X of four blades centred on the hub
    hub_y, hub_z = T2 + 14, wz + 5
    s.set(wx, hub_y, wz + 4, "stripped_dark_oak_log[axis=z]")
    s.set(wx, hub_y, hub_z, "dark_oak_planks")
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        for i in range(1, 11):
            x, y = wx + sx * i, hub_y + sy * i
            if y < T2 + 1:
                break
            s.set(x, y, hub_z, "stripped_dark_oak_log[axis=y]" if i % 3 == 0 else "dark_oak_fence")
            if i > 2:
                # sail cloth on one side of each spar (gives the rotational look)
                cx_, cy_ = x + (-sy) * 1, y + (sx) * 1
                s.set(cx_, cy_, hub_z, "white_wool" if i % 2 else "birch_planks")
                cx_, cy_ = x + (-sy) * 2, y + (sx) * 2
                if cy_ >= T2 + 1:
                    s.set(cx_, cy_, hub_z, "white_wool")
    # processing barn
    bx0, bz0, bx1, bz1 = 44, 3, 64, 16
    fill(s, bx0, T2 - 1, bz0, bx1, T2 - 1, bz1, "stone_bricks")
    timber_walls(s, bx0, T2, bz0, bx1, T2 + 6, bz1, "dark_oak_log", "spruce_planks", beam="stripped_dark_oak_log",
                 every=5)
    fill(s, bx0 + 1, T2, bz0 + 1, bx1 - 1, T2 + 6, bz1 - 1, "air")
    gable_roof(s, bx0, bz0, bx1, bz1, T2 + 7, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
    fill(s, 52, T2, bz1, 56, T2 + 4, bz1, "air")  # big barn door opening
    for y in range(T2, T2 + 5):
        s.set(51, y, bz1 + 1, "spruce_trapdoor[facing=south,open=true]")
        s.set(57, y, bz1 + 1, "spruce_trapdoor[facing=south,open=true]")
    s.set(54, T2 + 5, bz1 + 1, "lantern[hanging=false]")
    for x, z in ((bx0 + 2, bz0 + 2), (bx0 + 3, bz0 + 2), (bx0 + 2, bz0 + 3), (bx1 - 2, bz0 + 2), (bx1 - 3, bz0 + 2)):
        s.set(x, T2, z, "hay_block")
        s.set(x, T2 + 1, z, "hay_block")
    s.set(bx0 + 5, T2, bz0 + 2, "stonecutter")
    s.set(bx0 + 6, T2, bz0 + 2, "barrel[facing=up]")
    s.set(bx0 + 7, T2, bz0 + 2, "composter")
    window(s, bx0 + 3, T2 + 2, bz1, 2, 2, "x")
    window(s, bx1 - 4, T2 + 2, bz1, 2, 2, "x")
    # pantry / root cellar
    cottage(s, 66, T2 - 1, 4, 71, 12, wall_h=3, log="spruce_log", infill="cobblestone", roof="spruce_stairs",
            ridge="z", door_side="west")

    # ---------------- delivery yard (lower right) ----------------
    for x in range(56, 72):
        for z in range(41, 52):
            s.set(x, G - 1, z, "coarse_dirt" if rng.random() < 0.5 else "dirt_path")
    for x, z in ((58, 42), (59, 42), (58, 43), (63, 46), (64, 46), (66, 43), (69, 48)):
        s.set(x, G, z, "hay_block" if (x + z) % 3 else "barrel[facing=up]")
    s.set(59, G + 1, 42, "hay_block")
    for x in range(56, 72):
        s.set(x, G, 52, "spruce_fence")

    # lamp posts and fences along the paths
    for x, z in ((32, 45), (37, 45), (32, 26), (37, 26), (20, 20), (48, 20), (8, 20)):
        lamp_post(s, x, s_y(x, z), z, post="spruce_fence", height=3)
    scatter(s, rng, 0, 0, 71, 20, T2, ["short_grass", "dandelion", "poppy", "short_grass"], 0.06,
            need_below=("grass_block",))
    scatter(s, rng, 0, 22, 17, 38, T1, ["short_grass", "cornflower", "short_grass"], 0.1, need_below=("grass_block",))
    # trees
    for x, z, y in ((24, 3, T2), (40, 2, T2), (68, 58, G), (2, 33, T1)):
        for yy in range(y, y + 5):
            s.set(x, yy, z, "oak_log[axis=y]")
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                for yy in (y + 3, y + 4):
                    if abs(dx) + abs(dz) < 4 and s.get(x + dx, yy, z + dz) is None:
                        s.set(x + dx, yy, z + dz, "oak_leaves[persistent=true]")
                if abs(dx) + abs(dz) < 3 and s.get(x + dx, y + 5, z + dz) is None:
                    s.set(x + dx, y + 5, z + dz, "oak_leaves[persistent=true]")

    s.carve_unset(G)
    s.finalize()
    return s


def s_y(x, z):
    if z >= 40:
        return G
    if z >= 22:
        return T1
    return T2
