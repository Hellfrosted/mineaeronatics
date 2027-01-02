package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.emi.ListEmiIngredientAccessor;
import java.util.List;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Mutable;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(targets = "dev.emi.emi.api.stack.ListEmiIngredient", remap = false)
public interface ListEmiIngredientAccessorMixin extends ListEmiIngredientAccessor {
    @Override
    @Mutable
    @Accessor("ingredients")
    List<? extends EmiIngredient> mineaero$getIngredients();

    @Override
    @Mutable
    @Accessor("ingredients")
    void mineaero$setIngredients(List<? extends EmiIngredient> ingredients);

    @Override
    @Mutable
    @Accessor("fullList")
    List<EmiStack> mineaero$getFullList();

    @Override
    @Mutable
    @Accessor("fullList")
    void mineaero$setFullList(List<EmiStack> fullList);
}
