package dev.emi.emi.api.recipe;
import java.util.List;
import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
public interface EmiRecipe {
    List<EmiIngredient> getInputs();
    default List<EmiIngredient> getCatalysts() { return List.of(); }
    List<EmiStack> getOutputs();
}
