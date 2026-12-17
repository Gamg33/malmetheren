"""Concept 23 - The Lanternless Crossing (Hollow exploration), atlas footprint 90 x 68.

A chasm of dark stone spires joined by bridges. The expedition enters from the cliff refuge on
the west wall (timber lodge with a gear lift), crosses stone and rope bridges between spires,
passes a second refuge on the south-east spire and reaches the recall point on the central
spire. Light is deliberately scarce: a few lanterns on the bridges, luminous mushrooms and
crystal growths on the spires and the chasm floor. Safe alcoves are cut into three spires.
Not carved: it is meant to sit in a large cave or ravine with open space around the spires.
"""
import math

from lwbuild.kit import gear, value_noise
from lwbuild.shapes import Palette, banner, door, fill, gable_roof, hanging_lantern, new_rng, put, timber_walls, window
from lwbuild.structure import Structure

META = {"id": "lanternless_crossing", "concept": "23", "name": "The Lanternless Crossing", "region": "the_hollow",
        "role": "Exploration", "footprint": [90, 68]}
W, H, D = 90, 58, 68
FLOOR = 3
CLIFF_TOP = 36
# spires: (cx, cz, top, radius)
SPIRES = {"p1": (30, 20, 34, 6), "p2": (50, 38, 31, 7), "p3": (74, 16, 38, 6), "p4": (75, 53, 32, 7),
          "p5": (30, 54, 27, 5)}
SIGIL = [("cross", "white"), ("circle", "white"), ("border", "black")]


def spire(s, rng, noise, cx, cz, top, r, rock):
    """Rock column that flares out towards its flat top, rough sides, tapering roots at the floor."""
    for y in range(0, top):
        t = y / top
        rr = r * (0.45 + 0.55 * t ** 1.8) + (noise((cx + y * 3) % W, cz % D) - 0.5) * 1.6
        if y > top - 3:
            rr = r + 0.5 - (top - 1 - y) * 0.2
        for dx in range(-r - 2, r + 3):
            for dz in range(-r - 2, r + 3):
                if math.hypot(dx, dz) <= rr and s.inside(cx + dx, y, cz + dz):
                    put(s, cx + dx, y, cz + dz, rock)
    for dx in range(-r - 1, r + 2):
        for dz in range(-r - 1, r + 2):
            if s.name_at(cx + dx, top - 1, cz + dz) is not None and math.hypot(dx, dz) <= r - 1:
                s.set(cx + dx, top - 1, cz + dz, "cobbled_deepslate" if rng.random() < 0.3 else "deepslate_tiles")


def bridge(s, a, b, kind, rng):
    """Bridge between points a=(x,y,z) and b; kind 'stone' (deck + chains + lanterns) or 'rope'."""
    (ax, ay, az), (bx, by, bz) = a, b
    n = int(max(abs(bx - ax), abs(bz - az))) + 1
    length = math.hypot(bx - ax, bz - az)
    px, pz = -(bz - az) / length, (bx - ax) / length    # perpendicular unit vector
    for i in range(n + 1):
        t = i / n
        x, z = ax + (bx - ax) * t, az + (bz - az) * t
        sag = (2.5 * math.sin(math.pi * t)) if kind == "rope" else 0
        y = round(ay + (by - ay) * t - sag)
        for w in (-1, 0, 1):
            dx, dz = round(x + px * w), round(z + pz * w)
            if kind == "stone":
                s.set(dx, y, dz, "deepslate_bricks" if w == 0 or i % 5 else "polished_deepslate")
            else:
                s.set(dx, y, dz, "spruce_slab[type=bottom]" if i % 7 else "spruce_planks")
        for w in (-2, 2):
            dx, dz = round(x + px * w), round(z + pz * w)
            if kind == "stone":
                s.set(dx, y, dz, "deepslate_bricks")
                s.set(dx, y + 1, dz, "deepslate_brick_wall" if i % 6 else "polished_deepslate")
                if i % 12 == 6:
                    s.set(dx, y + 2, dz, "lantern[hanging=false]")
            else:
                s.set(dx, y + 1, dz, "spruce_fence" if i % 4 else "spruce_log[axis=y]")
        if kind == "stone" and i % 10 == 5:
            for k in range(1, 6):
                s.set(round(x), y - k, round(z), "chain")
            s.set(round(x), y - 6, round(z), "lantern[hanging=true]")
        if kind == "stone" and i % 10 == 0 and 0 < i < n:
            for k in range(1, 4):   # arch rib under the deck
                for w in (-1, 0, 1):
                    s.set(round(x + px * w), y - k, round(z + pz * w), "deepslate_bricks")


def mushroom(s, x, y, z, h, r):
    for yy in range(y, y + h):
        s.set(x, yy, z, "mushroom_stem")
    for dx in range(-r, r + 1):
        for dz in range(-r, r + 1):
            d = math.hypot(dx, dz)
            if d <= r + 0.3:
                s.set(x + dx, y + h, z + dz, "purple_stained_glass" if d > r - 1 else "amethyst_block")
                if d <= r - 1:
                    s.set(x + dx, y + h - 1, z + dz, "pearlescent_froglight" if (dx + dz) % 2 == 0 else "mushroom_stem")
            if r - 1.2 < d <= r + 0.3:
                s.set(x + dx, y + h - 1, z + dz, "purple_stained_glass")
    s.set(x, y + h + 1, z, "amethyst_block")


def crystal(s, x, y, z, h):
    for k in range(h):
        s.set(x, y + k, z, "light_blue_stained_glass" if k < h - 1 else "end_rod[facing=up]")
        if k < h // 2:
            for dx, dz in ((1, 0), (0, 1)):
                s.set(x + dx, y + k, z + dz, "light_blue_stained_glass")
    s.set(x, y, z, "sea_lantern")


def refuge(s, x0, y, z0, x1, z1, door_side, rng):
    """Small timber refuge on a rock ledge: lit windows, a bunk, a supply chest and a banner."""
    fill(s, x0, y - 1, z0, x1, y - 1, z1, "spruce_planks")
    timber_walls(s, x0, y, z0, x1, y + 3, z1, "dark_oak_log", "spruce_planks", beam="stripped_dark_oak_log")
    fill(s, x0 + 1, y, z0 + 1, x1 - 1, y + 3, z1 - 1, "air")
    gable_roof(s, x0, z0, x1, z1, y + 4, "dark_oak_stairs", ridge="x" if (x1 - x0) >= (z1 - z0) else "z",
               overhang=1, gable="spruce_planks", steep=True)
    if door_side in ("south", "north"):
        door(s, (x0 + x1) // 2, y, z1 if door_side == "south" else z0, "spruce", door_side)
        for x in (x0 + 2, x1 - 2):
            window(s, x, y + 1, z1 if door_side == "south" else z0, 1, 2, "x", glass="yellow_stained_glass_pane")
    else:
        door(s, x1 if door_side == "east" else x0, y, (z0 + z1) // 2, "spruce", door_side)
        for z in (z0 + 2, z1 - 2):
            window(s, x1 if door_side == "east" else x0, y + 1, z, 1, 2, "z", glass="yellow_stained_glass_pane")
    s.set(x0 + 1, y, z0 + 1, "chest[facing=south]")
    s.set(x0 + 2, y, z0 + 1, "barrel[facing=up]")
    s.set(x1 - 1, y, z0 + 1, "white_bed[facing=north,part=head]")
    s.set(x1 - 1, y, z0 + 2, "white_bed[facing=north,part=foot]")
    hanging_lantern(s, (x0 + x1) // 2, y + 3, (z0 + z1) // 2, chain=0)


def build():
    s = Structure(META["id"], (W, H, D))
    rng = new_rng(META["id"])
    noise = value_noise(rng, W, D, cell=8)
    rock = Palette(rng, [("deepslate", 5), ("cobbled_deepslate", 3), ("blackstone", 2), ("tuff", 1),
                         ("crying_obsidian", 0.15)])

    # chasm floor: uneven blackstone and deepslate with glowing growths
    for x in range(W):
        for z in range(D):
            h = FLOOR + int(noise(x, z) * 3)
            for y in range(0, h):
                put(s, x, y, z, rock)
    # west cliff wall with the entry ledge
    for x in range(0, 14):
        for z in range(D):
            edge = 9 + int(noise((x * 5) % W, z) * 5)
            if x <= edge:
                for y in range(0, CLIFF_TOP + 8 + int(noise(x, (z + 20) % D) * 8)):
                    put(s, x, y, z, rock)
    # carve the entry path and ledge into the cliff (top at CLIFF_TOP)
    for x in range(0, 16):
        for z in range(14, 36):
            for y in range(CLIFF_TOP, H):
                s.set(x, y, z, "air")
            if x >= 1:
                for y in range(FLOOR, CLIFF_TOP):
                    if x <= 13:
                        put(s, x, y, z, rock)
                s.set(x, CLIFF_TOP - 1, z, "cobbled_deepslate" if (x + z) % 3 else "polished_deepslate")
    for z in range(14, 36):
        s.set(0, CLIFF_TOP, z, "deepslate_bricks")
    for x in range(1, 16, 4):
        s.set(x, CLIFF_TOP, 36, "spruce_fence")
        s.set(x, CLIFF_TOP, 13, "spruce_fence")

    for name, (cx, cz, top, r) in SPIRES.items():
        spire(s, rng, noise, cx, cz, top, r, rock)

    # refuges: cliff lodge with a gear lift, and the south-east spire refuge
    refuge(s, 2, CLIFF_TOP, 16, 10, 24, "east", rng)
    gear(s, 12, CLIFF_TOP + 3, 27, 3, plane="xy", rim="stripped_dark_oak_log", spoke="spruce_planks",
         hub="waxed_copper_block")
    for y in range(FLOOR + 2, CLIFF_TOP + 6):
        s.set(13, y, 31, "chain" if y < CLIFF_TOP else "dark_oak_fence")
    for x in range(10, 14):
        s.set(x, CLIFF_TOP + 6, 31, "stripped_dark_oak_log[axis=x]")
    banner(s, 11, CLIFF_TOP + 3, 21, "purple", "east", SIGIL)
    x4, z4, t4, r4 = SPIRES["p4"]
    refuge(s, x4 - 3, t4, z4 - 2, x4 + 3, z4 + 3, "north", rng)

    # bridges (stone spans along the main route, rope spans for the shortcuts)
    p = SPIRES
    bridge(s, (14, CLIFF_TOP - 1, 24), (p["p1"][0] - 5, p["p1"][2] - 1, p["p1"][1] + 2), "stone", rng)
    bridge(s, (p["p1"][0] + 4, p["p1"][2] - 1, p["p1"][1] + 4), (p["p2"][0] - 5, p["p2"][2] - 1, p["p2"][1] - 4),
           "stone", rng)
    bridge(s, (p["p2"][0] + 5, p["p2"][2] - 1, p["p2"][1] - 4), (p["p3"][0] - 4, p["p3"][2] - 1, p["p3"][1] + 4),
           "stone", rng)
    bridge(s, (p["p2"][0] + 5, p["p2"][2] - 1, p["p2"][1] + 4), (p["p4"][0] - 5, p["p4"][2] - 1, p["p4"][1] - 2),
           "rope", rng)
    bridge(s, (p["p2"][0] - 5, p["p2"][2] - 1, p["p2"][1] + 4), (p["p5"][0] + 3, p["p5"][2] - 1, p["p5"][1] - 3),
           "rope", rng)
    bridge(s, (p["p3"][0] + 1, p["p3"][2] - 1, p["p3"][1] + 5), (p["p4"][0] + 1, p["p4"][2] - 1, p["p4"][1] - 6),
           "rope", rng)

    # recall point on the central spire
    cx, cz, top, _ = SPIRES["p2"]
    for dx in range(-3, 4):
        for dz in range(-3, 4):
            if math.hypot(dx, dz) <= 3.2:
                s.set(cx + dx, top - 1, cz + dz, "polished_blackstone_bricks")
    s.set(cx, top, cz, "lodestone")
    s.set(cx, top + 1, cz, "light_blue_stained_glass")
    s.set(cx, top + 2, cz, "end_rod[facing=up]")
    for dx, dz in ((3, 0), (-3, 0), (0, 3), (0, -3)):
        s.set(cx + dx, top, cz + dz, "chiseled_polished_blackstone")
        s.set(cx + dx, top + 1, cz + dz, "soul_lantern[hanging=false]")

    # safe alcoves cut into three spires: a niche with a campfire, a chest and a bench
    for name, side in (("p1", (1, 0)), ("p3", (-1, 0)), ("p5", (0, -1))):
        sx, sz, top, r = SPIRES[name]
        ay = top - 1
        bx, bz = sx + side[0] * (r - 2), sz + side[1] * (r - 2)
        for k in range(0, 4):
            for w in (-1, 0, 1):
                x = bx + side[0] * k + (w if side[0] == 0 else 0)
                z = bz + side[1] * k + (w if side[1] == 0 else 0)
                for y in range(ay - 4, ay):
                    s.set(x, y, z, "air")
                s.set(x, ay - 5, z, "spruce_planks")
        s.set(bx, ay - 4, bz, "campfire[lit=true]")
        s.set(bx + (side[1] != 0), ay - 4, bz + (side[0] != 0), "chest[facing=north]" if side[1] else
              "chest[facing=west]")
        s.set(bx + side[0] * 3, ay - 5, bz + side[1] * 3, "spruce_planks")

    # luminous growths: mushrooms and crystals on the spires and the floor
    for x, z, h, r in ((22, 44, 5, 3), (44, 60, 7, 4), (60, 26, 6, 3), (86, 36, 8, 4), (40, 6, 6, 3), (62, 62, 5, 3),
                       (18, 6, 4, 2)):
        y = H - 1
        while y > 0 and s.get(x, y, z) is None:
            y -= 1
        mushroom(s, x, y + 1, z, h, r)
    for name, (sx, sz, top, r) in SPIRES.items():
        if name in ("p1", "p5"):
            mushroom(s, sx - r + 2, top, sz + r - 2, 3, 2)
        crystal(s, sx + r - 2, top, sz - r + 2, 4 if name != "p3" else 9)
    for _ in range(40):
        x, z = rng.randint(14, W - 1), rng.randint(0, D - 1)
        y = H - 1
        while y > 0 and s.get(x, y, z) is None:
            y -= 1
        if y >= 12:
            continue
        if rng.random() < 0.4:
            crystal(s, x, y + 1, z, rng.randint(2, 5))
        else:
            s.set(x, y + 1, z, rng.choice(["amethyst_cluster[facing=up]", "large_amethyst_bud[facing=up]",
                                           "glow_lichen[down=true]"]))
    s.finalize()
    return s
