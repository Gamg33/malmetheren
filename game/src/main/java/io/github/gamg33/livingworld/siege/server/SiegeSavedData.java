package io.github.gamg33.livingworld.siege.server;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import io.github.gamg33.livingworld.LivingWorld;
import io.github.gamg33.livingworld.siege.SiegeCodec;
import io.github.gamg33.livingworld.siege.SiegeDirector;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.server.MinecraftServer;
import net.minecraft.world.level.saveddata.SavedData;

/**
 * Persists the {@link SiegeDirector} in the overworld's data storage as versioned JSON. If the stored state cannot be
 * read (corrupt, or written by a newer build) the raw text is kept and written back untouched, and sieges stay
 * disabled until an admin fixes it: we never overwrite data we could not understand.
 */
public final class SiegeSavedData extends SavedData {
    public static final String NAME = "livingworld_siege";
    private static final String KEY = "json";

    public static final SavedData.Factory<SiegeSavedData> FACTORY =
            new SavedData.Factory<>(SiegeSavedData::new, SiegeSavedData::load, null);

    private SiegeDirector director = new SiegeDirector();
    private String unreadableRaw;
    private String loadError;

    public static SiegeSavedData get(MinecraftServer server) {
        return server.overworld().getDataStorage().computeIfAbsent(FACTORY, NAME);
    }

    private static SiegeSavedData load(CompoundTag tag, HolderLookup.Provider registries) {
        SiegeSavedData d = new SiegeSavedData();
        String raw = tag.getString(KEY);
        if (raw.isEmpty()) {
            return d;
        }
        try {
            d.director = SiegeCodec.read(JsonParser.parseString(raw).getAsJsonObject());
        } catch (RuntimeException e) {
            d.unreadableRaw = raw;
            d.loadError = e.getMessage();
            LivingWorld.LOGGER.error("[siege] saved siege state could not be loaded; sieges disabled, data kept as is",
                    e);
        }
        return d;
    }

    @Override
    public CompoundTag save(CompoundTag tag, HolderLookup.Provider registries) {
        if (unreadableRaw != null) {
            tag.putString(KEY, unreadableRaw);
        } else {
            JsonObject json = SiegeCodec.write(director);
            tag.putString(KEY, json.toString());
        }
        return tag;
    }

    /** @return the director, or null when the saved state was unreadable (sieges disabled). */
    public SiegeDirector director() {
        return unreadableRaw == null ? director : null;
    }

    public String loadError() {
        return loadError;
    }
}
