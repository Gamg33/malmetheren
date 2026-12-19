package io.github.gamg33.livingworld.siege.data;

import com.google.gson.JsonObject;

import java.io.IOException;
import java.io.Reader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.stream.Stream;

/**
 * Loads siege definitions from a directory laid out like {@code data/livingworld/livingworld_siege/}:
 * {@code rules.json}, {@code enemies.json} and {@code templates/*.json}. Used by tests and offline validation;
 * the in-game reload listener feeds the same parser from the resource manager.
 */
public final class SiegeDefinitionsLoader {
    public static final String DIR = "livingworld_siege";
    public static final String RULES = "rules";
    public static final String ENEMIES = "enemies";
    public static final String TEMPLATES_PREFIX = "templates/";

    private SiegeDefinitionsLoader() {
    }

    /** @param siegeDir the {@code livingworld_siege} directory */
    public static SiegeDefinitions load(Path siegeDir) throws IOException {
        Map<String, JsonObject> files = new LinkedHashMap<>();
        files.put(RULES, readJson(siegeDir.resolve(RULES + ".json")));
        files.put(ENEMIES, readJson(siegeDir.resolve(ENEMIES + ".json")));
        try (Stream<Path> s = Files.list(siegeDir.resolve("templates"))) {
            for (Path p : s.filter(f -> f.toString().endsWith(".json")).sorted().toList()) {
                String name = p.getFileName().toString();
                files.put(TEMPLATES_PREFIX + name.substring(0, name.length() - 5), readJson(p));
            }
        }
        return fromFiles(files);
    }

    /**
     * Builds definitions from already-read JSON keyed by path relative to the siege directory without extension
     * ({@code rules}, {@code enemies}, {@code templates/<id>}). Anything else is rejected so typos surface.
     */
    public static SiegeDefinitions fromFiles(Map<String, JsonObject> files) {
        JsonObject rulesJson = files.get(RULES);
        JsonObject enemiesJson = files.get(ENEMIES);
        if (rulesJson == null || enemiesJson == null) {
            throw new SiegeDataException(DIR + ": rules.json and enemies.json are both required");
        }
        SiegeRules rules = SiegeDataParser.parseRules(rulesJson, DIR + "/rules.json");
        var enemies = SiegeDataParser.parseEnemies(enemiesJson, DIR + "/enemies.json");
        Map<String, SiegeTemplate> templates = new LinkedHashMap<>();
        for (var e : files.entrySet()) {
            String key = e.getKey();
            if (key.equals(RULES) || key.equals(ENEMIES)) {
                continue;
            }
            if (!key.startsWith(TEMPLATES_PREFIX)) {
                throw new SiegeDataException(DIR + "/" + key + ".json: unexpected file");
            }
            String src = DIR + "/" + key + ".json";
            SiegeTemplate t = SiegeDataParser.parseTemplate(e.getValue(), src);
            String expected = key.substring(TEMPLATES_PREFIX.length());
            if (!t.id().equals(expected)) {
                throw new SiegeDataException(src + ": id '" + t.id() + "' must match the file name");
            }
            templates.put(t.id(), t);
        }
        return SiegeDataParser.link(rules, enemies, templates);
    }

    private static JsonObject readJson(Path p) throws IOException {
        try (Reader r = Files.newBufferedReader(p, StandardCharsets.UTF_8)) {
            return SiegeDataParser.read(r, p.getFileName().toString());
        }
    }
}
