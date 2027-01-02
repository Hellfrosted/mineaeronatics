package io.mineaero.core.emi;

import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import java.util.List;

/** Accessor implemented by ListEmiIngredientAccessorMixin. */
public interface ListEmiIngredientAccessor {
    List<? extends EmiIngredient> mineaero$getIngredients();

    void mineaero$setIngredients(List<? extends EmiIngredient> ingredients);

    List<EmiStack> mineaero$getFullList();

    void mineaero$setFullList(List<EmiStack> fullList);
}
