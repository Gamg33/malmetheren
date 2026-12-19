package io.github.gamg33.livingworld;

import com.mojang.logging.LogUtils;
import io.github.gamg33.livingworld.core.LivingWorldConfig;
import io.github.gamg33.livingworld.core.diagnostics.DiagnosticsCommand;
import io.github.gamg33.livingworld.siege.server.SiegeService;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.config.ModConfig;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import org.slf4j.Logger;

/**
 * Entry point for the Living World mod. Must stay free of client-only classes so the
 * dedicated server can load it (P0-01 acceptance: no client-class crash on dedicated boot).
 */
@Mod(LivingWorld.MOD_ID)
public final class LivingWorld {
    public static final String MOD_ID = "livingworld";
    public static final Logger LOGGER = LogUtils.getLogger();

    public LivingWorld(IEventBus modEventBus, ModContainer modContainer) {
        modContainer.registerConfig(ModConfig.Type.SERVER, LivingWorldConfig.SPEC);
        NeoForge.EVENT_BUS.addListener(LivingWorld::onRegisterCommands);
        SiegeService.register();
        LOGGER.info("[{}] constructed", MOD_ID);
    }

    private static void onRegisterCommands(RegisterCommandsEvent event) {
        DiagnosticsCommand.register(event.getDispatcher());
    }
}
