package io.mineaero.core;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.emi.emi.api.stack.EmiStack;
import io.mineaero.core.emi.EmiCanonicalStacks;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;

class EmiDedupeConfigTest {
    @AfterEach
    void clearProperty() {
        System.clearProperty("mineaero.emi.dedupe");
        EmiDedupeConfig.refresh();
    }

    @Test
    void systemPropertyKillSwitchOverridesConfig() {
        System.setProperty("mineaero.emi.dedupe", "false");
        EmiDedupeConfig.refresh();
        assertFalse(EmiDedupeConfig.enabled());

        System.setProperty("mineaero.emi.dedupe", "true");
        EmiDedupeConfig.refresh();
        assertTrue(EmiDedupeConfig.enabled());
    }

    @Test
    void canonicalizerPassesThroughNullEmptyAndNonItemStacks() {
        EmiDedupeConfig.refresh();
        assertNull(EmiCanonicalStacks.canonicalize(null));
        assertSame(EmiStack.EMPTY, EmiCanonicalStacks.canonicalize(EmiStack.EMPTY));
        EmiCanonicalStacks.clear();
        assertNull(EmiCanonicalStacks.lookupTagValues("missing"));
        assertNull(EmiCanonicalStacks.lookupTagRaw("missing"));
    }
}
