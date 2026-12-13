package mineaero.shipshim;

import dev.ryanhcode.shipregistry.network.ClientboundShipRegistryScreenPayload;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLLoader;
import net.neoforged.neoforge.network.event.RegisterPayloadHandlersEvent;

/**
 * Dedicated-server shim for Create Aeronautics: Ship Manager 1.1.
 * The mod registers its clientbound screen payload only on the
 * client, so NeoForge channel negotiation disconnects every client
 * from a dedicated server. On the dedicated side we register the
 * same payload type/version with a no-op handler (playToClient
 * handlers never run on the server); the real client handler in
 * Ship Manager still opens the screen.
 */
@Mod("mineaero_shipregistry_shim")
public class ShipRegistryShim {
    public ShipRegistryShim(ModContainer container, IEventBus bus) {
        bus.addListener(ShipRegistryShim::registerPayloads);
    }

    private static void registerPayloads(RegisterPayloadHandlersEvent event) {
        if (FMLLoader.getDist() != Dist.DEDICATED_SERVER) {
            return;
        }
        event.registrar("1").playToClient(
            ClientboundShipRegistryScreenPayload.TYPE,
            ClientboundShipRegistryScreenPayload.STREAM_CODEC,
            (payload, context) -> {});
    }
}
