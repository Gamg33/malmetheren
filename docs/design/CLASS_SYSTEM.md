# Class system design (P1-02 data layer)

Status: design + pure-logic implementation. Not yet wired into the game (needs the Iron's adapter, P0-03).
Kit reference: [CLASS_KITS.md](CLASS_KITS.md). Budget table: [../balancing/CLASS_BUDGET_REPORT.md](../balancing/CLASS_BUDGET_REPORT.md).
Engine decision and verified hooks: [ADR 0004](../decisions/0004-irons-spells-class-authority.md).

## 1. What we are building

Twelve real-time classes inspired by tabletop archetypes, each with two specializations, so 24 build paths.
Four classes (Fighter, Wizard, Cleric, Rogue) are flagged `playable_slice` for the first vertical slice; the other
eight are fully specified so balance can be reasoned about as a whole, and get built in pairs later (P3-03).

Split of responsibility:

| Iron's Spells owns | Living World owns |
|---|---|
| Casting pipeline, animations, particles, hitboxes | Who may cast what (class, level, specialization, mastery grants) |
| The one mana pool (`irons_spellbooks:max_mana`) and its regeneration | Each class's mana pool size and regen multiplier (attribute modifiers) |
| Cooldown storage and HUD | The cost, cooldown and rank of every ability in a class kit |
| Scrolls, spellbooks, imbued weapons | Scroll policy, spell deny list, teleport restrictions |
| ~113 spells across 9 schools | 132 abilities: 55 reuse an Iron's spell, 77 are our own (mostly martial) |

No spell slots, no second mana pool. Martial classes use a combat resource that builds during fights (see 3).

## 2. Kit structure

Every class has the same shape, so every path has the same power budget:

| Level | Slot | Budget points | Notes |
|---|---|---|---|
| 1 | passive | 3 | Class identity |
| 1 | basic | 2 | Cheap, spammable cantrip or strike |
| 1 | core | 4 | The class's main tool |
| 2 | utility | 2 | Movement, cleanse, taunt, scouting |
| 3 | spec | 4 | Choose specialization; first spec ability |
| 5 | signature | 6 | Defining power spike, exclusive to the class |
| 7 | spec_adv | 5 | Second spec ability |
| 10 | capstone | 8 | Long-cooldown fight-changer, exclusive to the class |

Levels 4, 6, 8, 9 bring rank-ups instead of new buttons: every ability gains a rank 3 levels after it unlocks
(rank = Iron's spell level for Iron's abilities), capped at rank 3 for the MVP and at the Iron's spell's max level.
At level 10 a character has 8 abilities (1 passive + 7 actives), which fits the plan's 6–8 slot spell bar.
Level cap 30 is the long-term target; levels 11–30 (advanced nodes at 15+) are not designed yet.

## 3. Resources

| Resource | Classes | How it works |
|---|---|---|
| mana (Iron's) | Wizard 130, Cleric 110, Druid 110, Bard 100, Sorcerer 90, Paladin 70, Warlock 70 | Iron's pool. Regen in combat 3% of max per second, out of combat 8%. Warlock regenerates 2x. |
| resolve | Fighter (0–100) | Builds from landing and blocking hits; decays out of combat |
| combo | Rogue (0–5) | +1 per quick hit; finishers spend it |
| rage | Barbarian (0–100) | Builds from damage dealt and taken; drains while raging |
| ki | Monk (0–4) | Regenerates 1 point every 6 s; few, decisive spends |
| focus | Ranger (0–100) | Builds from ranged hits and marking prey |

Martial classes get `max_mana = 0`. That stops them from using Iron's mana as a side pool, and lets their Iron's-based
abilities (for example the Duelist capstone uses `echoing_strikes`) pass Iron's mana check while our gate charges
resolve instead (see ADR 0004 for why this has to be done per spell).

Mana numbers map onto Iron's like this (verified in `MagicManager.regenPlayerMana`): Iron's adds
`max_mana × mana_regen × 1% × manaRegenMultiplier` every 10 ticks, i.e. 2% of max per second by default. Setting
`manaRegenMultiplier = 1.5` in Iron's server config gives the plan's 3%/s; an out-of-combat attribute modifier on
`irons_spellbooks:mana_regen` brings it to 8%/s.

## 4. Balance model

Real balance comes from measured DPS, effective HP and uptime in a test arena (plan §13, later ticket). Before we can
measure, the data is held to a design budget so no class can be built lopsided by accident.

Each ability spends its slot's points across six axes: offense, defense, support, control, mobility, utility.
"Fireball" might be `offense 4`; "Shield Interception" is `defense 2, support 1, mobility 1`. Every path ends at
34 points at level 10, and the build enforces how those points may be spread.

### Balance rules the build enforces (`ClassValidator`, run by unit tests and CI)

1. Each ability's points equal its slot's budget exactly, and it unlocks at its slot's level.
2. Each class has exactly one of each base slot and, per specialization, one spec, spec_adv and capstone.
3. Solo floor: every path has at least 15% offense at every milestone (levels 1, 2, 3, 5, 7, 10), so healers and
   tanks can still adventure alone.
4. No immortal tanks: defense is at most 45% of a path from level 3 on.
5. No one-trick paths: no axis above 75% from level 3 on.
6. Role bands at level 10, per specialization role:
   striker offense 50–75%; skirmisher offense 35–65% and mobility ≥ 10%; defender defense 25–45%;
   support support 35–70%; controller control 20–50%.
7. Cantrip sustain: spamming the basic ability from a full pool must last at least 60 s against in-combat regen.
8. Rotation pressure: pressing every mana ability on cooldown must cost at least 2x regen, so mana forces choices.
9. Costs use the class's own resource and fit in its pool; martial classes have no mana.
10. Iron's spell sharing: at most 2 classes per Iron's spell; signature and capstone spells are exclusive; a shared
    spell has the same mana cost everywhere; a spell is never used with both mana and a martial resource.
11. Every Iron's spell exists in the extracted catalog and is not on the deny list; teleport spells carry the
    `teleport` tag so they can be blocked in expeditions and protected sites.

Current result for all 24 paths is in the budget report. The two specializations of a class always differ in role
(except Cleric and Sorcerer, whose two paths are both support and both striker, by design: same job, different feel).

### Known balance risks to test first

- Capstones with "cannot die" windows (Fighter Last Bastion, Barbarian Undying Fury): 6–8 s, 150–180 s cooldown.
  Watch these in boss fights; switch to damage reduction if they trivialize mechanics.
- Summons (Bear Spirit, Astral Blades, Animal Companion): summon damage scales with Iron's `summon_damage`; check
  they don't out-damage the owner.
- Control on bosses: every hard CC says "reduced on bosses". Needs a boss tag and diminishing returns in the adapter.
- Iron's spell power scaling with gear: our costs are fixed by class data, but damage still scales with Iron's
  spell power attributes on gear. Loot tables must respect that (plan §4).

## 5. Who can cast what (`CastGate`)

The gate is pure logic called by the adapter on every cast. It fails closed.

1. Mob casts pass (they never reach the player event anyway). Command casts pass if `allow_command_casts`.
   Unknown sources are denied.
2. Denied spells (angel_wing, portal, recall, pocket_dimension, touch_dig) are refused for everyone, from every
   source. They would skip airship routes or dig through protected builds.
3. Teleport spells are refused where the adapter says teleporting is restricted (expeditions, protected sites).
4. A player with no class can't cast.
5. Class kit: the spell must belong to an ability the player has unlocked (level and specialization). The cast
   uses the kit's cost, cooldown and rank cap, whatever rank the spellbook or scroll holds.
6. Mastery grants: casters (mana classes only) may cast extra spells earned from grimoires, trainers or boss trials,
   at the granted rank, for 125% of Iron's default mana cost and Iron's default cooldown.
7. Scrolls are free one-shot consumables in Iron's. Policy `class_schools` (default): a class may read scrolls of
   its listed schools (Wizard: ender, ice, fire, lightning). Martial classes read none. Owner may switch to `any`
   or `class_kit`.

## 6. Progression

- XP to next level = 100 × level^1.5. Level 10 needs 11,100 XP total. At 800–1,000 XP per hour of discovery,
  contracts and bosses that is roughly 11–14 hours of play (target from the plan: "tuned to real session length").
- XP is stored, level is derived, so changing the curve never corrupts a save.
- Class is picked at onboarding (once). Specialization at level 3 (once).
- Respec: clears class and specialization, keeps XP and mastery grants (the plan forbids resetting persistent
  progress). The first is free; the price of later ones is an owner decision.
- Mastery grants are idempotent and keep the highest rank, so a replayed reward claim can't stack.

## 7. Data files

```
game/src/main/resources/data/livingworld/
  livingworld_classes/<class>.json        one file per class, schema_version 1
  livingworld_class_rules/rules.json      slots, budgets, bands, mana rules, cast policy
  livingworld_irons_catalog/spells.json   Iron's spell defaults extracted from source (commit c636928)
```

Every file has `schema_version`; the parser rejects versions it doesn't know. Ids are stable lowercase keys
(`wizard`, `arcane_dart`); renames need a migration (plan §11). The per-ability `budget` is design-time only.

## 8. Not in this change

- The Iron's adapter (event listeners, attribute modifiers, Iron's spell-config datapack) — P0-03 spike, needs
  Iron's added as a `compileOnly` dependency and a real boot.
- Player attachment storage and network messages for class select / spec choice.
- The 77 `livingworld` abilities' actual effects, resource meters and HUD.
- Visuals for our own abilities. Iron's assets are All Rights Reserved: we may call Iron's code as a dependency,
  but we must not copy its textures, models or sounds into our mod.
