package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/**
 * EmiRecipes.Manager index keys are never mutated after insertion; use canonical frozen stacks
 * instead of i.copy() so indexing does not allocate/retain duplicate stacks.
 */
@Mixin(targets = "dev.emi.emi.registry.EmiRecipes$Manager", remap = false)
public abstract class EmiRecipesManagerMixin {
    @Redirect(method = "lambda$new$3(Ljava/util/Map;Ldev/emi/emi/api/recipe/EmiRecipe;Ldev/emi/emi/api/stack/EmiStack;)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;copy()Ldev/emi/emi/api/stack/EmiStack;"))
    private static EmiStack mineaero$keyInput(EmiStack stack) {
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.canonicalOrCopy(stack) : stack.copy();
    }

    @Redirect(method = "lambda$new$6(Ljava/util/Map;Ldev/emi/emi/api/recipe/EmiRecipe;Ldev/emi/emi/api/stack/EmiStack;)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;copy()Ldev/emi/emi/api/stack/EmiStack;"))
    private static EmiStack mineaero$keyCatalyst(EmiStack stack) {
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.canonicalOrCopy(stack) : stack.copy();
    }

    @Redirect(method = "lambda$new$8(Ljava/util/Map;Ldev/emi/emi/api/recipe/EmiRecipe;Ldev/emi/emi/api/stack/EmiStack;)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;copy()Ldev/emi/emi/api/stack/EmiStack;"))
    private static EmiStack mineaero$keyOutput(EmiStack stack) {
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.canonicalOrCopy(stack) : stack.copy();
    }
}
