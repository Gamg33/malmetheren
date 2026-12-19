package io.github.gamg33.livingworld.siege;

/**
 * Difficulty inputs frozen at launch. Later logins/logouts or tier changes do not alter a running siege.
 *
 * @param budget          threat points for wave 1 before the per-wave bonus
 * @param perWave         extra points per wave after the first
 */
public record DifficultySnapshot(int tier, int victories, int defenders, int budget, int perWave) {
    public int waveBudget(int waveIndex, int waveBonus) {
        return Math.max(0, budget + perWave * waveIndex + waveBonus);
    }
}
