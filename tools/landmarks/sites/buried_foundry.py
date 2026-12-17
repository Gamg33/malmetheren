"""Concept 06 - The Buried Foundry (Ironspine repeatable dungeon), atlas footprint 64 x 80.

Underground: a ruined shaft house on the surface (south), an approach stair tunnel, a puzzle-gate
hall with gear walls and lever pillars, a circular golem arena ringed by lava with four bridges,
a great forge with a lavafall, upper galleries and a supply vault.
The template is a solid block of rock (surface at the top) with the complex carved inside.
Encounter logic (puzzle, guardian, reward crate, reset) is mod work, not part of the template.
"""
from lwbuild.kit import gear, value_noise
from lwbuild.shapes import Palette, banner, circle_points, fill, hanging_lantern, new_rng, put, walls
from lwbuild.structure import Structure

META = {"id": "buried_foundry", "concept": "06", "name": "The Buried Foundry", "region": "ironspine",
        "role": "Repeatable dungeon", "footprint": [64, 80]}
SURF = 34   # surface level
F = 8       # arena floor level
CEIL = 28
EXTRA_VIEWS = {
    "cutaway": {"scale": 9, "clip": lambda x, y, z: y >= 27 or z >= 46 or x >= 60},
    "gatehall": {"scale": 9, "clip": lambda x, y, z: y >= F + 10 or z >= 58 or x >= 46},
}


def build():
    s = Structure(META["id"], (64, 46, 80))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 2), ("tuff", 2), ("deepslate", 2), ("gravel", 1)])
    wall = Palette(rng, [("stone_bricks", 4), ("cracked_stone_bricks", 2), ("deepslate_bricks", 2),
                         ("polished_blackstone_bricks", 1), ("cracked_deepslate_bricks", 1)])
    ember = Palette(rng, [("bricks", 4), ("mud_bricks", 1), ("waxed_cut_copper", 1), ("granite", 1)])
    n = value_noise(rng, 64, 80, 9)

    # solid ground block, ores sprinkled
    for x in range(64):
        for z in range(80):
            for y in range(0, SURF):
                r = rng.random()
                if r < 0.006:
                    s.set(x, y, z, rng.choice(["iron_ore", "coal_ore", "copper_ore", "deepslate_iron_ore"]))
                else:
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

    # ---- great cavern: arena + forge + galleries
    carve(3, F - 1, 4, 60, CEIL, 46, lining=wall)
    for x in range(4, 60):
        for z in range(5, 46):
            put(s, x, F - 1, z, wall)
    # arena: circular floor ringed by lava, four bridges
    cx, cz = 32, 28
    for dx, dz in circle_points(16, filled=True):
        d = (dx * dx + dz * dz) ** 0.5
        x, z = cx + dx, cz + dz
        if not (4 <= x <= 59 and 5 <= z <= 45):
            continue
        if d <= 11.5:
            ring = int(d) % 4 == 0
            s.set(x, F - 1, z, "chiseled_stone_bricks" if d < 1.5 else ("polished_blackstone" if ring else "stone_bricks"))
        elif d <= 15.5:
            s.set(x, F - 1, z, "lava")
            s.set(x, F - 2, z, "blackstone")
    for k in range(-1, 2):
        for d in range(11, 17):
            for x, z in ((cx + k, cz + d), (cx + k, cz - d), (cx + d, cz + k), (cx - d, cz + k)):
                if 4 <= x <= 59 and 5 <= z <= 45:
                    s.set(x, F - 1, z, "polished_andesite")
    for d in range(11, 17):  # bridge rails
        for x, z in ((cx - 2, cz + d), (cx + 2, cz + d), (cx - d, cz - 2), (cx - d, cz + 2),
                     (cx + d, cz - 2), (cx + d, cz + 2)):
            if 4 <= x <= 59 and 5 <= z <= 45:
                s.set(x, F, z, "dark_oak_fence")
    # ring of pillars with braziers around the arena
    for dx, dz in circle_points(12):
        if (dx * 5 + dz * 3) % 9 == 0 and abs(dx) > 2 and abs(dz) > 2:
            x, z = cx + dx, cz + dz
            for y in range(F, F + 3):
                put(s, x, y, z, wall)
            s.set(x, F + 3, z, "campfire[lit=true]")
    # guardian pedestal (the boss itself is spawned by the encounter system)
    fill(s, cx - 1, F, cz - 1, cx + 1, F, cz + 1, "polished_blackstone_bricks")
    s.set(cx, F + 1, cz, "iron_block")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s.set(cx + dx, F + 1, cz + dz, "polished_blackstone_brick_stairs[facing=" +
              {(1, 0): "west", (-1, 0): "east", (0, 1): "north", (0, -1): "south"}[(dx, dz)] + "]")

    # great forge at the north end with a lavafall
    fx0, fx1 = 24, 40
    for y in range(F, CEIL):
        w = 8 - max(0, (y - F - 10))
        if w < 2:
            w = 2
        for x in range(32 - w, 32 + w + 1):
            for z in range(5, 10):
                put(s, x, y, z, ember)
    carve(28, F, 7, 36, F + 6, 10)
    for x in range(28, 37):
        s.set(x, F - 1, 9, "lava")
        s.set(x, F - 1, 10, "lava")
    for y in range(F, CEIL):  # lavafall from a vent above
        s.set(32, y, 9, "lava")
        if y > F + 5:
            s.set(31, y, 9, "lava")
    for x in (27, 37):
        for y in range(F, F + 8):
            s.set(x, y, 10, "polished_blackstone_bricks")
        s.set(x, F + 8, 11, "lantern")
    for x in range(26, 39):
        s.set(x, F + 7, 11, "polished_blackstone_brick_stairs[facing=north,half=top]")
    for x in (30, 34):
        s.set(x, F + 4, 11, "orange_stained_glass")
    banner(s, 25, F + 5, 10, "red", "south", [("border", "black"), ("cross", "yellow")])
    banner(s, 39, F + 5, 10, "red", "south", [("border", "black"), ("cross", "yellow")])
    for x, z in ((24, 12), (40, 12), (22, 14), (42, 14)):
        s.set(x, F, z, "anvil[facing=east]" if x < 32 else "anvil[facing=west]")

    # gear walls (east and west)
    gear(s, 4, F + 11, 20, 6, plane="yz", rim="waxed_cut_copper", spoke="stripped_spruce_log", hub="iron_block")
    gear(s, 4, F + 6, 34, 4, plane="yz", rim="waxed_cut_copper", spoke="stripped_spruce_log", hub="iron_block")
    gear(s, 59, F + 10, 16, 5, plane="yz", rim="waxed_cut_copper", spoke="stripped_spruce_log", hub="iron_block")
    gear(s, 59, F + 12, 33, 7, plane="yz", rim="waxed_cut_copper", spoke="stripped_spruce_log", hub="iron_block")

    # upper galleries on three sides
    GY = F + 9
    for x in range(4, 60):
        for z in range(5, 46):
            if x <= 7 or x >= 56 or z <= 12 and not (fx0 - 2 <= x <= fx1 + 2):
                s.set(x, GY, z, "spruce_planks")
    for z in range(13, 46):
        s.set(8, GY, z, "spruce_slab[type=top]")
        s.set(8, GY + 1, z, "spruce_fence")
        s.set(55, GY, z, "spruce_slab[type=top]")
        s.set(55, GY + 1, z, "spruce_fence")
        if z % 6 == 0:
            for y in range(F, GY):
                s.set(8, y, z, "stripped_spruce_log[axis=y]")
                s.set(55, y, z, "stripped_spruce_log[axis=y]")
    # stairs up to the galleries
    for i in range(GY - F + 1):
        s.set(9 + i, F + i, 44, "stone_brick_stairs[facing=east]")
        s.set(9 + i, F + i, 43, "stone_brick_stairs[facing=east]")
    # chandeliers
    for x, z in ((20, 20), (44, 20), (20, 38), (44, 38), (32, 28)):
        for y in range(CEIL - 6, CEIL):
            s.set(x, y, z, "chain")
        s.set(x, CEIL - 7, z, "lantern[hanging=true]")

    # ---- puzzle-gate hall (south of the arena)
    carve(18, F - 1, 46, 46, F + 10, 58, lining=wall)
    for x in range(19, 46):
        for z in range(47, 58):
            s.set(x, F - 1, z, "polished_andesite" if (x + z) % 2 else "stone_bricks")
    # portcullis between hall and arena
    for x in range(28, 37):
        for y in range(F, F + 6):
            s.set(x, y, 46, "iron_bars")
    for y in range(F, F + 7):
        s.set(27, y, 46, "polished_blackstone_bricks")
        s.set(37, y, 46, "polished_blackstone_bricks")
    # four lever pillars (the sequence puzzle)
    for i, x in enumerate((22, 27, 37, 42)):
        for y in range(F, F + 3):
            s.set(x, y, 52, "polished_blackstone_bricks")
        s.set(x, F + 1, 53, "lever[face=wall,facing=south]")
        s.set(x, F + 3, 52, ["red_candle[candles=1,lit=true]", "yellow_candle[candles=2,lit=true]",
                             "blue_candle[candles=3,lit=true]", "green_candle[candles=4,lit=true]"][i])
    gear(s, 32, F + 5, 57, 4, plane="xy", rim="waxed_cut_copper", spoke="stripped_spruce_log", hub="iron_block")
    for x in (20, 44):
        hanging_lantern(s, x, F + 10, 52, chain=2)

    # ---- approach tunnel: stair descent from the surface (south)
    for i in range(SURF - F):
        z = 77 - i
        y = SURF - 1 - i
        if z < 58:
            break
        for x in range(30, 35):
            for yy in range(y, y + 5):
                s.set(x, yy, z, "air")
            s.set(x, y - 1, z, "stone_brick_stairs[facing=south]")
        for yy in range(y - 1, y + 5):
            put(s, 29, yy, z, wall)
            put(s, 35, yy, z, wall)
        for x in range(29, 36):
            put(s, x, y + 5, z, wall)
        if i % 4 == 0:
            s.set(31, y + 4, z, "lantern[hanging=true]")
    # flat corridor from the stair foot into the gate hall
    low = SURF - 1 - (77 - 58)
    for z in range(55, 60):
        for x in range(30, 35):
            for yy in range(F, max(low, F + 5)):
                s.set(x, yy, z, "air")
    # surface shaft house (ruined)
    walls(s, 27, SURF, 70, 37, SURF + 5, 79, wall)
    for x in range(28, 37):
        for z in range(71, 79):
            for y in range(SURF, SURF + 6):
                s.set(x, y, z, "air")
    for x in range(30, 35):
        for y in range(SURF, SURF + 4):
            s.set(x, y, 70, "air")
    for x in range(27, 38):
        for z in range(70, 80):
            if rng.random() < 0.55:
                s.set(x, SURF + 6, z, "dark_oak_slab[type=bottom]")
    for x, y, z in ((27, SURF + 5, 70), (37, SURF + 4, 79), (33, SURF + 5, 79), (27, SURF + 3, 75)):
        s.set(x, y, z, "air")
    gear(s, 32, SURF + 3, 69, 2, plane="xy", rim="waxed_cut_copper", spoke="dark_oak_planks", hub="iron_block",
         teeth=False)

    # ---- supply vault (west, behind an iron door from the gallery)
    carve(0, GY, 18, 3, GY + 4, 26, lining=None)
    for z in range(18, 27):
        for y in range(GY, GY + 4):
            s.set(0, y, z, "deepslate_bricks")
        s.set(1, GY, z, "chest[facing=east]" if z % 2 else "barrel[facing=east]")
        s.set(0, GY + 4, z, "deepslate_bricks")
    for z in (19, 25):
        s.set(1, GY + 1, z, "chest[facing=east]")
    s.set(3, GY + 3, 22, "lantern[hanging=true]")
    s.set(3, GY, 22, "iron_door[facing=west,half=lower]")
    s.set(3, GY + 1, 22, "iron_door[facing=west,half=upper]")
    s.set(4, GY + 1, 23, "stone_button[face=wall,facing=east]")

    s.finalize()
    return s
