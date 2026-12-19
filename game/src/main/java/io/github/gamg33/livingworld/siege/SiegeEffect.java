package io.github.gamg33.livingworld.siege;

import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * Side effects the pure {@link SiegeMachine} asks the server adapter to perform. The machine never touches the
 * world itself, which keeps every rule unit-testable and keeps all world mutation on the server thread.
 */
public sealed interface SiegeEffect {
    UUID settlementId();

    /** Message to the settlement's members. {@code key} is a translation key suffix under {@code livingworld.siege.}. */
    record Announce(UUID settlementId, String key, List<String> args) implements SiegeEffect {
        public Announce {
            args = List.copyOf(args);
        }
    }

    /** Spawn these units at approved anchors outside the claim and report back per slot. */
    record SpawnUnits(UUID settlementId, UUID eventId, List<SpawnRequest> units) implements SiegeEffect {
        public SpawnUnits {
            units = List.copyOf(units);
        }
    }

    record SpawnRequest(int slot, String enemyId, String entity) {
    }

    /** Remove every entity tagged with this event id (also run on load to clean leftovers after a crash). */
    record DespawnAll(UUID settlementId, UUID eventId) implements SiegeEffect {
    }

    /** New entries were written to the reward ledger for these recipients; tell them they can claim. */
    record RewardsIssued(UUID settlementId, Set<UUID> recipients) implements SiegeEffect {
        public RewardsIssued {
            recipients = Set.copyOf(recipients);
        }
    }

    /** Defeat consequence: the town ward is down until this wall-clock time. Nothing is deleted. */
    record WardDisabled(UUID settlementId, long untilMs) implements SiegeEffect {
    }

    /** Virtual damage per objective node at the end of a siege, for the settlement's repair projects. */
    record RepairReport(UUID settlementId, Map<String, Integer> missingHp) implements SiegeEffect {
        public RepairReport {
            missingHp = Map.copyOf(missingHp);
        }
    }
}
