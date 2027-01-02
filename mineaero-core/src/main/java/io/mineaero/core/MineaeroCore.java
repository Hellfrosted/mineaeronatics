package io.mineaero.core;

import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.config.ModConfig;
import net.neoforged.fml.event.config.ModConfigEvent;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

@Mod(MineaeroCore.MOD_ID)
public final class MineaeroCore {
    public static final String MOD_ID = "mineaero_core";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    public MineaeroCore(ModContainer container) {
        // spark 1.10.124 reads its temp-dir switch only from the JVM system property
        // `spark.useOsTmpDir`, not from config/spark/config.json. Mod construction runs
        // before spark's FMLClientSetupEvent / ServerAboutToStartEvent platform init, so
        // setting it here ships the OS-temp behavior to client and server JVMs alike.
        System.setProperty("spark.useOsTmpDir", "true");
        WorldUnloadLeakGuard.install(LOGGER::info, LOGGER::warn);
        if (FMLEnvironment.dist == Dist.CLIENT) {
            ClientWorldLeakGuard.install(LOGGER::info, LOGGER::warn);
        }
        container.registerConfig(ModConfig.Type.COMMON, MineaeroConfig.SPEC);
        container.getEventBus().addListener((ModConfigEvent.Loading e) -> EmiDedupeConfig.refresh());
        container.getEventBus().addListener((ModConfigEvent.Reloading e) -> EmiDedupeConfig.refresh());
        EmiDedupeConfig.refresh();
        LOGGER.info(
                "Mineaero Core loaded (spark.useOsTmpDir=true, structure distance gradient scaffold, world-unload leak guard, EMI stack dedupe toggle={})",
                EmiDedupeConfig.enabled());
    }
}
