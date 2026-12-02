package realistic_cas.client.renderer;

import net.minecraft.client.renderer.entity.EntityRenderer;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.state.EntityRenderState;
import realistic_cas.entity.GuidedBombEntity;

/**
 * Minimal renderer registration for Minecraft's 26.3 extract/submit pipeline.
 * The former immediate-mode geometry renderer used APIs removed in 26.3.
 */
public class GuidedBombEntityRenderer extends EntityRenderer<GuidedBombEntity, EntityRenderState> {
    public GuidedBombEntityRenderer(EntityRendererProvider.Context context) {
        super(context);
    }

    @Override
    public EntityRenderState createRenderState() {
        return new EntityRenderState();
    }
}
