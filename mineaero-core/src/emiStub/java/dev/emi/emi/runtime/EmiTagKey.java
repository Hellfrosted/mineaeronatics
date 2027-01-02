package dev.emi.emi.runtime;
import java.util.List;
import net.minecraft.core.Registry;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.tags.TagKey;
public class EmiTagKey<T> {
    public TagKey<T> raw() { return null; }
    public ResourceLocation id() { return null; }
    public Registry<T> registry() { return null; }
    public List<T> getList() { return null; }
}
