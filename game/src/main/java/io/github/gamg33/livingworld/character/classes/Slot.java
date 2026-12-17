package io.github.gamg33.livingworld.character.classes;

import java.util.Locale;

/** Where an ability sits in a class kit. Unlock level and budget per slot come from the rules file. */
public enum Slot {
    PASSIVE, BASIC, CORE, UTILITY, SPEC, SIGNATURE, SPEC_ADV, CAPSTONE;

    public String key() {
        return name().toLowerCase(Locale.ROOT);
    }

    public static Slot fromKey(String key) {
        for (Slot s : values()) {
            if (s.key().equals(key)) return s;
        }
        throw new IllegalArgumentException("unknown slot '" + key + "'");
    }
}
