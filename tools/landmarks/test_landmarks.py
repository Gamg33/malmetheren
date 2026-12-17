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


if __name__ == "__main__":
    unittest.main()
