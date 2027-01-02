package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** bountifulfares generated output slot sets amount on a fresh stack; keep it mutable. */
@Mixin(targets = "net.hecco.bountifulfares.definition.compat.emi.EmiCeramicMassDyeingRecipe", remap = false)
public abstract class EmiCeramicMassDyeingRecipeMixin {
    @Redirect(method = "lambda$getOutputWidget$3(Ljava/util/Random;)Ldev/emi/emi/api/stack/EmiIngredient;",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;of(Lnet/minecraft/world/item/ItemStack;)Ldev/emi/emi/api/stack/EmiStack;"))
    private static EmiStack mineaero$mutableOutputStack(ItemStack stack) {
        EmiStack created = EmiStack.of(stack);
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyIfFrozen(created) : created;
    }
}
