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
