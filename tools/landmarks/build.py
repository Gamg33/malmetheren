#!/usr/bin/env python3
"""Build landmark structure templates (and optional previews).

  python3 tools/landmarks/build.py                 # all sites -> datapack
  python3 tools/landmarks/build.py wayfarer_hall --preview out/
"""
import argparse
import importlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from lwbuild import mcdata  # noqa: E402
from sites import SITES  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
DATAPACK = os.path.join(REPO, "pack", "datapacks", "livingworld_landmarks")


def write_pack_meta():
    os.makedirs(DATAPACK, exist_ok=True)
    with open(os.path.join(DATAPACK, "pack.mcmeta"), "w") as f:
        json.dump({"pack": {"pack_format": mcdata.DATA_PACK_FORMAT,
                            "description": "Living World landmark templates (generated first passes)"}}, f, indent=2)
        f.write("\n")


def copy_functions():
    """Hand-written functions that go with the templates (tools/landmarks/functions -> livingworld:...)."""
    import shutil
    src = os.path.join(HERE, "functions")
    dst = os.path.join(DATAPACK, "data", "livingworld", "function")
    if os.path.isdir(src):
        shutil.copytree(src, dst, dirs_exist_ok=True)


def auto_scale(s):
    """Keep big sites readable without huge images: ~8 px/block for small builds, down to 3."""
    return max(3, min(8, round(600 / max(s.sx, s.sz))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sites", nargs="*", default=SITES)
    ap.add_argument("--preview", help="directory for PNG previews")
    ap.add_argument("--scale", type=int, default=0, help="pixels per block; 0 = pick from the site's size")
    ap.add_argument("--no-nbt", action="store_true")
    a = ap.parse_args()
    write_pack_meta()
    copy_functions()
    out_dir = os.path.join(DATAPACK, "data", "livingworld", "structure")
    os.makedirs(out_dir, exist_ok=True)
    report = {}
    for name in a.sites:
        t = time.time()
        mod = importlib.import_module(f"sites.{name}")
        s = mod.build()
        if not a.no_nbt:
            s.save(os.path.join(out_dir, f"{name}.nbt"))
        st = s.stats()
        report[name] = st
        msg = f"{name}: {st} built in {time.time() - t:.1f}s"
        if a.preview:
            from lwbuild import render
            os.makedirs(a.preview, exist_ok=True)
            cut = getattr(mod, "PREVIEW_CUT", None)
            scale = a.scale or auto_scale(s)
            render.contact_sheet(s, os.path.join(a.preview, f"{name}.png"), scale=scale, cut_y=cut)
            for extra_name, kw in getattr(mod, "EXTRA_VIEWS", {}).items():
                kw = dict(kw)
                sc = kw.pop("scale", scale)
                render.autocrop(render.render(s, scale=sc, **kw)).save(
                    os.path.join(a.preview, f"{name}_{extra_name}.png"))
            msg += f", preview {time.time() - t:.1f}s"
        print(msg)
    return report


if __name__ == "__main__":
    main()
