package io.github.gamg33.livingworld.character.classes;

import java.util.Optional;

/**
 * Decides whether a player may cast an Iron's spell, at what rank, and what it costs. Pure logic; the Iron's
 * adapter (P0-03) calls it from {@code SpellPreCastEvent} (cancel when denied), {@code SpellOnCastEvent}
 * (apply rank and mana cost) and {@code SpellCooldownAddedEvent.Pre} (apply cooldown). See ADR 0004.
 * Fails closed: unknown sources, unknown classes and unknown spells are denied.
 */
public final class CastGate {
    private CastGate() {
    }

    /** Server-side facts about where the caster stands, supplied by the adapter. */
    public record Context(boolean teleportRestricted) {
        public static final Context OPEN = new Context(false);
    }

    /**
     * @param costResource resource the class pays ("mana" or a martial resource); null when the cast is free
     *                     (scrolls, commands)
     * @param cooldownSeconds cooldown to apply, or -1 to leave Iron's default
     */
    public record Decision(boolean allowed, String reason, int rank, String costResource, double costAmount,
                           double cooldownSeconds, String abilityId) {
        static Decision deny(String reason) {
            return new Decision(false, reason, 0, null, 0, -1, null);
        }
    }

    public static Decision decide(ClassSystem sys, ClassState st, String spellId, CastSourceKind source,
                                  int requestedRank, Context ctx) {
        ClassRules.CastPolicy policy = sys.rules().castPolicy();
        Optional<IronsSpellInfo> info = sys.catalog().get(spellId);
        switch (source) {
            case MOB:
                return new Decision(true, "mob", requestedRank, null, 0, -1, null);
            case COMMAND:
                return policy.allowCommandCasts()
                        ? new Decision(true, "command", requestedRank, null, 0, -1, null)
                        : Decision.deny("cast.command_disabled");
            case NONE:
                return Decision.deny("cast.unknown_source");
            default:
                break;
        }
        if (info.isEmpty()) return Decision.deny("cast.unknown_spell");
        if (policy.deniedSpells().contains(spellId)) return Decision.deny("cast.spell_denied");
        if (ctx.teleportRestricted() && policy.teleportSpells().contains(spellId)) {
            return Decision.deny("cast.teleport_restricted");
        }
        if (requestedRank < 1) return Decision.deny("cast.bad_rank");
        if (st.classId() == null) return Decision.deny("cast.no_class");
        ClassDef c = sys.get(st.classId()).orElse(null);
        if (c == null) return Decision.deny("cast.unknown_class");
        int level = st.level(sys.rules());

        // 1. Class kit: the ability's own cost, cooldown and rank cap.
        for (AbilityDef a : sys.unlocked(c, st.specId(), level)) {
            if (spellId.equals(a.ironsSpell())) {
                int rank = Math.min(requestedRank, sys.rankAt(a, level));
                if (source == CastSourceKind.SCROLL) {
                    return new Decision(true, "kit_scroll", rank, null, 0, -1, a.id());
                }
                return new Decision(true, "kit", rank, a.costResource(), a.costAmount(), a.cooldownSeconds(), a.id());
            }
        }
        // 2. Mastery grants: mana classes only, at a surcharge, with Iron's default cooldown.
        Integer granted = st.grantedSpells().get(spellId);
        if (granted != null && c.usesMana() && source != CastSourceKind.SCROLL) {
            int rank = Math.min(requestedRank, granted);
            double cost = info.get().defaultManaCost(rank) * policy.grantedSpellManaMultiplier();
            return new Decision(true, "granted", rank, "mana", cost, -1, null);
        }
        // 3. Scrolls: one-shot consumables, no mana in Iron's. Policy decides who may read which.
        if (source == CastSourceKind.SCROLL) {
            boolean ok = switch (policy.scrolls()) {
                case ANY -> true;
                case CLASS_SCHOOLS -> c.scrollSchools().contains(info.get().school()) || granted != null;
                case CLASS_KIT -> granted != null;
            };
            return ok ? new Decision(true, "scroll", Math.min(requestedRank, sys.rules().maxRank()), null, 0, -1, null)
                    : Decision.deny("cast.scroll_wrong_class");
        }
        boolean inKit = c.abilities().stream().anyMatch(a -> spellId.equals(a.ironsSpell()));
        return Decision.deny(inKit ? "cast.not_unlocked" : "cast.not_class_spell");
    }
}
