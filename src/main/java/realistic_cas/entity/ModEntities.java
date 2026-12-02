package realistic_cas.entity;

import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.level.block.entity.BlockEntityType;
import java.util.Set;
import realistic_cas.RealisticCAS;
import realistic_cas.block.BombBlockEntity;
import realistic_cas.block.ModBlocks;
import realistic_cas.util.BombType;

/**
 * Registers all mod entities
 */
public class ModEntities {
    // Bomb entity (flying projectile)
    public static final EntityType<GuidedBombEntity> GUIDED_BOMB = Registry.register(
        BuiltInRegistries.ENTITY_TYPE,
        RealisticCAS.id("guided_bomb"),
        EntityType.Builder.<GuidedBombEntity>of(GuidedBombEntity::new, MobCategory.MISC)
            .sized(1.0f, 2.0f)
            .clientTrackingRange(10)
            .updateInterval(1)
            .build(ResourceKey.create(Registries.ENTITY_TYPE, RealisticCAS.id("guided_bomb")))
    );

    // Bomb block entity (decorative)
    public static final BlockEntityType<BombBlockEntity> BOMB_BLOCK_ENTITY = Registry.register(
        BuiltInRegistries.BLOCK_ENTITY_TYPE,
        RealisticCAS.id("bomb_block_entity"),
        new BlockEntityType<>(
            (pos, state) -> new BombBlockEntity(pos, state, BombType.GBU_12),
            Set.of(ModBlocks.getBombBlock(BombType.GBU_2),
            ModBlocks.getBombBlock(BombType.GBU_5),
            ModBlocks.getBombBlock(BombType.GBU_10),
            ModBlocks.getBombBlock(BombType.GBU_12),
            ModBlocks.getBombBlock(BombType.GBU_16),
            ModBlocks.getBombBlock(BombType.GBU_24),
            ModBlocks.getBombBlock(BombType.GBU_29),
            ModBlocks.getBombBlock(BombType.GBU_30),
            ModBlocks.getBombBlock(BombType.GBU_31),
            ModBlocks.getBombBlock(BombType.GBU_32),
            ModBlocks.getBombBlock(BombType.GBU_39),
            ModBlocks.getBombBlock(BombType.GBU_48),
            ModBlocks.getBombBlock(BombType.GBU_49),
            ModBlocks.getBombBlock(BombType.GBU_53),
            ModBlocks.getBombBlock(BombType.GBU_57),
            ModBlocks.getBombBlock(BombType.GBU_62),
            ModBlocks.getBombBlock(BombType.GBU_64),
            ModBlocks.getBombBlock(BombType.GBU_72)))
    );

    public static void register() {
        RealisticCAS.LOGGER.info("Registering entities for " + RealisticCAS.MOD_ID);
    }
}
