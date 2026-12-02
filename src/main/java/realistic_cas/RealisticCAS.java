package realistic_cas;

import net.fabricmc.api.ModInitializer;
import net.minecraft.resources.Identifier;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class RealisticCAS implements ModInitializer {
	public static final String MOD_ID = "realistic-cas";
	public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

	@Override
	public void onInitialize() {
		LOGGER.info("Initializing Realistic CAS Mod");

		// Register components in proper order
		realistic_cas.block.ModBlocks.register();
		realistic_cas.item.ModItems.register();
		realistic_cas.entity.ModEntities.register();
		realistic_cas.network.ModNetworking.register();

		LOGGER.info("Realistic CAS Mod initialized successfully");
	}

	public static Identifier id(String path) {
		return Identifier.fromNamespaceAndPath(MOD_ID, path);
	}
}
