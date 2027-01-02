package dev.emi.emi;
import dev.emi.emi.api.stack.Comparison;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.material.Fluid;
public final class EmiPort {
    public static Registry<Item> getItemRegistry() { return null; }
    public static Registry<Fluid> getFluidRegistry() { return null; }
    public static ResourceLocation getId(Object recipe) { return null; }
    public static Comparison compareStrict() { return Comparison.DEFAULT_COMPARISON; }
    public static DataComponentPatch emptyExtraData() { return DataComponentPatch.EMPTY; }
}
