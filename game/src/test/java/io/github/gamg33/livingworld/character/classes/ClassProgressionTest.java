package io.github.gamg33.livingworld.character.classes;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class ClassProgressionTest {
    private final ClassSystem sys = TestData.shipped();

    @Test
    void classIsPickedOnceAndMustExist() {
        var r = ClassProgression.selectClass(sys, ClassState.fresh(), "rogue");
        assertTrue(r.ok());
        assertEquals("rogue", r.state().classId());
        assertEquals("class.already_selected", ClassProgression.selectClass(sys, r.state(), "wizard").error());
        assertEquals("class.unknown", ClassProgression.selectClass(sys, ClassState.fresh(), "necromancer").error());
    }

    @Test
    void specializationNeedsLevelThreeAndAValidPath() {
        var st = ClassProgression.selectClass(sys, ClassState.fresh(), "fighter").state();
        assertEquals("spec.level_too_low", ClassProgression.chooseSpecialization(sys, st, "guardian").error());
        st = ClassProgression.addXp(st, sys.rules().totalXpFor(3)).state();
        assertEquals("spec.unknown", ClassProgression.chooseSpecialization(sys, st, "evoker").error());
        var chosen = ClassProgression.chooseSpecialization(sys, st, "guardian");
        assertTrue(chosen.ok());
        assertEquals("spec.already_chosen", ClassProgression.chooseSpecialization(sys, chosen.state(), "duelist").error());
    }

    @Test
    void xpMustBePositive() {
        assertFalse(ClassProgression.addXp(ClassState.fresh(), 0).ok());
        assertFalse(ClassProgression.addXp(ClassState.fresh(), -5).ok());
    }

    @Test
    void grantsAreIdempotentAndKeepTheHighestRank() {
        var st = ClassState.fresh();
        st = ClassProgression.grantSpell(sys, st, "irons_spellbooks:blizzard", 2).state();
        st = ClassProgression.grantSpell(sys, st, "irons_spellbooks:blizzard", 1).state();
        assertEquals(2, st.grantedSpells().get("irons_spellbooks:blizzard"));
        assertEquals("spell.denied", ClassProgression.grantSpell(sys, st, "irons_spellbooks:portal", 1).error());
        assertEquals("spell.bad_rank", ClassProgression.grantSpell(sys, st, "irons_spellbooks:counterspell", 2).error());
        assertEquals("spell.unknown", ClassProgression.grantSpell(sys, st, "irons_spellbooks:nope", 1).error());
    }

    @Test
    void respecKeepsXpAndGrantsAndOnlyTheFirstIsFree() {
        var st = ClassProgression.selectClass(sys, ClassState.fresh(), "cleric").state();
        st = ClassProgression.addXp(st, 5000).state();
        st = ClassProgression.grantSpell(sys, st, "irons_spellbooks:heal", 1).state();
        assertTrue(ClassProgression.nextRespecIsFree(st));
        var after = ClassProgression.respec(st).state();
        assertNull(after.classId());
        assertNull(after.specId());
        assertEquals(5000, after.totalXp());
        assertEquals(st.grantedSpells(), after.grantedSpells());
        assertFalse(ClassProgression.nextRespecIsFree(after));
    }
}
