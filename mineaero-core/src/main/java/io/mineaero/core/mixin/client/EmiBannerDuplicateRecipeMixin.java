package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** getPattern() sets a remainder on the created stack; keep that stack mutable. */
@Mixin(targets = "dev.emi.emi.recipe.special.EmiBannerDuplicateRecipe", remap = false)
public abstract class EmiBannerDuplicateRecipeMixin {
    @Redirect(method = "getPattern(Ljava/util/Random;Z)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;of(Lnet/minecraft/world/item/ItemStack;)Ldev/emi/emi/api/stack/EmiStack;"))
    private EmiStack mineaero$mutablePatternStack(ItemStack stack) {
        EmiStack created = EmiStack.of(stack);
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyIfFrozen(created) : created;
    }
}
