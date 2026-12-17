"""Higher-level building kit shared by several landmarks (cottages, fields, palisades, wheels)."""
from .shapes import (door, double_door, fill, gable_roof, hanging_lantern, put, timber_walls, window,
                     circle_points)


def cottage(s, x0, y, z0, x1, z1, wall_h=4, log="spruce_log", infill="mushroom_stem", base="cobblestone",
            roof="spruce_stairs", ridge="x", door_side="south", door_wood="spruce", floor="spruce_planks",
            upper_infill=None, steep=False, lamp=True, chimney=None):
    """Timber-framed house on a 1-block stone footing; returns roof top height."""
    fill(s, x0, y, z0, x1, y, z1, base)
    fill(s, x0 + 1, y, z0 + 1, x1 - 1, y, z1 - 1, floor)
    top = y + wall_h
    timber_walls(s, x0, y + 1, z0, x1, top, z1, log, infill, beam=f"stripped_{log}")
    if upper_infill:
        timber_walls(s, x0, top + 1, z0, x1, top + 3, z1, log, upper_infill, beam=f"stripped_{log}")
        top += 3
    fill(s, x0 + 1, y + 1, z0 + 1, x1 - 1, top - 1, z1 - 1, "air")
    fill(s, x0 + 1, top, z0 + 1, x1 - 1, top, z1 - 1, "air")
    gable = upper_infill or infill
    rtop = gable_roof(s, x0, z0, x1, z1, top + 1, roof, ridge=ridge, overhang=1, gable=gable, steep=steep)
    # door in the middle of the chosen side
    if door_side in ("south", "north"):
        dz = z1 if door_side == "south" else z0
        dx = (x0 + x1) // 2
        door(s, dx, y + 1, dz, door_wood, door_side)
        out = 1 if door_side == "south" else -1
        if s.get(dx, y, dz + out) is None:
            s.set(dx, y, dz + out, f"{base}")
        for wx in range(x0 + 2, x1 - 1, 3):
            if abs(wx - dx) > 1 and wx + 1 < x1:
                window(s, wx, y + 2, z1, 1, 2, "x")
                window(s, wx, y + 2, z0, 1, 2, "x")
        if lamp:
            s.set(dx - 1, y + 3, dz + out, f"{door_wood}_trapdoor[facing={door_side},half=top]")
    else:
        dx = x1 if door_side == "east" else x0
        dz = (z0 + z1) // 2
        door(s, dx, y + 1, dz, door_wood, door_side)
        for wz in range(z0 + 2, z1 - 1, 3):
            if abs(wz - dz) > 1 and wz + 1 < z1:
                window(s, x0, y + 2, wz, 1, 2, "z")
                window(s, x1, y + 2, wz, 1, 2, "z")
    for wz in range(z0 + 2, z1 - 1, 3):
        if door_side in ("south", "north"):
            window(s, x0, y + 2, wz, 1, 2, "z")
            window(s, x1, y + 2, wz, 1, 2, "z")
    hanging_lantern(s, (x0 + x1) // 2, top, (z0 + z1) // 2, chain=0)
    if chimney:
        cx, cz = chimney
        for yy in range(y + 1, rtop + 2):
            s.set(cx, yy, cz, "cobblestone" if yy < rtop + 1 else "stone_brick_wall")
        s.set(cx, rtop, cz, "campfire[lit=true]")
    return rtop


def crop_field(s, rng, x0, z0, x1, z1, y, crop, channel_every=5, axis="x"):
    """Farmland rows with irrigation channels every `channel_every` rows; crops planted on y+1."""
    ages = {"wheat": 7, "carrots": 7, "potatoes": 7, "beetroots": 3}
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            row = (z - z0) if axis == "x" else (x - x0)
            if row % channel_every == channel_every // 2:
                s.set(x, y, z, "water")
            else:
                s.set(x, y, z, "farmland[moisture=7]")
                c = crop if isinstance(crop, str) else crop[(row // channel_every) % len(crop)]
                age = ages.get(c, 7)
                a = age if rng.random() < 0.8 else max(0, age - rng.randint(1, 3))
                s.set(x, y + 1, z, f"{c}[age={a}]")


def palisade(s, rng, points, y, height=5, log="spruce_log"):
    """Log wall along a polyline of (x, z) points (axis-aligned segments), pointed tops."""
    for (ax, az), (bx, bz) in zip(points, points[1:]):
        for x in range(min(ax, bx), max(ax, bx) + 1):
            for z in range(min(az, bz), max(az, bz) + 1):
                h = height + (1 if rng.random() < 0.4 else 0)
                for yy in range(y, y + h):
                    s.set(x, yy, z, f"{log}[axis=y]")
                s.set(x, y + h, z, "spruce_fence")


def watchtower(s, x0, y, z0, size=5, height=10, log="spruce_log", roof="spruce_stairs", flag=None):
    x1, z1 = x0 + size - 1, z0 + size - 1
    for yy in range(y, y + height):
        for x, z in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
            s.set(x, yy, z, f"{log}[axis=y]")
    fill(s, x0, y + height, z0, x1, y + height, z1, "spruce_planks")
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if x in (x0, x1) or z in (z0, z1):
                if not (x in (x0, x1) and z in (z0, z1)):
                    s.set(x, y + height + 1, z, "spruce_fence")
                else:
                    s.set(x, y + height + 1, z, f"{log}[axis=y]")
                    s.set(x, y + height + 2, z, f"{log}[axis=y]")
    from .shapes import hip_roof
    top = hip_roof(s, x0, z0, x1, z1, y + height + 3, roof, overhang=1)
    if flag:
        for i in range(3):
            s.set(x0 + size // 2, top + i, z0 + size // 2, "spruce_fence")
        s.set(x0 + size // 2, top + 3, z0 + size // 2, f"{flag}_banner[rotation=4]")
    return top


def waterwheel(s, cx, cy, cz, r, plane="yz", wood="spruce"):
    """Wheel standing in the y-z plane (axle along x) or x-y plane (axle along z)."""
    for dx, dz in circle_points(r):
        a, b = dx, dz
        p = (cx, cy + b, cz + a) if plane == "yz" else (cx + a, cy + b, cz)
        s.set(*p, f"stripped_{wood}_log")
    for dx, dz in circle_points(r - 1):
        p = (cx, cy + dz, cz + dx) if plane == "yz" else (cx + dx, cy + dz, cz)
        s.set(*p, f"{wood}_trapdoor[open=true,facing={'east' if plane == 'yz' else 'south'}]")
    for i in range(-r + 1, r):
        for p in ((cx, cy + i, cz), (cx, cy, cz + i)) if plane == "yz" else ((cx + i, cy, cz), (cx, cy + i, cz)):
            s.set(*p, f"{wood}_planks")
    # axle
    axle = "x" if plane == "yz" else "z"
    for k in (-1, 1):
        p = (cx + k, cy, cz) if plane == "yz" else (cx, cy, cz + k)
        s.set(*p, f"stripped_dark_oak_log[axis={axle}]")


# ---------------------------------------------------------------- terrain and industry helpers
def value_noise(rng, w, h, cell=8):
    """Smooth 2D value noise in [0,1], size w x h."""
    import math as _m
    gw, gh = w // cell + 2, h // cell + 2
    grid = [[rng.random() for _ in range(gh)] for _ in range(gw)]

    def at(x, z):
        gx, gz = x / cell, z / cell
        x0, z0 = int(gx), int(gz)
        fx, fz = gx - x0, gz - z0
        fx, fz = fx * fx * (3 - 2 * fx), fz * fz * (3 - 2 * fz)
        a = grid[x0][z0] * (1 - fx) + grid[x0 + 1][z0] * fx
        b = grid[x0][z0 + 1] * (1 - fx) + grid[x0 + 1][z0 + 1] * fx
        return a * (1 - fz) + b * fz
    return at


def rock_mass(s, rng, x0, z0, x1, z1, height, base=0, pal=None, top=None, ores=None, ore_chance=0.0,
              only_empty=True):
    """Fill columns up to height(x, z) with rock. `pal` is a Palette or block; `top` caps surfaces."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            h = int(height(x, z))
            for y in range(base, min(h, s.sy)):
                if only_empty and s.get(x, y, z) is not None:
                    continue
                b = pal
                if ores and rng.random() < ore_chance:
                    b = rng.choice(ores)
                put(s, x, y, z, b)
            if top and h - 1 >= base and h - 1 < s.sy and (not only_empty or s.name_at(x, h - 1, z) not in (None,)):
                if rng.random() < 0.85:
                    s.set(x, h - 1, z, top)


def gear(s, cx, cy, cz, r, plane="xy", rim="stripped_spruce_log", spoke="spruce_planks", hub="iron_block",
         teeth=True):
    """Big decorative gear. plane 'xy' = faces south/north, 'yz' = faces east/west."""
    def p(a, b):
        return (cx + a, cy + b, cz) if plane == "xy" else (cx, cy + b, cz + a)
    for a, b in circle_points(r):
        s.set(*p(a, b), rim)
    if teeth:
        for a, b in circle_points(r + 1):
            if (a * 7 + b * 3) % 3 == 0:
                s.set(*p(a, b), rim)
    for i in range(-r + 1, r):
        s.set(*p(i, 0), spoke)
        s.set(*p(0, i), spoke)
    s.set(*p(0, 0), hub)


def crane(s, x, y, z, height=14, jib=9, facing="east", load="barrel[facing=up]", log="spruce_log"):
    """Timber tower crane: lattice mast, jib toward `facing`, hanging chain and load."""
    dx, dz = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}[facing]
    for yy in range(y, y + height):
        for ox, oz in ((0, 0), (1, 0), (0, 1), (1, 1)):
            s.set(x + ox, yy, z + oz, f"{log}[axis=y]" if (ox + oz) % 2 == 0 or yy % 3 == 0 else "air")
    for ox, oz in ((0, 0), (1, 0), (0, 1), (1, 1)):
        for yy in range(y, y + height):
            if (ox, oz) in ((0, 0), (1, 1)):
                s.set(x + ox, yy, z + oz, f"{log}[axis=y]")
            elif yy % 3 == 0:
                s.set(x + ox, yy, z + oz, "spruce_planks")
    top = y + height
    axis = "x" if dx else "z"
    for i in range(-3, jib + 1):
        s.set(x + dx * i, top, z + dz * i, f"stripped_{log}[axis={axis}]")
        if i > 0 and i % 2 == 0:
            s.set(x + dx * i, top + 1, z + dz * i, "spruce_fence")
    s.set(x - dx * 3, top - 1, z - dz * 3, "cobblestone")  # counterweight
    s.set(x - dx * 3, top - 2, z - dz * 3, "cobblestone")
    s.set(x, top + 1, z, f"{log}[axis=y]")
    s.set(x, top + 2, z, "lantern")
    hx, hz = x + dx * jib, z + dz * jib
    for yy in range(top - 5, top):
        s.set(hx, yy, hz, "chain")
    s.set(hx, top - 6, hz, load)


def tunnel_arch(s, x0, x1, z, y, height, depth, frame="stripped_spruce_log", stone=None):
    """Timber-framed tunnel mouth from x0..x1, going north (-z) `depth` blocks into rock."""
    for d in range(depth):
        zz = z - d
        for x in range(x0, x1 + 1):
            for yy in range(y, y + height):
                s.set(x, yy, zz, "air")
        if d % 4 == 0:
            for yy in range(y, y + height):
                s.set(x0, yy, zz, f"{frame}[axis=y]")
                s.set(x1, yy, zz, f"{frame}[axis=y]")
            for x in range(x0, x1 + 1):
                s.set(x, y + height, zz, f"{frame}[axis=x]")
            s.set(x0 + 1, y + height - 1, zz, "spruce_stairs[facing=west,half=top]")
            s.set(x1 - 1, y + height - 1, zz, "spruce_stairs[facing=east,half=top]")
            s.set((x0 + x1) // 2, y + height - 1, zz, "lantern[hanging=true]")


def trestle(s, x0, x1, z, y, axis="x", ground=0, every=4, log="spruce_log", deck="spruce_planks", rail=True):
    """Timber trestle bridge carrying a deck (and rails) at height y along x (or z)."""
    for a in range(x0, x1 + 1):
        p = (a, y, z) if axis == "x" else (z, y, a)
        q = (a, y, z + 1) if axis == "x" else (z + 1, y, a)
        s.set(*p, deck)
        s.set(*q, deck)
        if rail:
            s.set(p[0], y + 1, p[2], f"rail[shape={'east_west' if axis == 'x' else 'north_south'}]")
        side = (a, y + 1, z + 2) if axis == "x" else (z + 2, y + 1, a)
        side2 = (a, y + 1, z - 1) if axis == "x" else (z - 1, y + 1, a)
        s.set(*side, "spruce_fence")
        s.set(*side2, "spruce_fence")
        if (a - x0) % every == 0:
            for yy in range(ground, y):
                for k in (0, 1):
                    pp = (a, yy, z + k) if axis == "x" else (z + k, yy, a)
                    s.set(*pp, f"{log}[axis=y]")


def tree(s, rng, x, y, z, kind="spruce", h=None):
    h = h or rng.randint(6, 10)
    leaves = f"{kind}_leaves[persistent=true]"
    for yy in range(y, y + h):
        s.set(x, yy, z, f"{kind}_log[axis=y]")
    if kind == "spruce":
        for i, yy in enumerate(range(y + h, y + 2, -1)):
            r = min(3, i // 2 + (i % 2))
            for dx in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    if abs(dx) + abs(dz) <= r and s.get(x + dx, yy, z + dz) is None:
                        s.set(x + dx, yy, z + dz, leaves)
        s.set(x, y + h, z, leaves)
        s.set(x, y + h + 1, z, leaves)
    else:
        for yy in range(y + h - 3, y + h + 1):
            r = 2 if yy < y + h else 1
            for dx in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    if abs(dx) + abs(dz) <= r + 1 and s.get(x + dx, yy, z + dz) is None:
                        s.set(x + dx, yy, z + dz, leaves)


def ore_cart(s, x, y, z, ore="raw_iron_block", axis="x"):
    """Rail with a loaded 'cart' stand-in (barrel-like box of ore) - real minecarts are entities."""
    s.set(x, y, z, f"rail[shape={'east_west' if axis == 'x' else 'north_south'}]")
    s.set(x, y + 1, z, ore)
    s.set(x, y, z, "spruce_slab[type=bottom]")


def lava_pool(s, x0, z0, x1, z1, y, rim="blackstone"):
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            s.set(x, y, z, "lava")
            s.set(x, y - 1, z, rim)
