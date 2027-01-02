package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import dev.nolij.toomanyrecipeviewers.impl.ingredient.TMRVStackSerializer;
import dev.nolij.toomanyrecipeviewers.impl.jei.api.runtime.IngredientManager;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import mezz.jei.api.ingredients.IIngredientType;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** TMRV deserialize() mutates the stack returned by IngredientManager.getEMIStack; return a copy. */
@Mixin(targets = "dev.nolij.toomanyrecipeviewers.impl.ingredient.TMRVStackSerializer", remap = false)
public abstract class TMRVStackSerializerMixin {
    @Redirect(method = "deserialize(Lcom/google/gson/JsonElement;)Ldev/emi/emi/api/stack/EmiIngredient;",
            at = @At(value = "INVOKE", target = "Ldev/nolij/toomanyrecipeviewers/impl/jei/api/runtime/IngredientManager;getEMIStack(Lmezz/jei/api/ingredients/IIngredientType;Ljava/lang/Object;)Ldev/emi/emi/api/stack/EmiStack;"))
    private EmiStack mineaero$mutableStack(IngredientManager manager, IIngredientType type, Object ingredient) {
        EmiStack stack = manager.getEMIStack(type, ingredient);
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyIfFrozen(stack) : stack;
    }
}
