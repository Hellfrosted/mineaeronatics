package io.mineaero.core.mixin.client;

import io.mineaero.core.EmiSmokeTest;
import io.mineaero.core.EmiStackCensus;
import io.mineaero.core.emi.EmiDedupeMetrics;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Client-only hook: runs the EMI stack census (when -Dmineaero.emi.census=true) and logs
 * canonical-stack hit/miss metrics after an EMI reload worker finishes.
 */
@Mixin(targets = "dev.emi.emi.runtime.EmiReloadManager$ReloadWorker", remap = false)
public abstract class EmiReloadManagerWorkerMixin {
    @Inject(method = "run()V", at = @At("RETURN"))
    private void mineaero$onReloadEnd(CallbackInfo ci) {
        EmiDedupeMetrics.logSummary();
        EmiSmokeTest.runIfEnabled("reload-worker-return");
        EmiStackCensus.runIfEnabled("reload-worker-return");
    }
}
