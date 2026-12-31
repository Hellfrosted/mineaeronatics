package io.mineaero.core;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.HashMap;
import java.util.Map;
import org.junit.jupiter.api.Test;

class WorldUnloadLeakGuardTest {
    static final class DummyHolder {
        static Object server = new Object();
        static final Map<String, Object> CACHE = new HashMap<>();
        Object instanceValue = new Object();
    }

    static final class DummySingleton {
        static final DummySingleton INSTANCE = new DummySingleton();
        Object server = new Object();
    }

    @Test
    void clearsNonNullStaticFieldOnce() {
        DummyHolder.server = new Object();
        WorldUnloadLeakGuard.Target target =
                new WorldUnloadLeakGuard.Target("dummy", DummyHolder.class.getName(), "server", "test server");
        assertTrue(WorldUnloadLeakGuard.clear(target));
        assertNull(DummyHolder.server);
        assertFalse(WorldUnloadLeakGuard.clear(target));
    }

    @Test
    void ignoresNonStaticField() {
        DummyHolder holder = new DummyHolder();
        Object before = holder.instanceValue;
        WorldUnloadLeakGuard.Target target =
                new WorldUnloadLeakGuard.Target("dummy", DummyHolder.class.getName(), "instanceValue", "test instance");
        assertFalse(WorldUnloadLeakGuard.clear(target));
        assertEquals(before, holder.instanceValue);
    }

    @Test
    void missingClassOrFieldIsIgnored() {
        assertFalse(WorldUnloadLeakGuard.clear(
                new WorldUnloadLeakGuard.Target("none", "no.such.Class", "server", "missing class")));
        assertFalse(WorldUnloadLeakGuard.clear(
                new WorldUnloadLeakGuard.Target("dummy", DummyHolder.class.getName(), "missing", "missing field")));
    }

    @Test
    void clearsNonEmptyStaticMapAndIgnoresEmpty() {
        DummyHolder.CACHE.put("level", new Object());
        WorldUnloadLeakGuard.Target target =
                new WorldUnloadLeakGuard.Target("dummy", DummyHolder.class.getName(), "CACHE", "test cache");
        assertTrue(WorldUnloadLeakGuard.clear(target));
        assertTrue(DummyHolder.CACHE.isEmpty());
        assertFalse(WorldUnloadLeakGuard.clear(target));
    }

    @Test
    void clearsInstanceFieldOnStaticSingletonHolder() {
        DummySingleton.INSTANCE.server = new Object();
        WorldUnloadLeakGuard.Target target = new WorldUnloadLeakGuard.Target(
                "dummy", DummySingleton.class.getName(), "INSTANCE", "server", "test singleton server");
        assertTrue(WorldUnloadLeakGuard.clear(target));
        assertNull(DummySingleton.INSTANCE.server);
        assertFalse(WorldUnloadLeakGuard.clear(target));
    }

    @Test
    void targetListCoversApprovedRoots() {
        assertEquals(19, WorldUnloadLeakGuard.targets().size());
    }
}
