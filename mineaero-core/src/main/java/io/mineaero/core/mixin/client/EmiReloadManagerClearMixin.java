package io.mineaero.core.mixin.client;

import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Clears canonical caches when EMI clears its state (world unload / reload). */
@Mixin(targets = "dev.emi.emi.runtime.EmiReloadManager", remap = false)
public abstract class EmiReloadManagerClearMixin {
    @Inject(method = "clear()V", at = @At("HEAD"))
    private static void mineaero$clearCanonicalCache(CallbackInfo ci) {
        EmiCanonicalStacks.clear();
    }
}
