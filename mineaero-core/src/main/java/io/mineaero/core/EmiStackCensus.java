package io.mineaero.core;

import java.lang.ref.SoftReference;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.Collection;
import java.util.IdentityHashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Diagnostic-only census of live EMI stack instances. Enabled with
 * {@code -Dmineaero.emi.census=true}; runs once at the end of an EMI reload and logs
 * identity-based counts so retention can be attributed to the pool that holds it.
 * Reflection-only: never loads EMI classes unless the client mixin invokes it.
 */
public final class EmiStackCensus {
    private static final Logger LOG = LoggerFactory.getLogger("mineaero_core");
    private static volatile boolean ran = false;

    private EmiStackCensus() {
    }

    public static void runIfEnabled(String trigger) {
        if (!Boolean.getBoolean("mineaero.emi.census")) {
            return;
        }
        synchronized (EmiStackCensus.class) {
            if (ran) {
                return;
            }
            ran = true;
        }
        try {
            run(trigger);
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] failed: {}", t.toString(), t);
        }
    }

    private static void run(String trigger) throws Exception {
        Class<?> stackCls = Class.forName("dev.emi.emi.api.stack.EmiStack");
        Class<?> itemStackCls = Class.forName("dev.emi.emi.api.stack.ItemEmiStack");
        Class<?> ingredientCls = Class.forName("dev.emi.emi.api.stack.EmiIngredient");
        Class<?> tagIngredientCls = Class.forName("dev.emi.emi.api.stack.TagEmiIngredient");
        Class<?> listIngredientCls = Class.forName("dev.emi.emi.api.stack.ListEmiIngredient");

        // Identity maps: stack object -> occurrence counter + tags
        IdentityHashMap<Object, Integer> recipeStacks = new IdentityHashMap<>();
        IdentityHashMap<Object, String> recipeStackWhere = new IdentityHashMap<>();
        IdentityHashMap<Object, Boolean> indexStacks = new IdentityHashMap<>();
        IdentityHashMap<Object, Boolean> keyStacks = new IdentityHashMap<>();
        IdentityHashMap<Object, Boolean> searchStacks = new IdentityHashMap<>();
        IdentityHashMap<Object, Boolean> favoriteStacks = new IdentityHashMap<>();
        IdentityHashMap<Object, Boolean> tmrvSoftStacks = new IdentityHashMap<>();
        IdentityHashMap<Object, Boolean> tmrvIngredientStacks = new IdentityHashMap<>();

        int recipeCount = 0;
        int recipeIngredientCount = 0;
        int recipeStackRefs = 0;
        int ingredientStacksTotal = 0;
        Map<String, Integer> ingredientClassCounts = new LinkedHashMap<>();
        Map<String, Integer> ingredientStackRefsByClass = new LinkedHashMap<>();
        // TagEmiIngredient analysis: ingredient identity -> list size, key identity
        IdentityHashMap<Object, List<Object>> tagIngredientLists = new IdentityHashMap<>();
        IdentityHashMap<Object, Object> tagIngredientKeys = new IdentityHashMap<>();

        // ---- recipes ----
        Object recipesManager = null;
        Map<String, Integer> recipeClassCounts = new LinkedHashMap<>();
        Map<String, Integer> recipeClassStackRefs = new LinkedHashMap<>();
        int inputStackRefs = 0, outputStackRefs = 0, catalystStackRefs = 0;
        try {
            Class<?> emiRecipes = Class.forName("dev.emi.emi.registry.EmiRecipes");
            recipesManager = emiRecipes.getField("manager").get(null);
            Class<?> recipeManagerCls = Class.forName("dev.emi.emi.api.recipe.EmiRecipeManager");
            Class<?> emiRecipeCls = Class.forName("dev.emi.emi.api.recipe.EmiRecipe");
            @SuppressWarnings("unchecked")
            List<Object> recipes = (List<Object>) recipeManagerCls.getMethod("getRecipes").invoke(recipesManager);
            recipeCount = recipes.size();
            Method getInputs = emiRecipeCls.getMethod("getInputs");
            Method getOutputs = emiRecipeCls.getMethod("getOutputs");
            Method getCatalysts = emiRecipeCls.getMethod("getCatalysts");
            Method getStacks = ingredientCls.getMethod("getEmiStacks");
            Field tagKeyField = tagIngredientCls.getField("key");
            for (Object recipe : recipes) {
                if (recipe == null) {
                    continue;
                }
                String rc = recipe.getClass().getName();
                recipeClassCounts.merge(rc, 1, Integer::sum);
                List<?> inputs = (List<?>) getInputs.invoke(recipe);
                List<?> outputs = (List<?>) getOutputs.invoke(recipe);
                List<?> catalysts = (List<?>) getCatalysts.invoke(recipe);
                int rcRefs = 0;
                List<List<?>> lists = new ArrayList<>(3);
                lists.add(inputs);
                lists.add(outputs);
                lists.add(catalysts);
                for (int li = 0; li < 3; li++) {
                    List<?> list = lists.get(li);
                    if (list == null) {
                        continue;
                    }
                    for (Object ing : list) {
                        if (ing == null || !ingredientCls.isInstance(ing)) {
                            continue;
                        }
                        recipeIngredientCount++;
                        String ic = ing.getClass().getName();
                        ingredientClassCounts.merge(ic, 1, Integer::sum);
                        @SuppressWarnings("unchecked")
                        List<Object> stacks = (List<Object>) getStacks.invoke(ing);
                        if (stacks == null) {
                            continue;
                        }
                        ingredientStacksTotal += stacks.size();
                        ingredientStackRefsByClass.merge(ic, stacks.size(), Integer::sum);
                        if (tagIngredientCls.isInstance(ing)) {
                            if (!tagIngredientLists.containsKey(ing)) {
                                tagIngredientLists.put(ing, new ArrayList<>(stacks));
                                tagIngredientKeys.put(ing, tagKeyField.get(ing));
                            }
                        }
                        for (Object stack : stacks) {
                            if (stack == null || !itemStackCls.isInstance(stack)) {
                                continue;
                            }
                            recipeStackRefs++;
                            rcRefs++;
                            if (li == 0) {
                                inputStackRefs++;
                            } else if (li == 1) {
                                outputStackRefs++;
                            } else {
                                catalystStackRefs++;
                            }
                            recipeStacks.merge(stack, 1, Integer::sum);
                            recipeStackWhere.putIfAbsent(stack, ic);
                        }
                    }
                }
                recipeClassStackRefs.merge(rc, rcRefs, Integer::sum);
            }
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] recipes scan failed: {}", t.toString(), t);
        }

        // ---- byInput / byOutput / byWorkstation keys ----
        try {
            if (recipesManager != null) {
                for (String fn : List.of("byInput", "byOutput")) {
                    Field f = recipesManager.getClass().getDeclaredField(fn);
                    f.setAccessible(true);
                    Map<?, ?> map = (Map<?, ?>) f.get(recipesManager);
                    if (map != null) {
                        for (Object k : map.keySet()) {
                            if (k != null && itemStackCls.isInstance(k)) {
                                keyStacks.put(k, Boolean.TRUE);
                            }
                        }
                    }
                }
            }
            Class<?> emiRecipes = Class.forName("dev.emi.emi.registry.EmiRecipes");
            @SuppressWarnings("unchecked")
            Map<?, ?> byWorkstation = (Map<?, ?>) emiRecipes.getField("byWorkstation").get(null);
            if (byWorkstation != null) {
                for (Object k : byWorkstation.keySet()) {
                    if (k != null && itemStackCls.isInstance(k)) {
                        keyStacks.put(k, Boolean.TRUE);
                    }
                }
            }
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] index key scan failed: {}", t.toString());
        }

        // ---- index stacks ----
        try {
            Class<?> stackList = Class.forName("dev.emi.emi.registry.EmiStackList");
            for (String fn : List.of("stacks", "filteredStacks")) {
                @SuppressWarnings("unchecked")
                List<Object> list = (List<Object>) stackList.getField(fn).get(null);
                if (list != null) {
                    for (Object s : list) {
                        if (s != null && itemStackCls.isInstance(s)) {
                            indexStacks.put(s, Boolean.TRUE);
                        }
                    }
                }
            }
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] index scan failed: {}", t.toString());
        }

        // ---- search ----
        try {
            Class<?> search = Class.forName("dev.emi.emi.search.EmiSearch");
            @SuppressWarnings("unchecked")
            Set<Object> baked = (Set<Object>) search.getField("bakedStacks").get(null);
            if (baked != null) {
                for (Object s : baked) {
                    if (s != null && itemStackCls.isInstance(s)) {
                        searchStacks.put(s, Boolean.TRUE);
                    }
                }
            }
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] search scan failed: {}", t.toString());
        }

        // ---- favorites / sidebars ----
        try {
            Class<?> favs = Class.forName("dev.emi.emi.runtime.EmiFavorites");
            for (String fn : List.of("favorites", "syntheticFavorites", "favoriteSidebar")) {
                @SuppressWarnings("unchecked")
                List<Object> list = (List<Object>) favs.getField(fn).get(null);
                if (list != null) {
                    for (Object fav : list) {
                        collectStacksFrom(fav, stackCls, itemStackCls, favoriteStacks, 0);
                    }
                }
            }
            Class<?> sidebars = Class.forName("dev.emi.emi.runtime.EmiSidebars");
            for (String fn : List.of("lookupHistory", "craftables", "craftHistory")) {
                @SuppressWarnings("unchecked")
                List<Object> list = (List<Object>) sidebars.getField(fn).get(null);
                if (list != null) {
                    for (Object ing : list) {
                        if (ing != null && ingredientCls.isInstance(ing)) {
                            @SuppressWarnings("unchecked")
                            List<Object> stacks = (List<Object>) ingredientCls.getMethod("getEmiStacks").invoke(ing);
                            for (Object s : stacks) {
                                if (s != null && itemStackCls.isInstance(s)) {
                                    favoriteStacks.put(s, Boolean.TRUE);
                                }
                            }
                        }
                    }
                }
            }
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] favorites scan failed: {}", t.toString());
        }

        // ---- TMRV soft-cached recipe data ----
        try {
            Class<?> emiRecipes = Class.forName("dev.emi.emi.registry.EmiRecipes");
            Object mgr = emiRecipes.getField("manager").get(null);
            Class<?> recipeManagerCls = Class.forName("dev.emi.emi.api.recipe.EmiRecipeManager");
            @SuppressWarnings("unchecked")
            List<Object> recipes = (List<Object>) recipeManagerCls.getMethod("getRecipes").invoke(mgr);
            int softNonNull = 0;
            for (Object recipe : recipes) {
                if (recipe == null || !recipe.getClass().getName().contains("TMRVRecipe")) {
                    continue;
                }
                try {
                    Field f = recipe.getClass().getDeclaredField("rebuiltRecipeData");
                    f.setAccessible(true);
                    Object ref = f.get(recipe);
                    if (ref instanceof SoftReference<?> sr) {
                        Object data = sr.get();
                        if (data != null) {
                            softNonNull++;
                            collectStacksFrom(data, stackCls, itemStackCls, tmrvSoftStacks, 0);
                        }
                    }
                } catch (NoSuchFieldException ignored) {
                }
            }
            LOG.info("[EMI-CENSUS] tmrv soft-cached recipe data non-null={}", softNonNull);
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] TMRV soft scan failed: {}", t.toString());
        }

        // ---- TMRV ingredient manager ----
        try {
            Class<?> tmrv = Class.forName("dev.nolij.toomanyrecipeviewers.TooManyRecipeViewers");
            Object runtime = tmrv.getField("runtime").get(null);
            if (runtime != null) {
                Object im = runtime.getClass().getField("ingredientManager").get(runtime);
                if (im != null) {
                    for (Field f : im.getClass().getDeclaredFields()) {
                        if (!Collection.class.isAssignableFrom(f.getType()) && !Map.class.isAssignableFrom(f.getType())) {
                            continue;
                        }
                        f.setAccessible(true);
                        Object v = f.get(im);
                        if (v instanceof Collection<?> c) {
                            for (Object o : c) {
                                collectStacksFrom(o, stackCls, itemStackCls, tmrvIngredientStacks, 0);
                            }
                        } else if (v instanceof Map<?, ?> m) {
                            for (Object o : m.values()) {
                                collectStacksFrom(o, stackCls, itemStackCls, tmrvIngredientStacks, 0);
                            }
                        }
                    }
                }
            }
        } catch (Throwable t) {
            LOG.warn("[EMI-CENSUS] TMRV ingredient scan failed: {}", t.toString());
        }

        // ---- union / overlap ----
        IdentityHashMap<Object, Object> union = new IdentityHashMap<>();
        union.putAll(recipeStacks);
        union.putAll(indexStacks);
        union.putAll(keyStacks);
        union.putAll(searchStacks);
        union.putAll(favoriteStacks);
        union.putAll(tmrvSoftStacks);
        union.putAll(tmrvIngredientStacks);

        int recipeOnly = 0;
        int sharedRecipeRefs = 0;
        for (Map.Entry<Object, Integer> e : recipeStacks.entrySet()) {
            if (e.getValue() > 1) {
                sharedRecipeRefs++;
            }
            if (!indexStacks.containsKey(e.getKey()) && !keyStacks.containsKey(e.getKey()) && !searchStacks.containsKey(e.getKey())) {
                recipeOnly++;
            }
        }

        // strict-key duplicate analysis of unique ItemEmiStacks
        Field itemField = itemStackCls.getDeclaredField("item");
        itemField.setAccessible(true);
        Field patchField = itemStackCls.getDeclaredField("componentChanges");
        patchField.setAccessible(true);
        Field amountField = stackCls.getDeclaredField("amount");
        amountField.setAccessible(true);

        Map<StrictKey, List<Object>> strictGroups = new LinkedHashMap<>();
        for (Object s : union.keySet()) {
            Object item = itemField.get(s);
            Object patch = patchField.get(s);
            long amount = amountField.getLong(s);
            StrictKey k = new StrictKey(item, patch, amount);
            strictGroups.computeIfAbsent(k, x -> new ArrayList<>()).add(s);
        }
        int strictGroupsMulti = 0;
        int strictExcess = 0;
        for (List<Object> g : strictGroups.values()) {
            if (g.size() > 1) {
                strictGroupsMulti++;
                strictExcess += g.size() - 1;
            }
        }

        // TagEmiIngredient sharing analysis
        IdentityHashMap<Object, Boolean> uniqueTagStackIds = new IdentityHashMap<>();
        int tagIngredientCount = tagIngredientLists.size();
        long tagStackRefs = 0;
        int tagListsWithShared = 0;
        IdentityHashMap<Object, Boolean> seenTagStackIds = new IdentityHashMap<>();
        int tagDuplicateRefs = 0;
        Map<Object, Integer> tagKeyIngredientCount = new IdentityHashMap<>();
        Map<Object, Integer> tagKeyStackRefs = new IdentityHashMap<>();
        for (Map.Entry<Object, List<Object>> e : tagIngredientLists.entrySet()) {
            List<Object> stacks = e.getValue();
            tagStackRefs += stacks.size();
            Object key = tagIngredientKeys.get(e.getKey());
            tagKeyIngredientCount.merge(key, 1, Integer::sum);
            tagKeyStackRefs.merge(key, stacks.size(), Integer::sum);
            boolean shared = false;
            for (Object s : stacks) {
                if (s == null || !itemStackCls.isInstance(s)) {
                    continue;
                }
                uniqueTagStackIds.put(s, Boolean.TRUE);
                if (seenTagStackIds.put(s, Boolean.TRUE) != null) {
                    tagDuplicateRefs++;
                    shared = true;
                }
            }
            if (shared) {
                tagListsWithShared++;
            }
        }

        LOG.info("[EMI-CENSUS] trigger={} recipes={} recipeIngredients={} ingredientStacksTotal={} recipeStackRefs={} inputs={} outputs={} catalysts={}",
                trigger, recipeCount, recipeIngredientCount, ingredientStacksTotal, recipeStackRefs,
                inputStackRefs, outputStackRefs, catalystStackRefs);
        EmiAllocCounters.logSummary();
        LOG.info("[EMI-CENSUS] uniqueItemEmiStack: union={} recipes={} index={} keys={} search={} favorites={} tmrvSoft={} tmrvIngredient={}",
                union.size(), recipeStacks.size(), indexStacks.size(), keyStacks.size(), searchStacks.size(),
                favoriteStacks.size(), tmrvSoftStacks.size(), tmrvIngredientStacks.size());
        LOG.info("[EMI-CENSUS] recipeStackRefs sharedIdentity(>1 occurrence)={} recipeOnly(not index/key/search)={} strictGroups={} strictGroupsMulti={} strictExcessDup={}",
                sharedRecipeRefs, recipeOnly, strictGroups.size(), strictGroupsMulti, strictExcess);
        LOG.info("[EMI-CENSUS] tagIngredients={} tagStackRefs={} uniqueTagStackIds={} duplicateTagStackRefs={} tagKeys={} tagListsSharing={}",
                tagIngredientCount, tagStackRefs, uniqueTagStackIds.size(), tagDuplicateRefs, tagKeyIngredientCount.size(), tagListsWithShared);
        LOG.info("[EMI-CENSUS] ingredientClasses={}", ingredientClassCounts);
        LOG.info("[EMI-CENSUS] ingredientStackRefsByClass={}", ingredientStackRefsByClass);
        List<Map.Entry<String, Integer>> topRecipes = new ArrayList<>(recipeClassStackRefs.entrySet());
        topRecipes.sort((a, b) -> Integer.compare(b.getValue(), a.getValue()));
        for (int i = 0; i < topRecipes.size() && i < 15; i++) {
            Map.Entry<String, Integer> e = topRecipes.get(i);
            LOG.info("[EMI-CENSUS] topRecipeClass {} recipes={} stackRefs={}", e.getKey(),
                    recipeClassCounts.getOrDefault(e.getKey(), 0), e.getValue());
        }

        // top tag keys by ingredient count / stack refs
        List<Map.Entry<Object, Integer>> topKeys = new ArrayList<>(tagKeyStackRefs.entrySet());
        topKeys.sort((a, b) -> Integer.compare(b.getValue(), a.getValue()));
        int shown = 0;
        for (Map.Entry<Object, Integer> e : topKeys) {
            if (shown++ >= 15) {
                break;
            }
            LOG.info("[EMI-CENSUS] topTagKey {} ingredients={} stackRefs={}", e.getKey(),
                    tagKeyIngredientCount.getOrDefault(e.getKey(), 0), e.getValue());
        }
    }

    private static void collectStacksFrom(Object obj, Class<?> stackCls, Class<?> itemStackCls,
            IdentityHashMap<Object, Boolean> out, int depth) {
        if (obj == null || depth > 3) {
            return;
        }
        if (itemStackCls.isInstance(obj)) {
            out.put(obj, Boolean.TRUE);
            return;
        }
        if (obj instanceof Collection<?> c) {
            for (Object o : c) {
                collectStacksFrom(o, stackCls, itemStackCls, out, depth + 1);
            }
            return;
        }
        if (obj instanceof Object[] arr) {
            for (Object o : arr) {
                collectStacksFrom(o, stackCls, itemStackCls, out, depth + 1);
            }
            return;
        }
        if (obj instanceof Map<?, ?> m) {
            for (Object o : m.values()) {
                collectStacksFrom(o, stackCls, itemStackCls, out, depth + 1);
            }
            return;
        }
        if (obj instanceof SoftReference<?> sr) {
            collectStacksFrom(sr.get(), stackCls, itemStackCls, out, depth + 1);
            return;
        }
        String cn = obj.getClass().getName();
        if (cn.startsWith("java.") || cn.startsWith("net.minecraft.")) {
            return;
        }
        for (Field f : obj.getClass().getDeclaredFields()) {
            if (java.lang.reflect.Modifier.isStatic(f.getModifiers())) {
                continue;
            }
            Class<?> t = f.getType();
            if (!t.isPrimitive() && (Collection.class.isAssignableFrom(t) || Map.class.isAssignableFrom(t)
                    || SoftReference.class.isAssignableFrom(t) || stackCls.isAssignableFrom(t)
                    || t.getName().startsWith("dev.emi.") || t.getName().startsWith("dev.nolij.")
                    || t.getName().startsWith("com.evandev."))) {
                try {
                    f.setAccessible(true);
                    collectStacksFrom(f.get(obj), stackCls, itemStackCls, out, depth + 1);
                } catch (Throwable ignored) {
                }
            }
        }
    }

    private static final class StrictKey {
        private final Object item;
        private final Object patch;
        private final long amount;

        private StrictKey(Object item, Object patch, long amount) {
            this.item = item;
            this.patch = patch;
            this.amount = amount;
        }

        @Override
        public boolean equals(Object o) {
            if (!(o instanceof StrictKey k)) {
                return false;
            }
            return item == k.item && java.util.Objects.equals(patch, k.patch) && amount == k.amount;
        }

        @Override
        public int hashCode() {
            return java.util.Objects.hash(System.identityHashCode(item), patch, amount);
        }
    }
}
