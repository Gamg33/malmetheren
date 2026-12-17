"""Fetch and cache vanilla 1.21.1 reference data used for validation and previews.

Source: misode/mcmeta (generated reports from the official game). Nothing fetched here is
committed to the repository; it lives in ~/.cache/livingworld/mcmeta.
"""
import json
import os
import urllib.request

MC_VERSION = "1.21.1"
DATA_VERSION = 3955
DATA_PACK_FORMAT = 48
BASE = "https://raw.githubusercontent.com/misode/mcmeta"
CACHE = os.path.expanduser(os.environ.get("LW_MCMETA_CACHE", "~/.cache/livingworld/mcmeta"))


def _fetch(branch, path):
    local = os.path.join(CACHE, branch, path)
    if not os.path.exists(local):
        os.makedirs(os.path.dirname(local), exist_ok=True)
        url = f"{BASE}/{branch}/{path}"
        with urllib.request.urlopen(url, timeout=60) as r:
            data = r.read()
        with open(local + ".part", "wb") as f:
            f.write(data)
        os.replace(local + ".part", local)
    return local


def version_info():
    with open(_fetch(f"{MC_VERSION}-summary", "version.json")) as f:
        return json.load(f)


def block_states():
    """{block_id: [ {prop: [values]}, {prop: default} ]}"""
    with open(_fetch(f"{MC_VERSION}-summary", "blocks/data.json")) as f:
        return json.load(f)


def block_definitions():
    with open(_fetch(f"{MC_VERSION}-summary", "assets/block_definition/data.min.json")) as f:
        return json.load(f)


def block_models():
    with open(_fetch(f"{MC_VERSION}-summary", "assets/model/data.min.json")) as f:
        return json.load(f)


def texture_path(name):
    """name like 'block/stone_bricks' -> local png path (or None if missing)."""
    try:
        return _fetch(f"{MC_VERSION}-assets", f"assets/minecraft/textures/{name}.png")
    except Exception:
        return None
