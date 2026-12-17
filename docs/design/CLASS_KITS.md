# Class kits

Generated from `game/src/main/resources/data/livingworld/livingworld_classes/` by `BalanceReport`. Edit the JSON, not this file. Engine `irons` reuses an Iron's Spells spell (cost, cooldown and rank set by our class data); `livingworld` is our own ability, still to be built.

## Barbarian

Bruiser who feeds on the fight: Rage builds as blows land and is spent on raw power.

Resource: **rage**. Attributes: strength, constitution. Armor: medium. Bonus health: 6.

Specializations (level 3): **Berserker** (skirmisher): Grows deadlier as health drops. **Totem** (defender): Calls ancestral spirits to guard the party.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Thick Hide | base | livingworld | passive | - | +6 max health. Taking damage builds Rage, and high Rage makes your swings hit harder. |
| 1 | Cleave | base | livingworld | free | 3 s | Heavy overhead swing that builds Rage. |
| 1 | Rage | base | livingworld | 30 rage | 20 s | Enter a rage: 20% more damage and 20% less damage taken while Rage lasts (drains 5/s). |
| 2 | Challenge Roar | base | livingworld | 15 rage | 16 s | Taunt and slow nearby enemies. |
| 5 | Earthshaker Leap | base | livingworld | 40 rage | 20 s | Leap to a location and slam, knocking enemies up. |
| 3 | Frenzy | Berserker | livingworld | free | - | Passive: attack speed rises as your health falls (up to +40%). |
| 7 | Bloodrush | Berserker | livingworld | 25 rage | 10 s | Charge through enemies, healing 2 health per enemy hit. |
| 10 | Undying Fury | Berserker | livingworld | 100 rage | 180 s | For 6 seconds you cannot die; afterwards heal 25% of the damage you dealt. |
| 3 | Spirit Totem | Totem | livingworld | 30 rage | 30 s | Plant a totem: allies within 6 blocks take 10% less damage for 10 seconds. |
| 7 | Bear Spirit | Totem | irons `summon_polar_bear` | 40 rage | 90 s | Summon a spirit bear that fights beside you for 60 seconds. |
| 10 | Ancestral Storm | Totem | livingworld | 100 rage | 120 s | Your totem calls lightning on nearby enemies for 10 seconds and shields allies beside it. |

## Bard

Battlefield conductor who buffs the party and disrupts foes through rhythm.

Resource: **mana** (pool 100, 3.0/s in combat). Attributes: charisma. Armor: light. Bonus health: 0. Reads scrolls of: evocation, holy.

Specializations (level 3): **Vanguard** (support): Battle songs from the front line. **Lore** (controller): Words that weaken, silence and confuse.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Rhythm | base | livingworld | passive | - | Casting a different ability than your last builds Rhythm (max 3); each stack speeds party cooldown recovery by 3%. |
| 1 | Discord Note | base | livingworld | 4 mana | 1.5 s | A jarring note that damages and briefly slows. |
| 1 | Rally Ward | base | livingworld | 28 mana | 18 s | Allies within 8 blocks take 20% less damage for 5 seconds. |
| 2 | Lullaby | base | irons `slow` | 20 mana | 30 s | A dissonant lullaby: enemies in an area are slowed and take light damage. |
| 5 | Anthem of Haste | base | irons `haste` | 40 mana | 45 s | Grant Haste and speed to nearby allies. |
| 3 | Battle Hymn | Vanguard | livingworld | 25 mana | 25 s | Allies within 8 blocks deal 10% more melee damage for 8 seconds. |
| 7 | Spectral Hammer | Vanguard | irons `spectral_hammer` | 15 mana | 6 s | Summon a spectral hammer strike. |
| 10 | Crescendo | Vanguard | livingworld | 60 mana | 180 s | For 10 seconds party cooldowns recover 50% faster and allies deal 15% more damage. |
| 3 | Cutting Words | Lore | livingworld | 20 mana | 15 s | A psychic jab: the target takes light damage and deals 30% less damage for 5 seconds. |
| 7 | Mirror Double | Lore | irons `scapegoat` | 25 mana | 45 s | Conjure a decoy that draws enemy attention and bursts when destroyed. |
| 10 | Song of Unmaking | Lore | livingworld | 60 mana | 120 s | A discordant blast: damage, silence enemies within 10 blocks for 4 seconds and strip their buffs. |

## Cleric (first playable slice)

Devoted healer and warder who keeps the party standing and burns the undead.

Resource: **mana** (pool 110, 3.3/s in combat). Attributes: wisdom. Armor: medium. Bonus health: 2. Reads scrolls of: holy, nature.

Specializations (level 3): **Dawn** (support): Radiant damage that heals as it burns. **Sanctuary** (support): Wards, barriers and sustained group healing.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Devotion | base | livingworld | passive | - | Healing an ally grants Devotion stacks (max 3), each increasing your healing and radiant damage by 5%. |
| 1 | Guiding Light | base | irons `guiding_bolt` | 6 mana | 2 s | Radiant bolt; the target glows and takes slightly more damage from allies. |
| 1 | Mending Word | base | irons `blessing_of_life` | 20 mana | 8 s | Heal a targeted ally. |
| 2 | Purify | base | irons `cleanse` | 25 mana | 30 s | Remove harmful effects from yourself and nearby allies. |
| 5 | Ward Circle | base | irons `healing_circle` | 40 mana | 25 s | Consecrate the ground: allies inside heal over time and enemies inside are seared. |
| 3 | Radiant Pulse | Dawn | irons `sunbeam` | 30 mana | 16 s | A column of light that burns enemies; undead take double damage. |
| 7 | Dawn Wisp | Dawn | irons `wisp` | 14 mana | 4 s | Homing wisp; kills grant a small heal to the lowest-health ally nearby. |
| 10 | Dawnbreak | Dawn | livingworld | 70 mana | 90 s | Telegraphed 2-second channel ending in a radiant burst that damages enemies and heals allies. |
| 3 | Fortify | Sanctuary | irons `fortify` | 40 mana | 60 s | Grant absorption to allies around you. |
| 7 | Cloud of Renewal (conc.) | Sanctuary | irons `cloud_of_regeneration` | 30 mana | 35 s | Channel a healing cloud that also sears undead. Concentration. |
| 10 | Sanctuary | Sanctuary | livingworld | 80 mana | 150 s | An 8-block dome for 6 seconds; allies inside take 30% less damage and ignore knockback; enemies inside burn. |

## Druid

Keeper of the wilds who shapes terrain, roots enemies and heals through growth.

Resource: **mana** (pool 110, 3.3/s in combat). Attributes: wisdom. Armor: medium. Bonus health: 2. Reads scrolls of: nature, ice.

Specializations (level 3): **Grove** (support): Living healing and growth. **Wild** (skirmisher): Venom, climbing and beast forms.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Nature's Bond | base | livingworld | passive | - | Standing on natural blocks increases mana regeneration by 25%. |
| 1 | Thorn Shot | base | livingworld | 4 mana | 1.2 s | A thorn projectile that briefly slows. |
| 1 | Entangle | base | irons `root` | 25 mana | 20 s | Thorny roots hold a target in place and wound it. Bosses are slowed instead. |
| 2 | Barkskin | base | irons `oakskin` | 15 mana | 45 s | Bark armor reduces damage taken. |
| 5 | Earthquake | base | irons `earthquake` | 40 mana | 30 s | The ground shakes, damaging and slowing enemies. No terrain damage. |
| 3 | Regeneration | Grove | livingworld | 18 mana | 10 s | Heal-over-time on an ally. |
| 7 | Spore Garden | Grove | livingworld | 30 mana | 25 s | Plant pods that heal allies who pop them and burst thorns at enemies. |
| 10 | Heart of the Grove | Grove | livingworld | 70 mana | 150 s | Raise a grove for 10 seconds: allies inside regenerate; enemies at the edge are rooted. |
| 3 | Spider Aspect | Wild | irons `spider_aspect` | 20 mana | 60 s | Climb walls and poison with melee hits. |
| 7 | Poison Splash | Wild | irons `poison_splash` | 30 mana | 14 s | A burst of poison on an area. |
| 10 | Wild Shape | Wild | livingworld | 60 mana | 120 s | Take a beast form for 20 seconds. Feasibility spike required. |

## Fighter (first playable slice)

Armored frontliner who turns punishment into Resolve and spends it to protect or punish.

Resource: **resolve**. Attributes: strength, constitution. Armor: heavy. Bonus health: 4.

Specializations (level 3): **Guardian** (defender): Holds the line and shields allies. **Duelist** (skirmisher): Parries, lunges and out-duels single targets.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Battle Discipline | base | livingworld | passive | - | Landing and blocking hits builds Resolve. At full Resolve your strikes hit harder and you take 5% less damage. |
| 1 | Sweeping Strike | base | livingworld | free | 4 s | Wide arc hitting up to three enemies in front of you. Builds Resolve. |
| 1 | Shield Interception | base | livingworld | 30 resolve | 14 s | Dash up to 6 blocks to an ally and take 50% of the damage they receive for 4 seconds. |
| 2 | Challenge | base | livingworld | 20 resolve | 16 s | Enemies within 8 blocks focus you for 4 seconds. |
| 5 | Unbreakable Line | base | livingworld | 60 resolve | 45 s | For 6 seconds take 40% less damage and ignore knockback; nearby enemies are slowed and attackers take light retaliation damage. |
| 3 | Shield Wall | Guardian | irons `shield` | 25 resolve | 10 s | Raise a spectral barrier that blocks projectiles for allies behind you; raising it bashes enemies in front. |
| 7 | Bulwark Aura | Guardian | livingworld | free | - | Toggle: while above 50 Resolve, allies within 6 blocks take 10% less damage. Drains 4 Resolve/s. |
| 10 | Last Bastion | Guardian | livingworld | 100 resolve | 180 s | For 8 seconds you cannot drop below 1 health and allies within 8 blocks take 25% less damage. It ends in a shockwave; afterwards you are exhausted for 10 seconds. |
| 3 | Riposte | Duelist | livingworld | 15 resolve | 6 s | 0.5 second parry window; a parried melee hit triggers a heavy counter-strike. |
| 7 | Lunge | Duelist | livingworld | 25 resolve | 8 s | Thrust forward up to 8 blocks, striking the first enemy for heavy damage. |
| 10 | Blade Tempest | Duelist | irons `echoing_strikes` | 80 resolve | 90 s | For 8 seconds your melee hits echo a second time and refund 5 Resolve. |

## Monk

Unarmored martial artist with the best mobility, using a few Ki points for decisive moves.

Resource: **ki**. Attributes: dexterity, wisdom. Armor: none. Bonus health: 2.

Specializations (level 3): **Wind** (skirmisher): Gusts and lightning-fast movement. **Iron** (defender): An unbreakable body and crushing fists.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Unarmored Defense | base | livingworld | passive | - | Without chest armor you gain armor and speed. Ki recovers 1 point every 6 seconds. |
| 1 | Flurry | base | livingworld | free | 2 s | Three quick strikes. |
| 1 | Dash Strike | base | livingworld | 1 ki | 8 s | Dash 8 blocks, striking enemies along the line. |
| 2 | Deflect | base | livingworld | 1 ki | 12 s | Reflect projectiles for 1.5 seconds. |
| 5 | Stunning Palm | base | livingworld | 2 ki | 20 s | Stagger a target for 2 seconds (shorter on bosses). |
| 3 | Gale Step | Wind | irons `gust` | 1 ki | 10 s | A gust that knocks enemies back while you leap away. |
| 7 | Thunder Step | Wind | irons `thunder_step` | 2 ki | 10 s | Blink in a crack of thunder. Blocked where teleporting is restricted. |
| 10 | Eye of the Storm | Wind | livingworld | 4 ki | 90 s | Whirlwind for 5 seconds that pulls and lifts nearby enemies. |
| 3 | Iron Body | Iron | livingworld | 1 ki | 20 s | For 4 seconds take 30% less damage; hits taken restore Ki and empower your next strike. |
| 7 | Shattering Fist | Iron | livingworld | 2 ki | 14 s | A blow that breaks armor. |
| 10 | Thousand Fists | Iron | livingworld | 4 ki | 90 s | Rooted 3-second barrage; immune to knockback and taking 20% less damage. |

## Paladin

Holy knight who blends heavy armor, smites and protective auras.

Resource: **mana** (pool 70, 2.1/s in combat). Attributes: strength, charisma. Armor: heavy. Bonus health: 4. Reads scrolls of: holy.

Specializations (level 3): **Sentinel** (defender): Oathbound protector. **Radiant** (striker): Holy vengeance.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Divine Health | base | livingworld | passive | - | +4 max health; immune to poison. |
| 1 | Radiant Strike | base | livingworld | 3 mana | 2 s | Your next melee hit deals bonus radiant damage. |
| 1 | Smite | base | irons `divine_smite` | 20 mana | 10 s | A holy hammer blow that staggers. |
| 2 | Lay on Hands | base | irons `blessing_of_life` | 20 mana | 30 s | Heal a targeted ally. |
| 5 | Protective Aura | base | livingworld | 35 mana | 40 s | Allies within 8 blocks take 15% less damage for 10 seconds. |
| 3 | Oathbound Guard | Sentinel | livingworld | 20 mana | 20 s | Link to an ally; 30% of their damage is redirected to you for 8 seconds. |
| 7 | Binding Oath | Sentinel | livingworld | 25 mana | 20 s | Radiant chains taunt, root and damage a target. |
| 10 | Aegis of the Oath | Sentinel | livingworld | 60 mana | 150 s | For 6 seconds you and allies within 6 blocks ignore spell damage. |
| 3 | Radiant Wisp | Radiant | irons `wisp` | 14 mana | 4 s | Homing radiant wisp. |
| 7 | Holy Charge | Radiant | livingworld | 20 mana | 12 s | Charge forward, damaging enemies and leaving a short trail of light. |
| 10 | Avenging Light | Radiant | livingworld | 60 mana | 150 s | For 10 seconds Smite has no cooldown and you deal 20% more damage. No flight. |

## Ranger

Wilderness hunter: marks prey, scouts ahead and controls fights from range.

Resource: **focus**. Attributes: dexterity, wisdom. Armor: medium. Bonus health: 2.

Specializations (level 3): **Beast** (striker): Fights alongside an animal companion. **Warden** (controller): Snares and arrow storms that hold ground.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Quarry Sense | base | livingworld | passive | - | Marked targets glow; you deal 10% more bow damage to them. Ranged hits build Focus. |
| 1 | Mark Quarry | base | livingworld | free | 6 s | Mark a target for 15 seconds. |
| 1 | Volley | base | irons `arrow_volley` | 40 focus | 15 s | A rain of arrows on an area. |
| 2 | Tracking | base | livingworld | 20 focus | 30 s | Reveal creatures within 48 blocks for 10 seconds (mobs only, never players). |
| 5 | Piercing Shot | base | irons `magic_arrow` | 50 focus | 12 s | An arrow that pierces through every enemy in a line. |
| 3 | Animal Companion | Beast | livingworld | free | 60 s | Call a persistent wolf companion that follows commands. |
| 7 | Coordinated Hunt | Beast | livingworld | 30 focus | 15 s | Your companion pounces on your marked target and pins it. |
| 10 | Alpha's Call | Beast | livingworld | 80 focus | 120 s | Summon a pack for 15 seconds; your companion becomes an alpha. |
| 3 | Snare Shot | Warden | livingworld | 30 focus | 15 s | An arrow that roots its target. |
| 7 | Evasive Roll | Warden | livingworld | 20 focus | 8 s | Roll away and fire a quick shot. |
| 10 | Arrow Storm | Warden | livingworld | 100 focus | 90 s | For 4 seconds arrows rain on a large area, slowing everything inside. |

## Rogue (first playable slice)

Scout and burst striker who builds Combo with quick hits and cashes it in with finishers.

Resource: **combo**. Attributes: dexterity. Armor: light. Bonus health: 0.

Specializations (level 3): **Shadow** (striker): Vanishes, reappears behind the target and ends fights quickly. **Saboteur** (controller): Traps, acids and charges; disarms dungeon mechanisms.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Flanking Instinct | base | livingworld | passive | - | 25% more damage against enemies that are not targeting you. |
| 1 | Quick Cut | base | livingworld | free | 1.5 s | Fast strike that builds 1 Combo. |
| 1 | Eviscerate | base | livingworld | 1 combo | 6 s | Finisher: spends all Combo (1 to 5); damage scales per point. |
| 2 | Smoke Veil | base | livingworld | 1 combo | 20 s | Smoke cloud: enemies inside lose track of you and allies. |
| 5 | Shadowstep | base | livingworld | 2 combo | 16 s | Step behind a target within 10 blocks; your next hit is critical. Blocked where teleporting is restricted. |
| 3 | Vanish | Shadow | livingworld | 2 combo | 30 s | Become invisible for 4 seconds; attacking breaks it. |
| 7 | Shadow Slash | Shadow | irons `shadow_slash` | 3 combo | 12 s | A sweeping blade of shadow. |
| 10 | Death Mark | Shadow | livingworld | 5 combo | 90 s | Mark a target for 8 seconds; 30% of the damage you dealt to it repeats when the mark ends. |
| 3 | Snare Kit | Saboteur | livingworld | 1 combo | 15 s | Place a snare that roots the first enemy for 3 seconds. Also lets you disarm dungeon traps. |
| 7 | Acid Flask | Saboteur | irons `acid_orb` | 2 combo | 15 s | Acid that shreds armor. |
| 10 | Sabotage Charge | Saboteur | livingworld | 5 combo | 75 s | Sticky charge: after 3 seconds it deals heavy damage and stuns. Double damage to constructs. Never breaks blocks. |

## Sorcerer

Innate caster with a small pool and the highest burst, who can overcast at a cost.

Resource: **mana** (pool 90, 2.7/s in combat). Attributes: charisma. Armor: light. Bonus health: 0. Reads scrolls of: fire, lightning, ice.

Specializations (level 3): **Storm** (striker): Lightning that chains and channels. **Flame** (striker): Fire that explodes and lingers.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Wild Surge | base | livingworld | passive | - | Casting below 30% mana has a 25% chance to empower your next spell by one rank. |
| 1 | Firebolt | base | irons `firebolt` | 4 mana | 1 s | Quick bolt of fire. |
| 1 | Overcast | base | livingworld | free | 15 s | Your next spell is cast one rank higher; costs 15% of your current health. |
| 2 | Frost Step | base | irons `frost_step` | 12 mana | 12 s | Blink and leave a frost decoy. Blocked where teleporting is restricted. |
| 5 | Elemental Shaping (conc.) | base | livingworld | 35 mana | 20 s | Channel a cone of the element you last used. Concentration. |
| 3 | Electrocute (conc.) | Storm | irons `electrocute` | 4 mana | 12 s | Channel a stream of lightning at a target. |
| 7 | Ball Lightning | Storm | irons `ball_lightning` | 15 mana | 4 s | A slow orb that shocks everything it passes. |
| 10 | Thunderstorm (conc.) | Storm | irons `thunderstorm` | 70 mana | 120 s | Call a storm that strikes enemies around you. Concentration. |
| 3 | Scorch | Flame | irons `scorch` | 25 mana | 12 s | Blast an area with fire; burning ground makes enemies flee. |
| 7 | Flaming Barrage | Flame | irons `flaming_barrage` | 40 mana | 15 s | A rapid volley of fire bolts. |
| 10 | Raise Hell | Flame | irons `raise_hell` | 80 mana | 90 s | Erupt the ground in fire, knocking enemies up. No terrain damage. |

## Warlock

Pact caster with a small, fast-refilling pool built for sustained curses and beams.

Resource: **mana** (pool 70, 4.2/s in combat). Attributes: charisma. Armor: light. Bonus health: 0. Reads scrolls of: eldritch, blood, ender.

Specializations (level 3): **Abyss** (striker): Drains life and calls tentacles from below. **Astral** (controller): Binds and crushes with otherworldly force.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Pact Magic | base | livingworld | passive | - | Small mana pool (70) that regenerates twice as fast. |
| 1 | Eldritch Bolt | base | irons `wither_skull` | 4 mana | 1 s | A dark projectile that briefly withers. |
| 1 | Hex | base | livingworld | 15 mana | 10 s | Curse a target: it takes 15% more damage from you, and you heal when it dies. |
| 2 | Soul Tether | base | livingworld | 15 mana | 20 s | Tether an enemy so it cannot move more than 8 blocks from where it was. |
| 5 | Eldritch Blast | base | irons `eldritch_blast` | 30 mana | 12 s | A beam of eldritch power. |
| 3 | Siphon (conc.) | Abyss | irons `ray_of_siphoning` | 4 mana | 10 s | Channel a ray that drains life. Concentration. |
| 7 | Tentacles of the Deep | Abyss | irons `sculk_tentacles` | 40 mana | 30 s | Tentacles erupt and grab enemies. |
| 10 | Abyssal Shroud | Abyss | irons `abyssal_shroud` | 60 mana | 180 s | Shroud yourself: incoming attacks are evaded for a short time. |
| 3 | Arcane Shackle | Astral | irons `arcane_shackle` | 25 mana | 30 s | Shackle a target in place. |
| 7 | Astral Blades | Astral | irons `summon_swords` | 40 mana | 60 s | Summon spectral blades that fight for you. |
| 10 | Gravity Fissure | Astral | irons `gravity_fissure` | 60 mana | 45 s | Tear the ground with gravity, launching enemies. |

## Wizard (first playable slice)

Scholar of the arcane with the largest mana pool, strong cantrips and the best area control.

Resource: **mana** (pool 130, 3.9/s in combat). Attributes: intelligence. Armor: light. Bonus health: 0. Reads scrolls of: ender, ice, fire, lightning.

Specializations (level 3): **Evoker** (striker): Shapes raw arcane power into telegraphed, devastating attacks. **Controller** (controller): Locks down the battlefield with wards, prisons and gravity.

| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |
|---|---|---|---|---|---|---|
| 1 | Arcane Reservoir | base | livingworld | passive | - | Larger mana pool (130). Out of combat, mana returns 50% faster. |
| 1 | Arcane Dart | base | irons `magic_missile` | 5 mana | 1 s | Fast homing bolt of arcane force. The Wizard's reliable cantrip. |
| 1 | Frost Lattice | base | irons `frostwave` | 20 mana | 10 s | Ring of frost that slows and builds freeze. Reduced effect on bosses. |
| 2 | Blink | base | irons `teleport` | 15 mana | 12 s | Short-range teleport. Blocked inside expeditions and protected sites. |
| 5 | Chain Lightning | base | irons `chain_lightning` | 30 mana | 20 s | Lightning that arcs between up to five enemies. |
| 3 | Fireball | Evoker | irons `fireball` | 35 mana | 18 s | Slow, telegraphed explosive orb. No terrain damage. |
| 7 | Lightning Lance | Evoker | irons `lightning_lance` | 25 mana | 8 s | Charged spear of lightning with high single-target damage. |
| 10 | Starfall (conc.) | Evoker | irons `starfall` | 60 mana | 60 s | Channel: rain stars on an area. Concentration; interrupted by heavy hits. |
| 3 | Counter Ward | Controller | irons `counterspell` | 15 mana | 12 s | Dispel nearby magic and interrupt enemy casters. |
| 7 | Ice Tomb | Controller | irons `ice_tomb` | 30 mana | 30 s | Encase a target in ice. Bosses are slowed instead of frozen. |
| 10 | Gravity Well (conc.) | Controller | irons `black_hole` | 80 mana | 120 s | Channel: a singularity pulls enemies together. Concentration. |
