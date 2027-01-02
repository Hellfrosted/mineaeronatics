package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import dev.emi.emi.api.stack.FluidEmiStack;
import dev.emi.emi.api.stack.ItemEmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.material.Fluid;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.Redirect;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Canonicalizes EmiStack.of(...) factory results (strict item/fluid + components + amount). */
@Mixin(targets = "dev.emi.emi.api.stack.EmiStack", remap = false)
public abstract class EmiStackFactoryMixin {
    @Redirect(method = "of(Lnet/minecraft/world/item/ItemStack;)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At(value = "NEW", target = "dev/emi/emi/api/stack/ItemEmiStack"))
    private static ItemEmiStack mineaero$newItemStack(ItemStack stack) {
        return EmiCanonicalStacks.createItem(stack);
    }

    @Redirect(method = "of(Lnet/minecraft/world/item/ItemStack;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At(value = "NEW", target = "dev/emi/emi/api/stack/ItemEmiStack"))
    private static ItemEmiStack mineaero$newItemStackAmount(ItemStack stack, long amount) {
        return EmiCanonicalStacks.createItem(stack, amount);
    }

    @Redirect(method = "of(Lnet/minecraft/world/level/ItemLike;Lnet/minecraft/core/component/DataComponentPatch;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At(value = "NEW", target = "dev/emi/emi/api/stack/ItemEmiStack"))
    private static ItemEmiStack mineaero$newItemLike(Item item, DataComponentPatch patch, long amount) {
        return EmiCanonicalStacks.createItem(item, patch, amount);
    }

    @Redirect(method = "of(Lnet/minecraft/world/level/material/Fluid;Lnet/minecraft/core/component/DataComponentPatch;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At(value = "NEW", target = "dev/emi/emi/api/stack/FluidEmiStack"))
    private static FluidEmiStack mineaero$newFluid(Fluid fluid, DataComponentPatch patch, long amount) {
        return EmiCanonicalStacks.createFluid(fluid, patch, amount);
    }

    @Inject(method = "of(Lnet/minecraft/world/item/ItemStack;)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("RETURN"), cancellable = true)
    private static void mineaero$ofItemStack(ItemStack stack, CallbackInfoReturnable<EmiStack> cir) {
        if (EmiDedupeConfig.enabled()) {
            cir.setReturnValue(EmiCanonicalStacks.canonicalize(cir.getReturnValue()));
        }
    }

    @Inject(method = "of(Lnet/minecraft/world/item/ItemStack;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("RETURN"), cancellable = true)
    private static void mineaero$ofItemStackAmount(ItemStack stack, long amount, CallbackInfoReturnable<EmiStack> cir) {
        if (EmiDedupeConfig.enabled()) {
            cir.setReturnValue(EmiCanonicalStacks.canonicalize(cir.getReturnValue()));
        }
    }

    @Inject(method = "of(Lnet/minecraft/world/level/ItemLike;Lnet/minecraft/core/component/DataComponentPatch;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("RETURN"), cancellable = true)
    private static void mineaero$ofItemLike(ItemLike item, DataComponentPatch patch, long amount,
            CallbackInfoReturnable<EmiStack> cir) {
        if (EmiDedupeConfig.enabled()) {
            cir.setReturnValue(EmiCanonicalStacks.canonicalize(cir.getReturnValue()));
        }
    }

    @Inject(method = "of(Lnet/minecraft/world/level/material/Fluid;Lnet/minecraft/core/component/DataComponentPatch;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("RETURN"), cancellable = true)
    private static void mineaero$ofFluid(Fluid fluid, DataComponentPatch patch, long amount,
            CallbackInfoReturnable<EmiStack> cir) {
        if (EmiDedupeConfig.enabled()) {
            cir.setReturnValue(EmiCanonicalStacks.canonicalize(cir.getReturnValue()));
        }
    }
}
