package dev.emi.emi.api.stack;
import java.util.List;
import net.minecraft.tags.TagKey;
import net.minecraft.world.item.crafting.Ingredient;
public interface EmiIngredient {
    List<EmiStack> getEmiStacks();
    default boolean isEmpty() { return getEmiStacks().isEmpty(); }
    EmiIngredient copy();
    long getAmount();
    EmiIngredient setAmount(long amount);
    float getChance();
    EmiIngredient setChance(float chance);
    static <T> EmiIngredient of(TagKey<T> key) { return null; }
    static <T> EmiIngredient of(TagKey<T> key, long amount) { return null; }
    static EmiIngredient of(Ingredient ingredient) { return null; }
    static EmiIngredient of(Ingredient ingredient, long amount) { return null; }
    static EmiIngredient of(List<? extends EmiIngredient> list) { return null; }
    static EmiIngredient of(List<? extends EmiIngredient> list, long amount) { return null; }
}
