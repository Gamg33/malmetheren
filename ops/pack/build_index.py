#!/usr/bin/env python3
"""Write pack/index.toml and refresh the index hash in pack/pack.toml (packwiz format 1.1.0).

Equivalent to `packwiz refresh`, so neither CI nor a contributor needs the packwiz binary.
Files listed in pack/.packwizignore (simple prefix / exact patterns) are left out of the index.
"""
import hashlib
import os
import re
import sys

PACK = sys.argv[1] if len(sys.argv) > 1 else "pack"
# Written only if the player does not have the file yet, so their own settings are never overwritten.
PRESERVE = {"options.txt"}


def ignored_patterns():
    pats = ["pack.toml", "index.toml", ".packwizignore"]
    p = os.path.join(PACK, ".packwizignore")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#"):
                pats.append(line.lstrip("/"))
    return pats


def is_ignored(rel, pats):
    name = rel.rsplit("/", 1)[-1]
    for p in pats:
        if p.endswith("/"):
            if rel.startswith(p) or ("/" + p) in ("/" + rel):
                return True
        elif "*" in p:
            rx = "^" + re.escape(p).replace(r"\*", "[^/]*") + "$"
            if re.match(rx, rel) or re.match(rx, name):
                return True
        elif rel == p or name == p:
            return True
    return False


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    pats = ignored_patterns()
    files = []
    for root, dirs, names in os.walk(PACK):
        dirs.sort()
        for n in sorted(names):
            full = os.path.join(root, n)
            rel = os.path.relpath(full, PACK).replace(os.sep, "/")
            if not is_ignored(rel, pats):
                files.append(rel)
    out = ['hash-format = "sha256"', ""]
    for rel in sorted(files):
        out += ["[[files]]", f'file = "{rel}"', f'hash = "{sha256(os.path.join(PACK, rel))}"']
        if rel.endswith(".pw.toml"):
            out.append("metafile = true")
        if rel in PRESERVE:
            out.append("preserve = true")
        out.append("")
    index_path = os.path.join(PACK, "index.toml")
    with open(index_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out))
    h = sha256(index_path)
    pack_toml = os.path.join(PACK, "pack.toml")
    text = open(pack_toml, encoding="utf-8").read()
    new = re.sub(r'(\[index\][^\[]*?hash = ")[0-9a-f]*(")', r"\g<1>" + h + r"\g<2>", text, flags=re.S)
    if new == text and h not in text:
        sys.exit("could not find [index] hash in pack.toml")
    with open(pack_toml, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(new)
    print(f"index.toml: {len(files)} files, sha256 {h}")


if __name__ == "__main__":
    main()
