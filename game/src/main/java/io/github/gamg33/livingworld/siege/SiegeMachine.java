package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.EnemyDef;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import io.github.gamg33.livingworld.siege.data.SiegeRules;
import io.github.gamg33.livingworld.siege.data.SiegeTemplate;
import io.github.gamg33.livingworld.siege.data.TargetKind;
import io.github.gamg33.livingworld.siege.data.WaveDef;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * All siege rules, as pure functions over a {@link SiegeRecord}. No Minecraft classes: the server adapter feeds in
 * a {@link SettlementSnapshot}, the wall clock and elapsed ticks, and carries out the returned {@link SiegeEffect}s.
 *
 * <p>Fairness guarantees enforced here (and covered by tests):
 * <ul>
 *   <li>Nothing starts without an explicit covenant from the mayor, and the first siege waits at least
 *       {@code min_preparation_hours}.</li>
 *   <li>A due siege waits in WARNING indefinitely until enough members are online and voted ready: no offline
 *       sieges, no escalation while away.</li>
 *   <li>Difficulty is frozen at launch; definitions are frozen into the event so reloads cannot change it.</li>
 *   <li>Every wave ends (cleared or timeout). Defenders leaving, repeated spawn failure or a restart abort safely
 *       with no penalty.</li>
 *   <li>Enemies only damage virtual HP of the core and marked nodes, within per-unit damage and cooldown limits.</li>
 *   <li>Defeat disables the ward for a while; it never deletes anything. Rewards go through the idempotent ledger.</li>
 * </ul>
 */
public final class SiegeMachine {
    public static final long HOUR_MS = 3_600_000L;
    public static final String CORE = "core";

    private SiegeMachine() {
    }

    public record Result(boolean ok, String key) {
        static Result ok(String key) {
            return new Result(true, key);
        }

        static Result no(String key) {
            return new Result(false, key);
        }
    }

    public enum HitResult {
        ACCEPTED, NOT_ACTIVE, NOT_OURS, UNKNOWN_TARGET, TARGET_NOT_ALLOWED, ON_COOLDOWN, TARGET_DESTROYED
    }

    // ------------------------------------------------------------------ player / admin actions

    /** Mayor confirms the covenant at the ward pedestal. Never starts a siege by itself. */
    public static Result arm(SiegeRecord r, SiegeDefinitions defs, String templateId, boolean actorIsMayor,
                             int requestedPrepHours, long nowMs, List<SiegeEffect> out) {
        if (!actorIsMayor) {
            return Result.no("not_mayor");
        }
        if (r.state != SiegeState.DORMANT) {
            return Result.no("already_armed");
        }
        String tid = templateId == null || templateId.isEmpty() ? defs.rules().defaultTemplate() : templateId;
        if (defs.template(tid).isEmpty()) {
            return Result.no("unknown_template");
        }
        int prep = Math.max(defs.rules().minPreparationHours(), requestedPrepHours);
        r.templateId = tid;
        r.state = SiegeState.ARMED;
        r.armedAtMs = nowMs;
        r.nextDueAtMs = nowMs + prep * HOUR_MS;
        r.readyVotes.clear();
        out.add(new SiegeEffect.Announce(r.settlementId, "armed", List.of(Integer.toString(prep))));
        return Result.ok("armed");
    }

    /** Suspends the covenant. Refused while an event is in progress so it cannot be used to dodge a wave. */
    public static Result suspend(SiegeRecord r, boolean actorIsMayor, List<SiegeEffect> out) {
        if (!actorIsMayor) {
            return Result.no("not_mayor");
        }
        if (r.state == SiegeState.DORMANT) {
            return Result.no("not_armed");
        }
        if (r.state.inEvent()) {
            return Result.no("in_event");
        }
        r.state = SiegeState.DORMANT;
        r.nextDueAtMs = 0;
        r.readyVotes.clear();
        out.add(new SiegeEffect.Announce(r.settlementId, "suspended", List.of()));
        return Result.ok("suspended");
    }

    public static Result voteReady(SiegeRecord r, UUID player, SettlementSnapshot s, boolean ready) {
        if (r.state != SiegeState.WARNING) {
            return Result.no("not_due");
        }
        if (!s.members().contains(player)) {
            return Result.no("not_member");
        }
        if (ready) {
            r.readyVotes.add(player);
        } else {
            r.readyVotes.remove(player);
        }
        return Result.ok(ready ? "ready" : "unready");
    }

    /** Admin: make an armed/cooling siege due now. Still needs online members and ready votes to launch. */
    public static Result adminMakeDue(SiegeRecord r, long nowMs, List<SiegeEffect> out) {
        if (r.state != SiegeState.ARMED && r.state != SiegeState.COOLDOWN) {
            return Result.no("not_waiting");
        }
        r.nextDueAtMs = nowMs;
        enterWarning(r, out);
        return Result.ok("due_now");
    }

    /** Admin abort: no penalty, no victory credit, already-earned wave rewards stay in the ledger. */
    public static Result adminAbort(SiegeRecord r, RewardLedger ledger, long nowMs, String reason,
                                    List<SiegeEffect> out) {
        if (r.state == SiegeState.PREPARATION) {
            cancelLaunch(r, "launch_cancelled", out);
            return Result.ok("aborted");
        }
        if (!r.state.fighting()) {
            return Result.no("not_running");
        }
        resolve(r, ledger, SiegeOutcome.ABORTED, reason, nowMs, out);
        return Result.ok("aborted");
    }

    // ------------------------------------------------------------------ lifecycle

    /**
     * Called once when the server loads saved data. Timers inside an event are tick-based and are not trusted
     * across a restart: preparation returns to WARNING, a running fight is aborted safely, an interrupted
     * resolution is completed (idempotently).
     */
    public static void onServerStart(SiegeRecord r, RewardLedger ledger, long nowMs, List<SiegeEffect> out) {
        switch (r.state) {
            case PREPARATION -> cancelLaunch(r, "launch_cancelled_restart", out);
            case ACTIVE_WAVE, INTERMISSION -> resolve(r, ledger, SiegeOutcome.ABORTED, "server_restart", nowMs, out);
            case RESOLUTION -> finishResolution(r, ledger, nowMs, out);
            default -> {
            }
        }
    }

    /**
     * Advances the record. Call from the server thread at a fixed cadence (e.g. once a second) with the ticks that
     * passed since the last call.
     *
     * @param launchSlotFree false when the server is already running {@code max_concurrent_sieges} events
     */
    public static List<SiegeEffect> tick(SiegeRecord r, SiegeDefinitions defs, RewardLedger ledger,
                                         SettlementSnapshot s, long nowMs, int ticks, boolean launchSlotFree) {
        List<SiegeEffect> out = new ArrayList<>();
        Set<UUID> online = eligible(s);
        switch (r.state) {
            case DORMANT -> {
            }
            case ARMED, COOLDOWN -> {
                if (nowMs >= r.nextDueAtMs) {
                    enterWarning(r, out);
                }
            }
            case WARNING -> tickWarning(r, defs, s, online, nowMs, launchSlotFree, out);
            case PREPARATION -> {
                SiegeRecord.ActiveEvent ev = r.event;
                ev.stateTicks += ticks;
                if (online.size() < ev.rules.minOnlineDefenders()) {
                    cancelLaunch(r, "launch_cancelled", out);
                } else if (ev.stateTicks >= ev.rules.preparationTicks()) {
                    startWave(r, 0, out);
                }
            }
            case ACTIVE_WAVE -> tickActive(r, ledger, online, nowMs, ticks, out);
            case INTERMISSION -> {
                SiegeRecord.ActiveEvent ev = r.event;
                ev.stateTicks += ticks;
                ev.eventTicks += ticks;
                if (!checkPresence(r, ledger, online, nowMs, ticks, out) && ev.stateTicks >= ev.rules.intermissionTicks()) {
                    startWave(r, ev.waveIndex + 1, out);
                }
            }
            case RESOLUTION -> finishResolution(r, ledger, nowMs, out);
        }
        return out;
    }

    private static void tickWarning(SiegeRecord r, SiegeDefinitions defs, SettlementSnapshot s, Set<UUID> online,
                                    long nowMs, boolean launchSlotFree, List<SiegeEffect> out) {
        r.readyVotes.retainAll(online); // a vote only counts while the voter is here
        SiegeRules rules = defs.rules();
        if (online.size() < rules.minOnlineDefenders()) {
            return;
        }
        int needed = Math.max(1, (int) Math.ceil(online.size() * rules.readyFraction()));
        if (r.readyVotes.size() < needed) {
            return;
        }
        if (!launchSlotFree) {
            return; // stays due; another town's siege is using the server budget
        }
        SiegeTemplate t = defs.template(r.templateId).orElse(null);
        if (t == null) {
            r.readyVotes.clear();
            out.add(new SiegeEffect.Announce(r.settlementId, "launch_blocked", List.of("template_missing")));
            return;
        }
        List<String> failures = LaunchCheck.failures(s);
        if (!failures.isEmpty()) {
            r.readyVotes.clear(); // require a fresh vote after fixing, so the warning is not spammed
            out.add(new SiegeEffect.Announce(r.settlementId, "launch_blocked", failures));
            return;
        }
        UUID eventId = UUID.randomUUID();
        DifficultySnapshot d = DifficultyCalculator.snapshot(rules, s.tier(), r.victories, online.size());
        List<List<String>> plan = WavePlanner.plan(defs, t, d, eventId.getMostSignificantBits());
        Map<String, EnemyDef> used = new HashMap<>();
        plan.forEach(w -> w.forEach(id -> used.put(id, defs.enemy(id))));
        SiegeRecord.ActiveEvent ev = new SiegeRecord.ActiveEvent(eventId, rules, t, used, d, plan, nowMs);
        for (SettlementSnapshot.Node n : s.objectiveNodes()) {
            ev.nodes.put(n.id(), new SiegeRecord.NodeState(n.id(), n.kind(), n.maxHp(), n.maxHp()));
        }
        ev.participants.addAll(online);
        r.event = ev;
        r.state = SiegeState.PREPARATION;
        r.readyVotes.clear();
        out.add(new SiegeEffect.Announce(r.settlementId, "preparation",
                List.of(Integer.toString(rules.preparationTicks() / 20), Integer.toString(plan.size()),
                        Integer.toString(d.budget()))));
    }

    private static void tickActive(SiegeRecord r, RewardLedger ledger, Set<UUID> online, long nowMs, int ticks,
                                   List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        ev.stateTicks += ticks;
        ev.eventTicks += ticks;
        ev.participants.addAll(online);
        ev.waveParticipants.addAll(online);
        if (checkPresence(r, ledger, online, nowMs, ticks, out)) {
            return;
        }
        if (ev.coreHp <= 0) {
            resolve(r, ledger, SiegeOutcome.DEFEAT, "core_destroyed", nowMs, out);
            return;
        }
        boolean last = ev.waveIndex == ev.plan.size() - 1;
        WaveDef wave = ev.template.waves().get(ev.waveIndex);
        boolean cleared = ev.spawnCursor >= ev.plan.get(ev.waveIndex).size() && ev.requeue.isEmpty()
                && ev.inFlight.isEmpty() && ev.alive.isEmpty();
        boolean timedOut = ev.stateTicks >= wave.timeoutTicks();
        if (cleared || timedOut) {
            // Holding out until the timer runs out with the core intact counts as clearing the wave.
            ev.wavesCleared++;
            issueAll(r, ledger, ev.waveParticipants, wave.id(), ev.template.rewards().waveClear(), nowMs, out);
            if (!ev.alive.isEmpty() || !ev.inFlight.isEmpty()) {
                out.add(new SiegeEffect.DespawnAll(r.settlementId, ev.eventId));
                ev.alive.clear();
                ev.inFlight.clear();
            }
            if (last) {
                resolve(r, ledger, SiegeOutcome.VICTORY, cleared ? "cleared" : "held", nowMs, out);
            } else {
                r.state = SiegeState.INTERMISSION;
                ev.stateTicks = 0;
                out.add(new SiegeEffect.Announce(r.settlementId, "wave_cleared",
                        List.of(Integer.toString(ev.waveIndex + 1), Integer.toString(ev.plan.size()))));
            }
            return;
        }
        int free = ev.rules.maxActiveUnits() - ev.alive.size() - ev.inFlight.size();
        List<SiegeEffect.SpawnRequest> batch = new ArrayList<>();
        List<String> wavePlan = ev.plan.get(ev.waveIndex);
        while (free > 0 && (!ev.requeue.isEmpty() || ev.spawnCursor < wavePlan.size())) {
            String enemyId = !ev.requeue.isEmpty() ? ev.requeue.remove(0) : wavePlan.get(ev.spawnCursor++);
            int slot = ev.nextSlot++;
            ev.inFlight.put(slot, enemyId);
            batch.add(new SiegeEffect.SpawnRequest(slot, enemyId, ev.enemies.get(enemyId).entity()));
            free--;
        }
        if (!batch.isEmpty()) {
            out.add(new SiegeEffect.SpawnUnits(r.settlementId, ev.eventId, batch));
        }
    }

    /** @return true if the event was aborted because nobody is defending. */
    private static boolean checkPresence(SiegeRecord r, RewardLedger ledger, Set<UUID> online, long nowMs, int ticks,
                                         List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        if (!online.isEmpty()) {
            ev.absentTicks = 0;
            return false;
        }
        ev.absentTicks += ticks;
        if (ev.absentTicks >= ev.rules.abandonGraceTicks()) {
            resolve(r, ledger, SiegeOutcome.ABORTED, "defenders_absent", nowMs, out);
            return true;
        }
        return false;
    }

    private static void startWave(SiegeRecord r, int index, List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        ev.waveIndex = index;
        ev.stateTicks = 0;
        ev.spawnCursor = 0;
        ev.requeue.clear();
        ev.waveParticipants.clear();
        r.state = SiegeState.ACTIVE_WAVE;
        out.add(new SiegeEffect.Announce(r.settlementId, "wave_start",
                List.of(Integer.toString(index + 1), Integer.toString(ev.plan.size()),
                        Integer.toString(ev.plan.get(index).size()))));
    }

    // ------------------------------------------------------------------ world callbacks

    /** Adapter confirms a spawn. Unknown or stale slots are ignored (returns false; adapter should discard). */
    public static boolean onSpawned(SiegeRecord r, int slot, UUID entity) {
        SiegeRecord.ActiveEvent ev = r.event;
        if (ev == null || r.state != SiegeState.ACTIVE_WAVE) {
            return false;
        }
        String enemyId = ev.inFlight.remove(slot);
        if (enemyId == null) {
            return false;
        }
        ev.alive.put(entity, new SiegeRecord.Unit(enemyId));
        return true;
    }

    /** Adapter could not spawn (no valid anchor, chunk not loaded...). Retried; too many failures abort safely. */
    public static void onSpawnFailed(SiegeRecord r, RewardLedger ledger, int slot, long nowMs, List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        if (ev == null || r.state != SiegeState.ACTIVE_WAVE) {
            return;
        }
        String enemyId = ev.inFlight.remove(slot);
        if (enemyId == null) {
            return;
        }
        ev.spawnFailures++;
        if (ev.spawnFailures > ev.rules.maxSpawnFailures()) {
            resolve(r, ledger, SiegeOutcome.ABORTED, "spawn_failed", nowMs, out);
        } else {
            ev.requeue.add(enemyId);
        }
    }

    /**
     * A siege-owned entity left the world. Killed units are done; units that vanished without dying (unloaded,
     * despawned, moved out) are spawned again so leaving the area cannot clear a wave. Requeues are bounded by
     * {@code max_spawn_failures} too.
     *
     * @return true if the entity belonged to this siege
     */
    public static boolean onEnemyRemoved(SiegeRecord r, RewardLedger ledger, UUID entity, boolean killed, long nowMs,
                                         List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        if (ev == null) {
            return false;
        }
        SiegeRecord.Unit u = ev.alive.remove(entity);
        if (u == null) {
            return false;
        }
        if (!killed && r.state == SiegeState.ACTIVE_WAVE) {
            ev.requeues++;
            if (ev.requeues > ev.rules.maxSpawnFailures()) {
                resolve(r, ledger, SiegeOutcome.ABORTED, "units_lost", nowMs, out);
            } else {
                ev.requeue.add(u.enemyId);
            }
        }
        return true;
    }

    /**
     * Server-side validation of an enemy hitting an objective. Only the core and marked nodes have HP; the request
     * is clamped to the unit's {@code objective_damage} and limited by its {@code attack_cooldown_ticks}.
     */
    public static HitResult onObjectiveHit(SiegeRecord r, UUID attacker, String target, int requestedDamage) {
        SiegeRecord.ActiveEvent ev = r.event;
        if (ev == null || r.state != SiegeState.ACTIVE_WAVE) {
            return HitResult.NOT_ACTIVE;
        }
        SiegeRecord.Unit u = ev.alive.get(attacker);
        if (u == null) {
            return HitResult.NOT_OURS;
        }
        EnemyDef def = ev.enemies.get(u.enemyId);
        if (def == null) {
            return HitResult.NOT_OURS;
        }
        TargetKind kind;
        SiegeRecord.NodeState node = null;
        if (CORE.equals(target)) {
            kind = TargetKind.CORE;
            if (ev.coreHp <= 0) {
                return HitResult.TARGET_DESTROYED;
            }
        } else {
            node = ev.nodes.get(target);
            if (node == null) {
                return HitResult.UNKNOWN_TARGET;
            }
            kind = node.kind.target();
            if (node.hp <= 0) {
                return HitResult.TARGET_DESTROYED;
            }
        }
        if (!def.targets().contains(kind)) {
            return HitResult.TARGET_NOT_ALLOWED;
        }
        if (ev.eventTicks - u.lastHitTick < def.attackCooldownTicks()) {
            return HitResult.ON_COOLDOWN;
        }
        int dmg = Math.max(0, Math.min(requestedDamage, def.objectiveDamage()));
        u.lastHitTick = ev.eventTicks;
        if (node == null) {
            ev.coreHp = Math.max(0, ev.coreHp - dmg);
        } else {
            node.hp = Math.max(0, node.hp - dmg);
        }
        return HitResult.ACCEPTED;
    }

    // ------------------------------------------------------------------ resolution

    private static void resolve(SiegeRecord r, RewardLedger ledger, SiegeOutcome outcome, String reason, long nowMs,
                                List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        ev.outcome = outcome;
        ev.outcomeReason = reason;
        r.state = SiegeState.RESOLUTION;
        finishResolution(r, ledger, nowMs, out);
    }

    /** Idempotent: safe to run again after a crash mid-resolution. */
    private static void finishResolution(SiegeRecord r, RewardLedger ledger, long nowMs, List<SiegeEffect> out) {
        SiegeRecord.ActiveEvent ev = r.event;
        if (ev == null) {
            r.state = SiegeState.COOLDOWN;
            return;
        }
        if (ev.outcome == null) {
            ev.outcome = SiegeOutcome.ABORTED;
            ev.outcomeReason = "unknown";
        }
        out.add(new SiegeEffect.DespawnAll(r.settlementId, ev.eventId));
        var rw = ev.template.rewards();
        switch (ev.outcome) {
            case VICTORY -> {
                issueAll(r, ledger, ev.participants, "victory", rw.victory(), nowMs, out);
                if (ledger.issue(ev.eventId, "town_victory", r.settlementId, true, rw.townVictory(), nowMs)) {
                    out.add(new SiegeEffect.RewardsIssued(r.settlementId, Set.of(r.settlementId)));
                }
                r.victories++;
            }
            case DEFEAT -> {
                issueAll(r, ledger, ev.participants, "defeat", rw.defeat(), nowMs, out);
                r.defeats++;
                r.wardDisabledUntilMs = Math.max(r.wardDisabledUntilMs,
                        nowMs + ev.rules.wardDisabledHours() * HOUR_MS);
                out.add(new SiegeEffect.WardDisabled(r.settlementId, r.wardDisabledUntilMs));
            }
            case ABORTED -> {
            }
        }
        Map<String, Integer> missing = new LinkedHashMap<>();
        ev.nodes.values().forEach(n -> {
            if (n.hp < n.maxHp) {
                missing.put(n.id, n.maxHp - n.hp);
            }
        });
        if (!missing.isEmpty()) {
            out.add(new SiegeEffect.RepairReport(r.settlementId, missing));
        }
        r.history.add(new SiegeRecord.HistoryEntry(ev.eventId, ev.template.id(), ev.outcome, ev.wavesCleared, nowMs,
                ev.outcomeReason));
        while (r.history.size() > SiegeRecord.HISTORY_LIMIT) {
            r.history.remove(0);
        }
        long wait = ev.outcome == SiegeOutcome.ABORTED ? ev.rules.abortRetryHours() : ev.rules.intervalHours();
        r.nextDueAtMs = nowMs + wait * HOUR_MS;
        r.state = SiegeState.COOLDOWN;
        r.event = null;
        r.readyVotes.clear();
        out.add(new SiegeEffect.Announce(r.settlementId, "resolved_" + ev.outcome.name().toLowerCase(),
                List.of(ev.outcomeReason, Integer.toString(ev.wavesCleared))));
    }

    private static void issueAll(SiegeRecord r, RewardLedger ledger, Set<UUID> who, String stage, String rewardId,
                                 long nowMs, List<SiegeEffect> out) {
        Set<UUID> got = new HashSet<>();
        for (UUID p : who) {
            if (ledger.issue(r.event.eventId, stage, p, false, rewardId, nowMs)) {
                got.add(p);
            }
        }
        if (!got.isEmpty()) {
            out.add(new SiegeEffect.RewardsIssued(r.settlementId, got));
        }
    }

    // ------------------------------------------------------------------ helpers

    private static void enterWarning(SiegeRecord r, List<SiegeEffect> out) {
        r.state = SiegeState.WARNING;
        r.readyVotes.clear();
        out.add(new SiegeEffect.Announce(r.settlementId, "warning", List.of()));
    }

    private static void cancelLaunch(SiegeRecord r, String key, List<SiegeEffect> out) {
        r.event = null;
        r.state = SiegeState.WARNING;
        r.readyVotes.clear();
        out.add(new SiegeEffect.Announce(r.settlementId, key, List.of()));
    }

    private static Set<UUID> eligible(SettlementSnapshot s) {
        if (s == null) {
            return Set.of();
        }
        Set<UUID> online = new HashSet<>(s.onlineDefenders());
        online.retainAll(s.members());
        return online;
    }
}
