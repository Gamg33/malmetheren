#!/usr/bin/env python3
"""Fail if pack/index.toml names a file that is missing.

usage: check_index_files.py <pack-dir> [--git]
With --git, a file only counts if git tracks it or it is staged, which is what players will download.
"""
import os
import subprocess
import sys
import tomllib

pack = sys.argv[1]
use_git = "--git" in sys.argv
idx = tomllib.load(open(os.path.join(pack, "index.toml"), "rb"))
if use_git:
    tracked = set(subprocess.run(["git", "ls-files", "--cached", pack], capture_output=True, text=True, check=True).stdout.split())
missing = []
for f in idx["files"]:
    path = os.path.join(pack, f["file"]).replace(os.sep, "/")
    if (path not in tracked) if use_git else (not os.path.exists(path)):
        missing.append(f["file"])
for m in missing:
    print("MISSING", m)
print(f"{len(idx['files'])} index entries, {len(missing)} missing")
sys.exit(1 if missing else 0)
