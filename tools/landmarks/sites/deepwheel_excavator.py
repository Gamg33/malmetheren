"""Concept 07 - Deepwheel Excavator (Ironspine industrial site), atlas footprint 48 x 48.

An open quarry with ore-studded walls, a drill pad holding a giant horizontal drill rig on a
timber frame, a headframe tower with gears, an inclined belt line up to storage bins, and a
maintenance walkway. Vanilla stand-ins only: players are meant to build the working Create
system on the drill pad. Quarry opens toward the south-west.
"""
from lwbuild.kit import gear, ore_cart, rock_mass, trestle, tree, value_noise
from lwbuild.shapes import Palette, banner, fill, gable_roof, lamp_post, new_rng, put, stair_flight, circle_points
from lwbuild.structure import Structure

META = {"id": "deepwheel_excavator", "concept": "07", "name": "Deepwheel Excavator", "region": "ironspine",
        "role": "Industrial site", "footprint": [48, 48]}
FLOOR = 4      # quarry floor
RIM = 22       # surrounding ground


def build():
    s = Structure(META["id"], (48, 48, 48))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 3), ("cobblestone", 2), ("tuff", 1)])
    n = value_noise(rng, 48, 48, 7)
    ores = ["iron_ore", "copper_ore", "gold_ore", "redstone_ore", "lapis_ore", "diamond_ore", "emerald_ore",
            "coal_ore"]

    fill(s, 0, 0, 0, 47, FLOOR - 1, 47, "stone")

    # stepped quarry walls rising to the north and east; open to the south-west
    def height(x, z):
        rim = RIM + n(x, z) * 6
        if x <= 38 and z >= 10:
            return FLOOR  # quarry floor / work yard
        if x <= 38 or z < 10:
            return rim - (2 if (x + z) % 7 == 0 else 0)
        return rim
    rock_mass(s, rng, 0, 0, 47, 47, height, base=FLOOR, pal=rock, ores=ores, ore_chance=0.035)
    for x in range(48):
        for z in range(48):
            h = int(height(x, z))
            if h > FLOOR + 2:
                s.set(x, h - 1, z, "grass_block" if rng.random() < 0.7 else "coarse_dirt")
            else:
                s.set(x, FLOOR - 1, z, "gravel" if rng.random() < 0.3 else ("cobblestone" if rng.random() < 0.3 else "stone"))
    # big exposed ore seams on the north face
    for (cx, cy, cz, ore) in ((8, FLOOR + 9, 10, "raw_copper_block"), (16, FLOOR + 12, 10, "gold_ore"),
                              (24, FLOOR + 10, 10, "redstone_ore"), (34, FLOOR + 8, 10, "diamond_ore"),
                              (39, FLOOR + 6, 30, "lapis_ore")):
        for dx in range(-2, 3):
            for dy in range(-1, 2):
                if rng.random() < 0.75:
                    x, z = (cx + dx, 9) if cz == 10 else (39, cz + dx)
                    if s.name_at(x, cy + dy, z) not in (None, "air"):
                        s.set(x, cy + dy, z, ore)

    # drill pad and the drill rig (horizontal drill pointing north-west into the face)
    fill(s, 6, FLOOR - 1, 14, 28, FLOOR - 1, 30, "polished_andesite")
    # timber cradle
    for x in range(10, 27, 4):
        for z in (17, 25):
            for y in range(FLOOR, FLOOR + 3):
                s.set(x, y, z, "stripped_spruce_log[axis=y]")
    # drum: cylinder along x, radius 4, centre (y=FLOOR+6, z=21)
    cy, cz = FLOOR + 6, 21
    for x in range(10, 27):
        for dy, dz in circle_points(4, filled=True):
            r2 = dy * dy + dz * dz
            if r2 > 12:
                b = "waxed_cut_copper" if x in (13, 14, 20, 21) else ("gold_block" if x == 17 else "iron_block" if x % 4 == 0 else "spruce_planks")
                s.set(x, cy + dy, cz + dz, b)
            elif r2 <= 1:
                s.set(x, cy + dy, cz + dz, "stripped_dark_oak_log[axis=x]")
    # cone drill bit narrowing toward the face (west)
    for i, x in enumerate(range(9, 2, -1)):
        r = max(0, 4 - i // 2 - (1 if i > 4 else 0))
        for dy, dz in circle_points(r, filled=True):
            s.set(x, cy + dy, cz + dz, "polished_andesite" if (dy + dz + x) % 2 else "cobblestone")
    s.set(2, cy, cz, "iron_block")
    # engine house at the back of the drill
    fill(s, 27, FLOOR, 16, 32, FLOOR + 9, 26, "spruce_planks")
    fill(s, 28, FLOOR + 1, 17, 31, FLOOR + 8, 25, "air")
    gable_roof(s, 27, 16, 32, 26, FLOOR + 10, "waxed_cut_copper_stairs", ridge="x", overhang=1,
               gable="spruce_planks")
    gear(s, 27, FLOOR + 6, 21, 4, plane="yz", rim="stripped_spruce_log", spoke="spruce_planks", hub="iron_block")
    s.set(30, FLOOR + 1, 21, "blast_furnace[facing=west,lit=true]")
    for y in range(FLOOR + 10, FLOOR + 17):
        s.set(31, y, 24, "bricks")
    s.set(31, FLOOR + 17, 24, "campfire[lit=true]")

    # headframe tower on the rim (north-east) with gears
    hx, hz = 34, 4
    for y in range(FLOOR, RIM + 14):
        for ox, oz in ((0, 0), (5, 0), (0, 5), (5, 5)):
            s.set(hx + ox, y, hz + oz, "spruce_log[axis=y]")
        if y % 5 == 0:
            for k in range(6):
                for p in ((hx + k, hz), (hx + k, hz + 5), (hx, hz + k), (hx + 5, hz + k)):
                    s.set(p[0], y, p[1], "stripped_spruce_log[axis=x]" if p[1] in (hz, hz + 5) else "stripped_spruce_log[axis=z]")
    fill(s, hx, RIM + 14, hz, hx + 5, RIM + 14, hz + 5, "spruce_planks")
    gear(s, hx + 3, RIM + 10, hz + 6, 4, plane="xy")
    gear(s, hx + 2, RIM + 18, hz + 2, 3, plane="xy")
    for x in range(hx, hx + 6):
        s.set(x, RIM + 15, hz, "spruce_fence")
    banner(s, hx + 2, RIM + 6, hz + 6, "red", "south", [("border", "yellow"), ("cross", "yellow")])
    # shaft down to the floor with a ladder
    for y in range(FLOOR, RIM + 14):
        for x in range(hx + 1, hx + 5):
            for z in range(hz + 1, hz + 5):
                s.set(x, y, z, "air")
        s.set(hx + 1, y, hz + 4, "ladder[facing=north]")

    # inclined belt line from the drill pad up to the storage bins on the east rim
    for i in range(RIM - FLOOR + 1):
        x = 30 + i // 2
        y = FLOOR + 2 + i
        if x > 46 or y >= s.sy:
            break
        for z in (32, 33, 34):
            for yy in range(y + 1, y + 4):
                s.set(x, yy, z, "air")
        for z in (32, 33):
            s.set(x, y, z, "black_wool" if (i % 3) else "gray_wool")
            s.set(x, y - 1, z, "stripped_spruce_log[axis=x]")
        if i % 3 == 0:
            s.set(x, y + 1, 32, "cobblestone")
        s.set(x, y + 1, 34, "spruce_fence")
        if i % 6 == 0:
            for yy in range(FLOOR, y - 1):
                s.set(x, yy, 33, "spruce_log[axis=y]")
    # storage bins and maintenance walkway along the east rim
    for z in range(28, 46, 4):
        fill(s, 41, RIM, z, 44, RIM + 3, z + 2, "spruce_planks")
        fill(s, 42, RIM + 1, z, 43, RIM + 3, z + 2, "air")
        fill(s, 42, RIM + 1, z, 43, RIM + 2, z + 2, "gravel" if z % 8 else "raw_iron_block")
    trestle(s, 6, 40, 12, FLOOR + 10, axis="x", ground=FLOOR, every=6, rail=False)

    # yard: ore carts, crates, lamps, stairs up the rim
    for x in (8, 10, 12, 14):
        ore_cart(s, x, FLOOR, 40, rng.choice(["raw_iron_block", "raw_copper_block", "raw_gold_block", "coal_block"]))
    for x in range(4, 30):
        s.set(x, FLOOR, 41, "rail[shape=east_west]")
    for x, z in ((20, 36), (22, 36), (24, 38), (5, 34)):
        s.set(x, FLOOR, z, "barrel[facing=up]" if (x + z) % 4 else "chest[facing=south]")
    for x, z in ((4, 22), (4, 32), (18, 44), (28, 44), (34, 30)):
        lamp_post(s, x, FLOOR, z, post="spruce_fence", height=3)
    stair_flight(s, 36, 37, 46, FLOOR, RIM - FLOOR, "north", "cobblestone_stairs", fill_below=None)
    for i in range(RIM - FLOOR):
        for x in (36, 37):
            for y in range(FLOOR + i + 1, FLOOR + i + 4):
                if 46 - i >= 0:
                    s.set(x, y, 46 - i, "air")
    for x, z in ((2, 2), (12, 2), (44, 44), (46, 24)):
        h = int(height(x, z))
        if h > FLOOR + 2:
            tree(s, rng, x, h, z, "spruce", h=6)

    s.carve_unset(FLOOR)
    s.finalize()
    return s
