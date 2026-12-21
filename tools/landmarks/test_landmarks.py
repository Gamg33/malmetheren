#!/usr/bin/env python3
"""Checks for generated landmark templates: valid 1.21.1 blocks, NBT round trip, footprint, determinism."""
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import importlib  # noqa: E402

from lwbuild import mcdata, nbt  # noqa: E402
from lwbuild.structure import BlockError, parse  # noqa: E402
from sites import SITES  # noqa: E402

_BUILT = {}


def built(name):
    if name not in _BUILT:
        mod = importlib.import_module(f"sites.{name}")
        _BUILT[name] = (mod, mod.build())
    return _BUILT[name]


class ParseTests(unittest.TestCase):
    def test_rejects_unknown_block_and_property(self):
        with self.assertRaises(BlockError):
            parse("not_a_block")
        with self.assertRaises(BlockError):
            parse("oak_stairs[facing=up]")
        with self.assertRaises(BlockError):
            parse("stone[axis=x]")

    def test_fills_defaults(self):
        name, props = parse("oak_stairs[facing=east]")
        self.assertEqual(dict(props)["facing"], "east")
        self.assertEqual(dict(props)["half"], "bottom")

    def test_version_pins(self):
        v = mcdata.version_info()
        self.assertEqual(v["id"], "1.21.1")
        self.assertEqual(v["data_version"], mcdata.DATA_VERSION)
        self.assertEqual(v["data_pack_version"], mcdata.DATA_PACK_FORMAT)


class SiteTests(unittest.TestCase):
    def test_sites(self):
        states = mcdata.block_states()
        for name in SITES:
            with self.subTest(site=name):
                mod, s = built(name)
                fx, fz = mod.META["footprint"]
                self.assertLessEqual(s.sx, fx)
                self.assertLessEqual(s.sz, fz)
                root = s.to_nbt()
                with tempfile.TemporaryDirectory() as d:
                    p = os.path.join(d, "t.nbt")
                    nbt.write_gzip(p, root)
                    back = nbt.read_gzip(p)
                self.assertEqual(back["DataVersion"], 3955)
                self.assertEqual(back["size"], [s.sx, s.sy, s.sz])
                n = len(back["palette"])
                for e in back["palette"]:
                    bid = e["Name"].split(":")[1]
                    self.assertIn(bid, states)
                    allowed = states[bid][0]
                    for k, v in e.get("Properties", {}).items():
                        self.assertIn(v, allowed[k], f"{bid}[{k}={v}]")
                for b in back["blocks"]:
                    self.assertTrue(0 <= b["state"] < n)
                    x, y, z = b["pos"]
                    self.assertTrue(0 <= x < s.sx and 0 <= y < s.sy and 0 <= z < s.sz)

    def test_no_dead_code_in_sites(self):
        for name in SITES:
            with open(os.path.join(HERE, "sites", f"{name}.py")) as fh:
                src = fh.read()
            self.assertNotIn("if False", src, name)

    def test_deterministic(self):
        mod = importlib.import_module(f"sites.{SITES[0]}")
        self.assertEqual(nbt.dumps(mod.build().to_nbt()), nbt.dumps(mod.build().to_nbt()))


class CinemaTests(unittest.TestCase):
    """The projector command must match the cinema template it is placed into."""

    def test_projector_matches_screen(self):
        import re
        mod, s = built("starlight_cinema")
        fn = os.path.join(HERE, "..", "..", "pack", "datapacks", "livingworld_landmarks", "data", "livingworld",
                          "function", "theater", "projector.mcfunction")
        with open(fn) as fh:
            cmd = [ln for ln in fh.read().splitlines() if ln.startswith("setblock")][0]
        m = re.match(r"setblock ~(\d+) ~(\d+) ~(\d+) waterframes:projector\[facing=north,attached_face=up\]\{(.*)\} replace$",
                     cmd)
        self.assertIsNotNone(m, cmd)
        pos = tuple(int(v) for v in m.groups()[:3])
        self.assertEqual(pos, mod.PROJECTOR)
        tag = dict(re.findall(r"(\w+):(-?[\d.]+)f", m.group(4)))
        dist = float(tag["projection_distance"])
        self.assertAlmostEqual(dist, mod.PROJECTION_DISTANCE, places=3)
        # the projector cell is left empty and stands on the gallery floor
        self.assertIn(s.name_at(*pos), (None, "air"))
        self.assertEqual(s.name_at(pos[0], pos[1] - 1, pos[2]), "dark_oak_planks")
        # picture (centred on the block, WaterFrames DisplayData) covers exactly the white screen blocks
        x0, x1 = pos[0] + float(tag["min_x"]), pos[0] + float(tag["max_x"])
        y0, y1 = pos[1] + float(tag["min_y"]), pos[1] + float(tag["max_y"])
        self.assertEqual((x0, x1 - 1), mod.SCREEN_X)
        self.assertEqual((y0, y1 - 1), mod.SCREEN_Y)
        for x in range(mod.SCREEN_X[0], mod.SCREEN_X[1] + 1):
            for y in range(mod.SCREEN_Y[0], mod.SCREEN_Y[1] + 1):
                self.assertEqual(s.name_at(x, y, 1), "white_concrete")
                self.assertIn(s.name_at(x, y, 2), (None, "air"))
        # image plane sits just in front of the screen face (z=2)
        plane = pos[2] + 1 - dist
        self.assertTrue(2.0 < plane < 2.2, plane)


if __name__ == "__main__":
    unittest.main()
