package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.Comparison;
import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import io.mineaero.core.emi.FrozenEmiStack;
import java.util.function.Function;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Adds a frozen flag to EmiStack; mutators on frozen stacks return fresh mutable copies. */
@Mixin(targets = "dev.emi.emi.api.stack.EmiStack", remap = false)
public abstract class EmiStackMixin implements FrozenEmiStack {
    @Unique
    private boolean mineaero$frozen;

    @Override
    public boolean mineaero$isFrozen() {
        return mineaero$frozen;
    }

    @Override
    public void mineaero$freeze() {
        mineaero$frozen = true;
    }

    @ModifyVariable(method = "setRemainder(Ldev/emi/emi/api/stack/EmiStack;)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("HEAD"), argsOnly = true)
    private EmiStack mineaero$copyFrozenRemainderArg(EmiStack remainder) {
        if (!EmiDedupeConfig.enabled() || remainder == null) {
            return remainder;
        }
        return EmiCanonicalStacks.isFrozen(remainder) ? remainder.copy() : remainder;
    }

    @Inject(method = "setAmount(J)Ldev/emi/emi/api/stack/EmiStack;", at = @At("HEAD"), cancellable = true)
    private void mineaero$setAmount(long amount, CallbackInfoReturnable<EmiStack> cir) {
        if (!EmiDedupeConfig.enabled() || !mineaero$frozen) {
            return;
        }
        EmiStack self = (EmiStack) (Object) this;
        EmiStack copy = self.copy();
        copy.setAmount(amount);
        cir.setReturnValue(copy);
    }

    @Inject(method = "setChance(F)Ldev/emi/emi/api/stack/EmiStack;", at = @At("HEAD"), cancellable = true)
    private void mineaero$setChance(float chance, CallbackInfoReturnable<EmiStack> cir) {
        if (!EmiDedupeConfig.enabled() || !mineaero$frozen) {
            return;
        }
        EmiStack self = (EmiStack) (Object) this;
        EmiStack copy = self.copy();
        copy.setChance(chance);
        cir.setReturnValue(copy);
    }

    @Inject(method = "setRemainder(Ldev/emi/emi/api/stack/EmiStack;)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("HEAD"), cancellable = true)
    private void mineaero$setRemainder(EmiStack remainder, CallbackInfoReturnable<EmiStack> cir) {
        if (!EmiDedupeConfig.enabled() || !mineaero$frozen) {
            return;
        }
        EmiStack self = (EmiStack) (Object) this;
        EmiStack rem = remainder;
        if (rem == self) {
            rem = self.copy();
        } else if (rem != null && EmiCanonicalStacks.isFrozen(rem)) {
            rem = rem.copy();
        }
        EmiStack copy = self.copy();
        copy.setRemainder(rem);
        cir.setReturnValue(copy);
    }

    @Inject(method = "comparison(Ldev/emi/emi/api/stack/Comparison;)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("HEAD"), cancellable = true)
    private void mineaero$comparison(Comparison comparison, CallbackInfoReturnable<EmiStack> cir) {
        if (!EmiDedupeConfig.enabled() || !mineaero$frozen) {
            return;
        }
        EmiStack self = (EmiStack) (Object) this;
        EmiStack copy = self.copy();
        copy.comparison(comparison);
        cir.setReturnValue(copy);
    }

    @Inject(method = "comparison(Ljava/util/function/Function;)Ldev/emi/emi/api/stack/EmiStack;",
            at = @At("HEAD"), cancellable = true)
    private void mineaero$comparisonFn(Function<Comparison, Comparison> function, CallbackInfoReturnable<EmiStack> cir) {
        if (!EmiDedupeConfig.enabled() || !mineaero$frozen) {
            return;
        }
        EmiStack self = (EmiStack) (Object) this;
        EmiStack copy = self.copy();
        copy.comparison(function);
        cir.setReturnValue(copy);
    }
}
