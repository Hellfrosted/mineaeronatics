package io.mineaero.core.mixin.client;

import io.mineaero.core.EmiDedupeConfig;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** Makes the ingredient list mutable so copy-on-write remainders can replace frozen stacks. */
@Mixin(targets = "dev.emi.emi.recipe.EmiShapelessRecipe", remap = false)
public abstract class EmiShapelessRecipeMixin {
    @Redirect(method = "<init>(Lnet/minecraft/world/item/crafting/ShapelessRecipe;)V",
            at = @At(value = "INVOKE", target = "Ljava/util/stream/Stream;toList()Ljava/util/List;"))
    private static List<?> mineaero$mutableIngredients(Stream<?> stream) {
        if (!EmiDedupeConfig.enabled()) {
            return stream.toList();
        }
        return new ArrayList<>(stream.toList());
    }
}
