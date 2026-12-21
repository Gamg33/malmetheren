"""Starlight Cinema - a picture house for the starter area (not an atlas landmark).

Vanilla shell of a cinema: stage and white screen wall at the north end, nine tiers of seats rising
to the south, a projection gallery above the ground-floor lobby, and a marquee over the south entrance.
The screen itself is a WaterFrames projector that `livingworld:theater/projector` places after the
template (it is a modded block, so it is not part of this vanilla template). See docs/THEATER.md.

Coordinates: x east, y up, z south. Origin is the north-west corner; y=0 is the foundation layer that
replaces the ground block, so place it one block below the ground you stand on.
"""
from lwbuild.shapes import Palette, banner, double_door, fill, gable_roof, hanging_lantern, new_rng, put, walls
from lwbuild.structure import Structure

META = {
    "id": "starlight_cinema",
    "concept": "-",
    "name": "Starlight Cinema",
    "region": "starter area",
    "role": "Social hub: watch YouTube videos together",
    "footprint": [25, 36],
}
PREVIEW_CUT = 14
EXTRA_VIEWS = {"interior": {"scale": 14, "clip": lambda x, y, z: y >= 15 or x >= 13}}

W, D = 25, 36           # footprint; the front wall is at z=33, the marquee stands out to z=35
FRONT = 33
CEIL = 16                # ceiling slab layer
SCREEN_X = (4, 20)       # white screen blocks (17 wide)
SCREEN_Y = (4, 12)       # 9 high
ROWS = 9
FIRST_ROW_Z = 8
BOOTH_Y = 7              # floor block of the projection gallery (players stand at y=8)
BOOTH_Z = 27             # front edge of the gallery, above the lobby

# Where livingworld:theater/projector puts the WaterFrames projector, relative to the origin.
# It projects north; a 17 x 9 picture centred on the block lands just in front of the screen face (z=2).
# WaterFrames 3 (DisplayCaps.PROJECTOR growSize) draws a north-facing projection 0.999 further than its box:
# picture plane z = PROJECTOR.z + 1 - distance - 0.999. Aim for 2.1.
PROJECTOR = (12, BOOTH_Y + 1, BOOTH_Z)
PROJECTOR_GROW = 0.999
PROJECTION_DISTANCE = round(PROJECTOR[2] + 1 - 2.1 - PROJECTOR_GROW, 1)  # 24.9


def row_floor(r):
    """Floor block height of seat row r (the front two rows sit on the ground floor)."""
    return max(0, r - 1)


def sign(text_lines, glowing=True, color="yellow"):
    msgs = [f'"{t}"' for t in text_lines] + ['""'] * (4 - len(text_lines))
    return {"id": "minecraft:sign", "is_waxed": 1,
            "front_text": {"messages": msgs, "color": color, "has_glowing_text": 1 if glowing else 0},
            "back_text": {"messages": ['""'] * 4, "color": "black", "has_glowing_text": 0}}


def build():
    from lwbuild import nbt
    s = Structure(META["id"], (W, CEIL + 14, D))
    rng = new_rng(META["id"])
    wall = Palette(rng, [("deepslate_bricks", 8), ("cracked_deepslate_bricks", 1), ("polished_deepslate", 2)])
    found = Palette(rng, [("polished_andesite", 3), ("stone_bricks", 2), ("andesite", 1)])

    # foundation, explicit air inside so placing it clears terrain
    for x in range(W):
        for z in range(FRONT + 1):
            put(s, x, 0, z, found)
    s.clear(1, 1, 1, W - 2, CEIL - 1, FRONT - 1)

    # shell with dark oak pilasters
    walls(s, 0, 1, 0, W - 1, CEIL, FRONT, wall)
    for z in range(0, FRONT + 1, 4):
        for x in (0, W - 1):
            for y in range(1, CEIL + 1):
                s.set(x, y, z, "dark_oak_log[axis=y]")
    for x in (0, 6, 12, 18, W - 1):
        for y in range(1, CEIL + 1):
            s.set(x, y, FRONT, "dark_oak_log[axis=y]")
    for x in range(W):  # gold string course, outside
        for z in (0, FRONT):
            s.set(x, 7, z, "stripped_dark_oak_log[axis=x]")
    for z in range(FRONT + 1):
        for x in (0, W - 1):
            s.set(x, 7, z, "stripped_dark_oak_log[axis=z]")

    # starry ceiling: night-blue with scattered light
    for x in range(1, W - 1):
        for z in range(1, FRONT):
            r = rng.random()
            s.set(x, CEIL - 1, z, "sea_lantern" if r < 0.035 else ("blue_concrete" if r < 0.25 else
                                                                     "black_concrete"))
    gable_roof(s, 0, 0, W - 1, FRONT, CEIL, "deepslate_tile_stairs", ridge="z", overhang=0,
               gable="deepslate_bricks", underside="deepslate_tiles")

    # ground floor carpet
    for x in range(1, W - 1):
        for z in range(1, FRONT):
            s.set(x, 0, z, "dark_oak_planks")

    # stage, screen and curtains (north end)
    fill(s, 1, 1, 1, W - 2, 1, 4, "dark_oak_planks")
    for x in range(1, W - 1):
        s.set(x, 1, 5, "dark_oak_stairs[facing=north]")
    for x in range(SCREEN_X[0] - 1, SCREEN_X[1] + 2):
        for y in range(SCREEN_Y[0] - 1, SCREEN_Y[1] + 2):
            edge = x in (SCREEN_X[0] - 1, SCREEN_X[1] + 1) or y in (SCREEN_Y[0] - 1, SCREEN_Y[1] + 1)
            s.set(x, y, 0, "deepslate_bricks")
            s.set(x, y, 1, "black_concrete" if edge else "white_concrete")
    for x in list(range(1, SCREEN_X[0] - 1)) + list(range(SCREEN_X[1] + 2, W - 1)):
        for y in range(2, CEIL - 1):
            s.set(x, y, 1, "red_wool")
            if x in (1, W - 2) or y > CEIL - 4:
                s.set(x, y, 2, "red_wool")
    for x in range(1, W - 1):  # valance
        s.set(x, CEIL - 2, 1, "red_wool")
        s.set(x, CEIL - 2, 2, "yellow_wool" if x % 2 else "red_wool")
    for x in (2, W - 3):  # footlights
        s.set(x, 2, 4, "lantern")

    # seating tiers: seats x=4..10 and 14..20, centre aisle 11..13, side aisles 1..2 and 22..23
    for r in range(ROWS):
        h = row_floor(r)
        for z in (FIRST_ROW_Z + 2 * r, FIRST_ROW_Z + 2 * r + 1):
            for x in range(3, W - 3):
                for y in range(1, h + 1):
                    s.set(x, y, z, "deepslate_tiles" if x in (3, W - 4) else "dark_oak_planks")
                if 11 <= x <= 13 or x in (3, W - 4):
                    continue
                s.set(x, h + 1, z, "crimson_stairs[facing=south]" if z == FIRST_ROW_Z + 2 * r
                      else "red_carpet")
            # centre aisle: a stair at each riser, carpet runner otherwise
            riser = r > 0 and z == FIRST_ROW_Z + 2 * r and h > row_floor(r - 1)
            for x in range(11, 14):
                if riser:  # the floor block itself becomes the step
                    s.set(x, h, z, "dark_oak_stairs[facing=south]")
                    s.set(x, h + 1, z, "air")
                else:
                    s.set(x, h + 1, z, "black_carpet")
            for x in (3, W - 4):  # railings along the side aisles
                s.set(x, h + 1, z, "dark_oak_fence")
    for x in range(11, 14):  # first step from the stage apron
        s.set(x, 1, 6, "black_carpet")
        s.set(x, 1, 7, "black_carpet")
    # top landing between the last row and the gallery, solid down to the lobby ceiling
    top = row_floor(ROWS - 1)
    for z in range(FIRST_ROW_Z + 2 * ROWS, BOOTH_Z):
        for x in range(3, W - 3):
            for y in range(1, top + 1):
                s.set(x, y, z, "dark_oak_planks")
            s.set(x, top + 1, z, "black_carpet")
    # side aisles at ground level with wall sconces
    for z in range(6, BOOTH_Z):
        for x in (1, 2, W - 3, W - 2):
            s.set(x, 1, z, "red_carpet")
    for z in (9, 15, 21):
        for x in (1, W - 2):
            s.set(x, 4, z, "soul_lantern[hanging=false]")
            s.set(x, 3, z, "dark_oak_fence")

    # projection gallery above the lobby (players stand at y=BOOTH_Y+1)
    fill(s, 1, BOOTH_Y, BOOTH_Z, W - 2, BOOTH_Y, FRONT - 1, "dark_oak_planks")
    for x in range(1, W - 1):
        s.set(x, BOOTH_Y + 1, BOOTH_Z + 1, "red_carpet")
    for x in range(1, W - 1):
        if x in (1, 2, W - 3, W - 2):
            s.set(x, BOOTH_Y + 1, BOOTH_Z, "dark_oak_fence")
    s.set(PROJECTOR[0] - 1, BOOTH_Y + 1, BOOTH_Z, "dark_oak_slab[type=bottom]")
    s.set(PROJECTOR[0] + 1, BOOTH_Y + 1, BOOTH_Z, "dark_oak_slab[type=bottom]")
    s.set(PROJECTOR[0], BOOTH_Y + 2, BOOTH_Z + 2, "dark_oak_wall_sign[facing=north]",
          sign(["Projector", "Right-click it,", "paste a YouTube", "link, press Save"], glowing=False,
               color="black"))
    s.set(PROJECTOR[0], BOOTH_Y + 2, BOOTH_Z + 3, "dark_oak_planks")
    for x in (3, 7, 14):  # gallery benches facing the screen
        s.set(x, BOOTH_Y + 1, BOOTH_Z + 3, "dark_oak_stairs[facing=south]")
        s.set(x + 1, BOOTH_Y + 1, BOOTH_Z + 3, "dark_oak_stairs[facing=south]")
    # two-wide stairs from the lobby up to the gallery along the south wall, climbing west;
    # the gallery floor is open above the lower steps for headroom
    for i in range(BOOTH_Y):
        x = W - 2 - i
        for z in (FRONT - 2, FRONT - 1):
            for y in range(1, i + 1):
                s.set(x, y, z, "dark_oak_planks")
            s.set(x, i + 1, z, "dark_oak_stairs[facing=west]")
            if i < BOOTH_Y - 1:
                for y in range(i + 2, BOOTH_Y + 1):
                    s.set(x, y, z, "air")
        if i < BOOTH_Y - 1:
            s.set(x, BOOTH_Y + 1, FRONT - 3, "dark_oak_fence")

    # lobby (ground floor under the gallery)
    for x in range(1, W - 1):
        for z in range(BOOTH_Z, FRONT):
            s.set(x, 0, z, "polished_deepslate" if (x + z) % 2 else "polished_andesite")
    for x in range(3, W - 3):  # back of the tiers, facing the lobby
        for y in range(1, BOOTH_Y):
            s.set(x, y, BOOTH_Z - 1, "deepslate_bricks")
    for x, color in ((5, "red"), (9, "blue"), (15, "purple"), (19, "green")):  # film posters
        banner(s, x, 4, BOOTH_Z, color, "south", [("border", "yellow"), ("gradient", "black"),
                                                 ("circle", "white")])
    # ticket counter and snack bar
    for x in range(2, 8):
        s.set(x, 1, FRONT - 3, "dark_oak_planks" if x in (2, 7) else "stripped_dark_oak_wood[axis=x]")
        s.set(x, 2, FRONT - 3, "dark_oak_slab[type=bottom]")
    s.set(4, 2, FRONT - 3, "cake")
    s.set(6, 2, FRONT - 3, "hay_block")
    s.set(3, 1, FRONT - 2, "barrel[facing=up]")
    s.set(5, 3, FRONT - 1, "dark_oak_wall_sign[facing=north]", sign(["Tickets:", "free for", "everyone"]))
    for x in (15, 16, 17):  # bench
        s.set(x, 1, BOOTH_Z + 1, "dark_oak_stairs[facing=south]")
    for x, z in ((12, 29), (6, 29), (19, 28)):
        hanging_lantern(s, x, BOOTH_Y, z, chain=1)

    # entrance and marquee (south)
    for y in (1, 2, 3):
        for x in (11, 12, 13):
            s.set(x, y, FRONT, "air")
    double_door(s, 11, 1, FRONT, "dark_oak", "south")
    s.set(13, 1, FRONT, "dark_oak_door[facing=south,half=lower,hinge=left]")
    s.set(13, 2, FRONT, "dark_oak_door[facing=south,half=upper,hinge=left]")
    for x in range(10, 15):
        s.set(x, 4, FRONT, "chiseled_deepslate")
    for x in range(4, 21):  # canopy
        for z in (FRONT + 1, FRONT + 2):
            s.set(x, 5, z, "dark_oak_slab[type=top]")
        s.set(x, 6, FRONT + 2, "glowstone" if x % 2 else "gold_block")
    for x in (4, 20):
        for y in range(1, 5):
            s.set(x, y, FRONT + 2, "dark_oak_fence")
    for x in range(7, 18):  # marquee board
        for y in (8, 9, 10):
            s.set(x, y, FRONT, "black_concrete" if y == 9 else "gold_block")
    for i, x in enumerate(range(9, 16, 3)):
        words = (["STARLIGHT"], ["CINEMA"], ["now showing:", "your pick"])[i]
        s.set(x, 9, FRONT + 1, "dark_oak_wall_sign[facing=south]", sign(words))
    banner(s, 2, 9, FRONT + 1, "purple", "south", [("border", "yellow"), ("stripe_center", "yellow")])
    banner(s, W - 3, 9, FRONT + 1, "purple", "south", [("border", "yellow"), ("stripe_center", "yellow")])
    for x in (3, 21):
        s.set(x, 1, FRONT + 2, "lantern")
    for x in range(1, W - 1):  # step in front
        s.set(x, 0, FRONT + 1, "polished_andesite")
        s.set(x, 0, FRONT + 2, "polished_andesite")
    # windows high on the side walls (dark for the picture, so stained glass)
    for z in (6, 10, 14, 18, 22):
        for x in (0, W - 1):
            for y in (10, 11, 12):
                s.set(x, y, z, "purple_stained_glass")

    s.finalize()
    # booleans/bytes for sign block entities
    for pos, data in list(s.block_nbt.items()):
        if data.get("id") == "minecraft:sign":
            data["is_waxed"] = nbt.Byte(1)
            for side in ("front_text", "back_text"):
                data[side]["has_glowing_text"] = nbt.Byte(data[side]["has_glowing_text"])
    return s
