package io.github.gamg33.livingworld.siege.data;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;

import java.io.Reader;
import java.util.ArrayList;
import java.util.EnumSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.regex.Pattern;

/**
 * Parses and validates siege JSON. Pure Gson, no Minecraft classes, so unit tests and the in-game reload listener
 * share it. Every file must carry {@code schema_version}; unknown versions are rejected rather than guessed.
 */
public final class SiegeDataParser {
    public static final int SCHEMA_VERSION = 1;
    private static final Pattern ID = Pattern.compile("[a-z0-9_]+");
    private static final Pattern ENTITY_ID = Pattern.compile("[a-z0-9_.-]+:[a-z0-9_./-]+");

    private SiegeDataParser() {
    }

    public static JsonObject read(Reader reader, String source) {
        try {
            JsonElement e = JsonParser.parseReader(reader);
            if (!e.isJsonObject()) {
                throw new SiegeDataException(source + ": top level must be a JSON object");
            }
            return e.getAsJsonObject();
        } catch (com.google.gson.JsonParseException ex) {
            throw new SiegeDataException(source + ": invalid JSON: " + ex.getMessage());
        }
    }

    public static SiegeRules parseRules(JsonObject o, String src) {
        schema(o, src);
        SiegeRules r = new SiegeRules(
                SCHEMA_VERSION,
                id(o, "default_template", src),
                intIn(o, "min_preparation_hours", 1, 24 * 30, src),
                intIn(o, "interval_hours", 1, 24 * 60, src),
                intIn(o, "abort_retry_hours", 0, 24 * 30, src),
                intIn(o, "min_online_defenders", 1, 64, src),
                dblIn(o, "ready_fraction", 0.0, 1.0, src),
                intIn(o, "max_concurrent_sieges", 1, 16, src),
                intIn(o, "preparation_ticks", 0, 20 * 60 * 30, src),
                intIn(o, "intermission_ticks", 0, 20 * 60 * 30, src),
                intIn(o, "abandon_grace_ticks", 20, 20 * 60 * 30, src),
                intIn(o, "max_active_units", 1, 200, src),
                intIn(o, "max_units_per_wave", 1, 500, src),
                intIn(o, "max_spawn_failures", 0, 1000, src),
                intIn(o, "base_budget", 1, 10_000, src),
                intIn(o, "per_tier_above_two", 0, 1000, src),
                intIn(o, "per_victory", 0, 1000, src),
                intIn(o, "victory_bonus_cap", 0, 10_000, src),
                intIn(o, "per_extra_defender", 0, 1000, src),
                intIn(o, "per_wave_after_first", 0, 1000, src),
                intIn(o, "ward_disabled_hours", 0, 24 * 30, src));
        if (r.minPreparationHours() < 1) {
            throw new SiegeDataException(src + ": min_preparation_hours must be at least 1");
        }
        return r;
    }

    /** Parses {@code {"schema_version":1,"enemies":[...]}} into a map keyed by id (insertion ordered). */
    public static Map<String, EnemyDef> parseEnemies(JsonObject o, String src) {
        schema(o, src);
        Map<String, EnemyDef> out = new LinkedHashMap<>();
        for (JsonElement el : array(o, "enemies", src)) {
            JsonObject e = obj(el, src + " enemies[]");
            String id = id(e, "id", src);
            String where = src + " enemy '" + id + "'";
            EnemyRole role = enumOf(EnemyRole.class, str(e, "role", where), where);
            int cost = intIn(e, "cost", 1, 8, where);
            if (!EnemyDef.ALLOWED_COSTS.contains(cost)) {
                throw new SiegeDataException(where + ": cost must be one of " + EnemyDef.ALLOWED_COSTS);
            }
            String entity = str(e, "entity", where);
            if (!ENTITY_ID.matcher(entity).matches()) {
                throw new SiegeDataException(where + ": entity must be a namespaced id, got '" + entity + "'");
            }
            boolean flying = e.has("flying") && e.get("flying").getAsBoolean();
            Set<TargetKind> targets = EnumSet.noneOf(TargetKind.class);
            for (JsonElement t : array(e, "targets", where)) {
                targets.add(enumOf(TargetKind.class, t.getAsString(), where));
            }
            if (targets.isEmpty()) {
                throw new SiegeDataException(where + ": targets must not be empty");
            }
            if (flying && (targets.contains(TargetKind.CORE) || targets.contains(TargetKind.GATE))) {
                throw new SiegeDataException(where + ": flying units may only target WARD or TOWER");
            }
            int dmg = intIn(e, "objective_damage", 0, 1000, where);
            int cd = intIn(e, "attack_cooldown_ticks", 1, 20 * 60, where);
            if (out.put(id, new EnemyDef(id, role, cost, entity, flying, targets, dmg, cd)) != null) {
                throw new SiegeDataException(where + ": duplicate enemy id");
            }
        }
        if (out.isEmpty()) {
            throw new SiegeDataException(src + ": no enemies defined");
        }
        return out;
    }

    public static SiegeTemplate parseTemplate(JsonObject o, String src) {
        schema(o, src);
        String id = id(o, "id", src);
        int coreHp = intIn(o, "core_hp", 1, 1_000_000, src);
        List<WaveDef> waves = new ArrayList<>();
        Set<String> waveIds = new java.util.HashSet<>();
        for (JsonElement el : array(o, "waves", src)) {
            JsonObject w = obj(el, src + " waves[]");
            String wid = id(w, "id", src);
            String where = src + " wave '" + wid + "'";
            if (!waveIds.add(wid)) {
                throw new SiegeDataException(where + ": duplicate wave id");
            }
            int bonus = intIn(w, "budget_bonus", -1000, 1000, where);
            int timeout = intIn(w, "timeout_ticks", 20 * 30, 20 * 60 * 30, where);
            List<WaveDef.Required> req = new ArrayList<>();
            if (w.has("required")) {
                for (JsonElement r : w.getAsJsonArray("required")) {
                    JsonObject ro = obj(r, where);
                    req.add(new WaveDef.Required(id(ro, "enemy", where), intIn(ro, "count", 1, 20, where)));
                }
            }
            List<WaveDef.PoolEntry> pool = new ArrayList<>();
            for (JsonElement p : array(w, "pool", where)) {
                JsonObject po = obj(p, where);
                pool.add(new WaveDef.PoolEntry(id(po, "enemy", where), intIn(po, "weight", 1, 1000, where)));
            }
            if (pool.isEmpty()) {
                throw new SiegeDataException(where + ": pool must not be empty");
            }
            waves.add(new WaveDef(wid, bonus, timeout, req, pool));
        }
        if (waves.isEmpty() || waves.size() > 8) {
            throw new SiegeDataException(src + ": a template needs 1 to 8 waves");
        }
        JsonObject r = o.getAsJsonObject("rewards");
        if (r == null) {
            throw new SiegeDataException(src + ": missing rewards");
        }
        RewardPolicy rewards = new RewardPolicy(optStr(r, "wave_clear"), optStr(r, "victory"), optStr(r, "defeat"),
                optStr(r, "town_victory"));
        return new SiegeTemplate(id, coreHp, waves, rewards);
    }

    /** Cross-file validation: every enemy reference resolves, the default template exists, budgets are sane. */
    public static SiegeDefinitions link(SiegeRules rules, Map<String, EnemyDef> enemies,
                                        Map<String, SiegeTemplate> templates) {
        if (!templates.containsKey(rules.defaultTemplate())) {
            throw new SiegeDataException("rules: default_template '" + rules.defaultTemplate() + "' does not exist");
        }
        for (SiegeTemplate t : templates.values()) {
            boolean hasCommander = false;
            for (WaveDef w : t.waves()) {
                String where = "template '" + t.id() + "' wave '" + w.id() + "'";
                int requiredUnits = 0;
                for (WaveDef.Required r : w.required()) {
                    EnemyDef e = need(enemies, r.enemy(), where);
                    requiredUnits += r.count();
                    hasCommander |= e.role() == EnemyRole.COMMANDER;
                }
                if (requiredUnits > rules.maxUnitsPerWave()) {
                    throw new SiegeDataException(where + ": required units exceed max_units_per_wave");
                }
                for (WaveDef.PoolEntry p : w.pool()) {
                    EnemyDef e = need(enemies, p.enemy(), where);
                    if (e.role() == EnemyRole.COMMANDER) {
                        throw new SiegeDataException(where + ": commanders may only appear in 'required'");
                    }
                }
                int cheapest = w.pool().stream().mapToInt(p -> enemies.get(p.enemy()).cost()).min().orElseThrow();
                if (rules.baseBudget() + w.budgetBonus() < cheapest) {
                    throw new SiegeDataException(where + ": base budget cannot afford any pool unit");
                }
            }
            if (!hasCommander) {
                throw new SiegeDataException("template '" + t.id() + "': needs a COMMANDER in some wave");
            }
        }
        return new SiegeDefinitions(rules, enemies, templates);
    }

    // ---- helpers ----

    private static EnemyDef need(Map<String, EnemyDef> enemies, String id, String where) {
        EnemyDef e = enemies.get(id);
        if (e == null) {
            throw new SiegeDataException(where + ": unknown enemy '" + id + "'");
        }
        return e;
    }

    private static void schema(JsonObject o, String src) {
        int v = intIn(o, "schema_version", 1, Integer.MAX_VALUE, src);
        if (v != SCHEMA_VERSION) {
            throw new SiegeDataException(src + ": unsupported schema_version " + v + " (expected " + SCHEMA_VERSION + ")");
        }
    }

    private static JsonObject obj(JsonElement e, String where) {
        if (!e.isJsonObject()) {
            throw new SiegeDataException(where + ": expected an object");
        }
        return e.getAsJsonObject();
    }

    private static JsonArray array(JsonObject o, String key, String where) {
        JsonElement e = o.get(key);
        if (e == null || !e.isJsonArray()) {
            throw new SiegeDataException(where + ": '" + key + "' must be an array");
        }
        return e.getAsJsonArray();
    }

    private static String str(JsonObject o, String key, String where) {
        JsonElement e = o.get(key);
        if (e == null || !e.isJsonPrimitive() || !e.getAsJsonPrimitive().isString()) {
            throw new SiegeDataException(where + ": '" + key + "' must be a string");
        }
        return e.getAsString();
    }

    private static String optStr(JsonObject o, String key) {
        JsonElement e = o.get(key);
        return e == null || e.isJsonNull() ? "" : e.getAsString();
    }

    private static String id(JsonObject o, String key, String where) {
        String s = str(o, key, where);
        if (!ID.matcher(s).matches()) {
            throw new SiegeDataException(where + ": '" + key + "' must match [a-z0-9_]+, got '" + s + "'");
        }
        return s;
    }

    private static int intIn(JsonObject o, String key, int min, int max, String where) {
        JsonElement e = o.get(key);
        if (e == null || !e.isJsonPrimitive() || !e.getAsJsonPrimitive().isNumber()) {
            throw new SiegeDataException(where + ": '" + key + "' must be a number");
        }
        double d = e.getAsDouble();
        if (d != Math.rint(d)) {
            throw new SiegeDataException(where + ": '" + key + "' must be a whole number");
        }
        int v = e.getAsInt();
        if (v < min || v > max) {
            throw new SiegeDataException(where + ": '" + key + "' = " + v + " outside [" + min + ", " + max + "]");
        }
        return v;
    }

    private static double dblIn(JsonObject o, String key, double min, double max, String where) {
        JsonElement e = o.get(key);
        if (e == null || !e.isJsonPrimitive() || !e.getAsJsonPrimitive().isNumber()) {
            throw new SiegeDataException(where + ": '" + key + "' must be a number");
        }
        double v = e.getAsDouble();
        if (v < min || v > max) {
            throw new SiegeDataException(where + ": '" + key + "' = " + v + " outside [" + min + ", " + max + "]");
        }
        return v;
    }

    private static <E extends Enum<E>> E enumOf(Class<E> type, String raw, String where) {
        try {
            return Enum.valueOf(type, raw.toUpperCase(Locale.ROOT));
        } catch (IllegalArgumentException ex) {
            throw new SiegeDataException(where + ": unknown " + type.getSimpleName() + " '" + raw + "'");
        }
    }
}
