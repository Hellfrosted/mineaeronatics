package dev.emi.emi.api.stack;
import java.util.List;
public class ListEmiIngredient implements EmiIngredient {
    private final List<? extends EmiIngredient> ingredients;
    private final List<EmiStack> fullList;
    private long amount;
    private float chance = 1.0f;
    public ListEmiIngredient(List<? extends EmiIngredient> ingredients, long amount) { this.ingredients = ingredients; this.fullList = List.of(); this.amount = amount; }
    public List<EmiStack> getEmiStacks() { return fullList; }
    public List<? extends EmiIngredient> getIngredients() { return ingredients; }
    public EmiIngredient copy() { return this; }
    public long getAmount() { return amount; }
    public EmiIngredient setAmount(long amount) { this.amount = amount; return this; }
    public float getChance() { return chance; }
    public EmiIngredient setChance(float chance) { this.chance = chance; return this; }
}
