package io.github.gamg33.livingworld.core.diagnostics;

import java.util.List;
import java.util.Objects;

/**
 * A mod the pack expects at runtime, with the version pinned in pack/manifest/mods.lock.json.
 * A null pinnedVersion means "pinned artifact not yet verified" and is reported as UNVERIFIED.
 */
public record RequiredMod(String modId, String displayName, String pinnedVersion) {
    public RequiredMod {
        Objects.requireNonNull(modId, "modId");
        Objects.requireNonNull(displayName, "displayName");
    }

    /**
     * Baseline required by P0-02. Versions stay null until the release jars are downloaded and their
     * neoforge.mods.toml read (see docs/compatibility/COMPATIBILITY_REGISTER.md). Keep in sync with the lock file.
     */
    public static final List<RequiredMod> BASELINE = List.of(
            new RequiredMod("create", "Create", null),
            new RequiredMod("sable", "Sable", null),
            new RequiredMod("simulated", "Create Simulated", null),
            new RequiredMod("aeronautics", "Create Aeronautics", null)
    );
}
