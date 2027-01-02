package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import net.minecraft.world.item.crafting.Ingredient;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** Cooking inputs are detached before the wet-sponge remainder mutation. */
@Mixin(targets = "dev.emi.emi.recipe.EmiCookingRecipe", remap = false)
public abstract class EmiCookingRecipeMixin {
    @Redirect(method = "<init>(Lnet/minecraft/world/item/crafting/AbstractCookingRecipe;Ldev/emi/emi/api/recipe/EmiRecipeCategory;IZ)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiIngredient;of(Lnet/minecraft/world/item/crafting/Ingredient;)Ldev/emi/emi/api/stack/EmiIngredient;"))
    private EmiIngredient mineaero$freshCookingInput(Ingredient ingredient) {
        EmiIngredient ing = EmiIngredient.of(ingredient);
        if (!EmiDedupeConfig.enabled()) {
            return ing;
        }
        return EmiCanonicalStacks.detachIngredient(ing);
    }
}
