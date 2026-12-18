package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.EnemyDef;
import io.github.gamg33.livingworld.siege.data.SiegeRules;
import io.github.gamg33.livingworld.siege.data.SiegeTemplate;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * Persistent siege state for one settlement (the covenant) plus the currently running event, if any.
 * Mutated only by {@link SiegeMachine} on the server thread; serialised by {@link SiegeCodec}.
 */
public final class SiegeRecord {
    public static final int SCHEMA_VERSION = 1;
    static final int HISTORY_LIMIT = 20;

    final UUID settlementId;
    SiegeState state = SiegeState.DORMANT;
    String templateId = "";
    long armedAtMs;
    long nextDueAtMs;
    long wardDisabledUntilMs;
    int victories;
    int defeats;
    final Set<UUID> readyVotes = new HashSet<>();
    final List<HistoryEntry> history = new ArrayList<>();

    /** Present only between launch (PREPARATION) and the end of RESOLUTION. */
    ActiveEvent event;

    public SiegeRecord(UUID settlementId) {
        this.settlementId = settlementId;
    }

    public UUID settlementId() { return settlementId; }
    public SiegeState state() { return state; }
    public String templateId() { return templateId; }
    public long armedAtMs() { return armedAtMs; }
    public long nextDueAtMs() { return nextDueAtMs; }
    public long wardDisabledUntilMs() { return wardDisabledUntilMs; }
    public int victories() { return victories; }
    public int defeats() { return defeats; }
    public Set<UUID> readyVotes() { return java.util.Collections.unmodifiableSet(readyVotes); }
    public List<HistoryEntry> history() { return java.util.Collections.unmodifiableList(history); }
    public ActiveEvent event() { return event; }

    public record HistoryEntry(UUID eventId, String templateId, SiegeOutcome outcome, int wavesCleared,
                               long endedAtMs, String reason) {
    }

    /** One live siege. Everything a reload or a template edit could change is frozen in here at launch. */
    public static final class ActiveEvent {
        final UUID eventId;
        final SiegeRules rules;
        final SiegeTemplate template;
        final Map<String, EnemyDef> enemies;
        final DifficultySnapshot difficulty;
        final List<List<String>> plan;
        final long launchedAtMs;

        int waveIndex;
        int stateTicks;
        long eventTicks;
        int spawnCursor;
        int spawnFailures;
        int absentTicks;
        int coreHp;
        int wavesCleared;
        SiegeOutcome outcome;
        String outcomeReason = "";
        final Map<UUID, Unit> alive = new LinkedHashMap<>();
        /** Spawn slots handed to the adapter and not yet confirmed: slot → enemy id. */
        final Map<Integer, String> inFlight = new LinkedHashMap<>();
        /** Units to spawn again before continuing the plan (failed spawns, units that left without dying). */
        final List<String> requeue = new ArrayList<>();
        int nextSlot;
        int requeues;
        final Set<UUID> waveParticipants = new HashSet<>();
        final Map<String, NodeState> nodes = new LinkedHashMap<>();
        final Set<UUID> participants = new HashSet<>();

        ActiveEvent(UUID eventId, SiegeRules rules, SiegeTemplate template, Map<String, EnemyDef> enemies, DifficultySnapshot difficulty,
                    List<List<String>> plan, long launchedAtMs) {
            this.eventId = eventId;
            this.rules = rules;
            this.template = template;
            this.enemies = Map.copyOf(enemies);
            this.difficulty = difficulty;
            this.plan = List.copyOf(plan.stream().map(List::copyOf).toList());
            this.launchedAtMs = launchedAtMs;
            this.coreHp = template.coreHp();
        }

        public UUID eventId() { return eventId; }
        public SiegeTemplate template() { return template; }
        public SiegeRules rules() { return rules; }
        public long launchedAtMs() { return launchedAtMs; }
        public DifficultySnapshot difficulty() { return difficulty; }
        public List<List<String>> plan() { return plan; }
        public int waveIndex() { return waveIndex; }
        public int waveCount() { return plan.size(); }
        public int stateTicks() { return stateTicks; }
        public int coreHp() { return coreHp; }
        public int wavesCleared() { return wavesCleared; }
        public int aliveCount() { return alive.size(); }
        public int remainingToSpawn() {
            return waveIndex < plan.size() ? plan.get(waveIndex).size() - spawnCursor + requeue.size() + inFlight.size() : 0;
        }
        public Map<String, NodeState> nodes() { return java.util.Collections.unmodifiableMap(nodes); }
        public Set<UUID> participants() { return java.util.Collections.unmodifiableSet(participants); }
        public SiegeOutcome outcome() { return outcome; }
        public Map<UUID, Unit> alive() { return java.util.Collections.unmodifiableMap(alive); }
    }

    /** A spawned enemy owned by this siege. */
    public static final class Unit {
        final String enemyId;
        long lastHitTick = Long.MIN_VALUE / 2;

        Unit(String enemyId) {
            this.enemyId = enemyId;
        }

        public String enemyId() { return enemyId; }
    }

    /** Virtual HP of a marked objective. Damage persists after the siege as a repair job, never as block loss. */
    public static final class NodeState {
        final String id;
        final NodeKind kind;
        final int maxHp;
        int hp;

        NodeState(String id, NodeKind kind, int maxHp, int hp) {
            this.id = id;
            this.kind = kind;
            this.maxHp = maxHp;
            this.hp = hp;
        }

        public String id() { return id; }
        public NodeKind kind() { return kind; }
        public int maxHp() { return maxHp; }
        public int hp() { return hp; }
    }
}
