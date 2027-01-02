package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import io.mineaero.core.emi.EmiPlayerInventoryAccessor;
import java.util.Map;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Copies frozen inventory stacks before merge/setAmount so player-inventory amounts stay correct. */
@Mixin(targets = "dev.emi.emi.api.recipe.EmiPlayerInventory", remap = false)
public abstract class EmiPlayerInventoryMixin {
    @Inject(method = "addStack(Ldev/emi/emi/api/stack/EmiStack;)V", at = @At("HEAD"), cancellable = true)
    private void mineaero$addStack(EmiStack stack, CallbackInfo ci) {
        if (!EmiDedupeConfig.enabled()) {
            return;
        }
        if (stack == null) {
            ci.cancel();
            return;
        }
        EmiStack s = EmiCanonicalStacks.copyIfFrozen(stack);
        if (!s.isEmpty()) {
            Map<EmiStack, EmiStack> inventory = ((EmiPlayerInventoryAccessor) (Object) this).mineaero$getInventory();
            inventory.merge(s, s, (a, b) -> a.setAmount(a.getAmount() + b.getAmount()));
        }
        ci.cancel();
    }
}
