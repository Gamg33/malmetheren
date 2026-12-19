# ADR 0008: Questline on Odyssey Quests (Heracles), generated from TOML

Status: proposed (2026-12-19). Ticket: QUEST-01 (owner request: "the full start to end Minecraft experience").

## Context
The master plan lists FTB Quests as the quest book with authoritative state in our mod. The owner asked for the
whole progression from the Hall of Beginnings to endgame, built so it can keep growing.

Facts checked on 2026-12-19:
- **FTB Quests** for 1.21.1 is version 2101.1.42 (FTBTeam/FTB-Quests, branch 1.21.1/main). It is published on
  CurseForge only, licensed All Rights Reserved, and needs FTB Library, FTB Teams and Architectury. Our pack
  pipeline (ADR 0007) resolves and verifies mods from Modrinth only; adding CurseForge needs an API key path and
  changes to resolve.py and inspect_jars.py (also touched by open PR #7).
- **Odyssey Quests** is the Modrinth/CurseForge name of **Heracles** (terrarium-earth/Heracles, MIT). Version 2.0.3
  exists for NeoForge 1.21.1 on Modrinth (slug `odyssey-quests`), depends on Resourceful Lib, and reads quests from
  `config/heracles/quests/**.json`, which packwiz syncs to clients and the server like any config.
- Heracles 2.0.3 offers what the design needs: item (carry, submit or consume), kill, biome, structure, dimension,
  advancement, stat, XP, location, item and block interaction, check box, composite (any N of M) and **dummy** tasks;
  item, XP, loot table, selectable (pick N) and command rewards; repeatable quests. `/heracles dummy <value>` run as a
  player progresses dummy tasks: a clean bridge for our mod and datapacks.

## Decision
1. Use Odyssey Quests 2.0.3+ (pack layer 5) as the quest book. Keep the questline engine-neutral: the source of truth
   is TOML in `pack/questline/`, and `tools/quests/build_quests.py` emits Heracles JSON. Another emitter (FTB Quests
   SNBT) can be added later without rewriting content.
2. Quest ids are stable `<chapter>.<quest>` strings and become file names. Renaming one is a migration: player
   progress is keyed by id. Generated files carry no hand edits; CI fails if they drift from the TOML.
3. Systems the mod does not have yet (classes, contracts, expeditions, bosses, towns, sieges, routes, the Hollow) are
   wired as **event bridges**: dummy tasks named `lw.<event>`. Until an emitter ships, each such task also accepts an
   honour-system tick box, so the book is playable now. Flipping a bridge to `live` in the catalog removes the box.
   This keeps authoritative state in the mod (master plan section 10/11): the quest book only reacts.
4. Landmark discovery is live today through a small generated datapack (`lwq`): ops arm a marker at each placed
   landmark; players entering the radius fire `lw.discover.<id>` on every visit.
5. Rewards are **Create: Numismatics** coins (MIT-compatible, Modrinth, NeoForge 1.21.1 1.1.0, Sable vendor fix):
   physical, tradable, bankable currency that works with player vendors. This is the "one tradable town currency" of
   the master plan; account-bound boss marks stay a mod feature for later.
6. Ids are validated twice: against a vanilla 1.21.1 registry snapshot (misode/mcmeta) and, in the Server pack
   workflow, against a registry dump read from every jar in the pack (`pack/manifest/item-registry.json`). The same
   workflow boots a server with the quest book and fails on any "Failed to load quest" log line.

## Consequences
- No CurseForge dependency and no new license questions; all three new mods are MIT/open.
- Heracles progress is per player (no FTB Teams-style shared team progress). Party credit comes from emitters firing
  the event for every party member, which matches the reward ledger design (one claim per player per event).
- Heracles cannot filter quests by class; the Callings chapter shows all twelve rows.
- Honour-system boxes can be abused for coin. Accepted for a friends server until each bridge goes live; the coin
  values on honour-only quests are modest outside capstones.
- If Odyssey Quests stalls upstream, the emitter is the only part to replace.

## Rollback
Remove the two layer-5 lines from `pack/mods.txt` and delete `pack/config/heracles/`. Player quest progress is stored
by Heracles in the world save; removing the mod leaves the world playable.
