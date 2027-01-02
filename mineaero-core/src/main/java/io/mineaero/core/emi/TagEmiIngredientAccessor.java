package io.mineaero.core.emi;

import dev.emi.emi.api.stack.EmiStack;
import java.util.List;

/** Accessor implemented by TagEmiIngredientAccessorMixin. */
public interface TagEmiIngredientAccessor {
    List<EmiStack> mineaero$getStacks();

    void mineaero$setStacks(List<EmiStack> stacks);
}
