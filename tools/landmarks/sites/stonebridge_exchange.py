"""Concept 11 - Stonebridge Exchange (Verdant March trade hub), atlas footprint 74 x 56.

A river crossing: an arched stone bridge carries the road north over the river into a market
town with an inn, merchant stalls, a stone watchtower, and a riverside freight depot with a
crane and waterwheel. The river runs east-west through the middle. Road enters from the south.
"""
from lwbuild.kit import cottage, crane, stone_bridge, tree, waterwheel
from lwbuild.shapes import (Palette, awning_stall, banner, fill, gable_roof, lamp_post, new_rng, put, scatter,
                            spire, timber_walls, window)
from lwbuild.structure import Structure

META = {"id": "stonebridge_exchange", "concept": "11", "name": "Stonebridge Exchange", "region": "verdant_march",
        "role": "Trade hub", "footprint": [74, 56]}
G = 6          # bank level
W = 3          # water surface
RZ0, RZ1 = 31, 42   # river banks (z)


def build():
    s = Structure(META["id"], (74, 50, 56))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 5), ("cobblestone", 2), ("mossy_stone_bricks", 2), ("andesite", 1)])
    paving = Palette(rng, [("stone_bricks", 3), ("cobblestone", 3), ("polished_andesite", 2), ("gravel", 1)])

    fill(s, 0, 0, 0, 73, G - 2, 55, "dirt")
    fill(s, 0, G - 1, 0, 73, G - 1, 55, "grass_block")
    # river channel
    for x in range(74):
        for z in range(RZ0, RZ1 + 1):
            for y in range(0, G):
                s.set(x, y, z, "water" if 1 <= y <= W else ("gravel" if y == 0 else "air"))
        for z in (RZ0 - 1, RZ1 + 1):  # stone embankments
            for y in range(1, G):
                put(s, x, y, z, stone)
    for x, z in ((8, 36), (14, 39), (52, 33), (60, 40), (66, 35)):
        s.set(x, W + 1, z, "lily_pad")

    # bridge (two arches) carrying the road north-south at x 30..35
    stone_bridge(s, RZ0 - 3, RZ1 + 3, 30, G - 1, 6, "z", stone, W, arches=2)
    for z in range(RZ0 - 3, RZ1 + 4):
        for x in range(30, 36):
            put(s, x, G - 1, z, paving)
    for z in (RZ0 - 2, RZ1 + 2):
        for x in (29, 36):
            s.set(x, G + 1, z, "stone_brick_wall")
            s.set(x, G + 2, z, "lantern")
    for z in (RZ0 + 2, RZ1 - 2):
        banner(s, 29, G, z, "red", "west", [("border", "yellow"), ("flower", "yellow")])
        banner(s, 36, G, z, "red", "east", [("border", "yellow"), ("flower", "yellow")])
    # vines on the bridge
    for z in range(RZ0, RZ1 + 1):
        if rng.random() < 0.4:
            for y in range(W + 2, G - 1):
                if s.get(28, y, z) is None:
                    s.set(28, y, z, "vine[east=true]")

    # road south and town square north
    for z in range(RZ1 + 2, 56):
        for x in range(29, 37):
            put(s, x, G - 1, z, paving)
    for x in range(6, 70):
        for z in range(14, RZ0 - 1):
            put(s, x, G - 1, z, paving)

    # ---- inn (north-west): big timber building
    ix0, iz0, ix1, iz1 = 4, 2, 24, 14
    fill(s, ix0, G - 1, iz0, ix1, G - 1, iz1, "stone_bricks")
    timber_walls(s, ix0, G, iz0, ix1, G + 4, iz1, "dark_oak_log", stone, beam="stripped_dark_oak_log")
    timber_walls(s, ix0, G + 5, iz0, ix1, G + 9, iz1 + 1, "dark_oak_log", "mushroom_stem",
                 beam="stripped_dark_oak_log")
    fill(s, ix0 + 1, G, iz0 + 1, ix1 - 1, G + 9, iz1 - 1, "air")
    fill(s, ix0 + 1, G + 4, iz0 + 1, ix1 - 1, G + 4, iz1, "spruce_planks")
    for x in range(ix0, ix1 + 1):
        s.set(x, G + 4, iz1 + 1, "dark_oak_stairs[facing=north,half=top]")
    gable_roof(s, ix0, iz0, ix1, iz1 + 1, G + 10, "deepslate_tile_stairs", ridge="x", overhang=1,
               gable="mushroom_stem")
    gable_roof(s, 10, 8, 18, iz1 + 1, G + 10, "deepslate_tile_stairs", ridge="z", overhang=1,
               gable="mushroom_stem", steep=True)
    for x in (ix0 + 2, ix0 + 6, ix1 - 6, ix1 - 3):
        window(s, x, G + 1, iz1, 2, 2, "x")
        window(s, x, G + 6, iz1 + 1, 2, 2, "x")
        for xx in (x, x + 1):
            s.set(xx, G + 5, iz1 + 2, "spruce_trapdoor[facing=south,half=top]")
    for x in (13, 14):
        s.set(x, G, iz1, "spruce_door[facing=south,half=lower,hinge=" + ("left" if x == 13 else "right") + "]")
        s.set(x, G + 1, iz1, "spruce_door[facing=south,half=upper,hinge=" + ("left" if x == 13 else "right") + "]")
    s.set(15, G + 3, iz1 + 1, "oak_wall_sign[facing=south]",
          {"id": "minecraft:sign", "is_waxed": 1,
           "front_text": {"messages": ['""', '"The Mossy"', '"Lantern Inn"', '""'], "color": "black",
                          "has_glowing_text": 0},
           "back_text": {"messages": ['""', '""', '""', '""'], "color": "black", "has_glowing_text": 0}})
    for y in range(G, G + 16):
        s.set(ix0 + 2, y, iz0 + 2, "cobblestone")
        s.set(ix0 + 3, y, iz0 + 2, "cobblestone")
    s.set(ix0 + 2, G + 16, iz0 + 2, "campfire[lit=true]")
    # inn interior: bar and tables
    for x in range(ix0 + 2, ix0 + 10):
        s.set(x, G, iz0 + 4, "spruce_planks" if x % 3 else "barrel[facing=up]")
    for x, z in ((ix1 - 4, iz0 + 4), (ix1 - 4, iz0 + 9), (ix1 - 9, iz0 + 9)):
        s.set(x, G, z, "spruce_fence")
        s.set(x, G + 1, z, "spruce_pressure_plate")
        for dx, f in ((-1, "east"), (1, "west")):
            s.set(x + dx, G, z, f"spruce_stairs[facing={f}]")
    # ---- second house
    cottage(s, 28, G - 1, 3, 40, 12, wall_h=4, log="spruce_log", infill="mushroom_stem", roof="spruce_stairs",
            upper_infill="mushroom_stem", door_side="south", chimney=(30, 5))

    # ---- watchtower (north-east)
    tx, tz = 58, 4
    for y in range(G, G + 20):
        for x in range(tx, tx + 7):
            for z in range(tz, tz + 7):
                if x in (tx, tx + 6) or z in (tz, tz + 6):
                    put(s, x, y, z, stone)
                elif y in (G + 6, G + 12, G + 19):
                    s.set(x, y, z, "spruce_planks")
                else:
                    s.set(x, y, z, "air")
    for y in range(G, G + 19):
        s.set(tx + 1, y, tz + 1, "ladder[facing=south]")
    for y in (G + 6, G + 12, G + 19):
        s.set(tx + 1, y, tz + 1, "ladder[facing=south]")
    for y in (G + 3, G + 9, G + 15):
        s.set(tx + 3, y, tz + 6, "glass_pane")
        s.set(tx + 3, y + 1, tz + 6, "glass_pane")
    s.set(tx + 3, G, tz + 6, "spruce_door[facing=south,half=lower]")
    s.set(tx + 3, G + 1, tz + 6, "spruce_door[facing=south,half=upper]")
    # timber lookout and roof
    for x in range(tx - 1, tx + 8):
        for z in range(tz - 1, tz + 8):
            if x in (tx - 1, tx + 7) or z in (tz - 1, tz + 7):
                s.set(x, G + 20, z, "stripped_spruce_log[axis=x]" if z in (tz - 1, tz + 7) else "stripped_spruce_log[axis=z]")
                s.set(x, G + 21, z, "spruce_fence")
            else:
                s.set(x, G + 20, z, "spruce_planks")
    for x, z in ((tx - 1, tz - 1), (tx + 7, tz - 1), (tx - 1, tz + 7), (tx + 7, tz + 7)):
        for y in range(G + 21, G + 25):
            s.set(x, y, z, "spruce_log[axis=y]")
    spire(s, tx + 3, tz + 3, 5, G + 25, "deepslate_tile_stairs", "deepslate_tiles", height_per_ring=2,
          tip=["spruce_fence", "spruce_fence", "red_banner[rotation=4]"])
    banner(s, tx + 3, G + 17, tz + 7, "red", "south", [("border", "yellow"), ("flower", "yellow")])

    # ---- market stalls on the square
    awning_stall(s, 40, G, 18, 6, 4, ["red", "white"], goods=["", "melon", "pumpkin", ""])
    awning_stall(s, 48, G, 18, 6, 4, ["green", "yellow"], goods=["", "hay_block", "barrel[facing=up]", ""])
    awning_stall(s, 40, G, 24, 6, 4, ["blue", "white"], goods=["", "decorated_pot", "flower_pot", ""])
    awning_stall(s, 18, G, 20, 6, 4, ["red", "yellow"], goods=["", "cake", "beehive[facing=south]", ""])
    # wagon stand-in near the bridge head
    for x in range(22, 27):
        s.set(x, G + 1, 27, "spruce_slab[type=top]")
        s.set(x, G + 2, 27, "barrel[facing=up]" if x % 2 else "hay_block")
    for x in (22, 26):
        s.set(x, G, 26, "grindstone[face=wall,facing=north]")
        s.set(x, G, 28, "grindstone[face=wall,facing=south]")

    # ---- freight depot on the north bank (east) with crane and waterwheel
    dx0, dz0, dx1, dz1 = 52, 18, 68, 28
    fill(s, dx0, G - 1, dz0, dx1, G - 1, dz1, "spruce_planks")
    for x, z in ((dx0, dz0), (dx1, dz0), (dx0, dz1), (dx1, dz1), (60, dz0), (60, dz1)):
        for y in range(G, G + 5):
            s.set(x, y, z, "spruce_log[axis=y]")
    gable_roof(s, dx0, dz0, dx1, dz1, G + 5, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
    for x in range(dx0 + 1, dx1):
        for z in (dz0 + 1, dz0 + 2):
            if rng.random() < 0.7:
                s.set(x, G, z, rng.choice(["barrel[facing=up]", "chest[facing=south]", "hay_block"]))
    # dock over the water
    for x in range(54, 70):
        for z in range(RZ0 - 1, RZ0 + 3):
            s.set(x, G - 1, z, "spruce_planks")
        if x % 4 == 2:
            for y in range(0, G - 1):
                s.set(x, y, RZ0 + 3, "spruce_log[axis=y]")
    crane(s, 66, G, 24, height=11, jib=7, facing="south", load="barrel[facing=up]")
    waterwheel(s, 71, W + 2, RZ0 + 5, 4, plane="yz", wood="spruce")

    # south bank: lamps, trees, flowers
    for x, z in ((27, 46), (38, 46), (27, 52), (38, 52)):
        lamp_post(s, x, G, z, post="dark_oak_fence", height=3)
    for x, z in ((4, 48), (14, 52), (50, 50), (62, 46), (70, 53), (2, 26)):
        tree(s, rng, x, G, z, "spruce")
    scatter(s, rng, 0, RZ1 + 2, 73, 55, G, ["short_grass", "fern", "allium", "short_grass", "oxeye_daisy"], 0.2,
            need_below=("grass_block",))

    s.carve_unset(G)
    s.finalize()
    return s
