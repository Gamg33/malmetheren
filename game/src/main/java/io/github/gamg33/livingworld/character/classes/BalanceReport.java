package io.github.gamg33.livingworld.character.classes;

import java.util.List;
import java.util.Locale;
import java.util.Map;

/** Renders the design-budget table for every build path, used for docs/balancing/CLASS_BUDGET_REPORT.md. */
public final class BalanceReport {
    private BalanceReport() {
    }

    public static String markdown(ClassSystem sys) {
        StringBuilder sb = new StringBuilder();
        ClassRules rules = sys.rules();
        int cap = rules.mvpLevelCap();
        sb.append("# Class budget report\n\n");
        sb.append("Generated from the class data by `BalanceReport` (Iron's catalog ")
                .append(sys.catalog().modVersion()).append("). Shares are of design budget points at level ")
                .append(cap).append(", not measured DPS. See docs/design/CLASS_SYSTEM.md.\n\n");
        sb.append("| Class | Path | Role | Offense | Defense | Support | Control | Mobility | Utility | Mana/s regen | Rotation mana/s |\n");
        sb.append("|---|---|---|---|---|---|---|---|---|---|---|\n");
        for (ClassDef c : sys.classes().values()) {
            for (SpecializationDef s : c.specializations()) {
                Map<Axis, Double> sh = sys.sharesAt(c, s.id(), cap);
                sb.append("| ").append(c.name()).append(c.playableSlice() ? " (MVP)" : "")
                        .append(" | ").append(s.name()).append(" | ").append(s.role());
                for (Axis ax : Axis.values()) {
                    sb.append(" | ").append(String.format(Locale.ROOT, "%.0f%%", sh.get(ax) * 100));
                }
                if (c.usesMana()) {
                    List<AbilityDef> kit = sys.unlocked(c, s.id(), cap);
                    sb.append(String.format(Locale.ROOT, " | %.1f | %.1f |", sys.combatManaRegen(c),
                            kit.stream().mapToDouble(AbilityDef::spendPerSecond).sum()));
                } else {
                    sb.append(" | - (").append(c.resource()).append(") | - |");
                }
                sb.append('\n');
            }
        }
        sb.append("\nXP to reach each level (curve ").append(String.format(Locale.ROOT, "%.0f x L^%.1f", rules.xpBase(),
                rules.xpExponent())).append("):\n\n| Level | XP from previous | Total |\n|---|---|---|\n");
        for (int l = 2; l <= cap; l++) {
            sb.append("| ").append(l).append(" | ").append(rules.xpToNext(l - 1)).append(" | ")
                    .append(rules.totalXpFor(l)).append(" |\n");
        }
        return sb.toString();
    }

    /** Player-facing kit reference for every class, used for docs/design/CLASS_KITS.md. */
    public static String kits(ClassSystem sys) {
        StringBuilder sb = new StringBuilder();
        sb.append("# Class kits\n\n");
        sb.append("Generated from `game/src/main/resources/data/livingworld/livingworld_classes/` by `BalanceReport`. ")
                .append("Edit the JSON, not this file. Engine `irons` reuses an Iron's Spells spell (cost, cooldown and ")
                .append("rank set by our class data); `livingworld` is our own ability, still to be built.\n");
        for (ClassDef c : sys.classes().values()) {
            sb.append("\n## ").append(c.name()).append(c.playableSlice() ? " (first playable slice)" : "").append("\n\n");
            sb.append(c.summary()).append("\n\n");
            sb.append("Resource: **").append(c.resource()).append("**");
            if (c.usesMana()) {
                sb.append(String.format(Locale.ROOT, " (pool %d, %.1f/s in combat)", c.maxMana(), sys.combatManaRegen(c)));
            }
            sb.append(". Attributes: ").append(String.join(", ", c.attributes()))
                    .append(". Armor: ").append(c.armorTraining())
                    .append(". Bonus health: ").append(c.maxHealthBonus()).append(".");
            if (!c.scrollSchools().isEmpty()) {
                sb.append(" Reads scrolls of: ").append(String.join(", ", c.scrollSchools())).append(".");
            }
            sb.append("\n\nSpecializations (level ").append(sys.rules().specializationLevel()).append("): ");
            List<String> specs = new java.util.ArrayList<>();
            for (SpecializationDef s : c.specializations()) {
                specs.add("**" + s.name() + "** (" + s.role() + "): " + s.description());
            }
            sb.append(String.join(" ", specs)).append("\n\n");
            sb.append("| Lvl | Ability | Path | Engine | Cost | Cooldown | Effect |\n|---|---|---|---|---|---|---|\n");
            for (AbilityDef a : c.abilities()) {
                String engine = a.isIrons() ? "irons `" + a.ironsSpell().replace("irons_spellbooks:", "") + "`" : "livingworld";
                String cost = a.isPassive() ? "passive" : (a.costAmount() == 0 ? "free"
                        : fmt(a.costAmount()) + " " + a.costResource());
                String cd = a.isPassive() || a.cooldownSeconds() == 0 ? "-" : fmt(a.cooldownSeconds()) + " s";
                String path = a.specialization() == null ? "base"
                        : c.specialization(a.specialization()).map(SpecializationDef::name).orElse(a.specialization());
                sb.append("| ").append(a.unlockLevel()).append(" | ").append(a.name())
                        .append(a.concentration() ? " (conc.)" : "").append(" | ").append(path).append(" | ")
                        .append(engine).append(" | ").append(cost).append(" | ").append(cd).append(" | ")
                        .append(a.description()).append(" |\n");
            }
        }
        return sb.toString();
    }

    private static String fmt(double v) {
        return v == Math.rint(v) ? String.valueOf((long) v) : String.format(Locale.ROOT, "%.1f", v);
    }
}
