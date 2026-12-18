package io.mineaero.core;

import org.junit.jupiter.api.Test;

import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.atomic.AtomicInteger;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertSame;

class ListingCacheTest {
    @Test
    void loadsEachOwnerAndPathOnce() {
        ListingCache cache = new ListingCache();
        Object firstOwner = new Object();
        Object secondOwner = new Object();
        AtomicInteger loads = new AtomicInteger();

        Map<String, String> first = cache.get(firstOwner, "cc/equipment", () -> {
            loads.incrementAndGet();
            Map<String, String> listed = new HashMap<>();
            listed.put("ntgl:t45/helmet", "loaded");
            return listed;
        });
        Map<String, String> again = cache.get(firstOwner, "cc/equipment", () -> {
            loads.incrementAndGet();
            return Map.of();
        });
        Map<String, String> otherPath = cache.get(firstOwner, "cc/chassis", () -> {
            loads.incrementAndGet();
            return Map.of();
        });
        Map<String, String> otherOwner = cache.get(secondOwner, "cc/equipment", () -> {
            loads.incrementAndGet();
            return Map.of();
        });

        assertSame(first, again);
        assertEquals("loaded", again.get("ntgl:t45/helmet"));
        assertEquals(Map.of(), otherPath);
        assertEquals(Map.of(), otherOwner);
        assertEquals(3, loads.get());
    }
}
