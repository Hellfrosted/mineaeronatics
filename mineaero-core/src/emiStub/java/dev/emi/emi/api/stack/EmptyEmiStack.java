package dev.emi.emi.api.stack;
public class EmptyEmiStack extends EmiStack {
    public java.util.List<EmiStack> getEmiStacks() { return java.util.List.of(this); }
    public EmiStack copy() { return this; }
    public boolean isEmpty() { return true; }
    public net.minecraft.core.component.DataComponentPatch getComponentChanges() { return net.minecraft.core.component.DataComponentPatch.EMPTY; }
    public Object getKey() { return null; }
    public net.minecraft.resources.ResourceLocation getId() { return null; }
}
