package io.github.gamg33.livingworld.siege.data;

import java.util.List;

/**
 * One wave of a siege template.
 *
 * @param id           stable stage id, used in reward keys (never rename once live)
 * @param budgetBonus  extra threat points on top of the difficulty budget for this wave (may be negative)
 * @param timeoutTicks the wave always ends after this many ticks
 * @param required     units that are always included (e.g. the commander), regardless of budget
 * @param pool         weighted units the planner fills the remaining budget from
 */
public record WaveDef(String id, int budgetBonus, int timeoutTicks, List<Required> required, List<PoolEntry> pool) {
    public WaveDef {
        required = List.copyOf(required);
        pool = List.copyOf(pool);
    }

    public record Required(String enemy, int count) {
    }

    public record PoolEntry(String enemy, int weight) {
    }
}
