"""Concept 19 - Emberwatch Under Siege (player settlement defence encounter), atlas footprint 120 x 120.

The defensive ring a settlement grows into: stone curtain walls with wall-walks, a gatehouse with
portcullis, manual cannon platforms (vanilla stand-ins), automatic tower sites (dispenser
stand-ins marking where the mod's defence blocks go), three marked attack lanes outside, ammo and
repair depots inside each lane's wall, and the protected ward core at the centre.
The inner town area is left open for the players' own buildings.
Not carved: place it on flattened ground.
"""
from lwbuild.kit import brazier, cannon, curtain_wall, square_tower, tree
from lwbuild.shapes import Palette, banner, circle_points, fill, gable_roof, lamp_post, new_rng, put, scatter
from lwbuild.structure import Structure

META = {"id": "emberwatch_siege", "concept": "19", "name": "Emberwatch Under Siege", "region": "player_settlement",
        "role": "Defence encounter", "footprint": [120, 120]}
G = 3
WH = 10   # wall height


def auto_tower(s, x, z, rng, stone):
    """Round defence tower site: the dispenser cap marks the automatic tower block position."""
    for y in range(G, G + 12):
        for dx, dz in circle_points(3):
            put(s, x + dx, y, z + dz, stone)
        for dx, dz in circle_points(2, filled=True):
            s.set(x + dx, y, z + dz, "air" if y > G else "stone_bricks")
    for dx, dz in circle_points(3, filled=True):
        s.set(x + dx, G + 12, z + dz, "polished_andesite")
    for dx, dz in circle_points(4):
        s.set(x + dx, G + 13, z + dz, "stone_brick_wall")
    s.set(x, G + 13, z, "lodestone")
    for f, (dx, dz) in (("north", (0, -1)), ("south", (0, 1)), ("east", (1, 0)), ("west", (-1, 0))):
        s.set(x + dx, G + 14, z + dz, f"dispenser[facing={f}]")
    s.set(x, G + 14, z, "target")
    s.set(x, G + 15, z, "lightning_rod")
    for y in range(G, G + 12):
        s.set(x, y, z - 2, "ladder[facing=south]")


def build():
    s = Structure(META["id"], (120, 36, 120))
    rng = new_rng(META["id"])
    stone = Palette(rng, [("stone_bricks", 6), ("cracked_stone_bricks", 1), ("mossy_stone_bricks", 1),
                          ("cobblestone", 2)])
    lane = Palette(rng, [("coarse_dirt", 3), ("gravel", 2), ("dirt_path", 2), ("rooted_dirt", 1)])
    blue = [("border", "yellow"), ("flower", "yellow")]

    fill(s, 0, 0, 0, 119, G - 2, 119, "dirt")
    fill(s, 0, G - 1, 0, 119, G - 1, 119, "grass_block")

    # curtain wall ring (x/z 18..101)
    a, b = 18, 99
    curtain_wall(s, (a, a), (b + 2, a), G, WH, stone, thick=3)
    curtain_wall(s, (a, b), (55, b), G, WH, stone, thick=3)
    curtain_wall(s, (64, b), (b + 2, b), G, WH, stone, thick=3)
    curtain_wall(s, (a, a), (a, b + 2), G, WH, stone, thick=3)
    curtain_wall(s, (b, a), (b, b + 2), G, WH, stone, thick=3)
    # stairs up to the wall-walk at intervals (inside)
    for x0 in (30, 80):
        for i in range(WH - 1):
            for w in (0, 1):
                s.set(x0 + i, G + i, b - 1 - w, "stone_brick_stairs[facing=east]")
                for y in range(G, G + i):
                    s.set(x0 + i, y, b - 1 - w, "stone_bricks")
    # corner towers with cannon platforms
    for tx, tz in ((a - 3, a - 3), (b - 3, a - 3), (a - 3, b - 3), (b - 3, b - 3)):
        square_tower(s, tx, tz, 9, G, WH + 5, stone, crenel="stone_brick_wall", floors=(G + WH - 1,))
        top = G + WH + 4
        cannon(s, tx + 4, top, tz + 3, facing="south" if tz > 50 else "north")
        cannon(s, tx + 3, top, tz + 4, facing="east" if tx > 50 else "west")
        banner(s, tx + 4, G + WH + 1, tz + 9 if tz > 50 else tz - 1, "blue", "south" if tz > 50 else "north", blue)
    # gatehouse (south) with portcullis and two drum towers
    gx0, gx1 = 54, 65
    for x in range(gx0, gx1 + 1):
        for z in range(b - 3, b + 6):
            for y in range(G, G + WH + 4):
                edge = x in (gx0, gx1) or z in (b - 3, b + 5) or y >= G + WH
                if edge:
                    put(s, x, y, z, stone)
                else:
                    s.set(x, y, z, "air")
    for x in range(gx0 + 3, gx1 - 2):
        for z in range(b - 3, b + 6):
            for y in range(G, G + 7):
                s.set(x, y, z, "air")
    for x in range(gx0 + 3, gx1 - 2):
        for y in range(G + 3, G + 7):
            s.set(x, y, b + 2, "iron_bars")
        s.set(x, G + 7, b + 6, "stone_brick_stairs[facing=north,half=top]")
    for cx in (gx0 - 1, gx1 + 1):
        for y in range(G, G + WH + 6):
            for dx, dz in circle_points(3):
                put(s, cx + dx, y, b + 3 + dz, stone)
        for dx, dz in circle_points(3, filled=True):
            s.set(cx + dx, G + WH + 6, b + 3 + dz, "stone_bricks")
        cannon(s, cx, G + WH + 7, b + 3, facing="south")
        banner(s, cx, G + WH + 2, b + 7, "blue", "south", blue)
    for x in range(gx0, gx1 + 1, 3):
        brazier(s, x, G + WH + 4, b + 5)

    # automatic tower sites along the walls (inside the ring)
    for x, z in ((40, a + 8), (79, a + 8), (a + 8, 45), (a + 8, 75), (b - 8, 45), (b - 8, 75), (40, b - 9),
                 (79, b - 9)):
        auto_tower(s, x, z, rng, stone)

    # attack lanes outside (south, east, west), marked with red posts
    for z in range(b + 6, 120):
        for x in range(56, 64):
            put(s, x, G - 1, z, lane)
    for x in range(b + 3, 120):
        for z in range(56, 64):
            put(s, x, G - 1, z, lane)
    for x in range(0, a):
        for z in range(56, 64):
            put(s, x, G - 1, z, lane)
    for k in range(4):
        for (x, z) in ((54, 106 + k * 4), (65, 106 + k * 4), (104 + k * 4, 54), (104 + k * 4, 65),
                       (2 + k * 4, 54), (2 + k * 4, 65)):
            if s.inside(x, G, z):
                for y in range(G, G + 3):
                    s.set(x, y, z, "red_terracotta" if y == G + 2 else "spruce_fence")
    # ruined barricades on the lanes
    for x, z in ((58, 112), (61, 108), (110, 60), (6, 59)):
        for i in range(3):
            s.set(x + i, G, z, "spruce_fence")
        s.set(x + 1, G + 1, z, "spruce_slab[type=bottom]")

    # depots: ammo and repair sheds inside the wall at each lane
    for x0, z0 in ((44, b - 14), (b - 14, 55), (a + 4, 55)):
        fill(s, x0, G - 1, z0, x0 + 9, G - 1, z0 + 6, "spruce_planks")
        for x, z in ((x0, z0), (x0 + 9, z0), (x0, z0 + 6), (x0 + 9, z0 + 6)):
            for y in range(G, G + 4):
                s.set(x, y, z, "spruce_log[axis=y]")
        gable_roof(s, x0, z0, x0 + 9, z0 + 6, G + 4, "spruce_stairs", ridge="x", overhang=1, gable="spruce_planks")
        for x in range(x0 + 1, x0 + 9):
            s.set(x, G, z0 + 1, rng.choice(["barrel[facing=up]", "chest[facing=south]", "coal_block",
                                             "iron_block", "barrel[facing=up]"]))
        s.set(x0 + 2, G, z0 + 4, "anvil[facing=east]")
        s.set(x0 + 4, G, z0 + 4, "smithing_table")
        s.set(x0 + 6, G, z0 + 4, "grindstone[face=floor]")

    # ward core at the centre: raised ring, crystal, low protective wall
    cx, cz = 60, 60
    for dx, dz in circle_points(9, filled=True):
        s.set(cx + dx, G - 1, cz + dz, "polished_andesite")
    for dx, dz in circle_points(9):
        s.set(cx + dx, G, cz + dz, "stone_brick_wall")
    for d in (-9, 9):
        s.set(cx + d, G, cz, "air")
        s.set(cx, G, cz + d, "air")
    for dx, dz in circle_points(4, filled=True):
        s.set(cx + dx, G, cz + dz, "chiseled_stone_bricks" if (dx + dz) % 2 else "stone_bricks")
    s.set(cx, G + 1, cz, "beacon")
    for y in range(G + 2, G + 8):
        s.set(cx, y, cz, "light_blue_stained_glass")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for y in (G + 1, G + 2, G + 3):
            s.set(cx + dx, y, cz + dz, "light_blue_stained_glass")
    s.set(cx, G + 8, cz, "amethyst_cluster[facing=up]")
    for dx, dz in ((-5, -5), (5, -5), (-5, 5), (5, 5)):
        brazier(s, cx + dx, G, cz + dz, base="stone_bricks", fire="soul_campfire[lit=true]")
    # roads from the gate and lanes to the core
    for z in range(cz + 10, b - 3):
        for x in range(57, 63):
            s.set(x, G - 1, z, "stone_bricks" if (x + z) % 3 else "cobblestone")
    for x in list(range(a + 3, cx - 9)) + list(range(cx + 10, b)):
        for z in range(57, 63):
            s.set(x, G - 1, z, "stone_bricks" if (x + z) % 3 else "cobblestone")
    for x, z in ((54, 75), (66, 75), (40, 54), (80, 54), (40, 66), (80, 66)):
        lamp_post(s, x, G, z, post="spruce_fence", height=3)
    # outside: trees and grass
    for x, z in ((6, 6), (110, 8), (8, 108), (112, 110), (30, 112), (90, 112), (110, 30), (4, 30)):
        tree(s, rng, x, G, z, "oak", h=6)
    scatter(s, rng, 0, 0, 119, 119, G, ["short_grass", "short_grass", "dandelion"], 0.04, need_below=("grass_block",))
    s.finalize()
    return s
