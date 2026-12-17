package io.github.gamg33.livingworld.core;

import net.neoforged.neoforge.common.ModConfigSpec;

/** Server-side config. Kept deliberately tiny until real features need settings. */
public final class LivingWorldConfig {
    private static final ModConfigSpec.Builder BUILDER = new ModConfigSpec.Builder();

    public static final ModConfigSpec.IntValue DIAGNOSTICS_PERMISSION_LEVEL = BUILDER
            .comment("Permission level required for /livingworld diagnostics (0-4). Default 2 = game master.")
            .defineInRange("diagnosticsPermissionLevel", 2, 0, 4);

    public static final ModConfigSpec SPEC = BUILDER.build();

    private LivingWorldConfig() {}
}
