package io.github.gamg33.livingworld.siege.data;

import java.util.List;

/**
 * A complete siege: its waves in order, core HP and rewards. Frozen into the siege record at launch so a data
 * reload never changes an event that is already running.
 */
public record SiegeTemplate(String id, int coreHp, List<WaveDef> waves, RewardPolicy rewards) {
    public SiegeTemplate {
        waves = List.copyOf(waves);
    }
}
