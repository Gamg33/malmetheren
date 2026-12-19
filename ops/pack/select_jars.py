#!/usr/bin/env python3
"""Copy the server-side jars for layers 0..N from the jar cache into a directory.

usage: select_jars.py <resolved.json> <jar-cache> <max-layer> <out-dir>
Prints the highest layer number in the pack when called as: select_jars.py <resolved.json> --max-layer
"""
import json
import os
import shutil
import sys

res = json.load(open(sys.argv[1]))
if sys.argv[2] == "--max-layer":
    print(max([m["layer"] for m in res["mods"]] or [0]))
    sys.exit(0)
cache, top, out = sys.argv[2], int(sys.argv[3]), sys.argv[4]
os.makedirs(out, exist_ok=True)
n = 0
for m in res["mods"]:
    if m["layer"] <= top and m["side"] in ("both", "server"):
        shutil.copy2(os.path.join(cache, m["filename"]), os.path.join(out, m["filename"]))
        n += 1
print(f"layers 0..{top}: {n} server jars")
