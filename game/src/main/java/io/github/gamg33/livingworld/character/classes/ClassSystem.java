package io.github.gamg33.livingworld.character.classes;

import java.util.ArrayList;
import java.util.Collections;
import java.util.EnumMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

/**
 * Immutable, validated snapshot of every class definition plus the rules and Iron's catalog they were checked
 * against. A reload builds a new snapshot and swaps it in only if {@link ClassValidator} reports no errors.
 */
public final class ClassSystem {
    private final ClassRules rules;
    private final IronsSpellCatalog catalog;
    private final Map<String, ClassDef> classes;

    public ClassSystem(ClassRules rules, IronsSpellCatalog catalog, List<ClassDef> classes) {
        this.rules = rules;
        this.catalog = catalog;
        Map<String, ClassDef> m = new LinkedHashMap<>();
        for (ClassDef c : classes) m.put(c.id(), c);
        this.classes = Collections.unmodifiableMap(m);
    }

    public ClassRules rules() {
        return rules;
    }

    public IronsSpellCatalog catalog() {
        return catalog;
    }

    public Map<String, ClassDef> classes() {
        return classes;
    }

    public Optional<ClassDef> get(String classId) {
        return Optional.ofNullable(classes.get(classId));
    }

    /** Abilities a character of this class, specialization (may be null) and level has unlocked, in kit order. */
    public List<AbilityDef> unlocked(ClassDef c, String specId, int level) {
        List<AbilityDef> out = new ArrayList<>();
        for (AbilityDef a : c.abilities()) {
            if (a.unlockLevel() <= level && a.availableTo(specId)
                    && (a.specialization() == null || specId != null)) {
                out.add(a);
            }
        }
        return out;
    }

    /**
     * Rank (Iron's spell level) of an ability at a character level: 1 at unlock, +1 every {@code step_levels},
     * capped by the rules' max rank and, for Iron's spells, the spell's max level. 0 if not yet unlocked.
     */
    public int rankAt(AbilityDef a, int level) {
        if (level < a.unlockLevel()) return 0;
        int rank = 1 + (level - a.unlockLevel()) / rules.rankStepLevels();
        int cap = rules.maxRank();
        if (a.isIrons()) {
            cap = Math.min(cap, catalog.get(a.ironsSpell()).map(IronsSpellInfo::maxLevel).orElse(1));
        }
        return Math.min(rank, cap);
    }

    /** Budget points per axis for a build path at a level. */
    public Map<Axis, Integer> budgetAt(ClassDef c, String specId, int level) {
        Map<Axis, Integer> total = new EnumMap<>(Axis.class);
        for (Axis ax : Axis.values()) total.put(ax, 0);
        for (AbilityDef a : unlocked(c, specId, level)) {
            a.budget().forEach((ax, v) -> total.merge(ax, v, Integer::sum));
        }
        return total;
    }

    /** Share (0..1) of the path's budget on each axis at a level. */
    public Map<Axis, Double> sharesAt(ClassDef c, String specId, int level) {
        Map<Axis, Integer> b = budgetAt(c, specId, level);
        int sum = b.values().stream().mapToInt(Integer::intValue).sum();
        Map<Axis, Double> out = new EnumMap<>(Axis.class);
        b.forEach((ax, v) -> out.put(ax, sum == 0 ? 0.0 : (double) v / sum));
        return out;
    }

    /** Mana regenerated per second in combat by a class (design value; Iron's applies it, see ADR 0004). */
    public double combatManaRegen(ClassDef c) {
        return c.maxMana() * rules.mana().combatRegenFractionPerSecond() * c.manaRegenMultiplier();
    }
}
