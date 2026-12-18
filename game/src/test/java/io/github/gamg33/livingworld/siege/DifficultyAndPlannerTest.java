package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.EnemyRole;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class DifficultyAndPlannerTest {
    private final SiegeDefinitions defs = SiegeFixtures.defs();

    @Test
    void budgetFollowsPlanFormula() {
        // base 12, tier 2 adds nothing, first victory none, one defender none
        assertEquals(12, DifficultyCalculator.snapshot(defs.rules(), 2, 0, 1).budget());
        // tier 4 (+10), 3 victories (+9), 3 defenders (+8)
        assertEquals(39, DifficultyCalculator.snapshot(defs.rules(), 4, 3, 3).budget());
        // victory bonus capped at +30
        assertEquals(42, DifficultyCalculator.snapshot(defs.rules(), 1, 50, 1).budget());
        var d = DifficultyCalculator.snapshot(defs.rules(), 2, 0, 1);
        assertEquals(16, d.waveBudget(2, 0), "+2 per wave after the first");
    }

    @Test
    void planIsDeterministicAndWithinBudget() {
        var t = defs.template("covenant_mvp").orElseThrow();
        var d = DifficultyCalculator.snapshot(defs.rules(), 3, 2, 4);
        List<List<String>> a = WavePlanner.plan(defs, t, d, 42);
        assertEquals(a, WavePlanner.plan(defs, t, d, 42));
        assertNotEquals(a, WavePlanner.plan(defs, t, d, 43));
        for (int i = 0; i < a.size(); i++) {
            int budget = d.waveBudget(i, t.waves().get(i).budgetBonus());
            int required = t.waves().get(i).required().stream()
                    .mapToInt(r -> defs.enemy(r.enemy()).cost() * r.count()).sum();
            assertTrue(WavePlanner.cost(defs, a.get(i)) <= Math.max(budget, required), "wave " + i);
            assertTrue(a.get(i).size() <= defs.rules().maxUnitsPerWave());
            assertFalse(a.get(i).isEmpty());
        }
    }

    @Test
    void commanderArrivesLastInFinalWave() {
        var t = defs.template("covenant_mvp").orElseThrow();
        for (long seed = 0; seed < 50; seed++) {
            var plan = WavePlanner.plan(defs, t, DifficultyCalculator.snapshot(defs.rules(), 3, 0, 2), seed);
            List<String> last = plan.get(plan.size() - 1);
            assertEquals(EnemyRole.COMMANDER, defs.enemy(last.get(last.size() - 1)).role());
            assertEquals(1, last.stream().filter(id -> defs.enemy(id).role() == EnemyRole.COMMANDER).count());
            assertTrue(plan.get(0).stream().noneMatch(id -> defs.enemy(id).role() == EnemyRole.COMMANDER));
        }
    }

    @Test
    void hugeBudgetIsBoundedByUnitCap() {
        var t = defs.template("covenant_mvp").orElseThrow();
        var d = new DifficultySnapshot(5, 99, 12, 5000, 2);
        WavePlanner.plan(defs, t, d, 1).forEach(w -> assertTrue(w.size() <= defs.rules().maxUnitsPerWave()));
    }
}
