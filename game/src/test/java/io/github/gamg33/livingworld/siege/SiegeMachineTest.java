package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.UUID;

import static io.github.gamg33.livingworld.siege.SiegeFixtures.*;
import static org.junit.jupiter.api.Assertions.*;

class SiegeMachineTest {
    private SiegeDefinitions defs;
    private SiegeRecord r;
    private RewardLedger ledger;
    private final Set<UUID> two = Set.of(MAYOR, ALLY);
    private long now;

    @BeforeEach
    void setUp() {
        defs = defs();
        r = new SiegeRecord(TOWN);
        ledger = new RewardLedger();
        now = T0;
    }

    private List<SiegeEffect> tick(SettlementSnapshot s, int ticks) {
        return SiegeMachine.tick(r, defs, ledger, s, now, ticks, true);
    }

    private void armAndMakeDue() {
        var out = new ArrayList<SiegeEffect>();
        assertTrue(SiegeMachine.arm(r, defs, "", true, 0, now, out).ok());
        now += 48 * H;
        tick(town(two), 20);
        assertEquals(SiegeState.WARNING, r.state());
    }

    private void launch() {
        armAndMakeDue();
        assertTrue(SiegeMachine.voteReady(r, MAYOR, town(two), true).ok());
        tick(town(two), 20);
        assertEquals(SiegeState.PREPARATION, r.state());
        tick(town(two), defs.rules().preparationTicks());
        assertEquals(SiegeState.ACTIVE_WAVE, r.state());
    }

    /** Spawns and kills everything in the current wave. */
    private List<SiegeEffect> clearWave() {
        List<SiegeEffect> all = new ArrayList<>();
        for (int guard = 0; guard < 100 && r.state() == SiegeState.ACTIVE_WAVE; guard++) {
            var out = tick(town(two), 20);
            all.addAll(out);
            for (UUID id : confirmSpawns(r, out)) {
                assertTrue(SiegeMachine.onEnemyRemoved(r, ledger, id, true, now, all));
            }
        }
        return all;
    }

    // ---------------------------------------------------------------- covenant & scheduling

    @Test
    void onlyTheMayorCanArmAndPreparationIsAtLeastTheMinimum() {
        var out = new ArrayList<SiegeEffect>();
        assertEquals("not_mayor", SiegeMachine.arm(r, defs, "", false, 48, now, out).key());
        assertEquals(SiegeState.DORMANT, r.state());
        assertTrue(SiegeMachine.arm(r, defs, "", true, 1, now, out).ok());
        assertEquals(SiegeState.ARMED, r.state());
        assertEquals(now + 48 * H, r.nextDueAtMs(), "requested 1h is raised to the 48h minimum");
        assertEquals("covenant_mvp", r.templateId());
        assertEquals("already_armed", SiegeMachine.arm(r, defs, "", true, 48, now, out).key());
    }

    @Test
    void dormantNeverStarts() {
        now += 1000 * H;
        assertTrue(tick(town(two), 20).isEmpty());
        assertEquals(SiegeState.DORMANT, r.state());
    }

    @Test
    void notDueBeforePreparationWindowEnds() {
        SiegeMachine.arm(r, defs, "", true, 0, now, new ArrayList<>());
        now += 47 * H;
        tick(town(two), 20);
        assertEquals(SiegeState.ARMED, r.state());
    }

    @Test
    void absentTownStaysInWarningForeverWithoutEscalation() {
        armAndMakeDue();
        for (int day = 0; day < 30; day++) {
            now += 24 * H;
            assertTrue(SiegeMachine.voteReady(r, MAYOR, town(Set.of(MAYOR)), true).ok());
            var out = tick(town(Set.of(MAYOR)), 20); // only one online, minimum is two
            assertTrue(of(out, SiegeEffect.SpawnUnits.class).isEmpty());
        }
        assertEquals(SiegeState.WARNING, r.state());
        assertNull(r.event());
    }

    @Test
    void votesFromPlayersWhoLeftDoNotCount() {
        armAndMakeDue();
        SiegeMachine.voteReady(r, THIRD, town(Set.of(THIRD)), true);
        tick(town(two), 20); // THIRD logged off before quorum was reached
        assertEquals(SiegeState.WARNING, r.state());
        assertTrue(r.readyVotes().isEmpty());
    }

    @Test
    void strangersCannotVote() {
        armAndMakeDue();
        assertEquals("not_member", SiegeMachine.voteReady(r, STRANGER, town(two), true).key());
    }

    @Test
    void launchBlockedWithoutAnchorsAndVotesReset() {
        armAndMakeDue();
        SiegeMachine.voteReady(r, MAYOR, town(two), true);
        var out = tick(town(TOWN, two, true, 0, false), 20);
        assertEquals(SiegeState.WARNING, r.state());
        var a = of(out, SiegeEffect.Announce.class).get(0);
        assertEquals("launch_blocked", a.key());
        assertTrue(a.args().containsAll(List.of("no_spawn_anchor_outside_claim", "no_safe_route")));
        assertTrue(r.readyVotes().isEmpty());
    }

    @Test
    void suspendRefusedDuringEventAllowedOtherwise() {
        launch();
        assertEquals("in_event", SiegeMachine.suspend(r, true, new ArrayList<>()).key());
        SiegeMachine.adminAbort(r, ledger, now, "admin", new ArrayList<>());
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertEquals("not_mayor", SiegeMachine.suspend(r, false, new ArrayList<>()).key());
        assertTrue(SiegeMachine.suspend(r, true, new ArrayList<>()).ok());
        assertEquals(SiegeState.DORMANT, r.state());
    }

    @Test
    void preparationCancelsIfDefendersLeave() {
        armAndMakeDue();
        SiegeMachine.voteReady(r, MAYOR, town(two), true);
        tick(town(two), 20);
        assertEquals(SiegeState.PREPARATION, r.state());
        tick(town(Set.of(MAYOR)), 20);
        assertEquals(SiegeState.WARNING, r.state());
        assertNull(r.event());
    }

    // ---------------------------------------------------------------- waves

    @Test
    void difficultyIsFrozenAtLaunch() {
        launch();
        var d = r.event().difficulty();
        assertEquals(2, d.defenders());
        tick(town(Set.of(MAYOR, ALLY, THIRD)), 20); // a third player logging in mid-siege changes nothing
        assertSame(d, r.event().difficulty());
    }

    @Test
    void spawnsRespectActiveCap() {
        launch();
        // fill wave 1 to more than the cap by pretending the plan is large: use the cap directly
        var out = tick(town(two), 20);
        int requested = of(out, SiegeEffect.SpawnUnits.class).stream().mapToInt(s -> s.units().size()).sum();
        assertTrue(requested <= defs.rules().maxActiveUnits());
        // nothing more is requested while those are in flight / alive and the cap is reached
        confirmSpawns(r, out);
        var again = tick(town(two), 20);
        int more = of(again, SiegeEffect.SpawnUnits.class).stream().mapToInt(s -> s.units().size()).sum();
        assertTrue(r.event().aliveCount() + more <= defs.rules().maxActiveUnits());
    }

    @Test
    void fullVictoryPathIssuesEachRewardOnce() {
        launch();
        UUID eventId = r.event().eventId();
        for (int w = 0; w < 3; w++) {
            clearWave();
            if (w < 2) {
                assertEquals(SiegeState.INTERMISSION, r.state());
                tick(town(two), defs.rules().intermissionTicks());
                assertEquals(SiegeState.ACTIVE_WAVE, r.state());
            }
        }
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertEquals(1, r.victories());
        assertEquals(now + 72 * H, r.nextDueAtMs());
        assertEquals(SiegeOutcome.VICTORY, r.history().get(0).outcome());
        assertEquals(3, r.history().get(0).wavesCleared());
        // 3 wave rewards + victory for 2 players, plus 1 town reward
        assertEquals(2 * 4 + 1, ledger.size());
        assertEquals(4, ledger.pendingFor(MAYOR).size());
        assertEquals(1, ledger.pendingFor(TOWN).size());
        // idempotency: re-issuing the same key does nothing, claiming twice only works once
        assertFalse(ledger.issue(eventId, "victory", MAYOR, false, "x", now));
        String key = RewardLedger.key(eventId, "victory", MAYOR);
        assertFalse(ledger.claim(key, ALLY, now), "only the recipient can claim");
        assertTrue(ledger.claim(key, MAYOR, now));
        assertFalse(ledger.claim(key, MAYOR, now));
        // then the cycle continues: due again after the interval
        now += 72 * H;
        tick(town(two), 20);
        assertEquals(SiegeState.WARNING, r.state());
    }

    @Test
    void timeoutOnNormalWaveCountsAsHeldAndDespawns() {
        launch();
        confirmSpawns(r, tick(town(two), 20));
        var out = tick(town(two), defs.template("covenant_mvp").orElseThrow().waves().get(0).timeoutTicks());
        assertEquals(SiegeState.INTERMISSION, r.state());
        assertEquals(1, of(out, SiegeEffect.DespawnAll.class).size());
        assertEquals(0, r.event().aliveCount());
        assertEquals(1, r.event().wavesCleared());
    }

    @Test
    void unitsThatLeaveWithoutDyingAreRespawned() {
        launch();
        var ids = confirmSpawns(r, tick(town(two), 20));
        int before = r.event().remainingToSpawn();
        assertTrue(SiegeMachine.onEnemyRemoved(r, ledger, ids.get(0), false, now, new ArrayList<>()));
        assertEquals(before + 1, r.event().remainingToSpawn(), "unloaded unit goes back in the queue");
        var out = tick(town(two), 20);
        assertFalse(of(out, SiegeEffect.SpawnUnits.class).isEmpty());
    }

    @Test
    void repeatedSpawnFailureAbortsSafely() {
        launch();
        for (int i = 0; i < 100 && r.state() == SiegeState.ACTIVE_WAVE; i++) {
            var out = tick(town(two), 20);
            var all = new ArrayList<SiegeEffect>();
            for (var s : of(out, SiegeEffect.SpawnUnits.class)) {
                for (var req : s.units()) {
                    SiegeMachine.onSpawnFailed(r, ledger, req.slot(), now, all);
                }
            }
        }
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertEquals(SiegeOutcome.ABORTED, r.history().get(0).outcome());
        assertEquals("spawn_failed", r.history().get(0).reason());
        assertEquals(0, r.defeats(), "no penalty");
        assertEquals(0, r.wardDisabledUntilMs());
        assertEquals(now + 12 * H, r.nextDueAtMs());
    }

    @Test
    void defendersLeavingAbortsWithoutPenalty() {
        launch();
        tick(town(Set.of()), defs.rules().abandonGraceTicks() - 20);
        assertEquals(SiegeState.ACTIVE_WAVE, r.state(), "short disconnects are tolerated");
        tick(town(two), 20);
        tick(town(Set.of()), defs.rules().abandonGraceTicks());
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertEquals("defenders_absent", r.history().get(0).reason());
        assertEquals(0, r.defeats());
    }

    // ---------------------------------------------------------------- objectives

    /** Spawns wave 1 and returns a unit that may hit gates and the core (scout or infantry). */
    private UUID meleeUnit() {
        var ids = confirmSpawns(r, tick(town(two), 20));
        return ids.stream().filter(id -> {
            String e = r.event().alive().get(id).enemyId();
            return e.equals("raider_scout") || e.equals("raider_infantry");
        }).findFirst().orElseThrow();
    }

    private int dmg(UUID unit) {
        return defs.enemy(r.event().alive().get(unit).enemyId()).objectiveDamage();
    }

    @Test
    void objectiveHitsAreValidated() {
        launch();
        UUID scout = meleeUnit();
        assertEquals(SiegeMachine.HitResult.NOT_OURS, SiegeMachine.onObjectiveHit(r, STRANGER, "core", 5));
        assertEquals(SiegeMachine.HitResult.UNKNOWN_TARGET, SiegeMachine.onObjectiveHit(r, scout, "player_chest", 5));
        assertEquals(SiegeMachine.HitResult.TARGET_NOT_ALLOWED, SiegeMachine.onObjectiveHit(r, scout, "watchtower", 5));
        int core = r.event().coreHp();
        assertEquals(SiegeMachine.HitResult.ACCEPTED, SiegeMachine.onObjectiveHit(r, scout, "core", 999));
        assertEquals(core - dmg(scout), r.event().coreHp(), "damage clamped to objective_damage");
        assertEquals(SiegeMachine.HitResult.ON_COOLDOWN, SiegeMachine.onObjectiveHit(r, scout, "core", 1));
        tick(town(two), 40);
        assertEquals(SiegeMachine.HitResult.ACCEPTED, SiegeMachine.onObjectiveHit(r, scout, "north_gate", 1));
        assertEquals(100 - 1, r.event().nodes().get("north_gate").hp());
    }

    @Test
    void coreDestroyedMeansDefeatWithWardPenaltyOnly() {
        launch();
        UUID unit = meleeUnit();
        r.event().coreHp = 1;
        SiegeMachine.onObjectiveHit(r, unit, "north_gate", 1);
        tick(town(two), 40);
        assertEquals(SiegeMachine.HitResult.ACCEPTED, SiegeMachine.onObjectiveHit(r, unit, "core", 1));
        var out = tick(town(two), 20);
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertEquals(1, r.defeats());
        assertEquals(0, r.victories());
        assertEquals(now + 24 * H, r.wardDisabledUntilMs());
        assertEquals(1, of(out, SiegeEffect.WardDisabled.class).size());
        assertEquals(1, of(out, SiegeEffect.DespawnAll.class).size());
        var repair = of(out, SiegeEffect.RepairReport.class).get(0);
        assertEquals(1, repair.missingHp().get("north_gate"));  // requested 1, within the unit's limit
        assertEquals(1, ledger.pendingFor(MAYOR).size(), "defeat consolation supplies");
    }

    // ---------------------------------------------------------------- restart

    @Test
    void restartDuringWaveAbortsSafelyAndCleansUp() {
        launch();
        confirmSpawns(r, tick(town(two), 20));
        UUID ev = r.event().eventId();
        var out = new ArrayList<SiegeEffect>();
        SiegeMachine.onServerStart(r, ledger, now, out);
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertEquals("server_restart", r.history().get(0).reason());
        assertEquals(ev, of(out, SiegeEffect.DespawnAll.class).get(0).eventId());
        assertEquals(0, r.defeats());
    }

    @Test
    void restartDuringPreparationReturnsToWarning() {
        armAndMakeDue();
        SiegeMachine.voteReady(r, MAYOR, town(two), true);
        tick(town(two), 20);
        SiegeMachine.onServerStart(r, ledger, now, new ArrayList<>());
        assertEquals(SiegeState.WARNING, r.state());
        assertNull(r.event());
    }

    @Test
    void eventKeepsFrozenRulesWhenDefinitionsReload() {
        launch();
        int cap = r.event().rules().maxActiveUnits();
        defs = SiegeFixtures.defs(); // a reload produces a new definitions object
        assertEquals(cap, r.event().rules().maxActiveUnits());
        assertNotNull(r.event().template());
    }

    // ---------------------------------------------------------------- director

    @Test
    void directorCapsConcurrentSieges() {
        SiegeDirector d = new SiegeDirector();
        UUID[] towns = {UUID.randomUUID(), UUID.randomUUID(), UUID.randomUUID()};
        for (UUID t : towns) {
            SiegeRecord rec = d.getOrCreate(t);
            SiegeMachine.arm(rec, defs, "", true, 0, now, new ArrayList<>());
        }
        now += 48 * H;
        d.tickAll(defs, id -> town(id, two, true, 1, true), now, 20);
        for (UUID t : towns) {
            SiegeMachine.voteReady(d.get(t).orElseThrow(), MAYOR, town(t, two, true, 1, true), true);
        }
        d.tickAll(defs, id -> town(id, two, true, 1, true), now, 20);
        assertEquals(defs.rules().maxConcurrentSieges(), d.runningEvents());
        long waiting = d.records().stream().filter(x -> x.state() == SiegeState.WARNING).count();
        assertEquals(1, waiting, "third town stays due until a slot frees up");
    }
}
