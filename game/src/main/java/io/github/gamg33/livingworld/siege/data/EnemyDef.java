package io.github.gamg33.livingworld.siege.data;

import java.util.Set;

/**
 * One siege enemy archetype.
 *
 * @param id                  stable id, e.g. {@code raider_infantry}
 * @param role                composition role
 * @param cost                threat points this unit consumes from a wave budget (1, 2, 4 or 8)
 * @param entity              entity type id the server adapter spawns as the body, e.g. {@code minecraft:pillager}
 * @param flying              flying units may only target {@link TargetKind#WARD} and {@link TargetKind#TOWER}
 * @param targets             objective kinds this unit may damage
 * @param objectiveDamage     maximum virtual HP removed from an objective per accepted hit
 * @param attackCooldownTicks minimum ticks between accepted objective hits from one unit
 */
public record EnemyDef(String id, EnemyRole role, int cost, String entity, boolean flying, Set<TargetKind> targets,
                       int objectiveDamage, int attackCooldownTicks) {
    public static final Set<Integer> ALLOWED_COSTS = Set.of(1, 2, 4, 8);

    public EnemyDef {
        targets = Set.copyOf(targets);
    }
}
