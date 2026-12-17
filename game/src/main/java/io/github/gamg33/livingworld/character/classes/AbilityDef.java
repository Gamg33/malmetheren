package io.github.gamg33.livingworld.character.classes;

import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

/**
 * One ability in a class kit.
 *
 * @param engine        "irons" when the effect is an Iron's Spells spell, "livingworld" when it is our own code
 * @param ironsSpell    Iron's spell id (namespaced) when engine is irons, else null
 * @param costResource  resource spent (mana, resolve, combo, rage, ki, focus); null for passives
 * @param costAmount    design cost at rank 1. For mana this is enforced through Iron's spell config (ADR 0004)
 * @param specialization null when the ability belongs to the base kit
 */
public record AbilityDef(
        String id,
        String name,
        Slot slot,
        int unlockLevel,
        String specialization,
        String engine,
        String ironsSpell,
        String status,
        String costResource,
        double costAmount,
        double cooldownSeconds,
        boolean concentration,
        List<String> tags,
        Map<Axis, Integer> budget,
        String description) {

    public static final String ENGINE_IRONS = "irons";
    public static final String ENGINE_LIVINGWORLD = "livingworld";

    public AbilityDef {
        tags = List.copyOf(tags);
        EnumMap<Axis, Integer> copy = new EnumMap<>(Axis.class);
        copy.putAll(budget);
        budget = java.util.Collections.unmodifiableMap(copy);
    }

    public boolean isPassive() {
        return slot == Slot.PASSIVE;
    }

    public boolean isIrons() {
        return ENGINE_IRONS.equals(engine);
    }

    public Optional<String> ironsSpellId() {
        return Optional.ofNullable(ironsSpell);
    }

    public int budgetTotal() {
        return budget.values().stream().mapToInt(Integer::intValue).sum();
    }

    /** Sustained spend rate if cast on cooldown, in resource per second. Zero for free or passive abilities. */
    public double spendPerSecond() {
        if (isPassive() || costAmount <= 0 || cooldownSeconds <= 0) return 0;
        return costAmount / cooldownSeconds;
    }

    public boolean availableTo(String specId) {
        return specialization == null || specialization.equals(specId);
    }
}
