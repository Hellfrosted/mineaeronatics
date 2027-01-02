package dev.emi.emi.registry;
import java.util.List;
import java.util.Map;
import dev.emi.emi.api.recipe.EmiRecipe;
import dev.emi.emi.api.stack.EmiStack;
public class EmiRecipes {
    public static volatile Object manager;
    public static Map<EmiStack, List<EmiRecipe>> byWorkstation;
}
