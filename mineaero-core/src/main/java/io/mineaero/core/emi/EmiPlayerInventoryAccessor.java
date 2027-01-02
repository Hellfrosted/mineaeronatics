package io.mineaero.core.emi;

import dev.emi.emi.api.stack.EmiStack;
import java.util.Map;

/** Accessor implemented by EmiPlayerInventoryAccessorMixin. */
public interface EmiPlayerInventoryAccessor {
    Map<EmiStack, EmiStack> mineaero$getInventory();
}
