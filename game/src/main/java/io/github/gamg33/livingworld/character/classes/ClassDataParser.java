package io.github.gamg33.livingworld.character.classes;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;

import java.io.Reader;
import java.util.ArrayList;
import java.util.EnumMap;
import java.util.EnumSet;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.function.Function;

/**
 * Parses class-system JSON into immutable records. Pure logic: depends only on Gson, which ships with Minecraft.
 * Structural errors throw {@link ClassDataException}; cross-reference and balance checks live in
 * {@link ClassValidator}.
 */
public final class ClassDataParser {
    public static final int SUPPORTED_SCHEMA = 1;

    private ClassDataParser() {
    }

    public static JsonObject read(Reader reader, String source) {
        try {
            JsonElement el = JsonParser.parseReader(reader);
            if (!el.isJsonObject()) throw new ClassDataException(source + ": top level must be an object");
            return el.getAsJsonObject();
        } catch (ClassDataException e) {
            throw e;
        } catch (RuntimeException e) {
            throw new ClassDataException(source + ": invalid JSON: " + e.getMessage(), e);
        }
    }

    // ---- classes -------------------------------------------------------------------------------------------

    public static ClassDef parseClass(JsonObject o, String source) {
        int schema = reqInt(o, "schema_version", source);
        checkSchema(schema, source);
        String id = reqString(o, "id", source);
        JsonObject stats = reqObject(o, "base_stats", source);
        List<SpecializationDef> specs = list(reqArray(o, "specializations", source), source + ".specializations",
                (el) -> {
                    JsonObject s = asObject(el, source);
                    return new SpecializationDef(reqString(s, "id", source), reqString(s, "name", source),
                            reqString(s, "role", source), optString(s, "description", ""));
                });
        List<AbilityDef> abilities = list(reqArray(o, "abilities", source), source + ".abilities",
                (el) -> parseAbility(asObject(el, source), source + "/" + id));
        return new ClassDef(schema, id, reqString(o, "name", source), optBool(o, "playable_slice", false),
                optString(o, "summary", ""), reqString(o, "resource", source),
                strings(o, "attributes", source),
                optInt(stats, "max_health_bonus", 0), reqInt(stats, "max_mana", source),
                optDouble(stats, "mana_regen_multiplier", 1.0), optString(stats, "armor_training", "light"),
                strings(o, "scroll_schools", source), specs, abilities);
    }

    static AbilityDef parseAbility(JsonObject a, String source) {
        String id = reqString(a, "id", source);
        String where = source + "#" + id;
        Slot slot = enumValue(reqString(a, "slot", where), Slot::fromKey, where);
        String resource = null;
        double amount = 0;
        if (a.has("cost")) {
            JsonObject cost = reqObject(a, "cost", where);
            resource = reqString(cost, "resource", where);
            amount = reqDouble(cost, "amount", where);
        }
        Map<Axis, Integer> budget = new EnumMap<>(Axis.class);
        for (Map.Entry<String, JsonElement> e : reqObject(a, "budget", where).entrySet()) {
            budget.put(enumValue(e.getKey(), Axis::fromKey, where), e.getValue().getAsInt());
        }
        String engine = reqString(a, "engine", where);
        return new AbilityDef(id, reqString(a, "name", where), slot, reqInt(a, "unlock_level", where),
                optString(a, "specialization", null), engine, optString(a, "irons_spell", null),
                optString(a, "status", "ready"), resource, amount, optDouble(a, "cooldown_s", 0),
                optBool(a, "concentration", false), a.has("tags") ? strings(a, "tags", where) : List.of(),
                budget, optString(a, "description", ""));
    }

    // ---- rules ---------------------------------------------------------------------------------------------

    public static ClassRules parseRules(JsonObject o, String source) {
        int schema = reqInt(o, "schema_version", source);
        checkSchema(schema, source);
        JsonObject xp = reqObject(o, "xp_curve", source);
        Map<Slot, ClassRules.SlotRule> slots = new EnumMap<>(Slot.class);
        for (Map.Entry<String, JsonElement> e : reqObject(o, "slots", source).entrySet()) {
            JsonObject s = asObject(e.getValue(), source);
            slots.put(enumValue(e.getKey(), Slot::fromKey, source), new ClassRules.SlotRule(
                    reqInt(s, "unlock_level", source), reqInt(s, "budget", source), optBool(s, "spec_only", false)));
        }
        for (Slot s : Slot.values()) {
            if (!slots.containsKey(s)) throw new ClassDataException(source + ": slots missing '" + s.key() + "'");
        }
        JsonObject ranks = reqObject(o, "ranks", source);
        Map<String, ClassRules.ResourceRule> resources = new LinkedHashMap<>();
        for (Map.Entry<String, JsonElement> e : reqObject(o, "resources", source).entrySet()) {
            JsonObject r = asObject(e.getValue(), source);
            resources.put(e.getKey(), new ClassRules.ResourceRule(reqString(r, "engine", source), optInt(r, "max", 0)));
        }
        JsonObject mana = reqObject(o, "mana", source);
        JsonObject bal = reqObject(o, "balance", source);
        Map<String, Map<Axis, ClassRules.Band>> roles = new HashMap<>();
        for (Map.Entry<String, JsonElement> role : reqObject(bal, "roles", source).entrySet()) {
            Map<Axis, ClassRules.Band> bands = new EnumMap<>(Axis.class);
            for (Map.Entry<String, JsonElement> band : asObject(role.getValue(), source).entrySet()) {
                JsonArray arr = band.getValue().getAsJsonArray();
                if (arr.size() != 2) throw new ClassDataException(source + ": band must be [min, max]");
                bands.put(enumValue(band.getKey(), Axis::fromKey, source),
                        new ClassRules.Band(arr.get(0).getAsDouble(), arr.get(1).getAsDouble()));
            }
            roles.put(role.getKey(), bands);
        }
        Set<Slot> exclusive = EnumSet.noneOf(Slot.class);
        for (String s : strings(bal, "exclusive_slots", source)) exclusive.add(enumValue(s, Slot::fromKey, source));
        List<Integer> milestones = new ArrayList<>();
        for (JsonElement el : reqArray(bal, "milestone_levels", source)) milestones.add(el.getAsInt());
        JsonObject cp = reqObject(o, "cast_policy", source);
        ClassRules.ScrollPolicy scrolls = enumValue(reqString(cp, "scrolls", source),
                v -> ClassRules.ScrollPolicy.valueOf(v.toUpperCase(Locale.ROOT)), source);
        return new ClassRules(schema, reqInt(o, "level_cap", source), reqInt(o, "mvp_level_cap", source),
                reqDouble(xp, "base", source), reqDouble(xp, "exponent", source), slots,
                reqInt(o, "specialization_level", source), reqInt(ranks, "step_levels", source),
                reqInt(ranks, "max_rank", source), resources,
                new ClassRules.ManaRules(reqDouble(mana, "combat_regen_fraction_per_s", source),
                        reqDouble(mana, "out_of_combat_regen_fraction_per_s", source),
                        reqDouble(mana, "cantrip_min_sustain_s", source),
                        reqDouble(mana, "min_rotation_pressure", source)),
                new ClassRules.BalanceRules(milestones, reqDouble(bal, "min_offense_share", source),
                        reqDouble(bal, "max_defense_share", source), reqDouble(bal, "max_axis_share", source),
                        reqInt(bal, "max_classes_per_irons_spell", source), exclusive, roles),
                new ClassRules.CastPolicy(scrolls, optBool(cp, "allow_command_casts", false),
                        reqDouble(cp, "granted_spell_mana_multiplier", source),
                        Set.copyOf(strings(cp, "denied_spells", source)),
                        Set.copyOf(strings(cp, "teleport_spells", source))));
    }

    // ---- Iron's catalog ------------------------------------------------------------------------------------

    public static IronsSpellCatalog parseCatalog(JsonObject o, String source) {
        checkSchema(reqInt(o, "schema_version", source), source);
        JsonObject src = reqObject(o, "source", source);
        Map<String, IronsSpellInfo> spells = new LinkedHashMap<>();
        for (JsonElement el : reqArray(o, "spells", source)) {
            JsonObject s = asObject(el, source);
            IronsSpellInfo info = new IronsSpellInfo(reqString(s, "id", source), reqString(s, "school", source),
                    reqInt(s, "max_level", source), reqDouble(s, "cooldown_s", source), optString(s, "min_rarity", ""),
                    reqInt(s, "base_mana", source), reqInt(s, "mana_per_level", source),
                    optInt(s, "cast_time_ticks", 0));
            if (spells.put(info.id(), info) != null) {
                throw new ClassDataException(source + ": duplicate spell " + info.id());
            }
        }
        return new IronsSpellCatalog(reqString(src, "commit", source), reqString(src, "mod_version", source), spells);
    }

    // ---- helpers -------------------------------------------------------------------------------------------

    private static void checkSchema(int schema, String source) {
        if (schema != SUPPORTED_SCHEMA) {
            throw new ClassDataException(source + ": unsupported schema_version " + schema
                    + " (this build reads " + SUPPORTED_SCHEMA + ")");
        }
    }

    private static <T> T enumValue(String raw, Function<String, T> f, String source) {
        try {
            return f.apply(raw);
        } catch (IllegalArgumentException e) {
            throw new ClassDataException(source + ": " + e.getMessage(), e);
        }
    }

    private static <T> List<T> list(JsonArray arr, String source, Function<JsonElement, T> f) {
        List<T> out = new ArrayList<>(arr.size());
        for (JsonElement el : arr) out.add(f.apply(el));
        return out;
    }

    private static JsonObject asObject(JsonElement el, String source) {
        if (el == null || !el.isJsonObject()) throw new ClassDataException(source + ": expected an object");
        return el.getAsJsonObject();
    }

    private static JsonElement req(JsonObject o, String key, String source) {
        JsonElement el = o.get(key);
        if (el == null || el.isJsonNull()) throw new ClassDataException(source + ": missing '" + key + "'");
        return el;
    }

    private static String reqString(JsonObject o, String key, String source) {
        JsonElement el = req(o, key, source);
        if (!el.isJsonPrimitive() || !el.getAsJsonPrimitive().isString()) {
            throw new ClassDataException(source + ": '" + key + "' must be a string");
        }
        return el.getAsString();
    }

    private static int reqInt(JsonObject o, String key, String source) {
        JsonElement el = req(o, key, source);
        if (!el.isJsonPrimitive() || !el.getAsJsonPrimitive().isNumber()) {
            throw new ClassDataException(source + ": '" + key + "' must be a number");
        }
        double d = el.getAsDouble();
        if (d != Math.rint(d)) throw new ClassDataException(source + ": '" + key + "' must be a whole number");
        return (int) d;
    }

    private static double reqDouble(JsonObject o, String key, String source) {
        JsonElement el = req(o, key, source);
        if (!el.isJsonPrimitive() || !el.getAsJsonPrimitive().isNumber()) {
            throw new ClassDataException(source + ": '" + key + "' must be a number");
        }
        return el.getAsDouble();
    }

    private static JsonObject reqObject(JsonObject o, String key, String source) {
        JsonElement el = req(o, key, source);
        if (!el.isJsonObject()) throw new ClassDataException(source + ": '" + key + "' must be an object");
        return el.getAsJsonObject();
    }

    private static JsonArray reqArray(JsonObject o, String key, String source) {
        JsonElement el = req(o, key, source);
        if (!el.isJsonArray()) throw new ClassDataException(source + ": '" + key + "' must be an array");
        return el.getAsJsonArray();
    }

    private static List<String> strings(JsonObject o, String key, String source) {
        List<String> out = new ArrayList<>();
        for (JsonElement el : reqArray(o, key, source)) out.add(el.getAsString());
        return out;
    }

    private static String optString(JsonObject o, String key, String def) {
        JsonElement el = o.get(key);
        return el == null || el.isJsonNull() ? def : el.getAsString();
    }

    private static int optInt(JsonObject o, String key, int def) {
        JsonElement el = o.get(key);
        return el == null || el.isJsonNull() ? def : el.getAsInt();
    }

    private static double optDouble(JsonObject o, String key, double def) {
        JsonElement el = o.get(key);
        return el == null || el.isJsonNull() ? def : el.getAsDouble();
    }

    private static boolean optBool(JsonObject o, String key, boolean def) {
        JsonElement el = o.get(key);
        return el == null || el.isJsonNull() ? def : el.getAsBoolean();
    }
}
