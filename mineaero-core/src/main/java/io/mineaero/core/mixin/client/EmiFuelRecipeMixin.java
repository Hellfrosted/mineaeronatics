package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

/** Fuel inputs are detached before the lava-bucket remainder mutation. */
@Mixin(targets = "dev.emi.emi.recipe.EmiFuelRecipe", remap = false)
public abstract class EmiFuelRecipeMixin {
    @ModifyVariable(method = "<init>(Ldev/emi/emi/api/stack/EmiIngredient;ILnet/minecraft/resources/ResourceLocation;)V",
            at = @At("HEAD"), argsOnly = true)
    private static EmiIngredient mineaero$freshFuelInput(EmiIngredient stack) {
        if (!EmiDedupeConfig.enabled()) {
            return stack;
        }
        return EmiCanonicalStacks.detachIngredient(stack);
    }
}
