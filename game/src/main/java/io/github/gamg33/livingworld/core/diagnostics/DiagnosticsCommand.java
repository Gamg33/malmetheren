package io.github.gamg33.livingworld.core.diagnostics;

import com.mojang.brigadier.CommandDispatcher;
import io.github.gamg33.livingworld.LivingWorld;
import io.github.gamg33.livingworld.core.LivingWorldConfig;
import net.minecraft.SharedConstants;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.neoforged.fml.ModList;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.neoforge.internal.versions.neoforge.NeoForgeVersion;

import java.util.HashMap;
import java.util.Map;

/** Registers {@code /livingworld diagnostics} and {@code /livingworld version}. Server-side only logic. */
public final class DiagnosticsCommand {
    private DiagnosticsCommand() {}

    public static void register(CommandDispatcher<CommandSourceStack> dispatcher) {
        dispatcher.register(Commands.literal(LivingWorld.MOD_ID)
                .then(Commands.literal("version")
                        .executes(ctx -> {
                            ctx.getSource().sendSuccess(() -> Component.literal(versionLine()), false);
                            return 1;
                        }))
                .then(Commands.literal("diagnostics")
                        .requires(src -> src.hasPermission(permissionLevel()))
                        .executes(ctx -> {
                            DiagnosticsReport report = collect(ctx.getSource().getServer());
                            for (String line : report.lines()) {
                                ctx.getSource().sendSuccess(() -> Component.literal(line), false);
                                LivingWorld.LOGGER.info("[diagnostics] {}", line);
                            }
                            return report.healthy() ? 1 : 0;
                        })));
    }

    private static int permissionLevel() {
        try {
            return LivingWorldConfig.DIAGNOSTICS_PERMISSION_LEVEL.get();
        } catch (IllegalStateException notLoadedYet) {
            return 2;
        }
    }

    private static String modVersion() {
        return ModList.get().getModContainerById(LivingWorld.MOD_ID)
                .map(c -> c.getModInfo().getVersion().toString())
                .orElse("unknown");
    }

    private static String versionLine() {
        return "Living World " + modVersion() + " on MC " + SharedConstants.getCurrentVersion().getName()
                + " / NeoForge " + NeoForgeVersion.getVersion();
    }

    static DiagnosticsReport collect(MinecraftServer server) {
        Map<String, String> installed = new HashMap<>();
        ModList.get().getMods().forEach(info -> installed.put(info.getModId(), info.getVersion().toString()));
        Double mspt = server == null ? null : server.getAverageTickTimeNanos() / 1_000_000.0;
        var env = new DiagnosticsReport.Environment(
                modVersion(),
                SharedConstants.getCurrentVersion().getName(),
                NeoForgeVersion.getVersion(),
                System.getProperty("java.version"),
                FMLEnvironment.dist.name() + (server != null && server.isDedicatedServer() ? " (dedicated)" : ""),
                mspt);
        return DiagnosticsReport.build(env, RequiredMod.BASELINE, installed);
    }
}
