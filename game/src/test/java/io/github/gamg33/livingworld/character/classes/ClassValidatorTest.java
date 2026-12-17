package io.github.gamg33.livingworld.character.classes;

import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class ClassValidatorTest {
    private static boolean mentions(List<ClassValidator.Problem> problems, String text) {
        return problems.stream().anyMatch(p -> p.toString().contains(text));
    }

    @Test
    void abilityBudgetMustMatchItsSlot() {
        var sys = TestData.withAbility("wizard", "arcane_dart",
                a -> TestData.copy(a, null, a.costResource(), a.costAmount(), a.cooldownSeconds(), Map.of(Axis.OFFENSE, 5)));
        assertTrue(mentions(ClassValidator.validate(sys), "is worth exactly 2"));
    }

    @Test
    void expensiveCantripIsRejected() {
        var sys = TestData.withAbility("wizard", "arcane_dart",
                a -> TestData.copy(a, null, "mana", 12, 1, a.budget()));
        assertTrue(mentions(ClassValidator.validate(sys), "cantrip empties a full pool"));
    }

    @Test
    void sharedIronsSpellMustCostTheSameEverywhere() {
        var sys = TestData.withAbility("paladin", "lay_on_hands",
                a -> TestData.copy(a, null, "mana", 35, a.cooldownSeconds(), a.budget()));
        assertTrue(mentions(ClassValidator.validate(sys), "Iron's mana cost is per spell"));
    }

    @Test
    void ironsSpellCannotMixManaAndMartialResources() {
        var sys = TestData.withAbility("fighter", "sweeping_strike",
                a -> TestData.copy(a, "irons_spellbooks:blessing_of_life", "resolve", 0, 4, a.budget()));
        assertTrue(mentions(ClassValidator.validate(sys), "both mana and a non-mana resource"));
    }

    @Test
    void signatureSpellsAreExclusive() {
        var sys = TestData.withAbility("sorcerer", "scorch",
                a -> TestData.copy(a, "irons_spellbooks:chain_lightning", "mana", 30, 12, a.budget()));
        assertTrue(mentions(ClassValidator.validate(sys), "must not be used by any other ability"));
    }

    @Test
    void deniedAndUnknownSpellsAreRejected() {
        var denied = TestData.withAbility("cleric", "ward_circle",
                a -> TestData.copy(a, "irons_spellbooks:angel_wing", "mana", 40, 25, a.budget()));
        assertTrue(mentions(ClassValidator.validate(denied), "deny list"));
        var unknown = TestData.withAbility("cleric", "ward_circle",
                a -> TestData.copy(a, "irons_spellbooks:does_not_exist", "mana", 40, 25, a.budget()));
        assertTrue(mentions(ClassValidator.validate(unknown), "not in catalog"));
    }

    @Test
    void teleportSpellsMustBeTagged() {
        var sys = TestData.withAbility("wizard", "blink", a -> new AbilityDef(a.id(), a.name(), a.slot(),
                a.unlockLevel(), a.specialization(), a.engine(), a.ironsSpell(), a.status(), a.costResource(),
                a.costAmount(), a.cooldownSeconds(), a.concentration(), List.of(), a.budget(), a.description()));
        assertTrue(mentions(ClassValidator.validate(sys), "'teleport' tag"));
    }

    @Test
    void defensiveOverloadBreaksTheImmortalTankCap() {
        var sys = TestData.withAbility("fighter", "last_bastion",
                a -> TestData.copy(a, null, a.costResource(), a.costAmount(), a.cooldownSeconds(), Map.of(Axis.DEFENSE, 8)));
        assertTrue(mentions(ClassValidator.validate(sys), "anti-immortal-tank cap"));
    }

    @Test
    void martialCostCannotExceedThePool() {
        var sys = TestData.withAbility("monk", "stunning_palm",
                a -> TestData.copy(a, null, "ki", 9, a.cooldownSeconds(), a.budget()));
        assertTrue(mentions(ClassValidator.validate(sys), "but the pool holds 4"));
    }

    @Test
    void costMustUseTheClassResource() {
        var sys = TestData.withAbility("rogue", "quick_cut",
                a -> TestData.copy(a, null, "mana", 0, a.cooldownSeconds(), a.budget()));
        assertTrue(mentions(ClassValidator.validate(sys), "but the class resource is combo"));
    }
}
