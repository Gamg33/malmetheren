package io.github.gamg33.livingworld.character.classes;

import java.util.Locale;

/** Design axes that every ability's power budget is split across. */
public enum Axis {
    OFFENSE, DEFENSE, SUPPORT, CONTROL, MOBILITY, UTILITY;

    public String key() {
        return name().toLowerCase(Locale.ROOT);
    }

    public static Axis fromKey(String key) {
        for (Axis a : values()) {
            if (a.key().equals(key)) return a;
        }
        throw new IllegalArgumentException("unknown axis '" + key + "'");
    }
}
