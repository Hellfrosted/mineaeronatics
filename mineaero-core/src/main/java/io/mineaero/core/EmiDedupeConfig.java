package io.mineaero.core;

/**
 * Runtime kill-switch for the client-only EMI stack dedupe/lazy-stack optimization.
 * Defaults to enabled; can be disabled from config or {@code -Dmineaero.emi.dedupe=false}.
 * Never references EMI classes so it is safe on the dedicated server.
 */
public final class EmiDedupeConfig {
    private static volatile boolean enabled = true;
    private static volatile boolean logMetrics = true;

    private EmiDedupeConfig() {
    }

    public static void refresh() {
        boolean e = true;
        boolean l = true;
        try {
            e = MineaeroConfig.EMI_STACK_DEDUPE_ENABLED.get();
            l = MineaeroConfig.EMI_STACK_DEDUPE_LOG_METRICS.get();
        } catch (Throwable ignored) {
            // config not loaded yet: keep defaults
        }
        String prop = System.getProperty("mineaero.emi.dedupe");
        if ("false".equalsIgnoreCase(prop)) {
            e = false;
        } else if ("true".equalsIgnoreCase(prop)) {
            e = true;
        }
        enabled = e;
        logMetrics = l;
    }

    public static boolean enabled() {
        return enabled;
    }

    public static boolean logMetrics() {
        return logMetrics;
    }
}
