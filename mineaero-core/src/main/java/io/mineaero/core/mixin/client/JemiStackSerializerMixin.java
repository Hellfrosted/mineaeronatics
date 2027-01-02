package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import dev.emi.emi.jemi.JemiStackSerializer;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** Jemi deserialize() mutates the result of create(); return a mutable copy. */
@Mixin(targets = "dev.emi.emi.jemi.JemiStackSerializer", remap = false)
public abstract class JemiStackSerializerMixin {
    @Redirect(method = "deserialize(Lcom/google/gson/JsonElement;)Ldev/emi/emi/api/stack/EmiIngredient;",
            at = @At(value = "INVOKE", target = "Ldev/emi/emi/jemi/JemiStackSerializer;create(Ljava/lang/String;J)Ldev/emi/emi/api/stack/EmiStack;"))
    private EmiStack mineaero$mutableCreate(JemiStackSerializer self, String uid, long amount) {
        EmiStack stack = self.create(uid, amount);
        return EmiDedupeConfig.enabled() ? EmiCanonicalStacks.copyIfFrozen(stack) : stack;
    }
}
