package dev.emi.emi.api.stack;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.world.level.material.Fluid;
public class FluidEmiStack extends EmiStack {
    private final Fluid fluid;
    private final DataComponentPatch componentChanges;
    public FluidEmiStack(Fluid fluid, DataComponentPatch componentChanges, long amount) { this.fluid = fluid; this.componentChanges = componentChanges; }
    public EmiStack copy() { return this; }
    public boolean isEmpty() { return false; }
    public DataComponentPatch getComponentChanges() { return componentChanges; }
    public java.util.List<EmiStack> getEmiStacks() { return java.util.List.of(this); }
    public Object getKey() { return fluid; }
    public net.minecraft.resources.ResourceLocation getId() { return null; }
}
