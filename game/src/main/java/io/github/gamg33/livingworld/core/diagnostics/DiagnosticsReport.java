package io.github.gamg33.livingworld.core.diagnostics;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Objects;

/**
 * Pure, Minecraft-free diagnostics model so it can be unit tested without a game instance.
 * The command layer gathers facts and renders the lines this produces.
 */
public final class DiagnosticsReport {

    public enum ModStatus { OK, MISSING, VERSION_MISMATCH, UNVERIFIED }

    public record ModCheck(RequiredMod mod, String installedVersion, ModStatus status) {}

    public record Environment(String modVersion, String minecraftVersion, String loaderVersion,
                              String javaVersion, String side, Double meanTickMillis) {}

    private final Environment environment;
    private final List<ModCheck> modChecks;

    private DiagnosticsReport(Environment environment, List<ModCheck> modChecks) {
        this.environment = environment;
        this.modChecks = List.copyOf(modChecks);
    }

    /**
     * @param installed map of loaded mod id to version string, as reported by the mod loader
     */
    public static DiagnosticsReport build(Environment environment, List<RequiredMod> required,
                                          Map<String, String> installed) {
        Objects.requireNonNull(environment, "environment");
        List<ModCheck> checks = new ArrayList<>(required.size());
        for (RequiredMod mod : required) {
            String version = installed.get(mod.modId());
            checks.add(new ModCheck(mod, version, classify(mod, version)));
        }
        return new DiagnosticsReport(environment, checks);
    }

    static ModStatus classify(RequiredMod mod, String installedVersion) {
        if (installedVersion == null) return ModStatus.MISSING;
        if (mod.pinnedVersion() == null) return ModStatus.UNVERIFIED;
        return mod.pinnedVersion().equals(installedVersion) ? ModStatus.OK : ModStatus.VERSION_MISMATCH;
    }

    public List<ModCheck> modChecks() { return modChecks; }

    public Environment environment() { return environment; }

    /** True when no required mod is missing or mismatched. UNVERIFIED does not count as healthy. */
    public boolean healthy() {
        return modChecks.stream().allMatch(c -> c.status() == ModStatus.OK);
    }

    public List<String> lines() {
        List<String> out = new ArrayList<>();
        Environment e = environment;
        out.add("Living World " + e.modVersion() + " | MC " + e.minecraftVersion()
                + " | NeoForge " + e.loaderVersion() + " | Java " + e.javaVersion() + " | " + e.side());
        if (e.meanTickMillis() != null) {
            double mspt = e.meanTickMillis();
            double tps = Math.min(20.0, 1000.0 / Math.max(mspt, 0.0001));
            out.add(String.format(java.util.Locale.ROOT, "Tick: %.2f ms mean, %.1f TPS", mspt, tps));
        }
        for (ModCheck c : modChecks) {
            String pinned = c.mod().pinnedVersion() == null ? "unpinned" : c.mod().pinnedVersion();
            String installed = c.installedVersion() == null ? "absent" : c.installedVersion();
            out.add(c.status() + " " + c.mod().displayName() + " (" + c.mod().modId() + "): installed "
                    + installed + ", pinned " + pinned);
        }
        out.add("Overall: " + (healthy() ? "HEALTHY" : "NOT HEALTHY"));
        return out;
    }
}
