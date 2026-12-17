#!/usr/bin/env python3
"""Validate pack/manifest/mods.lock.json without third-party packages.

Checks required fields, enum values, unique ids, dependency references, and that any
entry marked "verified" carries a sha512 and a download URL. Exit code 1 on any error.
"""
import json
import re
import sys

STATUSES = {"verified", "candidate-unverified", "rejected"}
SIDES = {"both", "client", "server"}
REQUIRED = ["id", "name", "modId", "version", "loader", "side", "required", "status", "license", "source"]


def main(path: str) -> int:
    with open(path, encoding="utf-8") as fh:
        lock = json.load(fh)
    errors = []
    if lock.get("schemaVersion") != 1:
        errors.append("schemaVersion must be 1")
    for key in ("minecraft", "loader", "loaderVersion", "java"):
        if not lock.get("platform", {}).get(key):
            errors.append(f"platform.{key} missing")
    mods = lock.get("mods", [])
    ids = [m.get("id") for m in mods]
    if len(ids) != len(set(ids)):
        errors.append("duplicate mod ids")
    known = set(ids)
    for m in mods:
        mid = m.get("id", "?")
        for f in REQUIRED:
            if f not in m or m[f] in (None, ""):
                errors.append(f"{mid}: missing {f}")
        if m.get("status") not in STATUSES:
            errors.append(f"{mid}: status must be one of {sorted(STATUSES)}")
        if m.get("side") not in SIDES:
            errors.append(f"{mid}: side must be one of {sorted(SIDES)}")
        if not re.fullmatch(r"[a-z][a-z0-9_]{1,63}", str(m.get("modId", ""))):
            errors.append(f"{mid}: modId is not a valid NeoForge mod id")
        if m.get("status") == "verified":
            if not re.fullmatch(r"[0-9a-f]{128}", str(m.get("sha512", ""))):
                errors.append(f"{mid}: verified entries need a sha512")
            if not m.get("source", {}).get("downloadUrl"):
                errors.append(f"{mid}: verified entries need source.downloadUrl")
        for dep in m.get("dependencies", []):
            if dep.get("id") not in known:
                errors.append(f"{mid}: dependency {dep.get('id')} is not in the lock file")
    for e in errors:
        print("ERROR", e)
    verified = sum(1 for m in mods if m.get("status") == "verified")
    print(f"{len(mods)} entries, {verified} verified, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "pack/manifest/mods.lock.json"))
