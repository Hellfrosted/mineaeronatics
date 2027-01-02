package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.material.Fluid;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.Redirect;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * VanillaPlugin mutates local EmiStack.of(...) stacks in place (setRemainder) in a few places.
 * Return fresh mutable copies there and detach damaged-tool tag stacks before mutating them.
 */
@Mixin(targets = "dev.emi.emi.VanillaPlugin", remap = false)
public abstract class VanillaPluginMixin {
    @Redirect(method = "register(Ldev/emi/emi/api/EmiRegistry;)V",
            at = @At(value = "INVOKE", target = "Ljava/util/stream/Stream;toList()Ljava/util/List;"))
    private List<?> mineaero$mutableRecipeList(Stream<?> stream) {
        if (!EmiDedupeConfig.enabled()) {
            return stream.toList();
        }
        return new ArrayList<>(stream.toList());
    }

    @Redirect(method = "addWorldInteraction(Ldev/emi/emi/api/EmiRegistry;Ljava/util/Set;Ljava/util/List;)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;of(Lnet/minecraft/world/level/ItemLike;)Ldev/emi/emi/api/stack/EmiStack;"))
    private static EmiStack mineaero$mutableWorldItem(ItemLike item) {
        EmiStack stack = EmiStack.of(item);
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyIfFrozen(stack) : stack;
    }

    @Redirect(method = "addWorldInteraction(Ldev/emi/emi/api/EmiRegistry;Ljava/util/Set;Ljava/util/List;)V",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/api/stack/EmiStack;of(Lnet/minecraft/world/level/material/Fluid;)Ldev/emi/emi/api/stack/EmiStack;"))
    private static EmiStack mineaero$mutableWorldFluid(Fluid fluid) {
        EmiStack stack = EmiStack.of(fluid);
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyIfFrozen(stack) : stack;
    }

    @Inject(method = "damagedTool(Ldev/emi/emi/api/stack/EmiIngredient;I)Ldev/emi/emi/api/stack/EmiIngredient;",
            at = @At("HEAD"), cancellable = true)
    private static void mineaero$damagedTool(EmiIngredient tool, int damage, CallbackInfoReturnable<EmiIngredient> cir) {
        if (!EmiDedupeConfig.enabled() || tool == null) {
            return;
        }
        EmiIngredient detached = EmiCanonicalStacks.detachIngredient(tool);
        for (EmiStack stack : detached.getEmiStacks()) {
            ItemStack is = stack.getItemStack().copy();
            is.setDamageValue(damage);
            stack.setRemainder(EmiCanonicalStacks.mutableRemainder(is));
        }
        cir.setReturnValue(detached);
    }
}
