package dev.emi.emi.registry;
import java.util.List;
import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import dev.emi.emi.runtime.EmiTagKey;
public class EmiTags {
    public static <T> List<EmiStack> getValues(EmiTagKey<T> key) { return null; }
    public static <T> List<EmiStack> getRawValues(EmiTagKey<T> key) { return null; }
    public static <T> EmiIngredient getIngredient(Class<T> clazz, List<EmiStack> stacks, long amount) { return null; }
    public static void reload() {}
}
