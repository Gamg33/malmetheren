package io.github.gamg33.livingworld.character.classes;

import java.util.ArrayList;
import java.util.EnumMap;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;
import java.util.regex.Pattern;

/**
 * Cross-reference and balance checks over a whole {@link ClassSystem}. Every rule here is described in
 * docs/design/CLASS_SYSTEM.md ("Balance rules the build enforces"). An empty result means the data may be loaded.
 */
public final class ClassValidator {
    private static final Pattern ID = Pattern.compile("[a-z][a-z0-9_]*");
    private static final Set<Slot> BASE_SLOTS = Set.of(Slot.PASSIVE, Slot.BASIC, Slot.CORE, Slot.UTILITY, Slot.SIGNATURE);
    private static final Set<Slot> SPEC_SLOTS = Set.of(Slot.SPEC, Slot.SPEC_ADV, Slot.CAPSTONE);

    private ClassValidator() {
    }

    public record Problem(String where, String message) {
        @Override
        public String toString() {
            return where + ": " + message;
        }
    }

    public static List<Problem> validate(ClassSystem system) {
        List<Problem> out = new ArrayList<>();
        ClassRules rules = system.rules();
        for (ClassDef c : system.classes().values()) {
            validateClass(system, c, out);
        }
        validateSpellSharing(system, out);
        if (rules.mvpLevelCap() > rules.levelCap()) {
            out.add(new Problem("rules", "mvp_level_cap exceeds level_cap"));
        }
        return out;
    }

    private static void validateClass(ClassSystem system, ClassDef c, List<Problem> out) {
        ClassRules rules = system.rules();
        String w = "class " + c.id();
        if (!ID.matcher(c.id()).matches()) out.add(new Problem(w, "id must match " + ID.pattern()));
        ClassRules.ResourceRule resource = rules.resources().get(c.resource());
        if (resource == null) {
            out.add(new Problem(w, "unknown resource '" + c.resource() + "'"));
        }
        if (c.usesMana() && c.maxMana() <= 0) out.add(new Problem(w, "mana class needs max_mana > 0"));
        if (!c.usesMana() && c.maxMana() != 0) {
            out.add(new Problem(w, "non-mana class must have max_mana 0 so Iron's mana can't be used as a side pool"));
        }
        if (c.specializations().size() != 2) out.add(new Problem(w, "needs exactly 2 specializations"));
        Set<String> specIds = new HashSet<>();
        for (SpecializationDef s : c.specializations()) {
            if (!specIds.add(s.id())) out.add(new Problem(w, "duplicate specialization " + s.id()));
            if (!rules.balance().roles().containsKey(s.role())) {
                out.add(new Problem(w + "/" + s.id(), "unknown role '" + s.role() + "'"));
            }
        }

        Set<String> abilityIds = new HashSet<>();
        Map<Slot, Integer> baseCount = new EnumMap<>(Slot.class);
        Map<String, Map<Slot, Integer>> specCount = new HashMap<>();
        for (AbilityDef a : c.abilities()) {
            String aw = w + "/" + a.id();
            if (!ID.matcher(a.id()).matches()) out.add(new Problem(aw, "id must match " + ID.pattern()));
            if (!abilityIds.add(a.id())) out.add(new Problem(aw, "duplicate ability id"));
            ClassRules.SlotRule slot = rules.slots().get(a.slot());
            if (a.unlockLevel() != slot.unlockLevel()) {
                out.add(new Problem(aw, "slot " + a.slot().key() + " unlocks at level " + slot.unlockLevel()
                        + ", not " + a.unlockLevel()));
            }
            if (a.budgetTotal() != slot.budget()) {
                out.add(new Problem(aw, "budget totals " + a.budgetTotal() + " but slot " + a.slot().key()
                        + " is worth exactly " + slot.budget()));
            }
            if (a.budget().values().stream().anyMatch(v -> v < 0)) out.add(new Problem(aw, "negative budget"));
            if (slot.specOnly()) {
                if (a.specialization() == null || !specIds.contains(a.specialization())) {
                    out.add(new Problem(aw, "slot " + a.slot().key() + " needs a valid specialization"));
                } else {
                    specCount.computeIfAbsent(a.specialization(), k -> new EnumMap<>(Slot.class))
                            .merge(a.slot(), 1, Integer::sum);
                }
            } else {
                if (a.specialization() != null) out.add(new Problem(aw, "base-kit slot must not name a specialization"));
                baseCount.merge(a.slot(), 1, Integer::sum);
            }
            validateEngine(system, c, a, aw, out);
            validateCost(rules, c, a, aw, out);
        }
        for (Slot s : BASE_SLOTS) {
            if (baseCount.getOrDefault(s, 0) != 1) out.add(new Problem(w, "base kit needs exactly one " + s.key()));
        }
        for (String spec : specIds) {
            for (Slot s : SPEC_SLOTS) {
                if (specCount.getOrDefault(spec, Map.of()).getOrDefault(s, 0) != 1) {
                    out.add(new Problem(w + "/" + spec, "needs exactly one " + s.key()));
                }
            }
        }
        validateMana(system, c, w, out);
        validateBalance(system, c, w, out);
    }

    private static void validateEngine(ClassSystem system, ClassDef c, AbilityDef a, String aw, List<Problem> out) {
        if (a.isIrons()) {
            if (a.ironsSpell() == null) {
                out.add(new Problem(aw, "engine irons needs irons_spell"));
                return;
            }
            if (system.catalog().get(a.ironsSpell()).isEmpty()) {
                out.add(new Problem(aw, "Iron's spell " + a.ironsSpell() + " not in catalog "
                        + system.catalog().modVersion()));
            }
            if (system.rules().castPolicy().deniedSpells().contains(a.ironsSpell())) {
                out.add(new Problem(aw, a.ironsSpell() + " is on the server deny list"));
            }
            if (a.isPassive()) out.add(new Problem(aw, "a passive cannot be an Iron's spell"));
        } else if (AbilityDef.ENGINE_LIVINGWORLD.equals(a.engine())) {
            if (a.ironsSpell() != null) out.add(new Problem(aw, "livingworld ability must not name irons_spell"));
        } else {
            out.add(new Problem(aw, "unknown engine '" + a.engine() + "'"));
        }
        boolean teleportSpell = a.ironsSpell() != null
                && system.rules().castPolicy().teleportSpells().contains(a.ironsSpell());
        if (teleportSpell && !a.tags().contains("teleport")) {
            out.add(new Problem(aw, "uses a teleport spell, so it must carry the 'teleport' tag"));
        }
    }

    private static void validateCost(ClassRules rules, ClassDef c, AbilityDef a, String aw, List<Problem> out) {
        if (a.isPassive()) {
            if (a.costResource() != null) out.add(new Problem(aw, "passives have no cost"));
            return;
        }
        if (a.costResource() == null) {
            out.add(new Problem(aw, "active ability needs a cost (amount may be 0)"));
            return;
        }
        if (!a.costResource().equals(c.resource())) {
            out.add(new Problem(aw, "costs " + a.costResource() + " but the class resource is " + c.resource()));
        }
        if (a.costAmount() < 0) out.add(new Problem(aw, "negative cost"));
        if (a.cooldownSeconds() < 0) out.add(new Problem(aw, "negative cooldown"));
        ClassRules.ResourceRule r = rules.resources().get(a.costResource());
        if (r != null && !r.isIrons() && a.costAmount() > r.max()) {
            out.add(new Problem(aw, "costs " + a.costAmount() + " " + a.costResource() + " but the pool holds "
                    + r.max()));
        }
        if (c.usesMana() && a.costAmount() > c.maxMana()) {
            out.add(new Problem(aw, "costs more mana than the class pool (" + c.maxMana() + ")"));
        }
    }

    /** Cantrip sustain and rotation pressure for mana classes. */
    private static void validateMana(ClassSystem system, ClassDef c, String w, List<Problem> out) {
        if (!c.usesMana()) return;
        ClassRules.ManaRules mana = system.rules().mana();
        double regen = system.combatManaRegen(c);
        for (AbilityDef a : c.abilities()) {
            if (a.slot() != Slot.BASIC) continue;
            double drain = a.spendPerSecond() - regen;
            if (drain > 0) {
                double seconds = c.maxMana() / drain;
                if (seconds < mana.cantripMinSustainSeconds()) {
                    out.add(new Problem(w + "/" + a.id(), String.format(java.util.Locale.ROOT,
                            "cantrip empties a full pool in %.0f s of spam (minimum %.0f s)",
                            seconds, mana.cantripMinSustainSeconds())));
                }
            }
        }
        for (SpecializationDef s : c.specializations()) {
            double spend = system.unlocked(c, s.id(), system.rules().mvpLevelCap()).stream()
                    .mapToDouble(AbilityDef::spendPerSecond).sum();
            if (spend < regen * mana.minRotationPressure()) {
                out.add(new Problem(w + "/" + s.id(), String.format(java.util.Locale.ROOT,
                        "pressing everything on cooldown costs %.1f mana/s, under %.1fx regen (%.1f/s): "
                                + "mana would never force a choice", spend, mana.minRotationPressure(), regen)));
            }
        }
    }

    private static void validateBalance(ClassSystem system, ClassDef c, String w, List<Problem> out) {
        ClassRules rules = system.rules();
        ClassRules.BalanceRules bal = rules.balance();
        int fullBudget = rules.slots().values().stream().mapToInt(ClassRules.SlotRule::budget).sum();
        for (SpecializationDef s : c.specializations()) {
            String pw = w + "/" + s.id();
            int total = system.budgetAt(c, s.id(), rules.mvpLevelCap()).values().stream()
                    .mapToInt(Integer::intValue).sum();
            if (total != fullBudget) {
                out.add(new Problem(pw, "path budget at level " + rules.mvpLevelCap() + " is " + total
                        + ", expected " + fullBudget));
            }
            for (int level : bal.milestoneLevels()) {
                Map<Axis, Double> sh = system.sharesAt(c, level >= rules.specializationLevel() ? s.id() : null, level);
                if (sh.get(Axis.OFFENSE) < bal.minOffenseShare() - 1e-9) {
                    out.add(new Problem(pw + "@L" + level, pct("offense", sh.get(Axis.OFFENSE))
                            + " is under the solo-viability floor " + pct("", bal.minOffenseShare())));
                }
                // Kits before the specialization level are only 2-3 abilities, so the caps start there.
                if (level < rules.specializationLevel()) continue;
                if (sh.get(Axis.DEFENSE) > bal.maxDefenseShare() + 1e-9) {
                    out.add(new Problem(pw + "@L" + level, pct("defense", sh.get(Axis.DEFENSE))
                            + " exceeds the anti-immortal-tank cap " + pct("", bal.maxDefenseShare())));
                }
                for (Map.Entry<Axis, Double> e : sh.entrySet()) {
                    if (e.getValue() > bal.maxAxisShare() + 1e-9) {
                        out.add(new Problem(pw + "@L" + level, pct(e.getKey().key(), e.getValue())
                                + " exceeds the single-axis cap " + pct("", bal.maxAxisShare())));
                    }
                }
            }
            Map<Axis, ClassRules.Band> bands = bal.roles().get(s.role());
            if (bands != null) {
                Map<Axis, Double> sh = system.sharesAt(c, s.id(), rules.mvpLevelCap());
                bands.forEach((ax, band) -> {
                    if (!band.contains(sh.get(ax))) {
                        out.add(new Problem(pw, "role " + s.role() + " wants " + ax.key() + " in "
                                + pct("", band.min()) + ".." + pct("", band.max()) + " but has "
                                + pct("", sh.get(ax))));
                    }
                });
            }
        }
    }

    /**
     * Iron's spell config (mana multiplier, cooldown) is global per spell, and Iron's checks mana before our gate
     * runs (ADR 0004). So a spell shared between classes must cost the same, a spell used with a non-mana resource
     * must not also be used with mana, signature/capstone spells are exclusive, and no spell is spread too thin.
     */
    private static void validateSpellSharing(ClassSystem system, List<Problem> out) {
        ClassRules.BalanceRules bal = system.rules().balance();
        Map<String, List<String[]>> uses = new TreeMap<>();
        Map<String, AbilityDef> first = new HashMap<>();
        for (ClassDef c : system.classes().values()) {
            for (AbilityDef a : c.abilities()) {
                if (a.ironsSpell() == null) continue;
                uses.computeIfAbsent(a.ironsSpell(), k -> new ArrayList<>()).add(new String[]{c.id(), a.id()});
                AbilityDef prev = first.putIfAbsent(a.ironsSpell(), a);
                if (prev != null && prev != a) {
                    boolean prevMana = "mana".equals(prev.costResource());
                    boolean mana = "mana".equals(a.costResource());
                    if (prevMana != mana) {
                        out.add(new Problem(c.id() + "/" + a.id(), a.ironsSpell()
                                + " is used with both mana and a non-mana resource"));
                    } else if (mana && prev.costAmount() != a.costAmount()) {
                        out.add(new Problem(c.id() + "/" + a.id(), a.ironsSpell() + " costs " + a.costAmount()
                                + " here but " + prev.costAmount() + " elsewhere; Iron's mana cost is per spell"));
                    }
                }
            }
        }
        for (Map.Entry<String, List<String[]>> e : uses.entrySet()) {
            Set<String> classes = new TreeSet<>();
            for (String[] u : e.getValue()) classes.add(u[0]);
            if (classes.size() > bal.maxClassesPerIronsSpell()) {
                out.add(new Problem(e.getKey(), "used by " + classes.size() + " classes " + classes
                        + " (max " + bal.maxClassesPerIronsSpell() + ")"));
            }
            if (e.getValue().size() > 1) {
                for (ClassDef c : system.classes().values()) {
                    for (AbilityDef a : c.abilities()) {
                        if (e.getKey().equals(a.ironsSpell()) && bal.exclusiveSlots().contains(a.slot())) {
                            out.add(new Problem(c.id() + "/" + a.id(), e.getKey() + " is a " + a.slot().key()
                                    + " and must not be used by any other ability"));
                        }
                    }
                }
            }
        }
    }

    private static String pct(String label, double share) {
        String v = String.format(java.util.Locale.ROOT, "%.0f%%", share * 100);
        return label.isEmpty() ? v : label + " " + v;
    }
}
