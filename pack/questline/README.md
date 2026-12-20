# Questline source

The quest book (Odyssey Quests, the published name of Heracles 2.x) is generated from these TOML files.
Design: [docs/design/QUESTLINE.md](../../docs/design/QUESTLINE.md). Every quest: [docs/design/QUESTLINE_INDEX.md](../../docs/design/QUESTLINE_INDEX.md).

```
pack/questline/catalog.toml        shared: coin bands, landmarks, event bridges, named items, choice crates
pack/questline/chapters/NN_x.toml  one file per chapter (tab in the quest book); NN sets nothing, [chapter].order does
```

Build after any change (pure Python 3.11+, no installs):

```bash
python3 tools/quests/build_quests.py            # writes pack/config/heracles/, the lwq datapack and the index
python3 tools/quests/build_quests.py --check    # what CI runs
python3 -m unittest discover -s tests/quests    # generator tests
python3 ops/pack/build_index.py pack            # refresh packwiz index (CI also does this)
```

Never edit `pack/config/heracles/` by hand, and do not use the in-game quest editor on the live server: the next
build overwrites it. Edit in a test world if you like, then copy the idea back into TOML.

## A chapter file

```toml
[chapter]
id = "kinetics"                 # stable id: quest ids become kinetics.<quest>; never rename after launch
title = "Workshop I: Kinetics"  # tab name in the book
icon = "create:cogwheel"
order = 20                      # tab order
kind = "guild"                  # campaign | guild | world | contracts (documentation only)
reveal = "always"               # or "unlocked": quests stay hidden until they can be started (spoiler acts)
summary = """One paragraph for the index."""

[[q]]
id = "press"                    # stable id, lowercase
title = "Pressed Metal"
icon = "create:mechanical_press"
deps = ["power", "act1.iron"]   # same chapter: bare id; other chapter: chapter.id. All must be complete.
text = """
Wrapped lines are joined into paragraphs; a line ending in . ! ? or : ends a paragraph.
"""
tasks = ["item create:mechanical_press", "item create:iron_sheet 8 :: Optional custom task title"]
rewards = ["coins 64", "crate engineer"]
# optional: repeatable = true, notify = true (unlock toast), hidden = "IN_PROGRESS", row = 3, col = 2, pos = [x, y]
```

### Task shorthand

| Shorthand | Completes when |
|---|---|
| `item <id or #tag> [n]` | the player carries n (not taken) |
| `submit <id or #tag> [n]` | the player presses Submit; items are taken (deliveries, contracts) |
| `consume <id> [n]` | the player carries n; they are taken automatically |
| `kill <entity> [n]` | n kills of that entity type |
| `biome <id or #tag>` / `structure <id or #tag>` / `dimension <id>` | the player enters it |
| `advancement <id> [<id>...]` | any listed advancement is earned |
| `stat <custom_stat> <n>` / `travel <mode> <km>` (walk, sprint, boat, horse, aviate, fly, swim, minecart) | a statistic reaches n |
| `height <y>` | the player stands at Y or above |
| `use <item>` / `interact <item>` / `block <block>` / `talk <entity>` | the player uses or right-clicks it |
| `check` | the player ticks a box (honour system) |
| `discover <landmark>` | the player walks into an armed landmark (see below) |
| `event <name>` | the server runs `heracles dummy lw.<name>` as the player |
| `any: <task> \| <task> ...` | any one of the alternatives (use for "three roads" quests) |

Add ` :: Title` to any task to set the text shown in the book.

### Reward shorthand

`coins <spurs>` (split into the fewest Numismatics coins), `xp <points>`, `levels <n>`, `item <id> [n]`,
`item @<named item>` (from catalog `[item.x]`), `crate <id>` (pick one, from catalog `[crate.x]`),
`choice <n>: item a 4 | item b 8`, `cmd <command run as the player, permission 2>`, `announce <text>`
(tells the whole server "<player> <text>").

## Event bridges

`event` and `discover` tasks wait for `heracles dummy lw.<name>` run as the player. In `catalog.toml`, each
`[bridge.x]` says what fires it. `status = "live"` means it works today; `"pending"` means nothing fires it yet, so the
generated task also accepts an honour-system tick box. When a Living World mod system starts firing an event, flip its
bridge to `live` and rebuild: the tick boxes disappear.

Emitters must fire the event every time it happens (not just once): Heracles ignores it while the quest is locked.

## Landmark discovery (live)

`pack/datapacks/livingworld_quests` (installed with `ops/pack/setup_server.sh --quest-datapack`): after a landmark is
built in the world, an op stands at its centre and runs `/function lwq:site/<id>/arm` once. Players entering the radius
(catalog `[landmark.x].radius`) get the discovery event and a title. `/function lwq:admin/list_sites` lists armed
markers; `/function lwq:site/<id>/disarm` removes one.

## Ids are checked against the real mods

CI's Server pack workflow reads every jar in the pack, writes `pack/manifest/item-registry.json` and fails if any quest
names an item, entity, biome, structure or advancement that does not exist. Locally, the last committed registry dump
plus `tools/quests/registry/vanilla-1.21.1.json` are used.
