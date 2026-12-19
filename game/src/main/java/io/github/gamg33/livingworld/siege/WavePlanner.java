package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.EnemyDef;
import io.github.gamg33.livingworld.siege.data.EnemyRole;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import io.github.gamg33.livingworld.siege.data.SiegeTemplate;
import io.github.gamg33.livingworld.siege.data.WaveDef;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Random;

/**
 * Turns a template + frozen difficulty into an exact, deterministic spawn list per wave. The same seed always
 * gives the same plan, so a plan can be previewed with {@code /livingworld siege plan} and reproduced in tests.
 */
public final class WavePlanner {
    private WavePlanner() {
    }

    public static List<List<String>> plan(SiegeDefinitions defs, SiegeTemplate t, DifficultySnapshot d, long seed) {
        List<List<String>> waves = new ArrayList<>();
        for (int i = 0; i < t.waves().size(); i++) {
            waves.add(planWave(defs, t.waves().get(i), d.waveBudget(i, t.waves().get(i).budgetBonus()),
                    defs.rules().maxUnitsPerWave(), new Random(seed * 31 + i)));
        }
        return waves;
    }

    static List<String> planWave(SiegeDefinitions defs, WaveDef w, int budget, int maxUnits, Random rng) {
        List<String> body = new ArrayList<>();
        List<String> last = new ArrayList<>();
        int remaining = budget;
        for (WaveDef.Required r : w.required()) {
            EnemyDef e = defs.enemy(r.enemy());
            for (int k = 0; k < r.count(); k++) {
                (e.role() == EnemyRole.COMMANDER ? last : body).add(e.id());
                remaining -= e.cost();
            }
        }
        while (body.size() + last.size() < maxUnits) {
            final int left = remaining;
            List<WaveDef.PoolEntry> affordable = w.pool().stream()
                    .filter(p -> defs.enemy(p.enemy()).cost() <= left).toList();
            if (affordable.isEmpty()) {
                break;
            }
            int total = affordable.stream().mapToInt(WaveDef.PoolEntry::weight).sum();
            int roll = rng.nextInt(total);
            WaveDef.PoolEntry pick = affordable.get(affordable.size() - 1);
            for (WaveDef.PoolEntry p : affordable) {
                roll -= p.weight();
                if (roll < 0) {
                    pick = p;
                    break;
                }
            }
            body.add(pick.enemy());
            remaining -= defs.enemy(pick.enemy()).cost();
        }
        Collections.shuffle(body, rng);
        body.addAll(last); // commanders arrive last so the wave has a clear climax
        return List.copyOf(body);
    }

    public static int cost(SiegeDefinitions defs, List<String> wave) {
        return wave.stream().mapToInt(id -> defs.enemy(id).cost()).sum();
    }
}
