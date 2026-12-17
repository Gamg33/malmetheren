package io.github.gamg33.livingworld.character.classes;

import java.util.List;
import java.util.Optional;

/**
 * A playable class, loaded from data/livingworld/livingworld_classes/&lt;id&gt;.json.
 *
 * @param maxMana            Iron's max mana for this class (0 for martial classes)
 * @param manaRegenMultiplier multiplier on the global mana regeneration (Warlock pact magic = 2.0)
 * @param scrollSchools      Iron's schools whose scrolls this class may read under the class_schools policy
 */
public record ClassDef(
        int schemaVersion,
        String id,
        String name,
        boolean playableSlice,
        String summary,
        String resource,
        List<String> attributes,
        int maxHealthBonus,
        int maxMana,
        double manaRegenMultiplier,
        String armorTraining,
        List<String> scrollSchools,
        List<SpecializationDef> specializations,
        List<AbilityDef> abilities) {

    public ClassDef {
        attributes = List.copyOf(attributes);
        scrollSchools = List.copyOf(scrollSchools);
        specializations = List.copyOf(specializations);
        abilities = List.copyOf(abilities);
    }

    public Optional<SpecializationDef> specialization(String specId) {
        return specializations.stream().filter(s -> s.id().equals(specId)).findFirst();
    }

    public Optional<AbilityDef> ability(String abilityId) {
        return abilities.stream().filter(a -> a.id().equals(abilityId)).findFirst();
    }

    public boolean usesMana() {
        return "mana".equals(resource);
    }
}
