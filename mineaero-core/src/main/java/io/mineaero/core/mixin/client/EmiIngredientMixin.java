package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import java.util.List;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Canonicalizes single-stack results of EmiIngredient.of(List, amount). */
@Mixin(targets = "dev.emi.emi.api.stack.EmiIngredient", remap = false)
public interface EmiIngredientMixin {
    @Inject(method = "of(Ljava/util/List;J)Ldev/emi/emi/api/stack/EmiIngredient;",
            at = @At("RETURN"), cancellable = true)
    private static void mineaero$canonicalizeListOf(List<? extends EmiIngredient> list, long amount,
            CallbackInfoReturnable<EmiIngredient> cir) {
        if (EmiDedupeConfig.enabled()) {
            EmiIngredient result = cir.getReturnValue();
            if (result instanceof EmiStack stack) {
                cir.setReturnValue(EmiCanonicalStacks.canonicalize(stack));
            }
        }
    }
}
