package io.mineaero.core.emi;

import io.mineaero.core.EmiDedupeConfig;
import java.util.concurrent.atomic.LongAdder;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/** Hit/miss counters for the EMI canonical stack + tag cache. */
public final class EmiDedupeMetrics {
    private static final Logger LOG = LoggerFactory.getLogger("mineaero_core");
    public static final LongAdder CANONICAL_HITS = new LongAdder();
    public static final LongAdder CANONICAL_CREATED = new LongAdder();
    public static final LongAdder TAG_VALUES_HITS = new LongAdder();
    public static final LongAdder TAG_VALUES_MISSES = new LongAdder();
    public static final LongAdder TAG_RAW_HITS = new LongAdder();
    public static final LongAdder TAG_RAW_MISSES = new LongAdder();
    public static final LongAdder DETACHES = new LongAdder();

    private EmiDedupeMetrics() {
    }

    public static void logSummary() {
        if (!EmiDedupeConfig.enabled() || !EmiDedupeConfig.logMetrics()) {
            return;
        }
        LOG.info("[EMI-DEDUPE] canonical: hits={} created={} | tagValues: hits={} misses={} | tagRaw: hits={} misses={} | detaches={}",
                CANONICAL_HITS.sum(), CANONICAL_CREATED.sum(),
                TAG_VALUES_HITS.sum(), TAG_VALUES_MISSES.sum(),
                TAG_RAW_HITS.sum(), TAG_RAW_MISSES.sum(), DETACHES.sum());
    }
}
