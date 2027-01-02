package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.Comparison;
import io.mineaero.core.emi.EmiStackAccessor;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(targets = "dev.emi.emi.api.stack.EmiStack", remap = false)
public interface EmiStackAccessorMixin extends EmiStackAccessor {
    @Override
    @Accessor("comparison")
    Comparison mineaero$getComparison();
}
