package io.mineaero.core;

import io.mineaero.core.emi.FrozenEmiStack;
import java.lang.reflect.Method;
import java.util.List;
import java.util.Map;
import java.util.Set;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Diagnostic client smoke check (-Dmineaero.emi.smoke=true): verifies recipe index lookups,
 * search structures, favorites/history deserialization and recipe-filler handlers after reload.
 * Reflection-only; never loaded unless the client reload mixin invokes it.
 */
public final class EmiSmokeTest {
    private static final Logger LOG = LoggerFactory.getLogger("mineaero_core");

    private EmiSmokeTest() {
    }

    public static void runIfEnabled(String trigger) {
        if (!Boolean.getBoolean("mineaero.emi.smoke")) {
            return;
        }
        try {
            run(trigger);
        } catch (Throwable t) {
            LOG.warn("[EMI-SMOKE] failed: {}", t.toString(), t);
        }
    }

    private static void run(String trigger) throws Exception {
        Class<?> emiRecipes = Class.forName("dev.emi.emi.registry.EmiRecipes");
        Object manager = emiRecipes.getField("manager").get(null);
        Class<?> managerCls = Class.forName("dev.emi.emi.api.recipe.EmiRecipeManager");
        Class<?> stackCls = Class.forName("dev.emi.emi.api.stack.EmiStack");
        @SuppressWarnings("unchecked")
        List<Object> recipes = (List<Object>) managerCls.getMethod("getRecipes").invoke(manager);
        Object planks = stackCls.getMethod("of", net.minecraft.world.item.ItemStack.class)
                .invoke(null, new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.OAK_PLANKS));
        @SuppressWarnings("unchecked")
        List<Object> byOutput = (List<Object>) managerCls.getMethod("getRecipesByOutput", stackCls).invoke(manager, planks);
        @SuppressWarnings("unchecked")
        List<Object> byInput = (List<Object>) managerCls.getMethod("getRecipesByInput", stackCls).invoke(manager, planks);
        boolean planksFrozen = planks instanceof FrozenEmiStack frozen && frozen.mineaero$isFrozen();

        Class<?> stackList = Class.forName("dev.emi.emi.registry.EmiStackList");
        @SuppressWarnings("unchecked")
        List<Object> index = (List<Object>) stackList.getField("stacks").get(null);
        @SuppressWarnings("unchecked")
        List<Object> filtered = (List<Object>) stackList.getField("filteredStacks").get(null);
        int frozenIndex = 0;
        for (Object s : index) {
            if (s instanceof FrozenEmiStack f && f.mineaero$isFrozen()) {
                frozenIndex++;
            }
        }

        Class<?> search = Class.forName("dev.emi.emi.search.EmiSearch");
        Object names = search.getField("names").get(null);
        Object tooltips = search.getField("tooltips").get(null);
        Object mods = search.getField("mods").get(null);
        Object aliases = search.getField("aliases").get(null);
        @SuppressWarnings("unchecked")
        Set<Object> baked = (Set<Object>) search.getField("bakedStacks").get(null);

        Class<?> filler = Class.forName("dev.emi.emi.registry.EmiRecipeFiller");
        @SuppressWarnings("unchecked")
        Map<Object, Object> handlers = (Map<Object, Object>) filler.getField("handlers").get(null);

        Class<?> favorites = Class.forName("dev.emi.emi.runtime.EmiFavorites");
        @SuppressWarnings("unchecked")
        List<Object> favs = (List<Object>) favorites.getField("favorites").get(null);
        @SuppressWarnings("unchecked")
        List<Object> sidebars = (List<Object>) Class.forName("dev.emi.emi.runtime.EmiSidebars")
                .getField("lookupHistory").get(null);

        int emptyInputs = 0;
        int emptyOutputs = 0;
        int frozenRecipeStacks = 0;
        int checkedRecipeStacks = 0;
        Class<?> recipeCls = Class.forName("dev.emi.emi.api.recipe.EmiRecipe");
        Method getInputs = recipeCls.getMethod("getInputs");
        Method getOutputs = recipeCls.getMethod("getOutputs");
        int sample = Math.min(recipes.size(), 5000);
        for (int i = 0; i < sample; i++) {
            Object recipe = recipes.get(i);
            List<?> ins = (List<?>) getInputs.invoke(recipe);
            List<?> outs = (List<?>) getOutputs.invoke(recipe);
            if (ins == null || ins.isEmpty()) {
                emptyInputs++;
            }
            if (outs == null || outs.isEmpty()) {
                emptyOutputs++;
            }
            for (Object ing : ins) {
                if (ing == null) {
                    continue;
                }
                @SuppressWarnings("unchecked")
                List<Object> stacks = (List<Object>) ing.getClass().getMethod("getEmiStacks").invoke(ing);
                for (Object s : stacks) {
                    checkedRecipeStacks++;
                    if (s instanceof FrozenEmiStack f && f.mineaero$isFrozen()) {
                        frozenRecipeStacks++;
                    }
                }
            }
        }

        boolean ok = recipes.size() > 1000 && !byOutput.isEmpty() && !byInput.isEmpty() && !index.isEmpty()
                && names != null && tooltips != null && mods != null && aliases != null
                && baked != null && !baked.isEmpty() && handlers != null && !handlers.isEmpty()
                && favs != null && !favs.isEmpty();
        LOG.info("[EMI-SMOKE] trigger={} result={} recipes={} byOutput(planks)={} byInput(planks)={} index={} filtered={} frozenIndex={} bakedSearch={} handlers={} favorites={} lookupHistory={} planksFrozen={} sampleRecipeStacks={} frozenSampleStacks={} sampleEmptyIn={} sampleEmptyOut={}",
                trigger, ok ? "PASS" : "FAIL", recipes.size(), byOutput.size(), byInput.size(), index.size(),
                filtered.size(), frozenIndex, baked == null ? -1 : baked.size(), handlers == null ? -1 : handlers.size(),
                favs == null ? -1 : favs.size(), sidebars == null ? -1 : sidebars.size(), planksFrozen,
                checkedRecipeStacks, frozenRecipeStacks, emptyInputs, emptyOutputs);
    }
}
