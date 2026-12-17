"""Concept 18 - Chamber of the Ember (Ashen Reach boss arena), atlas footprint 60 x 60.

A ceremonial circular vault: patterned red arena floor with clear radial lanes, the Sovereign
Ember on a stepped pedestal inside golden frames, a ring of outer pillars with braziers,
arched recovery alcoves around the wall, hanging banners and lantern chains, a light shaft from
an oculus, and a safe entrance stair from the south. Enclosed interior; the boss itself and the
ember pickup are mod logic.
"""
from lwbuild.shapes import Palette, banner, circle_points, new_rng, put
from lwbuild.kit import arch_wall, brazier
from lwbuild.structure import Structure

META = {"id": "chamber_of_the_ember", "concept": "18", "name": "Chamber of the Ember", "region": "ashen_reach",
        "role": "Boss arena", "footprint": [60, 60]}
F = 4
TOP = 34
EXTRA_VIEWS = {"interior": {"scale": 9, "clip": lambda x, y, z: y >= 24 or (x - 30) + (z - 28) > 16}}


def build():
    s = Structure(META["id"], (60, 42, 60))
    rng = new_rng(META["id"])
    dark = Palette(rng, [("polished_blackstone_bricks", 5), ("cracked_polished_blackstone_bricks", 1),
                         ("deepslate_bricks", 3), ("deepslate_tiles", 1)])
    red = [("border", "black"), ("cross", "yellow"), ("circle", "red"), ("triangle_top", "black")]
    cx, cz, R = 30, 28, 24

    # solid shell (a cylinder) with the domed hall carved inside
    for dx, dz in circle_points(R + 3, filled=True):
        x, z = cx + dx, cz + dz
        if not s.inside(x, 0, z):
            continue
        d = (dx * dx + dz * dz) ** 0.5
        for y in range(0, TOP + 4):
            inner_r = R - max(0, y - (F + 16)) * 1.1  # dome narrows above the walls
            if d <= inner_r and F <= y < TOP:
                s.set(x, y, z, "air")
            else:
                put(s, x, y, z, dark)
    # floor pattern: concentric red rings and radial lanes
    for dx, dz in circle_points(R, filled=True):
        x, z = cx + dx, cz + dz
        d = (dx * dx + dz * dz) ** 0.5
        ring = int(d)
        b = "polished_blackstone"
        if ring in (6, 7, 14, 15):
            b = "red_nether_bricks"
        elif ring in (10, 19):
            b = "gold_block" if ring == 10 and (dx + dz) % 3 == 0 else "nether_bricks"
        elif dx == 0 or dz == 0:
            b = "polished_andesite"      # clear lanes
        elif ring > 20:
            b = "deepslate_tiles"
        else:
            b = "smooth_stone" if (dx + dz) % 2 else "polished_blackstone_bricks"
        s.set(x, F - 1, z, b)
        if ring in (6, 14) and not (dx == 0 or dz == 0):
            s.set(x, F, z, "red_carpet")
    # central stepped pedestal with the ember
    for r, h in ((4, 1), (3, 2), (2, 3)):
        for dx, dz in circle_points(r, filled=True):
            for y in range(F, F + h):
                gold = r == 3 and (dx + dz) % 4 == 0
                s.set(cx + dx, y, cz + dz, "gold_block" if gold else "polished_blackstone_bricks")
    for d in range(1, 5):
        s.set(cx, F + max(0, 3 - d), cz + d, "polished_blackstone_brick_stairs[facing=north]")
    s.set(cx, F + 3, cz, "redstone_block")
    for y in range(F + 4, F + 8):
        s.set(cx, y, cz, "red_stained_glass")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s.set(cx + dx, F + 4, cz + dz, "red_stained_glass")
        s.set(cx + dx, F + 5, cz + dz, "red_stained_glass")
    s.set(cx, F + 8, cz, "shroomlight")
    # golden frames either side (east-west), like brackets around the ember
    for side in (-1, 1):
        x = cx + side * 5
        for y in range(F + 3, F + 12):
            s.set(x, y, cz, "gold_block" if y in (F + 3, F + 11) else "waxed_cut_copper")
        for k in range(1, 4):
            s.set(x - side * k, F + 11 + (1 if k == 2 else 0), cz, "gold_block")
            s.set(x - side * k, F + 3, cz, "gold_block")
    # outer pillars with braziers
    for dx, dz in circle_points(18):
        if (dx * 7 + dz * 3) % 13 == 0 and dx != 0 and dz != 0:
            for y in range(F, F + 10):
                put(s, cx + dx, y, cz + dz, dark)
            brazier(s, cx + dx, F + 10, cz + dz)
    # recovery alcoves: arched niches in the wall at the diagonals and sides
    for dx, dz, f in ((0, -R, "south"), (R, 0, "west"), (-R, 0, "east"), (17, -17, None), (-17, -17, None),
                      (17, 17, None), (-17, 17, None)):
        x, z = cx + dx, cz + dz
        for ox in range(-2, 3):
            for oz in range(-2, 3):
                for y in range(F, F + 5 - (1 if abs(ox) == 2 or abs(oz) == 2 else 0)):
                    if (ox * ox + oz * oz) <= 6:
                        s.set(x + ox, y, z + oz, "air")
        s.set(x, F - 1, z, "crying_obsidian")
        s.set(x, F + 4, z, "soul_lantern[hanging=true]")
    # safe entrance from the south: stairs down into the hall through a portal
    for i in range(10):
        z = cz + R + 3 - i
        for x in range(cx - 3, cx + 4):
            for y in range(F + 1, F + 8):
                s.set(x, y + (9 - i) // 3, z, "air")
            s.set(x, F + (9 - i) // 3, z, "polished_blackstone_brick_stairs[facing=south]" if (9 - i) % 3 == 0 else
                  "polished_blackstone_bricks")
    for x in (cx - 4, cx + 4):
        brazier(s, x, F, cz + R - 2)
    # banners and lantern chains
    for dx, dz in circle_points(R - 1):
        if (dx * 5 + dz * 11) % 17 == 0:
            x, z = cx + dx, cz + dz
            f = "south" if dz < -10 else ("north" if dz > 10 else ("east" if dx < 0 else "west"))
            if s.name_at(x, F + 14, z) == "air":
                banner(s, x, F + 14, z, "red", f, red)
    for dx, dz in ((-9, -9), (9, -9), (-9, 9), (9, 9)):
        for y in range(F + 12, TOP):
            if s.name_at(cx + dx, y, cz + dz) == "air":
                s.set(cx + dx, y, cz + dz, "chain")
        s.set(cx + dx, F + 11, cz + dz, "lantern[hanging=true]")
    # oculus with a red light shaft
    for dx, dz in circle_points(2, filled=True):
        for y in range(TOP - 4, TOP + 4):
            s.set(cx + dx, y, cz + dz, "air")
        s.set(cx + dx, TOP + 3, cz + dz, "red_stained_glass")
    s.finalize()
    return s
