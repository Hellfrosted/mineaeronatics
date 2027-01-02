package dev.emi.emi.api.stack;
import java.util.List;
import java.util.function.Function;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.core.component.DataComponentType;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.material.Fluid;
public abstract class EmiStack implements EmiIngredient {
    public static final EmiStack EMPTY = new EmptyEmiStack();
    protected Comparison comparison = Comparison.DEFAULT_COMPARISON;
    protected long amount = 1L;
    protected float chance = 1.0f;
    public EmiStack getRemainder() { return EMPTY; }
    public EmiStack setRemainder(EmiStack stack) { return this; }
    public EmiStack comparison(Function<Comparison, Comparison> comparison) { return this; }
    public EmiStack comparison(Comparison comparison) { return this; }
    public abstract EmiStack copy();
    public abstract boolean isEmpty();
    public long getAmount() { return amount; }
    public EmiStack setAmount(long amount) { this.amount = amount; return this; }
    public float getChance() { return chance; }
    public EmiStack setChance(float chance) { this.chance = chance; return this; }
    public abstract DataComponentPatch getComponentChanges();
    public abstract Object getKey();
    public abstract ResourceLocation getId();
    public ItemStack getItemStack() { return ItemStack.EMPTY; }
    public boolean isEqual(EmiStack stack) { return false; }
    public boolean isEqual(EmiStack stack, Comparison comparison) { return false; }
    public static EmiStack of(ItemStack stack) { return null; }
    public static EmiStack of(ItemStack stack, long amount) { return null; }
    public static EmiStack of(ItemLike item) { return null; }
    public static EmiStack of(ItemLike item, long amount) { return null; }
    public static EmiStack of(ItemLike item, DataComponentPatch componentChanges) { return null; }
    public static EmiStack of(ItemLike item, DataComponentPatch componentChanges, long amount) { return null; }
    public static EmiStack of(Fluid fluid) { return null; }
    public static EmiStack of(Fluid fluid, long amount) { return null; }
    public static EmiStack of(Fluid fluid, DataComponentPatch componentChanges) { return null; }
    public static EmiStack of(Fluid fluid, DataComponentPatch componentChanges, long amount) { return null; }
}
