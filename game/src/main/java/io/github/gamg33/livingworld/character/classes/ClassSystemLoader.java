package io.github.gamg33.livingworld.character.classes;

import java.io.IOException;
import java.io.Reader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;

/**
 * Loads the class system from a data directory laid out like the mod's resources
 * ({@code <root>/livingworld_classes/*.json}, {@code livingworld_class_rules/rules.json},
 * {@code livingworld_irons_catalog/spells.json}). Used by tests and offline tools; the in-game reload listener
 * will feed the same parser from the resource manager.
 */
public final class ClassSystemLoader {
    public static final String CLASSES_DIR = "livingworld_classes";
    public static final String RULES_FILE = "livingworld_class_rules/rules.json";
    public static final String CATALOG_FILE = "livingworld_irons_catalog/spells.json";

    private ClassSystemLoader() {
    }

    public static ClassSystem load(Path namespaceRoot) throws IOException {
        ClassRules rules = ClassDataParser.parseRules(readJson(namespaceRoot.resolve(RULES_FILE)), RULES_FILE);
        IronsSpellCatalog catalog = ClassDataParser.parseCatalog(readJson(namespaceRoot.resolve(CATALOG_FILE)),
                CATALOG_FILE);
        List<ClassDef> classes = new ArrayList<>();
        try (Stream<Path> files = Files.list(namespaceRoot.resolve(CLASSES_DIR))) {
            for (Path p : files.filter(f -> f.toString().endsWith(".json")).sorted().toList()) {
                String name = CLASSES_DIR + "/" + p.getFileName();
                ClassDef c = ClassDataParser.parseClass(readJson(p), name);
                String expected = p.getFileName().toString().replace(".json", "");
                if (!c.id().equals(expected)) {
                    throw new ClassDataException(name + ": id '" + c.id() + "' must match the file name");
                }
                classes.add(c);
            }
        }
        return new ClassSystem(rules, catalog, classes);
    }

    private static com.google.gson.JsonObject readJson(Path p) throws IOException {
        try (Reader r = Files.newBufferedReader(p, StandardCharsets.UTF_8)) {
            return ClassDataParser.read(r, p.getFileName().toString());
        }
    }
}
