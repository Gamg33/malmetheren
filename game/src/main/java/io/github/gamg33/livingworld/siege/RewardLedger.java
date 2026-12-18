package io.github.gamg33.livingworld.siege;

import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Idempotent reward mailbox. A grant is recorded once per {@code eventId/stage/recipient}; issuing the same key
 * again is a no-op. Delivery is a separate claim step that the server performs in the same tick as handing over
 * the items, so the claim flag and the player's inventory are written by the same world save (no window where a
 * crash duplicates or loses a reward that the ledger already recorded).
 */
public final class RewardLedger {
    public enum Status { PENDING, CLAIMED }

    public static final class Entry {
        final String key;
        final UUID eventId;
        final String stage;
        final UUID recipient;
        final boolean town;
        final String rewardId;
        final long createdAtMs;
        Status status;
        long claimedAtMs;

        Entry(String key, UUID eventId, String stage, UUID recipient, boolean town, String rewardId, long createdAtMs,
              Status status, long claimedAtMs) {
            this.key = key;
            this.eventId = eventId;
            this.stage = stage;
            this.recipient = recipient;
            this.town = town;
            this.rewardId = rewardId;
            this.createdAtMs = createdAtMs;
            this.status = status;
            this.claimedAtMs = claimedAtMs;
        }

        public String key() { return key; }
        public UUID eventId() { return eventId; }
        public String stage() { return stage; }
        public UUID recipient() { return recipient; }
        public boolean town() { return town; }
        public String rewardId() { return rewardId; }
        public Status status() { return status; }
        public long createdAtMs() { return createdAtMs; }
        public long claimedAtMs() { return claimedAtMs; }
    }

    private final Map<String, Entry> entries = new LinkedHashMap<>();

    public static String key(UUID eventId, String stage, UUID recipient) {
        return eventId + "/" + stage + "/" + recipient;
    }

    /** @return true if this grant is new, false if the same key was already recorded (duplicate suppressed). */
    public boolean issue(UUID eventId, String stage, UUID recipient, boolean town, String rewardId, long nowMs) {
        if (rewardId == null || rewardId.isEmpty()) {
            return false;
        }
        String k = key(eventId, stage, recipient);
        if (entries.containsKey(k)) {
            return false;
        }
        entries.put(k, new Entry(k, eventId, stage, recipient, town, rewardId, nowMs, Status.PENDING, 0));
        return true;
    }

    public List<Entry> pendingFor(UUID recipient) {
        List<Entry> out = new ArrayList<>();
        for (Entry e : entries.values()) {
            if (e.status == Status.PENDING && e.recipient.equals(recipient)) {
                out.add(e);
            }
        }
        return out;
    }

    /** @return true exactly once per key: the caller must hand over the reward only when this returns true. */
    public boolean claim(String key, UUID claimant, long nowMs) {
        Entry e = entries.get(key);
        if (e == null || e.status != Status.PENDING || !e.recipient.equals(claimant)) {
            return false;
        }
        e.status = Status.CLAIMED;
        e.claimedAtMs = nowMs;
        return true;
    }

    /** Drops claimed entries older than the retention window. Pending entries are never dropped. */
    public int prune(long nowMs, long retentionMs) {
        int before = entries.size();
        entries.values().removeIf(e -> e.status == Status.CLAIMED && nowMs - e.claimedAtMs > retentionMs);
        return before - entries.size();
    }

    public Collection<Entry> all() {
        return java.util.Collections.unmodifiableCollection(entries.values());
    }

    public int size() {
        return entries.size();
    }

    void restore(Entry e) {
        entries.put(e.key, e);
    }
}
