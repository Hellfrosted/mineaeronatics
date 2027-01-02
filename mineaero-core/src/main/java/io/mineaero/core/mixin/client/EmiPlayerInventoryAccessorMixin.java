package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.emi.EmiPlayerInventoryAccessor;
import java.util.Map;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(targets = "dev.emi.emi.api.recipe.EmiPlayerInventory", remap = false)
public interface EmiPlayerInventoryAccessorMixin extends EmiPlayerInventoryAccessor {
    @Override
    @Accessor("inventory")
    Map<EmiStack, EmiStack> mineaero$getInventory();
}
