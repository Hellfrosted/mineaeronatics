package io.mineaero.core.mixin;

import io.mineaero.core.ListingCache;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.Resource;
import net.minecraft.server.packs.resources.ResourceManager;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import java.util.HashMap;
import java.util.Map;

/**
 * NTGL 3.2.0 ConfigUtils#getConfigMap calls ResourceManager#listResources once
 * per registry entry, walking every pack for every item and entity type
 * (upstream Jetug/NukaTeamGunLib issue #22). Cache the full JSON listing per
 * (ResourceManager, path) and filter it by suffix locally; the returned map
 * matches getJsonResources' original result.
 */
@Mixin(targets = "com.nukateam.ntgl.modules.datapack.ConfigUtils", remap = false)
public abstract class NtglConfigUtilsMixin {
    @Unique
    private static final ListingCache mineaero$listingCache = new ListingCache();

    @Inject(
            method = "getJsonResources(Lnet/minecraft/server/packs/resources/ResourceManager;Ljava/lang/String;Lnet/minecraft/resources/ResourceLocation;)Ljava/util/Map;",
            at = @At("HEAD"),
            cancellable = true,
            remap = false)
    private static void mineaero$cacheGetJsonResources(
            ResourceManager manager,
            String path,
            ResourceLocation id,
            CallbackInfoReturnable<Map<ResourceLocation, Resource>> cir) {
        Map<ResourceLocation, Resource> all = mineaero$listingCache.get(
                manager, path, () -> manager.listResources(path, rl -> rl.getPath().endsWith(".json")));
        String suffix = id.getPath() + ".json";
        Map<ResourceLocation, Resource> matching = new HashMap<>();
        for (Map.Entry<ResourceLocation, Resource> entry : all.entrySet()) {
            if (entry.getKey().getPath().endsWith(suffix)) {
                matching.put(entry.getKey(), entry.getValue());
            }
        }
        cir.setReturnValue(matching);
    }
}
