# ADR 0005: Custom siege core as pure logic, adapters later

Date: 2026-12-18. Status: accepted (provisional on P0-05).

## Context
The owner asked for the siege system ahead of the roadmap order (P0-01/P0-02 are not yet passing). The plan says
"never run two siege schedulers" and lists MineColonies + CustomRaids and Siege Waves as candidates, to be compared
in P0-05. None of these candidate mods' APIs have been inspected or pinned.

## Decision
Build the siege rules (covenant, scheduling, difficulty, wave plan, objective HP, reward ledger, persistence) as
our own pure-Java core with no Minecraft or third-party mod types, driven by a `SettlementSnapshot` and returning
`SiegeEffect`s. All world interaction goes through an adapter written later.

## Consequences
- Every fairness rule from the plan is unit-tested without a game client.
- If P0-05 picks MineColonies, its raid scheduler must be disabled and this core drives its raids through an
  adapter, or this core is retired; it must never run alongside another scheduler.
- Enemy bodies are vanilla placeholders until custom mobs or a mob-mod adapter exist.
- Rollback: the feature is inert until a settlement adapter exists; removing `SiegeService.register()` removes it.
  Saved state lives in `data/livingworld_siege.dat` in the world and can be deleted on a staging world only.
