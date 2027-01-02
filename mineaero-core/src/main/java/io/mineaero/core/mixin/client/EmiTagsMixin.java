package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import dev.emi.emi.registry.EmiTags;
import dev.emi.emi.runtime.EmiTagKey;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import io.mineaero.core.emi.EmiDedupeMetrics;
import java.util.List;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Caches EmiTags.getValues/getRawValues per tag key and canonicalizes single-stack ingredients. */
@Mixin(targets = "dev.emi.emi.registry.EmiTags", remap = false)
public abstract class EmiTagsMixin {
    @Inject(method = "reload()V", at = @At("HEAD"))
    private static void mineaero$clearTagCaches(CallbackInfo ci) {
        EmiCanonicalStacks.clearTagCaches();
    }

    @Inject(method = "getValues", at = @At("HEAD"), cancellable = true)
    private static void mineaero$getValuesCached(EmiTagKey<?> key, CallbackInfoReturnable<List<EmiStack>> cir) {
        if (!EmiDedupeConfig.enabled()) {
            return;
        }
        List<EmiStack> cached = EmiCanonicalStacks.lookupTagValues(key);
        if (cached != null) {
            EmiDedupeMetrics.TAG_VALUES_HITS.increment();
            cir.setReturnValue(cached);
        }
    }

    @Inject(method = "getValues", at = @At("RETURN"), cancellable = true)
    private static void mineaero$cacheValues(EmiTagKey<?> key, CallbackInfoReturnable<List<EmiStack>> cir) {
        if (!EmiDedupeConfig.enabled()) {
            return;
        }
        List<EmiStack> cached = EmiCanonicalStacks.cachedTagValues(key, cir.getReturnValue());
        if (cached != null) {
            cir.setReturnValue(cached);
        }
    }

    @Inject(method = "getRawValues", at = @At("HEAD"), cancellable = true)
    private static void mineaero$getRawValuesCached(EmiTagKey<?> key, CallbackInfoReturnable<List<EmiStack>> cir) {
        if (!EmiDedupeConfig.enabled()) {
            return;
        }
        List<EmiStack> cached = EmiCanonicalStacks.lookupTagRaw(key);
        if (cached != null) {
            EmiDedupeMetrics.TAG_RAW_HITS.increment();
            cir.setReturnValue(cached);
        }
    }

    @Inject(method = "getRawValues", at = @At("RETURN"), cancellable = true)
    private static void mineaero$cacheRawValues(EmiTagKey<?> key, CallbackInfoReturnable<List<EmiStack>> cir) {
        if (!EmiDedupeConfig.enabled()) {
            return;
        }
        List<EmiStack> cached = EmiCanonicalStacks.cachedTagRaw(key, cir.getReturnValue());
        if (cached != null) {
            cir.setReturnValue(cached);
        }
    }

    @Inject(method = "getIngredient(Ljava/lang/Class;Ljava/util/List;J)Ldev/emi/emi/api/stack/EmiIngredient;",
            at = @At("RETURN"), cancellable = true)
    private static void mineaero$canonicalizeIngredient(Class<?> clazz, List<EmiStack> stacks, long amount,
            CallbackInfoReturnable<EmiIngredient> cir) {
        if (EmiDedupeConfig.enabled()) {
            EmiIngredient result = cir.getReturnValue();
            if (result instanceof EmiStack stack) {
                cir.setReturnValue(EmiCanonicalStacks.canonicalize(stack));
            }
        }
    }
}
