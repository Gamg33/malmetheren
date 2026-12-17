package io.github.gamg33.livingworld.character.classes;

import java.util.Map;

/**
 * The class part of a player's persistent profile (stored later as a NeoForge player attachment).
 *
 * @param classId       null until the player picks a class at onboarding
 * @param specId        null until the specialization level
 * @param totalXp       adventure XP; level is derived, never stored, so curve changes can't desync it
 * @param grantedSpells extra Iron's spells earned through mastery (grimoires, trainers, boss trials) mapped to the
 *                      highest rank granted. Claims are idempotent: re-granting a lower rank changes nothing.
 * @param respecsUsed   how many respecs were spent; the first is free (onboarding trial)
 */
public record ClassState(int schemaVersion, String classId, String specId, long totalXp,
                         Map<String, Integer> grantedSpells, int respecsUsed) {
    public static final int SCHEMA = 1;

    public ClassState {
        grantedSpells = Map.copyOf(grantedSpells);
    }

    public static ClassState fresh() {
        return new ClassState(SCHEMA, null, null, 0, Map.of(), 0);
    }

    public int level(ClassRules rules) {
        return rules.levelFor(totalXp, rules.mvpLevelCap());
    }
}
