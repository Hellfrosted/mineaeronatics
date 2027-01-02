package dev.emi.emi.api.stack;
import java.util.List;
import net.minecraft.tags.TagKey;
public class TagEmiIngredient implements EmiIngredient {
    public final TagKey<?> key;
    private List<EmiStack> stacks;
    private long amount;
    private float chance = 1.0f;
    public TagEmiIngredient(TagKey<?> key, long amount) { this.key = key; this.amount = amount; }
    public List<EmiStack> getEmiStacks() { return stacks; }
    public EmiIngredient copy() { return this; }
    public long getAmount() { return amount; }
    public EmiIngredient setAmount(long amount) { this.amount = amount; return this; }
    public float getChance() { return chance; }
    public EmiIngredient setChance(float chance) { this.chance = chance; return this; }
}
