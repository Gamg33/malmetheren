package io.github.gamg33.livingworld.siege;

/**
 * Siege lifecycle for one settlement:
 * DORMANT → ARMED → WARNING → PREPARATION → ACTIVE_WAVE ⇄ INTERMISSION → RESOLUTION → COOLDOWN → WARNING.
 */
public enum SiegeState {
    /** No covenant. Nothing will ever start. */
    DORMANT,
    /** Covenant accepted; first preparation window (wall clock) is running. */
    ARMED,
    /** Due. Waits, without escalating, until enough members are online and ready. */
    WARNING,
    /** Launch accepted, difficulty frozen; short in-game countdown before wave 1. */
    PREPARATION,
    ACTIVE_WAVE,
    INTERMISSION,
    /** Outcome decided; rewards and consequences are being written. Transient. */
    RESOLUTION,
    /** Wall-clock pause until the next siege becomes due. */
    COOLDOWN;

    /** States in which the covenant may not be suspended and data must not be hot-swapped. */
    public boolean inEvent() {
        return this == PREPARATION || this == ACTIVE_WAVE || this == INTERMISSION || this == RESOLUTION;
    }

    public boolean fighting() {
        return this == ACTIVE_WAVE || this == INTERMISSION;
    }
}
