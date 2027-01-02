package io.mineaero.core;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.LongAdder;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/** Allocation counters for EMI ItemEmiStack creation (diagnostic, enabled by -Dmineaero.emi.census=true). */
public final class EmiAllocCounters {
    private static final Logger LOG = LoggerFactory.getLogger("mineaero_core");
    private static final boolean ENABLED = Boolean.getBoolean("mineaero.emi.census");
    private static final LongAdder TOTAL = new LongAdder();
    private static final Map<String, LongAdder> BY_CALLER = new ConcurrentHashMap<>();
    private static final long SAMPLE_MASK = 1023L;

    private EmiAllocCounters() {
    }

    public static void onItemEmiStackCreated() {
        if (!ENABLED) {
            return;
        }
        TOTAL.increment();
        if ((TOTAL.longValue() & SAMPLE_MASK) != 0) {
            return;
        }
        String caller = caller();
        BY_CALLER.computeIfAbsent(caller, k -> new LongAdder()).increment();
    }

    private static String caller() {
        StackTraceElement[] st = new Throwable().getStackTrace();
        // 0 onItemEmiStackCreated, 1 mixin handler, 2 constructor, 3 actual caller
        StringBuilder sb = new StringBuilder();
        int added = 0;
        for (int i = 2; i < st.length && added < 4; i++) {
            String cn = st[i].getClassName();
            if (cn.startsWith("io.mineaero.") || cn.startsWith("java.lang.")) {
                continue;
            }
            if (added++ > 0) {
                sb.append(" <- ");
            }
            sb.append(cn).append('#').append(st[i].getMethodName());
        }
        return sb.toString();
    }

    public static void logSummary() {
        if (!ENABLED) {
            return;
        }
        LOG.info("[EMI-CENSUS] itemEmiStackAllocations total={} sampledCallers(1/1024)={}", TOTAL.longValue(), BY_CALLER);
    }
}
