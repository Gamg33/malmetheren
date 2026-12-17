"""Concept 16 - The Wreck of Starling (Saltwind Coast salvage landmark), atlas footprint 70 x 48.

A wrecked airship lodged against a steep cliff: a broken, tilted wooden hull, a torn striped gas
envelope draped over its frame, a snapped propeller, spilled cargo caches, and a recovery
anchorage camp (tents, crane, workbench) on the ledge, reached by a fenced cliff path.
This is a static ruin built from vanilla blocks; it is not a working Aeronautics ship.
The cliff wall is to the north, the drop to the south-west.
"""
import math

from lwbuild.kit import crane, rock_mass, tree, value_noise
from lwbuild.shapes import Palette, banner, fill, lamp_post, new_rng, put, scatter
from lwbuild.structure import Structure

META = {"id": "wreck_of_starling", "concept": "16", "name": "The Wreck of Starling", "region": "saltwind_coast",
        "role": "Salvage landmark", "footprint": [70, 48]}
G = 3
L = G + 16   # ledge level


def build():
    s = Structure(META["id"], (70, 64, 48))
    rng = new_rng(META["id"])
    rock = Palette(rng, [("stone", 5), ("andesite", 3), ("cobblestone", 1), ("tuff", 1), ("granite", 1)])
    plank = Palette(rng, [("spruce_planks", 5), ("dark_oak_planks", 2), ("stripped_spruce_wood", 1)])
    n = value_noise(rng, 70, 48, 7)

    # terrain: cliff wall north, ledge in the middle, drop to the south-west
    def height(x, z):
        if z < 10:
            return L + 22 + n(x, z) * 10 - z * 0.5
        if x < 12 or z > 40:
            return G + n(x, z) * 4
        return L + n(x, z) * 1.5
    fill(s, 0, 0, 0, 69, G - 1, 47, "stone")
    rock_mass(s, rng, 0, 0, 69, 47, height, base=G, pal=rock)
    for x in range(70):
        for z in range(48):
            h = int(height(x, z))
            if z >= 10 and s.name_at(x, h - 1, z) in ("stone", "andesite", "cobblestone", "tuff", "granite"):
                s.set(x, h - 1, z, "grass_block" if rng.random() < 0.7 else "coarse_dirt")

    # ---- the hull: along x, tilted nose-down into the cliff corner, centre z=22
    x0, x1, cz = 8, 50, 22
    keel = L + 1
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0)
        w = max(1.0, 6 * math.sin(math.pi * min(1, t * 1.15)) ** 0.7)
        H = 7
        tilt = int((x1 - x) * 0.12)          # stern lifted
        broken = 26 <= x <= 29               # snapped midsection
        for dy in range(H + 1):
            ww = w * (dy / H) ** 0.5 if dy > 0 else 0.6
            for side in (-1, 1):
                z = cz + side * int(round(ww))
                y = keel + dy + tilt
                if broken and rng.random() < 0.7:
                    continue
                put(s, x, y, z, plank)
            if dy == 0 and not broken:
                s.set(x, keel + tilt, cz, "stripped_dark_oak_log[axis=x]")
        # deck with holes
        for dz in range(-int(w) + 1, int(w)):
            if rng.random() < (0.5 if broken else 0.85):
                s.set(x, keel + H + tilt, cz + dz, "spruce_slab[type=bottom]" if rng.random() < 0.3 else "spruce_planks")
        if x % 5 == 0 and not broken:  # deck railing posts
            for side in (-1, 1):
                s.set(x, keel + H + 1 + tilt, cz + side * int(w), "dark_oak_fence")
        # hollow interior
        for dy in range(1, H):
            ww = w * (dy / H) ** 0.5
            for dz in range(-int(ww) + 1, int(ww)):
                if s.get(x, keel + dy + tilt, cz + dz) is None:
                    s.set(x, keel + dy + tilt, cz + dz, "air")
    # bow buried in the cliff, stern figure and cabin
    for x in range(x1 - 8, x1 - 2):
        tilt = int((x1 - x) * 0.12)
        for z in range(cz - 3, cz + 4):
            for y in range(keel + 8 + tilt, keel + 12 + tilt):
                if z in (cz - 3, cz + 3) or x in (x1 - 8, x1 - 3) or y == keel + 11 + tilt:
                    put(s, x, y, z, plank)
    for z in (cz - 1, cz + 1):
        s.set(x1 - 3, keel + 9 + int(3 * 0.12), z, "glass_pane")
    # ---- torn envelope: hollow striped ellipsoid with holes, sagging toward the stern
    ex, ey, ez = 30, keel + 18, cz
    rx, ry, rz = 22, 6, 8
    for dx in range(-rx, rx + 1):
        sag = int(((dx + rx) / (2 * rx)) * -3)
        for dy in range(-ry, ry + 1):
            for dz in range(-rz, rz + 1):
                d = (dx / rx) ** 2 + (dy / ry) ** 2 + (dz / rz) ** 2
                if 0.78 <= d <= 1.0:
                    if n(ex + dx, ez + dz + dy) < 0.28 or rng.random() < 0.08:
                        continue  # torn
                    color = "red_wool" if ((dx + 40) // 5) % 3 == 0 else "white_wool"
                    if rng.random() < 0.15:
                        color = "light_gray_wool"
                    s.set(ex + dx, ey + dy + sag, ez + dz, color)
    # envelope frame ribs where the fabric is gone
    for dx in range(-rx + 2, rx - 1, 4):
        sag = int(((dx + rx) / (2 * rx)) * -3)
        for a in range(0, 360, 12):
            r = math.radians(a)
            y = ey + sag + int(round(math.sin(r) * (ry - 0.5)))
            z = ez + int(round(math.cos(r) * (rz - 0.5)))
            if s.get(ex + dx, y, z) is None:
                s.set(ex + dx, y, z, "spruce_fence")
    # rigging chains from envelope to the hull
    for x in (16, 24, 34, 42):
        tilt = int((x1 - x) * 0.12)
        for y in range(keel + 8 + tilt, ey - ry + 1):
            if s.get(x, y, cz - 4) is None:
                s.set(x, y, cz - 4, "chain")
    # snapped propeller at the stern (lying on the ground)
    px, py, pz = x0 - 1, keel + int((x1 - x0) * 0.12) + 3, cz
    s.set(px, py, pz, "iron_block")
    for k in range(1, 5):
        s.set(px, py + k, pz, "stripped_spruce_wood")
        if k < 3:
            s.set(px, py - k, pz, "stripped_spruce_wood")
        s.set(px, py, pz + k, "stripped_spruce_wood")
    # spilled cargo caches
    for (x, z) in ((20, 31), (22, 32), (27, 30), (31, 33), (14, 30), (36, 31), (28, 14)):
        y = int(height(x, z))
        s.set(x, y, z, rng.choice(["barrel[facing=up]", "chest[facing=south]", "spruce_planks",
                                   "barrel[facing=east]"]))
        if rng.random() < 0.4:
            s.set(x, y + 1, z, "barrel[facing=up]")

    # ---- recovery anchorage camp (east part of the ledge)
    for tx, tz, c in ((54, 30, "white"), (60, 34, "light_gray"), (54, 38, "white")):
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                h = 3 - abs(dx)
                if h > 0:
                    s.set(tx + dx, L + h - 1, tz + dz, f"{c}_wool" if abs(dx) == 2 or h == 3 else "air")
                    for y in range(L, L + h - 1):
                        if abs(dx) == 2:
                            s.set(tx + dx, y, tz + dz, f"{c}_wool")
        s.set(tx, L, tz + 2, "air")
        s.set(tx, L + 1, tz + 2, "air")
        s.set(tx, L, tz, "red_bed[facing=north,part=foot]")
        s.set(tx, L, tz - 1, "red_bed[facing=north,part=head]")
    s.set(58, L, 30, "campfire[lit=true]")
    for x, z in ((57, 28), (59, 28), (57, 32)):
        s.set(x, L, z, "spruce_log[axis=x]" if x != 59 else "spruce_log[axis=z]")
    s.set(62, L, 28, "crafting_table")
    s.set(63, L, 28, "smithing_table")
    s.set(64, L, 28, "barrel[facing=up]")
    crane(s, 46, L, 32, height=12, jib=9, facing="north", load="chest[facing=south]")
    # anchor posts with chains to the hull
    for x, z in ((44, 30), (36, 30)):
        for y in range(L, L + 3):
            s.set(x, y, z, "stripped_dark_oak_log[axis=y]")
        s.set(x, L + 3, z, "lantern")
    banner(s, 50, L + 4, 30, "orange", "south", [("border", "white"), ("cross", "white")])
    for y in range(L, L + 4):
        s.set(50, y, 29, "spruce_fence")

    # ---- cliff path: fenced, with lamps, climbing from the lower ground (west) to the ledge
    for i in range(L - G):
        x = 4 + i // 2
        z = 44 - i
        if z < 30:
            break
        for w in (0, 1, 2):
            y = G + i
            s.set(x + w, y, z, "dirt_path" if (x + w + z) % 3 else "coarse_dirt")
            for yy in range(G, y):
                if s.name_at(x + w, yy, z) in (None, "air"):
                    s.set(x + w, yy, z, "dirt")
            for yy in range(y + 1, y + 4):
                s.set(x + w, yy, z, "air")
        s.set(x - 1, G + i + 1, z, "spruce_fence")
    for x, z in ((6, 40), (10, 34), (52, 42), (64, 40)):
        lamp_post(s, x, int(height(x, z)), z, post="spruce_fence", height=2)
    for x, z in ((66, 44), (60, 44), (2, 4), (64, 6)):
        tree(s, rng, x, int(height(x, z)), z, "spruce", h=6)
    scatter(s, rng, 10, 10, 69, 47, L, ["short_grass", "fern", "short_grass"], 0.1, need_below=("grass_block",))
    s.carve_unset(G)
    s.finalize()
    return s
