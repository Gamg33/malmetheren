# ADR 0006: The Hall of Beginnings demo is a vanilla datapack prototype, not mod code

- Status: accepted (for the demo only)
- Date: 2026-12-19

## Context
The owner wants to play-test onboarding (starter currency, class and weapon pick, banner carry, resource
alternatives to mining, questline) the same day. The mod cannot do this yet: P0-01/P0-02 are not stable, the Iron's
Spells adapter (P0-03) is not built, and the class (PR #1) and siege (PR #3) work is data and pure logic only.
The cloud build host also cannot reach NeoForge's maven, so every mod iteration goes through CI.

## Decision
- Build the demo as a generated vanilla 1.21.1 datapack (`lwdemo` namespace), so it runs in any 1.21.1 world,
  including the modded pack, with no compile step.
- Keep it separate from the `livingworld` mod: its scoreboard Marks, sigil abilities and trial are throwaway
  stand-ins. Nothing in the mod reads them, and no production world should run it.
- Verify it on a real dedicated server in CI: the pack must load without errors, a self-test checks the build, and
  two mineflayer bots play through the loop including reconnect and restart.

## Consequences
- Feedback from the demo feeds the real tickets (P1-02 classes, P1-03 Hearthvale hub, P2-02 siege, economy).
- Vanilla limits: abilities are effects and area damage rather than spells; the economy is a scoreboard rather than
  an account ledger; mobs path to a villager stand-in rather than to objective nodes.
- If the demo is kept for longer, port its data (shop tables, quests, prices) to mod data files rather than growing
  the datapack.
