package dev.emi.emi.api.stack;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponentPatch;
public interface EmiRegistryAdapter<T> {
    Registry<T> getRegistry();
    EmiStack of(T value, DataComponentPatch componentChanges, long amount);
}
