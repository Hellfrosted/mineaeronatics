package io.mineaero.core;

import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.util.Collection;
import java.util.List;
import java.util.Map;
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

    /** One field to clear when a world stops (static, or instance on a static singleton holder). */
    record Target(String modId, String className, String holderField, String fieldName, String what) {
        Target(String modId, String className, String fieldName, String what) {
            this(modId, className, null, fieldName, what);
        }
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
                    "Neruina persistence level"),
            new Target(
                    "aeronauticsdiscovery",
                    "me.corvino.aeronauticsdiscovery.bridge.BridgeSubLevelObserver",
                    "INSTANCES",
                    "aeronauticsdiscovery bridge sublevel observers"),
            new Target(
                    "aeronauticsdiscovery",
                    "me.corvino.aeronauticsdiscovery.pin.PinSubLevelObserver",
                    "INSTANCES",
                    "aeronauticsdiscovery pin sublevel observers"),
            new Target(
                    "aeronauticsdiscovery",
                    "me.corvino.aeronauticsdiscovery.physics.BuoyancyStabilizationManager",
                    "INSTANCES",
                    "aeronauticsdiscovery buoyancy stabilizers"),
            new Target(
                    "aeronauticsdiscovery",
                    "me.corvino.aeronauticsdiscovery.physics.SubLevelImpactManager",
                    "INSTANCES",
                    "aeronauticsdiscovery impact managers"),
            new Target(
                    "aeronauticsdiscovery",
                    "me.corvino.aeronauticsdiscovery.event.FlyoverSubLevelObserver",
                    "pendingSplitFlyoverRoot",
                    "aeronauticsdiscovery pending flyover roots"),
            new Target(
                    "rocketnautics",
                    "dev.devce.rocketnautics.SkyDataHandler",
                    "HANDLERS",
                    "Cosmonautics sky data handlers"),
            new Target(
                    "thaumaturgeoptimization",
                    "com.anderlyer.thaumaturgeoptimization.util.RelayNearCache",
                    "CACHE",
                    "Thaumaturge Optimization relay near cache"),
            new Target(
                    "aeronauticsdiscovery",
                    "me.corvino.aeronauticsdiscovery.scheduler.TaskScheduler",
                    "INSTANCE",
                    "server",
                    "aeronauticsdiscovery task scheduler server"),
            new Target(
                    "chunksmith",
                    "com.kishku7.chunksmith.lod.HorizonGuard",
                    "server",
                    "Chunksmith horizon guard server"),
            new Target(
                    "chunksmith",
                    "com.kishku7.chunksmith.lod.CsLodDhSupport",
                    "server",
                    "Chunksmith LOD Distant Horizons server"),
            new Target(
                    "chunksmith",
                    "com.kishku7.chunksmith.worldenter.WorldEnterPregen",
                    "server",
                    "Chunksmith world-enter pregen server"),
            new Target(
                    "chunksmith",
                    "com.kishku7.chunksmith.lod.net.CsLodServerNet",
                    "server",
                    "Chunksmith LOD network server"),
            new Target(
                    "exposure",
                    "io.github.mortuusars.exposure.ExposureServer",
                    "vault",
                    "Exposure server vault"),
            new Target(
                    "exposure",
                    "io.github.mortuusars.exposure.ExposureServer",
                    "frameHistory",
                    "Exposure frame history"),
            new Target(
                    "easymobfarm",
                    "de.markusbordihn.easymobfarm.loot.LootManager",
                    "fakePlayer",
                    "Easy Mob Farm fake player"),
            new Target(
                    "reggadium",
                    "com.reggarf.mods.reggadium.memory.ReggadiumMemoryManager",
                    "FAKE_PLAYER_ADVANCEMENTS",
                    "Reggadium memory manager fake player advancements"),
            new Target(
                    "streamsreflowing",
                    "dev.streamsreflowing.worldgen.SeeAiNoticeConstant_004",
                    "seeAiNotice1",
                    "Streams Reflowing worldgen player cache"));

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
        if (clearEventBusListener("com.kishku7.chunksmith.ChunksmithNeoForge", "chunky", "bossBars")) {
            cleared++;
        }
        cleared += clearVoicechatChannelListeners();
        cleared += clearFabricNetworkingLocalReceivers();
        return cleared;
    }

    /**
     * Finds objects registered directly on the NeoForge event bus (EventBus.listeners keys) whose
     * class matches and clears the named instance fields (nulls or clears Maps/Collections).
     */
    static boolean clearEventBusListener(String className, String... fieldNames) {
        try {
            Object bus = NeoForge.EVENT_BUS;
            java.lang.reflect.Field listenersField = null;
            for (Class<?> c = bus.getClass(); c != null && listenersField == null; c = c.getSuperclass()) {
                try {
                    listenersField = c.getDeclaredField("listeners");
                } catch (NoSuchFieldException ignored) {
                    // keep walking
                }
            }
            if (listenersField == null) {
                return false;
            }
            listenersField.setAccessible(true);
            Object map = listenersField.get(bus);
            if (!(map instanceof Map<?, ?> listeners)) {
                return false;
            }
            boolean changed = false;
            for (Object key : new java.util.ArrayList<>(listeners.keySet())) {
                if (key == null || !key.getClass().getName().equals(className)) {
                    continue;
                }
                for (String fieldName : fieldNames) {
                    if (clearInstanceField(key, fieldName)) {
                        changed = true;
                    }
                }
            }
            return changed;
        } catch (Exception e) {
            warn("Could not scan event-bus listeners for " + className + ": " + e);
            return false;
        }
    }


    /**
     * Forgified Fabric API (fabric-networking-api) stores per-listener receivers in
     * NeoPayloadHandler.localReceivers keyed by ICommonPacketListener. Some mods never remove
     * their local receiver on disconnect, so the player's ServerGamePacketListenerImpl (and via
     * its server field the whole integrated server graph) stays pinned from the static
     * PLAY_REGISTRY/CONFIGURATION_REGISTRY. Clear only the local receiver maps; global payload
     * registrations stay intact and local receivers are re-registered on the next connection.
     */
    static int clearFabricNetworkingLocalReceivers() {
        try {
            Class<?> common = loadClass("org.sinytra.fabric.networking_api.NeoCommonNetworking");
            int clearedEntries = 0;
            int clearedHandlers = 0;
            for (String registryFieldName : new String[]{"PLAY_REGISTRY", "CONFIGURATION_REGISTRY"}) {
                java.lang.reflect.Field registryField;
                try {
                    registryField = common.getDeclaredField(registryFieldName);
                } catch (NoSuchFieldException e) {
                    continue;
                }
                registryField.setAccessible(true);
                Object registry = registryField.get(null);
                if (registry == null) {
                    continue;
                }
                java.lang.reflect.Field payloadsField = null;
                for (Class<?> c = registry.getClass(); c != null && payloadsField == null; c = c.getSuperclass()) {
                    try {
                        payloadsField = c.getDeclaredField("registeredPayloads");
                    } catch (NoSuchFieldException ignored) {
                        // keep walking
                    }
                }
                if (payloadsField == null) {
                    continue;
                }
                payloadsField.setAccessible(true);
                Object payloads = payloadsField.get(registry);
                if (!(payloads instanceof Map<?, ?> handlerMap)) {
                    continue;
                }
                for (Object handler : new java.util.ArrayList<>(handlerMap.values())) {
                    if (handler == null) {
                        continue;
                    }
                    java.lang.reflect.Field localField = null;
                    for (Class<?> c = handler.getClass(); c != null && localField == null; c = c.getSuperclass()) {
                        try {
                            localField = c.getDeclaredField("localReceivers");
                        } catch (NoSuchFieldException ignored) {
                            // keep walking
                        }
                    }
                    if (localField == null) {
                        continue;
                    }
                    localField.setAccessible(true);
                    Object local = localField.get(handler);
                    if (local instanceof Map<?, ?> localMap && !localMap.isEmpty()) {
                        clearedEntries += localMap.size();
                        localMap.clear();
                        clearedHandlers++;
                    }
                }
            }
            if (clearedEntries > 0) {
                info("Cleared " + clearedEntries + " Fabric networking localReceivers entries across "
                        + clearedHandlers + " payload handlers (player packet listener reference)");
            }
            return clearedEntries > 0 ? 1 : 0;
        } catch (ClassNotFoundException | LinkageError e) {
            return 0;
        } catch (Exception e) {
            warn("Could not clear Fabric networking local receivers: " + e);
            return 0;
        }
    }

    static boolean clearInstanceField(Object owner, String fieldName) {
        try {
            java.lang.reflect.Field field = null;
            for (Class<?> c = owner.getClass(); c != null && field == null; c = c.getSuperclass()) {
                try {
                    field = c.getDeclaredField(fieldName);
                } catch (NoSuchFieldException ignored) {
                    // keep walking
                }
            }
            if (field == null || java.lang.reflect.Modifier.isStatic(field.getModifiers())) {
                return false;
            }
            field.setAccessible(true);
            Object value = field.get(owner);
            if (value instanceof Map<?, ?> map) {
                if (map.isEmpty()) {
                    return false;
                }
                int size = map.size();
                map.clear();
                info("Cleared world-unload leak map " + owner.getClass().getName() + "." + fieldName
                        + " (" + size + " entries)");
                return true;
            }
            if (value instanceof Collection<?> col) {
                if (col.isEmpty()) {
                    return false;
                }
                int size = col.size();
                col.clear();
                info("Cleared world-unload leak collection " + owner.getClass().getName() + "."
                        + fieldName + " (" + size + " entries)");
                return true;
            }
            if (value == null) {
                return false;
            }
            field.set(owner, null);
            info("Cleared world-unload leak reference " + owner.getClass().getName() + "." + fieldName
                    + " (was " + value.getClass().getSimpleName() + ")");
            return true;
        } catch (Exception e) {
            warn("Could not clear listener field " + owner.getClass().getName() + "." + fieldName
                    + ": " + e);
            return false;
        }
    }

    /**
     * Simple Voice Chat keeps a static CommonCompatibilityManager.INSTANCE -> netManager ->
     * Channel objects whose serverListener points at the per-server PlayerStateManager and its
     * voicechat Server (which holds the MinecraftServer). Clear the channel server listeners so
     * the stopped server is released; voicechat re-registers them on the next server start.
     */
    static int clearVoicechatChannelListeners() {
        try {
            Class<?> compat = loadClass("de.maxhenkel.voicechat.intercompatibility.CommonCompatibilityManager");
            java.lang.reflect.Field instanceField = compat.getDeclaredField("INSTANCE");
            instanceField.setAccessible(true);
            Object manager = instanceField.get(null);
            if (manager == null) {
                return 0;
            }
            Object netManager = null;
            for (Class<?> c = manager.getClass(); c != null && netManager == null; c = c.getSuperclass()) {
                try {
                    java.lang.reflect.Field f = c.getDeclaredField("netManager");
                    f.setAccessible(true);
                    netManager = f.get(manager);
                } catch (NoSuchFieldException ignored) {
                    // keep walking
                }
            }
            if (netManager == null) {
                return 0;
            }
            Class<?> channelClass = loadClass("de.maxhenkel.voicechat.net.Channel");
            java.lang.reflect.Field listenerField = channelClass.getDeclaredField("serverListener");
            listenerField.setAccessible(true);
            int cleared = 0;
            for (Class<?> c = netManager.getClass(); c != null; c = c.getSuperclass()) {
                for (java.lang.reflect.Field f : c.getDeclaredFields()) {
                    if (java.lang.reflect.Modifier.isStatic(f.getModifiers())
                            || !channelClass.isAssignableFrom(f.getType())) {
                        continue;
                    }
                    f.setAccessible(true);
                    Object channel = f.get(netManager);
                    if (channel != null && listenerField.get(channel) != null) {
                        listenerField.set(channel, null);
                        cleared++;
                    }
                }
            }
            if (cleared > 0) {
                info("Cleared " + cleared + " voicechat channel server listeners (VoiceChat server reference)");
            }
            return cleared;
        } catch (ClassNotFoundException | NoSuchFieldException | LinkageError e) {
            return 0;
        } catch (Exception e) {
            warn("Could not clear voicechat channel listeners: " + e);
            return 0;
        }
    }

    /** Loads a mod class from the game layer, falling back to the context class loader. */
    static Class<?> loadClass(String name) throws ClassNotFoundException {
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
            Object owner = null;
            if (target.holderField() != null) {
                Field holder = type.getDeclaredField(target.holderField());
                if (!Modifier.isStatic(holder.getModifiers())) {
                    return false;
                }
                holder.setAccessible(true);
                owner = holder.get(null);
                if (owner == null) {
                    return false;
                }
            }
            Class<?> fieldOwner = owner != null ? owner.getClass() : type;
            Field field = null;
            for (Class<?> c = fieldOwner; c != null && field == null; c = c.getSuperclass()) {
                try {
                    field = c.getDeclaredField(target.fieldName());
                } catch (NoSuchFieldException ignored) {
                    // keep walking
                }
            }
            if (field == null || Modifier.isStatic(field.getModifiers()) != (target.holderField() == null)) {
                return false;
            }
            field.setAccessible(true);
            Object value = field.get(owner);
            if (value == null) {
                return false;
            }
            if (value instanceof Map<?, ?> map) {
                if (map.isEmpty()) {
                    return false;
                }
                int entries = map.size();
                map.clear();
                info("Cleared world-unload leak map " + target.className() + "." + target.fieldName()
                        + " (" + target.what() + "; " + entries + " entries)");
                return true;
            }
            if (value instanceof Collection<?> collection) {
                if (collection.isEmpty()) {
                    return false;
                }
                int entries = collection.size();
                collection.clear();
                info("Cleared world-unload leak collection " + target.className() + "."
                        + target.fieldName() + " (" + target.what() + "; " + entries + " entries)");
                return true;
            }
            field.set(owner, null);
            info("Cleared world-unload leak reference " + target.className() + "." + target.fieldName()
                    + " (" + target.what() + "; was " + value.getClass().getSimpleName() + ")");
            return true;
        } catch (ClassNotFoundException | NoSuchFieldException | LinkageError e) {
            // Mod absent or field renamed in a newer version: fail-soft, nothing to do.
            return false;
        } catch (ReflectiveOperationException | RuntimeException e) {
            warn("Could not clear world-unload leak reference " + target.className() + "."
                    + target.fieldName() + ": " + e);
            return false;
        }
    }

    private static void info(String message) {
        try {
            infoSink.accept(message);
        } catch (RuntimeException ignored) {
            // Logging must never break cleanup.
        }
    }

    private static void warn(String message) {
        try {
            warnSink.accept(message);
        } catch (RuntimeException ignored) {
            // Logging must never break cleanup.
        }
    }

    static List<Target> targets() {
        return TARGETS;
    }
}
