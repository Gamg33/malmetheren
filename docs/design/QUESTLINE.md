# The Living World questline: start to end

Status: first full draft (QUEST-01, 2026-12-19). 24 chapters, 371 quests. Every quest is listed in
[QUESTLINE_INDEX.md](QUESTLINE_INDEX.md); the source is [pack/questline/](../../pack/questline/); the engine decision is
[ADR 0008](../decisions/0008-questline-on-odyssey-quests.md). Numbers are hypotheses until play tests.

## 1. What successful questing packs do

| Pack | Structure | Gating | Rewards and economy | What we take |
|---|---|---|---|---|
| FTB packs, All The Mods | One chapter per mod, a "Welcome" chapter, an endgame goal chapter | Mostly none; chapters are guides | Loot crates by tier, sometimes a quest-coin shop | A welcome chapter; guild chapters that teach a mod each |
| Create: Above and Beyond | Chapters follow machine tiers (andesite, brass, later alloys) toward a final rocket | Recipes chain each tier into the next; quests explain | Coins from selling goods buy resources: mining is optional | Tiered Create workshops; a trade economy so mining is a choice |
| Enigmatica Expert | Long expert chains | Hard recipe gates | Crates | Avoid: recipe gates fight our "never require repetitive mining" rule |
| Prominence II, Craft to Exile | Story campaigns plus class/talent progression, bosses as milestones | Campaign steps unlock forges, bosses, regions | Gear and talent points, NPC shops | A narrative spine of acts with boss milestones; class rows |
| RLCraft-style adventure packs | Little quest guidance; difficulty is the content | Danger by distance and dimension | Loot | Exploration and bestiary chapters that reward meeting foes, not grinding them |

Common lessons: one clear first hour; a spine players always know how to advance; many optional side chapters so every
playstyle progresses; gates that are things players *do* (a boss, a place, a machine), not grinds; rewards that keep
loops alive (coin and choice crates, not finished machines); repeatables as an economy, not a treadmill; and a quest
book that is honest about what the server actually tracks.

Tooling on NeoForge 1.21.1: FTB Quests (CurseForge only, All Rights Reserved) and Odyssey Quests / Heracles (Modrinth,
MIT) are the two mature options. We use Odyssey Quests because it fits the Modrinth-only pack pipeline, and generate it
from engine-neutral TOML (ADR 0008).

## 2. Design rules for this server

1. **One spine, many trails.** The campaign (Prologue, Acts I-VI, Epilogue) is the story and the only strict order.
   Guild chapters open from the Prologue and teach one craft each; they gate the spine only where the story needs it
   (you need a ship to reach Skybreak; you need precision parts to wake the ward engine).
2. **Gates are deeds.** Landmark discovery, a boss, a machine you built, a settlement tier. Never "mine 500 ore".
3. **Three roads to every material.** Quests that need iron, diamonds or zinc accept them however they arrive: dug,
   drilled, bought or looted. The Exchange and Standing Contracts make buying real.
4. **Rewards keep loops alive.** Coin (spend it however you like), choice crates (pick ore, food, building blocks or
   arcane supplies), named keys and licences. Machines are earned by building them.
5. **Honest tracking.** If the server cannot see a deed yet, the task says so and offers a tick box. Every such task is
   wired to a named event so the mod can take over without rewriting quests.
6. **No chores, no punishment.** No timers, dailies or expiring quests; repeatables are optional; the covenant siege is
   a choice, announced, consensual and never offline.
7. **Party-friendly, solo-possible.** Every quest is credited per player; bosses scale with party size (mod design).

## 3. The shape of the book

```
Prologue: Hall of Beginnings ──► Act I: Hearthvale Frontier ──┬─► Act II: Ironspine ───────┐
  (calling, coin, first night,       (Greenwheel, villages,     │  (Mine Gate, Deepwheel,    │
   Banner of Beginnings)              outpost, found a town)    │   Cinderforge, Buried      ├─► Act V: Sovereign Ember ─► Act VI: Into the Hollow ─► Epilogue
        │                                                       │   Foundry = licence)       │   (Ashen Reach, Nether,      (Wound of Night, wards,      (Citadel, dragon,
        │                                                       └─► Act III: Verdant March ──┤    Vault, Ember Warden,       Bell, Crossing,              Wither, Legend)
        │                                                          (Shrine, Archive,         │    optional covenant)         Cathedral of the Rift)
        │                                                           Stonebridge, Barrow)     │
        │                                                       Act IV: Sky Routes ──────────┘
        │                                                         (needs first flight: Saltwind, Starling, Frostwatch, Skybreak)
        ▼
  Guilds: Callings · Arcane Studies · Arms · Workshop I-III (Create) · Skywrights · Artillery · Hearth and Harvest ·
          Prospector's Path · The Exchange · Town and Banner · War Council      World: Atlas · Bestiary · Standing Contracts
```

| Chapter | Quests | Role | Opens from | Leads to |
|---|---|---|---|---|
| Prologue: The Hall of Beginnings | 15 | First hour: calling, coin, first night, banner ritual | start | Act I, every guild |
| Act I: Hearthvale Frontier | 15 | Farms, villages, raiders, found a settlement | Banner planted | Acts II, III, IV; Town and Banner |
| Act II: The Ironspine | 13 | Mines, excavator, smiths, first dungeon (Buried Foundry) | Act I | Act V |
| Act III: The Verdant March | 12 | Shrine, Lantern Archive dungeon, caravans, Barrow trials | Act I | Act V |
| Act IV: Sky Routes | 12 | Skyport charter, wreck salvage, first route, Frostwatch, Skybreak boss | Act I + first flight | Act V |
| Act V: The Sovereign Ember | 11 | Nether, Sovereign Vault, Ember Warden, optional covenant | Acts II, III, IV | Act VI, War Council |
| Act VI: Into the Hollow | 13 | Veil Wardens, deep dark training, Hollow dungeons, final boss | Act V | Epilogue |
| Epilogue: The Citadel of Dawn | 10 | Model Citadel, Citadel tier, dragon, Wither, Warden, Legend banner | Act VI | - |
| The Twelve Callings | 38 | Class rows: path (L3), signature (L5), capstone (L10) | Answer a Calling | - |
| Arcane Studies | 14 | Iron's Spells: essence, inscription, inks, forge, books, robes | Answer a Calling | - |
| Arms and Armour | 12 | Iron to netherite, Better Combat weapon variety, enchanting | Arm Yourself | - |
| Workshop I: Kinetics | 17 | Create andesite age, ends with Licensed Engineer | Turn the Page | Brass, Skywrights |
| Workshop II: Brass and Precision | 15 | Brass, precision mechanisms, steam, schematics | Licence | Trains, Artillery, ward engine |
| Workshop III: Trains and Packages | 13 | Trains, Create 6 packages and stock | Precision | - |
| The Skywrights' Guild | 16 | Airships: lift, thrust, first flight, cargo, barges, routes | It Moves! | Act IV |
| Artillery Corps | 12 | Create Big Cannons, town emplacements | Brass | War Council |
| Hearth and Harvest | 18 | Farmer's Delight, seasons, Create farms, siege larder | Something Warm | Contracts |
| The Prospector's Path | 14 | Ores, Create ore doubling, Ore Excavation veins | Tools | Contracts |
| The Exchange | 13 | Numismatics coin, vendors, bank, player shops | You Do Not Have to Mine | - |
| Town and Banner | 15 | Settlement tiers 1-4 (5 is in the Epilogue) | Raise the Hall | Covenant, Citadel |
| The War Council | 14 | Covenant sieges: pads, towers, depot, waves, victory | Covenant sealed | Stronghold tier |
| Atlas of the Realms | 25 | Vanilla and Terralith biomes, structures, travel | Paper Roads | - |
| Bestiary and Bounties | 17 | Monster families with counters and bounties | The Night Has Teeth | - |
| Standing Contracts | 17 | Repeatable deliveries for coin, every profession | You Do Not Have to Mine | - |

### Pacing targets (to verify in play tests)
- Prologue: the first 45-60 minutes, ending with the banner ritual done as a party.
- Act I plus Workshop I: the first evenings. First airship (Skywrights' First Flight) within 2-4 hours of play, as
  the master plan asks: Skywrights opens from Kinetics "It Moves!", not from the brass tier.
- Acts II and III in parallel: a week of sessions for a small group; the Buried Foundry is the first party dungeon.
- Act IV once a ship exists; Act V needs all three previous acts; Act VI and the Epilogue are the long tail.

## 4. Gating, honestly

Each task is one of three kinds:

| Kind | Examples | Works today? |
|---|---|---|
| Vanilla and mod state Heracles can see | carry or submit items, kills, biomes, structures, dimensions, advancements, stats, height | yes |
| Live event bridge | `discover <landmark>`: the `lwq` datapack fires `lw.discover.<id>` when a player enters an armed landmark | yes, after an op arms each landmark |
| Pending event bridge | class levels, board contracts, expeditions, named bosses, town tiers, covenant, siege waves, route deliveries, Hollow extraction, faction standing, the banner ritual | event **or** honour-system tick box, until the mod emits it |

The pending bridges map one-to-one onto roadmap tickets: classes P1-02/P0-03, expeditions and bosses P1-05/P3-02,
route contracts P1-06, world events P1-07, settlement P2-01, covenant and siege P2-02/P2-04, the Hollow P3-01, factions
and the contract board P3-04. The list with use counts is at the bottom of QUESTLINE_INDEX.md.

## 5. Economy

Currency: **Create: Numismatics** coins. Spur 1, bevel 8, sprocket 16, cog 64, crown 512, sun 4096 (in spurs).

| Band | Spurs | Used for |
|---|---|---|
| tutorial | 16 | reading, first steps |
| early | 32 | early tasks |
| standard | 64 | most guild steps |
| solid / major | 128 / 256 | landmarks, notable crafts |
| milestone | 512 | chapter capstones, dungeons |
| act | 1024 | end of an act |
| legend | 4096 | the final boss and Legend |

**Faucets.** One-time quest coin in the whole book is about 101,500 spurs (about 198 crowns) per player, back-loaded:
the Prologue pays 384, Act I about 2,300, the Epilogue about 12,500. Standing Contracts are the repeatable faucet.

**Sinks (to set up in game).** Wayfarer Hall Exchange vendors (admin-stocked Numismatics vendors), player vendors,
class re-specs after the free one, town upgrades and repairs (mod), consumables.

**Starting price sheet for the Exchange vendors** (hypothesis; sell price to players, contracts pay a little less):

| Item | Spurs | | Item | Spurs |
|---|---|---|---|---|
| cobblestone x64 | 6 | | iron ingot | 6 |
| oak log x16 | 8 | | copper ingot | 2 |
| coal | 2 | | gold ingot | 12 |
| zinc ingot | 6 | | redstone | 2 |
| andesite alloy | 2 | | lapis lazuli | 3 |
| bread | 2 | | diamond | 128 |

Contract rates follow from this sheet: a 20-minute manual wheat harvest (about 250 wheat, four contracts at 32
spurs) buys about 21 iron at 6 spurs, the low end of the master plan's 20-40 iron-equivalent per 20 minutes for
routine early work; engineered farms beat it after investment, as intended. Tune both
together; never let a contract pay more than the vendor charges for its inputs.

## 6. Alternatives to mining (the rule made concrete)

| Need | Dig | Machine | Other road in the book |
|---|---|---|---|
| Stone, cobble | quarry | drill on a cobble generator (Kinetics) | vendor, builder's crate |
| Iron, copper, gold | Prospector's Path | crushing wheels and Ore Excavation veins | vendor; supply crates from acts, dungeons and contracts |
| Zinc | mid-depth ore | zinc veins | vendor, engineer crates |
| Diamonds | deep mining | vein drilling | vendor; veteran and champion crates |
| Food | farming, hunting, fishing | Create farms | larder crates; meal contracts pay coin |
| Precision parts | - | sequenced assembly | salvage (Starling), engineer crates |
| Arcane materials | magical foes | cauldron disenchanting | archive and arcane crates, essence contract |

## 7. How it grows

- **Add a quest:** a `[[q]]` block in a chapter TOML; rebuild; CI checks ids against the real jars.
- **Add a chapter:** a new TOML file with `[chapter]`. Natural next chapters: a Hollow dread and ward chapter for P3-01,
  faction chapters (Free Town Guild, Skywrights, Veil Wardens) for P3-04, seasonal events, a chapter per future mod
  (Simply Swords, bosses from L_Ender's Cataclysm, structures from Dungeons and Taverns) once they enter the pack.
- **Turn on a system:** when the mod emits an event, set its bridge `status = "live"`; tick boxes vanish.
- **Rename nothing after launch:** ids are player progress. Retire a quest by hiding it, not deleting it.

## 8. Testing

- Generator unit tests (22) and an in-sync check: `Questline` workflow on every push.
- Id validation against a registry dump of every jar in the pack, plus a dedicated-server boot with the quest book
  installed through packwiz that fails on Heracles load errors: `Server pack` workflow.
- Not yet done: opening the book in a real client and playing the Prologue with two players. Checklist:
  1. Both players see 24 tabs; the Prologue's first quest is available, the rest locked with arrows.
  2. Tick "Welcome", claim: the primer, 16 spurs and bread arrive.
  3. Walk into the Wayfarer Hall after an op ran `/function lwq:site/wayfarer_hall/arm`: title appears, quest completes.
  4. A delivery quest (Hands for the Harvest) takes exactly 32 wheat on Submit.
  5. A choice crate lets you pick one item; a coin reward pays the right coins.
  6. A repeatable contract resets after claiming.
  7. Restart the server: progress is kept.
