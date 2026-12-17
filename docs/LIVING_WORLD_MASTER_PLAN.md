# LIVING WORLD — Master design and development plan
**Working title: The Shattered Realms** | v0.1 | 17 December 2026  
Status: proposed design, not an installed or tested modpack. All example values are balance hypotheses.  
Audience: project owner, developers, world builders and Claude Code.

## 0. Executive decision
Create an original persistent multiplayer fantasy sandbox RPG in which players have a home, profession, class and reasons to venture beyond their walls. Minecraft remains the construction/survival substrate; Create provides physical industry and aircraft; our custom NeoForge mod owns the campaign, player progression, economy, settlement rules and durable event state. Do not remake Aincrad or any specific game map, characters or art. D&D-inspired roles and mechanics can be adapted into real-time gameplay; use the official CC-licensed SRD with attribution when using its material, and original names/lore/art otherwise.

**Target platform:** Java Edition 1.21.1, NeoForge, Java 21. Create Aeronautics 1.3.3 is a published NeoForge 1.21.1 release requiring Create and Sable. Pin mutually compatible actual artifacts, not just latest releases. Client and server need a synchronized pack. Start with one dedicated server and a proposed 4–12 regular player group, test 2/4/8/12 simultaneous before considering a larger public server. PvE-first, cooperative, no offline destruction, no pay-to-win. Revisit these assumptions with the owner before expanding.

### North Star
Players should naturally say: "We need to prepare in town, pick an expedition, gather the party and build the ship that will get us there. What we bring back changes our home and unlocks the next challenge."

A session: choose contract → brief at a map table → prepare food, equipment, ship or tools → travel → solve/combat/explore → extract rewards → manufacture/craft/trade → improve town → react to consequences and choose next activity.
A week: defend home, investigate region, defeat boss, commission upgrade, open a new route.
A campaign: secure frontier → awaken sky routes → discover the fractured world → ignite the siege covenant → master the rift → change regional fate.

### Design invariants
- Never require repetitive mining to reach adventure. Keep mining profitable, not mandatory.
- Flight must unlock more play, not skip every obstacle; value load capacity, routes, docking, maintenance and crew.
- Gear changes playstyle, rather than only adding damage. Never require every mod's progression ladder.
- A player who prefers farming, smithing, logistics or engineering contributes directly to group success.
- A living world is consequential, not randomly hostile. Safe areas stay safe; clear telegraphing, no offline punishment; avoid constant notifications or chores.
- Progression is server-authoritative, persistently saved, data-driven and reversible by admin tools.
- New content builds on verified interfaces. Never assume a mod advertises an API solely because it provides a gameplay feature.

## 1. World design and production

### 1.1 Hybrid world
Use deterministic seed selection with curated anchors and procedural wilderness. Starting proposal: 12,000 x 12,000 overworld (-6000..6000 on X and Z), pregenerate an inner 4,000 x 4,000 and expedition corridors before inviting players; expand by season rather than generating all at once. The initial prototype uses only a 2,000 x 2,000 region. Reserve protected worldbuilding footprints and build-safe settlement plots. Generated terrain need not line up exactly with the schematic; choose a seed after scouting.

| Region | Approx. center X/Z | Identity | Primary loop | Unlock / flagship POI |
|---|---:|---|---|---|
| Hearthvale | 0, 0 | fertile plains, starter frontier | founding, agriculture, introductory quests | Wayfarer Hall, quarry, village plots |
| Verdant March | -1250, 900 | forests, rivers and ruins | herbs, hunting, druid/bard quests | overgrown sanctuary |
| Ironspine | 1550, -1200 | mountains, mines and passes | drills, ore veins, forging | abandoned foundry |
| Saltwind Coast | -2200, -800 | coastal cliffs and ports | freight, fisheries, exploration | airship dock, wreck salvage |
| Ashen Reach | 1000, 2400 | badlands, volcanic ruins | advanced metals, boss expeditions | ember fortress |
| Frostwatch | 0, -3000 | glacial peaks and exposed plateaus | cold-weather gear and high-altitude navigation | weather observatory |
| Skybreak Isles | 3100, 0 (Y 180–290) | elevated islands, floating ruins | aircraft parts, cargo, flying bosses | sky monastery and levitite site |
| Wound of Night | -2600, 2600 | border of corrupted wilderness | rift scouting and relics | portal/warding station |
| The Hollow | separate dimension | horror, inverted ecology | extraction and ritual expeditions | three anchored shrines, end boss |

Coordinates are placeholders, not actual seed or structure locations. Use multiple ways to access major rewards. Safe roads/passes are not globally enforced invisible walls. High-risk encounters and story gates are real objectives, cave entrances, locked mechanisms or deliberate contracts. Player builds cannot encroach on curated encounter volumes.

### 1.2 Landmark spec
A landmark record has stable ID, display name, dimension, center/bounds, region ID, owner faction, danger band, visual silhouette, entry routes, approach/return paths, discovery trigger, spawn/loot policies, quests, world-state conditions, protected/reset volume and accessibility constraints. 
- Small generated discoveries: roadside cabins, shrines, ruins, abandoned workstations, nests. One useful discovery within a typical 8–12 minutes on foot (measure after scouting).
- Mid-scale curated sites: villages, shipyards, mines, temples, 2–3-room mini-dungeons, roaming caravans.
- Major authored sites: chapter bosses, multipart dungeon, capitals, aerial dock and shrine, rift gate. All have a reason to exist and a distinct reward.
- Keep a clear distinction between public generated structures (persistent, non-resetting) and controlled repeatable dungeon spaces. Do not reset areas containing player property.

### 1.3 World builder pipeline
1. Compare 5 seeds using one terrain stack (Terralith alone initially; Tectonic optional after testing compatibility). Survey routes by walking and flying, verify Spawn and Ironspine within reach.
2. Lock worldgen mods, configs, datapacks and seed before making production saves. Audit structures, underground ores, Create ore veins, weather and biome tags.
3. Build anchored sites on a disposable creative copy of chosen terrain. Use schematic/structure exports or editor workflows; validate on clean staging import. WorldPainter is optional for sculpted terrain, but test modded biome/structure support and chunk seams first; it is not the automatic generation solution.
4. Define curated exclusion/spacing rules through supported structure placement or custom region checks where needed. Verify generated structures don't collide with authored landmarks, and no structure replacement silently overwrites builds.
5. Establish safe hub, travel routes, docks, frontier plots, dungeon entrances and sightlines. Use tags and region definitions rather than hardcoding coordinates in Java.
6. Bake reusable themed rooms, markers and templates with chest and encounter anchors. Store templates and original art in Git LFS or artifact storage, not world snapshots.
7. Pre-generate in staging, profile, back up. Permanent server accepts no unreviewed worldgen updates. Expansion beyond the border occurs in new terrain or separate dimensions.
8. Map table reveals surveyed routes, quest pins, faction territory, siege forecasts and known docking sites; unknown regions remain hidden. Use physical atlas for exploration; do not reveal every location through teleport menus.

## 2. Existing mod evaluation register
Status "candidate" means public evidence supports target version or feature, NOT proven co-install. Exact dependency, license, loader, side, supported integration interface, hash, and test evidence must go in mod lock manifest. Prefer release artifacts; alpha/beta only in isolated spike. Links checked 17 Dec 2026. Asterisk means secondary candidate to test after MVP.

| Area | Mod / project | Decision / intended use | Public project or file link |
|---|---|---|---|
| Physics | Create Aeronautics | Required; version 1.3.3 candidate | https://modrinth.com/mod/create-aeronautics |
| Mechanics | Create | Required; matching version determined from Aeronautics requirements | https://modrinth.com/mod/create |
| Physics | Sable | Required; matching version determined from Aeronautics requirements | https://modrinth.com/mod/sable |
| Mining | Create Ore Excavation | Adopt candidate; drills powered by rotation, configurable veins; default infinite output needs balancing | https://modrinth.com/mod/create-ore-excavation |
| Magic | Iron's Spells 'n Spellbooks | Primary spell engine candidate; >100 spells, mana/gear, config; custom class permissions/bridges | https://modrinth.com/mod/irons-spells-n-spellbooks |
| Magic | Ars Nouveau* | Flexible glyphs, ritual and magical automation; avoid duplicate magic progression; optional | https://modrinth.com/mod/ars-nouveau |
| Magic | Ars 'n Spells* | Existing mana bridge; only if both engines employed and balance holds | https://www.curseforge.com/minecraft/mc-mods/ars-n-spells |
| Melee | Better Combat | Animated combat candidate; test Iron's casting and knockback interactions | https://www.curseforge.com/minecraft/mc-mods/better-combat-by-daedelus/files/7721843 |
| Weapons | Simply Swords | Broad melee variants and uniques; curate drops to fit rarity model | https://modrinth.com/mod/simply-swords |
| Loot | Apotheosis* | Affixes, sockets, diverse rolls; cap/remove competing progression and overpowered enchant mechanics | https://modrinth.com/project/apotheosis |
| Skills | Pufferfish's Skills* | Configurable tree/UI spike; evaluate exact 1.21.1 artifact and permission enforcement; fallback custom | https://www.curseforge.com/minecraft/mc-mods/puffish-skills |
| World | Terralith | Primary terrain candidate | https://www.curseforge.com/minecraft/mc-mods/terralith/files/8222737 |
| World | Tectonic* | Bigger terrain candidate; don't add unless stacked worldgen tests pass | https://modrinth.com/mod/tectonic/version/2v0qIjyc |
| Structures | Dungeons and Taverns | Procedural discovery candidate; moderate density; not repeatable instance engine | https://modrinth.com/mod/dungeons-and-taverns/version/BYUUUeZA |
| Structures | Integrated Dungeons and Structures* | Create-integrated structures and decor; many dependencies (Integrated API, Quark, Supplementaries); only after base tests | https://modrinth.com/project/idas |
| Loot | Lootr | Per-player world chests; not an entire dungeon reset solution | https://www.curseforge.com/minecraft/mc-mods/lootr/files/8968561 |
| Bosses | L_Ender's Cataclysm | Endgame bosses and encounters; rebalance/gate gear and structures | https://www.curseforge.com/minecraft/mc-mods/lendercataclysm |
| Bosses | Bosses of Mass Destruction Forge* | NeoForge port; extra bespoke bosses, collision test | https://www.curseforge.com/minecraft/mc-mods/bosses-of-mass-destruction-forge |
| Horror | Deeper and Darker | Otherside dimension as prototype/optional permanent shard; preserve mod identity; custom original rift layer need not fork it | https://modrinth.com/mod/deeperdarker/version/1.4.1-neoforge-1.21.1 |
| Horror | The Graveyard* | Undead and spooky structures; choose official 1.21.1 NeoForge artifact | https://modrinth.com/mod/the-graveyard-fabric/version/4.0.1%2Bmc1.21.1-neoforge |
| Farming | Farmer's Delight | Cooking, crops, processing; Create mechanical farms | https://www.curseforge.com/minecraft/mc-mods/farmers-delight |
| Seasons | Serene Seasons* | Test crop tagging; in-world growing seasons optional, not harsh hunger grind | https://www.curseforge.com/minecraft/mc-mods/serene-seasons |
| Decor | Handcrafted | Tables, seating, furniture | https://modrinth.com/mod/handcrafted/version/4.0.3 |
| Exploration | Map Atlases | Physical atlas with vanilla maps; custom shared planning map later | https://modrinth.com/mod/map-atlases-forge |
| Roleplay | Simple Voice Chat | Proximity communication; configure additional UDP port; optional text access | https://www.curseforge.com/minecraft/mc-mods/simple-voice-chat/files/7361244 |
| Storage | Sophisticated Backpacks* | Useful expedition bags; cap size / upgrades to preserve freight | https://modrinth.com/mod/sophisticated-backpacks/version/vhkbiwCN |
| Settlement | MineColonies | Major evaluation: town hall, worker NPCs, raids, building progression; not automatically our preferred settlement implementation | https://www.curseforge.com/minecraft/mc-mods/minecolonies |
| Siege | MineColonies CustomRaids* | Existing custom raid wave candidate if choosing MineColonies; published target artifact | https://www.curseforge.com/minecraft/mc-mods/minecolonies-customraids/files/10205708 |
| Siege | Siege Waves* | Existing periodic wave implementation; random villager targeting may not fit our town contract | https://www.curseforge.com/minecraft/mc-mods/siege-waves/files/10023110 |
| Artillery | Create Big Cannons | Existing engineered artillery; test stationary, Sable integration separately, no assumption of automatic turret fire | https://modrinth.com/mod/create-big-cannons/version/5.11.6 |
| Defence | Silence's Turrets* | Automated turret candidate; prove targeting, ownership, ammo and manual control features; no assumptions | https://www.curseforge.com/minecraft/mc-mods/silences-defense-tower/files/8938581 |
| Defence | Vanilla Arsenal* | Very new turret/siege mod; experimental evaluation, not dependency to lock yet | https://www.curseforge.com/minecraft/mc-mods/vanilla-arsenal |
| Scripting | KubeJS | Recipes, simple item registration, progression tags, test content | https://www.curseforge.com/minecraft/mc-mods/kubejs |
| Journal | FTB Quests | Quest book and onboarding; authoritative state custom | https://www.curseforge.com/minecraft/mc-mods/ftb-quests-forge |
| Quest adapter | QuestJS* | Optional FTB/KubeJS events | https://www.curseforge.com/minecraft/mc-mods/questjs/files/9523354 |

Infrastructure candidates pending independent version/permission check: FTB Teams/Chunks or other claims, JEI or EMI (pick one), Jade, Curios (if gear mods depend on it), spark profiler, Chunky pregenerator, FerriteCore, ModernFix, backup tooling, server dashboard. Resolve transitive libraries via metadata. Check individual mod terms before redistributing binaries, derived art or forks; use launcher manifest downloads instead of bundling where required.

**Do not install every candidate.** Baseline game → physics → combat → terrain and world → food/decor → bosses/loot → optional modules, with test at each layer. Keep a reject list with reasons. Never mix incompatible loader types. Do not assume Create: Big Cannons works on a moving Sable ship; test that specific combination.

## 3. Character classes, progression and magic
Design all twelve D&D-style archetypes, but ship four in the first playable slice. Level cap 30 initial long-term proposal, MVP cap 10. Award adventure XP for first discovery, meaningful contract completion, encounters, boss milestones and profession mastery; not for infinite idle farms or repeated easy mobs. Curve and costs tuned to real session length. Separate class and profession XP. No automatic universal scaling that nullifies earlier regions; downscale overleveled repeatable content or reduce rewards. Avoid grinding levels just to use basic tools.

### Class matrix (original real-time skill examples)
| Class | Resource | Role | Example skills / subclass paths |
|---|---|---|---|
| Fighter (MVP) | stamina, resolve | frontline | shield interception, sweeping strike; Guardian / Duelist |
| Wizard (MVP) | mana, concentration | ranged damage/control | frost field, arcane dart, counter ward; Evoker / Controller |
| Cleric (MVP) | mana, devotion | support | radiant pulse, ward circle, cleanse; Dawn / Sanctuary |
| Rogue (MVP) | stamina, combo | scouting/burst | flank strike, smoke, trap disarm; Shadow / Saboteur |
| Barbarian | rage | bruiser | challenge, rage surge; Berserker / Totem |
| Bard | mana, rhythm | buff/control | rally song, dissonance; Vanguard / Lore |
| Druid | mana, nature charge | terrain/healing | entangle, regeneration, later shapeshift if feasible; Grove / Wild |
| Monk | ki | mobility | dash strike, deflect, stagger; Wind / Iron |
| Paladin | mana, oath | tank/support | smite, protective aura; Sentinel / Radiant |
| Ranger | stamina, focus | ranged/scouting | mark quarry, volley, tracking; Beast / Warden |
| Sorcerer | mana, surge | burst | elemental shaping, overcast; Storm / Flame |
| Warlock | mana, pact | sustained magic | curse, tether, eldritch bolt; Abyss / Astral |

Six attributes proposed: strength (melee force), dexterity (finesse/aim), constitution (health/mitigation), intelligence (arcane scaling), wisdom (support/wards), charisma (aura/pact/social). Only map attributes that produce visible effects. Class pick at onboarding; one respec trial in town and affordable later respec. Hybrid specialization post-MVP; avoid unrestricted combinations until PvE balance is stable. Level 1 identity+passive, 3 first specialization, 5 signature, 10 capstone, 15+ later advanced nodes. Non-caster play must be equally expressive; class restrictions apply to active abilities, not every piece of mundane equipment.

### Casting specification
Prefer Iron's engine for spell hitboxes, animations, casting, mana and scrolls, through verified APIs/config. **Do not implement a second canonical mana pool** if Iron's is authoritative. Our adapter owns unlocked spells, class eligibility, mastery, class modifiers and encounter rules via supported hooks. If class checks cannot be enforced on every casting path, prototype custom controlled spells first; never rely solely on UI hiding.

No spell slots. Mana regenerates (e.g. 3/sec combat, 8/sec out of combat on base 100 pool; test with upstream units). Cantrips cheap and frequently usable; strong AoE cooldown, large mana cost and telegraph; long sustained effects take concentration so casters cannot layer endlessly. Interrupted casts have clear feedback. Healing can target companions, no friendly fire default. Prevent block-destruction in protected sites and spell teleport bypasses. One shared global cooldown only if needed for clarity; use per-spell cooldowns. Spell bar with 6–8 equipped abilities, spellbook UI for swapping in safe areas, input conflict review, explicit hotkeys and controller-friendly UI later.

| Example ability | Initial cost/cooldown | Gameplay |
|---|---|---|
| Arcane spark | 5 mana / 1 sec | consistent low-power ranged damage |
| Frost lattice | 20 / 10 sec | area slow and freeze buildup, reduced against bosses |
| Rally ward | 28 / 18 sec | ally mitigation for 5 sec |
| Solar beam | 40 / 25 sec | telegraphed channel, interruptible |
| Abjure | 15 / 12 sec | short timed shield against spells |

Use mastery.unlock and spell.claim records; test scroll casting, spellbooks, equipment casts, death, reconnect, cooldowns, block edits and combination caps. Spell discovery through master NPC, dungeon grimoires, boss trials, research and craftsmanship. Class abilities on real-time game logic, not exact tabletop rolls. See SRD attribution direction: https://www.dndbeyond.com/srd .

## 4. Equipment, monsters and combat
Adopt Simply Swords/Better Combat base, then define single rarity hierarchy: common (craftable), uncommon (profession/craft upgrades), rare (regional affixes), epic (boss-forged/specialized), legendary (named build-defining) and relic (campaign milestone). Unique means a special fixed identity/behavior, not necessarily maximum DPS or one copy across server. Legendary gear accessible via clear boss/quest routes and duplicate salvage. Avoid ubiquitous damage multipliers, unrestricted life steal, immortal tanks and flight-skipping weapons.

Loot contract: item family, source encounter, region/tier, weight, affix pool, level/requirements, fixed effect, internal proc cooldown, salvage yield, binding/tradability, pity counter and upgrade path. Item instances use data components with server-side validation; no client-supplied stat authority. Keep modded item ids in lookup tables.

Examples of original future legendaries:
- **Stormwake** (spear): spring-charge after a dash, lightning chains to a limited number of enemies. Earn from sky warden/flight trial.
- **Oathkeeper** (shield): intercept an ally's heavy hit with an internal cooldown; defensive build.
- **Lantern of Last Light** (staff): heal a companion and temporarily reduce their Hollow dread.
- **Cinderforge** (warhammer): builds heat with controlled heavy attacks, releases shockwave at threshold; overheats if spammed.
- **The Glass Compass** (dagger): bonus against isolated marked enemies; scouting relic.
- **Rootbound** (bow): marked enemy occasionally roots nearby minions; useful against waves, not bosses.
- **Skywright's Signet** (accessory): ship repair/engineering efficiency in bounded context, not a damage upgrade.

Monster taxonomy: wildlife (passive), bandit/pillager (ranged/flank), undead (hordes), elementals (resistance pattern), constructs (breakable armour), beasts (charges), corrupted (dread and sound), aerial raiders (dock/escort encounter), miniboss and world boss. Give each a readable silhouette, audio cue, threat range, counters, reward/material and spawn rules. Use existing mobs first; create original AI/GeckoLib-style animated models only for missing roles (library compatibility to verify). Spawn budgets by chunk/region, no stacking three global spawn-overhaul mods. Boss design: telegraph → pattern → counter window → recovery, with phase transitions. Scale HP and limited damage by active party size, not raw server population; party roles helpful, not mandatory. Add 1-player and 2-player alternatives to locked roles.

## 5. Alternative resources and professions
Three routes for common materials, four for selected ones. Target similar net resource value per active hour after transport and upkeep; not equal stacks of every ore. A new adventurer should be able to choose an activity.

| Need | Manual mining | Engineering | Adventure/other |
|---|---|---|---|
| Iron/copper | accessible ores | Create Ore Excavation and processing | foundry caches, salvage contracts, trade |
| Andesite/stone | quarry | excavator/drill | excavation expeditions, quarry merchant |
| Gold | deep veins | advanced vein station | faction bounties, ruins |
| Food | farming/hunting | harvester, kitchen logistics | trade, provisions contract |
| Brass / precision components | mine ingredients | engineering processes | shipyard contracts yielding either components or ingredients |
| Rare alloy / riftore | hazardous zones | specialized deposits unlocked later | boss tokens, extraction, public contracts |
| Enchanted materials | magical gathering | bounded ritual production | dungeons, bosses, dismantling |

Resource crates are selectable at expedition exit (e.g. choose ore, herbs, fuel inputs or crafting materials). Dungeon examples 20–30 min: ore crate, XP, named loot chance, boss currency. Guarantee completion rewards; random gear is bonus. Prototype throughput with spreadsheet/test telemetry: direct mining vs mechanized drills vs expeditions. Example baseline 20–40 net iron-equivalent per 20 minutes for routine early activities, tune by testing; engineered throughput higher after meaningful capital investment. Ore Excavation defaults to infinite veins: cap speed/output via supported configuration/recipes/stress/maintenance or wrap in depletion/permit system if API permits. Do not promise finite deposits without implementation. Regenerative resource deposits or renewable contracts avoid stripping the permanent world.

Profession progression: engineer (stress, maintenance, parts), miner (vein surveying, excavation), smith (refine/repair, fixed upgrade recipes), farmer (crops/seeds), chef (provisions), alchemist (potions/rituals), cartographer (maps, routes), tailor/artificer (accessories). Every player can learn basics; specialization boosts efficiency/unlocks recipes, not frustrating exclusivity. Farmer's Delight cooking + Create belts/harvesters; specialty crops and meals grant mutually exclusive expedition buffs (stamina, cold tolerance, mana recovery), not stacking invulnerability. Optional seasons after crop simulation test. Stockpile grain and meals for siege supplies, cook food that is relevant but not mandatory to log in. 
Economy: one account-bound progression currency (boss marks), one tradable town currency if needed; ordinary resource trading/barter; no real-money economy. Reward sources and sinks ledger (repair, fuel/maintenance, town upgrades, consumables, permits). Cap passive farms and high-volume storage/chunk loading if profiling requires. Avoid teleport storage, global market or oversized backpacks that make freight pointless. Report faucets/sinks, scarcity and exploits.

## 6. Airship and industrial engineering
Retain Aeronautics' full core vehicle content (assembly, envelope/lift, propellers, bearings, wheels, physics). Campaign gates are recipes/parts, route certifications, dock facilities, resources and encounters rather than wholesale removing its toys. Test all gating paths; avoid hard blocking mod internals without API. Airship use cases:
- Scout and cartographer: compact aircraft for remote landmarks and surveys.
- Expedition ship: berth, cargo, medical stash and dining table; mobile home for party with tested seat/inventory safety.
- Freight barge: bulk ore and food from regional deposits to city. Reward reliable delivery; distinguish cargo tonnage from ordinary personal inventory without needing custom weight on day one.
- Patrol craft: escort and sky encounters, crew stations and future mount integration.
- Industrial platform: moving drills only if supported and stable; otherwise use land drills at dedicated mines.
- Rescue/repair service: recovery tug, field toolkit, beacon, optional disabled-ship jobs.

Progression: sail/road exploration → starter engineer licence from foundry → small balloon/aircraft → precision propulsion and bigger cargo → high-altitude route charts → advanced shipyards and relic components. Sky islands, high cliffs, remote docks, cargo contracts and aerial bosses make flying a goal. Gate relevant rewards rather than arbitrary altitude barriers. Prevent spell blink, Elytra, teleport or Nether shortcuts from trivializing route contracts; evaluate Elytra recipe/access and restrict teleport in active instances; no blanket removal without decision. Early airship unlock within 2–4 enjoyable hours after first test, not a long industrial grind.

Custom AirshipService owns dock registration, ownership/team access, contract cargo seal, route checkpoint records, salvage/recovery tickets and limits only where supported. No rewrite of Sable physics. Test ship unload/reload and restarts, chunk boundary, multiple players aboard, dismount, death, disconnect, claims, inventory duplication, explosions, cannons, permissions, accidental collisions, docking, altitude and peak load. If integration fails, use stationary turret and docking contracts first. Do not use ship guns as required until verified.

## 7. Settlements and the siege system
This is the signature original endgame system. We should not blindly build on MineColonies: it is capable of town hall levels, workers, guards and raids, but a second settlement progression or mandatory NPC schematic builds might conflict with our player-designed cities. Run a one-day comparison on a test world: MineColonies + CustomRaids vs simple custom Town Hall. Choose MineColonies only if ownership, arbitrary player architecture, raid controls, NPC AI/load, external diplomacy and data persistence meet requirements. Otherwise use a custom Town Hall block, a small set of custom services, optional decorative/merchant NPCs; never run two siege schedulers.

### Town hall charter
Player places Town Hall in unclaimed approved land, creates settlement UUID, names it, adds members and permissions. One active town per team during MVP. Claim boundary polygon/rectangle with configurable maximum size; reject overlaps and protected region footprints. Town inventory holds materials/food/ammo resource credits only when players actually deposit items, not broad chest scanning. Break/move/rename requires authorized migration; no duplicate claims or loss after restart.
| Tier | Unlock requirement examples | New functions |
|---|---|---|
| 1 Outpost | charter, beds, 1 stockpile | claim, notice board, basic defence |
| 2 Village | stable food supply, workshop, construction materials | smith/kitchen, garrison, walls, trade contracts |
| 3 Town | air dock, forge, watchtower, boss mark | crew-supported defences, upgrade research, siege invitation |
| 4 Stronghold | first covenant completed, reinforced core, supply readiness | artillery emplacements, coordinated waves, advanced rituals |
| 5 Citadel | regional bosses, multiple siege victories, investment | regional trade and elite encounters, city cosmetics |

Building recognition: players mark anchors, build structures freely within footprint, relevant block tags and required facilities checked at registration/upgrade only; avoid scanning thousands of blocks every tick. Optional NPC worker jobs and limited visible NPCs. Roles mayor/officer/builder/quartermaster/member/guest with explicit permission. Town scoreboard: rank, food, morale (future), storage, construction projects, ward integrity, forecast, raid history; no daily login decay.

### The covenant trigger
Party finds/steals an original artifact, **The Sovereign Ember**, from a chapter dungeon. Bringing it to the town does NOT start a siege unexpectedly: mayor places in ward pedestal and confirms an explicit covenant showing consequences, difficulty and initial preparation window (e.g. at least 48 real hours configurable). Award pact benefits, new recipes and unique siege reward track. If group declines, they keep adventuring normally. Covenant may be suspended via agreed rules, never during an active wave to avoid exploits. Alternate trigger is consensual challenge board. No compulsory offline combat.

### Siege state machine
DORMANT → ARMED → WARNING → PREPARATION → ACTIVE_WAVE → INTERMISSION (repeat) → RESOLUTION → COOLDOWN → WARNING.
- Configurable interval: initial 72 hours (real time), but launches only in agreed player-active windows with minimum online members. Default suggested weekend or scheduled time plus manual ready vote; if group is absent, remains pending with no escalation. Initial trigger and next_due_at persist using wall-clock timestamps; active timers use game ticks; restart resumes or safely aborts with refund according to checkpoint rule.
- At start verify claim, protected corridor, wave spawn anchors outside claimed perimeter, safe playable route, members, town core anchor, ammunition and entity budget. Freeze selected difficulty for event. HUD: time, wave number, enemy count, core HP and defend objectives.
- Wave 1 scouts/infantry; wave 2 shielded and ranged squads; wave 3 breachers targeting designated gates and siege nodes; wave 4 specialist disruptors and aerial or alternative grounded threats; wave 5 commander. MVP three waves, ~12–20 minutes including intermissions. Mix enemies and mechanics, not merely thousands of HP.
- Raid enemies own siege UUID and team; pathing targets approved objective nodes via waypoint graph; cannot attack other towns or bypass arbitrary defensive walls through teleport. Flying threats target marked towers/wards only, not unbounded random grief. Breachers damage defense nodes/virtual HP, never unrestricted player blocks, storage or world terrain.
- Difficulty budget example: base 12 threat points, +5 per town tier after 2, +3 per covenant victory capped initially at +30, +4 per active eligible defender after first, and +2 per wave after first. Enemies cost 1/2/4/8 points. Cap active units per raid at 25 for MVP, reinforcements spawn as earlier units die; simultaneous raids bounded. Difficulty snapshot, not race with login. Estimated example only.
- Each wave must terminate on kills, objective completion or timeout. Watchdog cleans entities and resolves stale state. Disallow trivial spawn trapping, leaving chunk and reconnecting for loot, or spamming mob spawns. If navigation fails, reroute approved anchors or abort safely, never punitive force-spawn inside player home.
- Win: core survives commander/objective; personal medals, town credits, rare blueprints, repair materials, upgrade reputation. Failure: temporary ward disabled and partial safe supplies penalty/repair project; never wipe town, possessions or veteran progress. All destruction limited to preauthorized siege-built nodes with repair state.
- All rewards issued once per siege UUID + wave/event ID + player UUID. Reward claim persisted before or atomically with delivery; use recoverable claim ledger and test crash windows.

### Tower defence and gunner stations
Prototype Create Big Cannons as staffed fixed emplacements, separate auto defence with Silence's Turrets candidate, and custom basic ballista block if ownership, ammo or API fails. No assumption existing mods provide every feature. Desired defence tree: watchtower (warning/scout information), ballista (single target), repeater (fodder), arcane tower (slow/area), heavy cannon (breach elites), ward pylon (protect core), supply depot (ammo). Turret logic: owned settlement, firing arc and LOS, priority list (nearest/siege enemy/flying/armoured), range, rpm/cooldown, ammo/energy draw from linked depot, upgrade cost, no friendly fire/no shooting outside approved event region, load budget. Operator sits in mount, aiming/firing server validated; manual actions must obey cooldown, ownership, ammo. Automatic & manual mode, with stronger accuracy/abilities for active gunners not infinite range. Engineer repairs/reloads, healer handles defenders, fighter holds choke point, ranger handles specialists. Validate no client aim spoofing, packet spam, unattended infinite ammunition, friendly damage, cross-claim fire or off-server escalation.
Create integration: supply lines/belts, mechanical loaders and player-operated artillery; prove API support; MVP stationary defence can use original ballista with inventory. Tower placement and enemy routes matter; multiple approach paths and chokepoints; fairness tests on irregular terrain and solid walls.
Admin tools: inspect status/next due, dry-run spawn anchors, start warning, pause/abort/refund, recover stuck waves, archive history and migration dry-run. Audit every admin action.

## 8. Dungeons and alternative content
Public generated ruins yield discovery and one-time per-player loot (Lootr). Our repeatable expedition system uses a separate prebuilt reserved encounter world with isolated arenas or template cells, preallocated slots and a portal access controller. MVP one reusable arena at a time; true concurrent instances later. A dynamic per-party dimension creator is NOT required or assumed available. Entrance: party locks selected contract and difficulty, reserve cell, snapshot membership and rewards eligibility, teleport with clear return point. Adventure mode/region policy only inside arena. Phase state and encounter actors bound to run UUID. Leave/rejoin window, reconnect to safe staging if expired; timeout/resolution, partial failure, cleanup, reset template and release cell after verifying empty. No reset in permanent world. Entry/items not duplicated by reset. Boss unit and party scaling test. 
Types: resource foundry, haunted crypt, puzzle vault, caravan escort, aerial salvage, hunt, defence contract, world boss, faction diplomacy. 20–45 minute repeatable content with opt-in modifiers, no mandatory daily treadmill. Chapter content provides story consequences. Reward pool includes useful materials/free choice crates, unique crafting templates and personal XP; repeated farming attenuated only where it undermines economy. Each dungeon spec includes ID, layout, approach, 3 encounters, enemy tables, fail/rejoin, entry limits, expected duration, reward distribution, routing, lore, tests.

First dungeon: **The Buried Foundry** — short cave approach, mechanical gate (switch puzzle), forge golem miniboss, supply vault choice, commander telegraph phase. Clear gives common metals or precision parts, first engineering licence, chance of smith item. No required magic class. 
Second: **The Bell Beneath the Mire** — sound-sensitive horror foyer, three ward anchors, extraction with luminous relics. 
Third: **Sovereign Vault** — chapter-three artifact; optional settlement covenant, do not automatically arm town.

## 9. Horror shard: The Hollow
Use Deeper and Darker's Otherside as prototype for horror exploration, or officially use that dimension by name with custom quests layered over it. Final original Hollow dimension only if needed (custom worldgen definitions, ambient sounds, models and ruins). Do not duplicate the Otherside assets or rename upstream content deceptively. The world is frightening through uncertainty, darkness, sound and scarcity, not nonstop loud jumpscares. 
Mechanics: dread 0–100 rises in marked corrupted zones and events (not every minute universally); warded camp, light sources, group rituals and cleanses counter it. Thresholds affect audio/visual atmosphere, slight debuff and encounter chances; provide accessible reduced-flashing, reduced audio effects and clear indicators. Never remove inventory with no warning. Lantern fuel/wards created by farmers, alchemists, engineers; cursed relic extraction requires route and preparation. 
Entry: discovery quest/licence, portal stabilization, choose extraction deadline optional. Exit: safe gate plus limited flare/recall with reward cost if stranded; no permanent softlock. Encounter roles: sound hunter, mimic (clearly telegraphed on repeated encounters), drifting wraith, ward eater, boss. Use existing mobs first and only custom spawn rules where supported. Hollow resources upgrade wards, magic equipment and city defences, not mandatory for basic farm or mining. Test dread, disconnects, portal return, player death, multiplayer synchronization, reduced-effects option, disabled griefing.

## 10. Living world simulation and roleplay
Factions begin as 3: free town guild (building/trade), skywrights (shipping), veil wardens (rift). Reputation levels unlock contracts, recipes, route clues, faction-specific cosmetics; no permanent lockout for one mistake. World state panel shows discovered facts and regional status, never provides spoilers or live player surveillance.
Event director tick every 5–10 seconds, not per entity per tick. Uses calendar + region tags + active players + prior state + cooldown + random seed. Event examples: trade caravan, dock delivery, wandering beast, fog event, ruined outpost needs help, seasonal harvest, rift disturbance, siege forecast. Events have eligibility, location, active-player cap, timers, owner, completion condition, failure/expiry outcome, reward policy, cleanup. Broad persistent consequence: completing route restores occasional merchant stock; clearing corruption lowers regional threat for several days; neglect temporarily makes optional route less profitable, does NOT destroy player builds. World changes limited to approved sites and queued at safe boundaries. Keep at most a few active events serving current players. Use lightweight background counters, no fully simulated offscreen mobs/citizens.
Town meeting system: real chairs, armory equipment displays and banners, map table block entity with shared pins/objectives per party, host-select contract, roles readiness toggle, brief/ping, persistent marker set with server authorization. MVP use Handcrafted chairs, physical map and FTB Quests/contract board; custom table later. Add voice chat for proximity, party channels if supported; text fallback. Inns, cooking stations, book journals, trophies, named mounts, guild notice board, role emotes optional. 
NPCs: basic scripted merchants and task NPCs first with dialogue trees/states, original lore, no player impersonation. AI-generated offline draft dialogue/content optional with human review; no runtime external AI call required. If live AI considered later, enforce budgets, rate limits, privacy, deterministic reward rules, moderation and offline fallback.

## 11. Software design and repository
Use one custom mod initially, organized into feature packages. One core owns canonical state; optional adapters isolate mod API calls. Keep hard dependencies only for mandatory integrations and verify actual method signatures against pinned source/docs. No placeholder "integration" considered complete. 
```
living-world/
  CLAUDE.md
  docs/
    LIVING_WORLD_MASTER_PLAN.md
    decisions/              # ADRs
    compatibility/        # tests and dependency lock reports
    world/                # seed notes, landmark register, build guides
    balancing/            # curves and telemetry, loot/resource targets
  game/                   # NeoForge mod project + pinned Gradle wrapper
    src/main/java/<namespace>/
      core/               # lifecycle, IDs, services, config, migration
      character/          # profiles, classes, XP, spell/weapon permissions
      world/              # region index, campaigns, event director
      expedition/         # run state, arena pool, reward ledger
      settlement/         # charter, membership, buildings, tier, treasury
      siege/              # scheduling, waves, objectives, state
      defence/            # tower blocks, gunner, ammo
      logistics/          # docks, routes, cargo, profession contracts
      hollow/             # dread, portals, extraction
      integration/        # Iron's, Create/Sable, claims, FTB, optional mods
      network/            # bounded payloads, handlers, permissions
      client/             # HUD, screens, keybinds, rendering
    src/main/resources/   # assets and data/<namespace>/...
    src/test/             # pure logic + GameTests/integration fixtures
  pack/
    manifest/             # exact version/loader/project artifact + checksums
    config/
    defaultconfigs/
    kubejs/
    datapacks/
    resourcepacks/
  worlds/templates/       # versioned original structures, not live saves
  ops/                    # start, backup, restore, deploy, profiler scripts
  tests/                  # compatibility scenarios and multiplayer checklists
```
Use stable namespaced registries and validated JSON definitions for classes, unlocks, abilities, bosses, regions, contracts, loot, event templates, settlement tiers, siege waves and tower stats. Schema version required. Parse all, validate foreign keys/references, stage then atomically swap safe reloadable defs; immutable worldgen definitions require planned restart/new world. Don't hot-reload active siege rules mid-event. Add format validation and unit tests at build. Set canonical registry IDs once; migrations for renames.

Data ownership: NeoForge per-player attachments for character profile (copy on death defined), global persistent world/settlement/expedition state via server SavedData or equivalent verified for pinned API, item components for unique item metadata. External SQL not necessary for single server initially. Persist transaction journal/claim records recoverably; benchmark durability behavior on crash. Never mutate server state from client or background thread. Offline event simulation uses data only. 
Core records (conceptual, not code contracts yet):
- PlayerProfile {uuid, schemaVersion, classId, specializationId, xp, unlockedAbilityIds, professionRanks, reputation, partyId, townId, discoveries, cooldowns}
- Region {id, dimensionId, bounds, tier, factionId, discoveredBy, stateFlags}
- Settlement {id, ownerTeam, membersRoles, hallAnchor, claimBounds, tier, structures, supplies, covenantState, nextDueAt, activeSiegeId}
- Siege {id, settlementId, state, difficultySnapshot, templateId, waveIndex, scheduledAt, activeTicks, enemiesById, objectiveHP, defenders, claimedRewardIds}
- Expedition {id, partySnapshot, arenaId, status, encounterState, eligiblePlayers, claims, expiry, returnPoints}
- RouteContract {id, dockIds, checkpointIds, ownerTeam, cargoSeal, status, deadline, receiptId}
- RewardTransaction {id, playerOrTownId, sourceId, sourceStage, itemsOrCredits, pendingOrClaimed, receipt}
Network messages include class select, ability use/request, party ready, map marker, turret aim/fire, town upgrade and snapshot/sequenced delta. Validate sender, dimension, range, team, permission, resource cost, registered ID, rate, cooldown, payload bounds and active state; client never tells server damage, currency, win status or trusted UUID. Small HUD synchronization to interested players, no global full-state broadcasts. 
Admin commands under /livingworld: diagnostics, version, player inspect/respec grant, region inspect, contract validate/abort, settlement inspect, siege status/start/abort, rewards recover, migrations verify. Permission levels and structured logs; dry-run for risky actions. Backup before migrations.

## 12. Phased implementation / backlog
Effort labels S (small scoped task), M (several connected tasks), L (subsystem), XL (multi-sprint). These are relative, not promises. For a solo owner + AI, initial enjoyable slice likely weeks rather than a weekend; full vision is months or longer including playable content, testing and worldbuilding. Scope adjusts after spikes. Gate each milestone before next. 
| ID | Priority / effort | Deliverable | Dependencies / acceptance |
|---|---|---|---|
| P0-01 | P0 M | Initialize repo, ADRs, Gradle/NeoForge clean mod and CI | fresh client/server launch; dedicated server no client-class crash |
| P0-02 | P0 M | Create/Sable/Aeronautics lock | two clients assemble, fly, unload, reload and restart without lost ship |
| P0-03 | P0 L | Combat and spell integration spike | 4 players fight and cast; all spell entry paths identified; no bypass of class gate |
| P0-04 | P0 M | Terrain/structures seed comparison | 5 seeds; stable generation; select one with hub/ore/sky route |
| P0-05 | P0 M | Siege mods evaluation | MineColonies/custom alternatives with one turret and cannon tested; write build/buy ADR |
| P0-06 | P0 M | Ops staging, backup, recovery | restore test demonstrates correct player inventory, world and physics vehicle state |
| P1-01 | P0 M | Profile, save migrations, registry definitions/network | restart/reconnect/death persistence; schema fixture validation; invalid packets rejected |
| P1-02 | P0 L | Four class prototypes, abilities + small tree | 4 classes; 3–4 meaningful actions each; mana and stamina no duplicate pools |
| P1-03 | P0 L | Build Hearthvale hub, nearby curated POI + generated wilds | starter charter, chairs, boards, dock, map, visible path |
| P1-04 | P0 M | Resource alternatives, core recipes, farming/drills | one 20-min combat resource route plus mine and machine with comparative metrics |
| P1-05 | P0 L | Foundry expedition, boss loot and claim ledger | party run, failed run, reconnect, reward once, clean arena reset |
| P1-06 | P0 M | Airship unlock and delivery contract | craft starter craft, visit destination, deliver actual cargo, claim once |
| P1-07 | P0 M | First public event and basic journal | event broadcasts locally, resolves state, clean despawn, retry/restart test |
| P2-01 | P1 L | Town hall, claims/permissions, roles, tiers 1–3 | town can be founded, freely built, upgrade material debit, no double claim |
| P2-02 | P1 L | Artifact trigger, scheduler, 3-wave siege | opted in, advance clock, offline deferral, restart in warning/active, resolve |
| P2-03 | P1 L | One manual and one auto defence | ammo, ownership, targets, core hit logic, no friendly/unbounded damage |
| P2-04 | P1 M | Victory/failure repair and reward loop | repeated siege and failure recovery without wiping builds; reward idempotent |
| P3-01 | P1 L | Horror shard quest and ward/dread loop | safe entry/exit, 2 players, accessibility controls, recover on disconnect |
| P3-02 | P1 XL | Six more POIs, two dungeons, logistics routes | each purposeful reward and clear return route |
| P3-03 | P1 XL | Other 8 classes in pairs, unique equipment and trees | no invalid combinations, build diversity and class balance playtests |
| P3-04 | P2 L | Faction progression, map table, contracts, professions | party pins synchronized; roleplay stations support tangible gameplay |
| P4-01 | P2 XL | Full turret tree, higher town tiers, aerial threats | tested load, targeting, counterplay; ship weapon integration optional |
| P4-02 | P2 XL | Endgame bosses, campaign endings and seasonal expansion | content dependency map, safe expansion, retention testing |
| P4-03 | P2 L | Polish, accessibility, packaging, moderation, load test | reproducible installed pack, clean migration, stable playtest |
 
Vertical slice completion target: two to four friends start from nothing, select class, farm or mine, find expedition, win distinctive loot/resources, craft and operate a small aircraft, fly delivery route, and return home. Later slice adds town upgrade, deliberate covenant activation, three siege waves and repair. Only after these work build huge chapter maps or every spell. Do not start with custom models for 100 weapons, dynamic dimensions, complex NPC AI or a public economy.

## 13. Testing, deployment and performance gates
Developer workflow: feature branch per bounded ticket, first failing test or clear repro, minimal implementation, automated validations, multiplayer scenario, document result/status and limitations, pull request. Never allow AI to replace stable world config, update packs blindly or invent API endpoints. Avoid concurrent agents touching same class/world template/config; owner/lead integrates. Treat mods and generated data as untrusted until validated; no secrets or live world backups in Git.

Dedicated test environment and server separate from production. Start on suitable modern high single-thread performance CPU, SSD/NVMe and initial 8–12 GB Java heap hypothesis for small group; host needs additional RAM, clients need separately tuned allocations. Measure JVM GC, memory and CPU; no blanket "more RAM fixes lag." Target at least 20 TPS with p95 main-thread tick <=50 ms during normal play; load rehearsal 2/4/8/12 clients/representative entity and aircraft counts. For peak sieges, 95th percentile and stalled tick count tracked; tune with server profiler, not unbounded micro-optimizations. Check entity, block entity, chunk, AI, packet, physics body counts; budget each. Tune view/simulation distance, cap concurrent expeditions/raids, avoid uncontrolled chunk loaders and keep an explicit policy for moving structures. Pregenerate fixed routes, never pregenerate huge border during play. 
Compatibility matrix: client boot, dedicated boot, login, worldgen structure/biome sample, recipes, packet registry, spell damage, animation, mob spawn, loot, claims, seat interaction, ship assemble/dock, chunk transition, salvage, restart, backup and recover. Run new mod additions in isolation then combination. Capture logs, artifact hashes and steps to reproduce. No "passed" without evidence.
Gameplay tests: early resources per hour (3 paths); class DPS, effective HP, mana, combat uptime; party compositions; gear rarity and duplicates; solo entry; PvE player damage; protected region grief; exploit via crafting/loot automation; group reward crash windows; tower pathing and wave scaling; offline siege; partial failure; portalling back; cross-town permissions. 
Backup: frequent rotating world/config/data snapshots, maintenance quiesce/flush and test restoration before release; store offsite if possible. Test restores to fresh staging, including modded dimension and Sable state. Deploy pinned pack only after staging; maintenance announce and backup before version changes; rollback binary + configs + corresponding pre-migration save, never downgrade edited live data alone. Separate server secrets and voice port rules. Whitelist/offline-mode false (online authenticated server), admin roles, log moderation, clear grief rules, PvE only for MVP. Public launch requires explicit consent/community policy and licensing review.

## 14. Decisions the owner should confirm before coding expands
1. Private friends-first or public MMO? Proposed: 4–12 friends, scale gradually.
2. One shared town or multiple rival settlements? Proposed: cooperative town(s), separate claims, no PvP.
3. Is aircraft availability early, midgame or aspirational? Proposed: early basic craft, late high-spec builds.
4. Is death forgiving? Proposed: keep durable class/quest progression, recoverable equipment/grave mechanism after compatibility test, no permanent character death.
5. Is Minecraft building unrestricted? Proposed: player wilderness/claims free; protected core sites and dungeon rules.
6. Story length and setting? Original Shattered Realms names are temporary; can adapt Wout's existing Mal'Metheren D&D world if he wants, with his own lore.
7. Town architecture ownership? Proposed: free-build anchor system rather than mandated MineColonies structures; confirm after spike.
8. Siege cadence and punishment? Proposed: ~72h, online consent, bounded node damage; never offline siege.
9. Mandatory horror? Proposed: optional early exploration, later ward progression route, accessible controls and alternate paths.
10. Art direction and asset ownership? Original high fantasy + mechanical aviation; use mods under their terms, commissioned/original resources.
11. How much progress persists between campaigns? Proposed permanent characters/town, new exploration areas, not seasonal wipe.
12. Target host/budget and concurrent player count? Benchmark before purchase.

## 15. First Claude task (do not skip)
Read this plan and CLAUDE.md. Create an evidence-backed compatibility register and reproducible minimal NeoForge project, not the entire MMO. Pin Create/Sable/Aeronautics exact compatible files. Dry-run clean launch; test two clients, assemble and fly ship, cross chunk, dock, restart, reload and verify cargo integrity. Record actual artifacts, checksums, source links, license, dependencies and crash logs. If uncertain, stop and present exact blocker and next experiment. Do not start town/skill work until base is stable.
