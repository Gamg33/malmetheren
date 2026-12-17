"""Resolve vanilla block states to model elements (boxes with textured faces).

Used by the preview renderer and to decide which blocks are full opaque cubes.
Element rotations (e.g. the crossed planes of flowers) are approximated, not exact.
"""
import functools

from . import mcdata

DIRS = {
    "up": (0, 1, 0), "down": (0, -1, 0),
    "north": (0, 0, -1), "south": (0, 0, 1),
    "west": (-1, 0, 0), "east": (1, 0, 0),
}
TRANSLUCENT_HINTS = ("glass", "leaves", "ice", "slime", "honey", "water", "lava", "spawner", "barrier")


@functools.lru_cache(maxsize=None)
def _defs():
    return mcdata.block_definitions()


@functools.lru_cache(maxsize=None)
def _models():
    return mcdata.block_models()


def _strip(name):
    return name.split(":", 1)[-1]


@functools.lru_cache(maxsize=None)
def resolve_model(name):
    """Return (textures dict, elements list) with parent chain merged."""
    name = _strip(name)
    m = _models().get(name)
    if m is None:
        return {}, []
    textures, elements = {}, None
    chain = []
    while m is not None:
        chain.append(m)
        p = m.get("parent")
        m = _models().get(_strip(p)) if p else None
    for m in reversed(chain):
        textures.update(m.get("textures", {}))
        if "elements" in m:
            elements = m["elements"]
    return textures, elements or []


def _tex(textures, ref, depth=0):
    while ref and ref.startswith("#") and depth < 10:
        ref = textures.get(ref[1:])
        depth += 1
    return _strip(ref) if ref else None


def _match(when, props):
    if "OR" in when:
        return any(_match(w, props) for w in when["OR"])
    if "AND" in when:
        return all(_match(w, props) for w in when["AND"])
    for k, v in when.items():
        if props.get(k) not in str(v).split("|"):
            return False
    return True


def _rot_point(p, rx, ry):
    x, y, z = p
    # rotate around block centre (8,8,8); blockstate rotations are clockwise when looking down
    for _ in range((rx // 90) % 4):
        y, z = 16 - z, y
    for _ in range((ry // 90) % 4):
        x, z = 16 - z, x
    return x, y, z


def _rot_dir(d, rx, ry):
    v = DIRS[d]
    x, y, z = v
    for _ in range((rx // 90) % 4):
        y, z = -z, y
    for _ in range((ry // 90) % 4):
        x, z = -z, x
    for k, dv in DIRS.items():
        if dv == (x, y, z):
            return k
    return d


def _applied_models(block, props):
    d = _defs().get(block)
    if d is None:
        return []
    out = []
    if "variants" in d:
        for key, val in d["variants"].items():
            if key == "":
                ok = True
            else:
                ok = all(props.get(k) == v for k, v in (kv.split("=") for kv in key.split(",")))
            if ok:
                out.append(val[0] if isinstance(val, list) else val)
                break
    for part in d.get("multipart", []):
        if "when" not in part or _match(part["when"], props):
            a = part["apply"]
            out.append(a[0] if isinstance(a, list) else a)
    return out


@functools.lru_cache(maxsize=None)
def block_geometry(block, props_items):
    """Return list of boxes: (from(x,y,z), to(x,y,z), {facedir: (texture, uv, tinted)}) in 0..16 space,
    already rotated by the blockstate's x/y rotation."""
    props = dict(props_items)
    boxes = []
    for ap in _applied_models(block, props):
        textures, elements = resolve_model(ap["model"])
        rx, ry = ap.get("x", 0), ap.get("y", 0)
        for el in elements:
            f, t = el["from"], el["to"]
            rot = el.get("rotation")
            if rot and rot.get("angle", 0) in (45, -45, 22.5, -22.5) and abs(rot["angle"]) == 45:
                # crossed plant planes: approximate as a thin centred box
                f = [4, f[1], 4]
                t = [12, t[1], 12]
            p0 = _rot_point(f, rx, ry)
            p1 = _rot_point(t, rx, ry)
            lo = tuple(min(a, b) for a, b in zip(p0, p1))
            hi = tuple(max(a, b) for a, b in zip(p0, p1))
            faces = {}
            for fd, face in el.get("faces", {}).items():
                tex = _tex(textures, face.get("texture"))
                if not tex:
                    continue
                faces[_rot_dir(fd, rx, ry)] = (tex, tuple(face["uv"]) if "uv" in face else None,
                                               "tintindex" in face)
            boxes.append((lo, hi, faces))
    return tuple(boxes)


@functools.lru_cache(maxsize=None)
def is_full_opaque(block, props_items):
    if any(h in block for h in TRANSLUCENT_HINTS):
        return False
    g = block_geometry(block, props_items)
    return len(g) == 1 and g[0][0] == (0, 0, 0) and g[0][1] == (16, 16, 16)
