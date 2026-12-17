"""In-memory structure: a sparse voxel grid of block states plus export to vanilla structure NBT."""
import functools
import re

from . import mcdata, models, nbt

_SPEC = re.compile(r"^(?:minecraft:)?([a-z0-9_]+)(?:\[(.*)\])?$")


class BlockError(ValueError):
    pass


@functools.lru_cache(maxsize=None)
def _states():
    return mcdata.block_states()


@functools.lru_cache(maxsize=None)
def parse(spec):
    """'spruce_stairs[facing=east]' -> ('spruce_stairs', (('facing','east'), ...full defaults...))."""
    m = _SPEC.match(spec.strip())
    if not m:
        raise BlockError(f"bad block spec {spec!r}")
    name, raw = m.group(1), m.group(2)
    info = _states().get(name)
    if info is None:
        raise BlockError(f"unknown block minecraft:{name} in 1.21.1")
    allowed, defaults = info if len(info) == 2 else ({}, {})
    props = dict(defaults)
    if raw:
        for kv in raw.split(","):
            k, _, v = kv.partition("=")
            k, v = k.strip(), v.strip()
            if k not in allowed:
                raise BlockError(f"minecraft:{name} has no property {k!r} (has {sorted(allowed)})")
            if v not in allowed[k]:
                raise BlockError(f"minecraft:{name}[{k}] cannot be {v!r} (allowed {allowed[k]})")
            props[k] = v
    return name, tuple(sorted(props.items()))


def with_props(state, **kw):
    name, props = state
    d = dict(props)
    allowed = _states()[name][0]
    for k, v in kw.items():
        if k in d and v in allowed.get(k, ()):
            d[k] = v
    return name, tuple(sorted(d.items()))


AIR = parse("air")

# Families whose side connections we resolve before export (the game also re-resolves them).
FENCE_LIKE = re.compile(r"(_fence$|_wall$|_pane$|^iron_bars$|^glass_pane$)")


class Structure:
    def __init__(self, name, size):
        self.name = name
        self.sx, self.sy, self.sz = size
        self.blocks = {}  # (x,y,z) -> state tuple ; AIR entries are explicit clears
        self.block_nbt = {}
        self.entities = []  # vanilla structure entity entries: {pos, blockPos, nbt}

    # --- basic access ---
    def inside(self, x, y, z):
        return 0 <= x < self.sx and 0 <= y < self.sy and 0 <= z < self.sz

    def set(self, x, y, z, spec, nbt_data=None):
        if not self.inside(x, y, z):
            return
        st = parse(spec) if isinstance(spec, str) else spec
        self.blocks[(x, y, z)] = st
        if nbt_data is not None:
            self.block_nbt[(x, y, z)] = nbt_data
        else:
            self.block_nbt.pop((x, y, z), None)

    def get(self, x, y, z):
        return self.blocks.get((x, y, z))

    def name_at(self, x, y, z):
        s = self.blocks.get((x, y, z))
        return s[0] if s else None

    def is_solid(self, x, y, z):
        s = self.blocks.get((x, y, z))
        return bool(s) and s[0] != "air" and models.is_full_opaque(*s)

    def fill(self, x0, y0, z0, x1, y1, z1, spec, only_empty=False):
        st = parse(spec) if isinstance(spec, str) else spec
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for z in range(min(z0, z1), max(z0, z1) + 1):
                    if only_empty and self.blocks.get((x, y, z), AIR) != AIR:
                        continue
                    self.set(x, y, z, st)

    def clear(self, x0, y0, z0, x1, y1, z1):
        """Explicit air: placing the template will carve terrain here."""
        self.fill(x0, y0, z0, x1, y1, z1, AIR)

    def carve_unset(self, y_from):
        """Mark every still-empty cell at or above y_from as explicit air, so placing the template
        clears terrain and vegetation inside the landmark's volume."""
        for x in range(self.sx):
            for z in range(self.sz):
                for y in range(y_from, self.sy):
                    if (x, y, z) not in self.blocks:
                        self.blocks[(x, y, z)] = AIR

    def drop_air(self):
        for k in [k for k, v in self.blocks.items() if v == AIR]:
            del self.blocks[k]

    # --- post-processing ---
    def resolve_connections(self):
        dirs = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
        for (x, y, z), st in list(self.blocks.items()):
            name = st[0]
            if not FENCE_LIKE.search(name):
                continue
            conn = {}
            for d, (dx, dz) in dirs.items():
                n = self.blocks.get((x + dx, y, z + dz))
                ok = False
                if n and n[0] != "air":
                    nn = n[0]
                    if self.is_solid(x + dx, y, z + dz):
                        ok = True
                    elif name.endswith("_fence"):
                        ok = (nn.endswith("_fence") and ("nether" in nn) == ("nether" in name)) or nn.endswith("_fence_gate")
                    elif name.endswith("_wall"):
                        ok = nn.endswith("_wall") or nn.endswith("_pane") or nn == "iron_bars" or nn.endswith("_fence_gate")
                    else:
                        ok = nn.endswith("_pane") or nn == "iron_bars" or nn.endswith("_wall")
                conn[d] = ok
            if name.endswith("_wall"):
                kw = {d: ("low" if v else "none") for d, v in conn.items()}
                straight = (conn["north"] and conn["south"] and not conn["east"] and not conn["west"]) or \
                           (conn["east"] and conn["west"] and not conn["north"] and not conn["south"])
                above = self.blocks.get((x, y + 1, z))
                kw["up"] = "false" if straight and not (above and above[0] != "air") else "true"
                if straight and above and above[0] != "air":
                    kw["up"] = "false"
                self.blocks[(x, y, z)] = with_props(st, **kw)
            else:
                self.blocks[(x, y, z)] = with_props(st, **{d: str(v).lower() for d, v in conn.items()})

    def resolve_stairs(self):
        """Corner shapes, mirroring vanilla StairBlock#getStairsShape."""
        vec = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
        ccw = {"north": "west", "west": "south", "south": "east", "east": "north"}
        opp = {"north": "south", "south": "north", "east": "west", "west": "east"}
        axis = {"north": "z", "south": "z", "east": "x", "west": "x"}

        def stair(p):
            st = self.blocks.get(p)
            if st and st[0].endswith("_stairs"):
                return dict(st[1])
            return None

        new = {}
        for (x, y, z), st in self.blocks.items():
            if not st[0].endswith("_stairs"):
                continue
            pr = dict(st[1])
            f, half = pr["facing"], pr["half"]

            def can_take(face):
                dx, dz = vec[face]
                n = stair((x + dx, y, z + dz))
                return n is None or n["facing"] != f or n["half"] != half

            shape = "straight"
            dx, dz = vec[f]
            front = stair((x + dx, y, z + dz))
            if front and front["half"] == half and axis[front["facing"]] != axis[f] and can_take(opp[front["facing"]]):
                shape = "outer_left" if front["facing"] == ccw[f] else "outer_right"
            else:
                back = stair((x - dx, y, z - dz))
                if back and back["half"] == half and axis[back["facing"]] != axis[f] and can_take(back["facing"]):
                    shape = "inner_left" if back["facing"] == ccw[f] else "inner_right"
            new[(x, y, z)] = with_props(st, shape=shape)
        self.blocks.update(new)

    def finalize(self):
        self.resolve_connections()
        self.resolve_stairs()

    # --- export ---
    def to_nbt(self):
        palette, index = [], {}
        blocks = []
        for pos in sorted(self.blocks, key=lambda p: (p[1], p[2], p[0])):
            st = self.blocks[pos]
            if st not in index:
                index[st] = len(palette)
                entry = {"Name": "minecraft:" + st[0]}
                if st[1]:
                    entry["Properties"] = {k: v for k, v in st[1]}
                palette.append(entry)
            b = {"pos": nbt.TypedList(nbt.INT, list(pos)), "state": index[st]}
            if pos in self.block_nbt:
                b["nbt"] = self.block_nbt[pos]
            blocks.append(b)
        return {
            "DataVersion": mcdata.DATA_VERSION,
            "size": nbt.TypedList(nbt.INT, [self.sx, self.sy, self.sz]),
            "palette": nbt.TypedList(nbt.COMPOUND, palette),
            "blocks": nbt.TypedList(nbt.COMPOUND, blocks),
            "entities": nbt.TypedList(nbt.COMPOUND, self.entities),
        }

    def save(self, path):
        nbt.write_gzip(path, self.to_nbt())

    def stats(self):
        solid = sum(1 for s in self.blocks.values() if s[0] != "air")
        kinds = len({s[0] for s in self.blocks.values()})
        return {"size": [self.sx, self.sy, self.sz], "blocks": solid, "air": len(self.blocks) - solid, "block_types": kinds}
