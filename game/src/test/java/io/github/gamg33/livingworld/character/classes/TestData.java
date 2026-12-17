package io.github.gamg33.livingworld.character.classes;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.function.UnaryOperator;

/** Loads the shipped data (tests run with the Gradle project dir, game/, as working directory). */
final class TestData {
    static final Path DATA = Path.of("src/main/resources/data/livingworld");
    private static ClassSystem cached;

    private TestData() {
    }

    static synchronized ClassSystem shipped() {
        if (cached == null) {
            try {
                cached = ClassSystemLoader.load(DATA);
            } catch (IOException e) {
                throw new UncheckedIOException(e);
            }
        }
        return cached;
    }

    static ClassState at(String classId, String specId, int level) {
        ClassRules rules = shipped().rules();
        return new ClassState(ClassState.SCHEMA, classId, specId, rules.totalXpFor(level), java.util.Map.of(), 0);
    }

    /** Copy of the shipped system with one ability of one class rewritten. */
    static ClassSystem withAbility(String classId, String abilityId, UnaryOperator<AbilityDef> edit) {
        ClassSystem s = shipped();
        List<ClassDef> classes = new ArrayList<>();
        for (ClassDef c : s.classes().values()) {
            if (!c.id().equals(classId)) {
                classes.add(c);
                continue;
            }
            List<AbilityDef> abilities = new ArrayList<>();
            for (AbilityDef a : c.abilities()) abilities.add(a.id().equals(abilityId) ? edit.apply(a) : a);
            classes.add(new ClassDef(c.schemaVersion(), c.id(), c.name(), c.playableSlice(), c.summary(), c.resource(),
                    c.attributes(), c.maxHealthBonus(), c.maxMana(), c.manaRegenMultiplier(), c.armorTraining(),
                    c.scrollSchools(), c.specializations(), abilities));
        }
        return new ClassSystem(s.rules(), s.catalog(), classes);
    }

    static AbilityDef copy(AbilityDef a, String ironsSpell, String resource, double cost, double cooldown,
                           java.util.Map<Axis, Integer> budget) {
        return new AbilityDef(a.id(), a.name(), a.slot(), a.unlockLevel(), a.specialization(),
                ironsSpell == null ? a.engine() : AbilityDef.ENGINE_IRONS, ironsSpell == null ? a.ironsSpell() : ironsSpell,
                a.status(), resource, cost, cooldown, a.concentration(), a.tags(), budget, a.description());
    }
}
