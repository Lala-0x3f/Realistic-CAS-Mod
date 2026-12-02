package realistic_cas.network;

import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import realistic_cas.RealisticCAS;

/**
 * Registers all network packets
 */
public class ModNetworking {

    public static void register() {
        RealisticCAS.LOGGER.info("Registering network packets for " + RealisticCAS.MOD_ID);

        // Register S2C packets
        PayloadTypeRegistry.clientboundPlay().register(LaserDesignationPayload.ID, LaserDesignationPayload.CODEC);

        // Register packet handlers
        registerServerHandlers();

        RealisticCAS.LOGGER.info("Network packets registered successfully");
    }

    private static void registerServerHandlers() {
        // Currently no C2S packets to handle
        // Future: Add handlers for client-to-server communication if needed
        // Example:
        // ServerPlayNetworking.registerGlobalReceiver(SomePayload.ID, (payload, context) -> {
        //     context.server().execute(() -> {
        //         // Handle packet on server thread
        //     });
        // });
    }
}
