package io.github.gamg33.livingworld.character.classes;

import org.junit.jupiter.api.Test;

import java.util.Map;

import static io.github.gamg33.livingworld.character.classes.CastSourceKind.*;
import static org.junit.jupiter.api.Assertions.*;

class CastGateTest {
    private final ClassSystem sys = TestData.shipped();
    private static final CastGate.Context OPEN = CastGate.Context.OPEN;

    private CastGate.Decision cast(ClassState st, String spell, CastSourceKind src, int rank) {
        return CastGate.decide(sys, st, "irons_spellbooks:" + spell, src, rank, OPEN);
    }

    @Test
    void kitSpellUsesClassCostCooldownAndRankCap() {
        var d = cast(TestData.at("wizard", null, 1), "magic_missile", SPELLBOOK, 10);
        assertTrue(d.allowed());
        assertEquals(1, d.rank(), "rank capped at level 1");
        assertEquals("mana", d.costResource());
        assertEquals(5, d.costAmount());
        assertEquals(1, d.cooldownSeconds());
        assertEquals("arcane_dart", d.abilityId());
        assertEquals(3, cast(TestData.at("wizard", null, 10), "magic_missile", SPELLBOOK, 10).rank());
    }

    @Test
    void lockedUntilUnlockLevel() {
        assertEquals("cast.not_unlocked", cast(TestData.at("wizard", null, 4), "chain_lightning", SPELLBOOK, 1).reason());
        assertTrue(cast(TestData.at("wizard", null, 5), "chain_lightning", SPELLBOOK, 1).allowed());
    }

    @Test
    void specSpellsNeedThatSpec() {
        assertFalse(cast(TestData.at("wizard", "controller", 10), "fireball", SPELLBOOK, 1).allowed());
        assertTrue(cast(TestData.at("wizard", "evoker", 10), "fireball", SPELLBOOK, 1).allowed());
    }

    @Test
    void otherClassesSpellsAreDenied() {
        var d = cast(TestData.at("wizard", "evoker", 10), "healing_circle", SPELLBOOK, 1);
        assertFalse(d.allowed());
        assertEquals("cast.not_class_spell", d.reason());
        assertTrue(cast(TestData.at("cleric", "dawn", 10), "healing_circle", SWORD, 1).allowed());
    }

    @Test
    void martialClassSpendsItsOwnResourceOnIronsSpells() {
        var d = cast(TestData.at("fighter", "duelist", 10), "echoing_strikes", SPELLBOOK, 1);
        assertTrue(d.allowed());
        assertEquals("resolve", d.costResource());
        assertEquals(80, d.costAmount());
    }

    @Test
    void noClassAndUnknownSourceFailClosed() {
        assertEquals("cast.no_class", cast(ClassState.fresh(), "magic_missile", SPELLBOOK, 1).reason());
        assertEquals("cast.unknown_source", cast(TestData.at("wizard", null, 5), "magic_missile", NONE, 1).reason());
        assertEquals("cast.unknown_spell", cast(TestData.at("wizard", null, 5), "nope", SPELLBOOK, 1).reason());
        assertEquals("cast.bad_rank", cast(TestData.at("wizard", null, 5), "magic_missile", SPELLBOOK, 0).reason());
    }

    @Test
    void mobsAndCommandsPassThrough() {
        assertTrue(cast(ClassState.fresh(), "fireball", MOB, 3).allowed());
        assertTrue(cast(ClassState.fresh(), "fireball", COMMAND, 3).allowed());
    }

    @Test
    void deniedSpellsAreBlockedForEveryone() {
        assertEquals("cast.spell_denied", cast(TestData.at("cleric", "dawn", 10), "angel_wing", SCROLL, 1).reason());
    }

    @Test
    void teleportBlockedInRestrictedAreas() {
        var d = CastGate.decide(sys, TestData.at("wizard", null, 5), "irons_spellbooks:teleport", SPELLBOOK, 1,
                new CastGate.Context(true));
        assertEquals("cast.teleport_restricted", d.reason());
        assertTrue(cast(TestData.at("wizard", null, 5), "teleport", SPELLBOOK, 1).allowed());
    }

    @Test
    void scrollsFollowClassSchools() {
        // Wizard reads ice scrolls (school in its list) for free; Fighter has no scroll schools.
        var wiz = cast(TestData.at("wizard", null, 1), "blizzard", SCROLL, 5);
        assertTrue(wiz.allowed());
        assertNull(wiz.costResource());
        assertEquals(3, wiz.rank(), "scroll rank capped at max_rank");
        assertEquals("cast.scroll_wrong_class", cast(TestData.at("fighter", null, 10), "blizzard", SCROLL, 1).reason());
    }

    @Test
    void masteryGrantsLetCastersUseExtraSpellsAtASurcharge() {
        var base = TestData.at("wizard", "evoker", 10);
        var st = new ClassState(base.schemaVersion(), base.classId(), base.specId(), base.totalXp(),
                Map.of("irons_spellbooks:blizzard", 2), 0);
        var d = cast(st, "blizzard", SPELLBOOK, 5);
        assertTrue(d.allowed());
        assertEquals(2, d.rank());
        assertEquals((40 + 10) * 1.25, d.costAmount(), 1e-9);
        assertEquals(-1, d.cooldownSeconds());
        // Martial classes cannot use mana grants.
        var f = TestData.at("fighter", "guardian", 10);
        var fs = new ClassState(f.schemaVersion(), f.classId(), f.specId(), f.totalXp(), Map.of("irons_spellbooks:blizzard", 2), 0);
        assertFalse(cast(fs, "blizzard", SPELLBOOK, 1).allowed());
    }
}
