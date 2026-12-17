package io.github.gamg33.livingworld.character.classes;

/**
 * Upstream default values of one Iron's Spells spell, extracted from its source (see the catalog file's "source").
 * Used to validate references and to derive Iron's spell-config multipliers. Not authoritative at runtime:
 * the adapter must re-check against the live Iron's registry.
 */
public record IronsSpellInfo(
        String id,
        String school,
        int maxLevel,
        double cooldownSeconds,
        String minRarity,
        int baseMana,
        int manaPerLevel,
        int castTimeTicks) {

    /** Iron's own mana cost formula before multipliers: base + perLevel * (level - 1). */
    public int defaultManaCost(int level) {
        return baseMana + manaPerLevel * (level - 1);
    }
}
