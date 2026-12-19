package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;

import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.function.Function;

/**
 * The single siege scheduler for the server (never run two). Owns every settlement's {@link SiegeRecord} and the
 * shared {@link RewardLedger}, and enforces the server-wide concurrent siege cap.
 */
public final class SiegeDirector {
    public static final long LEDGER_RETENTION_MS = 30L * 24 * SiegeMachine.HOUR_MS;

    final Map<UUID, SiegeRecord> records = new LinkedHashMap<>();
    final RewardLedger ledger = new RewardLedger();

    public SiegeRecord getOrCreate(UUID settlementId) {
        return records.computeIfAbsent(settlementId, SiegeRecord::new);
    }

    public Optional<SiegeRecord> get(UUID settlementId) {
        return Optional.ofNullable(records.get(settlementId));
    }

    public Collection<SiegeRecord> records() {
        return Collections.unmodifiableCollection(records.values());
    }

    public RewardLedger ledger() {
        return ledger;
    }

    public Optional<SiegeRecord> findByEvent(UUID eventId) {
        return records.values().stream().filter(r -> r.event != null && r.event.eventId.equals(eventId)).findFirst();
    }

    public long runningEvents() {
        return records.values().stream().filter(r -> r.state.inEvent()).count();
    }

    public List<SiegeEffect> onServerStart(long nowMs) {
        List<SiegeEffect> out = new ArrayList<>();
        for (SiegeRecord r : records.values()) {
            SiegeMachine.onServerStart(r, ledger, nowMs, out);
        }
        ledger.prune(nowMs, LEDGER_RETENTION_MS);
        return out;
    }

    /**
     * @param snapshots settlement id → current snapshot, or null if the settlement no longer exists / is unloaded
     */
    public List<SiegeEffect> tickAll(SiegeDefinitions defs, Function<UUID, SettlementSnapshot> snapshots, long nowMs,
                                     int ticks) {
        List<SiegeEffect> out = new ArrayList<>();
        for (SiegeRecord r : records.values()) {
            if (r.state == SiegeState.DORMANT) {
                continue;
            }
            boolean slotFree = runningEvents() < defs.rules().maxConcurrentSieges();
            out.addAll(SiegeMachine.tick(r, defs, ledger, snapshots.apply(r.settlementId), nowMs, ticks, slotFree));
        }
        return out;
    }
}
