package io.mineaero.core.mixin.client;

import io.mineaero.core.EmiAllocCounters;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.world.item.Item;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Diagnostic allocation counter for ItemEmiStack construction. */
@Mixin(targets = "dev.emi.emi.api.stack.ItemEmiStack", remap = false)
public abstract class ItemEmiStackCtorMixin {
    @Inject(method = "<init>(Lnet/minecraft/world/item/Item;Lnet/minecraft/core/component/DataComponentPatch;J)V",
            at = @At("RETURN"))
    private void mineaero$countAlloc(Item item, DataComponentPatch patch, long amount, CallbackInfo ci) {
        EmiAllocCounters.onItemEmiStackCreated();
    }
}
