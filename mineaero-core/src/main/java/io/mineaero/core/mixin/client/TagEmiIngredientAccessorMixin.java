package io.mineaero.core.mixin.client;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.emi.TagEmiIngredientAccessor;
import java.util.List;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(targets = "dev.emi.emi.api.stack.TagEmiIngredient", remap = false)
public interface TagEmiIngredientAccessorMixin extends TagEmiIngredientAccessor {
    @Override
    @Accessor("stacks")
    List<EmiStack> mineaero$getStacks();

    @Override
    @Accessor("stacks")
    void mineaero$setStacks(List<EmiStack> stacks);
}
