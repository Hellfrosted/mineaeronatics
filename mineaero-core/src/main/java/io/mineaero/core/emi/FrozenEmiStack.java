package io.mineaero.core.emi;

/** Implemented on EMI stacks by EmiStackMixin; frozen stacks return fresh copies from mutators. */
public interface FrozenEmiStack {
    boolean mineaero$isFrozen();

    void mineaero$freeze();
}
