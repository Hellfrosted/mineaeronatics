package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.resources.ResourceLocation;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(targets = "dev.emi.emi.stack.serializer.FluidEmiStackSerializer", remap = false)
public abstract class FluidEmiStackSerializerMixin {
    @Inject(method = "create(Lnet/minecraft/resources/ResourceLocation;Lnet/minecraft/core/component/DataComponentPatch;J)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("RETURN"), cancellable = true)
    private void mineaero$mutableCreate(ResourceLocation id, DataComponentPatch patch, long amount,
            CallbackInfoReturnable<EmiStack> cir) {
        if (EmiDedupeConfig.enabled()) {
            cir.setReturnValue(EmiCanonicalStacks.copyIfFrozen(cir.getReturnValue()));
        }
    }
}
