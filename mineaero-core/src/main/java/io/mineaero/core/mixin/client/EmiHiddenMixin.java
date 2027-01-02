package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** Detaches ingredient copies before EmiHidden mutates member stacks' comparison. */
@Mixin(targets = "dev.emi.emi.runtime.EmiHidden", remap = false)
public abstract class EmiHiddenMixin {
    @Redirect(method = "load(Lcom/google/gson/JsonArray;)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiIngredient;copy()Ldev/emi/emi/api/stack/EmiIngredient;"))
    private static EmiIngredient mineaero$loadCopyDetached(EmiIngredient ingredient) {
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyDetached(ingredient) : ingredient.copy();
    }

    @Redirect(method = "setVisibility(Ldev/emi/emi/api/stack/EmiIngredient;ZZ)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiIngredient;copy()Ldev/emi/emi/api/stack/EmiIngredient;"))
    private static EmiIngredient mineaero$visCopyDetached(EmiIngredient ingredient) {
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyDetached(ingredient) : ingredient.copy();
    }
}
