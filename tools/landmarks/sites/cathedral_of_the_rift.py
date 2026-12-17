"""Concept 24 - Cathedral of the Rift (Hollow endgame boss), atlas footprint 90 x 96.

A vast ruined cathedral on a raised foundation. A causeway from the south leads onto the arena:
concentric rings around a central void pit full of obsidian shards. Three ward obelisks stand on
stepped plinths (cyan to the west, gold to the north under the rift, red to the east); they are
the shared objectives of the boss encounter. Ruined nave walls with pointed windows and
buttresses enclose the arena; the north wall holds a rose window above the rift itself, and the
extraction portal is set into the east wall. Floating debris hangs above the pit.
The rift and the portal surfaces are stained-glass stand-ins for mod effects.
Not carved (large): place it on flattened ground or in an open Hollow cavern.
"""
import math

from lwbuild.kit import value_noise
from lwbuild.shapes import Palette, banner, new_rng, put
from lwbuild.structure import Structure

META = {"id": "cathedral_of_the_rift", "concept": "24", "name": "Cathedral of the Rift", "region": "the_hollow",
        "role": "Endgame boss", "footprint": [90, 96]}
W, H, D = 90, 66, 96
F = 9                       # arena walking level (top of floor is F - 1)
CX, CZ = 45, 52             # arena centre
PIT = 11
SIGIL = [("cross", "white"), ("border", "black"), ("triangle_bottom", "black")]
OBELISKS = {"cyan": (17, 52, "light_blue_stained_glass", "sea_lantern", "east"),
            "gold": (45, 22, "yellow_stained_glass", "glowstone", "south"),
            "red": (73, 52, "red_stained_glass", "shroomlight", "west")}


def obelisk(s, x, z, glass, glow, facing, brick):
    """Stepped plinth (3 tiers) with stairs on the arena side, a 3x3 obelisk and a pointed cap."""
    for k, r in enumerate((5, 4, 3)):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                put(s, x + dx, F + k, z + dz, brick)
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if k < 2 and max(abs(dx), abs(dz)) == r and (dx + dz) % 2 == 0:
                    s.set(x + dx, F + k + 1, z + dz, "air")
    f = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}[facing]
    for k in range(3):
        for w in (-1, 0, 1):
            px = x + f[0] * (6 - k) + (w if f[0] == 0 else 0)
            pz = z + f[1] * (6 - k) + (w if f[1] == 0 else 0)
            s.set(px, F + k, pz, f"polished_blackstone_brick_stairs[facing={_opp(facing)}]")
            for y in range(F - 1, F + k):
                s.set(px, y, pz, "polished_blackstone_bricks")
    base = F + 3
    for y in range(base, base + 14):
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                edge = abs(dx) == 1 and abs(dz) == 1
                if edge:
                    s.set(x + dx, y, z + dz, "polished_deepslate")
                elif dx == 0 and dz == 0:
                    s.set(x, y, z, glow)
                else:
                    s.set(x + dx, y, z + dz, glass if (y - base) % 5 not in (0,) else "chiseled_deepslate")
    for i, r in enumerate((1, 1, 0, 0, 0)):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                s.set(x + dx, base + 14 + i, z + dz, "deepslate_tiles" if i < 2 else glass)
    s.set(x, base + 19, z, "end_rod[facing=up]")
    for dx, dz in ((2, 2), (-2, 2), (2, -2), (-2, -2)):
        s.set(x + dx, base, z + dz, "polished_blackstone_wall")
        s.set(x + dx, base + 1, z + dz, "lantern[hanging=false]")


def _opp(f):
    return {"east": "west", "west": "east", "north": "south", "south": "north"}[f]


def nave_wall(s, rng, noise, axis, fixed, a0, a1, brick, thick=4):
    """Ruined wall along x (axis='x', z=fixed) or z (axis='z', x=fixed), pointed windows and buttresses."""
    for a in range(a0, a1 + 1):
        top = F + 22 + int(noise(a % W, (fixed * 3) % D) * 26)
        for t in range(thick):
            x, z = (a, fixed + t) if axis == "x" else (fixed + t, a)
            for y in range(F, top):
                put(s, x, y, z, brick)
    # pointed windows every 12 blocks
    for c in range(a0 + 8, a1 - 4, 12):
        for a in range(c - 2, c + 3):
            for y in range(F + 6, F + 22):
                half = 2.5 if y < F + 18 else 2.5 - (y - F - 17) * 0.6
                if abs(a - c) < half:
                    for t in range(thick):
                        x, z = (a, fixed + t) if axis == "x" else (fixed + t, a)
                        if s.get(x, y, z) is not None:
                            s.set(x, y, z, "air" if t != thick // 2 or rng.random() < 0.6 else "iron_bars")
        # buttress with pinnacle on the outside face
        for y in range(F, F + 30):
            for w in (-1, 0, 1):
                for o in (1, 2):
                    outer_low = (axis == "z" and fixed < W // 2) or (axis == "x" and fixed < D // 2)
                    out = -o if outer_low else thick - 1 + o
                    x, z = (c + 6 + w, fixed + out) if axis == "x" else (fixed + out, c + 6 + w)
                    if s.inside(x, y, z) and (y < F + 26 or w == 0):
                        put(s, x, y, z, brick)
    return


def build():
    s = Structure(META["id"], (W, H, D))
    rng = new_rng(META["id"])
    noise = value_noise(rng, W, D, cell=9)
    brick = Palette(rng, [("deepslate_bricks", 4), ("stone_bricks", 3), ("cracked_deepslate_bricks", 2),
                          ("cracked_stone_bricks", 1), ("polished_blackstone_bricks", 1)])
    floor = Palette(rng, [("polished_andesite", 3), ("stone_bricks", 3), ("cracked_stone_bricks", 1)])

    # foundation
    for x in range(2, 88):
        for z in range(2, 92):
            for y in range(0, F - 1):
                put(s, x, y, z, "deepslate" if y < F - 4 else brick)
            d = math.hypot(x - CX, z - CZ)
            ring = int(d) % 6
            if ring == 0 and d > PIT + 1:
                s.set(x, F - 1, z, "gilded_blackstone" if rng.random() < 0.6 else "polished_blackstone")
            else:
                put(s, x, F - 1, z, floor)
    # south causeway with low walls, banners and lamps
    for z in range(80, D):
        for x in range(38, 53):
            for y in range(0, F - 1):
                put(s, x, y, z, brick)
            s.set(x, F - 1, z, "polished_andesite" if (x + z) % 4 else "chiseled_stone_bricks")
        for x in (37, 53):
            for y in range(0, F + 1):
                put(s, x, y, z, brick)
            if z % 6 == 0:
                s.set(x, F + 1, z, "stone_bricks")
                s.set(x, F + 2, z, "lantern[hanging=false]")
            if z % 12 == 3:
                banner(s, x + (1 if x == 53 else -1), F - 2, z, "purple", "east" if x == 53 else "west", SIGIL)

    # central void pit with obsidian shards
    for x in range(CX - PIT - 1, CX + PIT + 2):
        for z in range(CZ - PIT - 1, CZ + PIT + 2):
            d = math.hypot(x - CX, z - CZ)
            if d <= PIT:
                for y in range(1, F):
                    s.set(x, y, z, "air")
                s.set(x, 0, z, "crying_obsidian" if rng.random() < 0.3 else "obsidian")
            elif d <= PIT + 1.2:
                s.set(x, F - 1, z, "gilded_blackstone")
                if (x + z) % 3 == 0:
                    s.set(x, F, z, "polished_blackstone_wall")
    for _ in range(26):
        a, r = rng.uniform(0, math.pi * 2), rng.uniform(0, PIT - 2)
        x, z = int(CX + math.cos(a) * r), int(CZ + math.sin(a) * r)
        h = rng.randint(2, F + 3)
        for y in range(1, h):
            s.set(x, y, z, "obsidian" if rng.random() < 0.7 else "crying_obsidian")
        s.set(x, h, z, "amethyst_cluster[facing=up]" if rng.random() < 0.5 else "purple_stained_glass")
    for x in range(CX - 2, CX + 3):
        for z in range(CZ - 2, CZ + 3):
            for y in range(1, 4):
                s.set(x, y, z, "crying_obsidian")
    # lanterns around the rim
    for ang in range(0, 360, 30):
        x, z = round(CX + math.cos(math.radians(ang)) * (PIT + 3)), round(CZ + math.sin(math.radians(ang)) * (PIT + 3))
        s.set(x, F, z, "polished_blackstone_bricks")
        s.set(x, F + 1, z, "lantern[hanging=false]")

    # walls: west, east and north naves; the south end is broken down to stubs
    nave_wall(s, rng, noise, "z", 2, 2, 88, brick)
    nave_wall(s, rng, noise, "z", 84, 2, 88, brick)
    nave_wall(s, rng, noise, "x", 2, 2, 87, brick)
    for x in list(range(2, 36)) + list(range(55, 88)):
        h = int(noise(x, 90) * 7)
        for y in range(F, F + h):
            for z in (88, 89):
                put(s, x, y, z, brick)
    # inner arcade columns with arches between them, ruined at random heights
    for side in (12, 78):
        for z in range(14, 84, 10):
            top = F + 14 + int(noise((side + z) % W, z) * 12)
            for y in range(F, top):
                for dx in (0, 1):
                    for dz in (0, 1):
                        put(s, side + dx, y, z + dz, brick)
            s.set(side, F, z - 1, "lantern[hanging=false]")
    # rose window and the rift in the north wall (the wall is kept whole around them)
    for x in range(CX - 13, CX + 14):
        for z in (2, 3, 4, 5):
            for y in range(F, F + 46 - abs(x - CX) // 3):
                put(s, x, y, z, brick)
    rx, ry = CX, F + 34
    for dx in range(-9, 10):
        for dy in range(-9, 10):
            d = math.hypot(dx, dy)
            for z in (2, 3, 4, 5):
                if d <= 8.6:
                    ang = math.degrees(math.atan2(dy, dx)) % 45
                    spoke = min(ang, 45 - ang) * math.pi / 180 * d < 0.6
                    b = "purple_stained_glass"
                    if spoke or d < 1.8 or 3.8 <= d < 4.8 or d >= 7.6:
                        b = "chiseled_deepslate"
                    s.set(rx + dx, ry + dy, z, b if z == 3 else ("air" if d < 7.6 else "deepslate_bricks"))
    for dx in range(-10, 11):
        for dy in range(-12, 13):
            if (dx / 10) ** 2 + (dy / 12) ** 2 <= 1:
                for z in (2, 3, 4, 5):
                    s.set(rx + dx, F + 13 + dy, z, "air")
                swirl = math.sin(math.atan2(dy, dx) * 3 + math.hypot(dx, dy) * 0.6)
                s.set(rx + dx, F + 13 + dy, 4, "crying_obsidian" if swirl > 0.75 else "purple_stained_glass")
                s.set(rx + dx, F + 13 + dy, 3, "black_stained_glass" if swirl < -0.6 else "purple_stained_glass")
    for y in range(F, F + 2):
        for dx in range(-11, 12):
            for z in (2, 3, 4, 5):
                put(s, rx + dx, y, z, brick)

    # three ward obelisks
    for name, (x, z, glass, glow, facing) in OBELISKS.items():
        obelisk(s, x, z, glass, glow, facing, Palette(rng, [("polished_blackstone_bricks", 3),
                                                            ("deepslate_tiles", 2), ("chiseled_deepslate", 1)]))
        colour = {"cyan": "cyan", "gold": "yellow", "red": "red"}[name]
        for dx, dz in ((3, 6), (-3, 6), (6, 3), (6, -3), (-6, 3), (-6, -3), (3, -6), (-3, -6)):
            if s.get(x + dx, F, z + dz) is None:
                s.set(x + dx, F - 1, z + dz, f"{colour}_glazed_terracotta")

    # extraction portal in the east wall
    pz0, pz1 = 66, 76
    for z in range(pz0, pz1 + 1):
        for y in range(F, F + 16):
            c = (pz0 + pz1) / 2
            half = 5.5 if y < F + 11 else 5.5 - (y - F - 10) * 1.0
            if abs(z - c) < half:
                for x in range(84, 88):
                    s.set(x, y, z, "air")
                swirl = math.sin(math.atan2(y - F - 7, z - c) * 2 + math.hypot(y - F - 7, z - c))
                s.set(85, y, z, "white_stained_glass" if swirl > 0.5 else "light_blue_stained_glass")
            elif abs(z - c) < half + 1.5:
                for x in range(83, 88):
                    s.set(x, y, z, "chiseled_stone_bricks" if (y + z) % 3 == 0 else "polished_deepslate")
    for z in range(pz0 - 1, pz1 + 2):
        for k in range(3):
            s.set(83 - k, F + 2 - k - 1, z, "polished_blackstone_brick_stairs[facing=west]")
            for y in range(F - 1, F + 1 - k):
                s.set(83 - k, y, z, "polished_blackstone_bricks")
        s.set(84, F + 2, z, "polished_blackstone_bricks")
        s.set(85, F + 2, z, "polished_blackstone_bricks")
    for z in range(pz0, pz1 + 1):
        for y in range(F, F + 2):
            s.set(84, y, z, "air")
            s.set(85, y, z, "air")
    for z in (pz0 - 2, pz1 + 2):
        s.set(82, F, z, "polished_blackstone_bricks")
        s.set(82, F + 1, z, "soul_lantern[hanging=false]")

    # hanging banners along the inner walls
    for z in range(16, 84, 12):
        banner(s, 6, F + 16, z, "purple", "east", SIGIL)
        banner(s, 83, F + 16, z, "red" if z % 24 == 16 else "purple", "west", SIGIL)
    for x in (24, 66):
        banner(s, x, F + 16, 6, "purple", "south", SIGIL)

    # floating debris above the pit and the arena
    for _ in range(70):
        x = int(rng.gauss(CX, 14))
        z = int(rng.gauss(CZ - 10, 16))
        y = rng.randint(F + 8, F + 40)
        if s.inside(x, y, z) and s.get(x, y, z) is None and 8 <= x <= 81 and 8 <= z <= 86:
            b = rng.choice(["blackstone", "obsidian", "cobbled_deepslate", "crying_obsidian", "gilded_blackstone"])
            s.set(x, y, z, b)
            if rng.random() < 0.4 and s.get(x + 1, y, z) is None:
                s.set(x + 1, y, z, b)
            if rng.random() < 0.3 and s.get(x, y + 1, z) is None:
                s.set(x, y + 1, z, "cobbled_deepslate")
    # rubble on the floor
    for _ in range(90):
        x, z = rng.randint(8, 81), rng.randint(8, 86)
        if math.hypot(x - CX, z - CZ) > PIT + 2 and s.get(x, F, z) is None:
            s.set(x, F, z, rng.choice(["cobbled_deepslate", "deepslate_brick_slab[type=bottom]",
                                       "cobbled_deepslate_slab[type=bottom]", "deepslate_bricks"]))
    s.finalize()
    return s


EXTRA_VIEWS = {"arena": {"scale": 5, "clip": lambda x, y, z: y >= 30 or x < 8}}
