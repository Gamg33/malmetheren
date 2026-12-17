package io.github.gamg33.livingworld.character.classes;

import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Set;
import java.util.stream.Collectors;

import static org.junit.jupiter.api.Assertions.*;

class ShippedClassDataTest {
    private final ClassSystem sys = TestData.shipped();

    @Test
    void shippedDataPassesEveryRule() {
        var problems = ClassValidator.validate(sys);
        assertTrue(problems.isEmpty(), () -> "class data problems:\n" + problems.stream()
                .map(Object::toString).collect(Collectors.joining("\n")));
    }

    @Test
    void twelveClassesWithFourInTheFirstSlice() {
        assertEquals(12, sys.classes().size());
        Set<String> slice = sys.classes().values().stream().filter(ClassDef::playableSlice)
                .map(ClassDef::id).collect(Collectors.toSet());
        assertEquals(Set.of("fighter", "wizard", "cleric", "rogue"), slice);
    }

    @Test
    void everyPathHasTheSameBudgetAtEveryMilestone() {
        for (int level : sys.rules().balance().milestoneLevels()) {
            Integer expected = null;
            for (ClassDef c : sys.classes().values()) {
                for (SpecializationDef s : c.specializations()) {
                    int total = sys.budgetAt(c, level >= 3 ? s.id() : null, level).values().stream()
                            .mapToInt(Integer::intValue).sum();
                    if (expected == null) expected = total;
                    assertEquals(expected, total, c.id() + "/" + s.id() + " at level " + level);
                }
            }
        }
    }

    @Test
    void kitUnlocksFollowTheMilestones() {
        ClassDef fighter = sys.get("fighter").orElseThrow();
        assertEquals(3, sys.unlocked(fighter, null, 1).size());
        assertEquals(4, sys.unlocked(fighter, null, 2).size());
        assertEquals(4, sys.unlocked(fighter, null, 3).size(), "spec abilities need a chosen spec");
        assertEquals(5, sys.unlocked(fighter, "guardian", 3).size());
        assertEquals(8, sys.unlocked(fighter, "guardian", 10).size());
        assertTrue(sys.unlocked(fighter, "guardian", 10).stream().noneMatch(a -> "duelist".equals(a.specialization())));
    }

    @Test
    void ranksGrowEveryThreeLevelsAndRespectIronsMaxLevel() {
        ClassDef wizard = sys.get("wizard").orElseThrow();
        AbilityDef dart = wizard.ability("arcane_dart").orElseThrow();
        assertEquals(1, sys.rankAt(dart, 1));
        assertEquals(2, sys.rankAt(dart, 4));
        assertEquals(3, sys.rankAt(dart, 7));
        assertEquals(3, sys.rankAt(dart, 10), "capped by rules max_rank");
        AbilityDef counter = wizard.ability("counter_ward").orElseThrow();
        assertEquals(1, sys.rankAt(counter, 10), "counterspell has max level 1 in Iron's");
        assertEquals(0, sys.rankAt(wizard.ability("starfall").orElseThrow(), 9));
    }

    @Test
    void xpCurveReachesTheMvpCapInAboutElevenThousandXp() {
        ClassRules r = sys.rules();
        assertEquals(100, r.xpToNext(1));
        assertEquals(800, r.xpToNext(4));
        long toTen = r.totalXpFor(10);
        assertTrue(toTen > 10_000 && toTen < 12_000, "total " + toTen);
        assertEquals(10, r.levelFor(toTen, 10));
        assertEquals(9, r.levelFor(toTen - 1, 10));
        assertEquals(10, r.levelFor(Long.MAX_VALUE / 2, 10), "capped");
    }

    /**
     * The committed report must match the data. To regenerate after a data change run
     * {@code ./gradlew test -Dlivingworld.writeReport=true}.
     */
    @Test
    void committedBudgetReportIsCurrent() throws IOException {
        Path report = Path.of("../docs/balancing/CLASS_BUDGET_REPORT.md");
        if (Boolean.getBoolean("livingworld.writeReport")) Files.writeString(report, BalanceReport.markdown(sys));
        assertEquals(BalanceReport.markdown(sys), Files.readString(report),
                "docs/balancing/CLASS_BUDGET_REPORT.md is stale");
    }

    @Test
    void committedKitReferenceIsCurrent() throws IOException {
        Path kits = Path.of("../docs/design/CLASS_KITS.md");
        if (Boolean.getBoolean("livingworld.writeReport")) Files.writeString(kits, BalanceReport.kits(sys));
        assertEquals(BalanceReport.kits(sys), Files.readString(kits), "docs/design/CLASS_KITS.md is stale");
    }
}
