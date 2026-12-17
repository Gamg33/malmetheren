# ADR 0004: Iron's Spells is the spell engine; Living World is the class authority

- Status: accepted (design); adapter not yet built or tested in game
- Date: 2026-12-17

## Context
The plan (§3) prefers Iron's Spells 'n Spellbooks for casting, mana and visuals, with our mod owning class
eligibility, unlocks and modifiers, and forbids relying on UI hiding. The owner asked for a balanced class system
built on Iron's rather than a spell engine from scratch.

## Evidence (read from source, not yet from a release jar)
Repository iron431/irons-spells-n-spellbooks, branch `1.21`, commit `c636928820b653ca05b23f0e77940df8b886e98a`
(2026-12-15), `mod_version=1.21.1-3.16.4`, NeoForge 21.1.228 in its build. License: All Rights Reserved; addons
that use the code as a dependency are allowed, using or redistributing its assets is not.

| Need | Hook | Where |
|---|---|---|
| Block a cast | `SpellPreCastEvent` (cancellable, carries spell id, level, school, `CastSource`) | posted in `AbstractSpell.attemptInitiateCast` |
| Every player path goes through it | spellbook/sword (`Utils`, `ServerPlayerEvents`), scrolls (`Scroll`), `/cast` command (`CastCommand`) all call `attemptInitiateCast`; `castSpell` is only called by `MagicManager` after a cast that already started | grep of `attemptInitiateCast` / `.castSpell(` |
| Set rank and mana cost | `SpellOnCastEvent.setSpellLevel` / `setManaCost` | `AbstractSpell.castSpell` |
| Set cooldown | `SpellCooldownAddedEvent.Pre.setEffectiveCooldown` | `MagicManager` |
| Stop inscribing off-class spells | `InscribeSpellEvent` (cancellable) | UX only, not security |
| Mana pool and regen | attributes `irons_spellbooks:max_mana` (base 100), `mana_regen`; server config `manaRegenMultiplier` | `AttributeRegistry`, `MagicManager.regenPlayerMana` |
| Per-spell cost and cooldown | datapack spell config, folder `irons_spellbooks_spell_config`, parameters `mana_cost_multiplier`, `cooldown_in_seconds`, `max_level`, `enabled` | `SpellConfigManager`, `SpellConfigParameter` |

Important ordering detail: Iron's checks mana (`canBeCastedBy`, using its own per-spell cost) *before* posting
`SpellPreCastEvent`. `SpellOnCastEvent` can lower the cost, but raising it would let mana clamp at 0 instead of
refusing the cast.

## Decision
1. Iron's mana is the only mana. Class pool size and regen are attribute modifiers we apply.
2. A class ability's mana cost is set globally per spell through Iron's spell-config datapack
   (`mana_cost_multiplier = our cost / Iron's base cost`), so Iron's own mana check is already correct. Hence the
   validator rule: a spell shared by two classes must cost the same. Per-class differences may only be discounts via
   `SpellOnCastEvent`.
3. Iron's spells used by martial classes get `mana_cost_multiplier = 0` and are never used by a mana class; martial
   classes have `max_mana = 0`; our adapter charges the martial resource in `SpellPreCastEvent` (cancel if short).
4. `CastGate` (pure logic) decides every player cast; the adapter cancels `SpellPreCastEvent` on deny, applies rank
   and cost in `SpellOnCastEvent`, cooldown in `SpellCooldownAddedEvent.Pre`.
5. Our own abilities never ship Iron's assets.

## Consequences
- Balance numbers live in our data, and the Iron's spell-config datapack is generated from it, not hand-edited.
- If a future Iron's version adds a cast path that skips `attemptInitiateCast`, the gate is bypassed. The P0-03 spike
  must re-run the grep above against the pinned jar and test every source (spellbook, scroll, imbued sword, command,
  death, reconnect) on a dedicated server.
- The exact JSON shape of Iron's spell-config files was not verified here (Iron's suggests `/ironsSpellbooks config`
  in game). P0-03 must confirm it before generating the datapack.

## Rollback
The class system is not wired into the game yet; removing `character/classes` and the three data folders reverts it.
Once the adapter exists, disabling it (config flag, to be added) returns Iron's to vanilla behaviour.
