#!/usr/bin/env python3
"""Living World questline generator.

Source of truth:  pack/questline/catalog.toml + pack/questline/chapters/*.toml   (hand-written, reviewed in PRs)
Output:           pack/config/heracles/quests/<chapter>/<chapter>.<quest>.json   (Odyssey Quests / Heracles 2.x)
                  pack/config/heracles/groups.txt, pack/config/heracles/group_settings.json
                  pack/datapacks/livingworld_quests/   (landmark discovery markers, namespace lwq)
                  docs/design/QUESTLINE_INDEX.md        (every quest, generated)

Never edit the generated files by hand: change the TOML and run
    python3 tools/quests/build_quests.py            # write everything
    python3 tools/quests/build_quests.py --check    # CI: fail if generated files are out of date
    python3 tools/quests/build_quests.py --registry tools/quests/registry/vanilla-1.21.1.json \
        --registry pack/manifest/item-registry.json --strict      # fail on any unknown id
    python3 tools/quests/build_quests.py --dump-registry <dir-with-mod-jars> <out.json>

The JSON shape follows the Heracles 1.21.1 codecs (terrarium-earth/Heracles branch 1.21.1, mod version 2.0.3):
Quest{display, settings, dependencies, tasks, rewards}; see docs/decisions/0008-questline-on-odyssey-quests.md.
Pure standard library (Python 3.11+ for tomllib), so it runs anywhere without installing anything.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import sys
import tomllib
import zipfile
from dataclasses import dataclass, field

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SRC = os.path.join(ROOT, "pack", "questline")
OUT_CFG = os.path.join(ROOT, "pack", "config", "heracles")
OUT_DP = os.path.join(ROOT, "pack", "datapacks", "livingworld_quests")
OUT_INDEX = os.path.join(ROOT, "docs", "design", "QUESTLINE_INDEX.md")

SCHEMA_VERSION = 1
X_STEP, Y_STEP = 36, 30          # pixels between quest icons in the Heracles tree view
DENOMS = [("sun", 4096), ("crown", 512), ("cog", 64), ("sprocket", 16), ("bevel", 8), ("spur", 1)]
COIN_NS = "numismatics"
ID_RX = re.compile(r"^[a-z0-9_]+$")
RL_RX = re.compile(r"^#?[a-z0-9_.-]+:[a-z0-9_./-]+$")


class QuestError(Exception):
    pass


# --------------------------------------------------------------------------------------------- model
@dataclass
class Quest:
    chapter: str
    key: str
    title: str
    icon: str
    text: list[str]
    deps: list[str]
    tasks: list[dict]
    rewards: list[dict]
    subtitle: str = ""
    repeatable: bool = False
    notify: bool = False
    hidden: str = "LOCKED"
    row: int | None = None
    col: int | None = None
    pos: tuple[int, int] | None = None
    tags: list[str] = field(default_factory=list)
    coin_value: int = 0
    xp_value: int = 0
    bridges: list[str] = field(default_factory=list)

    @property
    def qid(self) -> str:
        return f"{self.chapter}.{self.key}"


@dataclass
class Chapter:
    key: str
    title: str
    icon: str
    order: int
    summary: str
    kind: str
    reveal: str
    quests: list[Quest] = field(default_factory=list)
    source: str = ""


# --------------------------------------------------------------------------------------------- helpers
def rl(s: str) -> str:
    """Normalise a resource location: 'stone' -> 'minecraft:stone', keeps '#tags'."""
    tag = s.startswith("#")
    body = s[1:] if tag else s
    if ":" not in body:
        body = "minecraft:" + body
    out = ("#" if tag else "") + body
    if not RL_RX.match(out):
        raise QuestError(f"bad resource location '{s}'")
    return out


def text_component(s: str) -> str:
    """Heracles stores titles with ComponentSerialization.FLAT_CODEC: a JSON text component inside a string."""
    return json.dumps({"text": s}, ensure_ascii=False)


def stack(item: str, count: int = 1, components: dict | None = None) -> dict:
    out = {"id": rl(item), "count": int(count)}
    if components:
        out["components"] = components
    return out


def icon(item: str) -> dict:
    return {"type": "heracles:item", "item": stack(item)}


def coins(spurs: int) -> list[tuple[str, int]]:
    out, left = [], int(spurs)
    for name, value in DENOMS:
        n, left = divmod(left, value)
        if n:
            out.append((f"{COIN_NS}:{name}", n))
    return out


def stable_key(*parts: str) -> str:
    return hashlib.sha1("/".join(parts).encode()).hexdigest()[:8]


# --------------------------------------------------------------------------------------------- DSL
class Dsl:
    """Parses the one-line task and reward shorthand used in chapter files (documented in pack/questline/README.md)."""

    def __init__(self, catalog: dict):
        self.cat = catalog
        self.bridges = catalog.get("bridge", {})
        self.items = catalog.get("item", {})
        self.crates = catalog.get("crate", {})
        self.landmarks = catalog.get("landmark", {})
        self.refs: list[tuple[str, str, str]] = []   # (kind, id, where)

    def ref(self, kind: str, rid: str, where: str) -> str:
        rid = rl(rid)
        self.refs.append((("tag/" + kind) if rid.startswith("#") else kind, rid.lstrip("#"), where))
        return rid

    # ---- tasks
    def task(self, spec, q: Quest, idx: int) -> tuple[str, dict]:
        where = f"{q.qid} task {idx + 1}"
        if isinstance(spec, dict):            # raw Heracles JSON escape hatch
            return spec.get("_key", f"t{idx + 1}"), {k: v for k, v in spec.items() if k != "_key"}
        spec = spec.strip()
        title = ""
        if " :: " in spec:                     # optional custom title: "item minecraft:bread 8 :: Bake bread"
            spec, title = (p.strip() for p in spec.split(" :: ", 1))
        if spec.startswith("any:") or spec.startswith("any "):
            inner = spec.split(":", 1)[1] if spec.startswith("any:") else spec[4:]
            parts = [p.strip() for p in inner.split("|") if p.strip()]
            if len(parts) < 2:
                raise QuestError(f"{where}: 'any' needs at least two alternatives separated by |")
            sub = {}
            for j, p in enumerate(parts):
                k, t = self.task(p, q, idx * 10 + j)
                sub[f"alt{j + 1}"] = t
            out = {"type": "heracles:composite", "amount": 1, "tasks": sub}
            if title:
                out["title"] = title
            return f"t{idx + 1}", out
        words = spec.split()
        verb, args = words[0], words[1:]
        out = self._task(verb, args, q, where)
        if title:
            out["title"] = title
        return f"t{idx + 1}", out

    def _num(self, args, i, default, where):
        if len(args) > i:
            try:
                return int(args[i])
            except ValueError:
                raise QuestError(f"{where}: expected a number, got '{args[i]}'")
        return default

    def _task(self, verb, args, q: Quest, where) -> dict:
        need = lambda n: (_ for _ in ()).throw(QuestError(f"{where}: '{verb}' needs {n} argument(s)")) if len(args) < n else None
        if verb in ("item", "submit", "consume"):
            need(1)
            mode = {"item": "AUTOMATIC", "submit": "MANUAL", "consume": "CONSUME"}[verb]
            return {"type": "heracles:item", "item": self.ref("item", args[0], where),
                    "amount": self._num(args, 1, 1, where), "collection": mode}
        if verb == "kill":
            need(1)
            return {"type": "heracles:kill_entity", "entity": {"type": self.ref("entity_type", args[0], where)},
                    "amount": self._num(args, 1, 1, where)}
        if verb == "biome":
            need(1)
            return {"type": "heracles:biome", "biomes": self.ref("biome", args[0], where)}
        if verb == "structure":
            need(1)
            return {"type": "heracles:structure", "structures": self.ref("structure", args[0], where)}
        if verb == "dimension":
            need(1)
            return {"type": "heracles:changed_dimension", "to": self.ref("dimension", args[0], where)}
        if verb == "advancement":
            need(1)
            return {"type": "heracles:advancement", "advancements": [self.ref("advancement", a, where) for a in args]}
        if verb == "stat":
            need(2)
            return {"type": "heracles:stat", "stat": self.ref("custom_stat", args[0], where), "target": self._num(args, 1, 1, where)}
        if verb == "xp":
            need(1)
            return {"type": "heracles:xp", "amount": self._num(args, 0, 1, where), "xpType": "LEVEL", "collectionType": "AUTOMATIC"}
        if verb == "use":
            need(1)
            return {"type": "heracles:item_use", "item": self.ref("item", args[0], where)}
        if verb == "interact":
            need(1)
            return {"type": "heracles:item_interaction", "item": self.ref("item", args[0], where)}
        if verb == "block":
            need(1)
            return {"type": "heracles:block_interaction", "block": self.ref("item", args[0], where)}  # validated as an item id
        if verb == "talk":
            need(1)
            return {"type": "heracles:entity_interaction", "entity": self.ref("entity_type", args[0], where)}
        if verb == "check":
            return {"type": "heracles:check"}
        if verb == "height":                    # stand at or above a Y level (any dimension)
            need(1)
            y = self._num(args, 0, 0, where)
            return {"type": "heracles:location", "title": f"Reach height Y {y}",
                    "icon": icon("minecraft:feather"), "description": {"text": f"Be at Y {y} or higher."},
                    "predicate": {"position": {"y": {"min": float(y)}}}}
        if verb == "travel":                    # travel <stat> <km>: walk / sprint / boat / horse / aviate / fly
            need(2)
            stat = {"walk": "walk_one_cm", "sprint": "sprint_one_cm", "boat": "boat_one_cm", "horse": "horse_one_cm",
                    "aviate": "aviate_one_cm", "fly": "fly_one_cm", "swim": "swim_one_cm", "minecart": "minecart_one_cm"}.get(args[0])
            if not stat:
                raise QuestError(f"{where}: travel mode '{args[0]}' unknown")
            return {"type": "heracles:stat", "stat": self.ref("custom_stat", stat, where), "target": self._num(args, 1, 1, where) * 100000}
        if verb == "discover":
            need(1)
            lm = args[0]
            if lm not in self.landmarks:
                raise QuestError(f"{where}: unknown landmark '{lm}' (add it to [landmark] in catalog.toml)")
            return self._event(f"discover.{lm}", q, where, f"Discover {self.landmarks[lm]['name']}")
        if verb == "event":
            need(1)
            return self._event(args[0], q, where, None)
        raise QuestError(f"{where}: unknown task verb '{verb}'")

    def _event(self, name: str, q: Quest, where: str, default_title: str | None) -> dict:
        base = name.split(".")[0] if not name.startswith("discover.") else "discover"
        b = self.bridges.get(name) or self.bridges.get(base)
        if b is None:
            raise QuestError(f"{where}: event '{name}' is not declared in [bridge] of catalog.toml")
        value = f"lw.{name}"
        q.bridges.append(value)
        title = default_title or b.get("title", name)
        dummy = {"type": "heracles:dummy", "value": value, "title": title,
                 "icon": icon(b.get("icon", "minecraft:paper")), "description": b.get("desc", "")}
        if b.get("status", "pending") == "live":
            return dummy
        # Not tracked automatically yet: the event or an honour-system tick box completes the task.
        return {"type": "heracles:composite", "amount": 1, "title": title + " (honour system until tracked)",
                "tasks": {"event": dummy, "honour": {"type": "heracles:check", "title": "I did this (tick when done)"}}}

    # ---- rewards
    def reward(self, spec, q: Quest, idx: int) -> dict[str, dict]:
        where = f"{q.qid} reward {idx + 1}"
        if isinstance(spec, dict):
            return {spec.get("_key", f"r{idx + 1}"): {k: v for k, v in spec.items() if k != "_key"}}
        spec = spec.strip()
        words = spec.split()
        verb, args = words[0], words[1:]
        if verb == "coins":
            n = self._num(args, 0, 0, where)
            q.coin_value += n
            return {f"r{idx + 1}{c[0]}": {"type": "heracles:item", "item": stack(f"{COIN_NS}:{name.split(':')[1]}", cnt)}
                    for c, (name, cnt) in zip("abcdef", coins(n))}
        if verb == "xp":
            n = self._num(args, 0, 0, where)
            q.xp_value += n
            return {f"r{idx + 1}": {"type": "heracles:xp", "xptype": "POINTS", "amount": n}}
        if verb == "levels":
            return {f"r{idx + 1}": {"type": "heracles:xp", "xptype": "LEVEL", "amount": self._num(args, 0, 1, where)}}
        if verb == "item":
            return {f"r{idx + 1}": {"type": "heracles:item", "item": self._stack(args, where)}}
        if verb == "crate":
            if not args or args[0] not in self.crates:
                raise QuestError(f"{where}: unknown crate '{' '.join(args)}'")
            c = self.crates[args[0]]
            sub = {}
            for j, entry in enumerate(c["pick"]):
                sub[f"o{j + 1}"] = {"type": "heracles:item", "item": self._stack(entry.split(), where)}
            return {f"r{idx + 1}": {"type": "heracles:selectable", "title": c["title"], "amount": c.get("amount", 1),
                                    "icon": icon(c.get("icon", "minecraft:chest")), "rewards": sub}}
        if verb == "choice":
            # choice <n>: item a 4 | item b 8
            head, _, body = spec.partition(":")
            n = self._num(head.split()[1:], 0, 1, where)
            sub = {}
            for j, entry in enumerate(p.strip() for p in body.split("|") if p.strip()):
                w = entry.split()
                if w[0] != "item":
                    raise QuestError(f"{where}: choice entries must be 'item ...'")
                sub[f"o{j + 1}"] = {"type": "heracles:item", "item": self._stack(w[1:], where)}
            return {f"r{idx + 1}": {"type": "heracles:selectable", "title": "Choose your reward", "amount": n, "rewards": sub}}
        if verb == "cmd":
            return {f"r{idx + 1}": {"type": "heracles:command", "command": spec[4:].strip()}}
        if verb == "announce":
            msg = spec[len("announce"):].strip()
            cmd = ("tellraw @a [{\"text\":\"\u2726 \",\"color\":\"gold\"},{\"selector\":\"@s\",\"color\":\"yellow\"},"
                   + json.dumps({"text": " " + msg, "color": "gold"}) + "]")
            return {f"r{idx + 1}": {"type": "heracles:command", "title": "Announced to the realm", "command": cmd}}
        raise QuestError(f"{where}: unknown reward verb '{verb}'")

    def _stack(self, args, where) -> dict:
        if not args:
            raise QuestError(f"{where}: item needs an id")
        if args[0].startswith("@"):
            key = args[0][1:]
            if key not in self.items:
                raise QuestError(f"{where}: unknown named item '@{key}' (add it to [item] in catalog.toml)")
            it = self.items[key]
            comps = {"minecraft:custom_name": {"text": it["name"], "italic": False, "color": it.get("color", "gold")}}
            if it.get("lore"):
                comps["minecraft:lore"] = [{"text": line, "italic": True, "color": "gray"} for line in it["lore"]]
            if it.get("glint"):
                comps["minecraft:enchantment_glint_override"] = True
            if it.get("rarity"):
                comps["minecraft:rarity"] = it["rarity"]
            count = self._num(args, 1, it.get("count", 1), where)
            return stack(self.ref("item", it["id"], where), count, comps)
        return stack(self.ref("item", args[0], where), self._num(args, 1, 1, where))


# --------------------------------------------------------------------------------------------- loading
def paragraphs(text: str) -> list[str]:
    """Source lines are wrapped for readability; join them into paragraphs. A line that ends a sentence
    (. ! ? :) or a blank line ends a paragraph, so each sentence group shows as one line in the quest book."""
    out, cur = [], []
    for ln in text.strip().split("\n"):
        ln = ln.strip()
        if not ln:
            if cur:
                out.append(" ".join(cur))
                cur = []
            continue
        cur.append(ln)
        if ln[-1] in ".!?:":
            out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def load_sources(src: str = SRC) -> tuple[dict, list[Chapter]]:
    with open(os.path.join(src, "catalog.toml"), "rb") as fh:
        catalog = tomllib.load(fh)
    chapters = []
    cdir = os.path.join(src, "chapters")
    for name in sorted(os.listdir(cdir)):
        if not name.endswith(".toml"):
            continue
        with open(os.path.join(cdir, name), "rb") as fh:
            data = tomllib.load(fh)
        c = data.get("chapter") or {}
        for req in ("id", "title", "icon", "order"):
            if req not in c:
                raise QuestError(f"{name}: [chapter] is missing '{req}'")
        if not ID_RX.match(c["id"]):
            raise QuestError(f"{name}: chapter id '{c['id']}' must be lowercase letters, digits, _")
        ch = Chapter(c["id"], c["title"], c["icon"], int(c["order"]), c.get("summary", ""),
                     c.get("kind", "guild"), c.get("reveal", "always"), source=name)
        for i, qd in enumerate(data.get("q", [])):
            where = f"{name} quest #{i + 1}"
            for req in ("id", "title", "icon"):
                if req not in qd:
                    raise QuestError(f"{where}: missing '{req}'")
            if not ID_RX.match(qd["id"]):
                raise QuestError(f"{where}: quest id '{qd['id']}' must be lowercase letters, digits, _")
            text = qd.get("text", "")
            lines = paragraphs(text) if isinstance(text, str) else list(text)
            deps = qd.get("deps", [])
            if isinstance(deps, str):
                deps = [deps]
            hidden = qd.get("hidden") or ("IN_PROGRESS" if ch.reveal == "unlocked" else "LOCKED")
            ch.quests.append(Quest(
                chapter=ch.key, key=qd["id"], title=qd["title"], icon=qd["icon"], text=lines,
                deps=[d if "." in d else f"{ch.key}.{d}" for d in deps],
                tasks=qd.get("tasks", []), rewards=qd.get("rewards", []), subtitle=qd.get("subtitle", ""),
                repeatable=bool(qd.get("repeatable", False)), notify=bool(qd.get("notify", False)),
                hidden=hidden, row=qd.get("row"), col=qd.get("col"),
                pos=tuple(qd["pos"]) if "pos" in qd else None, tags=qd.get("tags", [])))
        chapters.append(ch)
    chapters.sort(key=lambda c: (c.order, c.key))
    return catalog, chapters


# --------------------------------------------------------------------------------------------- validation
def validate_graph(chapters: list[Chapter]) -> list[str]:
    problems = []
    seen_chapters = set()
    allq: dict[str, Quest] = {}
    for ch in chapters:
        if ch.key in seen_chapters:
            problems.append(f"duplicate chapter id {ch.key}")
        seen_chapters.add(ch.key)
        for q in ch.quests:
            if q.qid in allq:
                problems.append(f"duplicate quest id {q.qid}")
            allq[q.qid] = q
            if not q.tasks:
                problems.append(f"{q.qid}: has no tasks")
            if not q.text:
                problems.append(f"{q.qid}: has no description text")
    for q in allq.values():
        for d in q.deps:
            if d not in allq:
                problems.append(f"{q.qid}: depends on unknown quest {d}")
            if d == q.qid:
                problems.append(f"{q.qid}: depends on itself")
    # cycles (iterative DFS)
    state: dict[str, int] = {}
    for start in allq:
        if state.get(start):
            continue
        stackq = [(start, iter(allq[start].deps))]
        state[start] = 1
        path = [start]
        while stackq:
            node, it = stackq[-1]
            nxt = next(it, None)
            if nxt is None:
                state[node] = 2
                stackq.pop()
                path.pop()
                continue
            if nxt not in allq:
                continue
            if state.get(nxt) == 1:
                problems.append("dependency cycle: " + " -> ".join(path[path.index(nxt):] + [nxt]))
                continue
            if not state.get(nxt):
                state[nxt] = 1
                path.append(nxt)
                stackq.append((nxt, iter(allq[nxt].deps)))
    # every quest reachable from a root (a quest with no deps)
    roots = [q.qid for q in allq.values() if not q.deps]
    if not problems:
        reach, frontier = set(roots), list(roots)
        children: dict[str, list[str]] = {}
        for q in allq.values():
            for d in q.deps:
                children.setdefault(d, []).append(q.qid)
        while frontier:
            n = frontier.pop()
            for c in children.get(n, []):
                if c not in reach and all(d in reach for d in allq[c].deps):
                    reach.add(c)
                    frontier.append(c)
        # a quest whose deps are all reachable is reachable; repeat to fixpoint
        changed = True
        while changed:
            changed = False
            for q in allq.values():
                if q.qid not in reach and all(d in reach for d in q.deps):
                    reach.add(q.qid)
                    changed = True
        for q in allq.values():
            if q.qid not in reach:
                problems.append(f"{q.qid}: can never unlock")
    return problems


def load_registry(paths: list[str]) -> dict[str, set[str]]:
    reg: dict[str, set[str]] = {}
    for p in paths:
        if not os.path.exists(p):
            continue
        data = json.load(open(p, encoding="utf-8"))
        for kind, ids in data.items():
            if kind.startswith("_") or not isinstance(ids, list):
                continue
            reg.setdefault(kind, set()).update(i if ":" in i else "minecraft:" + i for i in ids)
    return reg


def validate_refs(refs, registry, strict: bool) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    known_ns: dict[str, set[str]] = {}
    for kind, ids in registry.items():
        known_ns[kind] = {i.split(":")[0] for i in ids}
    for kind, rid, where in sorted(set(refs)):
        ns = rid.split(":")[0]
        ids = registry.get(kind)
        if ids and rid in ids:
            continue
        if ids and ns in known_ns.get(kind, set()):
            errors.append(f"{where}: unknown {kind} '{rid}'")
        elif kind.startswith("tag/") and ns == "c":
            warnings.append(f"{where}: convention tag #{rid} not verifiable here (NeoForge provides it)")
        elif strict:
            errors.append(f"{where}: {kind} '{rid}' from unverified namespace '{ns}' (no registry dump covers it)")
        else:
            warnings.append(f"{where}: {kind} '{rid}' not verified (namespace '{ns}' not in the registry files)")
    return errors, warnings


# --------------------------------------------------------------------------------------------- layout
def layout(ch: Chapter) -> None:
    local = {q.qid: q for q in ch.quests}
    depth: dict[str, int] = {}

    def d(qid: str) -> int:
        if qid in depth:
            return depth[qid]
        q = local[qid]
        ds = [d(x) + 1 for x in q.deps if x in local]
        depth[qid] = q.col if q.col is not None else (max(ds) if ds else 0)
        return depth[qid]

    used: dict[int, set[int]] = {}
    rowof: dict[str, int] = {}
    for q in ch.quests:
        col = d(q.qid)
        if q.row is not None:
            row = q.row
        else:
            pref = [rowof[x] for x in q.deps if x in rowof]
            row = min(pref) if pref else 0
            while row in used.get(col, set()):
                row += 1
        used.setdefault(col, set()).add(row)
        rowof[q.qid] = row
        if q.pos is None:
            q.pos = (col * X_STEP, row * Y_STEP)


# --------------------------------------------------------------------------------------------- emit
def build(catalog: dict, chapters: list[Chapter], registry_paths: list[str], strict: bool):
    dsl = Dsl(catalog)
    files: dict[str, str] = {}
    problems = validate_graph(chapters)
    group_names = {}
    for ch in chapters:
        if ch.title in group_names.values():
            problems.append(f"chapter title '{ch.title}' is used twice")
        group_names[ch.key] = ch.title
    built: dict[str, dict] = {}
    for ch in chapters:
        layout(ch)
        for q in ch.quests:
            try:
                tasks = dict(dsl.task(t, q, i) for i, t in enumerate(q.tasks))
                rewards = {}
                for i, r in enumerate(q.rewards):
                    rewards.update(dsl.reward(r, q, i))
                dsl.ref("item", q.icon, f"{q.qid} icon")
            except QuestError as e:
                problems.append(str(e))
                continue
            desc = list(q.text)
            built[q.qid] = {
                "display": {
                    "icon": icon(q.icon),
                    "title": text_component(q.title),
                    "subtitle": text_component(q.subtitle) if q.subtitle else text_component(""),
                    "description": desc,
                    "groups": {ch.title: {"position": list(q.pos)}},
                },
                "settings": {
                    "hidden": q.hidden,
                    "unlockNotification": q.notify,
                    "showDependencyArrow": True,
                    "repeatable": q.repeatable,
                    "autoClaimRewards": False,
                },
                "dependencies": sorted(q.deps),
                "tasks": tasks,
                "rewards": rewards,
            }
        try:
            dsl.ref("item", ch.icon, f"chapter {ch.key} icon")
        except QuestError as e:
            problems.append(str(e))
    registry = load_registry(registry_paths)
    errors, warnings = validate_refs(dsl.refs, registry, strict)
    problems += errors
    if problems:
        return None, problems, warnings
    for ch in chapters:
        for q in ch.quests:
            files[f"pack/config/heracles/quests/{ch.key}/{q.qid}.json"] = json.dumps(built[q.qid], indent=2, ensure_ascii=False) + "\n"
    files["pack/config/heracles/groups.txt"] = "\n".join(ch.title for ch in chapters) + "\n"
    files["pack/config/heracles/group_settings.json"] = json.dumps(
        {ch.title: {"icon": rl(ch.icon), "iconEnabled": True, "background": "", "backgroundOpacity": 100} for ch in chapters},
        indent=2, ensure_ascii=False) + "\n"
    files.update(build_datapack(catalog))
    files[os.path.relpath(OUT_INDEX, ROOT).replace(os.sep, "/")] = build_index(catalog, chapters)
    return files, [], warnings


def build_datapack(catalog: dict) -> dict[str, str]:
    """Landmark discovery: an op stands at a placed landmark and runs /function lwq:site/<id>/arm once.
    Every second, a player who walks into the radius gets `heracles dummy lw.discover.<id>` (re-fires on every
    new visit, so a visit made before the quest unlocked still counts when they come back)."""
    base = "pack/datapacks/livingworld_quests"
    f: dict[str, str] = {}
    f[f"{base}/pack.mcmeta"] = json.dumps({"pack": {"pack_format": 48, "description":
        "Living World questline helpers (lwq): landmark discovery markers. Generated by tools/quests/build_quests.py"}}, indent=2) + "\n"
    f[f"{base}/data/minecraft/tags/function/load.json"] = json.dumps({"values": ["lwq:load"]}) + "\n"
    f[f"{base}/data/lwq/function/load.mcfunction"] = (
        "# generated: tools/quests/build_quests.py\n"
        "scoreboard objectives add lwq.data dummy\n"
        f"scoreboard players set #schema lwq.data {SCHEMA_VERSION}\n"
        "schedule function lwq:tick 20t replace\n")
    ticks = ["# generated: one check per armed landmark, once a second", "schedule function lwq:tick 20t replace"]
    lines_list = ["tellraw @s {\"text\":\"Armed landmark markers (loaded chunks only):\",\"color\":\"gold\"}"]
    for lid, lm in sorted(catalog.get("landmark", {}).items()):
        r = int(lm.get("radius", 32))
        name = lm["name"]
        tag = f"lwq.site.{lid}"
        ticks.append(f"execute as @a[tag=lwq.in.{lid}] at @s unless entity @e[type=marker,tag={tag},distance=..{r + 12}] run tag @s remove lwq.in.{lid}")
        ticks.append(f"execute as @e[type=marker,tag={tag}] at @s as @a[distance=..{r},tag=!lwq.in.{lid},gamemode=!spectator] at @s run function lwq:site/{lid}/found")
        f[f"{base}/data/lwq/function/site/{lid}/arm.mcfunction"] = (
            f"# Stand at the centre of {name} and run this once (op). Re-running moves the marker here.\n"
            f"kill @e[type=marker,tag={tag}]\n"
            f"summon marker ~ ~ ~ {{Tags:[\"lwq.site\",\"{tag}\"]}}\n"
            f"tellraw @s [{{\"text\":\"Landmark armed: \",\"color\":\"green\"}},{{\"text\":\"{name}\",\"color\":\"gold\"}},"
            f"{{\"text\":\" (radius {r})\",\"color\":\"gray\"}}]\n")
        f[f"{base}/data/lwq/function/site/{lid}/disarm.mcfunction"] = (
            f"kill @e[type=marker,tag={tag}]\ntellraw @s {{\"text\":\"Landmark disarmed: {name}\",\"color\":\"yellow\"}}\n")
        f[f"{base}/data/lwq/function/site/{lid}/found.mcfunction"] = (
            f"tag @s add lwq.in.{lid}\n"
            f"heracles dummy lw.discover.{lid}\n"
            f"execute unless entity @s[tag=lwq.seen.{lid}] run title @s subtitle {{\"text\":\"{lm.get('region', '')}\",\"color\":\"gray\"}}\n"
            f"execute unless entity @s[tag=lwq.seen.{lid}] run title @s title {{\"text\":\"{name}\",\"color\":\"gold\"}}\n"
            f"execute unless entity @s[tag=lwq.seen.{lid}] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2\n"
            f"tag @s add lwq.seen.{lid}\n")
        lines_list.append(f"execute as @e[type=marker,tag={tag}] at @s run tellraw @p[tag=lwq.lister] [{{\"text\":\" - {name} at \",\"color\":\"gray\"}},"
                          f"{{\"nbt\":\"Pos\",\"entity\":\"@s\",\"color\":\"white\"}}]")
    f[f"{base}/data/lwq/function/tick.mcfunction"] = "\n".join(ticks) + "\n"
    f[f"{base}/data/lwq/function/admin/list_sites.mcfunction"] = "tag @s add lwq.lister\n" + "\n".join(lines_list) + "\ntag @s remove lwq.lister\n"
    f[f"{base}/data/lwq/function/admin/forget_me.mcfunction"] = (
        "# Forget which landmarks you have seen (titles show again). Quest progress is not touched.\n"
        + "".join(f"tag @s remove lwq.seen.{lid}\ntag @s remove lwq.in.{lid}\n" for lid in sorted(catalog.get("landmark", {}))))
    return f


def build_index(catalog: dict, chapters: list[Chapter]) -> str:
    out = ["# Questline index (generated)", "",
           "Generated by `tools/quests/build_quests.py` from `pack/questline/`. Do not edit; edit the TOML and rebuild.", ""]
    tq = sum(len(c.quests) for c in chapters)
    tc = sum(q.coin_value for c in chapters for q in c.quests if not q.repeatable)
    tx = sum(q.xp_value for c in chapters for q in c.quests if not q.repeatable)
    out += [f"**{len(chapters)} chapters, {tq} quests.** One-time coin faucet: {tc} spurs "
            f"({tc / 512:.1f} crowns); one-time XP: {tx} points. Repeatable contracts are listed separately.", ""]
    out += ["| # | Chapter | Kind | Quests | Coins (spurs, one-time) | Source |", "|---|---|---|---|---|---|"]
    for c in chapters:
        out.append(f"| {c.order} | {c.title} | {c.kind} | {len(c.quests)} | {sum(q.coin_value for q in c.quests if not q.repeatable)} | `pack/questline/chapters/{c.source}` |")
    bridges: dict[str, list[str]] = {}
    for c in chapters:
        out += ["", f"## {c.title}", "", c.summary.strip(), "", "| Quest | Needs | Tasks | Rewards |", "|---|---|---|---|"]
        for q in c.quests:
            needs = ", ".join(d.split(".", 1)[1] if d.startswith(c.key + ".") else d for d in q.deps) or "-"
            tasks = "; ".join(t if isinstance(t, str) else "(raw)" for t in q.tasks).replace("|", "/")
            rewards = "; ".join(r if isinstance(r, str) else "(raw)" for r in q.rewards).replace("|", "/")
            flag = " (repeatable)" if q.repeatable else ""
            out.append(f"| **{q.title}**{flag} `{q.key}` | {needs} | {tasks} | {rewards} |")
            for b in q.bridges:
                bridges.setdefault(b, []).append(q.qid)
    out += ["", "## Event bridges", "",
            "Quests wait for these `heracles dummy <value>` events (run as the player). `live` ones fire today; "
            "`pending` ones fall back to an honour-system tick box until the Living World mod emits them.", "",
            "| Event | Status | Fired by | Used in |", "|---|---|---|---|"]
    cat_b = catalog.get("bridge", {})
    for value in sorted(bridges):
        name = value[3:]
        b = cat_b.get(name) or cat_b.get("discover" if name.startswith("discover.") else name.split(".")[0], {})
        out.append(f"| `{value}` | {b.get('status', 'pending')} | {b.get('emitter', '?')} | {len(bridges[value])} quest(s) |")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------------------------- registry dump
def dump_registry(jar_dir: str, out_path: str) -> None:
    """Read item/entity/biome/structure/advancement ids and item tags out of mod jars (no game launch needed).
    Items: assets/<ns>/models/item/<id>.json or lang key item.<ns>.<id> / block.<ns>.<id> with an item model."""
    reg: dict[str, set[str]] = {k: set() for k in ("item", "entity_type", "biome", "structure", "advancement", "tag/item", "tag/biome", "tag/structure", "dimension")}
    jars = sorted(p for p in os.listdir(jar_dir) if p.endswith(".jar"))
    per_jar = {}
    def scan(zf: zipfile.ZipFile, depth: int = 0) -> None:
        for n in zf.namelist():
            # Jar-in-jar (NeoForge jarjar, e.g. the "bundled" Create Aeronautics jar): scan the inner jars too.
            if n.endswith(".jar") and depth < 3:
                try:
                    scan(zipfile.ZipFile(io.BytesIO(zf.read(n))), depth + 1)
                except zipfile.BadZipFile:
                    pass
                continue
            m = re.match(r"assets/([a-z0-9_.-]+)/models/item/([a-z0-9_./-]+)\.json$", n)
            if m:
                reg["item"].add(f"{m[1]}:{m[2]}")
                continue
            m = re.match(r"assets/([a-z0-9_.-]+)/items/([a-z0-9_./-]+)\.json$", n)
            if m:
                reg["item"].add(f"{m[1]}:{m[2]}")
                continue
            m = re.match(r"data/([a-z0-9_.-]+)/(worldgen/biome|worldgen/structure|advancement|tags/item|tags/items|tags/worldgen/biome|tags/worldgen/structure|dimension)/([a-z0-9_./-]+)\.json$", n)
            if m:
                kind = {"worldgen/biome": "biome", "worldgen/structure": "structure", "advancement": "advancement",
                        "tags/item": "tag/item", "tags/items": "tag/item", "tags/worldgen/biome": "tag/biome",
                        "tags/worldgen/structure": "tag/structure", "dimension": "dimension"}[m[2]]
                reg[kind].add(f"{m[1]}:{m[3]}")
                continue
            m = re.match(r"assets/([a-z0-9_.-]+)/lang/en_us\.json$", n)
            if m:
                try:
                    lang = json.loads(zf.read(n).decode("utf-8", "replace"))
                except ValueError:
                    continue
                for k in lang:
                    mm = re.match(r"entity\.([a-z0-9_.-]+)\.([a-z0-9_/]+)$", k)
                    if mm:
                        reg["entity_type"].add(f"{mm[1]}:{mm[2]}")

    for j in jars:
        before = {k: len(v) for k, v in reg.items()}
        try:
            scan(zipfile.ZipFile(os.path.join(jar_dir, j)))
        except zipfile.BadZipFile:
            continue
        per_jar[j] = {k: len(v) - before[k] for k, v in reg.items() if len(v) - before[k]}
    data = {"_source": f"tools/quests/build_quests.py --dump-registry over {len(jars)} jars (heuristic: item models, data files, lang keys)",
            "_jars": per_jar}
    data.update({k: sorted(v) for k, v in reg.items()})
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=0, sort_keys=False)
        fh.write("\n")
    print(f"registry dump: {out_path} " + ", ".join(f"{k}={len(v)}" for k, v in reg.items()))


# --------------------------------------------------------------------------------------------- main
def generated_paths() -> list[str]:
    paths = []
    for base in (OUT_CFG, OUT_DP):
        for r, _, names in os.walk(base):
            for n in names:
                paths.append(os.path.relpath(os.path.join(r, n), ROOT).replace(os.sep, "/"))
    if os.path.exists(OUT_INDEX):
        paths.append(os.path.relpath(OUT_INDEX, ROOT).replace(os.sep, "/"))
    return sorted(paths)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="do not write; fail if generated files differ")
    ap.add_argument("--registry", action="append", default=[], help="registry JSON(s) to validate ids against")
    ap.add_argument("--strict", action="store_true", help="unknown namespaces are errors, not warnings")
    ap.add_argument("--dump-registry", nargs=2, metavar=("JAR_DIR", "OUT"), help="write a registry JSON from mod jars and exit")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    if a.dump_registry:
        dump_registry(*a.dump_registry)
        return 0
    regs = a.registry or [os.path.join(ROOT, "tools/quests/registry/vanilla-1.21.1.json"),
                          os.path.join(ROOT, "pack/manifest/item-registry.json")]
    try:
        catalog, chapters = load_sources()
    except (QuestError, tomllib.TOMLDecodeError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    files, problems, warnings = build(catalog, chapters, regs, a.strict)
    if not a.quiet:
        for w in sorted(set(warnings))[:40]:
            print(f"warning: {w}")
        if len(set(warnings)) > 40:
            print(f"warning: ... and {len(set(warnings)) - 40} more")
    if problems:
        for p in problems:
            print(f"ERROR: {p}", file=sys.stderr)
        print(f"{len(problems)} problem(s); nothing written.", file=sys.stderr)
        return 1
    existing = set(generated_paths())
    if a.check:
        bad = []
        for rel, content in files.items():
            p = os.path.join(ROOT, rel)
            if not os.path.exists(p) or open(p, encoding="utf-8").read() != content:
                bad.append(rel)
        stale = sorted(existing - set(files))
        if bad or stale:
            for b in bad[:20]:
                print(f"out of date: {b}", file=sys.stderr)
            for s in stale[:20]:
                print(f"stale (should be deleted): {s}", file=sys.stderr)
            print("Generated quest files are out of date: run python3 tools/quests/build_quests.py and commit.", file=sys.stderr)
            return 1
        print(f"quests up to date: {sum(len(c.quests) for c in chapters)} quests in {len(chapters)} chapters")
        return 0
    for stale in sorted(existing - set(files)):
        os.remove(os.path.join(ROOT, stale))
    for rel, content in files.items():
        p = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
    for base in (os.path.join(OUT_CFG, "quests"), OUT_DP):   # drop empty dirs left by renames
        for r, dirs, names in sorted(os.walk(base, topdown=False)):
            if not os.listdir(r):
                os.rmdir(r)
    print(f"wrote {len(files)} files: {sum(len(c.quests) for c in chapters)} quests in {len(chapters)} chapters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
