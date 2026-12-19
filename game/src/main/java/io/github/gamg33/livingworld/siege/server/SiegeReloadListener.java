package io.github.gamg33.livingworld.siege.server;

import com.google.gson.Gson;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import io.github.gamg33.livingworld.LivingWorld;
import io.github.gamg33.livingworld.siege.data.SiegeDataException;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitionsLoader;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.ResourceManager;
import net.minecraft.server.packs.resources.SimpleJsonResourceReloadListener;
import net.minecraft.util.profiling.ProfilerFiller;

import java.util.LinkedHashMap;
import java.util.Map;

/**
 * Loads {@code data/livingworld/livingworld_siege/**} on server start and {@code /reload}. Parse and validate the
 * whole set first, then swap atomically; on any error the previous definitions stay active. Running sieges are
 * unaffected either way because they carry frozen copies of their definitions.
 */
public final class SiegeReloadListener extends SimpleJsonResourceReloadListener {
    public SiegeReloadListener() {
        super(new Gson(), SiegeDefinitionsLoader.DIR);
    }

    @Override
    protected void apply(Map<ResourceLocation, JsonElement> found, ResourceManager manager, ProfilerFiller profiler) {
        Map<String, JsonObject> files = new LinkedHashMap<>();
        for (var e : found.entrySet()) {
            if (!e.getKey().getNamespace().equals(LivingWorld.MOD_ID)) {
                continue; // other namespaces may not add siege data yet
            }
            if (!e.getValue().isJsonObject()) {
                SiegeService.definitionsFailed(e.getKey() + ": top level must be a JSON object");
                return;
            }
            files.put(e.getKey().getPath(), e.getValue().getAsJsonObject());
        }
        try {
            SiegeService.definitionsLoaded(SiegeDefinitionsLoader.fromFiles(files));
        } catch (SiegeDataException ex) {
            SiegeService.definitionsFailed(ex.getMessage());
        }
    }
}
