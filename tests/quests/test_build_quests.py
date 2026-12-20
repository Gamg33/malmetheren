"""Pure-logic tests for the questline generator. Run: python3 -m unittest discover -s tests/quests -v"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "quests"))
import build_quests as bq  # noqa: E402

CATALOG = {
    "bridge": {
        "discover": {"status": "live", "title": "Discover"},
        "boss": {"status": "pending", "title": "Boss"},
    },
    "landmark": {"hall": {"name": "The Hall", "region": "Vale", "radius": 20}},
    "item": {"key": {"id": "minecraft:paper", "name": "Key", "lore": ["a", "b"], "glint": True}},
    "crate": {"c1": {"title": "Pick", "pick": ["minecraft:bread 4", "minecraft:torch 8"]}},
}


def quest(key="q", deps=(), tasks=("check",), rewards=(), chapter="ch"):
    return bq.Quest(chapter=chapter, key=key, title=key, icon="minecraft:book", text=["t"],
                    deps=[d if "." in d else f"{chapter}.{d}" for d in deps], tasks=list(tasks), rewards=list(rewards))


def chapter(quests, key="ch"):
    c = bq.Chapter(key, key.title(), "minecraft:book", 0, "", "guild", "always")
    c.quests = quests
    return c


class CoinTests(unittest.TestCase):
    def test_fewest_coins(self):
        self.assertEqual(bq.coins(96), [("numismatics:cog", 1), ("numismatics:sprocket", 2)])
        self.assertEqual(bq.coins(4096 + 512 + 9), [("numismatics:sun", 1), ("numismatics:crown", 1),
                                                    ("numismatics:bevel", 1), ("numismatics:spur", 1)])
        self.assertEqual(bq.coins(0), [])

    def test_coin_reward_counts_value(self):
        d = bq.Dsl(CATALOG)
        q = quest()
        r = d.reward("coins 80", q, 0)
        self.assertEqual(q.coin_value, 80)
        self.assertEqual(sorted(v["item"]["id"] for v in r.values()), ["numismatics:cog", "numismatics:sprocket"])


class DslTests(unittest.TestCase):
    def setUp(self):
        self.d = bq.Dsl(CATALOG)
        self.q = quest()

    def test_item_task_modes(self):
        _, t = self.d.task("item stone 4", self.q, 0)
        self.assertEqual(t, {"type": "heracles:item", "item": "minecraft:stone", "amount": 4, "collection": "AUTOMATIC"})
        _, t = self.d.task("submit minecraft:wheat 64 :: Deliver wheat", self.q, 1)
        self.assertEqual(t["collection"], "MANUAL")
        self.assertEqual(t["title"], "Deliver wheat")

    def test_tag_reference(self):
        _, t = self.d.task("item #minecraft:beds", self.q, 0)
        self.assertEqual(t["item"], "#minecraft:beds")
        self.assertIn(("tag/item", "minecraft:beds", "ch.q task 1"), self.d.refs)

    def test_any_is_composite_of_one(self):
        _, t = self.d.task("any: kill zombie 5 | kill skeleton 5", self.q, 0)
        self.assertEqual(t["type"], "heracles:composite")
        self.assertEqual(t["amount"], 1)
        self.assertEqual(len(t["tasks"]), 2)
        self.assertEqual(t["tasks"]["alt1"]["entity"], {"type": "minecraft:zombie"})

    def test_live_event_is_plain_dummy(self):
        _, t = self.d.task("discover hall", self.q, 0)
        self.assertEqual(t["type"], "heracles:dummy")
        self.assertEqual(t["value"], "lw.discover.hall")

    def test_pending_event_has_honour_box(self):
        _, t = self.d.task("event boss.golem", self.q, 0)
        self.assertEqual(t["type"], "heracles:composite")
        self.assertEqual(t["tasks"]["event"]["value"], "lw.boss.golem")
        self.assertEqual(t["tasks"]["honour"]["type"], "heracles:check")

    def test_undeclared_event_rejected(self):
        with self.assertRaises(bq.QuestError):
            self.d.task("event nothing.here", self.q, 0)

    def test_unknown_landmark_rejected(self):
        with self.assertRaises(bq.QuestError):
            self.d.task("discover nowhere", self.q, 0)

    def test_named_item_components(self):
        r = self.d.reward("item @key", self.q, 0)["r1"]["item"]
        self.assertEqual(r["id"], "minecraft:paper")
        self.assertEqual(r["components"]["minecraft:custom_name"]["text"], "Key")
        self.assertEqual(len(r["components"]["minecraft:lore"]), 2)
        self.assertTrue(r["components"]["minecraft:enchantment_glint_override"])

    def test_crate_is_selectable(self):
        r = self.d.reward("crate c1", self.q, 0)["r1"]
        self.assertEqual(r["type"], "heracles:selectable")
        self.assertEqual(r["amount"], 1)
        self.assertEqual(len(r["rewards"]), 2)

    def test_height_and_travel(self):
        _, t = self.d.task("height 200", self.q, 0)
        self.assertEqual(t["predicate"], {"position": {"y": {"min": 200.0}}})
        _, t = self.d.task("travel walk 2", self.q, 1)
        self.assertEqual(t, {"type": "heracles:stat", "stat": "minecraft:walk_one_cm", "target": 200000})

    def test_bad_verb(self):
        with self.assertRaises(bq.QuestError):
            self.d.task("teleport home", self.q, 0)


class GraphTests(unittest.TestCase):
    def test_cycle_detected(self):
        c = chapter([quest("a", deps=["b"]), quest("b", deps=["a"]), quest("root")])
        problems = bq.validate_graph([c])
        self.assertTrue(any("cycle" in p for p in problems), problems)

    def test_unknown_dep(self):
        problems = bq.validate_graph([chapter([quest("a", deps=["zzz"])])])
        self.assertTrue(any("unknown quest ch.zzz" in p for p in problems), problems)

    def test_ok_graph(self):
        c = chapter([quest("a"), quest("b", deps=["a"]), quest("c", deps=["a", "b"])])
        self.assertEqual(bq.validate_graph([c]), [])

    def test_layout_columns_follow_depth(self):
        c = chapter([quest("a"), quest("b", deps=["a"]), quest("c", deps=["b"]), quest("d", deps=["a"])])
        bq.layout(c)
        pos = {q.key: q.pos for q in c.quests}
        self.assertEqual(pos["a"][0], 0)
        self.assertEqual(pos["b"][0], bq.X_STEP)
        self.assertEqual(pos["c"][0], 2 * bq.X_STEP)
        self.assertNotEqual(pos["b"], pos["d"])


class TextTests(unittest.TestCase):
    def test_paragraphs_join_wrapped_lines(self):
        self.assertEqual(bq.paragraphs("One line\ncontinues.\nNew one.\n\nThird"), ["One line continues.", "New one.", "Third"])

    def test_title_is_flat_component(self):
        self.assertEqual(json.loads(bq.text_component("Hi")), {"text": "Hi"})


class RegistryTests(unittest.TestCase):
    def test_known_namespace_unknown_id_is_error(self):
        reg = {"item": {"minecraft:stone"}}
        errors, warnings = bq.validate_refs([("item", "minecraft:stonee", "x")], reg, strict=False)
        self.assertEqual(len(errors), 1)

    def test_unknown_namespace_warns_unless_strict(self):
        reg = {"item": {"minecraft:stone"}}
        errors, warnings = bq.validate_refs([("item", "create:cog", "x")], reg, strict=False)
        self.assertEqual((len(errors), len(warnings)), (0, 1))
        errors, _ = bq.validate_refs([("item", "create:cog", "x")], reg, strict=True)
        self.assertEqual(len(errors), 1)


class DumpRegistryTests(unittest.TestCase):
    def test_reads_nested_jarjar(self):
        import io, tempfile, zipfile
        inner = io.BytesIO()
        with zipfile.ZipFile(inner, "w") as z:
            z.writestr("assets/aeronautics/models/item/propeller_bearing.json", "{}")
            z.writestr("data/aeronautics/tags/item/hulls.json", "{}")
        with tempfile.TemporaryDirectory() as d:
            with zipfile.ZipFile(os.path.join(d, "bundled.jar"), "w") as z:
                z.writestr("assets/outer/items/widget.json", "{}")
                z.writestr("META-INF/jarjar/inner.jar", inner.getvalue())
            out = os.path.join(d, "reg.json")
            bq.dump_registry(d, out)
            reg = json.load(open(out))
        self.assertIn("outer:widget", reg["item"])
        self.assertIn("aeronautics:propeller_bearing", reg["item"])
        self.assertIn("aeronautics:hulls", reg["tag/item"])


class RealSourcesTest(unittest.TestCase):
    def test_repository_questline_builds_and_is_in_sync(self):
        self.assertEqual(bq.main(["--check", "--quiet"]), 0)


if __name__ == "__main__":
    unittest.main()
