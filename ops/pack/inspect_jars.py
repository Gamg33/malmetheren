#!/usr/bin/env python3
"""Download every resolved jar, verify its sha512, read the jar's own metadata, and write the lock.

Inputs : pack/manifest/resolved.json (from resolve.py), optional boot results (--boot-results file.json)
Outputs: jars in --cache (never committed), pack/manifest/mods.lock.json (schema v1, see SCHEMA.md),
         docs/compatibility/PACK_VERSIONS.md (human-readable table).
A jar whose hash does not match is a hard failure.
"""
import argparse
import datetime
import hashlib
import json
import os
import sys
import tomllib
import urllib.request
import zipfile

UA = "living-world-pack-resolver/1.0"


def download(url, dest, sha512):
    if os.path.exists(dest) and hashlib.sha512(open(dest, "rb").read()).hexdigest() == sha512:
        return
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    got = hashlib.sha512(data).hexdigest()
    if got != sha512:
        raise SystemExit(f"HASH MISMATCH {url}: expected {sha512}, got {got}")
    with open(dest, "wb") as fh:
        fh.write(data)


def read_jar(path):
    info = {"modIds": [], "modVersion": None, "jarLicense": None, "deps": [], "bundled": []}
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        meta = next((n for n in ("META-INF/neoforge.mods.toml", "META-INF/mods.toml") if n in names), None)
        if meta:
            try:
                toml = tomllib.loads(z.read(meta).decode("utf-8", "replace"))
            except tomllib.TOMLDecodeError as e:
                info["error"] = f"{meta}: {e}"
                toml = {}
            info["jarLicense"] = toml.get("license")
            for m in toml.get("mods", []):
                info["modIds"].append(m.get("modId"))
                info["modVersion"] = info["modVersion"] or m.get("version")
            for owner, deps in (toml.get("dependencies") or {}).items():
                for d in deps if isinstance(deps, list) else []:
                    info["deps"].append({
                        "owner": owner, "modId": d.get("modId"),
                        "type": (d.get("type") or ("required" if d.get("mandatory", True) else "optional")).lower(),
                        "range": d.get("versionRange", "*"), "side": d.get("side", "BOTH")})
        if "pack.mcmeta" in names:
            try:
                mc = json.loads(z.read("pack.mcmeta").decode("utf-8-sig")).get("pack", {})
                info["packFormat"] = {"pack_format": mc.get("pack_format"), "supported_formats": mc.get("supported_formats")}
            except ValueError:
                info["packFormat"] = "unreadable pack.mcmeta"
        if "META-INF/jarjar/metadata.json" in names:
            jj = json.loads(z.read("META-INF/jarjar/metadata.json"))
            for j in jj.get("jars", []):
                ident = j.get("identifier", {})
                info["bundled"].append(f"{ident.get('group')}:{ident.get('artifact')} {j.get('version', {}).get('artifactVersion')}")
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", default="pack")
    ap.add_argument("--cache", default=".cache/jars")
    ap.add_argument("--neoforge", default="21.1.268")
    ap.add_argument("--boot-results", help="JSON from boot_test.sh runs: {layer: {status, ...}}")
    ap.add_argument("--docs", default="docs/compatibility/PACK_VERSIONS.md")
    args = ap.parse_args()

    res = json.load(open(os.path.join(args.pack, "manifest", "resolved.json")))
    boot = json.load(open(args.boot_results)) if args.boot_results and os.path.exists(args.boot_results) else {}
    os.makedirs(args.cache, exist_ok=True)

    modid_to_lockid = {}
    for r in res["mods"]:
        dest = os.path.join(args.cache, r["filename"])
        download(r["url"], dest, r["sha512"])
        r["jar"] = read_jar(dest)
        for mid in r["jar"]["modIds"]:
            modid_to_lockid.setdefault(mid, r["slug"])

    mods = []
    missing = []
    side_errors = []
    # NeoForge refuses to start when a mandatory dependency is absent on that side. Check both install sets.
    for install, sides, dep_sides in (("client", ("both", "client"), ("BOTH", "CLIENT")),
                                      ("server", ("both", "server"), ("BOTH", "SERVER"))):
        present = {}
        for r in res["mods"]:
            if r["side"] in sides:
                for mid in r["jar"]["modIds"]:
                    present[mid] = r["slug"]
        for r in res["mods"]:
            if r["side"] not in sides:
                continue
            for d in r["jar"]["deps"]:
                if d["type"] != "required" or str(d["side"]).upper() not in dep_sides:
                    continue
                if d["modId"] in ("neoforge", "minecraft", "forge", "java") or d["modId"] in present:
                    continue
                if any(d["modId"].replace("_", "") in b.lower().replace("-", "").replace("_", "") for b in r["jar"]["bundled"]):
                    continue
                if d["modId"] in modid_to_lockid:
                    side_errors.append(f"{install}: {r['slug']} requires '{d['modId']}' but {modid_to_lockid[d['modId']]} is not installed on the {install}")
                # absent everywhere and not bundled: reported in `missing` below
    for r in res["mods"]:
        j = r["jar"]
        layer_ok = all(boot.get(str(l), {}).get("status") == "pass" for l in range(0, r["layer"] + 1)) if boot else False
        deps = []
        for d in j["deps"]:
            if d["modId"] in ("neoforge", "minecraft", "forge", "java") or d["type"] != "required":
                continue
            if d["modId"] in modid_to_lockid and modid_to_lockid[d["modId"]] != r["slug"]:
                deps.append({"id": modid_to_lockid[d["modId"]], "modId": d["modId"], "range": d["range"]})
            elif d["modId"] not in j["modIds"] and not any(
                    d["modId"].replace("_", "") in b.lower().replace("-", "").replace("_", "") for b in j["bundled"]):
                missing.append(f"{r['slug']} needs mod id '{d['modId']}' {d['range']} (side {d['side']}); not a separate jar in the pack (may be bundled: {', '.join(j['bundled']) or 'nothing bundled'})")
        mods.append({
            "id": r["slug"],
            "name": r["title"],
            "modId": (j["modIds"] or [r["slug"].replace("-", "_")])[0],
            "modIds": j["modIds"],
            "version": r["versionNumber"],
            "loader": "neoforge",
            "side": r["side"],
            "required": True,
            "layer": r["layer"],
            "autoDependencyOf": r["requiredBy"],
            "status": "candidate-unverified",
            "bootTested": layer_ok,
            "license": f"{r['license']} (Modrinth); jar says: {j['jarLicense'] or 'n/a'}. Distributed by Modrinth URL only, never re-hosted.",
            "sha512": r["sha512"],
            "source": {"project": r["page"], "modrinthProjectId": r["projectId"],
                       "modrinthVersionId": r["versionId"], "downloadUrl": r["url"], "filename": r["filename"]},
            "evidence": f"Modrinth version {r['versionNumber']} ({r['versionType']}, {r['datePublished'][:10] if r['datePublished'] else '?'}) for NeoForge {res['minecraft']}; sha512 checked on download; jar metadata read from the file. "
                        + ("Dedicated server boot passed for its layer." if layer_ok else "Boot not yet confirmed."),
            "type": r.get("type", "mod"),
            "packFormat": j.get("packFormat"),
            "bundledJars": j["bundled"],
            "declaredDependencies": j["deps"],
            "dependencies": deps,
        })

    lock = {
        "schemaVersion": 1,
        "generatedAt": datetime.date.today().isoformat(),
        "platform": {"minecraft": res["minecraft"], "loader": "neoforge", "loaderVersion": args.neoforge, "java": "21"},
        "notes": "Generated by ops/pack/inspect_jars.py from pack/mods/*.pw.toml. 'verified' still requires the in-game scenarios in tests/scenarios; bootTested only means a dedicated server started with this mod's layer.",
        "mods": mods,
        "unresolvedRequiredModIds": missing,
        "sideErrors": side_errors,
    }
    with open(os.path.join(args.pack, "manifest", "mods.lock.json"), "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2)
        fh.write("\n")

    lines = [
        "# Server pack versions (generated)",
        "",
        f"Generated {lock['generatedAt']} by `ops/pack/inspect_jars.py`. Minecraft {res['minecraft']}, NeoForge {args.neoforge}, Java 21.",
        "Edit `pack/mods.txt`, not this file. Boot column = a dedicated server with layers 0..N started and stopped cleanly in CI.",
        "",
        "| Layer | Mod | Version | Side | Mod ids in jar | License | Added because | Boot |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for m in mods:
        why = f"needed by {m['autoDependencyOf']}" if m["autoDependencyOf"] else "listed"
        lines.append(f"| {m['layer']} | [{m['name']}]({m['source']['project']}) | {m['version']} | {m['side']} | {', '.join(m['modIds']) or ('resource pack, format ' + str((m['packFormat'] or {}).get('pack_format')) if m['type'] == 'resourcepack' else '(datapack)')} | {m['license'].split(' (')[0]} | {why} | {'pass' if m['bootTested'] else '-'} |")
    if boot:
        lines += ["", "## Boot results", "", "| Layers | Result | Mods loaded | Time to Done | Notes |", "|---|---|---|---|---|"]
        for k in sorted(boot, key=int):
            b = boot[k]
            lines.append(f"| 0..{k} | {b.get('status')} | {b.get('modCount', '?')} | {b.get('doneIn', '?')} | {b.get('note', '')} |")
    if side_errors:
        lines += ["", "## Install-set errors (a side would refuse to start)", "", *[f"- {x}" for x in side_errors]]
    if missing:
        lines += ["", "## Required mod ids not found in any jar or bundle", "", *[f"- {x}" for x in missing]]
    if res.get("problems"):
        lines += ["", "## Resolver problems", "", *[f"- {x}" for x in res["problems"]]]
    os.makedirs(os.path.dirname(args.docs) or ".", exist_ok=True)
    with open(args.docs, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"{len(mods)} jars verified; {len(missing)} required mod ids not shipped separately")
    for x in missing:
        print("MISSING", x)
    for x in side_errors:
        print("SIDE ERROR", x)
    return 1 if (missing or side_errors) else 0


if __name__ == "__main__":
    sys.exit(main())
