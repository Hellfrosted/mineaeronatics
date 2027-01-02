package io.mineaero.core.mixin.client;

import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Clears canonical stack caches at the start of every EMI reload. */
@Mixin(targets = "dev.emi.emi.registry.EmiStackList", remap = false)
public abstract class EmiStackListMixin {
    @Inject(method = "clear()V", at = @At("HEAD"))
    private static void mineaero$clearCanonicalCache(CallbackInfo ci) {
        EmiCanonicalStacks.clear();
    }
}
