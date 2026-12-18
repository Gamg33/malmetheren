package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitionsLoader;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.UUID;

/** Shared test data: the real bundled siege definitions plus a small settlement. */
final class SiegeFixtures {
    static final Path SIEGE_DIR = Path.of("src/main/resources/data/livingworld/livingworld_siege");
    static final long T0 = 1_800_000_000_000L;
    static final long H = SiegeMachine.HOUR_MS;

    static final UUID TOWN = UUID.fromString("00000000-0000-0000-0000-0000000000aa");
    static final UUID MAYOR = UUID.fromString("00000000-0000-0000-0000-000000000001");
    static final UUID ALLY = UUID.fromString("00000000-0000-0000-0000-000000000002");
    static final UUID THIRD = UUID.fromString("00000000-0000-0000-0000-000000000003");
    static final UUID STRANGER = UUID.fromString("00000000-0000-0000-0000-0000000000ff");

    private SiegeFixtures() {
    }

    static SiegeDefinitions defs() {
        try {
            return SiegeDefinitionsLoader.load(SIEGE_DIR);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    static SettlementSnapshot town(Set<UUID> online) {
        return town(TOWN, online, true, 2, true);
    }

    static SettlementSnapshot town(UUID id, Set<UUID> online, boolean core, int anchors, boolean route) {
        return new SettlementSnapshot(id, 3, Set.of(MAYOR, ALLY, THIRD), online, core, anchors, route,
                List.of(new SettlementSnapshot.Node("north_gate", NodeKind.GATE, 100),
                        new SettlementSnapshot.Node("east_ward", NodeKind.WARD, 80),
                        new SettlementSnapshot.Node("watchtower", NodeKind.TOWER, 60)));
    }

    /** Confirms every pending spawn request with fresh entity ids; returns them. */
    static List<UUID> confirmSpawns(SiegeRecord r, List<SiegeEffect> effects) {
        List<UUID> ids = new ArrayList<>();
        for (SiegeEffect e : effects) {
            if (e instanceof SiegeEffect.SpawnUnits s) {
                for (SiegeEffect.SpawnRequest req : s.units()) {
                    UUID id = UUID.randomUUID();
                    if (SiegeMachine.onSpawned(r, req.slot(), id)) {
                        ids.add(id);
                    }
                }
            }
        }
        return ids;
    }

    static <T extends SiegeEffect> List<T> of(List<SiegeEffect> effects, Class<T> type) {
        return effects.stream().filter(type::isInstance).map(type::cast).toList();
    }
}
