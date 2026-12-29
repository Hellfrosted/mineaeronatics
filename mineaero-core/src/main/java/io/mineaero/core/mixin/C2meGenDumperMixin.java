package io.mineaero.core.mixin;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import java.nio.file.Path;
import java.util.Map;
import java.util.function.Function;

/**
 * C2ME's density-function compiler unconditionally writes compiled classes and
 * Graphviz dumps to ./cache/c2me-dfc on every world load. That dump is debug
 * output only (GenDumper), so skip both writes while leaving compilation intact.
 */
@Mixin(targets = "com.ishland.c2me.opts.dfc.common.gen.GenDumper")
public abstract class C2meGenDumperMixin {

    @Inject(method = "dumpClass(Ljava/lang/String;[B)Ljava/nio/file/Path;", at = @At("HEAD"), cancellable = true)
    private static void mineaero$skipDumpClass(String className, byte[] bytes, CallbackInfoReturnable<Path> cir) {
        cir.setReturnValue(null);
    }

    @Inject(method = "dumpDot(Ljava/lang/String;Ljava/nio/file/Path;Ljava/util/Map;Ljava/util/function/Function;)V", at = @At("HEAD"), cancellable = true)
    private static void mineaero$skipDumpDot(String name, Path primary, Map<?, ?> roots, Function<?, ?> auxNameProvider, CallbackInfo ci) {
        ci.cancel();
    }
}
