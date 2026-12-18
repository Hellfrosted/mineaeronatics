package io.mineaero.core;

import java.util.HashMap;
import java.util.Map;
import java.util.WeakHashMap;
import java.util.function.Supplier;

/**
 * Caches a resource-directory listing per owning object identity and path.
 * Owners are weakly referenced so entries disappear with their reload's
 * ResourceManager.
 */
public final class ListingCache {
    private final Map<Object, Map<String, Map<?, ?>>> byOwner = new WeakHashMap<>();
    private final Object lock = new Object();

    @SuppressWarnings("unchecked")
    public <K, V> Map<K, V> get(Object owner, String path, Supplier<Map<K, V>> loader) {
        synchronized (lock) {
            Map<String, Map<?, ?>> byPath = byOwner.get(owner);
            if (byPath == null) {
                byPath = new HashMap<>();
                byOwner.put(owner, byPath);
            }
            Map<?, ?> listing = byPath.get(path);
            if (listing == null) {
                listing = loader.get();
                byPath.put(path, listing);
            }
            return (Map<K, V>) listing;
        }
    }
}
