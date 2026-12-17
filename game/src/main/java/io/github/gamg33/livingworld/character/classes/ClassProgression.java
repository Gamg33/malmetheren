package io.github.gamg33.livingworld.character.classes;

import java.util.HashMap;
import java.util.Map;

/**
 * Server-side state transitions for a player's class. Every method validates its input and returns either a new
 * state or a reason key; it never mutates. Network handlers must call these, never set fields directly.
 */
public final class ClassProgression {
    private ClassProgression() {
    }

    public record Result(ClassState state, String error) {
        public boolean ok() {
            return error == null;
        }

        static Result ok(ClassState s) {
            return new Result(s, null);
        }

        static Result fail(ClassState s, String reason) {
            return new Result(s, reason);
        }
    }

    public static Result selectClass(ClassSystem sys, ClassState st, String classId) {
        if (st.classId() != null) return Result.fail(st, "class.already_selected");
        if (sys.get(classId).isEmpty()) return Result.fail(st, "class.unknown");
        return Result.ok(new ClassState(st.schemaVersion(), classId, null, st.totalXp(), st.grantedSpells(),
                st.respecsUsed()));
    }

    public static Result chooseSpecialization(ClassSystem sys, ClassState st, String specId) {
        if (st.classId() == null) return Result.fail(st, "class.none");
        if (st.specId() != null) return Result.fail(st, "spec.already_chosen");
        ClassDef c = sys.get(st.classId()).orElse(null);
        if (c == null) return Result.fail(st, "class.unknown");
        if (c.specialization(specId).isEmpty()) return Result.fail(st, "spec.unknown");
        if (st.level(sys.rules()) < sys.rules().specializationLevel()) return Result.fail(st, "spec.level_too_low");
        return Result.ok(new ClassState(st.schemaVersion(), st.classId(), specId, st.totalXp(), st.grantedSpells(),
                st.respecsUsed()));
    }

    /** Adds XP; amounts must be positive. XP keeps accruing past the MVP cap so raising the cap later is fair. */
    public static Result addXp(ClassState st, long amount) {
        if (amount <= 0) return Result.fail(st, "xp.non_positive");
        long total = Math.addExact(st.totalXp(), amount);
        return Result.ok(new ClassState(st.schemaVersion(), st.classId(), st.specId(), total, st.grantedSpells(),
                st.respecsUsed()));
    }

    /** Idempotent mastery grant: keeps the highest rank ever granted for a spell. */
    public static Result grantSpell(ClassSystem sys, ClassState st, String ironsSpellId, int rank) {
        var info = sys.catalog().get(ironsSpellId);
        if (info.isEmpty()) return Result.fail(st, "spell.unknown");
        if (sys.rules().castPolicy().deniedSpells().contains(ironsSpellId)) return Result.fail(st, "spell.denied");
        if (rank < 1 || rank > Math.min(info.get().maxLevel(), sys.rules().maxRank())) {
            return Result.fail(st, "spell.bad_rank");
        }
        Map<String, Integer> g = new HashMap<>(st.grantedSpells());
        g.merge(ironsSpellId, rank, Math::max);
        return Result.ok(new ClassState(st.schemaVersion(), st.classId(), st.specId(), st.totalXp(), g,
                st.respecsUsed()));
    }

    /**
     * Respec clears class and specialization so the player can pick again. XP and mastery grants are kept: the
     * plan forbids resetting persistent player progress. The first respec is the free onboarding trial.
     */
    public static Result respec(ClassState st) {
        if (st.classId() == null) return Result.fail(st, "class.none");
        return Result.ok(new ClassState(st.schemaVersion(), null, null, st.totalXp(), st.grantedSpells(),
                st.respecsUsed() + 1));
    }

    public static boolean nextRespecIsFree(ClassState st) {
        return st.respecsUsed() == 0;
    }
}
