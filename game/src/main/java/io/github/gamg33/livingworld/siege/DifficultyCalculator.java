package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.SiegeRules;

/** Master plan section 7 budget: base + tier above 2 + capped victories + extra defenders (+ per wave). */
public final class DifficultyCalculator {
    private DifficultyCalculator() {
    }

    public static DifficultySnapshot snapshot(SiegeRules r, int tier, int victories, int defenders) {
        int tierPart = Math.max(0, tier - 2) * r.perTierAboveTwo();
        int victoryPart = Math.min(r.victoryBonusCap(), Math.max(0, victories) * r.perVictory());
        int defenderPart = Math.max(0, defenders - 1) * r.perExtraDefender();
        int budget = r.baseBudget() + tierPart + victoryPart + defenderPart;
        return new DifficultySnapshot(tier, victories, defenders, budget, r.perWaveAfterFirst());
    }
}
