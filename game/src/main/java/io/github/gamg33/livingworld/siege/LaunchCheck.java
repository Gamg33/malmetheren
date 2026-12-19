package io.github.gamg33.livingworld.siege;

import java.util.ArrayList;
import java.util.List;

/** Pre-launch verification from master plan section 7. Returns failure keys; empty means safe to launch. */
public final class LaunchCheck {
    private LaunchCheck() {
    }

    public static List<String> failures(SettlementSnapshot s) {
        List<String> f = new ArrayList<>();
        if (!s.hasCoreAnchor()) {
            f.add("no_core_anchor");
        }
        if (s.spawnAnchorsOutside() < 1) {
            f.add("no_spawn_anchor_outside_claim");
        }
        if (!s.routeOk()) {
            f.add("no_safe_route");
        }
        if (s.members().isEmpty()) {
            f.add("no_members");
        }
        return f;
    }
}
