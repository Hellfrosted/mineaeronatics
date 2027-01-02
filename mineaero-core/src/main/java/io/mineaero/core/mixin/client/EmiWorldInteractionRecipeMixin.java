package io.mineaero.core.mixin.client;

import dev.emi.emi.api.recipe.EmiWorldInteractionRecipe;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Detaches catalyst ingredients before the constructor sets self-remainders on their stacks. */
@Mixin(targets = "dev.emi.emi.api.recipe.EmiWorldInteractionRecipe", remap = false)
public abstract class EmiWorldInteractionRecipeMixin {
    @Inject(method = "<init>(Ldev/emi/emi/api/recipe/EmiWorldInteractionRecipe$Builder;)V", at = @At("HEAD"))
    private static void mineaero$detachCatalysts(EmiWorldInteractionRecipe.Builder builder, CallbackInfo ci) {
        if (EmiDedupeConfig.enabled()) {
            EmiCanonicalStacks.detachCatalysts(builder);
        }
    }
}
