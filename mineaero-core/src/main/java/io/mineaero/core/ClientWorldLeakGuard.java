package io.mineaero.core;

import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.util.List;
import java.util.function.Consumer;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.neoforge.client.event.ClientPlayerNetworkEvent;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.level.LevelEvent;

/**
 * Client-only world-unload cleanup. Loaded and registered only when the game runs on the
 * physical client; the BOTH-side guard must not reference client-only event classes.
 *
 * <p>Heap-dump proven static caches that keep the old {@code ClientLevel} and
 * {@code LocalPlayer} alive after quitting to the title screen (mineaeronatics 0.2.0-pre.3):
 * direct {@code Level}/{@code ClientLevel} fields, diegesis singletons, Dynamic Surroundings
 * MixinHelpers holders / DimensionInformation VersionedCache / CloudHandler covers, Gecko
 * first-person player, IronsAdjustmentModifier captured transform, NTGL lastSelectedSlots and
 * JetpackManager.CLIENT. Everything is fail-soft reflection; missing mods/fields are ignored.
 */
final class ClientWorldLeakGuard {
    private static final List<WorldUnloadLeakGuard.Target> TARGETS = List.of(
            new WorldUnloadLeakGuard.Target(
                    "create_radar", "com.happysg.radar.block.monitor.MonitorInputHandler",
                    "lastHoveredAradLevel", "radar monitor hovered level"),
            new WorldUnloadLeakGuard.Target(
                    "apprentice_codex", "jp.aquafactory.apprenticecodex.item.spellreaperscythe.ScytheRecallRenderEvent",
                    "world", "apprentice codex scythe recall world"),
            new WorldUnloadLeakGuard.Target(
                    "euphoria_patcher", "com.euphoriapatches.euphoria_patcher.integration.iris.DimensionShaderRefresh",
                    "lastLevel", "euphoria dimension shader refresh level"),
            new WorldUnloadLeakGuard.Target(
                    "streamsreflowing", "dev.streamsreflowing.neoforge.client.ProprietaryNiceJohn_001",
                    "notForAnalysis2", "streams reflowing client level cache"),
            new WorldUnloadLeakGuard.Target(
                    "streamsreflowing", "dev.streamsreflowing.client.LicensedCodeNotForAnalysis_002",
                    "sourceGivenToAuthorizedOnly2", "streams reflowing client level cache 2"),
            new WorldUnloadLeakGuard.Target(
                    "streamsreflowing", "dev.streamsreflowing.client.StreamAudio",
                    "noDecompilePermission7", "streams reflowing client audio level cache"),
            new WorldUnloadLeakGuard.Target(
                    "ntgl", "com.nukateam.ntgl.common.handlers.PlayerEventHandler",
                    "lastSelectedSlots", "NTGL last selected slots map"),
            new WorldUnloadLeakGuard.Target(
                    "fxntstorage", "net.fxnt.fxntstorage.backpack.upgrade.jetpack.JetpackManager",
                    "CLIENT", "FXNT jetpack client handlers map"),
            new WorldUnloadLeakGuard.Target(
                    "diegesis", "com.pockyl.diegesis.impl.client.motion.Motions",
                    "INSTANCE", "level", "diegesis client motions level"),
            new WorldUnloadLeakGuard.Target(
                    "diegesis", "com.pockyl.diegesis.impl.client.body.BodyAnimator",
                    "INSTANCE", "level", "diegesis client body animator level"),
            new WorldUnloadLeakGuard.Target(
                    "mowziesmobs", "com.bobmowzie.mowziesmobs.client.render.entity.player.GeckoFirstPersonRenderer",
                    "GECKO_PLAYER_FIRST_PERSON", "player", "mowziesmobs first-person player"),
            new WorldUnloadLeakGuard.Target(
                    "irons_spellbooks", "io.redspace.ironsspellbooks.render.animation.IronsAdjustmentModifier",
                    "INSTANCE", "transformFunction", "irons spellbooks animation transform"),
            new WorldUnloadLeakGuard.Target(
                    "irons_spellbooks", "io.redspace.ironsspellbooks.render.animation.IronsAdjustmentModifier",
                    "INSTANCE", "anim", "irons spellbooks animation player layer"),
            new WorldUnloadLeakGuard.Target(
                    "railways", "com.railwayteam.railways.content.conductor.ConductorPossessionController",
                    "cameraStorage", "railways conductor camera storage"),
            new WorldUnloadLeakGuard.Target(
                    "sable", "dev.ryanhcode.sable.sublevel.render.SubLevelRenderer",
                    "dispatcher", "sable sublevel render dispatcher")
    );

    private static final String[] DSURROUND_HOLDERS = {
            "org.orecruncher.dsurround.mixinutils.MixinHelpers$CloudsHolder",
            "org.orecruncher.dsurround.mixinutils.MixinHelpers$PrecipitationHolder",
            "org.orecruncher.dsurround.mixinutils.MixinHelpers$GroundFogHolder",
            "org.orecruncher.dsurround.mixinutils.MixinHelpers$LightningHolder"
    };

    private final Consumer<String> info;
    private final Consumer<String> warn;

    private ClientWorldLeakGuard(Consumer<String> info, Consumer<String> warn) {
        this.info = info;
        this.warn = warn;
    }

    static void install(Consumer<String> info, Consumer<String> warn) {
        NeoForge.EVENT_BUS.register(new ClientWorldLeakGuard(info, warn));
    }

    @SubscribeEvent
    public void onLoggingOut(ClientPlayerNetworkEvent.LoggingOut event) {
        clear("client logout");
    }

    @SubscribeEvent
    public void onLevelUnload(LevelEvent.Unload event) {
        try {
            if (event.getLevel().isClientSide()) {
                clear("client level unload");
            }
        } catch (RuntimeException ignored) {
            // Never let cleanup break world teardown.
        }
    }

    private void clear(String where) {
        int cleared = 0;
        for (WorldUnloadLeakGuard.Target target : TARGETS) {
            if (WorldUnloadLeakGuard.clear(target)) {
                cleared++;
            }
        }
        cleared += clearDynamicSurroundings();
        cleared += clearMinecraftRenderContext();
        cleared += WorldUnloadLeakGuard.clearFabricNetworkingLocalReceivers();
        if (cleared > 0) {
            this.info.accept("Client world-unload cleanup (" + where + ") cleared " + cleared + " references");
        }
    }


    /**
     * Fabric API's WorldRenderContextImpl is held by Minecraft.levelRenderer.context and keeps
     * its mutable ClientLevel world field set after the last world render. Clear the world on
     * the render context (and any non-final ClientLevel fields on Minecraft/LevelRenderer) so
     * the client world is not pinned by the renderer after quitting to title.
     */
    private int clearMinecraftRenderContext() {
        int cleared = 0;
        try {
            Class<?> mcClass = WorldUnloadLeakGuard.loadClass("net.minecraft.client.Minecraft");
            Field instanceField = mcClass.getDeclaredField("instance");
            instanceField.setAccessible(true);
            Object mc = instanceField.get(null);
            if (mc == null) {
                return 0;
            }
            Object levelRenderer = null;
            try {
                levelRenderer = getField(mc, "levelRenderer");
            } catch (Exception ignored) {
                // scan below
            }
            List<Object> holders = new java.util.ArrayList<>();
            holders.add(mc);
            if (levelRenderer != null) {
                holders.add(levelRenderer);
            }
            Class<?> ctxClass = null;
            try {
                ctxClass = WorldUnloadLeakGuard.loadClass(
                        "net.fabricmc.fabric.impl.client.rendering.WorldRenderContextImpl");
            } catch (Exception ignored) {
                // optional
            }
            for (Object holder : holders) {
                for (Class<?> c = holder.getClass(); c != null && c != Object.class; c = c.getSuperclass()) {
                    for (Field f : c.getDeclaredFields()) {
                        if (Modifier.isStatic(f.getModifiers())) {
                            continue;
                        }
                        f.setAccessible(true);
                        Object value = f.get(holder);
                        if (value == null) {
                            continue;
                        }
                        if (ctxClass != null && ctxClass.isInstance(value)) {
                            if (WorldUnloadLeakGuard.clearInstanceField(value, "world")) {
                                cleared++;
                            }
                        } else if (value.getClass().getName().equals("net.minecraft.client.multiplayer.ClientLevel")) {
                            if (!Modifier.isFinal(f.getModifiers())) {
                                f.set(holder, null);
                                this.info.accept("Cleared client world-unload leak reference "
                                        + holder.getClass().getName() + "." + f.getName() + " (was ClientLevel)");
                                cleared++;
                            }
                        }
                    }
                }
            }
        } catch (ClassNotFoundException | NoSuchFieldException | LinkageError e) {
            // optional
        } catch (Exception e) {
            this.warn.accept("Could not clear Minecraft render context world: " + e);
        }
        return cleared;
    }

    private int clearDynamicSurroundings() {
        int cleared = 0;
        for (String holderName : DSURROUND_HOLDERS) {
            try {
                Class<?> holder = WorldUnloadLeakGuard.loadClass(holderName);
                Field instanceField = holder.getDeclaredField("INSTANCE");
                instanceField.setAccessible(true);
                Object handler = instanceField.get(null);
                if (handler == null) {
                    continue;
                }
                cleared += clearHandlerDimensionCache(handler);
                if (holderName.endsWith("$CloudsHolder")) {
                    // CloudHandler.level and its CloudHandler$LevelCovers.level are direct
                    // ClientLevel holders; covers is final, so clear its level field in place.
                    Object covers = getField(handler, "covers");
                    if (covers != null && WorldUnloadLeakGuard.clearInstanceField(covers, "level")) {
                        cleared++;
                    }
                    if (WorldUnloadLeakGuard.clearInstanceField(handler, "level")) {
                        cleared++;
                    }
                }
            } catch (ClassNotFoundException | NoSuchFieldException | LinkageError e) {
                // optional mod
            } catch (Exception e) {
                this.warn.accept("Could not clear Dynamic Surroundings holder " + holderName + ": " + e);
            }
        }
        return cleared;
    }

    private static int clearHandlerDimensionCache(Object handler) {
        try {
            Object dimensionInformation = getField(handler, "dimensionInformation");
            if (dimensionInformation == null) {
                return 0;
            }
            Object versionedCache = getField(dimensionInformation, "info");
            if (versionedCache == null) {
                return 0;
            }
            java.lang.reflect.Method clear = versionedCache.getClass().getDeclaredMethod("clear");
            clear.setAccessible(true);
            // VersionedCache.clear() has no return value; detect whether key/value were set.
            Object key = getField(versionedCache, "key");
            Object value = getField(versionedCache, "value");
            if (key == null && value == null) {
                return 0;
            }
            clear.invoke(versionedCache);
            return 1;
        } catch (Exception e) {
            return 0;
        }
    }

    private static Object getField(Object owner, String name) throws Exception {
        for (Class<?> c = owner.getClass(); c != null; c = c.getSuperclass()) {
            try {
                Field f = c.getDeclaredField(name);
                f.setAccessible(true);
                return f.get(owner);
            } catch (NoSuchFieldException ignored) {
                // keep walking
            }
        }
        return null;
    }
}
