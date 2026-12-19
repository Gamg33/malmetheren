package io.github.gamg33.livingworld.siege;

import com.google.gson.JsonObject;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.Set;

import static io.github.gamg33.livingworld.siege.SiegeFixtures.*;
import static org.junit.jupiter.api.Assertions.*;

class SiegeCodecTest {
    private final SiegeDefinitions defs = defs();

    private SiegeDirector midSiege() {
        SiegeDirector d = new SiegeDirector();
        SiegeRecord r = d.getOrCreate(TOWN);
        long now = T0;
        SiegeMachine.arm(r, defs, "", true, 0, now, new ArrayList<>());
        now += 48 * H;
        var two = Set.of(MAYOR, ALLY);
        SiegeMachine.tick(r, defs, d.ledger, town(two), now, 20, true);
        SiegeMachine.voteReady(r, MAYOR, town(two), true);
        SiegeMachine.tick(r, defs, d.ledger, town(two), now, 20, true);
        SiegeMachine.tick(r, defs, d.ledger, town(two), now, defs.rules().preparationTicks(), true);
        confirmSpawns(r, SiegeMachine.tick(r, defs, d.ledger, town(two), now, 20, true));
        d.ledger.issue(r.event().eventId(), "vanguard", MAYOR, false, "livingworld:siege/wave_clear", now);
        return d;
    }

    @Test
    void roundTripPreservesEverything() {
        SiegeDirector d = midSiege();
        JsonObject json = SiegeCodec.write(d);
        SiegeDirector back = SiegeCodec.read(json);
        assertEquals(json, SiegeCodec.write(back), "write(read(x)) == x");
        SiegeRecord r = back.get(TOWN).orElseThrow();
        assertEquals(SiegeState.ACTIVE_WAVE, r.state());
        assertEquals(d.get(TOWN).orElseThrow().event().plan(), r.event().plan());
        assertEquals(d.get(TOWN).orElseThrow().event().aliveCount(), r.event().aliveCount());
        assertEquals(1, back.ledger().pendingFor(MAYOR).size());
    }

    @Test
    void loadedMidSiegeIsAbortedSafelyOnStart() {
        SiegeDirector back = SiegeCodec.read(SiegeCodec.write(midSiege()));
        var out = back.onServerStart(T0 + 49 * H);
        SiegeRecord r = back.get(TOWN).orElseThrow();
        assertEquals(SiegeState.COOLDOWN, r.state());
        assertFalse(of(out, SiegeEffect.DespawnAll.class).isEmpty());
        assertEquals(1, back.ledger().pendingFor(MAYOR).size(), "earned rewards survive the restart");
    }

    @Test
    void futureSchemaIsRefused() {
        JsonObject json = SiegeCodec.write(midSiege());
        json.addProperty("schema_version", 99);
        var ex = assertThrows(IllegalStateException.class, () -> SiegeCodec.read(json));
        assertTrue(ex.getMessage().contains("refusing to load"));
    }

    @Test
    void missingSchemaIsRefused() {
        JsonObject json = SiegeCodec.write(midSiege());
        json.remove("schema_version");
        assertThrows(IllegalStateException.class, () -> SiegeCodec.read(json));
    }

    @Test
    void inconsistentStateIsRefused() {
        JsonObject json = SiegeCodec.write(midSiege());
        json.getAsJsonArray("records").get(0).getAsJsonObject().addProperty("state", "COOLDOWN");
        assertThrows(IllegalStateException.class, () -> SiegeCodec.read(json));
    }

    @Test
    void readDoesNotMutateInput() {
        JsonObject json = SiegeCodec.write(midSiege());
        JsonObject copy = json.deepCopy();
        SiegeCodec.read(json);
        assertEquals(copy, json);
    }
}
