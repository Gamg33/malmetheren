"""Concept 12 - The Barrow of Oaths (Verdant March mini-dungeon), atlas footprint 42 x 48.

A grassy burial mound crowned with broken arches, two kneeling knight statues guarding an arched
entrance, stairs down into a vaulted crypt with side challenge alcoves and a weapon altar where a
sword is planted in light. Meadow of alliums and daisies around it. Entrance faces south (+z).
"""
from lwbuild.kit import arch_wall, knight_statue
from lwbuild.shapes import Palette, banner, fill, lamp_post, new_rng, put, scatter, stair_flight
from lwbuild.structure import Structure

META = {"id": "barrow_of_oaths", "concept": "12", "name": "The Barrow of Oaths", "region": "verdant_march",
        "role": "Mini-dungeon", "footprint": [42, 48]}
G = 6
EXTRA_VIEWS = {"crypt": {"scale": 12, "clip": lambda x, y, z: y >= G + 1 or z >= 34 or x >= 27}}


def build():
    s = Structure(META["id"], (42, 40, 48))
    rng = new_rng(META["id"])
    ruin = Palette(rng, [("stone_bricks", 4), ("mossy_stone_bricks", 3), ("cracked_stone_bricks", 2),
                         ("mossy_cobblestone", 1)])
    banner_pat = [("border", "yellow"), ("stripe_center", "white"), ("stripe_middle", "yellow")]

    fill(s, 0, 0, 0, 41, G - 2, 47, "dirt")
    fill(s, 0, G - 1, 0, 41, G - 1, 47, "grass_block")
    # the mound: an elliptical hill over the crypt
    cx, cz = 20, 18
    for x in range(42):
        for z in range(42):
            d = ((x - cx) / 18) ** 2 + ((z - cz) / 16) ** 2
            if d < 1:
                h = int(G + (1 - d) * 12)
                for y in range(G - 1, h):
                    s.set(x, y, z, "dirt")
                s.set(x, h - 1, z, "grass_block")
    # crypt interior (carved): stair hall, nave and altar apse
    def carve(x0, y0, z0, x1, y1, z1):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    if x in (x0, x1) or z in (z0, z1) or y in (y0, y1):
                        put(s, x, y, z, ruin)
                    else:
                        s.set(x, y, z, "air")
    F = G - 5  # crypt floor below ground
    carve(13, F - 1, 6, 27, G + 5, 30)
    for x in range(14, 27):
        for z in range(7, 30):
            s.set(x, F - 1, z, "polished_andesite" if (x + z) % 2 else "stone_bricks")
    # vault ribs
    for z in range(9, 30, 4):
        for x in range(14, 27):
            if abs(x - 20) >= 4:
                for y in range(G + 1 + (6 - abs(x - 20)), G + 5):
                    put(s, x, y, z, ruin)
        for y in range(F, G + 2):
            put(s, 14, y, z, ruin)
            put(s, 26, y, z, ruin)
    # side alcoves: the trials (defence / martial / endurance)
    for z, block in ((12, "target"), (18, "anvil[facing=north]"), (24, "grindstone[face=floor]")):
        for x in (13, 27):
            for y in range(F, F + 3):
                s.set(x, y, z, "air")
            s.set(x + (-1 if x == 13 else 1), F, z, "chiseled_stone_bricks")
            s.set(x + (-1 if x == 13 else 1), F + 1, z, block)
            s.set(x, F + 3, z, "soul_lantern[hanging=true]")
    # broken statues inside along the nave
    for z in (11, 21):
        for x in (16, 24):
            for y in range(F, F + 2):
                put(s, x, y, z, ruin)
            s.set(x, F + 2, z, "polished_andesite_slab[type=bottom]")
    # altar apse with the planted sword lit from above
    fill(s, 17, F, 7, 23, F, 9, "chiseled_stone_bricks")
    fill(s, 18, F + 1, 7, 22, F + 1, 8, "stone_brick_slab[type=bottom]")
    for y in range(F + 1, F + 6):
        s.set(20, y, 8, "iron_block" if y < F + 5 else "gold_block")
    for x in (19, 21):
        s.set(x, F + 5, 8, "gold_block")
    s.set(20, F + 6, 8, "stripped_dark_oak_log[axis=y]")
    for y in range(F + 7, G + 13):
        s.set(20, y, 8, "glass" if y >= G + 5 else "air")  # light shaft to the surface
    s.set(20, G + 4, 8, "glass")
    for x in (18, 22):
        s.set(x, F + 2, 7, "candle[candles=4,lit=true]")
    for x in (17, 23):
        banner(s, x, F + 5, 7, "blue", "south", banner_pat)
    # stairs down from the entrance
    stair_flight(s, 18, 22, 37, F, G - F + 1, "north", "stone_brick_stairs")
    for i in range(G - F + 1):
        z = 37 - i
        for x in range(18, 23):
            for y in range(F + i + 1, F + i + 6):
                s.set(x, y, z, "air")
            for y in range(F - 1, F + i):
                s.set(x, y, z, "stone_bricks")
        for y in range(F - 1, F + i + 6):
            put(s, 17, y, z, ruin)
            put(s, 23, y, z, ruin)
    for z in range(30, 37):
        for x in range(18, 23):
            put(s, x, F + (37 - z) + 6 if 37 - z < G - F + 1 else G + 5, z, ruin)

    # entrance facade: arched portal in the mound with two banners and lanterns
    arch_wall(s, 14, 26, G - 1, 33, 10, ruin, opening=True, depth=2)
    for x in range(18, 23):
        for y in range(G - 1, G + 5):
            for z in (33, 34):
                if s.name_at(x, y, z) not in (None, "air"):
                    s.set(x, y, z, "air")
    for x in (15, 25):
        banner(s, x, G + 5, 35, "blue", "south", banner_pat)
    for x in (16, 24):
        lamp_post(s, x, G, 37, post="stone_brick_wall", height=2)
    # kneeling knights on the mound shoulders
    knight_statue(s, 7, G + 4, 24, facing="south", stone="stone_bricks", moss="mossy_stone_bricks")
    knight_statue(s, 33, G + 4, 24, facing="south", stone="stone_bricks", moss="mossy_stone_bricks")
    for x in (7, 33):
        for y in range(G - 1, G + 4):
            for dx in range(-3, 4):
                for dz in range(21, 28):
                    if s.get(x + dx, y, dz) is None:
                        s.set(x + dx, y, dz, "dirt")
    # ruined arches on the crown of the mound
    for x0, z in ((14, 14), (22, 10)):
        top = max(y for y in range(s.sy) if s.name_at(x0 + 2, y, z) not in (None, "air"))
        arch_wall(s, x0, x0 + 5, top + 1, z, 7, ruin, opening=True)
        for y in range(top + 5, top + 8):
            if rng.random() < 0.4:
                s.set(x0 + rng.randint(0, 5), y, z, "air")
    # path and meadow with tumbled stones
    for z in range(37, 48):
        for x in range(18, 23):
            if rng.random() < 0.8:
                put(s, x, G - 1, z, ruin)
    for x, z in ((4, 40), (35, 42), (10, 45), (30, 36), (38, 30), (2, 30)):
        for i in range(rng.randint(1, 3)):
            put(s, x + i, G, z, ruin)
    scatter(s, rng, 0, 0, 41, 47, G, ["allium", "allium", "tall:lilac", "oxeye_daisy", "short_grass", "cornflower"],
            0.3, need_below=("grass_block",))
    for x in range(42):
        for z in range(42):
            for y in range(s.sy - 1, G, -1):
                if s.name_at(x, y, z) == "grass_block" and s.get(x, y + 1, z) is None and rng.random() < 0.25:
                    s.set(x, y + 1, z, rng.choice(["allium", "short_grass", "oxeye_daisy"]))
                    break

    s.carve_unset(G)
    s.finalize()
    return s
