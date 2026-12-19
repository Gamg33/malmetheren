package io.github.gamg33.livingworld.siege;

public enum SiegeOutcome {
    VICTORY,
    DEFEAT,
    /** Ended without a winner (restart, defenders left, spawn failure, admin). No penalty, no victory credit. */
    ABORTED
}
