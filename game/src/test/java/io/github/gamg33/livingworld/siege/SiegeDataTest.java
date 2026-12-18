package io.github.gamg33.livingworld.siege;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import io.github.gamg33.livingworld.siege.data.EnemyRole;
import io.github.gamg33.livingworld.siege.data.SiegeDataException;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitionsLoader;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.file.Files;
import java.util.LinkedHashMap;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class SiegeDataTest {
    @Test
    void bundledDataLoadsAndValidates() {
        SiegeDefinitions d = SiegeFixtures.defs();
        assertEquals("covenant_mvp", d.rules().defaultTemplate());
        assertEquals(3, d.template("covenant_mvp").orElseThrow().waves().size(), "MVP is three waves");
        assertEquals(5, d.template("covenant_full").orElseThrow().waves().size());
        assertTrue(d.rules().minPreparationHours() >= 48, "plan: at least 48 real hours before the first siege");
        assertEquals(25, d.rules().maxActiveUnits(), "plan: cap active units at 25 for MVP");
        assertTrue(d.enemies().values().stream().anyMatch(e -> e.role() == EnemyRole.COMMANDER));
    }

    @Test
    void mvpRunsWithinTwentyMinutes() {
        SiegeDefinitions d = SiegeFixtures.defs();
        var t = d.template("covenant_mvp").orElseThrow();
        int ticks = d.rules().preparationTicks() + d.rules().intermissionTicks() * (t.waves().size() - 1)
                + t.waves().stream().mapToInt(w -> w.timeoutTicks()).sum();
        assertTrue(ticks <= 20 * 60 * 20, "worst case " + ticks / 1200.0 + " min");
    }

    private static Map<String, JsonObject> files() throws IOException {
        Map<String, JsonObject> m = new LinkedHashMap<>();
        m.put("rules", read("rules.json"));
        m.put("enemies", read("enemies.json"));
        m.put("templates/covenant_mvp", read("templates/covenant_mvp.json"));
        m.put("templates/covenant_full", read("templates/covenant_full.json"));
        return m;
    }

    private static JsonObject read(String p) throws IOException {
        return JsonParser.parseString(Files.readString(SiegeFixtures.SIEGE_DIR.resolve(p))).getAsJsonObject();
    }

    private static JsonObject enemy(Map<String, JsonObject> f, String id) {
        for (var e : f.get("enemies").getAsJsonArray("enemies")) {
            if (e.getAsJsonObject().get("id").getAsString().equals(id)) {
                return e.getAsJsonObject();
            }
        }
        throw new AssertionError(id);
    }

    private static void rejects(Map<String, JsonObject> f, String fragment) {
        SiegeDataException ex = assertThrows(SiegeDataException.class, () -> SiegeDefinitionsLoader.fromFiles(f));
        assertTrue(ex.getMessage().contains(fragment), ex.getMessage());
    }

    @Test
    void flyersCannotTargetCoreOrGates() throws IOException {
        var f = files();
        JsonArray t = new JsonArray();
        t.add("core");
        enemy(f, "ash_wing").add("targets", t);
        rejects(f, "flying units may only target");
    }

    @Test
    void unknownEnemyReferenceRejected() throws IOException {
        var f = files();
        f.get("templates/covenant_mvp").getAsJsonArray("waves").get(0).getAsJsonObject()
                .getAsJsonArray("pool").get(0).getAsJsonObject().addProperty("enemy", "dragon");
        rejects(f, "unknown enemy 'dragon'");
    }

    @Test
    void commanderOnlyInRequired() throws IOException {
        var f = files();
        f.get("templates/covenant_mvp").getAsJsonArray("waves").get(0).getAsJsonObject()
                .getAsJsonArray("pool").get(0).getAsJsonObject().addProperty("enemy", "ember_warlord");
        rejects(f, "commanders may only appear in 'required'");
    }

    @Test
    void costMustBeOneTwoFourOrEight() throws IOException {
        var f = files();
        enemy(f, "raider_scout").addProperty("cost", 3);
        rejects(f, "cost must be one of");
    }

    @Test
    void schemaVersionEnforced() throws IOException {
        var f = files();
        f.get("rules").addProperty("schema_version", 2);
        rejects(f, "unsupported schema_version 2");
    }

    @Test
    void templateIdMustMatchFileName() throws IOException {
        var f = files();
        f.get("templates/covenant_full").addProperty("id", "covenant_other");
        rejects(f, "must match the file name");
    }

    @Test
    void defaultTemplateMustExist() throws IOException {
        var f = files();
        f.get("rules").addProperty("default_template", "nope");
        rejects(f, "default_template 'nope' does not exist");
    }

    @Test
    void preparationWindowCannotBeZero() throws IOException {
        var f = files();
        f.get("rules").addProperty("min_preparation_hours", 0);
        rejects(f, "min_preparation_hours");
    }
}
