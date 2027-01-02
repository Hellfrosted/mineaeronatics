package io.mineaero.core.mixin.client;

import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import net.hecco.bountifulfares.definition.compat.emi.EmiFermentationRecipe;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** bountifulfares mirrors EmiWorldInteractionRecipe catalyst self-remainders; detach first. */
@Mixin(targets = "net.hecco.bountifulfares.definition.compat.emi.EmiFermentationRecipe", remap = false)
public abstract class EmiFermentationRecipeMixin {
    @Inject(method = "<init>(Lnet/hecco/bountifulfares/definition/compat/emi/EmiFermentationRecipe$Builder;)V",
            at = @At("HEAD"))
    private static void mineaero$detachCatalysts(EmiFermentationRecipe.Builder builder, CallbackInfo ci) {
        if (EmiDedupeConfig.enabled()) {
            EmiCanonicalStacks.detachCatalysts(builder);
        }
    }
}
