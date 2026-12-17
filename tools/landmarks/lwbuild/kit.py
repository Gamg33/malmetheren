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


# ---------------------------------------------------------------- nature / ruins helpers
def leaf_blob(s, rng, cx, cy, cz, r, leaves, vines=0.0, ry=None):
    ry = ry or max(2, r * 2 // 3)
    for dx in range(-r, r + 1):
        for dz in range(-r, r + 1):
            for dy in range(-ry, ry + 1):
                d = (dx / r) ** 2 + (dz / r) ** 2 + (dy / ry) ** 2
                if d <= 1 - rng.random() * 0.25 and s.get(cx + dx, cy + dy, cz + dz) is None:
                    if s.inside(cx + dx, cy + dy, cz + dz):
                        s.set(cx + dx, cy + dy, cz + dz, leaves)
    if vines:
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if rng.random() < vines:
                    # find leaf bottom
                    for dy in range(-ry, ry + 1):
                        p = (cx + dx, cy + dy, cz + dz)
                        if s.get(*p) is not None and s.name_at(*p).endswith("leaves"):
                            n = rng.randint(1, 5)
                            for k in range(1, n + 1):
                                q = (p[0], p[1] - k, p[2])
                                if not (s.inside(*q) and s.get(*q) is None):
                                    break
                                berries = "true" if rng.random() < 0.2 else "false"
                                last = k == n or not s.inside(q[0], q[1] - 1, q[2]) or s.get(q[0], q[1] - 1, q[2])
                                s.set(*q, f"cave_vines[berries={berries}]" if last else
                                      f"cave_vines_plant[berries={berries}]")
                            break


def giant_tree(s, rng, cx, y0, cz, r=4, h=28, log="dark_oak_log", wood="dark_oak_wood",
               leaves="oak_leaves[persistent=true]", canopy=10, vines=0.15, hollow_door=None):
    """Huge tree: tapered round trunk, radiating roots, branches and a layered canopy.
    hollow_door=(facing) carves an entrance chamber in the trunk base."""
    import math as _m
    for y in range(y0, y0 + h):
        rr = r - (y - y0) * r / (h * 1.4)
        for dx in range(-r - 1, r + 2):
            for dz in range(-r - 1, r + 2):
                if dx * dx + dz * dz <= rr * rr + 0.5:
                    s.set(cx + dx, y, cz + dz, wood)
    # roots
    for k in range(8):
        a = k * _m.pi / 4 + rng.uniform(-0.2, 0.2)
        L = r + rng.randint(4, 8)
        for i in range(r - 1, L):
            x = int(round(cx + _m.cos(a) * i))
            z = int(round(cz + _m.sin(a) * i))
            yy = y0 + max(0, (L - i) // 3)
            for y in range(y0 - 1, yy + 1):
                if s.inside(x, y, z):
                    s.set(x, y, z, wood)
    # branches and canopy
    top = y0 + h
    leaf_blob(s, rng, cx, top + 2, cz, canopy, leaves, vines=vines, ry=canopy // 2)
    for k in range(5):
        a = k * 2 * _m.pi / 5 + rng.uniform(-0.3, 0.3)
        L = canopy - 2
        by = top - rng.randint(2, 8)
        for i in range(L):
            x = int(round(cx + _m.cos(a) * i))
            z = int(round(cz + _m.sin(a) * i))
            y = by + i // 2
            if s.inside(x, y, z):
                s.set(x, y, z, wood)
        ex = int(round(cx + _m.cos(a) * L))
        ez = int(round(cz + _m.sin(a) * L))
        leaf_blob(s, rng, ex, by + L // 2 + 1, ez, max(4, canopy // 2), leaves, vines=vines, ry=3)
    if hollow_door:
        dx, dz = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}[hollow_door]
        for y in range(y0, y0 + 6):
            for ox in range(-(r - 2), r - 1):
                for oz in range(-(r - 2), r - 1):
                    s.set(cx + ox, y, cz + oz, "air")
        for i in range(r - 2, r + 2):
            for w in (-1, 0, 1):
                for y in range(y0, y0 + 4 - (1 if abs(w) == 1 else 0)):
                    x = cx + dx * i + (w if dz else 0)
                    z = cz + dz * i + (w if dx else 0)
                    s.set(x, y, z, "air")
        s.set(cx, y0 + 5, cz, "lantern[hanging=true]")
    return top


def arch_wall(s, x0, x1, y, z, h, block, opening=True, axis="x", depth=1):
    """Wall from x0..x1 (or along z if axis='z') with a round-headed arch opening in the middle."""
    import math as _m
    w = x1 - x0
    c = (x0 + x1) / 2
    half = max(1, (w - 2) / 2)
    for a in range(x0, x1 + 1):
        for yy in range(y, y + h):
            inside = False
            if opening:
                dx = abs(a - c)
                spring = y + h - 1 - half
                if dx <= half - 0.5:
                    if yy < spring or (yy - spring) ** 2 + dx * dx <= (half) ** 2:
                        inside = True
            for d in range(depth):
                p = (a, yy, z + d) if axis == "x" else (z + d, yy, a)
                if inside:
                    s.set(*p, "air")
                else:
                    put(s, *p, block)


def knight_statue(s, x, y, z, facing="south", stone="stone_bricks", moss="mossy_stone_bricks",
                  sword="iron_block"):
    """Kneeling knight resting both hands on a planted sword (about 7 wide, 11 tall)."""
    f = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}[facing]
    side = (f[1], f[0])  # perpendicular

    def P(a, up, fw):  # a = sideways, fw = forward
        return (x + side[0] * a + f[0] * fw, y + up, z + side[1] * a + f[1] * fw)
    # kneeling legs: one knee forward, one foot back
    for up in range(0, 3):
        for a in (-2, -1):
            s.set(*P(a, up, -1), moss if up == 0 else stone)
    for a in (1, 2):
        for fw in (0, 1, 2):
            s.set(*P(a, 0, fw), stone)
        s.set(*P(a, 1, 1), stone)
        s.set(*P(a, 2, 0), stone)
    # torso
    for up in range(3, 7):
        for a in range(-2, 3):
            for fw in (-1, 0):
                s.set(*P(a, up, fw), moss if (a + up) % 4 == 0 else stone)
    # pauldrons and arms reaching forward to the hilt
    for a in (-3, 3):
        s.set(*P(a, 6, 0), "polished_andesite")
        s.set(*P(a, 5, 0), stone)
        s.set(*P(a, 5, 1), stone)
    for a in (-2, -1, 1, 2):
        s.set(*P(a, 5, 2), stone)
    # head (helmet) with visor slit
    for up in (7, 8, 9):
        for a in (-1, 0, 1):
            for fw in (-1, 0):
                s.set(*P(a, up, fw), "polished_andesite")
    s.set(*P(0, 8, 0), "polished_blackstone")
    s.set(*P(0, 10, -1), "polished_andesite_slab[type=bottom]")
    # sword planted in front
    for up in range(0, 5):
        s.set(*P(0, up, 3), sword)
    for a in (-1, 0, 1):
        s.set(*P(a, 5, 3), "gold_block")
    s.set(*P(0, 6, 3), "stripped_dark_oak_log[axis=y]")


def stone_bridge(s, x0, x1, z, y_deck, width, axis, block, water_y, arches=2, rail="stone_brick_wall"):
    """Arched stone bridge along `axis` from x0..x1 (or z), deck at y_deck, `width` wide starting at z."""
    L = x1 - x0 + 1
    span = L // arches
    for a in range(x0, x1 + 1):
        k = (a - x0) % span
        c = span / 2
        rr = span / 2 - 1.5
        for w in range(width):
            for yy in range(water_y - 2, y_deck + 1):
                dx = abs(k - c + 0.5)
                arch_top = water_y + max(0.0, rr * rr - dx * dx) ** 0.5
                hollow = dx < rr and yy <= arch_top and yy >= water_y - 2 and w not in ()
                p = (a, yy, z + w) if axis == "x" else (z + w, yy, a)
                if hollow and yy < y_deck - 0:
                    if s.get(*p) is None or s.name_at(*p) not in ("water",):
                        s.set(*p, "air" if yy > water_y else "water")
                else:
                    put(s, *p, block)
        for w in (-1, width):
            p = (a, y_deck + 1, z + w) if axis == "x" else (z + w, y_deck + 1, a)
            s.set(*p, rail)
            p2 = (a, y_deck, z + w) if axis == "x" else (z + w, y_deck, a)
            put(s, *p2, block)


# ---------------------------------------------------------------- sky / aviation helpers
def floating_island(s, rng, cx, cz, top, r, depth, rock=None, soil="dirt", grass="grass_block", noise=None):
    """Island with a flat grassy top at y=top-1 and a tapering rocky underside `depth` deep."""
    import math as _m
    for dx in range(-r - 2, r + 3):
        for dz in range(-r - 2, r + 3):
            d = _m.hypot(dx, dz)
            jitter = (noise(cx + dx, cz + dz) - 0.5) * 3 if noise else rng.uniform(-0.6, 0.6)
            rr = r + jitter
            if d > rr:
                continue
            frac = d / max(rr, 1)
            hole = int(depth * (1 - frac ** 1.6)) + 1
            for k in range(hole):
                y = top - 1 - k
                if not s.inside(cx + dx, y, cz + dz):
                    continue
                if k == 0:
                    b = grass
                elif k < 3:
                    b = soil
                else:
                    b = rock
                put(s, cx + dx, y, cz + dz, b)


def ellipsoid(s, cx, cy, cz, rx, ry, rz, block, hollow=False, shell=1.0):
    for dx in range(-rx, rx + 1):
        for dy in range(-ry, ry + 1):
            for dz in range(-rz, rz + 1):
                d = (dx / rx) ** 2 + (dy / ry) ** 2 + (dz / rz) ** 2
                if d <= 1:
                    if hollow:
                        inner = (dx / max(rx - shell, 1)) ** 2 + (dy / max(ry - shell, 1)) ** 2 + \
                                (dz / max(rz - shell, 1)) ** 2
                        if inner <= 1:
                            continue
                    if s.inside(cx + dx, cy + dy, cz + dz):
                        put(s, cx + dx, cy + dy, cz + dz, block)


def dome(s, cx, cy, cz, r, block, slit=None):
    """Hemisphere shell; slit=('x' or 'z', width, block) cuts an observatory slot."""
    for dx in range(-r, r + 1):
        for dy in range(0, r + 1):
            for dz in range(-r, r + 1):
                d = (dx * dx + dy * dy + dz * dz) ** 0.5
                if r - 1 <= d <= r + 0.3:
                    b = block
                    if slit and abs(dx if slit[0] == "x" else dz) <= slit[1] // 2 and (dz if slit[0] == "x" else dx) >= 0:
                        b = slit[2]
                    put(s, cx + dx, cy + dy, cz + dz, b)


def rope_bridge(s, a, b, deck="spruce_slab[type=bottom]", rope="spruce_fence", sag=2):
    """Plank bridge with fence railings between points a=(x,y,z) and b=(x,y,z), sagging in the middle."""
    import math as _m
    (x0, y0, z0), (x1, y1, z1) = a, b
    n = max(abs(x1 - x0), abs(z1 - z0))
    if n == 0:
        return
    for i in range(n + 1):
        t = i / n
        x = round(x0 + (x1 - x0) * t)
        z = round(z0 + (z1 - z0) * t)
        y = round(y0 + (y1 - y0) * t - sag * _m.sin(_m.pi * t))
        horiz = abs(x1 - x0) >= abs(z1 - z0)
        for w in (0, 1):
            px, pz = (x, z + w) if horiz else (x + w, z)
            s.set(px, y, pz, deck)
        for w in (-1, 2):
            px, pz = (x, z + w) if horiz else (x + w, z)
            s.set(px, y + 1, pz, rope if i % 4 else "spruce_log[axis=y]")


# ---------------------------------------------------------------- fortification helpers
def curtain_wall(s, a, b, y, h, block, thick=3, walk="stone_bricks", crenel=None, inner_side=None):
    """Thick wall between a=(x,z) and b=(x,z) (axis aligned), with a wall-walk and crenellations."""
    (ax, az), (bx, bz) = a, b
    crenel = crenel or block
    horiz = az == bz
    for i in range(min(ax, bx) if horiz else min(az, bz), (max(ax, bx) if horiz else max(az, bz)) + 1):
        for t in range(thick):
            x, z = (i, az + t) if horiz else (ax + t, i)
            for yy in range(y, y + h):
                put(s, x, yy, z, block)
            if t not in (0, thick - 1):
                put(s, x, y + h - 1, z, walk)
        for t in (0, thick - 1):
            x, z = (i, az + t) if horiz else (ax + t, i)
            if i % 2 == 0:
                put(s, x, y + h, z, crenel)


def square_tower(s, x0, z0, size, y, h, block, roof=None, roof_block=None, crenel=None, floors=(), window=None):
    x1, z1 = x0 + size - 1, z0 + size - 1
    for yy in range(y, y + h):
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                if x in (x0, x1) or z in (z0, z1):
                    put(s, x, yy, z, block)
                else:
                    s.set(x, yy, z, "air")
    for fy in floors:
        for x in range(x0 + 1, x1):
            for z in range(z0 + 1, z1):
                s.set(x, fy, z, "spruce_planks")
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if not (x in (x0, x1) or z in (z0, z1)):
                s.set(x, y + h - 1, z, "stone_bricks")
    if crenel:
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                if (x in (x0, x1) or z in (z0, z1)) and (x + z) % 2 == 0:
                    put(s, x, y + h, z, crenel)
    if roof:
        from .shapes import spire
        spire(s, (x0 + x1) // 2, (z0 + z1) // 2, size // 2, y + h, roof, roof_block, height_per_ring=2)
    if window:
        for yy in range(y + 3, y + h - 2, 5):
            for x, z in (((x0 + x1) // 2, z1), ((x0 + x1) // 2, z0), (x0, (z0 + z1) // 2), (x1, (z0 + z1) // 2)):
                s.set(x, yy, z, window)
                s.set(x, yy + 1, z, window)


def brazier(s, x, y, z, base="polished_blackstone_bricks", fire="campfire[lit=true]"):
    s.set(x, y, z, base)
    s.set(x, y + 1, z, "polished_blackstone_wall")
    s.set(x, y + 2, z, fire)


def cannon(s, x, y, z, facing="south", barrel="polished_blackstone", wood="spruce"):
    """Vanilla stand-in for a manual cannon: wheeled carriage and a 4-long barrel."""
    d = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}[facing]
    side = (d[1], d[0])
    for k in (-1, 1):
        s.set(x + side[0] * k, y, z + side[1] * k, "grindstone[face=wall,facing=" +
              {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}[(side[0] * k, side[1] * k)] + "]")
    s.set(x, y, z, f"{wood}_planks")
    s.set(x - d[0], y, z - d[1], f"{wood}_slab[type=bottom]")
    for i in range(0, 4):
        s.set(x + d[0] * i, y + 1, z + d[1] * i, barrel if i < 3 else "coal_block")
    s.set(x - d[0], y + 1, z - d[1], "iron_block")
