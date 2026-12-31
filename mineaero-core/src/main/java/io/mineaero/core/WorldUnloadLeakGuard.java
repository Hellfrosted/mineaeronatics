package io.mineaero.core;

import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.util.List;
import java.util.function.Consumer;
import net.neoforged.bus.api.EventPriority;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.server.ServerStoppedEvent;
import net.neoforged.neoforge.event.server.ServerStoppingEvent;

/**
 * Fail-soft cleanup of static server/world references that some mods leave behind after a world
 * stops. Retaining one {@code MinecraftServer} or {@code ServerLevel} in a static field keeps
 * the whole integrated server (all dimensions, chunk caches and players) alive after quitting
 * to the title screen, so re-entering a world compounds the retained heap. The guard runs at
 * {@link EventPriority#LOWEST} on {@link ServerStoppingEvent} and {@link ServerStoppedEvent},
 * after the mods' own save/stop handlers, and only nulls fields that are non-null. Missing mods
 * or renamed fields are ignored silently; reflection errors are logged once and never thrown.
 */
public final class WorldUnloadLeakGuard {
    private static volatile Consumer<String> infoSink = message -> {};
    private static volatile Consumer<String> warnSink = message -> {};

    /** One static field to null when a world stops. */
    record Target(String modId, String className, String fieldName, String what) {
    }

    static final List<Target> TARGETS = List.of(
            new Target(
                    "aeroclaims",
                    "com.mapter.aeroclaims.sublevel.RegisteredSublevelManager",
                    "server",
                    "registered sublevel manager server"),
            new Target(
                    "aeroclaims",
                    "com.mapter.aeroclaims.sublevel.UnregisteredSublevelManager",
                    "server",
                    "unregistered sublevel manager server"),
            new Target(
                    "openpartiesandclaims",
                    "xaero.pac.common.event.CommonEvents",
                    "lastServerStarted",
                    "Open Parties and Claims last server"),
            new Target(
                    "neruina",
                    "com.bawnorton.neruina.handler.PersitanceHandler",
                    "level",
                    "Neruina persistence level"));

    private WorldUnloadLeakGuard() {
    }

    /** Registers the guard on the NeoForge event bus for both client and dedicated server. */
    public static void install() {
        NeoForge.EVENT_BUS.addListener(EventPriority.LOWEST, WorldUnloadLeakGuard::onServerStopping);
        NeoForge.EVENT_BUS.addListener(EventPriority.LOWEST, WorldUnloadLeakGuard::onServerStopped);
    }

    /** Registers the guard and routes its messages through the mod logger. */
    public static void install(Consumer<String> info, Consumer<String> warn) {
        if (info != null) {
            infoSink = info;
        }
        if (warn != null) {
            warnSink = warn;
        }
        install();
    }

    static void onServerStopping(ServerStoppingEvent event) {
        clearAll();
    }

    static void onServerStopped(ServerStoppedEvent event) {
        clearAll();
    }

    static int clearAll() {
        int cleared = 0;
        for (Target target : TARGETS) {
            if (clear(target)) {
                cleared++;
            }
        }
        return cleared;
    }

    /** Loads a mod class from the game layer, falling back to the context class loader. */
    private static Class<?> loadClass(String name) throws ClassNotFoundException {
        ClassLoader own = WorldUnloadLeakGuard.class.getClassLoader();
        try {
            return Class.forName(name, false, own);
        } catch (ClassNotFoundException e) {
            ClassLoader context = Thread.currentThread().getContextClassLoader();
            if (context != null && context != own) {
                return Class.forName(name, false, context);
            }
            throw e;
        }
    }

    /** Nulls one target field; returns true only when a non-null value was cleared. */
    static boolean clear(Target target) {
        try {
            Class<?> type = loadClass(target.className());
            Field field = type.getDeclaredField(target.fieldName());
            if (!Modifier.isStatic(field.getModifiers())) {
                return false;
            }
            field.setAccessible(true);
            Object value = field.get(null);
            if (value == null) {
                return false;
            }
            field.set(null, null);
            try {
                infoSink.accept("Cleared world-unload leak reference " + target.className() + "."
                        + target.fieldName() + " (" + target.what() + "; was "
                        + value.getClass().getSimpleName() + ")");
            } catch (RuntimeException ignored) {
                // Logging must never break cleanup.
            }
            return true;
        } catch (ClassNotFoundException | NoSuchFieldException | LinkageError e) {
            // Mod absent or field renamed in a newer version: fail-soft, nothing to do.
            return false;
        } catch (ReflectiveOperationException | RuntimeException e) {
            try {
                warnSink.accept("Could not clear world-unload leak reference " + target.className() + "."
                        + target.fieldName() + ": " + e);
            } catch (RuntimeException ignored) {
                // Logging must never break cleanup.
            }
            return false;
        }
    }

    static List<Target> targets() {
        return TARGETS;
    }
}
