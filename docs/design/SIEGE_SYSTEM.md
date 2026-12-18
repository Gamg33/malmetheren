# Siege system (core)

Status: **siege core built as pure logic + data + persistence + admin commands**. No siege can start in-game yet:
that needs the settlement charter (town core, members, claim, marked objectives) and the in-world adapter
(spawning, pathing, objective hits). See "What is not built yet".

Source of truth for the design is master plan section 7. This page records how the code implements it.

## Lifecycle

```
DORMANT ──mayor confirms covenant──▶ ARMED ──≥48 h──▶ WARNING ──quorum online + ready vote + preflight──▶ PREPARATION
   ▲                                                    ▲  │(waits forever, no escalation)                   │ 2 min
   │ suspend (never mid-event)                          │  └─ members leave / restart ◀────────────────────────┤
   │                                                    │                                                      ▼
   └──────────────── COOLDOWN (72 h, or 12 h after abort) ◀── RESOLUTION ◀── ACTIVE_WAVE ⇄ INTERMISSION (90 s)
```

| Rule from the plan | Where it is enforced | Test |
|---|---|---|
| Covenant is explicit, mayor only, ≥48 h preparation | `SiegeMachine.arm` | `onlyTheMayorCanArm...`, `notDueBeforePreparationWindowEnds` |
| No offline siege; absent group stays pending, no escalation | `tickWarning` needs `min_online_defenders` online + `ready_fraction` votes; votes drop when the voter leaves | `absentTownStaysInWarningForever...`, `votesFromPlayersWhoLeftDoNotCount` |
| Preflight: core anchor, spawn anchors outside claim, safe route, members | `LaunchCheck` | `launchBlockedWithoutAnchorsAndVotesReset` |
| Difficulty snapshot at launch | `DifficultyCalculator` → frozen `DifficultySnapshot` | `difficultyIsFrozenAtLaunch`, `budgetFollowsPlanFormula` |
| No hot-reload of rules mid-event | event stores a frozen copy of rules, template and enemies | `eventKeepsFrozenRulesWhenDefinitionsReload`, codec round trip |
| Max 25 active units, reinforcements as earlier ones die | spawn batches limited by `max_active_units − alive − in flight` | `spawnsRespectActiveCap` |
| Bounded simultaneous raids | `SiegeDirector` passes `launchSlotFree` (`max_concurrent_sieges`) | `directorCapsConcurrentSieges` |
| Every wave terminates | cleared, or `timeout_ticks` (holding out counts as cleared) | `timeoutOnNormalWaveCountsAsHeldAndDespawns` |
| Leaving/unloading cannot clear a wave | units removed without dying are requeued; bounded | `unitsThatLeaveWithoutDyingAreRespawned` |
| Spawn/navigation failure aborts safely | `onSpawnFailed` retries, aborts after `max_spawn_failures` | `repeatedSpawnFailureAbortsSafely` |
| Defenders leave mid-siege → safe abort | `abandon_grace_ticks` (60 s) then ABORTED, no penalty | `defendersLeavingAbortsWithoutPenalty` |
| Breachers damage virtual HP only, per-unit limits | `onObjectiveHit`: core / marked nodes only, allowed target kinds, damage clamp, per-unit cooldown | `objectiveHitsAreValidated` |
| Flyers only target towers/wards | data validation | `flyersCannotTargetCoreOrGates` |
| Failure never wipes the town | DEFEAT = ward disabled 24 h + repair report + consolation supplies | `coreDestroyedMeansDefeatWithWardPenaltyOnly` |
| Rewards once per siege + stage + player | `RewardLedger` keys `eventId/stage/recipient`; claim succeeds once, recipient only | `fullVictoryPathIssuesEachRewardOnce` |
| Restart resumes or safely aborts | `onServerStart`: preparation → WARNING; fighting → ABORTED + despawn; interrupted resolution completed | `restartDuring...`, `loadedMidSiegeIsAbortedSafelyOnStart` |
| Versioned records, explicit migrations | `SiegeCodec` + `SiegeMigrations`; newer schema refused, unreadable data kept untouched | `SiegeCodecTest` |

### Reward crash safety
Rewards are written to the ledger as PENDING inside the same server tick that resolves the wave. Handing over
items is a separate claim step (`RewardLedger.claim`) that the server performs in the same tick as inserting the
items, so the claim flag and the player inventory are saved by the same world save. The remaining window (a crash
between the level data save and the player data save of one autosave) is noted as a known risk to measure in the
crash-window test of P2-04.

## Data

`game/src/main/resources/data/livingworld/livingworld_siege/`

- `rules.json`: cadence, launch quorum, timers, caps, difficulty budget, failure penalty.
- `enemies.json`: 8 archetypes (scout, infantry, shieldbearer, archer, breacher, disruptor, flyer, commander) with
  cost 1/2/4/8, allowed objective kinds, objective damage and cooldown. Bodies are vanilla placeholder entities
  until custom mobs exist.
- `templates/covenant_mvp.json`: the MVP 3-wave siege (worst case about 18.5 minutes).
- `templates/covenant_full.json`: the plan's 5-wave siege for later tiers.

All files carry `schema_version: 1`, are validated as a set (foreign keys, cost set, flyer targets, commander only in
`required`, budget can afford the pool) and swapped atomically on `/reload`; bad data keeps the previous set.

## Admin commands

| Command | Perm | What |
|---|---|---|
| `/livingworld siege rules` | 2 | Loaded templates, caps, cadence; shows data errors |
| `/livingworld siege plan <template> <tier> <victories> <defenders> [seed]` | 2 | Dry-run the wave composition |
| `/livingworld siege status` | 2 | All records |
| `/livingworld siege inspect <settlement>` | 2 | One record, live event, history |
| `/livingworld siege abort <settlement>` | 3 | Safe abort, no penalty (audited in log) |
| `/livingworld siege due <settlement>` | 3 | Make an armed/cooling siege due now (still needs quorum + vote) |

## What is not built yet (next tickets)

1. **Settlement charter** (P2-01): town core block, members and roles, claim, marked gates/wards/towers. Produces
   the `SettlementSnapshot` the siege core consumes, and the mayor's covenant/ready-vote actions.
2. **In-world siege adapter** (rest of P2-02): server tick hook, spawning at anchors, siege-tagged entities,
   waypoint pathing to objective nodes, objective hit detection, HUD, announcements.
3. **Defences** (P2-03): tower-defence style towers on build pads, upgrades, engineer builder role, lanes,
   crewed towers and an ammo depot. Design in [DEFENCE_SYSTEM.md](DEFENCE_SYSTEM.md). Heavy cannon / third-party
   turrets still depend on the P0-05 build/buy evaluation.
4. **Reward delivery and repair loop** (P2-04): loot tables for the reward ids, claim UI, repair projects from
   `RepairReport`, crash-window tests.
