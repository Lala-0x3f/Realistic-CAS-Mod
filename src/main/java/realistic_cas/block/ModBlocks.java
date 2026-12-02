package realistic_cas.block;

import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.level.block.Block;
import realistic_cas.RealisticCAS;
import realistic_cas.util.BombType;

import java.util.HashMap;
import java.util.Map;

/**
 * Registers all mod blocks
 */
public class ModBlocks {
    private static final Map<BombType, Block> BOMB_BLOCKS = new HashMap<>();

    // Register all bomb blocks
    static {
        for (BombType type : BombType.values()) {
            Block block = new BombBlock(type);
            BOMB_BLOCKS.put(type, Registry.register(
                BuiltInRegistries.BLOCK,
                RealisticCAS.id(type.getId() + "_block"),
                block
            ));
        }
    }

    public static Block getBombBlock(BombType type) {
        return BOMB_BLOCKS.get(type);
    }

    public static void register() {
        RealisticCAS.LOGGER.info("Registering blocks for " + RealisticCAS.MOD_ID);
    }
}
