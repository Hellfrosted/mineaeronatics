package dev.emi.emi.api.stack;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
public class ItemEmiStack extends EmiStack {
    private final Item item;
    private final DataComponentPatch componentChanges;
    public ItemEmiStack(ItemStack stack) { this.item = null; this.componentChanges = null; }
    public ItemEmiStack(ItemStack stack, long amount) { this.item = null; this.componentChanges = null; }
    public ItemEmiStack(Item item, DataComponentPatch components, long amount) { this.item = item; this.componentChanges = components; }
    public EmiStack copy() { return this; }
    public boolean isEmpty() { return false; }
    public DataComponentPatch getComponentChanges() { return componentChanges; }
    public java.util.List<EmiStack> getEmiStacks() { return java.util.List.of(this); }
    public Object getKey() { return item; }
    public net.minecraft.resources.ResourceLocation getId() { return null; }
    public void setUnbatchable() {}
}
