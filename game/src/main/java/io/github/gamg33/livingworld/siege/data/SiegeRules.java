package io.github.gamg33.livingworld.siege.data;

/**
 * Global siege tuning. All wall-clock values are hours (persisted as epoch millis); all in-event timers are
 * server ticks.
 */
public record SiegeRules(
        int schemaVersion,
        String defaultTemplate,
        // cadence (wall clock)
        int minPreparationHours,
        int intervalHours,
        int abortRetryHours,
        // launch conditions
        int minOnlineDefenders,
        double readyFraction,
        int maxConcurrentSieges,
        // in-event timers (ticks)
        int preparationTicks,
        int intermissionTicks,
        int abandonGraceTicks,
        // load limits
        int maxActiveUnits,
        int maxUnitsPerWave,
        int maxSpawnFailures,
        // difficulty budget
        int baseBudget,
        int perTierAboveTwo,
        int perVictory,
        int victoryBonusCap,
        int perExtraDefender,
        int perWaveAfterFirst,
        // failure consequence
        int wardDisabledHours) {
}
