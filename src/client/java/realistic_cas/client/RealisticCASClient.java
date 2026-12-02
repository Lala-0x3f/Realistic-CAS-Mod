package realistic_cas.client;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import realistic_cas.RealisticCAS;
import realistic_cas.client.renderer.GuidedBombEntityRenderer;
import realistic_cas.entity.ModEntities;

public class RealisticCASClient implements ClientModInitializer {

    @Override
    public void onInitializeClient() {
        RealisticCAS.LOGGER.info("Initializing Realistic CAS Client");

        // Register entity renderers
        EntityRendererRegistry.register(ModEntities.GUIDED_BOMB, GuidedBombEntityRenderer::new);

        RealisticCAS.LOGGER.info("Realistic CAS Client initialized successfully");
    }
}
