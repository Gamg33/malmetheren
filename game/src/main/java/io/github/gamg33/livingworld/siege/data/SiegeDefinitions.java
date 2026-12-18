package io.github.gamg33.livingworld.siege.data;

import java.util.Map;
import java.util.Optional;

/** Validated, immutable set of siege definitions. Swapped atomically on reload; never edited in place. */
public record SiegeDefinitions(SiegeRules rules, Map<String, EnemyDef> enemies, Map<String, SiegeTemplate> templates) {
    public SiegeDefinitions {
        enemies = Map.copyOf(enemies);
        templates = Map.copyOf(templates);
    }

    public Optional<SiegeTemplate> template(String id) {
        return Optional.ofNullable(templates.get(id));
    }

    public EnemyDef enemy(String id) {
        EnemyDef e = enemies.get(id);
        if (e == null) {
            throw new SiegeDataException("unknown enemy '" + id + "'");
        }
        return e;
    }
}
