#!/usr/bin/env python3
"""Resolve pack/mods.txt against Modrinth into pinned packwiz metafiles (pack/mods/<slug>.pw.toml).

Rules
- A mod that already has a .pw.toml keeps its pinned version unless mods.txt names a different exact
  version, or --upgrade is given. "latest" is resolved once and then frozen.
- Required Modrinth dependencies are added automatically (marked auto) in the layer of the first mod
  that needs them. Metafiles of mods no longer reachable from mods.txt are deleted.
- Only versions published for loader "neoforge" and game version MC_VERSION are considered.
- Writes pack/mods/*.pw.toml and pack/manifest/resolved.json (input for jar inspection and boot tests).

Needs network access to api.modrinth.com (run in GitHub Actions; the cloud dev host blocks it).
Standard library only.
"""
import argparse
import json
import os
import re
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.modrinth.com/v2"
MC_VERSION = "1.21.1"
LOADER = "neoforge"
UA = "living-world-pack-resolver/1.0"
SIDES = {"both", "client", "server"}


def get(path, params=None, tries=4):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 429 or e.code >= 500:
                time.sleep(2 ** attempt * 2)
                continue
            raise
        except urllib.error.URLError:
            time.sleep(2 ** attempt * 2)
    raise RuntimeError(f"giving up on {url}")


def parse_mods_txt(path):
    entries = []
    for n, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) not in (3, 4):
            sys.exit(f"{path}:{n}: expected '<layer> <slug> <version> [side]', got: {raw.strip()}")
        layer, slug, version = parts[:3]
        side = parts[3] if len(parts) == 4 else None
        if not layer.isdigit():
            sys.exit(f"{path}:{n}: layer must be a number")
        if side and side not in SIDES:
            sys.exit(f"{path}:{n}: side must be one of {sorted(SIDES)}")
        entries.append({"layer": int(layer), "slug": slug, "want": version, "side": side, "line": n})
    return entries


def read_pin(pack_dir, slug):
    p = next((q for q in (os.path.join(pack_dir, f, slug + ".pw.toml") for f in FOLDERS.values()) if os.path.exists(q)), "")
    if not os.path.exists(p):
        return None
    with open(p, "rb") as fh:
        data = tomllib.load(fh)
    return data.get("update", {}).get("modrinth", {}).get("version")


def version_matches(version_number, want):
    if version_number == want:
        return True
    return re.search(r"(?<![0-9.])" + re.escape(want) + r"(?![0-9])", version_number) is not None


FOLDERS = {"mod": "mods", "resourcepack": "resourcepacks"}


def compatible_versions(project_id, project_type="mod"):
    loader = LOADER if project_type == "mod" else "minecraft"
    vs = get(f"/project/{project_id}/version",
             {"loaders": json.dumps([loader]), "game_versions": json.dumps([MC_VERSION])}) or []
    return [v for v in vs if loader in v.get("loaders", []) and MC_VERSION in v.get("game_versions", [])]


def choose(versions, want, pinned_id, upgrade):
    """Pick a version. Returns (version, how)."""
    if want != "latest":
        exact = [v for v in versions if v["version_number"] == want]
        loose = [v for v in versions if version_matches(v["version_number"], want)]
        hit = (exact or loose or [None])[0]
        return hit, "pinned in mods.txt"
    if pinned_id and not upgrade:
        for v in versions:
            if v["id"] == pinned_id:
                return v, "kept existing pin"
        v = get(f"/version/{pinned_id}")
        if v:
            return v, "kept existing pin"
    releases = [v for v in versions if v.get("version_type") == "release"]
    pool = releases or versions
    if not pool:
        return None, "no version"
    return pool[0], "newest release" if releases else "newest (no stable release exists)"


def default_side(project):
    cs, ss = project.get("client_side"), project.get("server_side")
    if ss == "unsupported":
        return "client"
    if cs == "unsupported":
        return "server"
    return "both"


def toml_str(s):
    return json.dumps(s, ensure_ascii=False)


def write_metafile(pack_dir, slug, project, version, side):
    mods_dir = os.path.join(pack_dir, FOLDERS.get(project.get("project_type"), "mods"))
    os.makedirs(mods_dir, exist_ok=True)
    files = version["files"]
    f = next((x for x in files if x.get("primary")), files[0])
    text = (
        f"name = {toml_str(project['title'])}\n"
        f"filename = {toml_str(f['filename'])}\n"
        f"side = {toml_str(side)}\n\n"
        f"[download]\n"
        f"url = {toml_str(f['url'])}\n"
        f"hash-format = \"sha512\"\n"
        f"hash = {toml_str(f['hashes']['sha512'])}\n\n"
        f"[update]\n"
        f"[update.modrinth]\n"
        f"mod-id = {toml_str(project['id'])}\n"
        f"version = {toml_str(version['id'])}\n"
    )
    path = os.path.join(mods_dir, slug + ".pw.toml")
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != text:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", default="pack")
    ap.add_argument("--upgrade", action="store_true", help="re-resolve 'latest' entries to the newest release")
    args = ap.parse_args()

    pack_dir = args.pack
    entries = parse_mods_txt(os.path.join(args.pack, "mods.txt"))

    resolved = {}   # project_id -> record
    problems = []
    queue = [dict(e, auto=False, parent=None) for e in entries]
    while queue:
        e = queue.pop(0)
        project = get(f"/project/{urllib.parse.quote(e['slug'])}")
        if not project:
            hits = get("/search", {"query": e["slug"], "facets": json.dumps(
                [[f"categories:{LOADER}"], [f"versions:{MC_VERSION}"]]), "limit": 5}) or {"hits": []}
            sugg = ", ".join(h["slug"] for h in hits["hits"]) or "none"
            problems.append(f"{e['slug']}: no such Modrinth project (suggestions: {sugg})")
            continue
        pid = project["id"]
        if pid in resolved:
            r = resolved[pid]
            r["layer"] = min(r["layer"], e["layer"])
            if e.get("parentSide") == "both" and r["side"] != "both" and r["auto"]:
                r["side"] = "both"
                write_metafile(pack_dir, r["slug"], r["_project"], r["_version"], "both")
            if not e["auto"] and r["auto"]:
                problems.append(f"{e['slug']}: also listed explicitly; resolve order put it after an auto dependency")
            continue
        slug = project["slug"]
        ptype = project.get("project_type", "mod")
        if ptype not in FOLDERS:
            problems.append(f"{slug}: project type '{ptype}' is not supported (mods and resource packs only)")
            continue
        versions = compatible_versions(pid, ptype)
        version, how = choose(versions, e["want"], read_pin(pack_dir, slug), args.upgrade)
        if not version:
            avail = ", ".join(v["version_number"] for v in versions[:8]) or "none"
            problems.append(f"{slug}: no {'NeoForge ' if ptype == 'mod' else ''}{MC_VERSION} {ptype} version matching '{e['want']}' (available: {avail})")
            continue
        side = e["side"] or ("client" if ptype == "resourcepack" else default_side(project))
        if e["auto"] and e.get("parentSide") == "both":
            # NeoForge checks mods.toml dependencies on both sides, so a library required by a mod that
            # players install must be installed by players too, even if Modrinth calls it server-only.
            side = "both"
        f = write_metafile(pack_dir, slug, project, version, side)
        lic = project.get("license") or {}
        resolved[pid] = {
            "slug": slug, "type": ptype, "title": project["title"], "projectId": pid, "versionId": version["id"],
            "versionNumber": version["version_number"], "versionType": version.get("version_type"),
            "datePublished": version.get("date_published"), "how": how,
            "layer": e["layer"], "side": side, "auto": e["auto"], "requiredBy": e["parent"],
            "filename": f["filename"], "url": f["url"], "sha512": f["hashes"]["sha512"],
            "size": f.get("size"), "license": lic.get("id") or lic.get("name") or "unknown",
            "licenseUrl": lic.get("url"), "clientSide": project.get("client_side"),
            "serverSide": project.get("server_side"),
            "page": f"https://modrinth.com/mod/{slug}",
            "dependencies": version.get("dependencies", []),
            "_project": project, "_version": version,
        }
        for d in version.get("dependencies", []):
            if d.get("dependency_type") == "required" and d.get("project_id"):
                queue.append({"layer": e["layer"], "slug": d["project_id"], "want": "latest", "side": None,
                              "auto": True, "parent": slug, "parentSide": side, "line": None})

    # incompatibilities declared on Modrinth
    ids = set(resolved)
    for r in resolved.values():
        for d in r["dependencies"]:
            if d.get("dependency_type") == "incompatible" and d.get("project_id") in ids:
                problems.append(f"{r['slug']} declares itself incompatible with {resolved[d['project_id']]['slug']}")

    keep = {f"{FOLDERS[r['type']]}/{r['slug']}.pw.toml" for r in resolved.values()}
    for folder in FOLDERS.values():
        d = os.path.join(pack_dir, folder)
        for name in (os.listdir(d) if os.path.isdir(d) else []):
            if name.endswith(".pw.toml") and f"{folder}/{name}" not in keep and not problems:
                os.remove(os.path.join(d, name))
                print(f"removed stale {folder}/{name}")

    # Resource packs listed in mods.txt are switched on for new players: options.txt is shipped with
    # preserve = true (see build_index.py), so packwiz writes it only when the player has none yet.
    rps = [r for r in sorted(resolved.values(), key=lambda r: (r["layer"], r["slug"])) if r["type"] == "resourcepack"]
    opts = os.path.join(pack_dir, "options.txt")
    if rps:
        with open(opts, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("version:3955\n")  # 1.21.1 data version, so no options data-fixers run on this file
            fh.write("resourcePacks:" + json.dumps(["vanilla", "mod_resources"] + [f"file/{r['filename']}" for r in rps],
                                                   separators=(",", ":")) + "\n")
    elif os.path.exists(opts):
        os.remove(opts)

    for r in resolved.values():
        r.pop("_project", None); r.pop("_version", None)
    out = {"minecraft": MC_VERSION, "loader": LOADER,
           "mods": sorted(resolved.values(), key=lambda r: (r["layer"], r["auto"], r["slug"])),
           "problems": problems}
    with open(os.path.join(args.pack, "manifest", "resolved.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    for r in out["mods"]:
        print(f"L{r['layer']} {r['slug']:32} {r['versionNumber']:32} {r['side']:6} {'auto<-' + r['requiredBy'] if r['auto'] else ''} ({r['how']})")
    for p in problems:
        print("PROBLEM", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
