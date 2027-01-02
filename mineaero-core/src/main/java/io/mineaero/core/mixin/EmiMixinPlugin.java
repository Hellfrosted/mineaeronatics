package io.mineaero.core.mixin;

import java.util.List;
import java.util.Set;
import org.objectweb.asm.tree.ClassNode;
import org.spongepowered.asm.mixin.extensibility.IMixinConfigPlugin;
import org.spongepowered.asm.mixin.extensibility.IMixinInfo;

/**
 * Fail-open gate for the client-only EMI mixin config: disabled when EMI is absent or when
 * {@code -Dmineaero.emi.dedupe=false} is set. Optional add-on mixins are skipped when their
 * target class is not installed.
 *
 * <p>Class presence is checked via classloader resources (never Class.forName), because
 * loading a target class from a mixin plugin happens before its mixin is applied and triggers
 * Mixin's "target was loaded too early" error.
 */
public final class EmiMixinPlugin implements IMixinConfigPlugin {
    private boolean enabled;

    private static boolean resourceExists(String path) {
        ClassLoader cl = EmiMixinPlugin.class.getClassLoader();
        if (cl != null && cl.getResource(path) != null) {
            return true;
        }
        return ClassLoader.getSystemResource(path) != null;
    }

    @Override
    public void onLoad(String mixinPackage) {
        String prop = System.getProperty("mineaero.emi.dedupe");
        enabled = !"false".equalsIgnoreCase(prop) && resourceExists("dev/emi/emi/api/stack/EmiStack.class");
    }

    @Override
    public String getRefMapperConfig() {
        return null;
    }

    @Override
    public boolean shouldApplyMixin(String targetClassName, String mixinClassName) {
        if (!enabled) {
            return false;
        }
        if (mixinClassName.endsWith("EmiFermentationRecipeMixin")
                || mixinClassName.endsWith("EmiCeramicMassDyeingRecipeMixin")) {
            return resourceExists("net/hecco/bountifulfares/definition/compat/emi/EmiFermentationRecipe.class");
        }
        if (mixinClassName.endsWith("TMRVStackSerializerMixin")) {
            return resourceExists("dev/nolij/toomanyrecipeviewers/impl/ingredient/TMRVStackSerializer.class");
        }
        return true;
    }

    @Override
    public void acceptTargets(Set<String> myTargets, Set<String> otherTargets) {
    }

    @Override
    public List<String> getMixins() {
        return null;
    }

    @Override
    public void preApply(String targetClassName, ClassNode targetClass, String mixinClassName, IMixinInfo mixinInfo) {
    }

    @Override
    public void postApply(String targetClassName, ClassNode targetClass, String mixinClassName, IMixinInfo mixinInfo) {
    }
}
