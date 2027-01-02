package io.mineaero.core.emi;

import dev.emi.emi.api.stack.Comparison;
import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import dev.emi.emi.api.stack.FluidEmiStack;
import dev.emi.emi.api.stack.ItemEmiStack;
import dev.emi.emi.api.stack.ListEmiIngredient;
import dev.emi.emi.api.stack.TagEmiIngredient;
import io.mineaero.core.EmiDedupeConfig;
import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.concurrent.ConcurrentHashMap;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.world.item.ItemStack;

/**
 * Client-only canonical stack cache and copy-on-write helpers for EMI.
 *
 * <p>Canonical stacks are frozen: their mutators return fresh mutable copies. Only stacks with
 * default chance (1.0), empty remainder and DEFAULT comparison are canonicalized, keyed by
 * (item|fluid, componentChanges, amount). All caches are cleared on every EMI reload.
 */
public final class EmiCanonicalStacks {
    private static volatile ConcurrentHashMap<CanonicalKey, EmiStack> cache = new ConcurrentHashMap<>();
    private static volatile ConcurrentHashMap<Object, List<EmiStack>> tagValuesCache = new ConcurrentHashMap<>();
    private static volatile ConcurrentHashMap<Object, List<EmiStack>> tagRawCache = new ConcurrentHashMap<>();

    private EmiCanonicalStacks() {
    }

    public static void clear() {
        cache = new ConcurrentHashMap<>();
        tagValuesCache = new ConcurrentHashMap<>();
        tagRawCache = new ConcurrentHashMap<>();
    }

    public static void clearTagCaches() {
        tagValuesCache = new ConcurrentHashMap<>();
        tagRawCache = new ConcurrentHashMap<>();
    }

    public static boolean isFrozen(EmiStack stack) {
        return stack != null && ((FrozenEmiStack) (Object) stack).mineaero$isFrozen();
    }

    public static EmiStack copyIfFrozen(EmiStack stack) {
        return isFrozen(stack) ? stack.copy() : stack;
    }

    /** Returns a frozen canonical instance for an equivalent default stack, or the input. */
    public static EmiStack canonicalize(EmiStack stack) {
        if (!EmiDedupeConfig.enabled() || stack == null || stack == EmiStack.EMPTY || stack.isEmpty()) {
            return stack;
        }
        if (isFrozen(stack)) {
            return stack;
        }
        boolean item = stack instanceof ItemEmiStack;
        boolean fluid = stack instanceof FluidEmiStack;
        if (!item && !fluid) {
            return stack;
        }
        if (stack.getChance() != 1.0f || !stack.getRemainder().isEmpty()) {
            return stack;
        }
        Comparison comparison = ((EmiStackAccessor) (Object) stack).mineaero$getComparison();
        if (comparison != Comparison.DEFAULT_COMPARISON) {
            return stack;
        }
        Object key = stack.getKey();
        if (key == null) {
            return stack;
        }
        DataComponentPatch patch = stack.getComponentChanges();
        if (patch == null) {
            return stack;
        }
        CanonicalKey ck = new CanonicalKey(key, patch, stack.getAmount(), fluid);
        EmiStack existing = cache.get(ck);
        if (existing != null) {
            EmiDedupeMetrics.CANONICAL_HITS.increment();
            return existing;
        }
        ((FrozenEmiStack) (Object) stack).mineaero$freeze();
        EmiStack prev = cache.putIfAbsent(ck, stack);
        if (prev != null) {
            EmiDedupeMetrics.CANONICAL_HITS.increment();
            return prev;
        }
        EmiDedupeMetrics.CANONICAL_CREATED.increment();
        return stack;
    }

    /** Like canonicalize() but falls back to a copy for non-default/non-item stacks (recipe index keys). */
    public static EmiStack canonicalOrCopy(EmiStack stack) {
        if (stack == null) {
            return null;
        }
        if (!EmiDedupeConfig.enabled()) {
            return stack.copy();
        }
        EmiStack canonical = canonicalize(stack);
        if (canonical != stack || isFrozen(canonical)) {
            return canonical;
        }
        return stack.copy();
    }

    /** Factory used by redirected EmiStack.of NEW instructions to avoid allocating cache hits. */
    public static ItemEmiStack createItem(ItemStack stack) {
        if (!EmiDedupeConfig.enabled() || stack == null || stack.isEmpty()) {
            return new ItemEmiStack(stack);
        }
        return createItem(stack.getItem(), stack.getComponentsPatch(), stack.getCount());
    }

    public static ItemEmiStack createItem(ItemStack stack, long amount) {
        if (!EmiDedupeConfig.enabled() || stack == null || stack.isEmpty()) {
            return new ItemEmiStack(stack, amount);
        }
        return createItem(stack.getItem(), stack.getComponentsPatch(), amount);
    }

    public static ItemEmiStack createItem(net.minecraft.world.item.Item item, DataComponentPatch patch, long amount) {
        if (!EmiDedupeConfig.enabled() || item == null || patch == null) {
            return new ItemEmiStack(item, patch, amount);
        }
        CanonicalKey key = new CanonicalKey(item, patch, amount, false);
        EmiStack existing = cache.get(key);
        if (existing != null) {
            EmiDedupeMetrics.CANONICAL_HITS.increment();
            return (ItemEmiStack) existing;
        }
        ItemEmiStack created = new ItemEmiStack(item, patch, amount);
        if (created.isEmpty()) {
            return created;
        }
        ((FrozenEmiStack) (Object) created).mineaero$freeze();
        EmiStack prev = cache.putIfAbsent(key, created);
        if (prev != null) {
            EmiDedupeMetrics.CANONICAL_HITS.increment();
            return (ItemEmiStack) prev;
        }
        EmiDedupeMetrics.CANONICAL_CREATED.increment();
        return created;
    }

    public static FluidEmiStack createFluid(net.minecraft.world.level.material.Fluid fluid, DataComponentPatch patch, long amount) {
        if (!EmiDedupeConfig.enabled() || fluid == null || patch == null) {
            return new FluidEmiStack(fluid, patch, amount);
        }
        CanonicalKey key = new CanonicalKey(fluid, patch, amount, true);
        EmiStack existing = cache.get(key);
        if (existing != null) {
            EmiDedupeMetrics.CANONICAL_HITS.increment();
            return (FluidEmiStack) existing;
        }
        FluidEmiStack created = new FluidEmiStack(fluid, patch, amount);
        ((FrozenEmiStack) (Object) created).mineaero$freeze();
        EmiStack prev = cache.putIfAbsent(key, created);
        if (prev != null) {
            EmiDedupeMetrics.CANONICAL_HITS.increment();
            return (FluidEmiStack) prev;
        }
        EmiDedupeMetrics.CANONICAL_CREATED.increment();
        return created;
    }

    public static EmiIngredient canonicalizeIngredient(EmiIngredient ingredient) {
        if (ingredient instanceof EmiStack stack) {
            return canonicalize(stack);
        }
        return ingredient;
    }

    public static List<EmiStack> cachedTagValues(Object key, List<EmiStack> computed) {
        if (!EmiDedupeConfig.enabled() || key == null || computed == null || !allFrozenOrEmpty(computed)) {
            return computed;
        }
        List<EmiStack> existing = tagValuesCache.get(key);
        if (existing != null) {
            EmiDedupeMetrics.TAG_VALUES_HITS.increment();
            return existing;
        }
        EmiDedupeMetrics.TAG_VALUES_MISSES.increment();
        List<EmiStack> prev = tagValuesCache.putIfAbsent(key, computed);
        return prev != null ? prev : computed;
    }

    public static List<EmiStack> lookupTagValues(Object key) {
        return tagValuesCache.get(key);
    }

    public static List<EmiStack> cachedTagRaw(Object key, List<EmiStack> computed) {
        if (!EmiDedupeConfig.enabled() || key == null || computed == null || !allFrozenOrEmpty(computed)) {
            return computed;
        }
        List<EmiStack> existing = tagRawCache.get(key);
        if (existing != null) {
            EmiDedupeMetrics.TAG_RAW_HITS.increment();
            return existing;
        }
        EmiDedupeMetrics.TAG_RAW_MISSES.increment();
        List<EmiStack> prev = tagRawCache.putIfAbsent(key, computed);
        return prev != null ? prev : computed;
    }

    public static List<EmiStack> lookupTagRaw(Object key) {
        return tagRawCache.get(key);
    }

    private static boolean allFrozenOrEmpty(List<EmiStack> list) {
        for (EmiStack stack : list) {
            if (stack != null && stack != EmiStack.EMPTY && !isFrozen(stack)) {
                return false;
            }
        }
        return true;
    }

    /** Copy-on-write detach for ingredient wrappers; returns a private/mutable equivalent. */
    public static EmiIngredient detachIngredient(EmiIngredient ingredient) {
        if (ingredient == null) {
            return null;
        }
        if (ingredient instanceof TagEmiIngredient tag) {
            detachTag(tag);
            return tag;
        }
        if (ingredient instanceof ListEmiIngredient list) {
            detachList(list);
            return list;
        }
        if (ingredient instanceof EmiStack stack && isFrozen(stack)) {
            EmiDedupeMetrics.DETACHES.increment();
            return stack.copy();
        }
        return ingredient;
    }

    public static EmiIngredient copyDetached(EmiIngredient ingredient) {
        if (ingredient == null) {
            return null;
        }
        EmiIngredient copy = ingredient.copy();
        if (copy instanceof EmiStack stack && isFrozen(stack)) {
            return stack.copy();
        }
        detachIngredient(copy);
        return copy;
    }

    private static void detachTag(TagEmiIngredient tag) {
        TagEmiIngredientAccessor accessor = (TagEmiIngredientAccessor) (Object) tag;
        List<EmiStack> stacks = accessor.mineaero$getStacks();
        if (stacks == null || !containsFrozenStack(stacks)) {
            return;
        }
        List<EmiStack> copy = new ArrayList<>(stacks.size());
        for (EmiStack stack : stacks) {
            copy.add(stack == null || stack == EmiStack.EMPTY || !isFrozen(stack) ? stack : stack.copy());
        }
        accessor.mineaero$setStacks(copy);
        EmiDedupeMetrics.DETACHES.increment();
    }

    private static void detachList(ListEmiIngredient list) {
        ListEmiIngredientAccessor accessor = (ListEmiIngredientAccessor) (Object) list;
        List<? extends EmiIngredient> ingredients = accessor.mineaero$getIngredients();
        if (ingredients == null || !containsFrozenIngredient(ingredients)) {
            return;
        }
        List<EmiIngredient> copy = new ArrayList<>(ingredients.size());
        for (EmiIngredient ingredient : ingredients) {
            EmiIngredient detached = detachIngredient(ingredient);
            copy.add(detached);
        }
        accessor.mineaero$setIngredients(copy);
        List<EmiStack> fullList = copy.stream().flatMap(i -> i.getEmiStacks().stream()).toList();
        accessor.mineaero$setFullList(fullList);
        EmiDedupeMetrics.DETACHES.increment();
    }

    private static boolean containsFrozenStack(List<EmiStack> stacks) {
        for (EmiStack stack : stacks) {
            if (isFrozen(stack)) {
                return true;
            }
        }
        return false;
    }

    private static boolean containsFrozenIngredient(List<? extends EmiIngredient> ingredients) {
        for (EmiIngredient ingredient : ingredients) {
            if (ingredient instanceof EmiStack stack && isFrozen(stack)) {
                return true;
            }
            if (ingredient != null && ingredient.getEmiStacks() != null && containsFrozenStack(ingredient.getEmiStacks())) {
                return true;
            }
        }
        return false;
    }

    /** Fresh mutable remainder stack (never a frozen canonical instance). */
    public static EmiStack mutableRemainder(ItemStack remainder) {
        EmiStack stack = EmiStack.of(remainder);
        return stack == null ? EmiStack.EMPTY : stack.copy();
    }

    /**
     * Detach catalyst ingredients in an EmiWorldInteractionRecipe / EmiFermentationRecipe builder
     * before their constructor sets self-remainders on catalyst stacks.
     */
    public static void detachCatalysts(Object builder) {
        if (!EmiDedupeConfig.enabled() || builder == null) {
            return;
        }
        for (String fieldName : List.of("left", "right")) {
            try {
                Field field = builder.getClass().getDeclaredField(fieldName);
                field.setAccessible(true);
                Object value = field.get(builder);
                if (!(value instanceof List<?> list)) {
                    continue;
                }
                @SuppressWarnings("unchecked")
                List<Object> mutable = (List<Object>) list;
                for (int i = 0; i < mutable.size(); i++) {
                    Object entry = mutable.get(i);
                    if (entry == null) {
                        continue;
                    }
                    Method stackMethod = entry.getClass().getMethod("stack");
                    Method catalystMethod = entry.getClass().getMethod("catalyst");
                    stackMethod.setAccessible(true);
                    catalystMethod.setAccessible(true);
                    boolean catalyst = (Boolean) catalystMethod.invoke(entry);
                    if (!catalyst) {
                        continue;
                    }
                    EmiIngredient ingredient = (EmiIngredient) stackMethod.invoke(entry);
                    EmiIngredient detached = detachIngredient(ingredient);
                    if (detached != ingredient) {
                        Method mutatorMethod = entry.getClass().getMethod("mutator");
                        mutatorMethod.setAccessible(true);
                        Object mutator = mutatorMethod.invoke(entry);
                        Constructor<?> ctor = entry.getClass().getDeclaredConstructors()[0];
                        ctor.setAccessible(true);
                        mutable.set(i, ctor.newInstance(detached, true, mutator));
                    }
                }
            } catch (Throwable ignored) {
                // fail-open: leave builder untouched
            }
        }
    }

    private static final class CanonicalKey {
        private final Object key;
        private final DataComponentPatch patch;
        private final long amount;
        private final boolean fluid;
        private final int hash;

        private CanonicalKey(Object key, DataComponentPatch patch, long amount, boolean fluid) {
            this.key = key;
            this.patch = patch;
            this.amount = amount;
            this.fluid = fluid;
            int h = System.identityHashCode(key);
            h = 31 * h + (patch == DataComponentPatch.EMPTY ? 0 : patch.hashCode());
            h = 31 * h + Long.hashCode(amount);
            h = 31 * h + (fluid ? 1 : 0);
            this.hash = h;
        }

        @Override
        public boolean equals(Object o) {
            if (!(o instanceof CanonicalKey other)) {
                return false;
            }
            return key == other.key && amount == other.amount && fluid == other.fluid
                    && (patch == other.patch || Objects.equals(patch, other.patch));
        }

        @Override
        public int hashCode() {
            return hash;
        }
    }
}
