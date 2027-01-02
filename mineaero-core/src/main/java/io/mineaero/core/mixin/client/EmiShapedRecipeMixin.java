package io.mineaero.core.mixin.client;

import dev.emi.emi.EmiPort;
import dev.emi.emi.EmiUtil;
import dev.emi.emi.api.stack.EmiIngredient;
import dev.emi.emi.api.stack.EmiStack;
import dev.emi.emi.runtime.EmiLog;
import io.mineaero.core.EmiDedupeConfig;
import io.mineaero.core.emi.EmiCanonicalStacks;
import java.util.List;
import net.minecraft.world.inventory.TransientCraftingContainer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.crafting.CraftingInput;
import net.minecraft.world.item.crafting.CraftingRecipe;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Copy-on-write remainder assignment for crafting ingredients (shared canonical/tag stacks). */
@Mixin(targets = "dev.emi.emi.recipe.EmiShapedRecipe", remap = false)
public abstract class EmiShapedRecipeMixin {
    @Inject(method = "setRemainders(Ljava/util/List;Lnet/minecraft/world/item/crafting/CraftingRecipe;)V",
            at = @At("HEAD"), cancellable = true)
    private static void mineaero$setRemainders(List<EmiIngredient> input, CraftingRecipe recipe, CallbackInfo ci) {
        if (!EmiDedupeConfig.enabled()) {
            return;
        }
        ci.cancel();
        try {
            TransientCraftingContainer inv = EmiUtil.getCraftingInventory();
            for (int i = 0; i < input.size(); i++) {
                EmiIngredient ing = input.get(i);
                if (ing == null || ing.isEmpty()) {
                    continue;
                }
                for (int j = 0; j < input.size(); j++) {
                    if (j == i) {
                        continue;
                    }
                    EmiIngredient other = input.get(j);
                    if (other == null || other.isEmpty()) {
                        continue;
                    }
                    inv.setItem(j, other.getEmiStacks().get(0).getItemStack().copy());
                }
                List<EmiStack> stacks = ing.getEmiStacks();
                for (int si = 0; si < stacks.size(); si++) {
                    EmiStack stack = stacks.get(si);
                    inv.setItem(i, stack.getItemStack().copy());
                    CraftingInput cri = CraftingInput.of(inv.getWidth(), inv.getHeight(), inv.getItems());
                    if (cri.width() > 3 || cri.height() > 3) {
                        continue;
                    }
                    ItemStack remainder = recipe.getRemainingItems(cri).get(i / 3 * cri.width() + i % 3);
                    if (remainder.isEmpty()) {
                        continue;
                    }
                    EmiStack remainderStack = EmiCanonicalStacks.mutableRemainder(remainder);
                    if (ing instanceof EmiStack es) {
                        if (EmiCanonicalStacks.isFrozen(es)) {
                            EmiStack copy = es.copy();
                            copy.setRemainder(remainderStack);
                            try {
                                input.set(i, copy);
                            } catch (UnsupportedOperationException ignored) {
                                // immutable input list: nothing else can be mutated safely
                            }
                            ing = copy;
                            stacks = ing.getEmiStacks();
                        } else {
                            stack.setRemainder(remainderStack);
                        }
                    } else {
                        EmiCanonicalStacks.detachIngredient(ing);
                        stacks = ing.getEmiStacks();
                        if (si < stacks.size()) {
                            stacks.get(si).setRemainder(remainderStack);
                        }
                    }
                }
                inv.clearContent();
            }
        } catch (Exception e) {
            EmiLog.error("Exception thrown setting remainders for " + EmiPort.getId(recipe), e);
        }
    }
}
