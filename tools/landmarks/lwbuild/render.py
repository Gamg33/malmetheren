"""Textured isometric preview renderer for Structure objects.

Approximate: element rotations, UV rotation and lighting are simplified. Good enough to
compare a generated landmark against its concept art; not a substitute for in-game checks.
Textures are fetched from the vanilla 1.21.1 assets into the local cache only.
"""
import functools
import math

import numpy as np
from PIL import Image, ImageEnhance

from . import mcdata, models

TINTS = {
    "grass": (124, 189, 107), "foliage": (89, 174, 48), "spruce": (97, 153, 97),
    "birch": (128, 167, 85), "water": (63, 118, 228), "lily": (32, 128, 48),
}
SHADE = {"up": 1.0, "down": 0.5, "north": 0.8, "south": 0.8, "east": 0.62, "west": 0.62}
DIRV = models.DIRS


def _tint_for(tex):
    if "water" in tex:
        return TINTS["water"]
    if "lily" in tex:
        return TINTS["lily"]
    if "spruce_leaves" in tex:
        return TINTS["spruce"]
    if "birch_leaves" in tex:
        return TINTS["birch"]
    if "leaves" in tex or "vine" in tex:
        return TINTS["foliage"]
    return TINTS["grass"]


@functools.lru_cache(maxsize=None)
def load_texture(tex):
    p = mcdata.texture_path(tex)
    if not p:
        im = Image.new("RGBA", (16, 16), (255, 0, 255, 255))
    else:
        im = Image.open(p).convert("RGBA")
        if im.height > im.width:  # animated strip -> first frame
            im = im.crop((0, 0, im.width, im.width))
    return im


def _default_uv(face, lo, hi):
    x0, y0, z0 = lo
    x1, y1, z1 = hi
    return {
        "up": (x0, z0, x1, z1), "down": (x0, 16 - z1, x1, 16 - z0),
        "south": (x0, 16 - y1, x1, 16 - y0), "north": (16 - x1, 16 - y1, 16 - x0, 16 - y0),
        "east": (16 - z1, 16 - y1, 16 - z0, 16 - y0), "west": (z0, 16 - y1, z1, 16 - y0),
    }[face]


def _face_frame(face, lo, hi):
    """origin, U edge, V edge in block-local units (0..1)."""
    x0, y0, z0 = (c / 16 for c in lo)
    x1, y1, z1 = (c / 16 for c in hi)
    return {
        "up": ((x0, y1, z0), (x1 - x0, 0, 0), (0, 0, z1 - z0)),
        "down": ((x0, y0, z1), (x1 - x0, 0, 0), (0, 0, -(z1 - z0))),
        "south": ((x0, y1, z1), (x1 - x0, 0, 0), (0, -(y1 - y0), 0)),
        "north": ((x1, y1, z0), (-(x1 - x0), 0, 0), (0, -(y1 - y0), 0)),
        "east": ((x1, y1, z1), (0, 0, -(z1 - z0)), (0, -(y1 - y0), 0)),
        "west": ((x0, y1, z0), (0, 0, z1 - z0), (0, -(y1 - y0), 0)),
    }[face]


class Camera:
    def __init__(self, struct, rot=0, scale=10):
        self.rot = rot % 4
        self.S = scale
        self.cx = struct.sx / 2
        self.cz = struct.sz / 2

    def view(self, x, y, z):
        """world -> view coords, rotating the structure about its centre."""
        dx, dz = x - self.cx, z - self.cz
        for _ in range(self.rot):
            dx, dz = -dz, dx
        return dx, y, dz

    def vdir(self, d):
        x, y, z = d
        for _ in range(self.rot):
            x, z = -z, x
        return x, y, z

    def project(self, x, y, z):
        X, Y, Z = self.view(x, y, z)
        return (X - Z) * self.S, (X + Z) * self.S / 2 - Y * self.S

    def project_vec(self, v):
        X, Y, Z = self.vdir(v)
        return (X - Z) * self.S, (X + Z) * self.S / 2 - Y * self.S


def _pad_region(im, uv):
    """Crop the uv region (in texture pixels, may be mirrored) and pad 1px by edge replication,
    so sampling slightly outside the face never shows the background (no seams)."""
    u0, v0, u1, v1 = uv
    fx, fy = u1 < u0, v1 < v0
    l, r = sorted((u0, u1))
    t, b = sorted((v0, v1))
    l, t = int(math.floor(l)), int(math.floor(t))
    r, b = max(int(math.ceil(r)), l + 1), max(int(math.ceil(b)), t + 1)
    sub = im.crop((l, t, r, b))
    if fx:
        sub = sub.transpose(Image.FLIP_LEFT_RIGHT)
    if fy:
        sub = sub.transpose(Image.FLIP_TOP_BOTTOM)
    w, h = sub.size
    pad = Image.new("RGBA", (w + 2, h + 2))
    pad.paste(sub, (1, 1))
    pad.paste(sub.crop((0, 0, w, 1)), (1, 0))
    pad.paste(sub.crop((0, h - 1, w, h)), (1, h + 1))
    pad.paste(pad.crop((1, 0, 2, h + 2)), (0, 0))
    pad.paste(pad.crop((w, 0, w + 1, h + 2)), (w + 1, 0))
    return pad, w, h


@functools.lru_cache(maxsize=200000)
def _sprite(tex, uv, U, V, shade, tint, alpha):
    """Texture region mapped onto the parallelogram spanned by screen vectors U, V from (0,0)."""
    from PIL import ImageChops, ImageDraw
    im = load_texture(tex)
    k = im.width / 16
    src, tw, th = _pad_region(im, tuple(c * k for c in uv))
    xs = [0, U[0], V[0], U[0] + V[0]]
    ys = [0, U[1], V[1], U[1] + V[1]]
    mnx, mny = math.floor(min(xs)) - 1, math.floor(min(ys)) - 1
    w = max(1, math.ceil(max(xs)) - mnx + 1)
    h = max(1, math.ceil(max(ys)) - mny + 1)
    det = U[0] * V[1] - U[1] * V[0]
    if abs(det) < 1e-6:
        return None, 0, 0, None, None
    # output pixel (ox,oy) at screen (ox+mnx+.5, oy+mny+.5) -> (s,t) -> padded texture coords
    ia, ib = V[1] / det, -V[0] / det
    ic, id_ = -U[1] / det, U[0] / det
    a, b = tw * ia, tw * ib
    c = 1 + tw * (ia * (mnx + 0.5) + ib * (mny + 0.5))
    d, e = th * ic, th * id_
    f = 1 + th * (ic * (mnx + 0.5) + id_ * (mny + 0.5))
    if tint:
        px = src.split()
        px = [p.point(lambda q, m=m: q * m // 255) for p, m in zip(px[:3], tint)] + [px[3]]
        src = Image.merge("RGBA", px)
    out = src.transform((w, h), Image.AFFINE, (a, b, c, d, e, f), resample=Image.NEAREST,
                        fillcolor=(0, 0, 0, 0))
    mask = Image.new("L", (w, h), 0)
    poly = [(x - mnx, y - mny) for x, y in [(0, 0), U, (U[0] + V[0], U[1] + V[1]), V]]
    ImageDraw.Draw(mask).polygon(poly, fill=255, outline=255)
    al = ImageChops.multiply(out.split()[3], mask)
    if alpha < 1:
        al = al.point(lambda q: int(q * alpha))
    out.putalpha(al)
    if shade < 1:
        rgb = ImageEnhance.Brightness(out.convert("RGB")).enhance(shade)
        rgb.putalpha(al)
        out = rgb
    arr = np.asarray(out, dtype=np.uint8)
    # depth (view X+Y+Z, larger = nearer) relative to the face origin, per output pixel
    oy_, ox_ = np.mgrid[0:h, 0:w].astype(np.float32)
    sx = ox_ + mnx + 0.5
    sy = oy_ + mny + 0.5
    s_ = ia * sx + ib * sy
    t_ = ic * sx + id_ * sy
    return arr, mnx, mny, s_, t_


WATER_BOX = (((0, 0, 0), (16, 14, 16), {f: ("block/water_still", None, True) for f in DIRV}),)
LAVA_BOX = (((0, 0, 0), (16, 14, 16), {f: ("block/lava_still", None, False) for f in DIRV}),)


def _box(lo, hi, tex, tinted=False):
    return (lo, hi, {f: (tex, (0, 0, 16, 16), tinted) for f in DIRV})


def _proxy(name, props):
    """Stand-in geometry for blocks drawn by block-entity renderers (no JSON model)."""
    p = dict(props)
    if name.endswith("_wall_banner"):
        color = name[: -len("_wall_banner")]
        f = p.get("facing", "south")
        lo, hi = {"south": ((1, -16, 0), (15, 14, 1)), "north": ((1, -16, 15), (15, 14, 16)),
                  "east": ((0, -16, 1), (1, 14, 15)), "west": ((15, -16, 1), (16, 14, 15))}[f]
        return (_box(lo, hi, f"block/{color}_wool"),)
    if name.endswith("_banner"):
        color = name[: -len("_banner")]
        return (_box((7, 0, 7), (9, 28, 9), "block/dark_oak_planks"), _box((1, 14, 7), (15, 30, 8), f"block/{color}_wool"))
    if name in ("chest", "trapped_chest", "ender_chest"):
        return (_box((1, 0, 1), (15, 14, 15), "block/obsidian" if name == "ender_chest" else "block/oak_planks"),)
    if name.endswith("_bed"):
        color = name[: -len("_bed")]
        return (_box((0, 3, 0), (16, 9, 16), f"block/{color}_wool"),)
    if name == "bell":
        return (_box((4, 4, 4), (12, 13, 12), "block/gold_block"),)
    if name.endswith("_sign") or name.endswith("_hanging_sign"):
        wood = name.replace("_wall_hanging_sign", "").replace("_hanging_sign", "").replace("_wall_sign", "").replace("_sign", "")
        f = p.get("facing")
        if f:
            lo, hi = {"south": ((0, 4, 0), (16, 12, 2)), "north": ((0, 4, 14), (16, 12, 16)),
                      "east": ((0, 4, 0), (2, 12, 16)), "west": ((14, 4, 0), (16, 12, 16))}.get(f, ((0, 4, 7), (16, 12, 9)))
        else:
            lo, hi = (0, 8, 7), (16, 16, 9)
        return (_box(lo, hi, f"block/{wood}_planks"),)
    if name == "decorated_pot":
        return (_box((2, 0, 2), (14, 16, 14), "block/terracotta"),)
    if name.endswith("_skull") or name.endswith("_head"):
        return (_box((4, 0, 4), (12, 8, 12), "block/bone_block_side"),)
    return ()


def geometry(state):
    name, props = state
    if name == "water":
        return WATER_BOX
    if name == "lava":
        return LAVA_BOX
    g = models.block_geometry(name, props)
    return g or _proxy(name, props)


def render(struct, rot=0, scale=10, cut_y=None, background=(34, 38, 46), margin=20, clip=None):
    """clip(x, y, z) -> True hides that block (for cutaway views)."""
    cam = Camera(struct, rot, scale)
    # image bounds
    pts = [cam.project(x, y, z) for x in (0, struct.sx) for y in (0, struct.sy) for z in (0, struct.sz)]
    minx = min(p[0] for p in pts) - margin
    miny = min(p[1] for p in pts) - margin
    W = int(max(p[0] for p in pts) - minx + margin)
    H = int(max(p[1] for p in pts) - miny + margin)

    visible_dirs = [d for d, v in DIRV.items() if (lambda w: w[0] > 0 or w[1] > 0 or w[2] > 0)(cam.vdir(v))]

    def opaque(p):
        if clip is not None and clip(*p):
            return False
        s = struct.blocks.get(p)
        return bool(s) and s[0] != "air" and models.is_full_opaque(*s)

    items = []
    for (x, y, z), st in struct.blocks.items():
        if st[0] in ("air", "cave_air", "void_air", "structure_void", "barrier", "light"):
            continue
        if cut_y is not None and y > cut_y:
            continue
        if clip is not None and clip(x, y, z):
            continue
        full = models.is_full_opaque(*st)
        if full and cut_y is None and all(opaque((x + DIRV[d][0], y + DIRV[d][1], z + DIRV[d][2])) for d in visible_dirs):
            continue
        for lo, hi, faces in geometry(st):
            for fd in visible_dirs:
                if fd not in faces:
                    continue
                nd = DIRV[fd]
                on_edge = (fd == "up" and hi[1] == 16) or (fd == "down" and lo[1] == 0) or \
                          (fd == "south" and hi[2] == 16) or (fd == "north" and lo[2] == 0) or \
                          (fd == "east" and hi[0] == 16) or (fd == "west" and lo[0] == 0)
                npos = (x + nd[0], y + nd[1], z + nd[2])
                if on_edge and opaque(npos) and not (cut_y is not None and npos[1] > cut_y):
                    continue
                tex, uv, tinted = faces[fd]
                if uv is None:
                    uv = _default_uv(fd, lo, hi)
                O, Uw, Vw = _face_frame(fd, lo, hi)
                cxyz = ((lo[0] + hi[0]) / 32, (lo[1] + hi[1]) / 32, (lo[2] + hi[2]) / 32)
                vc = cam.view(x + cxyz[0], y + cxyz[1], z + cxyz[2])
                # faces of a box are drawn after deeper boxes; nudge face toward its normal
                vn = cam.vdir(nd)
                depth = vc[0] + vc[1] + vc[2] + 0.01 * (vn[0] + vn[1] + vn[2])
                items.append((depth, (x + O[0], y + O[1], z + O[2]), Uw, Vw, tex, uv, fd, tinted, st[0]))
    items.sort(key=lambda t: t[0])
    rgb = np.zeros((H, W, 3), dtype=np.float32)
    rgb[:] = background
    zbuf = np.full((H, W), -1e9, dtype=np.float32)
    for depth, O, Uw, Vw, tex, uv, fd, tinted, bname in items:
        ox, oy = cam.project(*O)
        U = cam.project_vec(Uw)
        V = cam.project_vec(Vw)
        key_u = (round(U[0], 3), round(U[1], 3))
        key_v = (round(V[0], 3), round(V[1], 3))
        tint = _tint_for(tex) if tinted and not any(k in tex for k in ("cherry", "azalea", "pale")) else None
        alpha = 0.8 if bname == "water" else 1.0
        arr, mnx, mny, s_, t_ = _sprite(tex, tuple(uv), key_u, key_v, SHADE[fd], tint, alpha)
        if arr is None:
            continue
        vO = cam.view(*O)
        vU = cam.vdir(Uw)
        vV = cam.vdir(Vw)
        d0 = vO[0] + vO[1] + vO[2]
        dmap = d0 + s_ * (vU[0] + vU[1] + vU[2]) + t_ * (vV[0] + vV[1] + vV[2])
        px = int(round(ox - minx + mnx))
        py = int(round(oy - miny + mny))
        h, w = arr.shape[:2]
        x0, y0 = max(px, 0), max(py, 0)
        x1, y1 = min(px + w, W), min(py + h, H)
        if x1 <= x0 or y1 <= y0:
            continue
        sub = arr[y0 - py:y1 - py, x0 - px:x1 - px]
        dsub = dmap[y0 - py:y1 - py, x0 - px:x1 - px]
        a = sub[..., 3]
        zr = zbuf[y0:y1, x0:x1]
        m = (a > 0) & (dsub >= zr - 0.02)
        if not m.any():
            continue
        if alpha < 1:
            af = (a[m].astype(np.float32) / 255.0)[:, None]
            rgb[y0:y1, x0:x1][m] = rgb[y0:y1, x0:x1][m] * (1 - af) + sub[..., :3][m] * af
        else:
            rgb[y0:y1, x0:x1][m] = sub[..., :3][m]
        zr[m] = np.maximum(zr[m], dsub[m])
    img = Image.fromarray(rgb.astype(np.uint8), "RGB")
    return img.convert("RGB")


def autocrop(img, background=(34, 38, 46), pad=12):
    from PIL import ImageChops
    diff = ImageChops.difference(img, Image.new("RGB", img.size, background))
    bbox = diff.getbbox()
    if not bbox:
        return img
    l, t, r, b = bbox
    return img.crop((max(0, l - pad), max(0, t - pad), min(img.width, r + pad), min(img.height, b + pad)))


def contact_sheet(struct, path, scale=8, cut_y=None, title=None):
    """Two opposite views side by side (front from south-east, back from north-west)."""
    views = [render(struct, rot=0, scale=scale), render(struct, rot=2, scale=scale)]
    if cut_y is not None:
        views.append(render(struct, rot=0, scale=scale, cut_y=cut_y))
    views = [autocrop(v) for v in views]
    W = sum(v.width for v in views)
    H = max(v.height for v in views)
    sheet = Image.new("RGB", (W, H), (34, 38, 46))
    x = 0
    for v in views:
        sheet.paste(v, (x, 0))
        x += v.width
    sheet.save(path)
    return path
