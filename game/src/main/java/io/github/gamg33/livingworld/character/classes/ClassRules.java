package io.github.gamg33.livingworld.character.classes;

import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/** Global class-system rules, loaded from data/livingworld/livingworld_class_rules/rules.json. */
public record ClassRules(
        int schemaVersion,
        int levelCap,
        int mvpLevelCap,
        double xpBase,
        double xpExponent,
        Map<Slot, SlotRule> slots,
        int specializationLevel,
        int rankStepLevels,
        int maxRank,
        Map<String, ResourceRule> resources,
        ManaRules mana,
        BalanceRules balance,
        CastPolicy castPolicy) {

    public ClassRules {
        EnumMap<Slot, SlotRule> copy = new EnumMap<>(Slot.class);
        copy.putAll(slots);
        slots = java.util.Collections.unmodifiableMap(copy);
        resources = Map.copyOf(resources);
    }

    public record SlotRule(int unlockLevel, int budget, boolean specOnly) {
    }

    /** max is ignored for mana, which Iron's owns. */
    public record ResourceRule(String engine, int max) {
        public boolean isIrons() {
            return "irons".equals(engine);
        }
    }

    public record ManaRules(double combatRegenFractionPerSecond,
                            double outOfCombatRegenFractionPerSecond,
                            double cantripMinSustainSeconds,
                            double minRotationPressure) {
    }

    /** Inclusive share range for one axis. */
    public record Band(double min, double max) {
        public boolean contains(double share) {
            return share >= min - 1e-9 && share <= max + 1e-9;
        }
    }

    public record BalanceRules(List<Integer> milestoneLevels,
                               double minOffenseShare,
                               double maxDefenseShare,
                               double maxAxisShare,
                               int maxClassesPerIronsSpell,
                               Set<Slot> exclusiveSlots,
                               Map<String, Map<Axis, Band>> roles) {
        public BalanceRules {
            milestoneLevels = List.copyOf(milestoneLevels);
            exclusiveSlots = Set.copyOf(exclusiveSlots);
            roles = Map.copyOf(roles);
        }
    }

    public enum ScrollPolicy { CLASS_KIT, CLASS_SCHOOLS, ANY }

    public record CastPolicy(ScrollPolicy scrolls,
                             boolean allowCommandCasts,
                             double grantedSpellManaMultiplier,
                             Set<String> deniedSpells,
                             Set<String> teleportSpells) {
        public CastPolicy {
            deniedSpells = Set.copyOf(deniedSpells);
            teleportSpells = Set.copyOf(teleportSpells);
        }
    }

    /** XP needed to go from {@code level} to {@code level + 1}. */
    public long xpToNext(int level) {
        if (level < 1) throw new IllegalArgumentException("level must be >= 1");
        return Math.round(xpBase * Math.pow(level, xpExponent));
    }

    /** Total XP needed to reach {@code level} from level 1. */
    public long totalXpFor(int level) {
        long total = 0;
        for (int l = 1; l < level; l++) total += xpToNext(l);
        return total;
    }

    /** Level reached with {@code totalXp}, capped at {@code cap}. */
    public int levelFor(long totalXp, int cap) {
        int level = 1;
        long remaining = totalXp;
        while (level < cap && remaining >= xpToNext(level)) {
            remaining -= xpToNext(level);
            level++;
        }
        return level;
    }
}
