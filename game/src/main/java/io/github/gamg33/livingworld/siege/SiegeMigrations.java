package io.github.gamg33.livingworld.siege;

import com.google.gson.JsonObject;

import java.util.Map;
import java.util.function.UnaryOperator;

/**
 * Explicit, ordered migrations for saved siege state. Each step upgrades version N to N+1 on a deep copy.
 * State written by a newer mod version is refused rather than guessed at (roll back the mod, not the data).
 */
public final class SiegeMigrations {
    /** version N → function producing version N+1. Empty while only v1 exists. */
    static final Map<Integer, UnaryOperator<JsonObject>> STEPS = Map.of();

    private SiegeMigrations() {
    }

    public static JsonObject migrate(JsonObject in) {
        if (!in.has("schema_version")) {
            throw new IllegalStateException("saved siege state has no schema_version");
        }
        int v = in.get("schema_version").getAsInt();
        if (v > SiegeRecord.SCHEMA_VERSION) {
            throw new IllegalStateException("saved siege state is schema " + v + ", this build understands up to "
                    + SiegeRecord.SCHEMA_VERSION + "; refusing to load (downgrade not supported)");
        }
        JsonObject cur = in.deepCopy();
        while (v < SiegeRecord.SCHEMA_VERSION) {
            UnaryOperator<JsonObject> step = STEPS.get(v);
            if (step == null) {
                throw new IllegalStateException("no siege migration from schema " + v);
            }
            cur = step.apply(cur);
            v++;
            cur.addProperty("schema_version", v);
        }
        return cur;
    }
}
