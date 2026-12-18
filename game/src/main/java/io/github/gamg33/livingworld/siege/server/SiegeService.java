package io.github.gamg33.livingworld.siege.server;

import io.github.gamg33.livingworld.LivingWorld;
import io.github.gamg33.livingworld.siege.SiegeDirector;
import io.github.gamg33.livingworld.siege.SiegeEffect;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import net.minecraft.server.MinecraftServer;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.AddReloadListenerEvent;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import net.neoforged.neoforge.event.server.ServerStartedEvent;

import java.util.List;

/**
 * Server-side glue for the siege core. This ticket wires persistence, data loading and admin commands only.
 * Ticking, spawning and the settlement adapter come with the settlement / in-world siege tickets, so no siege can
 * start in-game yet.
 */
public final class SiegeService {
    private static volatile SiegeDefinitions definitions;
    private static volatile String definitionsError = "not loaded yet";

    private SiegeService() {
    }

    public static void register() {
        NeoForge.EVENT_BUS.addListener((AddReloadListenerEvent e) -> e.addListener(new SiegeReloadListener()));
        NeoForge.EVENT_BUS.addListener((RegisterCommandsEvent e) -> SiegeCommands.register(e.getDispatcher()));
        NeoForge.EVENT_BUS.addListener(SiegeService::onServerStarted);
    }

    private static void onServerStarted(ServerStartedEvent event) {
        MinecraftServer server = event.getServer();
        SiegeSavedData data = SiegeSavedData.get(server);
        SiegeDirector director = data.director();
        if (director == null) {
            LivingWorld.LOGGER.error("[siege] disabled: {}", data.loadError());
            return;
        }
        List<SiegeEffect> effects = director.onServerStart(System.currentTimeMillis());
        effects.forEach(SiegeService::logEffect);
        if (!effects.isEmpty()) {
            data.setDirty();
        }
        LivingWorld.LOGGER.info("[siege] {} siege record(s) loaded, {} reward ledger entr(ies)",
                director.records().size(), director.ledger().size());
    }

    static void logEffect(SiegeEffect e) {
        // Until the in-world adapter exists, effects are logged for audit only.
        LivingWorld.LOGGER.info("[siege] effect {}", e);
    }

    static void definitionsLoaded(SiegeDefinitions defs) {
        definitions = defs;
        definitionsError = null;
        LivingWorld.LOGGER.info("[siege] loaded {} enemies, {} templates", defs.enemies().size(),
                defs.templates().size());
    }

    static void definitionsFailed(String error) {
        definitionsError = error;
        LivingWorld.LOGGER.error("[siege] siege data rejected, keeping previous definitions: {}", error);
    }

    public static SiegeDefinitions definitions() {
        return definitions;
    }

    public static String definitionsError() {
        return definitionsError;
    }
}
