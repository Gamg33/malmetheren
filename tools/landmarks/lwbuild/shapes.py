"""Reusable building primitives for landmark scripts. Coordinates: x east, y up, z south."""
import math
import random

from .structure import parse

FACING_OPP = {"north": "south", "south": "north", "east": "west", "west": "east"}


class Palette:
    """Weighted random block choice, seeded per structure for reproducible output."""

    def __init__(self, rng, entries):
        self.rng = rng
        self.items = [(parse(b) if isinstance(b, str) else b, w) for b, w in entries]
        self.total = sum(w for _, w in self.items)

    def pick(self):
        r = self.rng.uniform(0, self.total)
        for b, w in self.items:
            r -= w
            if r <= 0:
                return b
        return self.items[-1][0]


def full_block_of(stair):
    """Full block matching a stairs block, e.g. deepslate_tile_stairs -> deepslate_tiles."""
    from .structure import _states
    base = stair.split("[")[0].replace("_stairs", "")
    for cand in (base, base + "s", base + "_planks", base.replace("brick", "bricks"),
                 base.replace("tile", "tiles"), base + "_block"):
        if cand in _states():
            return cand
    raise ValueError(f"no full block for {stair}")


def put(s, x, y, z, b):
    s.set(x, y, z, b.pick() if isinstance(b, Palette) else b)


def fill(s, x0, y0, z0, x1, y1, z1, b):
    for x in range(min(x0, x1), max(x0, x1) + 1):
        for y in range(min(y0, y1), max(y0, y1) + 1):
            for z in range(min(z0, z1), max(z0, z1) + 1):
                put(s, x, y, z, b)


def walls(s, x0, y0, z0, x1, y1, z1, b):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(s, x, y, z0, b)
            put(s, x, y, z1, b)
        for z in range(z0, z1 + 1):
            put(s, x0, y, z, b)
            put(s, x1, y, z, b)


def timber_walls(s, x0, y0, z0, x1, y1, z1, log, infill, beam=None, every=4):
    """Timber-frame box walls: vertical posts at corners and every `every` blocks,
    horizontal beams on bottom and top rows, plaster/plank infill between."""
    beam = beam or log
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            for z in (z0, z1):
                if y in (y0, y1):
                    put(s, x, y, z, f"{beam}[axis=x]")
                elif x in (x0, x1) or (x - x0) % every == 0:
                    put(s, x, y, z, f"{log}[axis=y]")
                else:
                    put(s, x, y, z, infill)
        for z in range(z0 + 1, z1):
            for x in (x0, x1):
                if y in (y0, y1):
                    put(s, x, y, z, f"{beam}[axis=z]")
                elif (z - z0) % every == 0:
                    put(s, x, y, z, f"{log}[axis=y]")
                else:
                    put(s, x, y, z, infill)


def gable_roof(s, x0, z0, x1, z1, y, stair, ridge="x", overhang=1, gable=None, slab=None,
               underside=None, ends=True, steep=False, solid=None):
    """Pitched roof over the footprint x0..x1, z0..z1 starting at height y.
    ridge='x' means the ridge runs east-west (slopes face north/south)."""
    if ridge == "x":
        a0, a1 = z0 - overhang, z1 + overhang
        b0, b1 = x0 - overhang, x1 + overhang
    else:
        a0, a1 = x0 - overhang, x1 + overhang
        b0, b1 = z0 - overhang, z1 + overhang
    solid = solid or full_block_of(stair)
    i = 0
    while a0 + i <= a1 - i:
        lo, hi = a0 + i, a1 - i
        yy = y + (2 * i + 1 if steep else i)
        if steep and lo < hi:
            # lower course of a steep (2:1) roof is solid blocks
            for b in range(b0, b1 + 1):
                for c in (lo, hi):
                    s.set(*((b, yy - 1, c) if ridge == "x" else (c, yy - 1, b)), solid)
            if gable and ends:
                for c in range(lo + 1, hi):
                    for e in ((x0, x1) if ridge == "x" else (z0, z1)):
                        put(s, *((e, yy - 1, c) if ridge == "x" else (c, yy - 1, e)), gable)
        for b in range(b0, b1 + 1):
            if lo == hi:
                blk = slab or stair.replace("_stairs", "_slab")
                pt = (b, yy, lo) if ridge == "x" else (lo, yy, b)
                s.set(*pt, f"{blk}[type=bottom]" if "slab" in blk else blk)
                continue
            if ridge == "x":
                s.set(b, yy, lo, f"{stair}[facing=south]")
                s.set(b, yy, hi, f"{stair}[facing=north]")
                if underside and i > 0 and lo + 1 < hi:
                    s.set(b, yy - 1, lo, underside)
                    s.set(b, yy - 1, hi, underside)
            else:
                s.set(lo, yy, b, f"{stair}[facing=east]")
                s.set(hi, yy, b, f"{stair}[facing=west]")
                if underside and i > 0 and lo + 1 < hi:
                    s.set(lo, yy - 1, b, underside)
                    s.set(hi, yy - 1, b, underside)
        # gable triangle fill at both ends (inside the overhang)
        if gable and ends:
            for c in range(lo + 1, hi):
                if ridge == "x":
                    for gx in (x0, x1):
                        put(s, gx, yy, c, gable)
                else:
                    for gz in (z0, z1):
                        put(s, c, yy, gz, gable)
        i += 1
        if lo == hi:
            break
    return yy + 1


def hip_roof(s, x0, z0, x1, z1, y, stair, overhang=1, top=None):
    """Pyramid/hip roof shrinking on all four sides."""
    x0, z0, x1, z1 = x0 - overhang, z0 - overhang, x1 + overhang, z1 + overhang
    yy = y
    while x0 <= x1 and z0 <= z1:
        if x0 == x1 or z0 == z1:
            for x in range(x0, x1 + 1):
                for z in range(z0, z1 + 1):
                    s.set(x, yy, z, top or stair.replace("_stairs", "_slab"))
            break
        for x in range(x0, x1 + 1):
            s.set(x, yy, z0, f"{stair}[facing=south]")
            s.set(x, yy, z1, f"{stair}[facing=north]")
        for z in range(z0 + 1, z1):
            s.set(x0, yy, z, f"{stair}[facing=east]")
            s.set(x1, yy, z, f"{stair}[facing=west]")
        x0, z0, x1, z1 = x0 + 1, z0 + 1, x1 - 1, z1 - 1
        yy += 1
    return yy


def spire(s, cx, cz, r, y, stair, solid, height_per_ring=2, tip=None):
    """Steep square spire: each ring is `height_per_ring` tall."""
    yy = y
    while r >= 0:
        for h in range(height_per_ring):
            for d in range(-r, r + 1):
                if h == height_per_ring - 1:
                    s.set(cx + d, yy, cz - r, f"{stair}[facing=south]")
                    s.set(cx + d, yy, cz + r, f"{stair}[facing=north]")
                    s.set(cx - r, yy, cz + d, f"{stair}[facing=east]")
                    s.set(cx + r, yy, cz + d, f"{stair}[facing=west]")
                else:
                    for e in (-r, r):
                        s.set(cx + d, yy, cz + e, solid)
                        s.set(cx + e, yy, cz + d, solid)
            if h == height_per_ring - 1 and r > 0:
                for dx in range(-r + 1, r):
                    for dz in range(-r + 1, r):
                        s.set(cx + dx, yy, cz + dz, solid)
            yy += 1
        r -= 1
    if tip:
        s.set(cx, yy - 1, cz, solid)
        for i, b in enumerate(tip):
            s.set(cx, yy + i, cz, b)
    return yy


def circle_points(r, filled=False):
    pts = []
    for dx in range(-r - 1, r + 2):
        for dz in range(-r - 1, r + 2):
            d = math.hypot(dx, dz)
            if (filled and d <= r + 0.5) or (not filled and r - 0.5 <= d <= r + 0.5):
                pts.append((dx, dz))
    return pts


def door(s, x, y, z, wood, facing, hinge="left"):
    s.set(x, y, z, f"{wood}_door[facing={facing},half=lower,hinge={hinge}]")
    s.set(x, y + 1, z, f"{wood}_door[facing={facing},half=upper,hinge={hinge}]")


def double_door(s, x, y, z, wood, facing, axis="x"):
    """Two doors side by side; (x,z) is the left one when looking out along `facing`."""
    if axis == "x":
        door(s, x, y, z, wood, facing, "left" if facing == "north" else "right")
        door(s, x + 1, y, z, wood, facing, "right" if facing == "north" else "left")
    else:
        door(s, x, y, z, wood, facing, "right" if facing == "east" else "left")
        door(s, x, y, z + 1, wood, facing, "left" if facing == "east" else "right")


def window(s, x, y, z, w, h, axis, glass="glass_pane", sill=None, shutters=None, facing="south"):
    """Window opening in a wall plane. axis='x' -> wall runs along x (faces north/south)."""
    for i in range(w):
        for j in range(h):
            px, pz = (x + i, z) if axis == "x" else (x, z + i)
            s.set(px, y + j, pz, glass)
    if sill:
        out = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}[facing]
        for i in range(w):
            px, pz = (x + i, z) if axis == "x" else (x, z + i)
            s.set(px + out[0], y - 1, pz + out[1], f"{sill}[facing={FACING_OPP[facing]},half=top]")
    if shutters:
        out = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}[facing]
        for j in range(h):
            if axis == "x":
                for px in (x - 1, x + w):
                    s.set(px + out[0], y + j, z + out[1], f"{shutters}[facing={facing},open=true,half=bottom]")
            else:
                for pz in (z - 1, z + w):
                    s.set(x + out[0], y + j, pz + out[1], f"{shutters}[facing={facing},open=true,half=bottom]")


def lamp_post(s, x, y, z, post="dark_oak_fence", height=3, lamp="lantern"):
    for i in range(height):
        s.set(x, y + i, z, post)
    s.set(x, y + height, z, lamp)


def hanging_lantern(s, x, y, z, chain=1, lamp="lantern"):
    """y is the ceiling block height; chains hang below it."""
    for i in range(1, chain + 1):
        s.set(x, y - i, z, "chain")
    s.set(x, y - chain - 1, z, f"{lamp}[hanging=true]")


def stair_flight(s, a0, a1, start, y, steps, facing, block, fill_below=None):
    """Straight flight of `steps` stairs whose tall side points `facing` (players climb toward
    `facing`). For north/south flights a0..a1 is the x range and start the first z;
    for east/west flights a0..a1 is the z range and start the first x."""
    step = {"north": -1, "south": 1, "west": -1, "east": 1}[facing]
    for i in range(steps):
        for a in range(min(a0, a1), max(a0, a1) + 1):
            if facing in ("north", "south"):
                px, pz = a, start + step * i
            else:
                px, pz = start + step * i, a
            s.set(px, y + i, pz, f"{block}[facing={facing}]")
            if fill_below:
                for yy in range(y - 1, y + i):
                    if yy >= 0:
                        s.set(px, yy, pz, fill_below)


def banner(s, x, y, z, color, facing, patterns=()):
    """Wall banner with optional patterns: [(pattern_id, color), ...] (1.21 block entity format)."""
    nbt_data = {"id": "minecraft:banner"}
    if patterns:
        nbt_data["patterns"] = [{"pattern": f"minecraft:{p}", "color": c} for p, c in patterns]
    s.set(x, y, z, f"{color}_wall_banner[facing={facing}]", nbt_data)


def awning_stall(s, x, y, z, w, d, colors, facing="south", wood="spruce", goods=()):
    """Market stall: counter at the front, posts, striped wool awning sloping to the front."""
    x1, z1 = x + w - 1, z + d - 1
    for px, pz in ((x, z), (x1, z), (x, z1), (x1, z1)):
        for yy in range(y, y + 3):
            s.set(px, yy, pz, f"{wood}_fence")
    # counter on the front edge
    front = z1 if facing == "south" else z
    for px in range(x + 1, x1):
        s.set(px, y, front, f"{wood}_planks" if (px - x) % 2 else "barrel[facing=up]")
        if goods:
            g = goods[(px - x) % len(goods)]
            if g:
                s.set(px, y + 1, front, g)
    # striped awning
    for px in range(x - 0, x1 + 1):
        c = colors[(px - x) % len(colors)]
        for pz in range(z, z1 + 1):
            s.set(px, y + 3, pz, f"{c}_wool")


def scatter(s, rng, x0, z0, x1, z1, y, blocks, chance, need_below=None, only_empty=True):
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if rng.random() < chance:
                if only_empty and s.get(x, y, z) not in (None, parse("air")):
                    continue
                if need_below and s.name_at(x, y - 1, z) not in need_below:
                    continue
                b = rng.choice(blocks)
                if b.startswith("tall:"):
                    n = b[5:]
                    s.set(x, y, z, f"{n}[half=lower]")
                    s.set(x, y + 1, z, f"{n}[half=upper]")
                else:
                    s.set(x, y, z, b)


def new_rng(name):
    return random.Random(f"livingworld:{name}")
