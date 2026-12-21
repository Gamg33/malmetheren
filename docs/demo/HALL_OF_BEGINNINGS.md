# Hall of Beginnings demo (DEMO-01)

A playable vanilla-datapack prototype of onboarding: arrive in a hall, spend a fixed starter purse on a class
and gear, earn resources without mining, follow a short questline, and carry a banner to start the campaign.
It exists to feel-test the loop **today**. The canonical systems live in the `livingworld` mod
(class system PR #1 on Iron's Spells, siege core PR #3); see ADR 0006 for why this is a datapack.

- Generator: `tools/demo/build_demo_pack.py` (edit this, not the generated files)
- Datapack: `pack/datapacks/livingworld_demo/` (Minecraft Java 1.21.1, pack_format 48, namespace `lwdemo`)
- World builder + self-test: `ops/demo/build_demo_world.sh`
- Two-client test: `tests/demo/bot_test.mjs` (two mineflayer bots on a real dedicated server)
- CI: `.github/workflows/demo.yml` builds the world, uploads it as the `livingworld-demo-world` artifact, then runs the bot test

## Play it

**Single player (fastest):** download `livingworld-demo-world.zip` from the latest *Demo map* workflow run
(Actions tab, or the PR's checks), unzip into `.minecraft/saves/`, open **Living World Demo** with a
**vanilla 1.21.1** profile. Turn cheats on via *Open to LAN* if you want the admin functions.

**Make the world yourself (no download from Actions):** Create New World, cheats on, World Type *Superflat*,
*Customize* > *Presets*, paste `minecraft:bedrock,124*minecraft:stone,3*minecraft:dirt,minecraft:grass_block;minecraft:plains`,
add the datapack under *Data Packs*, create, then run `/function lwdemo:setup` and `/kill @s` (or rejoin) to land in the hall.

**Any existing 1.21.1 world / server:** copy `pack/datapacks/livingworld_demo` into `<world>/datapacks/`,
`/reload`, then as an op run `/function lwdemo:setup` in a flat world (it builds around x=0, z=0..-130 at y=64
and overwrites what is there; use a throwaway world). The pack is pure vanilla, so it also loads in the NeoForge pack.

**Settlement mode (real terrain, e.g. the ATM10 Aeronautics server):** on a fresh normal world, run
`/function lwdemo:setup_settlement`. It carves a level plateau over x -48..47, z -144..47 (floor y=64, everything above
removed, one chunk row every 5 ticks), then builds the same hall, road, fields and Threshold, and sets the world spawn
in the hall. World-wide gamerules (keepInventory, traders, patrols, insomnia) are left as the server has them.
Players start in the hall and walk out past the Threshold into the world. The home-server kit for ATM10A
(project files `living-world/home-server/atm10a/`) runs this once on the first start.
CI builds it on three vanilla normal-terrain seeds and runs the self-test (job `settlement`).
Settlement mode also makes the plateau a **safe zone**: an invisible light block every 10 blocks keeps hostile mobs
from spawning on the grounds, and every second hostile mobs (vanilla list in `tags/entity_type/hostile.json`) that walk
onto the plateau are removed, except the ones our trial, flag ambush and towers summon. On a world built before this,
run `/function lwdemo:admin/safezone_on`; `/function lwdemo:admin/safezone_off` stops the sweep. Modded hostile mobs
are not in the tag, so they are only kept out by the lighting.

**Local server with friends:** `ops/demo/build_demo_world.sh /tmp/demo` gives you a ready server in `/tmp/demo/server`
(`online-mode=false` for the bot test; set it to `true` before letting real players in).

## What is in the map

| Place | Where | What it does |
|---|---|---|
| Arrival | hall south end (0, 65, 26) | spawn, Help / Journal / My Marks / Change Calling signs |
| Twelve shrines | hall side walls | click a sign to pick a class: free; first change free, later 25 Marks |
| Banner pedestal | hall centre (0, 65, 0) | click to raise the Banner of Beginnings (must have a class) |
| Armory | hall north-west counter | weapons, armour, supplies for Marks |
| Exchange | hall north-east counter | **buy** coal, iron, copper, gold, redstone, lapis, diamond, stone, logs; **sell** wheat, logs, mob drops, cobblestone |
| Common Field | west of the road (-27..-18, -52..-40) | ripe wheat to harvest, replant and sell |
| Woodlot | east of the road | oak trees to chop and sell |
| The Threshold | north end of the road (0, 65, -110) | plant the banner here to start the campaign; optional Trial of the Banner |

Inside the hall players are in adventure mode (no griefing); outside they are in survival. `keepInventory` is on.
The hall is spawn-proofed (invisible light grid plus a once-a-second hostile sweep), and players who die respawn
inside the hall (vanilla would put them on the roof) unless they set their own bed.

### Economy (no-mining route)
Everyone starts with **100 Marks** (scoreboard, shown in the sidebar). Faucets: quest rewards (115 total),
selling at the Exchange, 2-4 Marks bounty per hostile kill, Trial rewards. Sinks: Armory, Exchange resources,
class change. Rough rates: 16 wheat = 6 Marks, 1 diamond = 40 Marks (about 107 wheat). Tune after the test.

### Classes (vanilla stand-ins)
Each class gets a **Sigil** (right-click, main or off hand) with one signature ability and a cooldown, plus a
small passive. These approximate the PR #1 design; real abilities come from Iron's Spells via the adapter (P0-03).

| Class | Ability (cooldown) | Passive |
|---|---|---|
| Fighter | Second Wind: heal 3 hearts + Resistance (20 s) | +2 armour |
| Wizard | Frost Nova: 5 dmg + heavy slow within 6 (10 s) | - |
| Cleric | Ward Circle: heal allies within 8, sear undead (20 s) | +1 heart |
| Rogue | Smoke Step: invisibility + speed, blind nearby (15 s) | +15% attack speed |
| Barbarian | Rage: Strength + Resistance 8 s (25 s) | +3 hearts |
| Bard | Rally Song: Speed, Haste, Strength to allies (25 s) | - |
| Druid | Entangle: root enemies, allies regenerate (15 s) | +1 heart |
| Monk | Flurry: 4 dmg within 3.5 + dash (8 s) | +10% speed |
| Paladin | Sacred Aura: allies Resistance, smite undead (20 s) | +2 hearts |
| Ranger | Mark Quarry: nearest enemy glows, slowed, 4 dmg (10 s) | +5% speed |
| Sorcerer | Flame Burst: 6 dmg + ignite within 5 (12 s) | - |
| Warlock | Eldritch Siphon: 5 dmg + Wither, self-heal (8 s) | - |

### Questline (Journal sign or `/trigger lwd.menu set 2`; also an advancements tab)
1. A Calling: choose a class (+10)
2. Arm Yourself: buy at the Armory (+5)
3. Honest Work: sell at the Exchange (+10)
4. Fair Trade: buy a resource at the Exchange (+5)
5. Prove Yourself: slay 5 hostiles (+15)
6. The Banner Bearer: carry the banner to the Threshold (+20 to the whole party, +10 to the bearer)
7. Hold the Line: win the Trial of the Banner (+50 and a choice of Ore / Builder / Quartermaster crate, claimable once)

### The banner
Raising it puts it on the bearer's head (or in their inventory if they wear a helmet). The bearer glows and is
slowed. Raiders ambush the road around z=-64..-72 once per run. If the bearer dies the banner drops as a
glowing, non-despawning item that anyone can pick up. If it is destroyed, stored or placed it returns to the
pedestal and any stray copies are removed. Reaching the altar plants it and starts the campaign for everyone.

### Trial of the Banner (siege drill)
Optional, started from the altar sign. A 30 s **build phase** comes before wave 1 and between waves (`#phase lwd.data` = 1;
2 during a wave). When every participant clicks Ready (sign on the altar's north face, or `/trigger lwd.trial set 2`)
it drops to 3 s. Six **tower pads** (markers `lwd.pad`, `lwd.pad.1`-`6`, 3x3 with 6 blocks headroom) sit two per lane at
(-10,-114) (-10,-106) (10,-114) (10,-106) (-5,-125) (5,-125); the separate towers pack (`lwtower`, siege thread) builds
towers on them. Wave 3 adds two fire-resistant phantoms for anti-air towers.

Original notes: A Banner Keeper appears; 3 waves (zombies, skeletons, a Warband Captain)
spawn west, east and north and scale with party size. Each foe that reaches the Keeper cracks the 20-point Ward
(bossbar). Win = rewards; lose = no penalty, retry. If no participant is within 64 blocks for 30 s the trial is
called off: nothing ever runs while players are away.

## Admin functions (op)
`/function lwdemo:setup` rebuild the map (keeps player data) · `lwdemo:flag/reset` banner back to pedestal ·
`lwdemo:admin/reset_me` replay onboarding as yourself · `lwdemo:admin/marks_100` +100 Marks ·
`lwdemo:admin/night` · `lwdemo:admin/status` flag/trial state · `lwdemo:uninstall` remove scoreboards and helper entities.

## Data and safety
State lives in scoreboards (`lwd.*`) with a version record (`#version lwd.data`, now 1) and an explicit
migration hook (`lwdemo:migrate/run`). Reward payouts are guarded by per-player quest flags, so they cannot pay
twice. All requests come in through `/trigger` and are validated on the server (position, balance, class,
state). The demo never touches anything outside its build area (x -48..47, z -144..47).

## Manual test checklist (two real clients)
The bot test covers these automatically; repeat by hand for feel:
- [ ] Both players arrive at the hall, see the title, 100 Marks in the sidebar
- [ ] Each picks a different class by clicking a shrine; the sigil ability works and shows its cooldown
- [ ] Buy a weapon at the Armory; buying from elsewhere is refused
- [ ] Harvest wheat in the Common Field, sell it, buy a diamond
- [ ] Kill 5 hostiles (night: `/function lwdemo:admin/night`), get the bounty and quest
- [ ] One raises the banner, the party escorts them; the road ambush triggers
- [ ] Bearer dies on purpose: banner drops, the other picks it up
- [ ] Plant it at the Threshold: title for both, quest 6 for both
- [ ] Run the Trial together; then try it once alone and walk away to see it called off
- [ ] Log out and back in, and restart the server: Marks, class, quests and campaign state persist
- [ ] Note what felt too cheap, too expensive, too slow or confusing
