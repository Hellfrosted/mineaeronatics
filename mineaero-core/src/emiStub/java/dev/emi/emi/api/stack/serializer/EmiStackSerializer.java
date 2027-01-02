package dev.emi.emi.api.stack.serializer;
import com.google.gson.JsonElement;
import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.resources.ResourceLocation;
public interface EmiStackSerializer<T extends EmiStack> extends EmiIngredientSerializer<T> {
    EmiStack create(ResourceLocation id, DataComponentPatch componentChanges, long amount);
    default EmiIngredient deserialize(JsonElement element) { return null; }
}
