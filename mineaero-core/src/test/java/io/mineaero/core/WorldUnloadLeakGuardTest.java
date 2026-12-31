package io.mineaero.core;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

class WorldUnloadLeakGuardTest {
    static final class DummyHolder {
        static Object server = new Object();
        Object instanceValue = new Object();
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
    void targetListCoversApprovedRoots() {
        assertEquals(4, WorldUnloadLeakGuard.targets().size());
    }
}
